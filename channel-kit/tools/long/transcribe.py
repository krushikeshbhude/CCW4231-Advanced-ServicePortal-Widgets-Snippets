import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
pcm = subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(audio, beam_size=5, vad_filter=True, word_timestamps=True,
    initial_prompt="ServiceNow, HRSD, HRIS, Flow Designer, Ask for Approval, HR Total Rewards, record producer, Instance A, Instance B, Mock HRIS, KB, ServiceNow Simplified")
import json
with open(out,'w') as f:
    for s in segs:
        f.write(json.dumps({'start':s.start,'end':s.end,'text':s.text,'words':[[w.start,w.end,w.word] for w in (s.words or [])]})+'\n'); f.flush()
print('done')
