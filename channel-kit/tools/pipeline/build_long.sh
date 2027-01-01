#!/usr/bin/env bash
# Long video end to end: VO script -> Kokoro -> pace -> word timings -> slides -> assembled MP4 + SRT + chapters.
# Usage: build_long.sh SCRIPT.md SLIDES.py ASSEMBLE.py WORKDIR OUT_NAME
# Needs: SNS_PY (python with kokoro-onnx, faster-whisper, pillow), SNS_KOKORO (dir with kokoro-v1.0.onnx + voices-v1.0.bin)
set -euo pipefail
SCRIPT=$1 SLIDES=$2 ASM=$3 W=$4 NAME=$5
T=$(cd "$(dirname "$0")/.." && pwd); PY=${SNS_PY:-python3}
mkdir -p "$W/raw" "$W/final" "$W/scenes"
"$PY" -I "$T/pipeline/blocks.py" "$SCRIPT" "$W/blocks.json"
"$PY" -I "$T/kokoro_tts.py" "$SNS_KOKORO" "$W/raw" "$W/blocks.json"
IDS=$(python3 -c "import json;print(' '.join(json.load(open('$W/blocks.json'))))")
for b in $IDS; do "$PY" -I "$T/pipeline/pace.py" "$W/raw/$b.wav" "$W/final/$b.wav"; done
"$PY" -I "$T/pipeline/words.py" "$W/final" $IDS
"$PY" "$SLIDES" "$W/scenes"
"$PY" "$ASM" "$W/scenes" "$W/final" "$W/$NAME.mp4" $IDS
ffmpeg -hide_banner -i "$W/$NAME.mp4" -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1
