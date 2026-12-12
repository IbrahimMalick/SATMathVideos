"""Shorts cut: up twenty per cent, down twenty per cent, and the trap.

O Level, Using Numbers. Portrait, narrated, sixteen beats.

Picked out of the whole archive for what it does in its first four
seconds. It asks a question the viewer answers instantly, in their
head, and almost always wrong: a phone costs a hundred, goes up twenty
per cent, comes down twenty per cent, and everybody says a hundred.
A viewer who has already committed to a wrong answer stays for the
right one, which is the only thing a Short has to achieve.

The audio is a cut of the lesson recording, not a new take, so the
beats resolve against words that were already spoken. See
build/beats_short_pct.py for the cut.

The arithmetic on screen is computed, not typed: PRICE, RISE_PCT and
FALL_PCT are the only numbers, and every figure in the two ladders
and in the base comparison is derived from them. A frame cannot print
a total the stated percentages do not produce.

Everything below y = -2.85 is covered by YouTube's own title, channel
name and buttons, so nothing is drawn there.

Import order matters: this module pins the 4.5 x 8 portrait frame at
import time, before anything reads the frame size.

Timing: timings/shorts.percent_trap.json
Render: python build/render.py scripts/SHORT-percent.md \\
    audio/SHORT-percent.m4a -r 1080,1920
"""

from contextlib import contextmanager

from manim import (
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    Line,
    Transform,
    VGroup,
    Write,
    DOWN,
    RIGHT,
    UP,
    config,
)

# Portrait: manim keeps frame_width fixed by default, which would make
# the frame 25 units tall. Pin the intended 4.5 x 8 frame instead.
config.frame_height = 8.0
config.frame_width = 4.5

from brand import (  # noqa: E402
    CHARCOAL,
    DISPLAY_SIZE,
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
from scenes.base import SATScene  # noqa: E402

MAX_W = 4.0          # nothing may run wider in a 4.5-unit frame
STRAP_Y = 3.72       # the topic, along the top
STAGE_TOP = 3.00
CAPTION_Y = -2.30    # the running line of explanation
FLOOR = -2.85        # YouTube's furniture starts here

MONEY = DISPLAY_SIZE  # a price on the ladder
STEP = 32             # what the step does to it
LINE = 32             # a line of reasoning
CAPTION = MARGIN_SIZE

# The only numbers in this file. Everything on screen is derived.
#
# Not UP and DOWN: those are manim's direction vectors, and a module
# that shadows them gets an arrange(DOWN) that stacks mobjects along
# the number 20 instead of downwards, which lands the whole figure
# nine units behind the camera.
PRICE = 100
RISE_PCT = 20
FALL_PCT = 20

RISEN = PRICE * (100 + RISE_PCT) // 100        # 120
FALLEN = RISEN * (100 - FALL_PCT) // 100       # 96
RISE_CUT = RISE_PCT * PRICE // 100             # 20, off the first base
FALL_CUT = FALL_PCT * RISEN // 100             # 24, off the second


def money(amount, size=MONEY, color=CHARCOAL):
    return serif(f"${amount}", size, color)


def fit(mobject, width=MAX_W):
    """Guard rail: nothing may run off the 4.5-unit-wide frame."""
    if mobject.width > width:
        mobject.scale_to_fit_width(width)
    return mobject


def step(label, color=GREY, length=0.8):
    """One rung of a ladder: a downward arrow with what it does beside it.

    The label sits to the right of the arrow rather than on it, so the
    arrow stays a clean line and the two can be lit separately.
    """
    arrow = Arrow(start=[0, 0, 0], end=[0, -length, 0], color=color,
                  buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.3)
    text = serif(label, STEP, color)
    text.next_to(arrow, RIGHT, buff=GAP_SM * 0.9)
    return VGroup(arrow, text)


class PercentTrap(SATScene):
    scene_id = "shorts.percent_trap"

    def construct(self):
        self.strap = mono("Percentages", MARGIN_SIZE, GREY)
        self.strap.move_to([0, STRAP_Y, 0])
        self.add(self.strap)
        self.keep = [self.strap]
        self.note = None

        self.the_question()
        self.the_arithmetic()
        self.the_reason()
        self.the_rule()

    # ----------------------------------------------- what everyone says

    def the_question(self):
        with self.beat("question") as t:
            start = money(PRICE)
            up = step(f"+{RISE_PCT}%")
            down = step(f"-{FALL_PCT}%")
            guess = money(PRICE, color=TERRACOTTA)
            mark = serif("?", MONEY, TERRACOTTA)
            mark.next_to(guess, RIGHT, buff=GAP_SM)
            ladder = VGroup(start, up, down, VGroup(guess, mark))
            ladder.arrange(DOWN, buff=GAP_SM * 1.2)
            ladder.move_to([0, STAGE_TOP - ladder.height / 2, 0])
            self.guess, self.steps = VGroup(guess, mark), VGroup(up, down)
            self.play(Write(start), run_time=t.fill(0.2))
            self.play(Create(up), run_time=t.fill(0.2))
            self.play(Create(down), run_time=t.fill(0.2))
            self.play(FadeIn(self.guess), run_time=t.fill(0.2))
            t.hold()

        with self.beat("feels") as t:
            self.say(t, "it feels like they cancel", fraction=0.4)
            t.hold()

        with self.beat("cancel") as t:
            self.play(*[m.animate.set_color(GREY) for m in self.steps],
                      run_time=t.fill(0.5))
            t.hold()

        with self.beat("except") as t:
            cross = Line(self.guess.get_left() + [-0.1, -0.15, 0],
                         self.guess.get_right() + [0.1, 0.15, 0],
                         color=TERRACOTTA, stroke_width=5)
            self.play(Create(cross), run_time=t.fill(0.35))
            self.say(t, "they don't", fraction=0.25)
            t.hold()

    # --------------------------------------------- what actually happens

    def the_arithmetic(self):
        with self.beat("calculate") as t:
            start = money(PRICE)
            rise = step(f"x {(100 + RISE_PCT) / 100:g}", SLATE)
            risen = money(RISEN)
            fall = step(f"x {(100 - FALL_PCT) / 100:g}", SLATE)
            fallen = money(FALLEN, color=SAGE)
            ladder = VGroup(start, rise, risen, fall, fallen)
            ladder.arrange(DOWN, buff=GAP_SM * 1.1)
            ladder.move_to([0, STAGE_TOP - ladder.height / 2, 0])
            self.ladder = ladder
            going = [FadeOut(m) for m in self.mobjects
                     if m not in self.keep]
            self.note = None
            self.play(*going, Write(start), run_time=t.fill(0.45))
            self.play(Create(rise), run_time=t.fill(0.2))
            t.hold()

        with self.beat("times_12") as t:
            self.play(Write(self.ladder[2]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("decrease") as t:
            self.play(Create(self.ladder[3]), run_time=t.fill(0.35))
            t.hold()

        with self.beat("ninety_six") as t:
            self.play(Write(self.ladder[4]), run_time=t.fill(0.6))
            t.hold()

    # ------------------------------------------------------- why it is so

    def the_reason(self):
        with self.beat("why") as t:
            line = prose("The two percentages were applied to different "
                         "starting values.", LINE, CHARCOAL, MAX_W)
            line.move_to([0, STAGE_TOP - line.height / 2 - GAP_LG, 0])
            self.reason = line
            going = [FadeOut(m) for m in self.mobjects
                     if m not in self.keep]
            self.note = None
            self.play(*going, Write(line), run_time=t.fill(0.6))
            t.hold()

        with self.beat("remember") as t:
            rule = Line(self.reason.get_corner(DOWN + RIGHT) * [0, 1, 1]
                        + [-self.reason.width / 2, -GAP_SM * 0.7, 0],
                        self.reason.get_corner(DOWN + RIGHT) * [0, 1, 1]
                        + [self.reason.width / 2, -GAP_SM * 0.7, 0],
                        color=SAGE, stroke_width=4)
            self.play(Create(rule), run_time=t.fill(0.35))
            t.hold()

    # --------------------------------------------- the base, and the rule

    def the_rule(self):
        with self.beat("base") as t:
            head = prose(f"{RISE_PCT}% depends on what it is "
                         f"{RISE_PCT}% of.",
                         LINE, CHARCOAL, MAX_W)
            head.move_to([0, STAGE_TOP - head.height / 2, 0])
            self.head = head
            going = [FadeOut(m) for m in self.mobjects
                     if m not in self.keep]
            self.note = None
            self.play(*going, Write(head), run_time=t.fill(0.55))

            first = serif(f"{RISE_PCT}% of {PRICE} = {RISE_CUT}", LINE,
                          CHARCOAL)
            second = serif(f"{FALL_PCT}% of {RISEN} = {FALL_CUT}", LINE,
                           CHARCOAL)
            rows = VGroup(first, second).arrange(DOWN, buff=GAP_MD)
            rows.next_to(head, DOWN, buff=GAP_LG)
            rows.move_to([0, rows.get_center()[1], 0])
            self.rows = rows
            t.hold()

        with self.beat("of_100") as t:
            self.play(FadeIn(self.rows[0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("of_120") as t:
            self.rows[1].set_color(TERRACOTTA)
            self.play(FadeIn(self.rows[1]), run_time=t.fill(0.45))
            t.hold()

        with self.beat("not_reversible") as t:
            card = prose("Increase and decrease are not reversible.",
                         LINE, CHARCOAL, MAX_W)
            card.move_to([0, STAGE_TOP - card.height / 2 - GAP_LG, 0])
            self.card = card
            going = [FadeOut(m) for m in self.mobjects
                     if m not in self.keep]
            self.note = None
            self.play(*going, Write(card), run_time=t.fill(0.6))
            t.hold()

        with self.beat("again") as t:
            self.say(t, f"${PRICE} up {RISE_PCT}% and down "
                        f"{FALL_PCT}% is ${FALLEN}", fraction=0.4,
                     y=self.card.get_bottom()[1] - GAP_LG)
            t.hold()

        with self.beat("mind_frame") as t:
            tail = prose("Full lesson linked below.", CAPTION, GREY,
                         MAX_W)
            tail.move_to([0, FLOOR + 0.05 + tail.height / 2, 0])
            self.play(FadeIn(tail), run_time=t.fill(0.35))
            t.hold()

    # ------------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def say(self, t, text, fraction=0.3, color=GREY, size=CAPTION,
            y=None):
        """The running line of explanation, swapped in place."""
        line = prose(text, size, color, MAX_W)
        line.move_to([0, CAPTION_Y if y is None else y, 0])
        if line.get_bottom()[1] < FLOOR:
            raise ValueError(
                f"Beat '{self._beat_name}': the caption {text!r} reaches "
                f"y={line.get_bottom()[1]:.2f}, under the y={FLOOR} floor "
                "where YouTube's own furniture starts. Shorten it or "
                "move it up.")
        if self.note is None or self.note not in self.mobjects:
            self.note = line
            self.play(FadeIn(line), run_time=t.fill(fraction))
        else:
            self.play(Transform(self.note, line), run_time=t.fill(fraction))
        return self.note
