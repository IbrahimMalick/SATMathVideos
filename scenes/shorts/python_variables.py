"""Shorts cut: what a Python variable is, in seventy seconds.

Punjab Board Class 10, Chapter 3. Portrait, narrated, eighteen beats.

The audio is not a new recording. It is the variables section of the
Chapter 3 lecture, which already runs as a small lesson of its own: a
box, a label, a value, the code, the output, and then the thing the
board actually asks -- assign twice and the last value wins. Cut by
build/beats_short_vars.py from the words that were already spoken, so
nothing here is timed to a guess at a delivery.

It opens on "Suppose I have a box" because a box drawing itself is a
picture from the first frame. The exam question sits at the top for the
first forty-five seconds and then gets out of the way: by the time the
twist arrives the frame is needed for four lines of code and their
output, and the question has done its work.

Everything below y = -2.85 is covered by YouTube's own title, channel
name and buttons, so nothing is drawn there.

Import order matters: this module pins the 4.5 x 8 portrait frame at
import time, before anything reads the frame size.

Timing: timings/shorts.python_variables.json
Render: python build/render.py scripts/SHORT-variables.md \\
    audio/SHORT-variables.m4a -r 1080,1920
"""

from contextlib import contextmanager

from manim import (
    Create,
    FadeIn,
    FadeOut,
    RoundedRectangle,
    Transform,
    VGroup,
    Write,
    DOWN,
    LEFT,
    UP,
    config,
)

# Portrait: manim keeps frame_width fixed by default, which would make
# the frame 25 units tall. Pin the intended 4.5 x 8 frame instead.
config.frame_height = 8.0
config.frame_width = 4.5

from brand import (  # noqa: E402
    CHARCOAL,
    GAP_LG,
    GAP_MD,
    GAP_SM,
    GREY,
    MARGIN_SIZE,
    SAGE,
    SLATE,
    TERRACOTTA,
    mono,
    serif,
)
from components.editorial import prose  # noqa: E402
from components.python import ValueBox  # noqa: E402
from components.software import CodeBlock  # noqa: E402
from scenes.base import SATScene  # noqa: E402

MAX_W = 4.0          # nothing may run wider in a 4.5-unit frame
STRAP_Y = 3.72       # the chapter, along the top
HOOK_Y = 2.90        # the exam question, for the first forty-five seconds
STAGE_TOP = 2.10     # under the question
FULL_TOP = 3.30      # once the question has gone
CAPTION_Y = -2.25    # the running line of explanation
FLOOR = -2.85        # YouTube's furniture starts here

CODE = 32            # a line of Python
BOX = 36             # the name and the value in the box
HOOK = 36            # the exam question
CAPTION = MARGIN_SIZE

TWIST = ["marks = 85", "print(marks)", "marks = 95", "print(marks)"]


def fit(mobject, width=MAX_W):
    """Guard rail: nothing may run off the 4.5-unit-wide frame."""
    if mobject.width > width:
        mobject.scale_to_fit_width(width)
    return mobject


class PythonVariables(SATScene):
    scene_id = "shorts.python_variables"

    def construct(self):
        self.strap = mono("Chapter 3", MARGIN_SIZE, GREY)
        self.strap.move_to([0, STRAP_Y, 0])
        self.hook = prose("What is a variable?", HOOK, CHARCOAL, MAX_W)
        self.hook.move_to([0, HOOK_Y, 0])
        self.add(self.strap, self.hook)
        self.note = None

        self.the_box()
        self.the_code()
        self.the_twist()

    # ------------------------------------------------- the metaphor

    def the_box(self):
        with self.beat("box") as t:
            box = ValueBox("marks", 85, width=3.0, height=0.95, size=BOX)
            box.move_to([0, STAGE_TOP - box.height / 2, 0])
            self.box = box
            self.play(Create(box.box), run_time=t.fill(0.6))
            t.hold()

        with self.beat("label") as t:
            self.play(Write(self.box.name), run_time=t.fill(0.35))
            t.hold()

        with self.beat("value_in") as t:
            self.play(FadeIn(self.box.value), run_time=t.fill(0.3))
            t.hold()

        with self.beat("storage") as t:
            self.say(t, "a named storage location", fraction=0.25)
            t.hold()

    # ------------------------------------------------ the two lines

    def the_code(self):
        with self.beat("in_python") as t:
            code = CodeBlock(["marks = 85", "print(marks)"], size=CODE,
                             width=MAX_W, leading=GAP_SM * 0.9)
            code.next_to(self.box, DOWN, buff=GAP_MD)
            code.move_to([0, code.get_center()[1], 0])
            self.code = code
            self.play(Write(code.lines[0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("what_is") as t:
            self.play(*self.box.light(), run_time=t.fill(0.5))
            t.hold()

        with self.beat("value_85") as t:
            self.play(*self.box.settle(), run_time=t.fill(0.25))
            self.say(t, "the value is tied to the name",
                     fraction=0.3)
            t.hold()

        with self.beat("print_marks") as t:
            self.play(Write(self.code.lines[1]), run_time=t.fill(0.3))
            out = mono("85", CODE, SAGE)
            out.next_to(self.code, DOWN, buff=GAP_SM * 1.4)
            out.move_to([0, out.get_center()[1], 0])
            self.first_out = out
            self.play(FadeIn(out), run_time=t.fill(0.25))
            t.hold()

        with self.beat("can_change") as t:
            self.say(t, "and the value can change", fraction=0.4)
            t.hold()

        with self.beat("look_name") as t:
            self.play(self.box.name.animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.5))
            t.hold()

        with self.beat("matlab") as t:
            self.say(t, "the name stays, the value need not",
                     fraction=0.3)
            t.hold()

    # -------------------------------------------- what the board asks

    def the_twist(self):
        with self.beat("marks_85") as t:
            going = [FadeOut(m) for m in self.mobjects if m is not self.strap]
            code = CodeBlock(TWIST, size=CODE, width=MAX_W,
                             leading=GAP_SM * 0.9)
            code.move_to([0, FULL_TOP - code.height / 2, 0])
            self.twist = code
            self.note = None
            self.play(*going, Write(code.lines[0]), run_time=t.fill(0.5))

            panel = RoundedRectangle(width=2.0, height=1.5,
                                     corner_radius=0.08, color=GREY,
                                     stroke_width=2)
            panel.set_fill(GREY, opacity=0.06)
            title = mono("Output", MARGIN_SIZE, GREY)
            title.next_to(panel, UP, buff=GAP_SM * 0.6)
            title.align_to(panel, LEFT)
            # Placed as one group. Hanging the panel off the code and
            # letting the title ride above it puts the title a fifth of
            # a unit under the last line of code, not the gap asked for.
            self.panel = VGroup(panel, title)
            self.panel.next_to(code, DOWN, buff=GAP_MD)
            self.panel.move_to([0, self.panel.get_center()[1], 0])
            self.outs = VGroup(mono("85", CODE, SAGE),
                               mono("95", CODE, SAGE))
            self.outs.arrange(DOWN, buff=GAP_SM * 1.2)
            self.outs.move_to(panel)
            t.hold()

        with self.beat("print_85") as t:
            self.play(Write(self.twist.lines[1]), run_time=t.fill(0.6))
            t.hold()

        with self.beat("marks_95") as t:
            self.play(Write(self.twist.lines[2]),
                      Write(self.twist.lines[3]), run_time=t.fill(0.4))
            self.play(Create(self.panel), run_time=t.fill(0.25))
            t.hold()

        with self.beat("what_output") as t:
            self.say(t, "what does it print?", fraction=0.4,
                     color=TERRACOTTA)
            t.hold()

        with self.beat("answer") as t:
            # The question goes as the answer arrives. Left standing it
            # reads as a question about the numbers underneath it.
            self.play(FadeOut(self.note),
                      self.twist.lines[1].animate.set_color(SLATE),
                      FadeIn(self.outs[0]), run_time=t.fill(0.22))
            self.note = None
            self.play(self.twist.lines[1].animate.set_color(CHARCOAL),
                      self.twist.lines[3].animate.set_color(SLATE),
                      FadeIn(self.outs[1]), run_time=t.fill(0.22))
            t.hold()

        with self.beat("same") as t:
            self.say(t, "one name, two values, in that order",
                     fraction=0.4)
            t.hold()

        with self.beat("changed") as t:
            line = fit(serif("The last value wins.", 44, CHARCOAL))
            tail = prose("Full lecture linked below.", CAPTION, GREY,
                         MAX_W)
            card = VGroup(line, tail).arrange(DOWN, buff=GAP_SM * 1.3)
            # Placed from its bottom, not from the caption slot: the
            # closing card is two blocks deep and anything that hangs
            # below the floor is hidden by YouTube's own buttons.
            card.move_to([0, FLOOR + 0.05 + card.height / 2, 0])
            self.play(FadeOut(self.note), Write(line),
                      run_time=t.fill(0.35))
            self.note = None
            self.play(FadeIn(tail), run_time=t.fill(0.3))
            t.hold()

    # ------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def say(self, t, text, fraction=0.3, color=GREY, size=CAPTION):
        """The running line of explanation, swapped in place.

        It leads from a fixed slot rather than trailing whatever is
        above it: in a portrait frame the eye runs top to bottom, and a
        caption that moves with the figure reads as part of it.
        """
        line = prose(text, size, color, MAX_W)
        line.move_to([0, CAPTION_Y, 0])
        if line.get_bottom()[1] < FLOOR:
            raise ValueError(
                f"Beat '{self._beat_name}': the caption {text!r} reaches "
                f"y={line.get_bottom()[1]:.2f}, under the y={FLOOR} floor "
                "where YouTube's own furniture starts. Shorten it.")
        if self.note is None or self.note not in self.mobjects:
            self.note = line
            self.play(FadeIn(line), run_time=t.fill(fraction))
        else:
            self.play(Transform(self.note, line), run_time=t.fill(fraction))
        return self.note
