"""Render a green seven-segment pager display as an RGBA PNG or MOV."""
import argparse
import math
from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageDraw


def ffmpeg():
    binary = shutil.which("ffmpeg")
    if binary:
        return binary
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def render_ffmpeg(args):
    subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-n", *map(str, args)], check=True)


DIGITS = ("abcdef", "bc", "abdeg", "abcdg", "bcfg",
          "acdfg", "acdefg", "abc", "abcdefg", "abcdfg")
SEGMENTS = {
    "a": (10, 4, 46, 12), "b": (44, 10, 52, 42),
    "c": (44, 48, 52, 80), "d": (10, 78, 46, 86),
    "e": (4, 48, 12, 80), "f": (4, 10, 12, 42),
    "g": (10, 41, 46, 49),
}


def display(numbers, light=1.0):
    """Return an RGBA display. Light runs from off (0) to on (1)."""
    if not 1 <= len(numbers) <= 12 or any(n not in "0123456789" for n in numbers):
        raise ValueError("Provide 1–12 ASCII digits.")
    width = 38 + 66 * len(numbers)
    image = Image.new("RGBA", (width, 126))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((1, 1, width - 2, 124), 12, fill="#181f19")
    draw.rounded_rectangle((6, 6, width - 7, 119), 8, fill="#242d23")
    for y in range(10, 115):
        edge = min(1, min(y - 9, 115 - y) / 12)
        shade = .72 + .28 * edge
        color = tuple(round(c * shade) for c in
                      (40 + 93 * light, 61 + 124 * light, 42 + 53 * light))
        draw.line((9, y, width - 10, y), fill=color)
    for x in range(9, 16):
        alpha = 20 - 3 * (x - 9)
        shade = Image.new("RGBA", image.size)
        pen = ImageDraw.Draw(shade)
        for xx in (x, width - 1 - x):
            pen.line((xx, 10, xx, 114), fill=(0, 0, 0, alpha))
        image = Image.alpha_composite(image, shade)
    draw = ImageDraw.Draw(image)
    for i, digit in enumerate(numbers):
        ox, oy = 25 + 66 * i, 18
        for name, (x1, y1, x2, y2) in SEGMENTS.items():
            if x2 - x1 > y2 - y1:
                points = [(x1, y1+4), (x1+4, y1), (x2-4, y1),
                          (x2, y1+4), (x2-4, y2), (x1+4, y2)]
            else:
                points = [(x1+4, y1), (x2, y1+4), (x2, y2-4),
                          (x1+4, y2), (x1, y2-4), (x1, y1+4)]
            active = name in DIGITS[int(digit)]
            color = (13, 32, 19) if active else (
                round(32 + 77 * light), round(52 + 106 * light), round(35 + 45 * light))
            draw.polygon([(ox + x, oy + y) for x, y in points], fill=color)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("digits")
    parser.add_argument("output", type=Path, help=".png or alpha ProRes 4444 .mov")
    parser.add_argument("--duration", type=float, default=1.0)
    parser.add_argument("--fps", type=int, default=60)
    args = parser.parse_args()
    ext = args.output.suffix.lower()
    if ext not in (".png", ".mov") or not math.isfinite(args.duration) or args.fps < 1 or args.duration < .15:
        parser.error("Use .png or .mov, duration ≥ 0.15 s, and a positive frame rate.")
    if args.output.exists():
        parser.error(f"Output already exists: {args.output}")
    try:
        image = display(args.digits)
    except ValueError as exc:
        parser.error(str(exc))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if ext == ".png":
        with args.output.open("xb") as stream:
            image.save(stream, format="PNG")
        return
    command = [ffmpeg(), "-hide_banner", "-loglevel", "error", "-n", "-f", "rawvideo",
               "-pixel_format", "rgba", "-video_size", f"{image.width}x{image.height}",
               "-framerate", str(args.fps), "-i", "-", "-an", "-vf", "format=yuva444p10le",
               "-c:v", "prores_ks", "-profile:v", "4444", "-alpha_bits", "16", str(args.output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        try:
            for frame in range(math.ceil(args.duration * args.fps)):
                light = min(1, frame / args.fps / .15)
                process.stdin.write(display(args.digits, light).tobytes())
        finally:
            process.stdin.close()
        if process.wait():
            raise subprocess.CalledProcessError(process.returncode, command)


if __name__ == "__main__":
    main()
