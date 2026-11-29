"""Composite a photographic football presser from an independent portrait and timed speech."""
import argparse
from array import array
from bisect import bisect_right
import json
import math
from pathlib import Path
import subprocess
import wave

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

FONT = Path(__file__).resolve().parents[2] / "tools/fonts/NotoSansHK.ttf"
WIDTH, HEIGHT, FPS = 720, 1280, 30
SHOT_TOP = 244


def font(size, weight=750):
    result = ImageFont.truetype(str(FONT), size)
    result.set_variation_by_axes([weight])
    return result


def background(timeline):
    canvas = Image.new("RGB", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(canvas)
    for y in range(HEIGHT):
        light = math.exp(-((y - 535) / 480) ** 2)
        draw.line((0, y, WIDTH, y), fill=(round(9 + 14 * light), round(11 + 15 * light), round(15 + 21 * light)))
    for row in range(6):
        y = 273 + row * 124
        for x in range(42 - 107 * (row % 2), 836, 213):
            draw.rounded_rectangle((x - 93, y - 32, x + 93, y + 32), radius=7, fill="#20232b")
            draw.line((x - 79, y - 19, x - 79, y + 19), fill="#a45153", width=4)
            draw.text((x - 65, y - 8), timeline["club"], font=font(18), fill="#c8c3c3", anchor="lm")
            draw.text((x - 65, y + 14), "THE POST-MATCH ROOM", font=font(10), fill="#a0999a", anchor="lm")
    canvas = canvas.filter(ImageFilter.GaussianBlur(1.7))
    draw = ImageDraw.Draw(canvas)
    draw.text((51, 169), f"{timeline['name']}  賽後記者會", font=font(26), fill="#eee8e7", anchor="lm")
    draw.text((667, 169), "AI 虛構／惡搞", font=font(19), fill="#e9a4a2", anchor="rm")
    draw.line((51, 199, 669, 199), fill="#605050", width=1)
    return canvas


def plush():
    image = Image.new("RGBA", (135, 155))
    d = ImageDraw.Draw(image)
    d.ellipse((7, 128, 126, 150), fill=(0, 0, 0, 110))
    d.ellipse((32, 77, 103, 143), fill="#977358")
    for box in [(26, 22, 52, 50), (83, 21, 108, 47), (24, 119, 59, 143), (78, 119, 113, 143)]:
        d.ellipse(box, fill="#bc9972", outline="#826346", width=2)
    d.ellipse((29, 37, 106, 105), fill="#bd9466", outline="#826346", width=2)
    d.ellipse((46, 66, 89, 96), fill="#dfba94")
    d.ellipse((48, 62, 57, 72), fill="#2f2723")
    d.ellipse((77, 62, 86, 72), fill="#2f2723")
    d.ellipse((62, 73, 74, 81), fill="#514139")
    d.arc((59, 77, 78, 89), 6, 170, fill="#644938", width=2)
    d.rounded_rectangle((36, 93, 101, 107), radius=5, fill="#933d41")
    d.rounded_rectangle((68, 100, 79, 126), radius=3, fill="#a24b4d")
    noise = Image.effect_noise(image.size, 20).convert("L")
    texture = ImageOps.colorize(noise, "#594433", "#d5ae82")
    result = Image.blend(image.convert("RGB"), texture, 0.08).convert("RGBA")
    result.putalpha(image.getchannel("A"))
    return result.filter(ImageFilter.GaussianBlur(0.48))


def microphone(timeline):
    image = Image.new("RGBA", (160, 162))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((69, 51, 90, 161), radius=6, fill="#202023")
    draw.rounded_rectangle((48, 0, 111, 87), radius=28, fill="#25252b", outline="#464448", width=3)
    for y in range(14, 58, 4):
        draw.line((58, y, 101, y), fill="#38383e")
    draw.rounded_rectangle((15, 68, 145, 115), radius=4, fill="#e7e3df")
    draw.text((80, 91), timeline["club"], font=font(19), fill="#351f24", anchor="mm")
    return image


def portrait(config):
    size = tuple(config["size"])
    tw, th = config["trace_size"]
    cutout = ImageOps.exif_transpose(Image.open(config["path"])).resize(size, Image.Resampling.LANCZOS).convert("RGBA")
    mask = Image.new("L", size)
    ImageDraw.Draw(mask).polygon([(x * size[0] / tw, y * size[1] / th) for x, y in config["outline"]], fill=255)
    mask = mask.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.44))
    matte = mask.load()
    for y in range(size[1]):
        if y < size[1] * .77:
            continue
        fade = min(1, (size[1] - y) / 45)
        for x in range(size[0]):
            feather = min(1, min(x, size[0] - 1 - x) / 20)
            matte[x, y] = round(matte[x, y] * fade * feather)
    cutout.putalpha(mask)
    return cutout


def morph_map(width, height, radius_x, radius_y, sx, sy):
    """Build an inverse mesh with a feathered displacement that is zero at the crop edge."""
    cx, cy = width // 2, height // 2

    def point(x, y):
        dx, dy = x - cx, y - cy
        x_taper = max(0, 1 - (dx / radius_x) ** 2)
        y_taper = max(0, 1 - (dy / radius_y) ** 2)
        influence = (x_taper * y_taper) ** 2
        return x + dx * (1 / sx - 1) * influence, y + dy * (1 / sy - 1) * influence

    mesh = []
    for y in range(0, height, 4):
        for x in range(0, width, 4):
            r, b = min(width, x + 4), min(height, y + 4)
            quad = (*point(x, y), *point(x, b), *point(r, b), *point(r, y))
            mesh.append(((x, y, r, b), quad))
    return mesh


def face_patches(image, config, key, shapes):
    tw, th = config["trace_size"]
    x, y, rx, ry = config[key]
    x, rx = round(x * image.width / tw), round(rx * image.width / tw)
    y, ry = round(y * image.height / th), round(ry * image.height / th)
    rx += 15
    ry += 13
    box = (x - rx, y - ry, x + rx, y + ry)
    original = image.crop(box)
    patches = [
        original.transform(original.size, Image.Transform.MESH,
                           morph_map(*original.size, rx - 3, ry - 3, sx, sy),
                           Image.Resampling.BICUBIC)
        for sx, sy in shapes
    ]
    return box[:2], patches


def raw_performance(path, frame_count):
    process = subprocess.Popen([
        "ffmpeg", "-v", "error", "-i", str(path), "-an", "-vf",
        f"scale={WIDTH}:{WIDTH}:force_original_aspect_ratio=increase,crop={WIDTH}:{WIDTH},fps={FPS}",
        "-frames:v", str(frame_count), "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
    ], stdout=subprocess.PIPE)
    with process.stdout:
        for _ in range(frame_count):
            frame = process.stdout.read(WIDTH * WIDTH * 3)
            if len(frame) != WIDTH * WIDTH * 3:
                raise ValueError("The talking-head performance must cover the whole speech track.")
            yield Image.frombytes("RGB", (WIDTH, WIDTH), frame)
    if process.wait():
        raise ValueError("Could not decode the talking-head performance.")


def render(directory, config, performance):
    timeline = json.loads((directory / "timeline.json").read_text())
    with wave.open(str(directory / "speech.wav"), "rb") as track:
        samples = array("h")
        samples.frombytes(track.readframes(track.getnframes()))
        rate = track.getframerate()
    frames = math.ceil(len(samples) * FPS / rate)
    base = background(timeline)
    mascot, mic = plush(), microphone(timeline)
    if performance:
        motion = raw_performance(performance, frames)
    else:
        cutout = portrait(config)
        mouth_xy, mouth = face_patches(cutout, config, "mouth", [
            (1.01, 0.48), (1.0, 0.66), (1.03, 0.87), (1.02, 1.0),
            (0.98, 1.11), (0.92, 1.23), (0.87, 1.36), (0.82, 1.48),
        ])
        eyes = [face_patches(cutout, config, key, [(1, 1), (1, 0.64), (1, 0.46)])
                for key in ("left_eye", "right_eye")]

    captions, syllables = timeline["captions"], timeline["syllables"]
    caption_starts = [phrase[0] for phrase in captions]
    syllable_starts = [syllable[0] for syllable in syllables]
    title_font = font(37, 850)
    output = directory / "presser.mp4"
    temp = output.with_name("presser.rendering.mp4")
    command = [
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "pipe:0", "-i", str(directory / "speech.wav"),
        "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-16:TP=-1.5:LRA=8",
        "-c:a", "aac", "-ar", "48000", "-movflags", "+faststart", str(temp),
    ]
    level = 0
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for index in range(frames):
            time = index / FPS
            frame = base.copy()
            if performance:
                frame.paste(next(motion), (0, SHOT_TOP))
            else:
                phase = bisect_right(syllable_starts, time) - 1
                voiced = phase >= 0 and time <= syllables[phase][1]
                at = round(time * rate)
                window = samples[max(0, at - 360):at + 360]
                rms = math.sqrt(sum(sample ** 2 for sample in window) / max(1, len(window)))
                target = min(7, max(0, (rms - 220) / 545)) if voiced else 0
                level += (target - level) * 0.73
                head = cutout.copy()
                head.paste(mouth[round(level)], mouth_xy)
                blink = abs((time + 2.32) % 3.75 - 1.875)
                if blink < 0.114:
                    for eye_xy, eye in eyes:
                        head.paste(eye[2 if blink < 0.05 else 1], eye_xy)
                head = head.rotate(math.sin(time * 1.26) * 0.78, Image.Resampling.BICUBIC)
                dx = round(5 * math.sin(time * 0.89))
                dy = round(2.5 * math.sin(time * 1.95))
                x, y = config["position"]
                frame.paste(head, (x + dx, SHOT_TOP + y + dy), head)
                frame.paste(mascot, (458, SHOT_TOP + 391), mascot)
                frame.paste(mic, (269, SHOT_TOP + 523), mic)

            draw = ImageDraw.Draw(frame)
            at = bisect_right(caption_starts, time) - 1
            if at >= 0 and time < captions[at][1] + 0.12:
                draw.text((WIDTH // 2, SHOT_TOP + 653), captions[at][2], font=title_font,
                          anchor="mm", fill="white", stroke_width=3, stroke_fill="#0a080a")
            encoder.stdin.write(frame.tobytes())
        if performance:
            next(motion, None)
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg render failed")
    temp.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    visual = parser.add_mutually_exclusive_group(required=True)
    visual.add_argument("--portrait", type=Path, help="JSON photo, matte, and alignment description")
    visual.add_argument("--performance", type=Path, help="Custom talking-head footage aligned to speech.wav")
    parser.add_argument("--image", type=Path, help="Override the source image in the portrait JSON")
    args = parser.parse_args()
    if args.image and not args.portrait:
        parser.error("--image requires --portrait")
    config = None
    if args.portrait:
        config = json.loads(args.portrait.read_text())
        config["path"] = args.image or args.portrait.parent / config["image"]
    render(args.output, config, args.performance)


if __name__ == "__main__":
    main()
