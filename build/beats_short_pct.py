"""Beat placement for the Shorts cut: up 20%, down 20%, and the trap.

Run from the repo root:

    python build/beats_short_pct.py

Eighty-eight seconds lifted out of OL03, Using Numbers. It was picked
over everything else in the archive because of what it does in its
first four seconds: it asks a question the viewer answers instantly,
in their head, and almost always wrong. Nothing else on the channel
opens on a wrong answer the viewer has already committed to.

It is also one of the few stretches recorded in the studio register
rather than a live class, so there is no cross-talk, no restart and
almost no filler to cut around.

    ffmpeg -ss 394.0 -to 492.0 -i audio/OL03-using-numbers.m4a -c copy \\
        audio/SHORT-percent-raw.m4a
    python build/transcribe.py audio/SHORT-percent-raw.m4a \\
        --model small --language en
    python build/segment.py audio/SHORT-percent-raw.words.json \\
        --audio audio/SHORT-percent-raw.m4a \\
        --cut PCT-head="All right, now I have a question that catches \\
many students" \\
        --cut SHORT-percent="a phone cost $100 and it price increases \\
by 20" \\
        --cut PCT-tail="All right, now let's stop memorizing science" \\
        --pad 0.3

The head is dropped on purpose. "I have a question that catches many
students" is a fair hook in a lesson, where the student has already
chosen to watch; in a Short it spends four of the three seconds the
viewer gives you before the question itself arrives. The cut opens on
the phone and the price.

Anchors are copied from the transcript as it came out, mis-hearings
and all: "100 % increase by 20 %" is 100 increased by, and "stop
memorizing science" in the discarded tail is signs.
"""

from mkbeats import build

BEATS = [
    ("question", "a phone cost $100 and it price increases by 20"),
    ("feels", "It feels though right we should be plus 20"),
    ("cancel", "they should cancel out"),
    ("except", "except they don't"),
    ("calculate", "Let's calculate"),
    ("times_12", "100 times 1 .2 so that now the new value is 120"),
    ("decrease", "Now decrease 120 by 20 % so that 120 times 0 .8"),
    ("ninety_six", "96. We are at 96, not at 100"),
    ("why", "Why? Because the two percentages were applied to different "
            "starting values"),
    ("remember", "Remember that sentence"),
    ("base", "So the key thing is percentages depend on their base"),
    ("of_100", "20 % of 100 is 20"),
    ("of_120", "20 % of 120 is 24"),
    ("not_reversible", "So percentages increase and decrease are not "
                       "automatically reversible"),
    ("again", "that increase and decrease are not automatically "
              "reversible"),
    ("mind_frame", "that's what you need to understand"),
]

NOTE = ("O Level Using Numbers, Shorts cut: up twenty per cent, down "
        "twenty per cent, and why that is not a hundred. Lifted from "
        "the lesson recording, not re-recorded.")

if __name__ == "__main__":
    build("SHORT-percent", "shorts.percent_trap", BEATS, "SHORT-percent",
          NOTE)
