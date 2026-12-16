"""Ep 1.1 / 1.2 clip Shorts: 1080x1920 Shorts cut from KB's raw Ep 1.1 and Ep 1.2 recordings (his own voice).

Usage: python ep1_clip_shorts.py <kit_dir> <work_dir> <src_11.mp4> <src_12.mp4> <clean_11.wav> <clean_12.wav> <segs_11.jsonl> <segs_12.jsonl> [clip ...]
- Times are on the RAW recording (offset 0). clean_*.wav = source audio with highpass 80 Hz + afftdn (nf -25); loudnorm per Short.
- Same layout/pipeline as ep2_clip_shorts.py. A clip may use 'stills' (drawn 1080x1080 diagrams) instead of a screen crop.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

KIT, WORK = sys.argv[1:3]
SRCS = {'11': sys.argv[3], '12': sys.argv[4]}
AUDIOS = {'11': sys.argv[5], '12': sys.argv[6]}
SEGSS = {'11': sys.argv[7], '12': sys.argv[8]}
ONLY = sys.argv[9:]

NAVY, GREEN, AMBER, GREY, INK, LINE = (30, 39, 97), (78, 158, 95), (245, 197, 24), (107, 114, 128), (26, 26, 26), (229, 231, 235)
FONT = '/usr/share/fonts/truetype/crosextra/Carlito-'
GAP_MAX, GAP_KEEP, PAD = 0.55, 0.30, 0.12
SCREEN_Y, CAP_Y = 400, 1500
END_DUR = 2.6

CLIPS = {
    'ep11_hr_case_model': {
        'ep': '11', 'offset': 0,
        'title': ['HR case, HR service,', 'record producer?'],
        'sub': 'The whole HRSD request model in 40 seconds',
        'ranges': [(92.28, 99.88), (100.76, 106.20), (106.44, 120.02), (121.44, 135.46)],
        'crops': [(0, None)],
        'stills': [(0, 1), (100.6, 2), (106.3, 3), (121.3, 4)],
        'fix': {'exchanged': '', 'spine': 'spin'},
        'end': ['Full build:', 'HRSD Leave Request, Episode 1.1', 'HR Service + Record Producer'], 'tag': 'Ep 1.1',
    },
    'ep11_autopopulate_demo': {
        'ep': '11', 'offset': 0,
        'title': ['Auto-populate Manager', '& Location, no script'],
        'sub': "...and why Employee type won't fill",
        'ranges': [(1112.49, 1115.77), (1117.59, 1127.81), (1128.91, 1129.47), (1135.51, 1136.39),
                   (1152.09, 1153.95), (1161.70, 1162.48), (1163.26, 1165.38), (1166.08, 1167.42), (1169.82, 1177.56)],
        'crops': [(0, (0, 300, 1600)), (1150.0, (700, 400, 1760))],
        'fix': {'able': 'Abel', 'tutor': 'Tuter'},
        'end': ['Full build:', 'HRSD Leave Request, Episode 1.1', 'HR Service + Record Producer'], 'tag': 'Ep 1.1',
    },
    'ep12_console_typo': {
        'ep': '12', 'offset': 0,
        'title': ['Client script broken?', 'The console tells you'],
        'sub': 'A real bug, found in seconds',
        'ranges': [(1212.37, 1214.93), (1218.49, 1228.93), (1230.43, 1231.19), (1233.13, 1238.59),
                   (1250.20, 1251.94), (1256.06, 1257.24), (1262.86, 1264.24), (1281.77, 1289.97)],
        'crops': [(0, (750, 350, 1800)), (1221.8, (2240, 240, 1600)), (1232.9, (2940, 560, 900)), (1249.5, (100, 750, 1250)),
                  (1265.0, (750, 350, 1800))],
        'fix': {'parse': 'pareseInt', 'int': '', 'e': '"e".', 'reference,': 'ReferenceError:', 'defined': 'defined.'},
        'end': ['Full build:', 'HRSD Leave Request, Episode 1.2', 'Client Scripts + Script Include'], 'tag': 'Ep 1.2',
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
    d.text((990, 1835), 'Full video: ' + clip['tag'], font=f(32), fill=GREY, anchor='ra')
    d.polygon([(1002, 1846), (1030, 1846), (1016, 1866)], fill=AMBER)
    im.save(path)


def endcard(clip, path):
    im = Image.new('RGB', (1080, 1920), NAVY); d = ImageDraw.Draw(im)
    d.rectangle([960, 40, 990, 70], fill=AMBER); d.rectangle([1005, 40, 1035, 70], fill=GREEN)
    d.text((540, 700), clip['end'][0], font=f(56), fill=AMBER, anchor='mm')
    d.text((540, 790), clip['end'][1], font=f(58), fill='white', anchor='mm')
    d.text((540, 880), clip['end'][2], font=f(44, 'Regular'), fill=(200, 205, 225), anchor='mm')
    d.polygon([(500, 990), (580, 990), (540, 1050)], fill=AMBER)
    d.text((540, 1110), 'Related video below', font=f(42, 'Italic'), fill=AMBER, anchor='mm')
    card = Image.new('RGB', (520, 160), 'white')
    logo = Image.open(f'{KIT}/brand/logo.png').convert('RGBA'); lw = 460
    logo = logo.resize((lw, int(logo.height * lw / logo.width)))
    card.paste(logo, (30, (160 - logo.height) // 2), logo)
    im.paste(card, (280, 1400))
    im.save(path)



def draw_model(stage, path):
    """1080x1080 diagram that builds up: need -> HR case; HR case vs incident; HR service + record producer; full chain."""
    im = Image.new('RGB', (1080, 1080), (248, 249, 251)); d = ImageDraw.Draw(im)
    def box(x, y, w, h, title, sub, col, on=True):
        fill = 'white' if on else (243, 244, 246)
        d.rounded_rectangle([x, y, x + w, y + h], radius=24, fill=fill, outline=col if on else LINE, width=6)
        d.text((x + w / 2, y + h / 2 - (22 if sub else 0)), title, font=f(54), fill=NAVY if on else GREY, anchor='mm')
        if sub:
            d.text((x + w / 2, y + h / 2 + 36), sub, font=f(32, 'Italic'), fill=GREY, anchor='mm')
    def arrow(x, y1, y2, col=AMBER):
        d.rectangle([x - 6, y1, x + 6, y2 - 26], fill=col); d.polygon([(x - 26, y2 - 30), (x + 26, y2 - 30), (x, y2)], fill=col)
    if stage == 1:
        box(190, 150, 700, 170, 'Employee needs something', 'a leave, a policy question', GREEN)
        arrow(540, 340, 520)
        box(240, 540, 600, 170, 'HR case', 'one record per request', NAVY)
    elif stage == 2:
        box(80, 200, 420, 200, 'Incident', 'IT table, IT team', LINE, on=False)
        box(580, 200, 420, 200, 'HR case', 'HR table, HR team', NAVY)
        d.text((540, 300), '≈', font=f(90), fill=AMBER, anchor='mm')
        d.text((540, 560), 'Same idea.', font=f(60), fill=NAVY, anchor='mm')
        d.text((540, 650), 'Different table, different team.', font=f(46, 'Regular'), fill=GREY, anchor='mm')
    else:
        box(190, 70, 700, 200, 'HR service', 'listed in the catalog', AMBER)
        arrow(540, 285, 410)
        box(190, 420, 700, 200, 'Record producer', 'the form underneath it', GREEN, on=True)
        on = stage == 4
        arrow(540, 635, 760, AMBER if on else LINE)
        box(190, 770, 700, 200, 'HR case', 'created on Submit', NAVY, on=on)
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
    if clip.get('stills'):
        for k in sorted({n for t, n in clip['stills']}):
            draw_model(k, f'{wd}/still{k}.png')
    pieces = subintervals(W, clip['ranges'])
    # split pieces at crop-change times so each piece has one crop
    cut_times = [c[0] for c in clip['crops'][1:]] + [t for t, n in clip.get('stills', [])[1:]]
    split = []
    for a, b in pieces:
        pts = [a] + [t for t in cut_times if a < t < b] + [b]
        split += list(zip(pts, pts[1:]))
    parts, out_t, words_out = [], 0.0, []
    for i, (a, b) in enumerate(split):
        x0, y0, s = crop_for(clip, a) or (0, 0, 0)
        src = a + offset_for(clip, a); dur = b - a
        SRC, AUDIO = SRCS[clip['ep']], AUDIOS[clip['ep']]
        if clip.get('stills'):
            k = [n for t, n in clip['stills'] if a >= t][-1]
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -t {dur:.3f} -i {wd}/still{k}.png -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p {wd}/v{i:02}.mp4')
        else:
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
    for name, clip in CLIPS.items():
        if not ONLY or name in ONLY:
            W = [tuple(w) for line in open(SEGSS[clip['ep']]) for w in json.loads(line)['words']]
            build(name, clip, W)
