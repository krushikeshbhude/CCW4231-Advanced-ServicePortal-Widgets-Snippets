# Environment setup for automated runs

The "ServiceNow Simplified automation" cloud environment runs this as its setup script (as root, before each fresh session).
If a session starts without `/opt/sns-venv` or `/opt/kokoro`, run the same lines by hand.

```bash
set -e
export DEBIAN_FRONTEND=noninteractive HF_HUB_DISABLE_XET=1
command -v ffmpeg >/dev/null && command -v pdftotext >/dev/null && fc-list | grep -qi carlito || { apt-get update -qq && apt-get install -y -qq ffmpeg poppler-utils fonts-crosextra-carlito; }
[ -x /opt/sns-venv/bin/python ] || python3 -m venv /opt/sns-venv
/opt/sns-venv/bin/pip install -q kokoro-onnx==0.7.0 soundfile faster-whisper pillow python-pptx numpy
mkdir -p /opt/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s /opt/kokoro/$f ] || curl -sfL -o /opt/kokoro/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
/opt/sns-venv/bin/python -c "from faster_whisper import WhisperModel; WhisperModel('small.en', device='cpu', compute_type='int8')"
```
Tested Jan 1, 2027 from an empty `/opt`: 33 s.

## What is configured (Jan 1, 2027)
- Cloud environment **ServiceNow Simplified automation** (personal): setup script above; network limited to package registries +
  github.com, release-assets/objects.githubusercontent.com, huggingface.co + its CDNs, downloads.docs.servicenow.com,
  www.servicenow.com, www.youtube.com. If a run fails on a blocked host, KB adds that host in the environment's settings.
- Scheduled task **ServiceNow Simplified weekly content run**: every Saturday 9:41 AM IST, fresh session in that environment,
  push notification when done. Pause, edit or delete it in the scheduled tasks list on claude.ai.

## Jan 2, 2027 fix
The first run failed in setup: Whisper's download used the blocked host `cas-server.xethub.hf.co`. Now:
- Environment **ServiceNow Simplified automation v2** (the first environment is no longer used) adds `cas-server.xethub.hf.co`,
  `transfer.xethub.hf.co`, `cdn-lfs-us-1.hf.co`, sets `HF_HUB_DISABLE_XET=1`, retries the Whisper download 3 times and no longer
  fails the whole session if it can't (the run downloads it later).
- The weekly task was recreated on v2 (same name, Saturday 9:41 AM IST); the old one is turned off.
