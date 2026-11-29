#!/bin/bash
# Render + verify a built run folder. Chromium needs to run outside the Claude sandbox.
# Usage: workflows/finance-reel/render.sh runs/finance-reel/<run-id>
set -euo pipefail
cd "$1"
export PATH="$HOME/.nvm/versions/node/v26.13.1/bin:$PATH"
HF="${HF:-$(ls -d ~/.npm/_npx/*/node_modules/.bin/hyperframes | head -1)}"
"$HF" render . -o raw.mp4 --fps 30 -q high > render.log 2>&1
# loudness to -14 LUFS, enforce the delivery format
ffmpeg -v error -y -i raw.mp4 -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 18 -pix_fmt yuv420p -r 30 \
  -af "loudnorm=I=-14:TP=-1.5" -c:a aac -b:a 192k -ar 48000 final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate:format=duration -of compact final.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4)
ffmpeg -v error -y -i final.mp4 -vf "fps=12/$D,scale=270:480,tile=6x2:padding=4:color=0x676767" -frames:v 1 contact.png
echo "ok: $1/final.mp4"
