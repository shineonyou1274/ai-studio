"""Apply the shop-radio mix to a music stem and export a stereo WAV."""
import argparse
import math
from pathlib import Path

from pager_lcd import render_ffmpeg


def interval(value):
    try:
        start, end = map(float, value.split(":"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use START:END in seconds.") from exc
    if not math.isfinite(start) or not math.isfinite(end) or start < 0 or end <= start:
        raise argparse.ArgumentTypeError("Dialogue must have 0 ≤ START < END.")
    return start, end


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--start", type=float, default=0, help="Source offset in seconds")
    parser.add_argument("--duration", type=float, help="Maximum output length in seconds")
    parser.add_argument("--dialogue", action="append", type=interval, default=[],
                        help="Repeat START:END relative to output; starts ducking 0.3 s early")
    parser.add_argument("--open-at", type=float, help="Output time to start opening to the stereo song")
    parser.add_argument("--open-duration", type=float, default=1.5)
    parser.add_argument("--door-at", type=float, help="Output time when the door closes")
    a = parser.parse_args()
    times = [a.start, a.open_at, a.door_at, a.duration, a.open_duration]
    if any(t is not None and (not math.isfinite(t) or t < 0) for t in times):
        parser.error("Times must be finite and nonnegative.")
    if not 1 <= a.open_duration <= 2 or a.duration == 0:
        parser.error("Opening takes 1–2 seconds, and duration must be positive.")
    if a.output.suffix.lower() != ".wav":
        parser.error("Use a .wav output.")

    # A 0.1 s ramp avoids gain steps. Overlaps share the deepest duck.
    envelopes = ["0"]
    for start, end in a.dialogue:
        lead = start - .30
        envelopes.append(f"min(clip((t-({lead}))/0.1,0,1),clip(({end}+.12-t)/0.12,0,1))")
    duck = envelopes[0]
    for envelope in envelopes[1:]:
        duck = f"max({duck},{envelope})"
    opening = (f"clip((t-{a.open_at})/{a.open_duration},0,1)"
               if a.open_at is not None else "0")
    # Crossfade band-limited mono into the full-band stereo source.
    filters = [
        "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[mono][full]",
        "[mono]pan=mono|c0=0.5*c0+0.5*c1,highpass=f=250,lowpass=f=5000,"
        "vibrato=f=0.65:d=0.04,vibrato=f=6:d=0.012,asplit=3[dry][early][late]",
        "[dry]volume=0.85[direct]",
        "[early]adelay=37:all=1,volume=0.10[reflection1]",
        "[late]adelay=71:all=1,volume=0.05[reflection2]",
        "[direct][reflection1][reflection2]amix=inputs=3:duration=first:normalize=0,"
        f"pan=stereo|c0=c0|c1=c0,volume='(1-({opening}))*pow(10,(-19-8*({duck}))/20)':eval=frame[radio]",
        f"[full]volume='({opening})*pow(10,(-13-14*({duck}))/20)':eval=frame[song]",
        "[radio][song]amix=inputs=2:duration=first:normalize=0[mix]",
    ]
    output = "[mix]"
    duration = a.duration
    if a.door_at is not None:
        door = a.door_at
        filters.append(f"[mix]lowpass=f=950:enable='gte(t,{door})',"
                       f"volume='if(gte(t,{door}),pow(10,-10/20),1)':eval=frame,"
                       f"afade=t=out:st={door+.47}:d=0.03[closed]")
        output = "[closed]"
        duration = min(duration, door+.5) if duration is not None else door+.5
    a.output.parent.mkdir(parents=True, exist_ok=True)
    limit = ["-t", duration] if duration is not None else []
    render_ffmpeg(["-ss", a.start, "-i", a.source, "-filter_complex_threads", "1",
                   "-filter_complex", ";".join(filters), "-map", output, *limit,
                   "-c:a", "pcm_s24le", a.output])


if __name__ == "__main__":
    main()
