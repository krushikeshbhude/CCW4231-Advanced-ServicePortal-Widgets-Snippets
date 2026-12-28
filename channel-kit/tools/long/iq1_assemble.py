"""Assemble Interview #1: time scenes (iq1_slides.py PNGs) to voice blocks using whisper word timings.
Usage: python iq1_assemble.py SCENES_DIR AUDIO_DIR OUT.mp4 s01 s02 ...   (AUDIO_DIR holds sNN.wav + sNN.words.json)
Writes OUT.mp4 (1920x1080, 30 fps, AAC) + OUT.chapters.txt; scene switches at cue phrases below."""
import json, os, re, subprocess, sys
CUES = {  # scene key -> first words spoken when that scene should appear (first scene of each block starts at 0)
 "s01b": "so today", "s03b": "on load client", "s03c": "so if a client script", "s04b": "on load runs", "s04c": "on cell edit gets",
 "s05b": "because on change", "s05c": "without that line", "s06b": "in an on submit", "s07b": "g form is the form",
 "s08b": "it depends on when", "s08c": "if you need data after", "s09b": "the asynchronous way", "s09c": "so what about",
 "s10b": "it does exist", "s11b": "reverse if false means", "s12b": "actions cover", "s13b": "a ui policy runs",
 "s14b": "first check ui type", "s15b": "new client scripts run", "s16b": "three tools", "s17b": "step one",
 "s18b": "if you want to see"}
CHAP = {"s01": "Intro", "s03": "Q1 Client script or UI policy: which runs first?", "s04": "Q2 The 4 client script types",
 "s05": "Q3 Why if (isLoading) return?", "s06": "Q4 Stop a form from submitting", "s07": "Q5 g_form vs g_user",
 "s08": "Q6 g_scratchpad or GlideAjax?", "s09": "Q7 Sync vs async GlideAjax", "s10": "Q8 GlideRecord in a client script",
 "s11": "Q9 Reverse if false & On load", "s12": "Q10 UI policy actions vs Run scripts", "s13": "Q11 UI policy vs Data policy",
 "s14": "Q12 Catalog client script not running in the portal", "s15": "Q13 Isolate script & the DOM",
 "s16": "Q14 Debug a client script", "s17": "Q15 UI policy, client script, or neither?", "s18": "Recap"}
norm = lambda t: re.sub(r"[^a-z0-9 ]", " ", t.lower().replace("-", " ").replace("_", " ")).split()

def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

def times(block, scenes, words):
    """Match cues on letters only (whisper writes 'OnLoad' for 'on load'), so spacing never breaks a cue."""
    text, at = "", []
    for w in words:
        for ch in "".join(norm(w[2])):
            text += ch; at.append(w[0])
    out, pos = [0.0], 0
    for k in scenes[1:]:
        cue = "".join(norm(CUES[k]))
        i = text.find(cue, pos)
        if i < 0: raise SystemExit(f"cue not found for {k}: {CUES[k]!r}")
        out.append(max(0.0, at[i] - 0.15)); pos = i + 1
    return out

def main():
    sdir, adir, out, blocks = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    allsc = sorted(f[:-4] for f in os.listdir(sdir) if re.match(r"s\d\d[a-z]\.png$", f))
    lst, t0, chapters, wavs = [], 0.0, [], []
    for b in blocks:
        sc = [s for s in allsc if s.startswith(b)]
        wav = os.path.join(adir, b + ".wav"); D = dur(wav)
        st = times(b, sc, json.load(open(os.path.join(adir, b + ".words.json"))))
        for i, s in enumerate(sc):
            d = (st[i + 1] if i + 1 < len(st) else D) - st[i]
            lst.append(f"file '{os.path.abspath(os.path.join(sdir, s + '.png'))}'\nduration {d:.3f}")
        if b in CHAP: chapters.append(f"{int(t0 // 60)}:{int(t0 % 60):02d} {CHAP[b]}")
        wavs.append(wav); t0 += D
    lst.append(f"file '{os.path.abspath(os.path.join(sdir, sc[-1] + '.png'))}'")
    open(out + ".scenes.txt", "w").write("\n".join(lst) + "\n")
    open(out + ".audio.txt", "w").write("".join(f"file '{os.path.abspath(w)}'\n" for w in wavs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".scenes.txt",
                    "-f", "concat", "-safe", "0", "-i", out + ".audio.txt",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-tune", "stillimage",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    open(out + ".chapters.txt", "w").write("\n".join(chapters) + "\n")
    print(out, f"{t0:.1f}s"); print("\n".join(chapters))

if __name__ == "__main__": main()
