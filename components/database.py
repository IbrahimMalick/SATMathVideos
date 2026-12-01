"""Chapter 9 drawn: a table of records, and a grid of conditions.

Two figures, and between them they carry the whole chapter.

  * ``RecordTable``    a single-table database: field names across the
                       top, one record per row. A field is a column you
                       can light, a record is a row you can light, a
                       record a WHERE clause rejects goes grey, and
                       ORDER BY is the rows moving. Nothing in this
                       chapter is better said in words than by watching
                       two of three rows survive a condition.
  * ``ConditionGrid``  the same records against two conditions, with a
                       tick or a cross in each cell and one verdict
                       column. AND and OR are the same two columns read
                       two different ways, and the verdict is computed
                       from the marks rather than typed in, so the
                       figure cannot assert a result its own ticks
                       contradict.

Why the verdict is computed: a hand-typed verdict column is the one
mistake in this chapter that would survive every acceptance check and
teach the wrong thing -- a grid saying a record qualifies under AND when
one of its own cells holds a cross. ``ConditionGrid`` takes the joiner
by name and works the column out with ``all`` or ``any``.

Tick and cross are SAGE and GREY, which is what the course already uses
for a right answer and an eliminated one in ``AnswerChoices``. No
TERRACOTTA anywhere in here: in this chapter terracotta is for the one
field or clause under discussion, and a table that coloured every
failing cell would spend it three times a frame.

Sized for the 14.22 x 8 landscape frame at scale 1.0. Where a label will
not fit these raise rather than shrink.

``measure()`` prints every figure's extents; run it as
``python -m components.database`` from the repo root after any change.
"""

from manim import Line, VGroup, DOWN, LEFT, ORIGIN, RIGHT, UP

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

# The table the lecture works with. Three records is the right number:
# enough that a condition keeps some and drops others, few enough that
# every row can be read against the condition on screen.
STUDENT_FIELDS = ("Student ID", "Name", "Date of Birth", "Fee Paid",
                  "Average")
STUDENT_RECORDS = (
    ("S1001", "Aisha Khan", "2008-03-14", "TRUE", "78.5"),
    ("S1002", "Bilal Ahmed", "2007-11-02", "FALSE", "64.0"),
    ("S1003", "Chen Wei", "2008-07-29", "TRUE", "91.5"),
)


def tick(size=LABEL_SIZE, color=SAGE):
    """A yes. Pango rather than LaTeX: the serif face has the glyph, and
    one Text here keeps the grid's cells all one kind of mobject."""
    return serif("✓", size, color)


def cross(size=LABEL_SIZE, color=GREY):
    """A no, in the colour this course already says no in."""
    return serif("✗", size, color)


class RecordTable(VGroup):
    """Fields across the top, one record per row, every part addressable.

    Columns are as wide as their own widest cell, header included, and
    the row pitch comes from the tallest cell anywhere in the table --
    not from the first one. A header cell with no descender is shorter
    than a row holding "Average", and a table built on the first cell's
    height overlaps by a fraction of a unit all the way down.
    """

    def __init__(self, fields, records, size=MARGIN_SIZE, col_gap=GAP_MD,
                 row_gap=GAP_SM * 1.5, width=FRAME_SAFE, head_color=SLATE,
                 body_color=CHARCOAL):
        super().__init__()
        self.size, self.body_color = size, body_color
        self.field_names = list(fields)
        for index, record in enumerate(records):
            if len(record) != len(self.field_names):
                raise ValueError(
                    f"Record {index} has {len(record)} values and the table "
                    f"has {len(self.field_names)} fields.")

        heads = [serif(str(name), size, head_color) for name in fields]
        bodies = [[serif(str(value), size, body_color) for value in record]
                  for record in records]

        # Every column as wide as its widest cell, measured rather than
        # chosen: the serif face is wider per character than it looks,
        # and a table of guessed column widths overlaps somewhere.
        spans = []
        for column in range(len(self.field_names)):
            cells = [heads[column]] + [row[column] for row in bodies]
            spans.append(max(cell.width for cell in cells))
        total = sum(spans) + col_gap * (len(spans) - 1)

        lefts, x = [], -total / 2
        for span in spans:
            lefts.append(x)
            x += span + col_gap

        tallest = max([cell.height for cell in heads]
                      + [cell.height for row in bodies for cell in row])
        pitch = tallest + row_gap

        self.head = VGroup()
        for column, cell in enumerate(heads):
            cell.move_to([lefts[column], 0, 0], aligned_edge=LEFT)
            self.head.add(cell)

        self.cells, self.rows = [], VGroup()
        for index, row in enumerate(bodies):
            made = VGroup()
            for column, cell in enumerate(row):
                cell.move_to([lefts[column], -(index + 1) * pitch, 0],
                             aligned_edge=LEFT)
                made.add(cell)
            self.cells.append(list(made))
            self.rows.add(made)

        self.rule = Line([-total / 2 - GAP_SM, -pitch * 0.46, 0],
                         [total / 2 + GAP_SM, -pitch * 0.46, 0],
                         color=GREY, stroke_width=1.5)

        self.add(self.head, self.rows, self.rule)
        self.move_to(ORIGIN)
        self.pitch = pitch
        if self.width > width:
            raise ValueError(
                f"The table is {self.width:.2f} units wide at size {size}, "
                f"over the {width:.2f} the frame allows. Shorten a field "
                "name or a value rather than scaling the table down.")

    # ------------------------------------------------------------ reading

    def cell(self, row, column):
        return self.cells[row][column]

    def field(self, column):
        """One column, header and all: a field is the whole column."""
        return VGroup(self.head[column],
                      *[row[column] for row in self.rows])

    def record(self, row):
        return self.rows[row]

    def right_of(self, row, gap=GAP_MD):
        """Where a mark about this record goes, measured from the row."""
        return [self.rows[row].get_right()[0] + gap,
                self.rows[row].get_center()[1], 0]

    # --------------------------------------------------------- animating

    def light_field(self, column, color=TERRACOTTA):
        return [cell.animate.set_color(color)
                for cell in self.field(column)]

    def light_record(self, row, color=TERRACOTTA):
        return [cell.animate.set_color(color) for cell in self.rows[row]]

    def settle(self, color=None):
        """Every body cell back to the colour it started in."""
        color = self.body_color if color is None else color
        return [cell.animate.set_color(color)
                for row in self.rows for cell in row]

    def settle_head(self, color=SLATE):
        return [cell.animate.set_color(color) for cell in self.head]

    def reject(self, row, color=GREY):
        """A record the condition rejected. Grey, not struck through:
        the strikethrough is this course's answer-elimination cue and
        means something else.

        Not called ``dim``: every Mobject already has a ``dim`` -- its
        number of dimensions, the integer 3 -- and a method of that name
        is simply overwritten in the instance, so the first scene to
        call it fails with 'int' object is not callable.
        """
        return [cell.animate.set_color(color) for cell in self.rows[row]]

    def hide_field(self, column):
        """SELECT chose other fields. Returns the cells to fade."""
        return list(self.field(column))

    def reorder(self, order):
        """ORDER BY: the rows move, and nothing else does.

        ``order`` lists row indices in their new top-to-bottom order,
        and may be shorter than the table -- after a WHERE clause there
        are fewer rows left to sort. Rows not named stay where they are,
        which is what should happen to a record already greyed out.

        The slots are read off the rows as they stand now, not stored
        when the table was built. A scene places the table under a
        heading after building it, and slots measured at build time are
        then a unit or more too low: the rows would slide down out of
        their own table on the first sort, and nothing could see it --
        the acceptance checks compare text against text, and the space
        below a table is usually empty. Rows only ever swap among their
        own heights, so the heights they occupy now are the slots.
        """
        unknown = [i for i in order if not 0 <= i < len(self.rows)]
        if unknown:
            raise ValueError(
                f"No such row(s) {unknown} in a table of {len(self.rows)}.")
        if len(set(order)) != len(order):
            raise ValueError(f"Row order {order} names a row twice.")
        slots = sorted((row.get_center()[1] for row in self.rows),
                       reverse=True)
        moves = []
        for slot, row in enumerate(order):
            target = slots[slot]
            shift = target - self.rows[row].get_center()[1]
            if abs(shift) > 0.001:
                moves.append(self.rows[row].animate.shift([0, shift, 0]))
        return moves


class ConditionGrid(VGroup):
    """Records down the side, conditions across the top, one verdict column.

    The verdict is computed from the marks with ``all`` or ``any``, never
    passed in. AND and OR differ by one word here and by one column on
    screen, which is the point: the same two ticks read two ways.

    ``kept`` is the list of record indices that qualify, so a scene can
    say the result out of the figure rather than beside it.
    """

    JOINERS = {"AND": all, "OR": any}

    def __init__(self, names, conditions, marks, joiner="AND",
                 size=LABEL_SIZE, col_gap=GAP_MD * 1.4,
                 row_gap=GAP_SM * 1.8, width=FRAME_SAFE):
        super().__init__()
        if joiner not in self.JOINERS:
            raise ValueError(
                f"{joiner!r} is not a joiner this grid draws: use "
                f"{' or '.join(self.JOINERS)}.")
        if len(marks) != len(names):
            raise ValueError(
                f"{len(marks)} rows of marks for {len(names)} records.")
        for index, row in enumerate(marks):
            if len(row) != len(conditions):
                raise ValueError(
                    f"Row {index} has {len(row)} marks and there are "
                    f"{len(conditions)} conditions.")

        self.joiner = joiner
        self.marks_given = [list(row) for row in marks]
        decide = self.JOINERS[joiner]
        self.passes = [decide(row) for row in self.marks_given]
        self.kept = [i for i, ok in enumerate(self.passes) if ok]

        heads = [serif("", size, GREY)]
        heads += [serif(str(text), size, SLATE) for text in conditions]
        heads.append(serif(joiner, size, TERRACOTTA))
        labels = [serif(str(name), size, CHARCOAL) for name in names]

        # The first column is as wide as the widest name; a mark column
        # is as wide as its own header, since a tick is narrower than
        # any condition it is under.
        spans = [max(label.width for label in labels)]
        spans += [cell.width for cell in heads[1:]]
        total = sum(spans) + col_gap * (len(spans) - 1)
        centres, x = [], -total / 2
        for span in spans:
            centres.append(x + span / 2)
            x += span + col_gap

        tallest = max(cell.height for cell in heads + labels)
        pitch = tallest + row_gap

        self.head = VGroup()
        for column, cell in enumerate(heads):
            cell.move_to([centres[column], 0, 0])
            self.head.add(cell)

        self.names = VGroup()
        self.marks = []
        self.verdicts = VGroup()
        for index, label in enumerate(labels):
            y = -(index + 1) * pitch
            # Names on one left edge, not centred on each other: a
            # column of centred names of different lengths reads as a
            # ragged pile rather than a list of records.
            label.move_to([centres[0] - spans[0] / 2, y, 0],
                          aligned_edge=LEFT)
            self.names.add(label)

            row = VGroup()
            for column, ok in enumerate(self.marks_given[index]):
                mark = tick(size) if ok else cross(size)
                mark.move_to([centres[column + 1], y, 0])
                row.add(mark)
            self.marks.append(row)

            verdict = (tick(size) if self.passes[index]
                       else cross(size))
            verdict.move_to([centres[-1], y, 0])
            self.verdicts.add(verdict)

        self.rule = Line([-total / 2 - GAP_SM, -pitch * 0.46, 0],
                         [total / 2 + GAP_SM, -pitch * 0.46, 0],
                         color=GREY, stroke_width=1.5)

        self.add(self.head, self.names, *self.marks, self.verdicts,
                 self.rule)
        self.move_to(ORIGIN)
        if self.width > width:
            raise ValueError(
                f"The condition grid is {self.width:.2f} units wide, over "
                f"the {width:.2f} the frame allows. Shorten a condition.")

    def marks_of(self, row):
        """One record's ticks and crosses, for the scene to fade in.

        The marks are handed over as mobjects rather than hidden behind
        an opacity of zero and animated back up. A mobject that is only
        ever touched by ``.animate`` is never introduced to the scene,
        so the acceptance pass -- which jumps animations to their end
        state without manim's own add-from-animations step -- draws a
        grid with no marks in it, and the frames it writes are not the
        frames that will render.
        """
        return self.marks[row]

    def verdict_of(self, row):
        return self.verdicts[row]

    def result(self, names):
        """The records that qualified, named, straight from the marks."""
        return [names[i] for i in self.kept]


def measure():
    """Print the extents, and the arithmetic these figures assert."""
    from manim import config

    config.background_color = "#F4F0E6"

    for size in (MARGIN_SIZE, LABEL_SIZE):
        for gap in (GAP_MD, GAP_SM * 1.4):
            table = RecordTable(STUDENT_FIELDS, STUDENT_RECORDS, size=size,
                                col_gap=gap, width=99)
            fits = "ok " if table.width <= FRAME_SAFE else "OVER"
            print(f"RecordTable 5 fields  size {size}  gap {gap:.2f}  "
                  f"{table.width:5.2f} x {table.height:5.2f}  {fits}")

    four = [(r[0], r[1], r[3], r[4]) for r in STUDENT_RECORDS]
    table = RecordTable(("Student ID", "Name", "Fee Paid", "Average"), four,
                        size=LABEL_SIZE)
    print(f"RecordTable 4 fields  size {LABEL_SIZE}            "
          f"{table.width:5.2f} x {table.height:5.2f}")

    names = [record[1].split()[0] for record in STUDENT_RECORDS]
    paid = [record[3] == "TRUE" for record in STUDENT_RECORDS]
    average = [float(record[4]) for record in STUDENT_RECORDS]

    for joiner, second, label in (("AND", [a >= 80 for a in average],
                                   "Average >= 80"),
                                  ("OR", [a > 90 for a in average],
                                   "Average > 90")):
        grid = ConditionGrid(names, ["Fee Paid = TRUE", label],
                             list(zip(paid, second)), joiner=joiner)
        print(f"ConditionGrid {joiner:3}                      "
              f"{grid.width:5.2f} x {grid.height:5.2f}  "
              f"keeps {grid.result(names)}")

    print(f"SUM of Average   {sum(average):.1f}")
    print(f"COUNT not paid   {sum(1 for ok in paid if not ok)}")
    kept = sorted(((a, n) for a, n in zip(average, names) if a >= 70),
                  reverse=True)
    print(f"Averages >= 70, highest first: {kept}")


if __name__ == "__main__":
    measure()
