"""Check the delivery encode and make a contact sheet from decoded frames."""
import io
import json
import math
import subprocess
from pathlib import Path

from PIL import Image

timing = json.loads(Path("timing.json").read_text())
probe = subprocess.check_output([
    "ffprobe", "-v", "error", "-count_frames", "-show_entries",
    "stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,nb_read_frames,sample_rate,duration:format=duration",
    "-of", "json", "final.mp4"
])
Path("verify.json").write_bytes(probe)
streams = {stream["codec_type"]: stream for stream in json.loads(probe)["streams"]}
video, audio = streams["video"], streams["audio"]
expected = ("h264", 1080, 1920, "yuv420p", "30/1", str(timing["frames"]))
if tuple(video[key] for key in ("codec_name", "width", "height", "pix_fmt", "r_frame_rate", "nb_read_frames")) != expected:
    raise SystemExit(f"Unexpected video stream: {video}")
if (audio["codec_name"], audio["sample_rate"]) != ("aac", "48000"):
    raise SystemExit(f"Unexpected audio stream: {audio}")
if abs(float(video["duration"])-float(audio["duration"])) > .055:
    raise SystemExit("Audio and picture durations differ by more than 55 milliseconds.")
subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", "final.mp4", "-f", "null", "-"], check=True)

def contact_sheet(indices, path):
    cols, width, height, gap = min(6, len(indices)), 185, 329, 4
    rows = math.ceil(len(indices)/cols)
    sheet = Image.new("RGB", (cols*(width+gap)+gap, rows*(height+gap)+gap), "#1c2541")
    for index, frame_index in enumerate(indices):
        png = subprocess.check_output([
            "ffmpeg", "-v", "error", "-ss", str(frame_index/30), "-i", "final.mp4",
            "-frames:v", "1", "-vf", f"scale={width}:{height}", "-f", "image2pipe", "-c:v", "png", "-"
        ])
        with Image.open(io.BytesIO(png)) as frame:
            sheet.paste(frame, (gap + index%cols*(width+gap), gap + index//cols*(height+gap)))
    sheet.save(path)


shots = timing["shots"]
contact_sheet([0, *(shot["sample_frame"] for shot in shots)], "contact.png")
hits = [min(cue["frame"]+3, cue["end"]-1)
        for shot in shots if shot["beats"] for cue in shot["captions"]]
if hits:
    contact_sheet(hits, "chant-contact.png")
print(f"Verified {timing['frames']} video frames, {video['duration']} seconds, and full audio/video decode.")
