"""Build the edit decision list for the Ep 2 finishing pass.

Source timeline = KB's v1 cut (ep2.mp4, 3840x2160). Output = 1920x1080 30 fps.
Each output segment: src start/end, speed, crop rect (4K coords) or None, slide png, badge.
"""
import json, glob, os
import numpy as np
from PIL import Image

R = '../ep2review'
FPS = 30
DUR = 2639.3

# ---- cuts (source seconds) ----
CUTS = [(74.3, 80.1), (181.6, 245.5), (246.55, 249.85), (259.8, 265.5), (364.0, 366.3)]

# ---- slide ranges (source) -> v4 png (None = slide unchanged, still full frame no crop) ----
SL = '../ep2slides'
SLIDES = [(0, 35.5, 1), (35.5, 63.25, 2), (63.25, 94.25, 3), (94.25, 135.75, 4), (135.75, 243.25, 5),
          (243.25, 278.5, 6), (278.5, 298.75, 7), (385.75, 392.75, 7), (582.5, 591.25, 7), (643.25, 650.0, 6), (1284.0, 1296.5, 6),
          (2506.5, 2584.5, 8), (2584.5, DUR, 9)]
CHANGED = {1, 2, 3, 5, 6, 7}

# ---- hook b-roll: output 1.3..18.4 shows these source clips (muted), audio stays 0..18.4 ----
HOOK = [(1.3, 4.6, 1364.0), (4.6, 6.4, 1743.0), (6.4, 11.2, 1781.0), (11.2, 18.4, 2462.0)]

def slide_at(t):
    for a, b, n in SLIDES:
        if a <= t < b:
            return n
    return None

# ---- per-second activity boxes from 1 fps keyframes (960x540) ----
files = sorted(glob.glob(f'{R}/k1/*.jpg'))
secs = [int(os.path.basename(f)[:-4]) / 60 for f in files]
inst = open(f'{R}/inst.txt').read()
act = {}
prev = None
for f, t in zip(files, secs):
    g = np.asarray(Image.open(f).convert('L'), np.int16)
    if prev is not None:
        d = np.abs(g - prev) > 28
        d[:34] = False          # browser tabs + URL bar
        d[528:] = False         # taskbar
        bl = d.reshape(540 // 6, 6, 960 // 6, 6).sum(axis=(1, 3)) > 3
        ys, xs = np.nonzero(bl)
        if len(xs):
            frac = bl.mean()
            act[round(t)] = (xs.min() * 6, ys.min() * 6, xs.max() * 6 + 6, ys.max() * 6 + 6, frac)
    prev = g

W2, H2 = 2560, 1440          # 1.5x zoom window (4K coords)
TOP = 130                    # never show tabs/URL bar in a zoomed shot
FULL = (0, 0, 3840, 2160)

def window_for(box):
    x0, y0, x1, y1 = [v * 4 for v in box]      # 960 -> 3840
    m = 120
    x0, y0, x1, y1 = x0 - m, y0 - m, x1 + m, y1 + m
    for ww, hh in ((W2, H2), (3200, 1800)):
        if x1 - x0 <= ww and y1 - y0 <= hh:
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            x = int(min(max(cx - ww / 2, 0), 3840 - ww))
            y = int(min(max(cy - hh / 2, TOP if hh < 2160 - TOP else 2160 - hh), 2160 - hh))
            return (x // 2 * 2, y // 2 * 2, ww, hh)
    return None

def union(a, b):
    if a is None: return b
    if b is None: return a
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))

def plan_shots(t0, t1, min_len=5.0):
    """Split screen run [t0,t1) into shots with one crop each."""
    shots = []
    s = t0
    box = None
    t = int(np.ceil(t0))
    while t < t1:
        a = act.get(t)
        if a and a[4] > 0.35:              # page load / big change: new shot, full frame first
            if t - s >= min_len or not shots:
                shots.append([s, t, box]); s, box = t, None
            box = None
            t += 1
            continue
        nb = union(box, a[:4] if a else None)
        if box is not None and window_for(nb) is None and t - s >= min_len:
            shots.append([s, t, box]); s, box = t, (a[:4] if a else None)
        else:
            box = nb
        t += 1
    shots.append([s, t1, box])
    out = []
    for a, b, bx in shots:
        if b - a <= 0:
            continue
        w = window_for(bx) if bx else None
        out.append([a, b, w or FULL])
    # merge tiny shots into previous
    merged = []
    for sh in out:
        if merged and sh[1] - sh[0] < 3.0:
            p = merged[-1]; p[1] = sh[1]; p[2] = FULL if p[2] != sh[2] else p[2]
        else:
            merged.append(sh)
    return merged

# ---- build keep ranges minus cuts ----
keep = [(0.0, DUR)]
for a, b in CUTS:
    nk = []
    for x, y in keep:
        if b <= x or a >= y: nk.append((x, y)); continue
        if x < a: nk.append((x, a))
        if b < y: nk.append((b, y))
    keep = nk

sil = [tuple(map(float, l.split())) for l in open('sil.txt') if l.strip()]

def speed_parts(x, y):
    """Split [x,y) into normal / 4x parts using silences (keep 0.6 s normal at each edge)."""
    parts, cur = [], x
    for a, b in sil:
        a2, b2 = max(a + 0.6, x), min(b - 0.6, y)
        if b2 - a2 < 2.4 or a2 < cur:
            continue
        if slide_at((a2 + b2) / 2):        # never speed up over slides
            continue
        if a2 > cur: parts.append((cur, a2, 1))
        parts.append((a2, b2, 4)); cur = b2
    if cur < y: parts.append((cur, y, 1))
    return parts

def boundaries(x, y):
    """Points where slide / instance / shot changes inside [x,y)."""
    pts = {x, y}
    for a, b, n in SLIDES:
        for p in (a, b):
            if x < p < y: pts.add(p)
    return sorted(pts)

segs = []
# hook first
for a, b, src in HOOK:
    segs.append(dict(kind='hook', src=src, dur=b - a, speed=1, audio=(a, b)))
for x, y in keep:
    for p0, p1, sp in speed_parts(x, y):
        bs = boundaries(p0, p1)
        for a, b in zip(bs, bs[1:]):
            n = slide_at((a + b) / 2)
            if n:
                if a < 18.4:                     # hook range: only 0..1.3 and 18.4.. are title slide
                    if b <= 1.3:
                        segs.append(dict(kind='slide', src=a, dur=b - a, speed=1, slide=n)); continue
                    if a < 1.3:
                        segs.append(dict(kind='slide', src=a, dur=1.3 - a, speed=1, slide=n))
                    a = max(a, 18.4)
                    if a >= b: continue
                segs.append(dict(kind='slide', src=a, dur=b - a, speed=sp, slide=n))
            else:
                for s0, s1, crop in plan_shots(a, b):
                    i = inst[min(int(s0 + 0.5), len(inst) - 1)]
                    if i == '?':
                        i = next((inst[j] for j in range(int(s0), 0, -1) if inst[j] in 'AB'), 'A')
                    segs.append(dict(kind='screen', src=s0, dur=s1 - s0, speed=sp, crop=crop, inst=i))

# hook clip crops
for s in segs:
    if s['kind'] == 'hook':
        box = None
        for t in range(int(s['src']), int(s['src'] + s['dur']) + 1):
            a = act.get(t)
            if a and a[4] < 0.35: box = union(box, a[:4])
        s['crop'] = (window_for(box) if box else None) or FULL
        s['inst'] = inst[int(s['src'])] if inst[int(s['src'])] in 'AB' else 'A'

hk=[s for s in segs if s['kind']=='hook']; rest=[s for s in segs if s['kind']!='hook']
segs=rest[:1]+hk+rest[1:]
# quantise to whole output frames
t_out = 0
for s in segs:
    n = max(1, round(s['dur'] / s['speed'] * FPS))
    s['frames'] = n
    s['out'] = t_out
    t_out += n / FPS
json.dump(segs, open('edl.json', 'w'), indent=0)
print(len(segs), 'segments, output', f"{t_out/60:.1f} min",
      ' sped:', round(sum(s['dur'] for s in segs if s['speed'] == 4)), 's src',
      ' zoomed:', round(sum(s['frames'] for s in segs if s.get('crop') and s['crop'] != FULL) / FPS / 60, 1), 'min',
      ' full-screen demo:', round(sum(s['frames'] for s in segs if s.get('crop') == FULL) / FPS / 60, 1), 'min')
