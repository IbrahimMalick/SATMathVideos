"""Timings and music beds for the Class 9 past-paper Shorts.

Run from the repo root:

    python build/shorts_g9.py

There is no narration on these Shorts, so there is no transcript to
resolve beats against. The beats are authored to the music instead, and
this writes them: one timing file per Short, all on the same plan, so
the series has one shape and the shout at the end always lands on the
closing card.

The bed is audio/SH-G9-bhangra.mp3, generated once for the series. Each
Short takes the LAST ``length`` seconds of it, so the ending -- the part
that has to be there -- is never the part that gets cut, and a short
fade-in hides the join at the start.

    python build/shorts_g9.py --beds     # also cut the mp3 beds

Rendering is two commands per Short, because render.py expects a
narration track to sync against and these have none:

    python -m manim render -qh -r 1080,1920 --fps 60 \\
        scenes/shorts/g9_q1_i.py G9Q1I
    ffmpeg -i media/videos/g9_q1_i/1920p60/Q1I.mp4 \\
        -i audio/SH-G9-q1_i.mp3 -c:v copy -c:a aac -shortest \\
        out/SH-G9-q1_i.mp4
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
BED = REPO_ROOT / "audio" / "SH-G9-bhangra.mp3"

# One plan for every Short in the series: five working beats between the
# question and the answer, and seven seconds of sign-off over the shout.
PLAN = [
    ("open", 0.0, 5.0),
    ("question", 5.0, 15.0),
    ("step1", 15.0, 23.0),
    ("step2", 23.0, 31.0),
    ("step3", 31.0, 39.0),
    ("answer", 39.0, 45.0),
    ("bhalay", 45.0, 52.0),
]
LENGTH = PLAN[-1][2]

# slug -> (scene id, class name, the module to render)
SHORTS = [
    ("q1_i", "shorts.g9_q1_i", "G9Q1I"),
    ("q1_iv", "shorts.g9_q1_iv", "G9Q1Iv"),
    ("q1_x", "shorts.g9_q1_x", "G9Q1X"),
    ("q1_xi", "shorts.g9_q1_xi", "G9Q1Xi"),
    ("q1_xv", "shorts.g9_q1_xv", "G9Q1Xv"),
    ("q2_ii", "shorts.g9_q2_ii", "G9Q2Ii"),
]


def write_timing(scene_id):
    beats = [{"name": name, "start": start, "end": end}
             for name, start, end in PLAN]
    out = {"scene": scene_id, "duration": LENGTH, "beats": beats}
    path = REPO_ROOT / "timings" / f"{scene_id}.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    return path


def cut_bed(slug):
    """The last LENGTH seconds of the series bed, faded in."""
    if not BED.exists():
        sys.exit(f"No bed at {BED}")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(BED)], capture_output=True, text=True,
        check=True)
    whole = float(probe.stdout.strip())
    if whole < LENGTH:
        sys.exit(f"The bed is {whole:.1f}s and a Short needs {LENGTH:.0f}s.")
    start = whole - LENGTH
    out = REPO_ROOT / "audio" / f"SH-G9-{slug}.mp3"
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", str(BED),
         "-af", "afade=t=in:st=0:d=0.8", "-c:a", "libmp3lame", "-b:a", "192k",
         str(out)], check=True)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--beds", action="store_true",
                        help="also cut a music bed per Short")
    args = parser.parse_args()

    for slug, scene_id, class_name in SHORTS:
        path = write_timing(scene_id)
        line = f"{scene_id:<22} {LENGTH:5.1f}s  {path.name}"
        if args.beds:
            bed = cut_bed(slug)
            line += f"  + {bed.name}"
        print(line)
    print(f"\n{len(SHORTS)} Shorts, {len(PLAN)} beats each, "
          f"{LENGTH:.0f}s on the same plan.")


if __name__ == "__main__":
    main()
