"""Figures for the Python chapter: a snippet, and what it prints.

Two figures and a helper.

  * ``RunBox``    a Python snippet beside the output it produces. The
                  whole chapter is "type this, see that", and a snippet
                  with no output on screen is half the lesson. The
                  output sits in its own panel, revealed line by line,
                  so a frame can show the code before the result and
                  the student can answer first.
  * ``ValueBox``  a named box with a value in it, for the one idea the
                  chapter turns on: a variable's value can change while
                  its name does not.
  * ``prompt``    a mono line in the colour of a console prompt, for
                  the "Enter your name:" moments.

``RunBox`` holds a ``CodeBlock`` rather than replacing it: the lighting
of one line at a time is already right, and this adds the panel beside
it. ``ValueBox`` is a near relation of ``VarBox`` in
components.programming, which is about pseudocode and refuses to let a
constant change; this one is about Python, where the whole point is
that it can.

Sized for the 14.22 x 8 landscape frame at scale 1.0. Where a label
will not fit these raise rather than shrink.

``measure()`` prints every figure's extents; run it as
``python -m components.python`` from the repo root.
"""

from manim import Line, Rectangle, RoundedRectangle, VGroup, DOWN, LEFT, RIGHT, UP

from brand import (
    CHARCOAL,
    GAP_LG,
    GAP_MD,
    GAP_SM,
    GREY,
    LABEL_SIZE,
    MARGIN_SIZE,
    SAGE,
    SLATE,
    TERRACOTTA,
    mono,
    serif,
)
from components.software import CodeBlock

FRAME_SAFE = 12.6


def prompt(text, size=MARGIN_SIZE, color=GREY):
    """A console prompt, or what the user typed at one."""
    return mono(text, size, color)


class RunBox(VGroup):
    """A snippet of Python, and the output panel beside it.

    ``outputs`` is what the program prints, one entry per line. The
    panel is drawn empty and the lines are revealed by the scene, so a
    frame can hold the question -- what does this print? -- before it
    holds the answer.
    """

    def __init__(self, code, outputs=(), size=MARGIN_SIZE, gap=GAP_LG * 0.9,
                 color=SLATE, out_color=CHARCOAL, width=FRAME_SAFE,
                 title="Output", pad=GAP_MD * 0.9, stack=False,
                 leading=GAP_SM * 1.25, panel=True):
        super().__init__()
        # Leading is worth passing through: at the default, eight lines
        # of the chapter's final program are 5.1 units tall before the
        # output panel is added, and a heading leaves 5.67.
        self.code = CodeBlock(code, size=size, width=width,
                              leading=leading)
        self.lines = self.code.lines

        self.outputs = VGroup(*[mono(str(text), size, out_color)
                                for text in outputs])
        if len(self.outputs):
            self.outputs.arrange(DOWN, buff=GAP_SM * 0.9, aligned_edge=LEFT)

        if not panel:
            # Code on its own. The chapter's final program is six lines
            # and fills the frame; its output gets a frame of its own.
            self.screen = VGroup()
            self.panel = self.title = None
            self.side_by_side = False
            self.add(self.code)
            return

        self.title = mono(title, size, GREY)
        inner_w = max(self.outputs.width if len(self.outputs) else 0.0,
                      self.title.width) + pad * 2
        inner_h = ((self.outputs.height if len(self.outputs) else 0.4)
                   + pad * 2)
        self.panel = RoundedRectangle(width=inner_w, height=inner_h,
                                      corner_radius=0.08, color=GREY,
                                      stroke_width=2)
        self.panel.set_fill(GREY, opacity=0.06)
        if len(self.outputs):
            self.outputs.move_to(self.panel)
        self.title.next_to(self.panel, UP, buff=GAP_SM * 0.6)
        self.title.align_to(self.panel, LEFT)
        self.screen = VGroup(self.panel, self.title, self.outputs)

        # Side by side where there is room, stacked where the code is
        # long: a snippet of 33 characters and a panel beside it is
        # 12.9 units in a frame that allows 12.6.
        side_by_side = (not stack
                        and self.code.width + gap + self.panel.width <= width)
        if side_by_side:
            self.screen.next_to(self.code, RIGHT, buff=gap)
        else:
            self.screen.next_to(self.code, DOWN, buff=GAP_MD * 1.1)
            self.screen.align_to(self.code, LEFT)
        self.side_by_side = side_by_side

        self.add(self.code, self.screen)
        if self.width > width:
            raise ValueError(
                f"The snippet and its output are {self.width:.2f} units "
                f"wide, over the {width:.2f} the frame allows. Shorten a "
                "line rather than scaling it down.")

    def output(self, index):
        return self.outputs[index]

    def frame(self):
        """The empty panel and its label, drawn before any output."""
        return VGroup(self.panel, self.title)

    def light(self, index, color=TERRACOTTA):
        return self.code.light(index, color)

    def settle(self):
        return self.code.settle()


class ValueBox(VGroup):
    """A named box with a value in it, and a way to change the value.

    ``assign`` hands back the old and the new value so a scene can
    transform one into the other. The name stays put while the value
    changes, which is the whole of what a variable is.
    """

    def __init__(self, name, value, width=3.0, height=1.05,
                 size=LABEL_SIZE, color=SLATE, name_color=GREY):
        super().__init__()
        self.width_units, self.size = width, size
        self.box = Rectangle(width=width, height=height, color=color,
                             stroke_width=2.5)
        self.box.set_fill(color, opacity=0.1)
        self.name = mono(str(name), size, name_color)
        if self.name.width > width:
            raise ValueError(
                f"The name {name!r} is {self.name.width:.2f} units wide on "
                f"a {width:.2f}-unit box. Shorten it.")
        self.name.next_to(self.box, UP, buff=GAP_SM * 0.8)
        self.value = self._value(value)
        self.add(self.box, self.name, self.value)

    def _value(self, value, color=CHARCOAL):
        body = mono(str(value), self.size, color)
        if body.width > self.width_units - GAP_SM:
            raise ValueError(
                f"The value {value!r} is {body.width:.2f} units wide in a "
                f"{self.width_units:.2f}-unit box. Shorten it.")
        body.move_to(self.box)
        return body

    def assign(self, value, color=CHARCOAL):
        replacement = self._value(value, color)
        old = self.value
        self.remove(old)
        self.add(replacement)
        self.value = replacement
        return old, replacement

    def light(self, color=TERRACOTTA):
        return [self.box.animate.set_stroke(color)
                .set_fill(color, opacity=0.16)]

    def settle(self, color=SLATE):
        return [self.box.animate.set_stroke(color)
                .set_fill(color, opacity=0.1)]


def measure():
    """Print the extents of the figures this chapter leans on."""
    from manim import config

    config.background_color = "#F4F0E6"

    samples = [
        (['print("Hello")'], ["Hello"]),
        (["marks = 85", "print(marks)", "", "marks = 95", "print(marks)"],
         ["85", "95"]),
        (['name = input("Enter your name: ")', "print(name)"], ["Ibrahim"]),
        (["name = input(\"Enter your name: \")",
          "marks1 = int(input(\"Enter first marks: \"))",
          "marks2 = int(input(\"Enter second marks: \"))",
          "",
          "total = marks1 + marks2",
          "",
          'print("Student:", name)',
          'print("Total Marks:", total)'],
         ["Student: Ali", "Total Marks: 170"]),
    ]
    for code, out in samples:
        box = RunBox(code, out)
        side = "side" if box.side_by_side else "stacked"
        print(f"RunBox {len(code)} lines  {box.width:5.2f} x "
              f"{box.height:5.2f}  {side}")

    box = ValueBox("marks", 85)
    print(f"ValueBox        {box.width:5.2f} x {box.height:5.2f}")
    old, new = box.assign(95)
    print(f"  assign 85 -> {new.text}")


if __name__ == "__main__":
    measure()
