"""Short: Lahore Board 2026, Class 9 Maths, Q.1 (i) -- the conjugate product.

The question as printed: the product of (3 + root 5)(3 - root 5) is
prime, odd, irrational, or rational.

Checked before building:

  * (a + b)(a - b) = a^2 - b^2, so the product is 3^2 - (root 5)^2.
  * 3^2 = 9 and (root 5)^2 = 5, so the product is 4.
  * 4 is an integer, and every integer is rational (4 = 4/1), so D.
  * 4 is also even and not prime, which is why A and B are out; and it
    is plainly not irrational, which is C. The distractors are there to
    catch a student who multiplies out and keeps a root.

Timing: timings/shorts.g9_q1_i.json
Render: python -m manim render -qh -r 1080,1920 --fps 60 \\
    scenes/shorts/g9_q1_i.py G9Q1I
"""

from scenes.shorts.g9_base import (  # noqa: F401  (pins the portrait frame)
    ANSWER,
    CAPTION,
    EQ,
    G9Short,
    fit,
)

from manim import FadeIn, MathTex, VGroup, Write, DOWN  # noqa: E402

from brand import CHARCOAL, GAP_SM, GREY, SAGE, TERRACOTTA, serif  # noqa: E402

OPTIONS = [
    "A. Prime number",
    "B. Odd number",
    "C. Irrational number",
    "D. Rational number",
]

WORK_Y = (0.50, -0.35, -1.20)
ANSWER_Y = -2.00


class G9Q1I(G9Short):
    scene_id = "shorts.g9_q1_i"
    reference = "Q.1 (i)"
    question_lines = ("The product of", r"(3 + √5)(3 − √5) is:")

    def construct(self):
        with self.beat("open") as t:
            self.open_card(t, fraction=0.3)
            t.hold()

        options = VGroup(*[serif(line, CAPTION, GREY) for line in OPTIONS])
        options.arrange(DOWN, buff=GAP_SM * 0.9, aligned_edge=0 * DOWN)
        fit(options)
        options.move_to([0, 0.15, 0])

        with self.beat("question") as t:
            self.ask(t, fraction=0.4)
            self.play(FadeIn(options), run_time=t.fill(0.25))
            t.hold()

        rule = MathTex("(a + b)(a - b)", "=", "a^2 - b^2", font_size=EQ,
                       color=CHARCOAL)
        fit(rule)
        rule.move_to([0, WORK_Y[0], 0])

        with self.beat("step1") as t:
            # The options go before the working starts: four lines of
            # them and three of algebra do not share a portrait frame,
            # and the winning one comes back at the end.
            self.clear_working(t, options, fraction=0.1)
            self.say(t, "It is a difference of two squares.", fraction=0.2)
            self.show(t, rule, fraction=0.35)
            t.hold()

        substituted = MathTex(r"3^2 - (\sqrt{5})^2", "=", "9 - 5",
                              font_size=EQ, color=CHARCOAL)
        fit(substituted)
        substituted.move_to([0, WORK_Y[1], 0])

        with self.beat("step2") as t:
            self.say(t, "The roots square away.", fraction=0.2)
            self.show(t, substituted, fraction=0.4)
            t.hold()

        value = MathTex("=", "4", font_size=EQ, color=SAGE)
        value.move_to([0, WORK_Y[2], 0])

        with self.beat("step3") as t:
            self.say(t, "Nothing irrational is left.", fraction=0.2)
            self.show(t, value, fraction=0.35)
            t.hold()

        answer = MathTex(r"4 = \tfrac{4}{1}", font_size=ANSWER, color=SAGE)
        fit(answer)
        answer.move_to([0, ANSWER_Y, 0])
        picked = serif(OPTIONS[3], CAPTION, TERRACOTTA)
        fit(picked)
        picked.next_to(answer, DOWN, buff=GAP_SM * 1.1)

        with self.beat("answer") as t:
            # No caption on this beat: the option itself is the last
            # word, and a line under it would sit on its descenders.
            self.say(t, "A whole number is rational.", fraction=0.18)
            self.show(t, answer, fraction=0.3)
            self.play(Write(picked), run_time=t.fill(0.25))
            t.hold()

        with self.beat("bhalay") as t:
            self.sign_off(t)
            t.hold()
