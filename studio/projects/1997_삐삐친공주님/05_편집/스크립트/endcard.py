"""Render the reusable episode end card over a frozen Sera close-up."""
import argparse
import math
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont, ImageOps

from pager_lcd import ffmpeg, render_ffmpeg

WIDTH, HEIGHT = 1080, 1920


def card_font(explicit):
    if explicit:
        return explicit
    fonts = Path("C:/Windows/Fonts")
    for root in (fonts, Path.home() / "AppData/Local/Microsoft/Windows/Fonts"):
        if root.is_dir():
            for path in sorted(root.iterdir()):
                if re.search(r"paperlogy.*(?:7bold|[-_ ]bold)", path.stem, re.I):
                    return path
    fallback = fonts / "NotoSansKR-VF.ttf"
    if fallback.exists():
        return fallback
    raise FileNotFoundError("Pass --font with a Korean Bold font file.")


def make_card(source, font_path, number, title):
    still = ImageOps.pad(source.convert("RGB"), (WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    card = Image.blend(still, Image.new("RGB", still.size), .32)
    draw = ImageDraw.Draw(card)
    for text, size, y in ((f"{number}화 「{title}」", 68, 1330), ("목요일 저녁 8시", 64, 1425)):
        while True:
            font = ImageFont.truetype(str(font_path), size)
            if font_path.name == "NotoSansKR-VF.ttf":
                font.set_variation_by_axes([700])
            if draw.textlength(text, font=font) <= 940 or size <= 28:
                break
            size -= 2
        if draw.textlength(text, font=font) > 940:
            raise ValueError("Episode title is too long to fit on the card.")
        draw.text((542, y+5), text, anchor="mm", font=font, fill="#252525", stroke_width=7)
        draw.text((540, y), text, anchor="mm", font=font, fill="white",
                  stroke_width=7, stroke_fill="black")
    return card


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Sera close-up clip or still")
    parser.add_argument("episode", type=int)
    parser.add_argument("title")
    parser.add_argument("output", type=Path, help=".png or .mp4")
    parser.add_argument("--at", type=float, default=0, help="Source frame time in seconds")
    parser.add_argument("--duration", type=float, default=1.4)
    parser.add_argument("--font", type=Path, help="Path to Paperlogy Bold or an approved substitute")
    a = parser.parse_args()
    ext = a.output.suffix.lower()
    if (ext not in (".mp4", ".png") or a.episode < 1 or not a.title.strip()
            or not math.isfinite(a.at) or a.at < 0
            or not math.isfinite(a.duration) or a.duration <= 0):
        parser.error("Use a positive episode and duration, a nonnegative time, and .mp4 or .png.")
    if a.output.exists():
        parser.error(f"Output already exists: {a.output}")
    font = card_font(a.font)
    with TemporaryDirectory(prefix="episode_card_") as folder:
        frame = Path(folder) / "frame.png"
        subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-ss", str(a.at),
                        "-i", str(a.source), "-frames:v", "1", str(frame)], check=True)
        with Image.open(frame) as still:
            card = make_card(still, font, a.episode, a.title)
        a.output.parent.mkdir(parents=True, exist_ok=True)
        if ext == ".png":
            with a.output.open("xb") as stream:
                card.save(stream, format="PNG")
        else:
            plate = Path(folder) / "card.png"
            card.save(plate)
            render_ffmpeg(["-loop", "1", "-framerate", "30", "-i", plate, "-t", a.duration,
                           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                           "-movflags", "+faststart", a.output])
    print(f"Font: {font.name}")


if __name__ == "__main__":
    main()
