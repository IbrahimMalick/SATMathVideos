"""Short: Lahore Board 2026, Class 9 Maths, Q.1 (xv) -- a double two.

The question as printed: while rolling a pair of dice, what will be the
probability of double 2?

Checked before building:

  * Two dice, six faces each: 6 x 6 = 36 equally likely outcomes, and
    the figure draws all thirty-six of them rather than asserting the
    number.
  * Exactly one of them is (2, 2), so the probability is 1/36, option A.
  * 1/6 is the trap: it is the chance of a two on ONE die, and the
    second die has to agree. 5/6 and 1/3 are there for a student who
    counts the wrong thing entirely.

Timing: timings/shorts.g9_q1_xv.json
Render: python -m manim render -qh -r 1080,1920 --fps 60 \\
    scenes/shorts/g9_q1_xv.py G9Q1Xv
"""

from scenes.shorts.g9_base import (  # noqa: F401  (pins the portrait frame)
    ANSWER,
    CAPTION,
    EQ,
    G9Short,
    fit,
)

from manim import Create, FadeIn, MathTex, VGroup, Write, DOWN  # noqa: E402

from brand import CHARCOAL, GAP_SM, GREY, SAGE, TERRACOTTA, serif  # noqa: E402
from components.g9 import DiceGrid  # noqa: E402

OPTIONS = ["A. 1/36", "B. 5/6", "C. 1/3", "D. 1/6"]

# The grid is pinned by its top edge, under the caption, rather than
# centred on a guess: a three-line question pushes the caption down and
# a centred grid ends up with a caption across its first row.
GRID_TOP = 0.55
ANSWER_Y = -2.05
PICKED_Y = -2.62


class G9Q1Xv(G9Short):
    scene_id = "shorts.g9_q1_xv"
    reference = "Q.1 (xv)"
    question_lines = ("Rolling a pair of dice,", "the probability of",
                      "a double 2 is:")

    def construct(self):
        with self.beat("open") as t:
            self.open_card(t, fraction=0.3)
            t.hold()

        options = VGroup(*[serif(line, CAPTION, GREY) for line in OPTIONS])
        options.arrange(DOWN, buff=GAP_SM * 0.9)
        fit(options)
        options.move_to([0, -0.5, 0])

        with self.beat("question") as t:
            self.ask(t, fraction=0.4)
            self.play(FadeIn(options), run_time=t.fill(0.25))
            t.hold()

        grid = DiceGrid(cell=0.32, gap=0.05)
        grid.move_to([0, GRID_TOP - grid.height / 2, 0])

        with self.beat("step1") as t:
            self.clear_working(t, options, fraction=0.1)
            self.say(t, "Six faces, and six again.", fraction=0.2)
            self.play(Create(grid), run_time=t.fill(0.35))
            t.hold()

        with self.beat("step2") as t:
            # In the caption rather than a slot of its own: a three-line
            # question leaves no clear band above the grid, and this is
            # one short line.
            self.say(t, "6 × 6 = 36 equally likely pairs.", fraction=0.35)
            t.hold()

        with self.beat("step3") as t:
            self.say(t, "Only one of them is two and two.", fraction=0.2)
            self.play(*grid.light(1, 1), run_time=t.fill(0.35))
            t.hold()

        # \tfrac, not \frac: a display fraction at this size stands
        # three quarters of a unit tall and reaches into the grid above
        # it.
        answer = MathTex(r"\tfrac{1}{36}", font_size=ANSWER, color=SAGE)
        answer.move_to([0, ANSWER_Y, 0])
        picked = fit(serif(OPTIONS[0], CAPTION, TERRACOTTA))
        picked.move_to([0, PICKED_Y, 0])

        with self.beat("answer") as t:
            self.say(t, "One chance in thirty-six.", fraction=0.18)
            self.show(t, answer, fraction=0.3)
            self.play(Write(picked), run_time=t.fill(0.25))
            t.hold()

        with self.beat("bhalay") as t:
            self.sign_off(t)
            t.hold()
