"""Short: Lahore Board 2026, Class 9 Maths, Q.2 (ii) -- simplify (64)^(3/4).

The question as printed: simplify 64 to the power three quarters.

Checked before building:

  * 64 = 2^6, so (64)^(3/4) = 2^(6 x 3/4) = 2^(18/4) = 2^(9/2).
  * 2^(9/2) = 2^4 x 2^(1/2) = 16 root 2.
  * As a decimal, 16 x 1.41421... = 22.627..., and 64^0.75 on a
    calculator is 22.627..., so the surd form is right.
  * This one does not come out whole. A student who expects an integer
    here is probably thinking of 16^(3/4) = 8 or 64^(2/3) = 16, and the
    honest answer to what is printed is a surd.

Timing: timings/shorts.g9_q2_ii.json
Render: python -m manim render -qh -r 1080,1920 --fps 60 \\
    scenes/shorts/g9_q2_ii.py G9Q2Ii
"""

from scenes.shorts.g9_base import (  # noqa: F401  (pins the portrait frame)
    ANSWER,
    CAPTION,
    EQ,
    G9Short,
    fit,
)

from manim import FadeIn, MathTex, Write, DOWN  # noqa: E402

from brand import CHARCOAL, GAP_SM, GREY, SAGE, TERRACOTTA, serif  # noqa: E402

WORK_Y = (0.50, -0.35, -1.20)
ANSWER_Y = -2.05


class G9Q2Ii(G9Short):
    scene_id = "shorts.g9_q2_ii"
    reference = "Q.2 (ii)"
    question_lines = ("Simplify:", "(64)^(3/4)")

    def construct(self):
        with self.beat("open") as t:
            self.open_card(t, fraction=0.3)
            t.hold()

        printed = MathTex(r"(64)^{\frac{3}{4}}", font_size=ANSWER,
                          color=CHARCOAL)
        fit(printed)
        printed.move_to([0, 0.3, 0])

        with self.beat("question") as t:
            # The question line says "Simplify:" and the expression is
            # set below it in maths type, not in the sentence: a surd
            # index written inline in Pango is a different shape from
            # the one the paper prints.
            self.ask(t, fraction=0.35)
            self.play(Write(printed), run_time=t.fill(0.3))
            t.hold()

        base = MathTex("64", "=", "2^6", font_size=EQ, color=CHARCOAL)
        fit(base)
        base.move_to([0, WORK_Y[0], 0])

        with self.beat("step1") as t:
            self.clear_working(t, printed, fraction=0.1)
            self.say(t, "Write the base as a power of two.", fraction=0.2)
            self.show(t, base, fraction=0.35)
            t.hold()

        powered = MathTex(r"(2^6)^{\frac{3}{4}}", "=",
                          r"2^{\frac{18}{4}}", "=", r"2^{\frac{9}{2}}",
                          font_size=EQ, color=CHARCOAL)
        fit(powered)
        powered.move_to([0, WORK_Y[1], 0])

        with self.beat("step2") as t:
            self.say(t, "Multiply the indices.", fraction=0.2)
            self.show(t, powered, fraction=0.4)
            t.hold()

        split = MathTex(r"2^{\frac{9}{2}}", "=", r"2^4 \times 2^{\frac12}",
                        font_size=EQ, color=CHARCOAL)
        fit(split)
        split.move_to([0, WORK_Y[2], 0])

        with self.beat("step3") as t:
            self.say(t, "Split off the whole part.", fraction=0.2)
            self.show(t, split, fraction=0.4)
            t.hold()

        answer = MathTex(r"16\sqrt{2}", font_size=ANSWER, color=SAGE)
        fit(answer)
        answer.move_to([0, ANSWER_Y, 0])
        decimal = fit(serif("≈ 22.6", CAPTION, GREY))
        decimal.next_to(answer, DOWN, buff=GAP_SM * 1.0)

        with self.beat("answer") as t:
            self.say(t, "Sixteen root two.", fraction=0.18)
            self.show(t, answer, fraction=0.3)
            self.play(FadeIn(decimal), run_time=t.fill(0.22))
            t.hold()

        with self.beat("bhalay") as t:
            self.sign_off(t)
            t.hold()
