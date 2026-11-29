#!/bin/bash
# Render + verify. Chromium needs to run outside the Claude sandbox.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.nvm/versions/node/v26.13.1/bin:$PATH"
HF="${HF:-$(ls -d ~/.npm/_npx/*/node_modules/.bin/hyperframes | head -1)}"
"$HF" render . -o final.mp4 --fps 30 -q high > render.log 2>&1
ffprobe -v error -show_entries stream=codec_name,codec_type,width,height,avg_frame_rate,nb_frames,sample_rate:format=duration -of json final.mp4 > ffprobe.json
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4)
ffmpeg -hide_banner -loglevel error -y -i final.mp4 -vf "fps=9/$D,scale=360:640,tile=3x3:padding=4:margin=4:color=0x676767" -frames:v 1 contact.png
ffmpeg -hide_banner -i final.mp4 -af volumedetect -vn -f null - 2> audio-check.log
tail -3 render.log; cat ffprobe.json; grep -E "mean_volume|max_volume" audio-check.log
