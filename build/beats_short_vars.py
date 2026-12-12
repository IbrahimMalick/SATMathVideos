"""Beat placement for the Shorts cut: Python variables in 70 seconds.

Run from the repo root:

    python build/beats_short_vars.py

This is not a new recording. It is seventy seconds lifted out of the
Chapter 3 lecture, where the variables section already runs as its own
small lesson: the box, the label, the value, the code, the output, and
then the one thing the board asks about -- assign twice and the last
value wins. Cut from the words that were already spoken, so the house
rule still holds end to end; nothing here is timed to a guess at a
delivery.

    python build/segment.py audio/PB10-python.words.json \\
        --audio audio/PB10-python.m4a \\
        --cut PB10-head="Alright, Assalamu alaikum students" \\
        --cut SHORT-variables="Suppose I have a box" \\
        --cut PB10-tail="Do you understand" --pad 0.35

The head and tail pieces are thrown away; audio/SHORT-variables.m4a is
69.7 seconds of 140 words. "Suppose I have a box" is the open, because
a box drawing itself is a picture from the first frame, and the Shorts
audience leaves in the first three seconds or not at all.

Two sentences in the middle are left without anchors. "What will be the
output?" is said twice, and the second one spans half a second: at the
pacing floor that is one animation and no room, so the frame that
opened on the first one simply holds through it.

Anchors are copied from the transcript as it came out, mis-hearings and
all: "Byton makes marks equals 85" is Python mein, and "value can be
very secure" is the transcriber's hearing of vary, which is why the
screen says the value can change rather than quoting him.
"""

from mkbeats import build

BEATS = [
    ("box", "Suppose I have a box"),
    ("label", "Okay, I put a label on that box, marks"),
    ("value_in", "and I keep the value inside 85"),
    ("storage", "So, in programming, you can consider the variable as a "
                "name storage location"),
    ("in_python", "Byton makes marks equals 85"),
    ("what_is", "Now, what is the variable"),
    ("value_85", "With marks, the value will be 85"),
    ("print_marks", "If I write print marks, the output will be 85"),
    ("can_change", "Variable can change"),
    ("look_name", "Look at the name, right"),
    ("matlab", "Variable. Matlab value can be very secure"),
    ("marks_85", "Marks equal 85, right"),
    ("print_85", "Print marks 85"),
    ("marks_95", "If marks 95 and I do print marks, then it should be 95"),
    ("what_output", "So what will be the output"),
    ("answer", "If I do, the output should be 85 and 95"),
    ("same", "Variables are the same, right"),
    ("changed", "So if I type my value change, 85 to 95"),
]

NOTE = ("Punjab Board Class 10 Chapter 3, Shorts cut: variables in 70 "
        "seconds. Lifted from the lecture recording, not re-recorded.")

if __name__ == "__main__":
    build("SHORT-variables", "shorts.python_variables", BEATS,
          "SHORT-variables", NOTE)
