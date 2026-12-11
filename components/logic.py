"""Chapter 10 drawn: the six gates, truth tables, and circuits.

Three figures, and between them they are the whole chapter.

  * ``Gate``        one logic gate in its standard shape -- the D-body
                    for AND, the curved back and pointed nose for OR,
                    the triangle for NOT, and the bubble on the output
                    wherever the result is inverted. The bubble is the
                    convention the syllabus asks students to read, so
                    it is drawn, not described.
  * ``TruthTable``  every input combination in binary-counting order,
                    with a column per gate. Every cell is computed from
                    the gate functions, never typed, so a table cannot
                    print a row that its own logic does not produce.
  * ``Circuit``     gates placed in columns with wires between them.
                    One group holds the gates, the wires and the
                    labels, so a scene that moves the circuit moves all
                    of it; a circuit whose wires stayed behind would be
                    wrong in a way no acceptance check can see.

``truth_rows(n)`` is the counting order the chapter insists on, and
``GATES`` holds the six rules as Python functions. Both are exported
because the scene says things like "the XOR pattern is 0, 1, 1, 0", and
that sentence should be read off the same functions that drew the
table.

Sized for the 14.22 x 8 landscape frame at scale 1.0. Where a label
will not fit these raise rather than shrink.

``measure()`` prints every figure's extents and checks the gate
arithmetic; run it as ``python -m components.logic`` from the repo root.
"""

import numpy as np

from manim import Circle, Line, VGroup, VMobject, DOWN, LEFT, RIGHT, UP

from brand import (
    CHARCOAL,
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

# A cubic Bezier approximates a quarter circle with its handles this far
# along the tangents. Standard constant; the error is under a thousandth
# of the radius, which at 135 pixels per unit is invisible.
KAPPA = 0.5523

GATES = {
    "NOT": lambda a: 1 - a,
    "AND": lambda a, b: a & b,
    "OR": lambda a, b: a | b,
    "NAND": lambda a, b: 1 - (a & b),
    "NOR": lambda a, b: 1 - (a | b),
    "XOR": lambda a, b: a ^ b,
}

# The order the chapter teaches them in.
GATE_ORDER = ("NOT", "AND", "OR", "NAND", "NOR", "XOR")

INVERTED = ("NOT", "NAND", "NOR")


def truth_rows(count):
    """Every combination of ``count`` inputs, in binary-counting order.

    The chapter's one rule about truth tables is that the rows are
    counted rather than invented, so they are counted here too.
    """
    if not 1 <= count <= 4:
        raise ValueError(f"{count} inputs is outside what a table shows.")
    return [tuple((row >> (count - 1 - bit)) & 1 for bit in range(count))
            for row in range(2 ** count)]


def apply(kind, *values):
    """One gate's rule, by name."""
    if kind not in GATES:
        raise ValueError(f"{kind!r} is not one of {', '.join(GATES)}.")
    return GATES[kind](*values)


def _and_body(width, height):
    """A flat back, a flat top and bottom, and a semicircular nose."""
    radius = height / 2
    straight = width - radius
    body = VMobject()
    body.start_new_path(np.array([-width / 2, height / 2, 0]))
    body.add_line_to(np.array([-width / 2 + straight, height / 2, 0]))
    nose = -width / 2 + straight
    body.add_cubic_bezier_curve_to(
        np.array([nose + radius * KAPPA, height / 2, 0]),
        np.array([nose + radius, radius * KAPPA, 0]),
        np.array([nose + radius, 0, 0]))
    body.add_cubic_bezier_curve_to(
        np.array([nose + radius, -radius * KAPPA, 0]),
        np.array([nose + radius * KAPPA, -height / 2, 0]),
        np.array([nose, -height / 2, 0]))
    body.add_line_to(np.array([-width / 2, -height / 2, 0]))
    body.add_line_to(np.array([-width / 2, height / 2, 0]))
    return body


def _or_body(width, height, back=0.3, shift=0.0):
    """A concave back and two curves meeting at a point."""
    left = -width / 2 + shift
    body = VMobject()
    body.start_new_path(np.array([left, height / 2, 0]))
    body.add_cubic_bezier_curve_to(
        np.array([left + width * 0.42, height / 2, 0]),
        np.array([left + width * 0.72, height * 0.34, 0]),
        np.array([width / 2, 0, 0]))
    body.add_cubic_bezier_curve_to(
        np.array([left + width * 0.72, -height * 0.34, 0]),
        np.array([left + width * 0.42, -height / 2, 0]),
        np.array([left, -height / 2, 0]))
    body.add_cubic_bezier_curve_to(
        np.array([left + back, -height * 0.22, 0]),
        np.array([left + back, height * 0.22, 0]),
        np.array([left, height / 2, 0]))
    return body


def _or_back(width, height, back=0.3, shift=0.0):
    """The extra back arc that makes an OR gate an XOR gate."""
    left = -width / 2 + shift
    arc = VMobject()
    arc.start_new_path(np.array([left, -height / 2, 0]))
    arc.add_cubic_bezier_curve_to(
        np.array([left + back, -height * 0.22, 0]),
        np.array([left + back, height * 0.22, 0]),
        np.array([left, height / 2, 0]))
    return arc


def _not_body(width, height):
    triangle = VMobject()
    triangle.start_new_path(np.array([-width / 2, height / 2, 0]))
    triangle.add_line_to(np.array([width / 2, 0, 0]))
    triangle.add_line_to(np.array([-width / 2, -height / 2, 0]))
    triangle.add_line_to(np.array([-width / 2, height / 2, 0]))
    return triangle


class Gate(VGroup):
    """One gate, drawn the way the syllabus draws it.

    ``inputs`` are the far ends of the input stubs and ``out`` the far
    end of the output stub, so a circuit wires gates together by their
    own ports rather than by arithmetic on their bounding boxes.
    """

    def __init__(self, kind, width=1.25, height=1.0, color=SLATE,
                 stroke=3.0, stub=0.36, bubble=0.1, name=True,
                 size=MARGIN_SIZE, fill=0.06):
        super().__init__()
        if kind not in GATES:
            raise ValueError(
                f"{kind!r} is not a gate this chapter draws: use "
                f"{', '.join(GATE_ORDER)}.")
        self.kind = kind
        self.arity = 1 if kind == "NOT" else 2

        inverted = kind in INVERTED
        nose = width / 2
        body_width = width - (2 * bubble if inverted else 0)

        if kind == "NOT":
            self.body = _not_body(body_width, height)
        elif kind in ("AND", "NAND"):
            self.body = _and_body(body_width, height)
        else:
            self.body = _or_body(body_width, height)
        self.body.shift([-(width - body_width) / 2, 0, 0])
        self.body.set_stroke(color, stroke)
        self.body.set_fill(color, opacity=fill)
        self.add(self.body)

        self.extra = None
        if kind == "XOR":
            self.extra = _or_back(body_width, height)
            self.extra.shift([-(width - body_width) / 2 - 0.19, 0, 0])
            self.extra.set_stroke(color, stroke)
            self.add(self.extra)

        self.bubble = None
        if inverted:
            self.bubble = Circle(radius=bubble, color=color,
                                 stroke_width=stroke)
            self.bubble.move_to([nose - bubble, 0, 0])
            self.add(self.bubble)

        # Input stubs end a little inside the body: an OR gate's back is
        # concave, so a stub that stopped at the bounding box would hang
        # in the air beside the curve.
        # An OR-family stub stops where the concave back is, not at the
        # bounding box, or it hangs in the air beside the curve. An XOR
        # has a second arc further left, and the stub stops at that one
        # -- running it through both arcs into the body is how the gate
        # ends up looking like a tangle rather than a symbol.
        inset = 0.13 if kind in ("OR", "NOR") else 0.0
        if kind == "XOR":
            inset = -0.10
        self.stubs = VGroup()
        self.inputs = []
        offsets = [0.0] if self.arity == 1 else [height * 0.26,
                                                 -height * 0.26]
        for offset in offsets:
            start = np.array([-width / 2 - stub, offset, 0])
            end = np.array([-width / 2 + inset, offset, 0])
            self.stubs.add(Line(start, end, color=color,
                                stroke_width=stroke))
            self.inputs.append(start)

        self.out = np.array([nose + stub, 0, 0])
        self.stubs.add(Line(np.array([nose, 0, 0]), self.out, color=color,
                            stroke_width=stroke))
        self.add(self.stubs)

        self.name = None
        if name:
            self.name = serif(kind, size, GREY)
            self.name.next_to(self.body, DOWN, buff=GAP_SM * 0.8)
            self.add(self.name)

        self.color_now = color
        self.stroke_now = stroke

    def light(self, color=TERRACOTTA):
        parts = [self.body.animate.set_stroke(color).set_fill(color,
                                                              opacity=0.16),
                 self.stubs.animate.set_stroke(color)]
        if self.extra is not None:
            parts.append(self.extra.animate.set_stroke(color))
        if self.bubble is not None:
            parts.append(self.bubble.animate.set_stroke(color))
        if self.name is not None:
            parts.append(self.name.animate.set_color(color))
        return parts

    def settle(self, color=SLATE):
        parts = [self.body.animate.set_stroke(color).set_fill(color,
                                                              opacity=0.06),
                 self.stubs.animate.set_stroke(color)]
        if self.extra is not None:
            parts.append(self.extra.animate.set_stroke(color))
        if self.bubble is not None:
            parts.append(self.bubble.animate.set_stroke(color))
        if self.name is not None:
            parts.append(self.name.animate.set_color(GREY))
        return parts

    def outline(self):
        """Everything drawn with Create rather than faded in.

        The same group every time it is asked for. A fresh VGroup per
        call is a trap: the scene plays Create on one of them, which
        adds that group to the scene, and a later FadeOut of the gate
        itself leaves the group behind -- so the next gate is drawn on
        top of a gate that was supposed to have gone.
        """
        if getattr(self, "_outline", None) is None:
            parts = [self.body]
            if self.extra is not None:
                parts.append(self.extra)
            if self.bubble is not None:
                parts.append(self.bubble)
            parts.append(self.stubs)
            self._outline = VGroup(*parts)
        return self._outline


class TruthTable(VGroup):
    """Every input combination, and a column for each gate in the chain.

    ``columns`` is a list of (heading, function). Each function is
    handed the row as a dict of everything computed so far -- the
    inputs and any earlier column -- and returns 0 or 1. Nothing in the
    table is typed, so a figure cannot assert a row its own logic does
    not produce, and the scene can read a column's pattern back out of
    it to say in words.
    """

    def __init__(self, inputs, columns, size=LABEL_SIZE, col_gap=GAP_MD,
                 row_gap=GAP_SM * 1.2, width=FRAME_SAFE, head_color=SLATE,
                 body_color=CHARCOAL, rule=True):
        super().__init__()
        self.input_names = list(inputs)
        self.column_names = [name for name, _ in columns]
        self.values = []
        for combination in truth_rows(len(self.input_names)):
            row = dict(zip(self.input_names, combination))
            for name, rule_fn in columns:
                value = rule_fn(row)
                if value not in (0, 1):
                    raise ValueError(
                        f"Column {name!r} produced {value!r}, which is "
                        "not a Boolean value.")
                row[name] = value
            self.values.append(row)

        headings = self.input_names + self.column_names
        heads = [mono(name, size, head_color) for name in headings]
        bodies = [[mono(str(row[name]), size, body_color)
                   for name in headings] for row in self.values]

        spans, lefts = [], []
        for column in range(len(headings)):
            cells = [heads[column]] + [row[column] for row in bodies]
            spans.append(max(cell.width for cell in cells))
        total = sum(spans) + col_gap * (len(spans) - 1)
        x = -total / 2
        for span in spans:
            lefts.append(x + span / 2)
            x += span + col_gap

        tallest = max([cell.height for cell in heads]
                      + [cell.height for row in bodies for cell in row])
        pitch = tallest + row_gap

        self.head = VGroup()
        for column, cell in enumerate(heads):
            cell.move_to([lefts[column], 0, 0])
            self.head.add(cell)

        self.cells, self.rows = [], VGroup()
        for index, row in enumerate(bodies):
            made = VGroup()
            for column, cell in enumerate(row):
                cell.move_to([lefts[column], -(index + 1) * pitch, 0])
                made.add(cell)
            self.cells.append(list(made))
            self.rows.add(made)

        self.rule = None
        if rule:
            self.rule = Line([-total / 2 - GAP_SM, -pitch * 0.46, 0],
                             [total / 2 + GAP_SM, -pitch * 0.46, 0],
                             color=GREY, stroke_width=1.5)
            self.add(self.rule)

        self.add(self.head, self.rows)
        self.move_to([0, 0, 0])
        self.body_color = body_color
        if self.width > width:
            raise ValueError(
                f"The truth table is {self.width:.2f} units wide at size "
                f"{size}, over the {width:.2f} the frame allows.")

    # ------------------------------------------------------------ reading

    def index_of(self, name):
        headings = self.input_names + self.column_names
        if name not in headings:
            raise ValueError(
                f"No column {name!r}: this table has "
                f"{', '.join(headings)}.")
        return headings.index(name)

    def column(self, name):
        """One whole column, heading included."""
        at = self.index_of(name)
        return VGroup(self.head[at], *[row[at] for row in self.rows])

    def body_column(self, name):
        at = self.index_of(name)
        return VGroup(*[row[at] for row in self.rows])

    def cell(self, row, name):
        return self.cells[row][self.index_of(name)]

    def pattern(self, name):
        """A column's values, for a scene to say out loud."""
        return tuple(row[name] for row in self.values)

    def spoken(self, name):
        return ", ".join(str(value) for value in self.pattern(name))

    # --------------------------------------------------------- animating

    def light_row(self, index, color=TERRACOTTA):
        return [cell.animate.set_color(color) for cell in self.rows[index]]

    def light_column(self, name, color=TERRACOTTA):
        return [cell.animate.set_color(color) for cell in self.column(name)]

    def settle(self, color=None):
        color = self.body_color if color is None else color
        return [cell.animate.set_color(color)
                for row in self.rows for cell in row]

    def settle_head(self, color=SLATE):
        return [cell.animate.set_color(color) for cell in self.head]


class Circuit(VGroup):
    """Gates in columns, wired together, with labelled inputs and output.

    Everything -- gates, wires, labels -- goes into this one group, so a
    scene moves the circuit by moving the group. A hand-listed subset
    would leave the wires behind, and a diagram that has come apart is
    not something the acceptance checks can see.
    """

    def __init__(self, column_gap=2.7, color=SLATE, size=MARGIN_SIZE,
                 stroke=3.0, rail=-4.6):
        super().__init__()
        self.column_gap = column_gap
        self.color = color
        self.size = size
        self.stroke = stroke
        self.rail = rail
        self.gates = {}
        self.wires = VGroup()
        self.labels = VGroup()
        self.add(self.wires, self.labels)

    def gate(self, key, kind, column, y, **kwargs):
        made = Gate(kind, color=self.color, stroke=self.stroke,
                    size=self.size, name=False, **kwargs)
        made.shift([self.rail + self.column_gap * (column + 1), y, 0])
        made.inputs = [point + np.array([self.rail
                                         + self.column_gap * (column + 1),
                                         y, 0]) for point in made.inputs]
        made.out = made.out + np.array([self.rail
                                        + self.column_gap * (column + 1),
                                        y, 0])
        self.gates[key] = made
        self.add(made)
        return made

    def source(self, name, y, color=CHARCOAL):
        """A named input on the left rail. Returns its wiring point."""
        label = serif(name, self.size, color)
        label.move_to([self.rail - GAP_SM * 1.4, y, 0])
        self.labels.add(label)
        return np.array([self.rail, y, 0])

    def feed(self, name, gate, port=0, color=CHARCOAL):
        """A named input wired straight into one of a gate's ports.

        The source sits at exactly the port's height, so the wire is one
        straight line. Choosing the source's height by hand puts a
        two-centimetre jog in a wire that should be straight, and a
        diagram full of those reads as a mistake rather than a style.
        """
        point = gate.inputs[port]
        start = self.source(name, point[1], color=color)
        self.connect(start, point)
        return start

    def sink(self, name, point, color=CHARCOAL, gap=GAP_SM * 1.4):
        label = serif(name, self.size, color)
        label.move_to(point + np.array([gap + label.width / 2, 0, 0]))
        self.labels.add(label)
        return label

    def tap(self, point, text, color=GREY, above=True):
        """A name written on a wire, for the P and Q of a worked example.

        It starts just right of the port and sits above or below the
        wire. Centred on the port, anything longer than a letter
        reaches back over the gate it came out of, and a label printed
        across a figure is the one fault the acceptance checks cannot
        see.
        """
        mark = mono(text, self.size, color)
        mark.move_to(point + np.array([mark.width / 2 + GAP_SM * 0.5,
                                       (0.32 if above else -0.32), 0]))
        self.labels.add(mark)
        return mark

    def connect(self, start, end, color=None, bend=None):
        """An orthogonal wire from one port to another.

        Straight where the two ports share a height, and otherwise three
        segments with the corner halfway between them, which is how a
        logic diagram is drawn and keeps wires off the gate bodies.
        """
        color = self.color if color is None else color
        start, end = np.array(start, dtype=float), np.array(end, dtype=float)
        made = VGroup()
        if abs(start[1] - end[1]) < 0.01:
            made.add(Line(start, end, color=color, stroke_width=self.stroke))
        else:
            middle = (start[0] + end[0]) / 2 if bend is None else bend
            corner_a = np.array([middle, start[1], 0])
            corner_b = np.array([middle, end[1], 0])
            made.add(Line(start, corner_a, color=color,
                          stroke_width=self.stroke))
            made.add(Line(corner_a, corner_b, color=color,
                          stroke_width=self.stroke))
            made.add(Line(corner_b, end, color=color,
                          stroke_width=self.stroke))
        self.wires.add(made)
        return made

    def fits(self, width=FRAME_SAFE, height=5.4):
        if self.width > width or self.height > height:
            raise ValueError(
                f"The circuit is {self.width:.2f} x {self.height:.2f} "
                f"units, over the {width:.2f} x {height:.2f} allowed.")
        return self


def measure():
    """Print the extents, and check the logic these figures assert."""
    from manim import config

    config.background_color = "#F4F0E6"

    row = VGroup(*[Gate(kind) for kind in GATE_ORDER])
    row.arrange(RIGHT, buff=GAP_MD * 1.3)
    print(f"six gates in a row   {row.width:5.2f} x {row.height:5.2f}")

    for kind in GATE_ORDER:
        gate = Gate(kind)
        print(f"  {kind:5} {gate.width:4.2f} x {gate.height:4.2f}  "
              f"inputs {len(gate.inputs)}")

    two = TruthTable(["A", "B"],
                     [("A AND B", lambda r: apply("AND", r["A"], r["B"])),
                      ("A OR B", lambda r: apply("OR", r["A"], r["B"])),
                      ("A XOR B", lambda r: apply("XOR", r["A"], r["B"]))])
    print(f"2-input table        {two.width:5.2f} x {two.height:5.2f}")
    for name in ("A AND B", "A OR B", "A XOR B"):
        print(f"  {name:8} {two.spoken(name)}")

    three = TruthTable(
        ["A", "B", "C"],
        [("P", lambda r: apply("AND", r["A"], r["B"])),
         ("Q", lambda r: apply("NOT", r["C"])),
         ("X", lambda r: apply("OR", r["P"], r["Q"]))],
        size=MARGIN_SIZE)
    print(f"3-input table        {three.width:5.2f} x {three.height:5.2f}")
    print(f"  X                  {three.spoken('X')}")

    circuit = Circuit()
    a = circuit.source("A", 1.0)
    b = circuit.source("B", 0.2)
    c = circuit.source("C", -1.4)
    first = circuit.gate("or", "OR", 0, 0.6)
    second = circuit.gate("not", "NOT", 0, -1.4)
    final = circuit.gate("and", "AND", 1, -0.2)
    circuit.connect(a, first.inputs[0])
    circuit.connect(b, first.inputs[1])
    circuit.connect(c, second.inputs[0])
    circuit.connect(first.out, final.inputs[0])
    circuit.connect(second.out, final.inputs[1])
    circuit.sink("X", final.out)
    print(f"example circuit      {circuit.width:5.2f} x "
          f"{circuit.height:5.2f}")

    # The worked example the lecture does out loud: A=0, B=1, C=0.
    p = apply("OR", 0, 1)
    q = apply("NOT", 0)
    print(f"  (A OR B) AND NOT C with 0,1,0 -> P={p} Q={q} "
          f"X={apply('AND', p, q)}")


if __name__ == "__main__":
    measure()
