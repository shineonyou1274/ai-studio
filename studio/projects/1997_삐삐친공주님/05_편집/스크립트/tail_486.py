"""Assemble a 4–6 s pager tag from existing pictures and a music intro."""
import argparse
import math
from pathlib import Path

from pager_lcd import render_ffmpeg

FPS = 30
WIDTH, HEIGHT = 480, 854
FIT = (
    "scale=480:854:force_original_aspect_ratio=decrease:force_divisible_by=2,"
    "pad=480:854:(ow-iw)/2:(oh-ih)/2,setsar=1"
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pager", type=Path, help="Pager PNG or video (alpha accepted)")
    parser.add_argument("hand", type=Path)
    parser.add_argument("music", type=Path)
    parser.add_argument("output", type=Path, help="New .mp4 file")
    parser.add_argument("--face", nargs=2, metavar=("CLIP", "START"), action="append", required=True)
    parser.add_argument("--hand-start", type=float, default=1.1)
    parser.add_argument("--music-start", type=float, default=0)
    parser.add_argument("--music-length", type=float, default=3.2)
    pager_mode = parser.add_mutually_exclusive_group()
    pager_mode.add_argument("--pager-bg", type=Path, help="Optional dark bag/pager plate")
    pager_mode.add_argument("--pager-full-frame", action="store_true",
                            help="Use a precomposed full-frame pager scene as the pager input")
    parser.add_argument("--pager-position", nargs=3, type=int, metavar=("X", "Y", "WIDTH"),
                        default=(50, 335, 380))
    parser.add_argument("--vibrate", type=Path, help="Optional replacement for local vibration tone")
    parser.add_argument("--beep", type=Path, help="Optional replacement for local three-beep cue")
    parser.add_argument("--ambience", type=Path, help="Optional loopable room tone")
    a = parser.parse_args()
    if not 2 <= len(a.face) <= 3:
        parser.error("Pass --face CLIP START two or three times.")
    try:
        faces = [(Path(p), float(start)) for p, start in a.face]
    except ValueError:
        parser.error("Face start times must be in seconds.")
    times = [a.hand_start, a.music_start, a.music_length, *(start for _, start in faces)]
    if any(not math.isfinite(x) or x < 0 for x in times) or not 0 < a.music_length <= 3.2:
        parser.error("Use nonnegative times and a music length of at most 3.2 seconds.")
    x, y, pager_width = a.pager_position
    if x < 0 or y < 0 or y >= HEIGHT or not 0 < pager_width <= WIDTH-x:
        parser.error("Pager position must fit within the 480×854 canvas.")
    if a.output.suffix.lower() != ".mp4":
        parser.error("Use an .mp4 output.")

    args, filters, parts = [], [], []

    def add_input(path, *options):
        index = args.count("-i")
        args.extend([*options, "-i", path])
        return index

    def black(duration):
        return add_input(f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={duration}", "-f", "lavfi")

    def picture(index, duration, label, transform=FIT):
        filters.append(f"[{index}:v]fps={FPS},{transform},format=yuv420p,"
                       f"tpad=stop_mode=clone:stop_duration={duration},trim=duration={duration},"
                       f"setpts=PTS-STARTPTS[{label}]")
        parts.append(f"[{label}]")

    picture(black(.3), .3, "lead")
    if a.pager_full_frame:
        picture(add_input(a.pager), 1.0, "pager")
    else:
        plate = add_input(a.pager_bg) if a.pager_bg else black(1.0)
        pager = add_input(a.pager)
        filters.extend([
            f"[{plate}:v]fps={FPS},{FIT},tpad=stop_mode=clone:stop_duration=1,"
            "trim=duration=1,setpts=PTS-STARTPTS[plate]",
            f"[{pager}:v]fps={FPS},format=rgba,scale={pager_width}:-2,setsar=1,"
            "setpts=PTS-STARTPTS[lcd]",
            f"[plate][lcd]overlay=x={x}:y={y}:repeatlast=1,format=yuv420p[pager]",
        ])
        parts.append("[pager]")
    for i, (path, start) in enumerate(faces):
        picture(add_input(path, "-ss", start), .7, f"face{i}")
    picture(add_input(a.hand, "-ss", a.hand_start), 1.2, "hand")
    picture(black(.4), .4, "black")
    total = 2.9 + .7 * len(faces)
    filters.append("".join(parts) + f"concat=n={len(parts)}:v=1:a=0[v]")

    music = add_input(a.music, "-ss", a.music_start)
    filters.append(f"[{music}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                   f"atrim=duration={a.music_length},volume=-14dB,"
                   f"afade=t=out:st={max(0,a.music_length-.2)}:d=0.2,adelay=300:all=1[music]")
    ambience = (add_input(a.ambience, "-stream_loop", "-1") if a.ambience else
                add_input(f"anoisesrc=color=pink:amplitude=0.012:r=48000:d={total}:seed=486", "-f", "lavfi"))
    filters.append(f"[{ambience}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                   f"atrim=duration={total},volume={'-32dB' if a.ambience else '1'}[bed]")
    vibration = ("aevalsrc=0.48*sin(2*PI*112*t)*(0.8+0.2*sin(2*PI*24*t)):s=48000:d=0.31")
    beep = ("aevalsrc=0.45*sin(2*PI*1560*t)*(lt(t\\,0.075)+"
            "between(t\\,0.14\\,0.215)+between(t\\,0.28\\,0.355)):s=48000:d=0.36")
    for label, path, tone, duration, delay in (
        ("buzz", a.vibrate, vibration, .31, 0), ("beeps", a.beep, beep, .36, 380)
    ):
        idx = add_input(path) if path else add_input(tone, "-f", "lavfi")
        filters.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                       f"atrim=duration={duration},afade=d=0.012,"
                       f"afade=t=out:st={duration-.03}:d=0.03,volume=-14dB,"
                       f"adelay={delay}:all=1[{label}]")
    filters.append("[bed][music][buzz][beeps]amix=inputs=4:duration=first:normalize=0,"
                   "alimiter=limit=0.9:level=false:latency=true[a]")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    render_ffmpeg([*args, "-filter_complex_threads", "1", "-filter_complex", ";".join(filters),
                   "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264",
                   "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                   "-movflags", "+faststart", a.output])


if __name__ == "__main__":
    main()
