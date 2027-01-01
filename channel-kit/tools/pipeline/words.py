"""Word timings for paced VO blocks: DIR/sNN.wav -> DIR/sNN.words.json (faster-whisper small.en).  Usage: python words.py DIR s01 s02 ..."""
import sys, subprocess, json, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
d = sys.argv[1]
for i in sys.argv[2:]:
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{d}/{i}.wav', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(a, beam_size=5, word_timestamps=True, initial_prompt="ServiceNow, GlideRecord, GlideAjax, g_form, OAuth, HRSD, UI policy")
    w = [[x.start, x.end, x.word] for s in segs for x in s.words]
    json.dump(w, open(f'{d}/{i}.words.json', 'w')); print(i, len(w), 'words')
