"""Cache Blender frames and composite single-word captions into the delivery picture."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920


def set_cache(key):
    directory = Path(".renders") / hashlib.sha256(key.encode()).hexdigest()[:20]
    directory.mkdir(parents=True, exist_ok=True)
    frames = Path("frames")
    if frames.is_symlink():
        frames.unlink()
    frames.symlink_to(directory, target_is_directory=True)
    for frame in frames.glob("frame-*.png"):
        # Blender skips paths it sees during an interrupted render. A partial
        # PNG can remain there if the process stopped during the write.
        with frame.open("rb") as clip:
            if frame.stat().st_size >= 12:
                clip.seek(-12, 2)
            complete = clip.read(12).endswith(b"IEND\xae\x42\x60\x82")
        if not complete:
            frame.unlink()
    count = json.loads(Path("timing.json").read_text())["frames"]
    if any(not (frames / f"frame-{i:04d}.png").is_file() for i in range(1, count+1, 2)):
        (frames / ".complete").unlink(missing_ok=True)


def timing_hash():
    return hashlib.sha256(Path("timing.json").read_bytes()).hexdigest()


def picture():
    timing = json.loads(Path("timing.json").read_text())
    fonts = [
        Path("font.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    font_path = next((p for p in fonts if p.is_file()), None)
    if font_path is None:
        raise SystemExit("Place a bold TrueType font in the run as font.ttf.")
    fonts = {}

    def font(size):
        if size not in fonts:
            fonts[size] = ImageFont.truetype(str(font_path), size)
        return fonts[size]

    captions = {}
    for shot in timing["shots"]:
        y = 980 if shot["shot"] == "label" else 1070
        for cue in shot["captions"]:
            for index in range(cue["frame"], cue["end"]):
                captions[index] = (cue["text"], index-cue["frame"], y)
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-an", "-c:v", "libx264",
               "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", "picture.tmp.mp4"]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encode:
        try:
            for index in range(timing["frames"]):
                if index % 2 == 0:
                    with Image.open(f"frames/frame-{index+1:04d}.png") as source:
                        base = source.convert("RGB").resize((W,H), Image.Resampling.LANCZOS)
                word, age, y = captions.get(index, ("", 0, 0))
                frame = base
                if word:
                    frame = base.copy()
                    draw = ImageDraw.Draw(frame)
                    chant = word == "HUSS!"
                    size = 72+max(0, 20-4*age) if chant else 72
                    while size > 12 and draw.textlength(word, font=font(size)) > W*.80:
                        size -= 4
                    draw.text((W//2, y), word, font=font(size), fill="#ffe178" if chant else "white",
                              stroke_width=5, stroke_fill="#151521", anchor="mm")
                encode.stdin.write(frame.tobytes())
        finally:
            encode.stdin.close()
        if encode.wait():
            raise SystemExit("Picture encode failed.")
    Path("picture.tmp.mp4").replace("picture.mp4")
    Path(".picture-timing").write_text(timing_hash())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("cache", "picture", "check"))
    parser.add_argument("key", nargs="?")
    args = parser.parse_args()
    if args.stage == "cache":
        set_cache(args.key)
    elif args.stage == "picture":
        picture()
    elif not Path(".picture-timing").is_file() or Path(".picture-timing").read_text() != timing_hash():
        raise SystemExit("Run picture before mixing the current timeline.")
