"""Figures for the Class 9 past-paper Shorts: a Venn pair, a grid, dice.

Three small portrait figures. The Shorts frame is 4.5 units wide against
the lecture frame's 14.22, so everything here is built to about 4.0 and
raises rather than shrinks when a label will not fit -- a Short that
scaled itself down to fit would be unreadable on the phone it is made
for.

  * ``VennPair``   two overlapping circles with three slots to write in.
                   The arithmetic of n(A or B) = n(A) + n(B) - n(A and B)
                   is a picture before it is a formula, and the figure
                   fills in as the formula is solved.
  * ``PointGrid``  a small coordinate grid with two points and the right
                   triangle between them. The distance formula is
                   Pythagoras, and a student who sees the 3 and the 4 does
                   not have to take the 5 on trust.
  * ``DiceGrid``   thirty-six cells, one of them lit. Counting the
                   outcomes is the whole of the probability question.

``measure()`` prints every figure's extents; run it as
``python -m components.g9`` from the repo root after any change.
"""

from manim import (
    Circle,
    Dot,
    Line,
    Rectangle,
    VGroup,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
)

from brand import (
    CHARCOAL,
    GAP_SM,
    GREY,
    SAGE,
    SLATE,
    TERRACOTTA,
    mono,
    serif,
)

SHORT_SAFE = 4.0      # a 4.5-unit portrait frame, with a margin each side


def _fits(mobject, width=SHORT_SAFE, what="this figure"):
    if mobject.width > width:
        raise ValueError(
            f"{what} is {mobject.width:.2f} units wide and a Short allows "
            f"{width:.2f}. Shorten the label rather than scaling it down.")
    return mobject


class VennPair(VGroup):
    """Two overlapping sets, with somewhere to write each region's size."""

    def __init__(self, left_name="A", right_name="B", radius=1.05,
                 offset=0.62, size=30, color=SLATE, accent=TERRACOTTA):
        super().__init__()
        self.left = Circle(radius=radius, color=color, stroke_width=3)
        self.left.move_to(LEFT * offset)
        self.right = Circle(radius=radius, color=color, stroke_width=3)
        self.right.move_to(RIGHT * offset)

        # Under the circles, not over them. Above, a set's name sits at
        # the same height as the number written in its own region once
        # the circles are small enough for a Short.
        self.left_name = serif(left_name, size, color)
        self.left_name.next_to(self.left, DOWN, buff=GAP_SM * 0.5)
        self.left_name.shift(LEFT * offset * 0.7)
        self.right_name = serif(right_name, size, color)
        self.right_name.next_to(self.right, DOWN, buff=GAP_SM * 0.5)
        self.right_name.shift(RIGHT * offset * 0.7)

        self.add(self.left, self.right, self.left_name, self.right_name)
        _fits(self, what="The Venn pair")
        self.radius = radius
        self.filled = {}

    def slot(self, region):
        """Where a number goes, measured from the circles as they are now.

        Read off the circles rather than stored at build time: a scene
        that moves the figure after building it would otherwise write
        its numbers at the coordinates the circles used to be at, and
        three numbers floating off the figure is not something the
        acceptance checks can see.
        """
        left, right = self.left.get_center(), self.right.get_center()
        if region == "left":
            return left + LEFT * self.radius * 0.45
        if region == "right":
            return right + RIGHT * self.radius * 0.45
        if region == "both":
            return (left + right) / 2
        raise ValueError(
            f"{region!r} is not a region: use left, both or right.")

    def write(self, region, text, size=30, color=CHARCOAL):
        """A number in one of the three regions, kept for later."""
        label = serif(str(text), size, color)
        label.move_to(self.slot(region))
        self.filled[region] = label
        return label


class PointGrid(VGroup):
    """Two points, the segment between them, and the legs of the triangle.

    Axes are drawn with ticks but no numbers: the numbers that matter are
    the coordinates, and they are written on the points themselves.
    """

    def __init__(self, first, second, span=7, unit=0.40, size=24,
                 color=GREY, point_color=SLATE, leg_color=TERRACOTTA,
                 y_span=None):
        super().__init__()
        # Separate reaches: the points here go to 4 across and 6 up, and
        # an x-axis drawn as long as the y-axis pushes the figure's
        # centre away from the triangle that is the whole picture.
        self.unit, self.span = unit, span
        y_span = span if y_span is None else y_span
        self.y_span = y_span
        across_reach, up_reach = span * unit, y_span * unit

        self.x_axis = Line([-0.45, 0, 0], [across_reach + 0.3, 0, 0],
                           color=color, stroke_width=2.5)
        self.y_axis = Line([0, -0.45, 0], [0, up_reach + 0.3, 0],
                           color=color, stroke_width=2.5)
        self.ticks = VGroup()
        for step in range(1, span + 1):
            self.ticks.add(Line([step * unit, -0.08, 0],
                                [step * unit, 0.08, 0], color=color,
                                stroke_width=2))
        for step in range(1, y_span + 1):
            self.ticks.add(Line([-0.08, step * unit, 0],
                                [0.08, step * unit, 0], color=color,
                                stroke_width=2))

        self.first_point = Dot(self.at(first), radius=0.075,
                               color=point_color)
        self.second_point = Dot(self.at(second), radius=0.075,
                                color=point_color)
        self.first_label = _fits(
            serif(f"({first[0]}, {first[1]})", size, point_color),
            what="The first coordinate label")
        self.first_label.next_to(self.first_point, LEFT, buff=GAP_SM * 0.5)
        self.second_label = _fits(
            serif(f"({second[0]}, {second[1]})", size, point_color),
            what="The second coordinate label")
        # Above the point, not beside it: beside it the label lands on
        # the vertical leg's own number, and the two read as one.
        self.second_label.next_to(self.second_point, UP, buff=GAP_SM * 0.5)

        self.join = Line(self.at(first), self.at(second), color=point_color,
                         stroke_width=3.5)
        corner = (second[0], first[1])
        self.across = Line(self.at(first), self.at(corner), color=leg_color,
                           stroke_width=3.5)
        self.up = Line(self.at(corner), self.at(second), color=leg_color,
                       stroke_width=3.5)
        self.across_label = serif(str(abs(second[0] - first[0])), size,
                                  leg_color)
        self.across_label.next_to(self.across, DOWN, buff=GAP_SM * 0.5)
        self.up_label = serif(str(abs(second[1] - first[1])), size,
                              leg_color)
        # Inside the triangle, to the left of the vertical leg: outside
        # it the number climbs to the top of the figure and meets the
        # caption above it.
        self.up_label.next_to(self.up, LEFT, buff=GAP_SM * 0.5)

        self.add(self.x_axis, self.y_axis, self.ticks)
        # Every piece in one group. A scene that moved the axes and the
        # legs separately -- because it listed them by hand -- left the
        # triangle floating away from its own points, and no check can
        # see a figure that has come apart.
        self.all = VGroup(self.x_axis, self.y_axis, self.ticks,
                          self.first_point, self.second_point,
                          self.first_label, self.second_label,
                          self.join, self.across, self.up,
                          self.across_label, self.up_label)
        _fits(VGroup(self.x_axis, self.y_axis, self.ticks,
                     self.first_label, self.second_label),
              what="The coordinate grid")

    def at(self, point):
        return [point[0] * self.unit, point[1] * self.unit, 0]


class DiceGrid(VGroup):
    """Every way two dice can land: six rows, six columns, one lit."""

    def __init__(self, cell=0.56, gap=0.07, color=SLATE, lit=TERRACOTTA,
                 size=22):
        super().__init__()
        self.cells = []
        span = 6 * cell + 5 * gap
        left = -span / 2 + cell / 2
        for row in range(6):
            made = []
            for col in range(6):
                box = Rectangle(width=cell, height=cell, color=color,
                                stroke_width=2)
                box.set_fill(color, opacity=0.08)
                box.move_to([left + col * (cell + gap),
                             left + row * (cell + gap), 0])
                made.append(box)
                self.add(box)
            self.cells.append(made)
        self.lit_color = lit
        _fits(self, what="The dice grid")
        # No axis labels on this one. A rotated "second die" down the
        # side takes the figure to 4.15 units in a frame that allows
        # 4.00, and the caption under it says what the rows and columns
        # are in words anyway.

    def light(self, row, col):
        box = self.cells[row][col]
        return [box.animate.set_stroke(self.lit_color)
                .set_fill(self.lit_color, opacity=0.9)]

    def count(self):
        return sum(len(row) for row in self.cells)


def measure():
    """Print the extents, and check the counts the figures assert."""
    from manim import config

    config.background_color = "#F4F0E6"
    config.frame_height, config.frame_width = 8.0, 4.5

    venn = VennPair("A", "B")
    print(f"VennPair   {venn.width:5.2f} x {venn.height:5.2f}")
    filled = VGroup(venn, venn.write("left", 15), venn.write("both", 15),
                    venn.write("right", 20))
    print(f"  filled   {filled.width:5.2f} x {filled.height:5.2f}")

    grid = PointGrid((1, 2), (4, 6))
    whole = VGroup(grid, grid.first_point, grid.second_point,
                   grid.first_label, grid.second_label, grid.join,
                   grid.across, grid.up, grid.across_label, grid.up_label)
    print(f"PointGrid  {whole.width:5.2f} x {whole.height:5.2f}")

    dice = DiceGrid()
    print(f"DiceGrid   {dice.width:5.2f} x {dice.height:5.2f}"
          f"  cells {dice.count()}")

    # The arithmetic the Venn figure is about to assert on screen.
    only_a, both, only_b = 15, 15, 20
    print(f"  n(A)={only_a + both}, n(B)={both + only_b}, "
          f"n(A or B)={only_a + both + only_b}")


if __name__ == "__main__":
    measure()
