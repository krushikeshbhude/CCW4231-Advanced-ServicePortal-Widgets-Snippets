"""Turn a faster-whisper word-timestamp transcript (JSONL from transcribe.py) into a YouTube-ready .srt.

Usage: python make_srt.py segs.jsonl out.srt
Rules: max 2 lines x 42 chars, max 6 s per cue, min 1 s, break after sentence ends / commas / long pauses,
and fix ServiceNow terms Whisper tends to mishear (FIXES below; add to it per episode).
"""
import json, re, sys

MAX_CHARS, MAX_LINES, MAX_DUR, MIN_DUR, PAUSE = 42, 2, 6.0, 1.0, 0.6

FIXES = [  # (regex, replacement), applied to the final cue text, case-insensitive
    (r'\bservice ?now\b', 'ServiceNow'), (r'\bh ?r ?s ?d\b', 'HRSD'), (r'\bh ?r ?i ?s\b', 'HRIS'),
    (r'\bflow designer\b', 'Flow Designer'), (r'\bglide ?record\b', 'GlideRecord'), (r'\bglide ?ajax\b', 'GlideAjax'),
    (r'\bjson\b', 'JSON'), (r'\bapi\b', 'API'), (r'\brest\b(?= (api|step|message|call|integration))', 'REST'),
    (r'\bo ?auth\b', 'OAuth'), (r'\bsys ?id\b', 'sys_id'), (r'\bpdi\b', 'PDI'), (r'\bhr case\b', 'HR case'),
    (r'\b(k?r?[ui]shikesh|rishi kesh)\b', 'Krushikesh'), (r'\bmock hris\b', 'Mock HRIS'), (r'\bsap\b', 'SAP'), (r'\bworkday\b', 'Workday'), (r'\bk\.? ?b\.?\b(?=,| and| here)', 'KB'),
]


def fix(t):
    for pat, rep in FIXES:
        t = re.sub(pat, rep, t, flags=re.I)
    return re.sub(r'\s+', ' ', t).strip()


def wrap(text):
    """Greedy lines of <= MAX_CHARS; a 2-line cue is re-split near the middle so lines are balanced."""
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > MAX_CHARS:
            lines.append(cur); cur = w
        else:
            cur = f'{cur} {w}'.strip()
    lines.append(cur)
    if len(lines) == 2:
        best = None
        for i in range(1, len(words)):
            a, b = ' '.join(words[:i]), ' '.join(words[i:])
            if len(a) <= MAX_CHARS and len(b) <= MAX_CHARS:
                score = abs(len(a) - len(b)) - (8 if a.endswith(',') else 0)
                if best is None or score < best[0]:
                    best = (score, [a, b])
        if best:
            lines = best[1]
    return lines


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'


def cues(words):
    out, cur = [], []
    for st, en, w in words:
        if cur:
            text = ''.join(x[2] for x in cur + [(st, en, w)])
            too_long = len(wrap(fix(text))) > MAX_LINES
            too_slow = en - cur[0][0] > MAX_DUR
            gap = st - cur[-1][1] > PAUSE
            if too_long or too_slow or gap:
                # prefer to break after the last comma, so the cue ends on a phrase
                cut = max((i for i, x in enumerate(cur[:-1]) if x[2].strip().endswith(',') and i >= 2), default=None)
                if cut is not None and not gap:
                    out.append(cur[:cut + 1]); cur = cur[cut + 1:]
                else:
                    out.append(cur); cur = []
        cur.append((st, en, w))
        if re.search(r'[.?!]$', w.strip()) and en - cur[0][0] >= MIN_DUR:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    # glue a 1-2 word sentence tail (e.g. "runs.") back onto the previous cue when it still fits
    merged = []
    for g in out:
        if merged and len(g) <= 2 and g[0][0] - merged[-1][-1][1] < PAUSE:
            cand = merged[-1] + g
            if len(wrap(fix(''.join(x[2] for x in cand)))) <= MAX_LINES and cand[-1][1] - cand[0][0] <= MAX_DUR + 1.5:
                merged[-1] = cand
                continue
        merged.append(g)
    return merged


def main(src, dst):
    words = []
    for line in open(src):
        seg = json.loads(line)
        words += [tuple(w) for w in seg['words'] if w[2].strip()]
    groups = cues(words)
    with open(dst, 'w') as f:
        for n, g in enumerate(groups, 1):
            start, end = g[0][0], g[-1][1]
            if n < len(groups):
                end = min(max(end, start + MIN_DUR), groups[n][0][0] - 0.05)
            f.write(f'{n}\n{ts(start)} --> {ts(end)}\n' + '\n'.join(wrap(fix(''.join(w for _, _, w in g)))) + '\n\n')
    print(dst, len(groups), 'cues')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
