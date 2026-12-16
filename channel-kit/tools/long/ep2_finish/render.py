"""Render Ep 2 finishing pass from edl.json.
usage: render.py cmds [first_n]   -> writes cmds.txt (one ffmpeg per segment)
       render.py audio             -> builds final audio (vo + music) -> final_audio.wav
       render.py concat            -> concat segments + audio -> HRSD_Ep2_final.mp4
"""
import json, os, sys, subprocess, wave
import numpy as np
from PIL import Image

SRC = os.path.abspath('../ep2review/src/ep2.mp4')
SL = os.path.abspath('../ep2slides')
OV = '/home/user/CCW4231-Advanced-ServicePortal-Widgets-Snippets/channel-kit/hrsd-episode2/overlays'
FPS = 30
e = json.load(open('edl.json'))
os.makedirs('seg', exist_ok=True)
ENC = '-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 -g 60 -bf 2 -an -video_track_timescale 15360'

def prep():
    for i, n in (('A', 'A_hrsd'), ('B', 'B_mock_hris')):
        im = Image.open(f'{OV}/overlay_instance_{n}.png').convert('RGBA')
        b = im.crop(im.getbbox())
        b = b.resize((int(b.width * 0.62), int(b.height * 0.62)), Image.LANCZOS)
        b.save(f'badge_{i}.png')
    for n in range(1, 10):
        Image.open(f'{SL}/s-{n}.png').convert('RGB').resize((1920, 1080), Image.LANCZOS).save(f'slide_{n}.png')

def cmds(limit=None):
    prep()
    out = []
    for k, s in enumerate(e[:limit]):
        f = f'seg/{k:04d}.mp4'
        n = s['frames']
        if s['kind'] == 'slide':
            c = (f'ffmpeg -v error -y -loop 1 -framerate 30 -i slide_{s["slide"]}.png -frames:v {n} '
                 f'-vf "format=yuv420p" {ENC} {f}')
        else:
            x, y, w, h = s['crop']
            sp = s['speed']
            pts = f'setpts=(PTS-STARTPTS)/{sp},' if sp != 1 else 'setpts=PTS-STARTPTS,'
            vf = (f'[0:v]crop={w}:{h}:{x}:{y},scale=1920:1080:flags=lanczos,{pts}fps=30[v];'
                  f'[1:v]format=rgba[b];[v][b]overlay=W-w-28:22:format=auto,format=yuv420p')
            c = (f'ffmpeg -v error -y -ss {s["src"]:.3f} -i {SRC} -i badge_{s["inst"]}.png '
                 f'-filter_complex "{vf}" -frames:v {n} {ENC} {f}')
        out.append(c)
    open('cmds.txt', 'w').write('\n'.join(out) + '\n')
    print(len(out), 'commands')

def rd(path):
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return a.reshape(-1, w.getnchannels()), w.getframerate()

def wr(path, a, sr):
    a = np.clip(a, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(a.shape[1]); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((a * 32767).astype(np.int16).tobytes())

def audio():
    if not os.path.exists('src48.wav'):
        subprocess.run(f'ffmpeg -v error -y -i {SRC} -vn -ac 2 -ar 48000 src48.wav', shell=True, check=True)
    a, sr = rd('src48.wav')
    total = sum(s['frames'] for s in e)
    N = int(round(total / FPS * sr))
    vo = np.zeros((N, 2), np.float32)
    bed = np.zeros(N, np.float32)          # 1 where music plays
    pos = 0; prev_end = None
    for s in e:
        n = int(round(s['frames'] / FPS * sr))
        src = s['audio'][0] if s['kind'] == 'hook' else s['src']
        i0 = int(src * sr)
        if s['speed'] == 4:
            chunk = a[i0:i0 + n * 4:4] * 0.35
        else:
            chunk = a[i0:i0 + n]
        chunk = chunk[:n]
        if len(chunk) < n:
            chunk = np.vstack([chunk, np.zeros((n - len(chunk), 2), np.float32)])
        chunk = chunk.copy()
        if prev_end is None or abs(prev_end - src) > 0.02 or s['speed'] == 4:
            f = min(240, n // 2); r = np.linspace(0, 1, f)[:, None]
            chunk[:f] *= r
            if pos >= f: vo[pos - f:pos] *= r[::-1]
        vo[pos:pos + n] = chunk
        if s['kind'] in ('slide', 'hook'):
            bed[pos:pos + n] = 1
        prev_end = src + (n / sr) * s['speed']
        pos += n
    wr('vo_raw.wav', vo, sr)
    # music bed: soft pad, only under intro/slides/outro, 1.5 s fades
    k = int(1.5 * sr)
    cs = np.concatenate([[0], np.cumsum(bed, dtype=np.float64)]); idx = np.arange(N)
    lo = np.clip(idx - k // 2, 0, N); hi = np.clip(idx + k // 2, 0, N)
    sm = ((cs[hi] - cs[lo]) / k).astype(np.float32)
    t = np.arange(N) / sr
    chords = [(130.81, 164.81, 196.0), (110.0, 130.81, 164.81), (87.31, 110.0, 130.81), (98.0, 123.47, 146.83)]
    mus = np.zeros(N, np.float32)
    for c in range(int(t[-1] // 6) + 2):
        a0, b0 = c * 6.0, c * 6.0 + 6.8
        i, j = int(a0 * sr), min(N, int(b0 * sr))
        if i >= N or sm[i:j].max() == 0:
            continue
        tt = t[i:j]
        env = np.clip(np.minimum((tt - a0) / 1.5, (b0 - tt) / 1.5), 0, 1)
        for f in chords[c % 4]:
            mus[i:j] += env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt))
    mus = mus / (np.abs(mus).max() + 1e-9) * 0.5 * sm
    wr('music.wav', np.stack([mus, mus], 1), sr)
    subprocess.run(
        'ffmpeg -v error -y -i vo_raw.wav -i music.wav -filter_complex '
        '"[0:a]highpass=f=70,dynaudnorm=f=400:g=15:m=6:p=0.8,acompressor=threshold=-20dB:ratio=3:attack=10:release=200,'
        'loudnorm=I=-15:TP=-2:LRA=9[v];[v]asplit[v1][v2];'
        '[1:a]volume=-17dB[m];[m][v1]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=400[md];'
        '[v2][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 final_audio.wav',
        shell=True, check=True)
    print('audio done', N / sr)

def concat():
    # The concat demuxer dropped 89 frames on this project (3 s A/V drift by the end), so join the
    # segments as raw Annex-B H.264 and mux at a fixed 30 fps instead. Every frame is kept.
    # End screen: the delivered v2 replaces the last segment with one that switches to endcard.png
    # (endcard.py) for the final 626 frames; copy it over seg/0353.mp4 before running this.
    segs = sorted(f for f in os.listdir('seg') if f.endswith('.mp4') and '_' not in f)
    if os.path.exists('all.h264'):
        os.remove('all.h264')
    with open('all.h264', 'ab') as out:
        for f in segs:
            out.write(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'seg/{f}', '-c:v', 'copy',
                                      '-bsf:v', 'h264_mp4toannexb', '-f', 'h264', '-'],
                                     capture_output=True, check=True).stdout)
    subprocess.run('ffmpeg -v error -y -r 30 -f h264 -i all.h264 -i final_audio.wav -map 0:v -map 1:a '
                   '-c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart HRSD_Ep2_final.mp4',
                   shell=True, check=True)

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'cmds': cmds(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    elif m == 'audio': audio()
    elif m == 'concat': concat()
