# Environment setup for automated runs

The "ServiceNow Simplified automation" cloud environment runs this as its setup script (as root, before each fresh session).
If a session starts without `/opt/sns-venv` or `/opt/kokoro`, run the same lines by hand.

```bash
set -e
export DEBIAN_FRONTEND=noninteractive
command -v ffmpeg >/dev/null && command -v pdftotext >/dev/null && fc-list | grep -qi carlito || { apt-get update -qq && apt-get install -y -qq ffmpeg poppler-utils fonts-crosextra-carlito; }
[ -x /opt/sns-venv/bin/python ] || python3 -m venv /opt/sns-venv
/opt/sns-venv/bin/pip install -q kokoro-onnx==0.7.0 soundfile faster-whisper pillow python-pptx numpy
mkdir -p /opt/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s /opt/kokoro/$f ] || curl -sfL -o /opt/kokoro/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
/opt/sns-venv/bin/python -c "from faster_whisper import WhisperModel; WhisperModel('small.en', device='cpu', compute_type='int8')"
```
Tested Jan 1, 2027 from an empty `/opt`: 33 s.
