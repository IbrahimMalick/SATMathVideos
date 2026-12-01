"""Base class for the Lahore Board 2026 Class 9 past-paper Shorts.

Each Short takes one question from the paper, shows it the way it is
printed -- paper, then question number -- and works it through to the
answer, over a bhangra bed that ends on the shout. The frame, the strap,
the question chip, the caption slot and the closing card are the same on
all of them, so the individual scenes hold only their own mathematics.

The question is set in our own type from the transcribed text. No page
from the paper appears on screen: the reference is named instead, which
is what the channel does with Cambridge papers too.

There is no narration on these, so the beats are hand-authored to the
music rather than resolved against a recording, the way
shorts.max_rectangle already is. That is not a departure from the house
rule -- the rule exists so animation is never hand-tuned to guess at a
delivery, and here there is no delivery to guess at.

Import this module BEFORE anything that reads the frame size: it pins the
portrait frame at import time, the way every Short in this repo does.
"""

from manim import (
    FadeIn,
    FadeOut,
    Transform,
    VGroup,
    Write,
    DOWN,
    UP,
    config,
)

# Portrait: manim keeps frame_width fixed by default, which would make the
# frame 25 units tall. Pin the intended 4.5 x 8 frame instead.
config.frame_height = 8.0
config.frame_width = 4.5

from brand import (  # noqa: E402
    CHARCOAL,
    GAP_SM,
    GREY,
    SAGE,
    TERRACOTTA,
    mono,
    serif,
)
from scenes.base import SATScene  # noqa: E402

STRAP = 28        # the paper, running along the top
REF = 30          # the question number, as the paper prints it
Q = 32            # the question itself
CAPTION = 28      # the running line of explanation
EQ = 44           # a line of working
ANSWER = 56       # the boxed answer
SIGN_OFF = 60     # the closing shout

MAX_W = 4.0       # nothing may run wider in a 4.5-unit frame

QUESTION_Y = 2.35   # the question sits under the chip
# The caption leads each step rather than trailing it: in a portrait
# frame the eye runs top to bottom, and a line under the answer both
# reads late and crowds whatever the answer sits on.
CAPTION_Y = 1.20
# Nothing goes below this: the bottom of a Short is covered by YouTube's
# own title, channel name and buttons, and working printed under them is
# working the student never sees.
FLOOR = -2.85


def fit(mobject, width=MAX_W):
    """Guard rail: nothing may run off the 4.5-unit-wide frame."""
    if mobject.width > width:
        mobject.scale_to_fit_width(width)
    return mobject


class G9Short(SATScene):
    """Portrait Short on one question from the 2026 Class 9 paper."""

    paper = "Lahore Board 2026 · Maths 9"
    reference = "Q."          # every scene sets this, as printed
    question_lines = ()       # the question, in our own type

    def setup(self):
        super().setup()
        self.strap = fit(mono(self.paper, STRAP, GREY))
        self.strap.to_edge(UP, buff=GAP_SM * 1.1)
        self.chip = fit(mono(self.reference, REF, TERRACOTTA))
        self.chip.next_to(self.strap, DOWN, buff=GAP_SM * 0.9)
        self.keep = [self.strap, self.chip]
        self.caption_holder = None
        self.caption_y = CAPTION_Y

    # -------------------------------------------------------------- helpers

    def open_card(self, t, fraction=0.3):
        """The paper, then the question number as the paper prints it."""
        self.add(self.strap)
        self.play(Write(self.chip), run_time=t.fill(fraction))
        return self.chip

    def ask(self, t, fraction=0.5, color=CHARCOAL, size=Q):
        """The question, set in our own type, centred under the chip."""
        block = VGroup(*[serif(line, size, color)
                         for line in self.question_lines])
        block.arrange(DOWN, buff=GAP_SM * 0.8)
        fit(block)
        block.move_to([0, QUESTION_Y - block.height / 2 + 0.3, 0])
        self.question = block
        # A three-line question reaches lower than a two-line one, and
        # the caption under it has to move with it rather than sitting
        # at a constant height that works for one of them.
        self.caption_y = min(CAPTION_Y, block.get_bottom()[1] - 0.38)
        self.play(Write(block), run_time=t.fill(fraction))
        return block

    def say(self, t, *texts, fraction=0.2, color=GREY, size=CAPTION):
        """The running line of explanation, swapped in place.

        One slot rather than a growing column, and one Text with
        newlines rather than a group of them: a two-line group
        transformed into a one-line group leaves both old lines morphing
        onto the same spot and sitting there for the rest of the Short.
        """
        line = fit(serif("\n".join(texts), size, color))
        line.move_to([0, self.caption_y, 0])
        if self.caption_holder is None or self.caption_holder not in self.mobjects:
            self.caption_holder = line
            self.play(FadeIn(line), run_time=t.fill(fraction))
        else:
            self.play(Transform(self.caption_holder, line),
                      run_time=t.fill(fraction))
        return self.caption_holder

    def show(self, t, mobject, fraction=0.3, how=Write):
        """One piece of working, wherever the scene has put it."""
        if mobject.get_bottom()[1] < FLOOR:
            raise ValueError(
                f"Something reaches y={mobject.get_bottom()[1]:.2f}, under "
                f"the {FLOOR} floor, where a phone's own buttons cover it.")
        self.play(how(mobject), run_time=t.fill(fraction))
        return mobject

    def clear_working(self, t, *mobjects, fraction=0.1):
        present = [m for m in mobjects if m is not None and m in self.mobjects]
        if present:
            self.play(*[FadeOut(m) for m in present],
                      run_time=t.fill(fraction))

    def sign_off(self, t, fraction=0.3):
        """Bhalay bhalay, over the shout at the end of the bed."""
        card = VGroup(
            serif("Bhalay Bhalay!", SIGN_OFF, TERRACOTTA),
            serif(self.paper.replace(" · ", " "), CAPTION, GREY),
            serif("The Digital Tutor", Q, CHARCOAL),
        ).arrange(DOWN, buff=GAP_SM * 2.2)
        fit(card)
        keep = {id(m) for m in (self.strap,)}
        going = [m for m in self.mobjects if id(m) not in keep]
        self.play(*[FadeOut(m) for m in going], run_time=t.fill(0.12))
        self.play(Write(card[0]), run_time=t.fill(fraction))
        self.play(FadeIn(card[1]), FadeIn(card[2]), run_time=t.fill(0.2))
        return card
