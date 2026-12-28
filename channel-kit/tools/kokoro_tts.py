"""Default AI voice from Dec 28, 2026: Kokoro TTS (open source, Apache 2.0), voice am_puck (US male).
Free, local, no daily limit. Model files (not in git, ~350 MB): kokoro-v1.0.onnx + voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0  (pip install kokoro-onnx soundfile)
Usage: python kokoro_tts.py MODEL_DIR OUT_DIR blocks.json [block ...]   -> OUT_DIR/<block>.wav (48 kHz, -16 LUFS)
Description credit line: Voice: Kokoro TTS (open source, Apache 2.0)"""
import json, os, re, subprocess, sys
import soundfile as sf
from kokoro_onnx import Kokoro
VOICE, SPEED = "am_puck", 0.82          # 0.82 ≈ 140 wpm teaching pace
FIXES = {r"\bServiceNow\b": "Service-Now", r"\bHRSD\b": "H R S D", r"\bHRIS\b": "H-Ris"}  # respell for the voice; check by ear

def speak(k, text, out):
    for a, b in FIXES.items(): text = re.sub(a, b, text)
    audio, sr = k.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    tmp = out + ".raw.wav"; sf.write(tmp, audio, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "apad=pad_dur=0.5,loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", out], check=True)
    os.remove(tmp)

if __name__ == "__main__":
    mdir, odir, bfile, *ids = sys.argv[1:]
    os.makedirs(odir, exist_ok=True)
    k = Kokoro(os.path.join(mdir, "kokoro-v1.0.onnx"), os.path.join(mdir, "voices-v1.0.bin"))
    B = json.load(open(bfile))
    for i in ids or list(B):
        speak(k, B[i], os.path.join(odir, i + ".wav")); print(i, "ok")
