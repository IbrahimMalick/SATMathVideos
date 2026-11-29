"""Chapter 8 drawn: a box with a name, a remainder, a module, a table of cells.

Four figures. Most of this chapter is pseudocode, and ``CodeBlock``
already lights one line at a time, which is what pseudocode needs; these
are the four places where a picture says something the code cannot.

  * ``VarBox``     a named box with a value in it. A variable's value is
                   replaced on screen and a constant's is not, which is
                   the whole distinction, and it is a thing that happens
                   rather than a sentence.
  * ``Remainder``  seventeen squares in groups of five. DIV is how many
                   whole groups, MOD is what is left over, and a student
                   who has seen the leftovers coloured does not have to
                   remember which word means which.
  * ``ModuleBox``  a procedure or a function: arguments going in, and --
                   for a function only -- a value coming back out. The
                   returned value is a separate arrow, because "a
                   function returns a value and a procedure does not" is
                   the line the syllabus marks.
  * ``Grid2D``     a two-dimensional array with its row and column
                   indices showing, so "use both indices" is visible
                   rather than asserted.

Sized for the 14.22 x 8 landscape frame at scale 1.0. Where a label will
not fit these raise rather than shrink, so the fix is a shorter label and
never a quietly illegible frame.

``measure()`` prints every figure's extents; run it as
``python -m components.programming`` from the repo root after any change.
"""

from manim import (
    Arrow,
    Rectangle,
    RoundedRectangle,
    VGroup,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
)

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

FRAME_SAFE = 12.6

# The division the lecture works through.
DIVIDEND, DIVISOR = 17, 5

# A seating plan: four rows of five seats.
SEATS = (4, 5)


def _fits(label, width, what):
    if label.width > width - GAP_SM * 0.8:
        raise ValueError(
            f"{what} is {label.width:.2f} units wide in a {width:.2f}-unit "
            "box. Shorten it.")
    return label


class VarBox(VGroup):
    """A named store with a value in it, and a way to change the value.

    ``assign`` returns animations that replace what is inside, which is
    the difference between a variable and a constant acted out rather
    than stated. The name sits above the box, not in it, so the value
    has the box to itself and a replacement does not shift the name.
    """

    def __init__(self, name, value, width=3.0, height=1.05,
                 size=LABEL_SIZE, color=SLATE, fixed=False):
        super().__init__()
        self.width_units, self.size, self.fixed = width, size, fixed
        self.box = Rectangle(width=width, height=height, color=color,
                             stroke_width=2.5)
        self.box.set_fill(color, opacity=0.1)
        self.name = _fits(mono(name, size, GREY), width + GAP_MD,
                          f"Name {name!r}")
        self.name.next_to(self.box, UP, buff=GAP_SM * 0.8)
        self.value = _fits(serif(str(value), size, CHARCOAL), width,
                           f"Value {value!r}")
        self.value.move_to(self.box)
        self.add(self.box, self.name, self.value)

    def assign(self, new_value, color=None):
        """Animations that put a different value in the box."""
        if self.fixed:
            raise ValueError(
                f"{self.name.text} is a constant here. A figure that lets "
                "a constant change says the opposite of the lesson.")
        colour = CHARCOAL if color is None else color
        replacement = _fits(serif(str(new_value), self.size, colour),
                            self.width_units, f"Value {new_value!r}")
        replacement.move_to(self.box)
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


class Remainder(VGroup):
    """Seventeen squares in groups of five: DIV is the groups, MOD the rest.

    Drawn rather than asserted. The two words are the ones students swap
    over, and a picture where the leftovers are a different colour from
    the whole groups cannot be read the wrong way round.
    """

    def __init__(self, total=DIVIDEND, divisor=DIVISOR, side=0.52,
                 gap=0.12, group_gap=0.5, size=MARGIN_SIZE,
                 color=SLATE, left_over=TERRACOTTA, safe=FRAME_SAFE):
        super().__init__()
        whole, rest = divmod(total, divisor)
        self.whole, self.rest = whole, rest

        span = total * side + (total - whole) * gap + whole * group_gap
        if span > safe:
            raise ValueError(
                f"{total} squares run {span:.2f} units and the frame "
                f"allows {safe:.2f}. Use a smaller side.")

        self.squares, self.groups = VGroup(), []
        x = -span / 2 + side / 2
        for index in range(total):
            in_group = index // divisor
            square = Rectangle(width=side, height=side, stroke_width=2.5,
                               color=color if in_group < whole
                               else left_over)
            square.set_fill(square.get_color(), opacity=0.14)
            square.move_to([x, 0, 0])
            self.squares.add(square)
            x += side + gap
            if index < total - 1 and (index + 1) % divisor == 0:
                x += group_gap - gap
        for g in range(whole):
            self.groups.append(
                VGroup(*self.squares[g * divisor:(g + 1) * divisor]))
        self.left_over = VGroup(*self.squares[whole * divisor:])

        self.div_label = serif(f"DIV: {whole} whole groups", size, color)
        self.mod_label = serif(f"MOD: {rest} left over", size, left_over)
        self.add(self.squares)

    def labels_under(self, buff=GAP_MD):
        """The two captions, each under the part of the row it names."""
        self.div_label.next_to(VGroup(*self.groups), DOWN, buff=buff)
        self.div_label.move_to([VGroup(*self.groups).get_center()[0],
                                self.div_label.get_center()[1], 0])
        self.mod_label.next_to(self.left_over, DOWN, buff=buff)
        spot = min(self.left_over.get_center()[0],
                   FRAME_SAFE / 2 - self.mod_label.width / 2)
        self.mod_label.move_to([spot, self.mod_label.get_center()[1], 0])
        return self.div_label, self.mod_label


class ModuleBox(VGroup):
    """A procedure or a function, with what goes in and what comes back.

    A function gets a return arrow and a procedure does not, which is
    the distinction the syllabus asks for in words and this figure makes
    in a line.
    """

    def __init__(self, name, params, returns=None, width=4.6, height=1.3,
                 size=MARGIN_SIZE, color=SLATE, safe=FRAME_SAFE):
        super().__init__()
        self.box = RoundedRectangle(width=width, height=height,
                                    corner_radius=0.12, color=color,
                                    stroke_width=2.5)
        self.box.set_fill(color, opacity=0.1)
        self.label = _fits(mono(name, size, CHARCOAL), width,
                           f"Module name {name!r}")
        self.label.move_to(self.box)

        self.params = _fits(mono(", ".join(params), size, GREY), 5.0,
                            "The parameter list")
        # Closer than a full GAP_LG: at that distance the returned
        # value of a function reaches within three tenths of a unit of
        # the frame edge, which reads as falling off it.
        self.params.next_to(self.box, LEFT, buff=GAP_MD * 1.2)
        self.into = Arrow(self.params.get_right(), self.box.get_left(),
                          color=GREY, stroke_width=3.5, buff=0.12,
                          max_tip_length_to_length_ratio=0.3)

        self.returns = None
        self.back = None
        if returns is not None:
            self.returns = _fits(mono(str(returns), size, SAGE), 4.4,
                                 "The returned value")
            self.returns.next_to(self.box, RIGHT, buff=GAP_MD * 1.2)
            self.back = Arrow(self.box.get_right(),
                              self.returns.get_left(), color=SAGE,
                              stroke_width=3.5, buff=0.12,
                              max_tip_length_to_length_ratio=0.3)

        self.add(self.box, self.label)
        self.all = VGroup(self.box, self.label, self.params, self.into)
        if self.returns is not None:
            self.all.add(self.returns, self.back)
        if self.all.width > safe:
            raise ValueError(
                f"The module figure runs {self.all.width:.2f} units.")


class Grid2D(VGroup):
    """A two-dimensional array, with both indices on show.

    The row numbers run down the left and the column numbers across the
    top, because the error this figure is for is using one index where
    two are needed, and an unlabelled grid cannot show it.
    """

    def __init__(self, rows=SEATS[0], cols=SEATS[1], cell=1.25,
                 height=0.72, gap=0.1, size=MARGIN_SIZE, color=SLATE,
                 contents=None, safe=FRAME_SAFE):
        super().__init__()
        self.rows, self.cols = rows, cols
        span = cols * cell + (cols - 1) * gap
        if span + 1.2 > safe:
            raise ValueError(
                f"{cols} columns run {span:.2f} units and the frame, with "
                f"room for the row numbers, allows {safe - 1.2:.2f}.")

        self.cells = []
        self.texts = []
        left = -span / 2 + cell / 2
        top = (rows - 1) * (height + gap) / 2
        for r in range(rows):
            row_cells, row_texts = [], []
            for c in range(cols):
                box = Rectangle(width=cell, height=height, color=color,
                                stroke_width=2)
                box.set_fill(color, opacity=0.08)
                box.move_to([left + c * (cell + gap),
                             top - r * (height + gap), 0])
                row_cells.append(box)
                self.add(box)
                if contents is not None:
                    text = _fits(serif(str(contents[r][c]), size, CHARCOAL),
                                 cell, "A cell value")
                    text.move_to(box)
                    row_texts.append(text)
                    self.add(text)
            self.cells.append(row_cells)
            self.texts.append(row_texts)

        self.row_numbers = VGroup()
        for r in range(rows):
            number = mono(str(r + 1), size, GREY)
            number.next_to(self.cells[r][0], LEFT, buff=GAP_SM * 1.2)
            self.row_numbers.add(number)
        self.col_numbers = VGroup()
        for c in range(cols):
            number = mono(str(c + 1), size, GREY)
            number.next_to(self.cells[0][c], UP, buff=GAP_SM * 0.9)
            self.col_numbers.add(number)
        self.add(self.row_numbers, self.col_numbers)

    def light(self, row, col, color=TERRACOTTA):
        return [self.cells[row][col].animate.set_stroke(color)
                .set_fill(color, opacity=0.2)]

    def settle(self, row, col, color=SLATE):
        return [self.cells[row][col].animate.set_stroke(color)
                .set_fill(color, opacity=0.08)]

    def light_row(self, row, color=SAGE):
        return [box.animate.set_stroke(color).set_fill(color, opacity=0.16)
                for box in self.cells[row]]

    def settle_row(self, row, color=SLATE):
        return [box.animate.set_stroke(color).set_fill(color, opacity=0.08)
                for box in self.cells[row]]


def measure():
    """Print every figure's extents, and check the arithmetic drawn."""
    from manim import config

    config.background_color = "#F4F0E6"

    score = VarBox("Score", 75)
    print(f"VarBox        {score.width:6.2f} x {score.height:5.2f}")

    rest = Remainder()
    div, mod = rest.labels_under()
    whole = VGroup(rest, div, mod)
    print(f"Remainder     {whole.width:6.2f} x {whole.height:5.2f}  "
          f"(y {whole.get_bottom()[1]:.2f} to {whole.get_top()[1]:.2f})")
    print(f"  {DIVIDEND} DIV {DIVISOR} = {rest.whole}, "
          f"{DIVIDEND} MOD {DIVISOR} = {rest.rest}  "
          f"({len(rest.groups)} groups drawn, "
          f"{len(rest.left_over)} left over)")

    func = ModuleBox("Square(Number)", ["Number"], returns="Number * Number")
    print(f"ModuleBox     {func.all.width:6.2f} x {func.all.height:5.2f}")
    proc = ModuleBox("DisplayResult", ["Name", "Mark"])
    print(f"  no return:  {proc.all.width:6.2f} x {proc.all.height:5.2f}")

    seats = Grid2D()
    print(f"Grid2D        {seats.width:6.2f} x {seats.height:5.2f}  "
          f"(y {seats.get_bottom()[1]:.2f} to {seats.get_top()[1]:.2f})")

    # The one thing a width guard cannot see: a value that did not change.
    before = score.value.text
    score.assign(82)
    print(f"  assign: {before} -> {score.value.text}")
    fixed = VarBox("MaxMark", 100, color=SAGE, fixed=True)
    try:
        fixed.assign(90)
        print("  CONSTANT CHANGED -- the guard did not hold")
    except ValueError:
        print("  a constant refuses to be assigned to")


if __name__ == "__main__":
    measure()
