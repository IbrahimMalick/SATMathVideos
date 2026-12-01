"""Short: Lahore Board 2026, Class 9 Maths, Q.1 (iv) -- two overlapping sets.

The question as printed: n(A u B) = 50, n(A) = 30 and n(B) = 35, so what
is n(A n B)?

Checked before building:

  * n(A u B) = n(A) + n(B) - n(A n B), so 50 = 30 + 35 - x.
  * x = 65 - 50 = 15, which is option B.
  * The Venn the figure fills in: only A is 30 - 15 = 15, the overlap is
    15, only B is 35 - 15 = 20, and 15 + 15 + 20 = 50, which is the
    union it started from. The figure is drawn from the answer and adds
    up to the given total, or it would be asserting something false.
  * 65 is the trap: a student who forgets to subtract the overlap gets
    a union bigger than either set allows. 40 and 23 are there for
    arithmetic slips.

Timing: timings/shorts.g9_q1_iv.json
Render: python -m manim render -qh -r 1080,1920 --fps 60 \\
    scenes/shorts/g9_q1_iv.py G9Q1Iv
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
from components.g9 import VennPair  # noqa: E402

OPTIONS = ["A. 23", "B. 15", "C. 9", "D. 40"]

ONLY_A, BOTH, ONLY_B = 15, 15, 20
VENN_Y = -0.75
EQ_Y = 0.55
ANSWER_Y = -2.45


class G9Q1Iv(G9Short):
    scene_id = "shorts.g9_q1_iv"
    reference = "Q.1 (iv)"
    question_lines = ("If n(A∪B) = 50, n(A) = 30", "and n(B) = 35, then",
                      "n(A∩B) is equal to:")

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

        venn = VennPair("A", "B", radius=0.85, offset=0.52)
        venn.move_to([0, VENN_Y, 0])

        with self.beat("step1") as t:
            self.clear_working(t, options, fraction=0.1)
            self.say(t, "The overlap is counted twice.", fraction=0.2)
            self.play(Create(venn.left), Create(venn.right),
                      run_time=t.fill(0.25))
            self.play(Write(venn.left_name), Write(venn.right_name),
                      run_time=t.fill(0.2))
            t.hold()

        formula = MathTex("50", "=", "30 + 35", "-", "x", font_size=EQ,
                          color=CHARCOAL)
        fit(formula)
        formula.move_to([0, EQ_Y, 0])

        with self.beat("step2") as t:
            self.say(t, "So subtract it once.", fraction=0.2)
            self.show(t, formula, fraction=0.4)
            t.hold()

        solved = MathTex("x", "=", "65 - 50", "=", "15", font_size=EQ,
                         color=SAGE)
        fit(solved)
        solved.move_to([0, EQ_Y, 0])

        with self.beat("step3") as t:
            self.play(FadeIn(venn.write("both", BOTH, color=TERRACOTTA)),
                      run_time=t.fill(0.2))
            self.clear_working(t, formula, fraction=0.08)
            self.show(t, solved, fraction=0.3)
            t.hold()

        picked = fit(serif(OPTIONS[1], ANSWER, TERRACOTTA))
        picked.move_to([0, ANSWER_Y, 0])

        with self.beat("answer") as t:
            # The rest of the Venn, from the answer: 30 - 15 on the left
            # and 35 - 15 on the right, which add with the overlap to
            # the 50 the question gave.
            self.say(t, "Fifteen in both sets.", fraction=0.16)
            self.play(FadeIn(venn.write("left", ONLY_A, color=CHARCOAL)),
                      FadeIn(venn.write("right", ONLY_B, color=CHARCOAL)),
                      run_time=t.fill(0.25))
            self.play(Write(picked), run_time=t.fill(0.3))
            t.hold()

        with self.beat("bhalay") as t:
            self.sign_off(t)
            t.hold()
