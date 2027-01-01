"""Transcribe finished files to check the voice against the script.  Usage: python transcribe.py FILE.mp4 ..."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
for f in sys.argv[1:]:
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    print('==', f.split('/')[-1]); print(' '.join(s.text.strip() for s in m.transcribe(a, beam_size=5)[0]))
