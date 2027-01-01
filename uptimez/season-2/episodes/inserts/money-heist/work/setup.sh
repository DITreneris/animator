#!/bin/bash
# The code of films 2 to 5 uses fixed paths. This links them to this checkout.   bash work/setup.sh
set -e; W=$(cd "$(dirname "$0")" && pwd); R=$(cd "$W/../../../../../.." && pwd)
L(){ if [ -e "$2" ] && [ "$(readlink -f "$2")" != "$(readlink -f "$1")" ]; then echo "STOP: $2 already exists and is something else"; exit 1; fi; mkdir -p "$(dirname "$2")"; ln -sfn "$1" "$2"; echo "$2 -> $1"; }
[ "$R" = /home/claude/animator ] || L "$R" /home/claude/animator
L "$W" /home/claude/ag/heist
python3 -c "import cv2,numpy,cairo,scipy,soundfile" && command -v ffmpeg >/dev/null && echo "python packages and ffmpeg: ok"
ls /home/claude/models/kokoro/kokoro-v1.0.int8.onnx /home/claude/models/kokoro/voices-v1.0.bin 2>/dev/null || echo "Kokoro models missing in /home/claude/models/kokoro: needed for the sound scripts and for new stand-in voices"
