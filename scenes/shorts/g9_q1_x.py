"""Short: Lahore Board 2026, Class 9 Maths, Q.1 (x) -- distance between points.

The question as printed: the distance between P(1, 2) and Q(4, 6).

Checked before building:

  * The legs are 4 - 1 = 3 across and 6 - 2 = 4 up.
  * d = sqrt(3^2 + 4^2) = sqrt(9 + 16) = sqrt(25) = 5, which is option D.
  * sqrt(13) is there for a student who subtracts the wrong pairs
    (4 - 2 and 6 - 1 gives sqrt(4 + 25), not 13, so it is really there
    for 3^2 + 2^2); 4 and 6 are there for one who reads off a single
    leg. The figure draws both legs so the 3 and the 4 are visible
    before the 5 arrives.

Timing: timings/shorts.g9_q1_x.json
Render: python -m manim render -qh -r 1080,1920 --fps 60 \\
    scenes/shorts/g9_q1_x.py G9Q1X
"""

from scenes.shorts.g9_base import (  # noqa: F401  (pins the portrait frame)
    ANSWER,
    CAPTION,
    EQ,
    G9Short,
    fit,
)

from manim import (  # noqa: E402
    Create, FadeIn, MathTex, Transform, VGroup, Write, DOWN,
)

from brand import CHARCOAL, GAP_SM, GREY, SAGE, TERRACOTTA, serif  # noqa: E402
from components.g9 import PointGrid  # noqa: E402

OPTIONS = ["A. 4", "B. √13", "C. 6", "D. 5"]

FIRST, SECOND = (1, 2), (4, 6)
GRID_Y = -0.35
# The working goes under the figure, not over it: the figure's own
# numbers sit in the band above it, and an equation there lands on them.
EQ_Y = -2.00
ANSWER_Y = -2.62


class G9Q1X(G9Short):
    scene_id = "shorts.g9_q1_x"
    reference = "Q.1 (x)"
    question_lines = ("Distance between the", "points P(1, 2) and Q(4, 6):")

    def construct(self):
        with self.beat("open") as t:
            self.open_card(t, fraction=0.3)
            t.hold()

        options = VGroup(*[serif(line, CAPTION, GREY) for line in OPTIONS])
        options.arrange(DOWN, buff=GAP_SM * 0.9)
        fit(options)
        options.move_to([0, -0.35, 0])

        with self.beat("question") as t:
            self.ask(t, fraction=0.4)
            self.play(FadeIn(options), run_time=t.fill(0.25))
            t.hold()

        grid = PointGrid(FIRST, SECOND, span=5, y_span=7, unit=0.26,
                         size=24)
        # One group, moved once. The triangle -- not the axes -- is
        # centred across the frame, because the axes reach further left
        # and down than the points do and centring the lot leaves the
        # triangle in a corner.
        grid.all.move_to([0, GRID_Y, 0])
        grid.all.shift([-grid.join.get_center()[0], 0, 0])
        # Pinned by its foot, not its head: the axes run below the
        # origin, and an equation placed under a figure measured from
        # the top lands across the x-axis.
        grid.all.shift([0, -1.50 - grid.all.get_bottom()[1], 0])

        with self.beat("step1") as t:
            self.clear_working(t, options, fraction=0.1)
            self.say(t, "Plot them, and drop a right angle.",
                     fraction=0.2)
            self.play(Create(grid.x_axis), Create(grid.y_axis),
                      Create(grid.ticks), run_time=t.fill(0.2))
            self.play(FadeIn(grid.first_point), FadeIn(grid.second_point),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("step2") as t:
            # The caption band crosses the top of the triangle once the
            # legs are drawn, and a caption through a figure is the one
            # fault the acceptance checks cannot see. From here the
            # working under the figure does the talking.
            self.clear_working(t, self.caption_holder, fraction=0.08)
            self.caption_holder = None
            self.play(Create(grid.across), Create(grid.up),
                      run_time=t.fill(0.25))
            self.play(Write(grid.across_label), Write(grid.up_label),
                      run_time=t.fill(0.3))
            t.hold()

        pythagoras = MathTex(r"d = \sqrt{3^2 + 4^2}", font_size=EQ,
                             color=CHARCOAL)
        fit(pythagoras)
        pythagoras.move_to([0, EQ_Y, 0])

        with self.beat("step3") as t:
            self.play(Create(grid.join), run_time=t.fill(0.2))
            self.show(t, pythagoras, fraction=0.35)
            t.hold()

        value = MathTex(r"d = \sqrt{25} = 5", font_size=EQ, color=SAGE)
        fit(value)
        value.move_to([0, EQ_Y, 0])
        picked = fit(serif(OPTIONS[3], CAPTION, TERRACOTTA))
        picked.move_to([0, ANSWER_Y, 0])

        with self.beat("answer") as t:
            self.play(Transform(pythagoras, value), run_time=t.fill(0.35))
            self.play(Write(picked), run_time=t.fill(0.25))
            t.hold()

        with self.beat("bhalay") as t:
            self.sign_off(t)
            t.hold()
