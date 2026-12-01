"""Short: Lahore Board 2026, Class 9 Maths, Q.1 (xi) -- similar solids.

The question as printed: if the volume of two similar solids is 125 and
27, the ratio of their corresponding heights is.

Checked before building:

  * For similar solids, volumes go as the cube of the scale factor:
    V1/V2 = (h1/h2)^3.
  * 125/27 = (h1/h2)^3, so h1/h2 = cube root 125 / cube root 27 = 5/3.
  * 25:9 is the trap for a student who takes the square root instead of
    the cube root -- that is the AREA rule -- and 3:5 is the same answer
    the wrong way up.
  * The paper prints the volumes in cm^2. That is a misprint for cm^3,
    and nothing in the working depends on it, so the Short shows the
    numbers as printed and does not correct them on screen.

Timing: timings/shorts.g9_q1_xi.json
Render: python -m manim render -qh -r 1080,1920 --fps 60 \\
    scenes/shorts/g9_q1_xi.py G9Q1Xi
"""

from scenes.shorts.g9_base import (  # noqa: F401  (pins the portrait frame)
    ANSWER,
    CAPTION,
    EQ,
    G9Short,
    fit,
)

from manim import FadeIn, MathTex, Transform, VGroup, Write, DOWN  # noqa: E402

from brand import CHARCOAL, GAP_SM, GREY, SAGE, TERRACOTTA, serif  # noqa: E402

OPTIONS = ["A. 9 : 25", "B. 25 : 9", "C. 5 : 3", "D. 3 : 5"]

# One slot, not three. A display fraction at this size stands most of a
# unit tall, and three of them stacked overlap each other; the line is
# transformed into the next instead, which also reads as working rather
# than as a list.
WORK_Y = (-0.35,)
ANSWER_Y = -2.05


class G9Q1Xi(G9Short):
    scene_id = "shorts.g9_q1_xi"
    reference = "Q.1 (xi)"
    question_lines = ("Two similar solids have", "volumes 125 and 27.",
                      "Ratio of their heights?")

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

        rule = MathTex(r"\frac{V_1}{V_2} = \left(\frac{h_1}{h_2}\right)^3",
                       font_size=EQ, color=CHARCOAL)
        fit(rule)
        rule.move_to([0, WORK_Y[0], 0])

        with self.beat("step1") as t:
            self.clear_working(t, options, fraction=0.1)
            self.say(t, "Volume goes as the cube.", fraction=0.2)
            self.show(t, rule, fraction=0.4)
            t.hold()

        filled = MathTex(r"\frac{125}{27} = \left(\frac{h_1}{h_2}\right)^3",
                         font_size=EQ, color=CHARCOAL)
        fit(filled)
        filled.move_to([0, WORK_Y[0], 0])

        with self.beat("step2") as t:
            self.say(t, "Put the volumes in.", fraction=0.2)
            self.play(Transform(rule, filled), run_time=t.fill(0.4))
            t.hold()

        rooted = MathTex(r"\frac{h_1}{h_2} = \frac{\sqrt[3]{125}}"
                         r"{\sqrt[3]{27}} = \frac{5}{3}",
                         font_size=EQ, color=SAGE)
        fit(rooted)
        rooted.move_to([0, WORK_Y[0], 0])

        with self.beat("step3") as t:
            self.say(t, "So take the cube root, not the square root.",
                     fraction=0.2)
            self.play(Transform(rule, rooted), run_time=t.fill(0.4))
            t.hold()

        picked = fit(serif(OPTIONS[2], ANSWER, TERRACOTTA))
        picked.move_to([0, ANSWER_Y, 0])

        with self.beat("answer") as t:
            self.say(t, "Heights are in the ratio five to three.",
                     fraction=0.2)
            self.play(Write(picked), run_time=t.fill(0.35))
            t.hold()

        with self.beat("bhalay") as t:
            self.sign_off(t)
            t.hold()
