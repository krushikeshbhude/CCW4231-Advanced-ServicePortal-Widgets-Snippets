"""Ep 2 clip Shorts: 1080x1920 Shorts cut from KB's recorded Ep 2 (his own voice).

Usage: python ep2_clip_shorts.py <kit_dir> <work_dir> <src_4k.mp4> <final_audio.wav> <segs.jsonl> [clip ...]
- Times below are on the FINAL Ep 2 timeline (HRSD_Ep2_final.mp4); OFFSETS map them to the 4K source
  (from the finishing-pass EDL; each kept range sits in a speed-1 section; per-range offsets where the EDL changes).
- Audio comes from the cleaned final mix (−14 LUFS chain), video from the 4K source (sharp crops).
- Each clip = word ranges (kept speech). Gaps between words > GAP_MAX are shortened to GAP_KEEP (jump cut).
- Layout (PPT style): white, title band, 1080x1080 screen crop, burned captions, logo, end card.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

KIT, WORK, SRC, AUDIO, SEGS = sys.argv[1:6]
ONLY = sys.argv[6:]
NAVY, GREEN, AMBER, GREY, INK, LINE = (30, 39, 97), (78, 158, 95), (245, 197, 24), (107, 114, 128), (26, 26, 26), (229, 231, 235)
FONT = '/usr/share/fonts/truetype/crosextra/Carlito-'
GAP_MAX, GAP_KEEP, PAD = 0.55, 0.30, 0.12
SCREEN_Y, CAP_Y = 400, 1500
END_DUR = 2.6

CLIPS = {
    'short1_awaiting_acceptance': {
        'offset': 192.93,
        'title': ['Approved, but the HR case', "won't close?"],
        'sub': 'Stuck in Awaiting Acceptance? One case option',
        'ranges': [(1659.17, 1662.63), (1668.30, 1681.08), (1681.86, 1688.10), (1689.26, 1693.66),
                   (1697.62, 1699.34), (1700.84, 1702.60), (1704.76, 1707.04)],
        'crops': [(0, (1900, 240, 1400)), (1681.5, (1700, 300, 1900)), (1688.8, (1900, 500, 1400))],
        'fix': {'date.': 'State.'},
        'end': ['Full build:', 'HRSD Leave Request, Episode 2'],
    },
    'short2_flow_executions': {
        'offset': 180.4,
        'title': ['Which flow run belongs', 'to this HR case?'],
        'sub': 'Executions + the Source record column',
        'ranges': [(1455.06, 1466.16), (1469.36, 1472.68), (1474.82, 1480.52), (1488.23, 1488.25),
                   (1492.67, 1494.35), (1497.46, 1509.80)],
        'crops': [(0, (0, 240, 1600)), (1459.8, (2440, 240, 1400)), (1469.0, (0, 240, 1800)),
                  (1474.5, (2440, 240, 1400)), (1479.0, (970, 240, 1900)), (1495.0, (200, 240, 1950)),
                  (1500.5, (0, 300, 1700))],
        'fix': {'Drive': 'Drag', 'Letting': ''},
        'end': ['Full build:', 'HRSD Leave Request, Episode 2'],
    },
    'short3_record_producer_mapping': {
        'offset': {(1300, 1320): 160.85, (1760, 1800): 209.3},
        'title': ['Variable not reaching', 'the HR case?'],
        'sub': '2 ways to map a record producer variable',
        'ranges': [(1303.56, 1315.74), (1773.42, 1789.73), (1792.97, 1795.61), (1797.29, 1797.81)],
        'crops': [(0, (300, 240, 1500)), (1773.0, (700, 500, 1600)), (1792.5, (150, 240, 1800))],
        'fix': {},
        'code': (1774.66, 1789.73, 'current.opened_for = producer.subject_person'),
        'end': ['Full build:', 'HRSD Leave Request, Episode 2'],
    },
    'short4_trigger_condition': {
        'offset': 98.57,
        'title': ['Flow firing for every', 'HR case?'],
        'sub': 'Add the HR service condition to the trigger',
        'ranges': [(659.1, 664.8), (666.5, 672.0), (676.1, 681.6), (689.1, 693.8), (694.9, 700.9), (701.3, 707.9)],
        'crops': [(0, (0, 240, 1700)), (676.0, (0, 300, 1700)), (701.0, (400, 400, 1760))],
        'fix': {'HRST.': 'HRSD.', 'HRST': 'HRSD'},
        'end': ['Full build:', 'HRSD Leave Request, Episode 2'],
    },
    'short5_impersonate_approver': {
        'offset': {(1511.6, 1533.0): 180.4, (1534.3, 1542.8): 183.77, (1543.9, 1597.6): 186.87},
        'title': ['Test the approval as', 'the real approver'],
        'sub': 'Impersonate the manager, approve in the portal',
        'ranges': [(1514.6, 1520.9), (1522.2, 1532.1), (1535.6, 1541.7), (1544.4, 1550.7), (1591.3, 1596.74)],
        'crops': [(0, (0, 500, 1660)), (1522.0, (2160, 240, 1680)), (1527.5, (1000, 200, 1800)),
                  (1535.0, (1400, 240, 1920)), (1591.0, (1300, 300, 1860))],
        'fix': {},
        'end': ['Full build:', 'HRSD Leave Request, Episode 2'],
    },
}


def f(size, w='Bold'):
    return ImageFont.truetype(FONT + w + '.ttf', size)


def run(cmd):
    subprocess.run(cmd, shell=True, check=True)


def words_in(W, a, b):
    return [w for w in W if a - 0.01 <= w[0] <= b + 0.01]


def subintervals(W, ranges):
    """Kept pieces on the final timeline, with long word gaps shortened."""
    out = []
    for a, b in ranges:
        ws = words_in(W, a, b)
        cur_a = ws[0][0] - PAD
        for prev, nxt in zip(ws, ws[1:]):
            if nxt[0] - prev[1] > GAP_MAX:
                out.append((cur_a, prev[1] + GAP_KEEP / 2))
                cur_a = nxt[0] - GAP_KEEP / 2
        out.append((cur_a, ws[-1][1] + PAD))
    return out


def offset_for(clip, t):
    o = clip['offset']
    if isinstance(o, dict):
        return next(v for (lo, hi), v in o.items() if lo <= t <= hi)
    return o


def crop_for(clip, t):
    c = clip['crops'][0][1]
    for start, spec in clip['crops']:
        if t >= start:
            c = spec
    return c


def template(clip, path):
    im = Image.new('RGB', (1080, 1920), 'white'); d = ImageDraw.Draw(im)
    d.rectangle([960, 40, 990, 70], fill=AMBER); d.rectangle([1005, 40, 1035, 70], fill=GREEN)
    d.text((60, 52), 'HRSD · LEAVE REQUEST SERIES', font=f(30), fill=GREY)
    y = 115
    for ln in clip['title']:
        d.text((60, y), ln, font=f(68), fill=NAVY); y += 80
    d.rectangle([60, y + 14, 200, y + 22], fill=GREEN); d.rectangle([210, y + 14, 270, y + 22], fill=AMBER)
    d.text((290, y), clip['sub'], font=f(34, 'Italic'), fill=GREY)
    d.rectangle([0, SCREEN_Y - 4, 1080, SCREEN_Y + 1084], fill=LINE)
    logo = Image.open(f'{KIT}/brand/logo.png').convert('RGBA'); lw = 260
    logo = logo.resize((lw, int(logo.height * lw / logo.width)))
    im.paste(logo, (60, 1810), logo)
    d.text((990, 1835), 'Full video: Ep 2', font=f(32), fill=GREY, anchor='ra')
    d.polygon([(1002, 1846), (1030, 1846), (1016, 1866)], fill=AMBER)
    im.save(path)


def endcard(clip, path):
    im = Image.new('RGB', (1080, 1920), NAVY); d = ImageDraw.Draw(im)
    d.rectangle([960, 40, 990, 70], fill=AMBER); d.rectangle([1005, 40, 1035, 70], fill=GREEN)
    d.text((540, 700), clip['end'][0], font=f(56), fill=AMBER, anchor='mm')
    d.text((540, 790), clip['end'][1], font=f(58), fill='white', anchor='mm')
    d.text((540, 880), 'Manager Approval in Flow Designer', font=f(44, 'Regular'), fill=(200, 205, 225), anchor='mm')
    d.polygon([(500, 990), (580, 990), (540, 1050)], fill=AMBER)
    d.text((540, 1110), 'Related video below', font=f(42, 'Italic'), fill=AMBER, anchor='mm')
    card = Image.new('RGB', (520, 160), 'white')
    logo = Image.open(f'{KIT}/brand/logo.png').convert('RGBA'); lw = 460
    logo = logo.resize((lw, int(logo.height * lw / logo.width)))
    card.paste(logo, (30, (160 - logo.height) // 2), logo)
    im.paste(card, (280, 1400))
    im.save(path)


def caption_groups(words):
    """words: (t0, t1, text) on the OUTPUT timeline -> cues of <= 2 lines x 24 chars."""
    cues, cur = [], []
    for w in words:
        txt = ' '.join(x[2] for x in cur + [w])
        if cur and (len(wrap2(txt)) > 2 or w[0] - cur[-1][1] > 0.6 or w[1] - cur[0][0] > 3.2):
            cues.append(cur); cur = []
        cur.append(w)
        if w[2].rstrip().endswith(('.', '?', '!')) and len(' '.join(x[2] for x in cur)) > 12:
            cues.append(cur); cur = []
    if cur:
        cues.append(cur)
    return cues


def wrap2(text, n=24):
    ws, lines, cur = text.split(), [], ''
    for w in ws:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines.append(cur)
    return lines


def ass_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f'{int(h)}:{int(m):02}:{s:05.2f}'


def build(name, clip, W):
    wd = f'{WORK}/{name}'; os.makedirs(wd, exist_ok=True)
    pieces = subintervals(W, clip['ranges'])
    # split pieces at crop-change times so each piece has one crop
    cut_times = [c[0] for c in clip['crops'][1:]]
    split = []
    for a, b in pieces:
        pts = [a] + [t for t in cut_times if a < t < b] + [b]
        split += list(zip(pts, pts[1:]))
    parts, out_t, words_out = [], 0.0, []
    for i, (a, b) in enumerate(split):
        x0, y0, s = crop_for(clip, a)
        src = a + offset_for(clip, a); dur = b - a
        run(f'ffmpeg -v error -y -ss {src:.3f} -i "{SRC}" -t {dur:.3f} -vf "crop={s}:{s}:{x0}:{y0},scale=1080:1080:flags=lanczos,fps=30" '
            f'-an -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p {wd}/v{i:02}.mp4')
        fd = min(0.012, dur / 4)
        run(f'ffmpeg -v error -y -ss {a:.3f} -i "{AUDIO}" -t {dur:.3f} -af "afade=t=in:d={fd},afade=t=out:st={dur - fd:.3f}:d={fd}" '
            f'-ar 48000 -ac 2 {wd}/a{i:02}.wav')
        for w in W:
            if a <= w[0] and w[1] <= b + 0.05:
                words_out.append((out_t + w[0] - a, out_t + min(w[1], b) - a, w[2].strip(), w[0]))
        parts.append(i); out_t += dur
    # captions (with per-clip fixes and an optional code line)
    fixed = []
    code = clip.get('code')
    code_done = False
    for t0, t1, txt, orig in words_out:
        if code and code[0] - 0.01 <= orig <= code[1] + 0.01:
            if not code_done:
                span = [w for w in words_out if code[0] - 0.01 <= w[3] <= code[1] + 0.01]
                fixed.append((span[0][0], span[-1][1], code[2], 'code')); code_done = True
            continue
        txt = clip['fix'].get(txt, txt)
        if txt:
            fixed.append((t0, t1, txt, 'w'))
    ass = [
        '[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', '',
        '[V4+ Styles]',
        'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, '
        'StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
        'Style: Cap,Carlito,66,&H0061271E,&H0061271E,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1',
        'Style: Code,DejaVu Sans Mono,40,&H0061271E,&H0061271E,&H00D9F3FB,&H00D9F3FB,1,0,0,0,100,100,0,0,3,14,0,5,40,40,0,1',
        '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    words = [x for x in fixed if x[3] == 'w']
    groups = caption_groups([(a, b, t) for a, b, t, _ in words])
    codes = [(a, b) for a, b, t, k in fixed if k == 'code']
    for gi, cue in enumerate(groups):
        text = '\\N'.join(wrap2(' '.join(w[2] for w in cue)))
        end = cue[-1][1] + 0.25
        nxt = [groups[gi + 1][0][0]] if gi + 1 < len(groups) else []
        nxt += [a for a, b in codes if a > cue[0][0]]
        if nxt:
            end = min(end, min(nxt) - 0.02)
        ass.append(f'Dialogue: 0,{ass_time(cue[0][0])},{ass_time(end)},Cap,,0,0,0,,{{\\pos(540,{CAP_Y + 130})}}{text}')
    for a, b, t, k in fixed:
        if k == 'code':
            ass.append(f'Dialogue: 0,{ass_time(a)},{ass_time(b + 0.4)},Code,,0,0,0,,{{\\pos(540,{CAP_Y + 130})}}{t}')
    open(f'{wd}/cap.ass', 'w').write('\n'.join(ass) + '\n')
    template(clip, f'{wd}/bg.png'); endcard(clip, f'{wd}/end.png')
    n = len(parts)
    vin = ' '.join(f'-i {wd}/v{i:02}.mp4' for i in parts); ain = ' '.join(f'-i {wd}/a{i:02}.wav' for i in parts)
    vcat = ''.join(f'[{i}:v]' for i in range(n)); acat = ''.join(f'[{n + i}:a]' for i in range(n))
    run(f'ffmpeg -v error -y {vin} {ain} -filter_complex "{vcat}concat=n={n}:v=1:a=0[v];{acat}concat=n={n}:v=0:a=1[a]" '
        f'-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a pcm_s16le {wd}/screen.mkv')
    body = out_t
    run(f'ffmpeg -v error -y -loop 1 -framerate 30 -t {body:.3f} -i {wd}/bg.png -i {wd}/screen.mkv '
        f'-loop 1 -framerate 30 -t {END_DUR} -i {wd}/end.png -f lavfi -t {END_DUR} -i anullsrc=r=48000:cl=stereo '
        f'-filter_complex "[0:v][1:v]overlay=0:{SCREEN_Y},ass={wd}/cap.ass:fontsdir=/usr/share/fonts/truetype/crosextra,format=yuv420p[b];'
        f'[2:v]format=yuv420p,fade=t=in:d=0.25[e];[b][1:a][e][3:a]concat=n=2:v=1:a=1[v][a0];'
        f'[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[v]" -map "[a]" -r 30 -c:v libx264 -preset medium -crf 18 '
        f'-pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart {WORK}/{name}.mp4')
    print(name, f'{body + END_DUR:.1f}s', len(split), 'pieces')


if __name__ == '__main__':
    W = [tuple(w) for line in open(SEGS) for w in json.loads(line)['words']]
    for name, clip in CLIPS.items():
        if not ONLY or name in ONLY:
            build(name, clip, W)
