#!/usr/bin/env bash
# Two-pass linear loudnorm to -14 LUFS, video copied.  Usage: norm_short.sh IN.mp4 OUT.mp4
set -euo pipefail
J=$(ffmpeg -hide_banner -i "$1" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i "$1" -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:$P:linear=true" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$2"
ffmpeg -hide_banner -i "$2" -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1
