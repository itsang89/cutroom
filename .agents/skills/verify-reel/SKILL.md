---
name: verify-reel
description: Check an existing Cutroom MP4 for delivery specs, decode errors, and visible framing problems.
---

# Verify a reel

Read `CLAUDE.md`. Use the supplied MP4 and write the contact sheet in its run folder with a fresh filename. Use FFprobe to check for 1080×1920 H.264 video at 30 fps with AAC audio. Decode both streams with FFmpeg and review a nine-frame contact sheet for framing and caption readability.

Set `video` and `sheet` to the input MP4 and output PNG before running:

```bash
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,avg_frame_rate:format=duration -of json "$video"
ffmpeg -v error -xerror -i "$video" -map 0:v:0 -map 0:a:0 -f null -
duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
ffmpeg -v error -n -i "$video" -vf "fps=9/$duration,scale=270:480,tile=3x3" -frames:v 1 "$sheet"
```

Report the specs, any errors, and what you saw in the frames. Include the contact sheet path.
