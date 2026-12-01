"""Chapter 9, Databases: Cambridge O Level 2210.

Twelve numbered sections and an opening, every reveal anchored to the
narration by build/beats_ch09.py.

This is the first chapter whose whole subject is a table, so the table is
the figure and almost everything happens on it. ``RecordTable`` holds
the three students for the length of the lecture: a field is a column
that lights, a record is a row that lights, a record a WHERE clause
rejects goes grey, and ORDER BY is the rows moving. ``ConditionGrid``
does the one thing a table cannot -- two conditions against three
records, with the verdict column worked out from its own ticks, so AND
and OR are the same marks read two ways.

``CodeBlock`` carries the queries, which is right: SQL is written in an
order, and a figure that lights one clause at a time is the order.
``VarBox`` comes back from Chapter 8 for the validation section, where a
price of 99 passes a range check and is still the wrong price.

He teaches more than the script. Two Ibrahims with one student ID each,
half a student against an average of 79.5, a scholarship for everyone
over 90 -- the asides are where the lesson lands, and each has its own
beat. Where a caption and the audio seem to disagree, the transcriber is
what the beats were anchored to: it heard "some" for SUM throughout and
"Chen's address" for Chen's average. build/beats_ch09.py lists them.

The recording is a class. The 199.9 seconds of question time at the end
are cut to audio/CH09-databases-qa.m4a and are not in this scene.

Timing: timings/cs.databases.json
Render: python build/render.py scripts/CH09-databases.md \\
    audio/CH09-databases.m4a
"""

from contextlib import contextmanager

from manim import (
    Create,
    FadeIn,
    FadeOut,
    Transform,
    VGroup,
    Write,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
)

from brand import (
    BODY_SIZE,
    CHARCOAL,
    DISPLAY_SIZE,
    GAP_LG,
    GAP_MD,
    GAP_SM,
    GREY,
    LABEL_SIZE,
    MARGIN_SIZE,
    SAGE,
    SLATE,
    TERRACOTTA,
    TITLE_SIZE,
    mono,
    serif,
)
from components.database import (
    STUDENT_FIELDS,
    STUDENT_RECORDS,
    ConditionGrid,
    RecordTable,
    cross,
    tick,
)
from components.editorial import columns, fit, numbered, prose
from components.os_shape import chips, grid
from components.programming import VarBox
from components.software import CodeBlock
from components.syllabus_map import TopicStrip
from scenes.base import SATScene

FRAME_SAFE = 12.6
FLOOR = -3.05
BARE_FLOOR = -3.5

PARTS = ["Fields and records", "Data types", "The primary key",
         "SQL clauses", "AND and OR", "ORDER BY", "SUM and COUNT",
         "Predicting output", "Designing a table", "Validation", "Recap",
         "In the exam"]
(ANATOMY, TYPES, KEY, SQL, FILTER, SORT, TOTALS, PREDICT, DESIGN,
 VALIDATE, RECAP, HABITS) = range(12)

AGENDA = ["Fields and records", "Data types", "Primary keys",
          "SQL clauses", "Validation", "Predicting output"]

# The three terms, in the order he says them.
TERMS = [
    "A field is one attribute - one column.",
    "A record is one complete row - one entity.",
    "A table is related records with the same fields.",
]

# Measured against the frame, not judged by eye.
TYPE_ROWS = [
    ("Text", "letters and digits", '"Lahore", "S1001"'),
    ("Character", "one symbol", "'A'"),
    ("Boolean", "one of two states", "TRUE"),
    ("Integer", "a whole number", "42"),
    ("Real", "a decimal part too", "79.5"),
    ("Date/Time", "dates you can sort", "2008-03-14"),
]

# A telephone number is the case the syllabus names, and the leading zero
# is the whole argument. Both strings are here rather than in the scene
# body so the pre-flight can measure them.
PHONE_TEXT = "03001234567"
PHONE_NUMBER = "3001234567"
CODE_EXAMPLES = ["S1001", "BK-204", "0300 1234567"]

# Two students with one name between them. He says "two Ibrahims", and
# the point only lands if the name really does repeat in the figure.
KEY_FIELDS = ("Student ID", "Name", "Date of Birth")
KEY_RECORDS = [
    ("S1001", "Ibrahim Ali", "2008-03-14"),
    ("S1002", "Ibrahim Ali", "2007-11-02"),
    ("S1003", "Chen Wei", "2008-07-29"),
]

CLAUSE_ROWS = [
    ("SELECT", "the fields or the calculated result"),
    ("FROM", "the table the data is in"),
    ("WHERE", "the condition each record must meet"),
    ("ORDER BY", "the order the results come back in"),
]

CLAUSE_JOBS = [
    "SELECT controls what appears.",
    "FROM tells it where to look.",
    "WHERE decides which records qualify.",
    "ORDER BY controls the order they are shown in.",
]

MAIN_QUERY = [
    "SELECT   Name, Average",
    "FROM     Student",
    "WHERE    Average >= 70",
    "ORDER BY Average DESCENDING",
]

AND_QUERY = [
    "SELECT   Name, StudentID",
    "FROM     Student",
    "WHERE    FeePaid = TRUE",
    "         AND Average >= 80",
]

CAMBRIDGE_FORM = [
    "ORDER BY Average DESCENDING",
    "ORDER BY DateOfBirth ASCENDING",
]


PREDICT_STEPS = [
    "Find the table named after FROM.",
    "Check every record against the WHERE condition.",
    "Discard the records that do not satisfy it.",
    "Keep the fields SELECT asked for.",
    "Apply ORDER BY to what is left.",
]

DESIGN_STEPS = [
    "Identify the entity being stored.",
    "One field for each attribute, and one fact per field.",
    "A data type that suits each field.",
    "A primary key that stays unique.",
    "Validation rules that match the requirements.",
]

BOOK_ROWS = [
    ("BookCode", "Text", "the printed code, and the key"),
    ("Title", "Text", "a presence check: never blank"),
    ("Price", "Real", "a range check: above zero"),
    ("Published", "Date", "sortable, and usable in sums"),
    ("InStock", "Boolean", "in stock, or not in stock"),
]

RECAP_CARDS = [
    ("What a table is made of", TERMS),
    ("Types and keys", [
        "Choose the type from the data and what you do with it.",
        "A primary key stays unique for every record to come.",
    ]),
    ("What the clauses do", [
        "SELECT chooses the result; FROM names the table.",
        "WHERE filters the records; ORDER BY sorts them.",
    ]),
    ("Conditions and totals", [
        "AND needs both conditions true.",
        "OR needs at least one.",
        "SUM adds the numbers.",
        "COUNT counts the records.",
    ]),
    ("Predicting output", [
        "WHERE first, against every record.",
        "Then the fields, then the sort.",
    ]),
]

EXAM_RULES = [
    "Say what each field represents.",
    "A key that stays unique, not one that looks it.",
    "The clauses in order: SELECT, FROM, WHERE, ORDER BY.",
    "Every condition in the WHERE clause, not the first.",
    "Validation checks the rules, not the truth.",
]


def student_names():
    """First names, off the records rather than typed again."""
    return [record[1].split()[0] for record in STUDENT_RECORDS]


def averages():
    return [float(record[4]) for record in STUDENT_RECORDS]


def paid():
    return [record[3] == "TRUE" for record in STUDENT_RECORDS]


class Databases(SATScene):
    scene_id = "cs.databases"

    def construct(self):
        self.margin = mono("Databases · Chapter 9", MARGIN_SIZE)
        self.margin.to_corner(UP + LEFT, buff=GAP_SM)
        self.add(self.margin)

        self.strip = TopicStrip(len(PARTS), lit=SLATE, side=0.56)
        self.strip.to_edge(DOWN, buff=GAP_SM * 0.5)

        self.keep = [self.margin]
        self.floor = BARE_FLOOR
        self.head = None
        self.note = None
        self.side = None

        self.opening()
        self.anatomy()
        self.data_types()
        self.primary_key()
        self.sql_clauses()
        self.filtering()
        self.ordering()
        self.totals()
        self.predicting()
        self.designing()
        self.validation()
        self.recap()
        self.habits()

    # --------------------------------------------------------- opening

    def opening(self):
        with self.beat("open") as t:
            chapter = serif("Chapter 9", LABEL_SIZE, SLATE)
            title = fit(serif("Databases", DISPLAY_SIZE, CHARCOAL))
            board = prose("Cambridge O Level Computer Science 2210",
                          LABEL_SIZE, GREY)
            card = VGroup(chapter, title, board).arrange(DOWN, buff=GAP_MD)
            card.move_to(ORIGIN)
            self.play(FadeIn(chapter), run_time=t.fill(0.25))
            self.play(Write(title), run_time=t.fill(0.4))
            self.board = board
            t.hold()

        with self.beat("organized") as t:
            self.play(FadeIn(self.board), run_time=t.fill(0.3))
            t.hold()

        with self.beat("we_cover") as t:
            self.wipe(t)
            self.title(t, "What this chapter covers", fraction=0.12)
            plan, items = grid(AGENDA, columns=3, size=LABEL_SIZE,
                               h_gap=GAP_MD * 1.1, v_gap=GAP_SM * 1.8)
            self.place(plan, self.head, buff=GAP_LG)
            self.play(FadeIn(items[0]), FadeIn(items[1]), FadeIn(items[2]),
                      run_time=t.fill(0.3))
            self.play(FadeIn(items[3]), FadeIn(items[4]), FadeIn(items[5]),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("precision") as t:
            self.wipe(t)
            self.title(t, "The habit is precision", fraction=0.12,
                       color=TERRACOTTA)
            t.hold()

        with self.beat("for_exam") as t:
            line = prose("In this chapter, and in the whole paper.",
                         BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.first_line = line
            self.play(Write(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("small_change") as t:
            line = prose("Change one condition and a different set of "
                         "records comes back.", BODY_SIZE, SAGE, 11.4)
            self.place(line, self.first_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.45))
            t.hold()

    # ------------------------------------- 1. fields, records and tables

    def anatomy(self):
        table = RecordTable(STUDENT_FIELDS, STUDENT_RECORDS,
                            size=MARGIN_SIZE, col_gap=GAP_SM * 1.4)

        with self.beat("stores_open") as t:
            self.section(t, "A table of records", ANATOMY)
            t.hold()

        with self.beat("row_and_column") as t:
            self.place(table, self.head, buff=GAP_MD * 1.5)
            self.table = table
            self.play(FadeIn(table.head), Create(table.rule),
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(row) for row in table.rows],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("field_is") as t:
            self.play(*table.light_field(1), run_time=t.fill(0.4))
            t.hold()

        with self.beat("student_table") as t:
            self.play(*table.settle(), *table.settle_head(),
                      run_time=t.fill(0.2))
            self.play(*[cell.animate.set_color(TERRACOTTA)
                        for cell in table.head], run_time=t.fill(0.3))
            t.hold()

        with self.beat("each_row") as t:
            self.play(*table.settle_head(), *table.light_record(0),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("each_column") as t:
            self.play(*table.settle(), run_time=t.fill(0.2))
            self.play(*table.light_field(4), run_time=t.fill(0.3))
            t.hold()

        with self.beat("record_is") as t:
            self.play(*table.settle(), *table.settle_head(),
                      run_time=t.fill(0.2))
            self.play(*table.light_record(2), run_time=t.fill(0.3))
            t.hold()

        with self.beat("table_is") as t:
            self.play(*table.settle(), run_time=t.fill(0.25))
            self.say(t, "every record with the same fields", fraction=0.3)
            t.hold()

        with self.beat("remember") as t:
            self.wipe(t)
            self.title(t, "Three words", fraction=0.12)
            card = self.lines(*TERMS, size=BODY_SIZE, align=LEFT)
            self.stack(card, self.head, buff=GAP_LG * 0.8)
            self.terms = card
            t.hold()

        for index, name in enumerate(["one_attribute", "one_row",
                                      "collection"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.terms[index]), run_time=t.fill(0.4))
                t.hold()

    # ------------------------------------------------- 2. the data types

    def data_types(self):
        with self.beat("types_open") as t:
            self.section(t, "A type that matches the data", TYPES)
            table, cells, heads = columns(["Type", "Holds", "For example"],
                                          TYPE_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 0.9)
            self.place(table, self.head, buff=GAP_MD * 1.3)
            self.types = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.3))
            t.hold()

        for index, name in enumerate(["text_type", "char_type",
                                      "boolean_type"]):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.types[index])),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("pass_or_fail") as t:
            self.play(*[cell.animate.set_color(TERRACOTTA)
                        for cell in self.types[2]], run_time=t.fill(0.4))
            t.hold()

        with self.beat("integer_type") as t:
            self.play(*[cell.animate.set_color(CHARCOAL)
                        for cell in self.types[2]], run_time=t.fill(0.2))
            self.play(FadeIn(VGroup(*self.types[3])), run_time=t.fill(0.3))
            t.hold()

        with self.beat("real_type") as t:
            self.play(FadeIn(VGroup(*self.types[4])), run_time=t.fill(0.4))
            t.hold()

        with self.beat("half_student") as t:
            self.play(*[cell.animate.set_color(TERRACOTTA)
                        for cell in self.types[4]], run_time=t.fill(0.4))
            t.hold()

        with self.beat("date_type") as t:
            self.play(*[cell.animate.set_color(CHARCOAL)
                        for cell in self.types[4]], run_time=t.fill(0.2))
            self.play(FadeIn(VGroup(*self.types[5])), run_time=t.fill(0.3))
            t.hold()

        with self.beat("looks_numeric") as t:
            self.wipe(t)
            self.title(t, "It looks like a number", fraction=0.12)
            t.hold()

        as_text = VarBox("TEXT", PHONE_TEXT, width=4.0, color=SAGE)
        as_number = VarBox("INTEGER", PHONE_NUMBER, width=4.0)

        with self.beat("not_integer") as t:
            as_text.move_to([-3.1, 0.6, 0])
            self.play(Create(as_text.box), FadeIn(as_text.name),
                      FadeIn(as_text.value), run_time=t.fill(0.4))
            t.hold()

        with self.beat("phone_text") as t:
            as_number.move_to([3.1, 0.6, 0])
            self.play(Create(as_number.box), FadeIn(as_number.name),
                      FadeIn(as_number.value), run_time=t.fill(0.35))
            self.say(t, "and the leading zero is gone", fraction=0.3,
                     color=TERRACOTTA, anchor=as_number, buff=GAP_MD * 1.2)
            t.hold()

        with self.beat("no_arithmetic") as t:
            self.say(t, "nobody adds two telephone numbers together",
                     fraction=0.4)
            t.hold()

        with self.beat("codes_text") as t:
            self.wipe(t)
            self.title(t, "Codes and identifiers are text too",
                       fraction=0.12)
            row, _ = chips(CODE_EXAMPLES, size=BODY_SIZE, rows=1)
            self.place(row, self.head, buff=GAP_LG)
            self.play(FadeIn(row), run_time=t.fill(0.4))
            t.hold()

    # ------------------------------------------------- 3. the primary key

    def primary_key(self):
        table = RecordTable(KEY_FIELDS, KEY_RECORDS, size=LABEL_SIZE)

        with self.beat("key_open") as t:
            self.section(t, "The primary key", KEY)
            self.place(table, self.head, buff=GAP_MD * 1.5)
            self.keys = table
            self.play(FadeIn(table.head), Create(table.rule),
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(row) for row in table.rows],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("must_differ") as t:
            self.say(t, "different for every record, and never blank",
                     fraction=0.35)
            t.hold()

        with self.beat("id_better") as t:
            self.play(*table.light_field(1), run_time=t.fill(0.4))
            t.hold()

        no = cross(LABEL_SIZE)
        yes = tick(LABEL_SIZE)

        with self.beat("two_ibrahims") as t:
            no.next_to(table.head[1], UP, buff=GAP_SM * 0.7)
            self.play(FadeIn(no), run_time=t.fill(0.35))
            t.hold()

        with self.beat("same_id") as t:
            self.play(*table.settle(), *table.settle_head(),
                      run_time=t.fill(0.2))
            self.play(*table.light_field(0, color=SAGE),
                      run_time=t.fill(0.25))
            yes.next_to(table.head[0], UP, buff=GAP_SM * 0.7)
            self.play(FadeIn(yes), run_time=t.fill(0.25))
            t.hold()

        with self.beat("same_name") as t:
            self.say(t, "two students, one name between them",
                     fraction=0.4)
            t.hold()

        with self.beat("name_changes") as t:
            self.say(t, "and a name can change", fraction=0.4)
            t.hold()

        with self.beat("stable_id") as t:
            self.say(t, "the identifier does not", fraction=0.4,
                     color=SAGE)
            t.hold()

        with self.beat("not_just_example") as t:
            self.wipe(t)
            self.title(t, "Not just unique in the example", fraction=0.12,
                       color=TERRACOTTA)
            t.hold()

        with self.beat("future_records") as t:
            line = prose("Unique for every record the table will ever "
                         "hold.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

    # ------------------------------------------------- 4. the SQL clauses

    def sql_clauses(self):
        with self.beat("sql_open") as t:
            self.section(t, "SQL", SQL)
            line = prose("Structured Query Language.", TITLE_SIZE,
                         CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.sql_line = line
            self.play(Write(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("retrieve") as t:
            self.say(t, "it retrieves data, and it summarizes data",
                     fraction=0.4)
            t.hold()

        with self.beat("four_clauses") as t:
            self.wipe(t)
            self.title(t, "Four clauses", fraction=0.12)
            table, cells, heads = columns(["Clause", "What it decides"],
                                          CLAUSE_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.5)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.clauses = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.2))
            self.play(*[FadeIn(row[0]) for row in cells],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("remember_that") as t:
            self.play(*[row[0].animate.set_color(TERRACOTTA)
                        for row in self.clauses], run_time=t.fill(0.3))
            self.play(*[row[0].animate.set_color(GREY)
                        for row in self.clauses], run_time=t.fill(0.3))
            t.hold()

        for index, name in enumerate(["select_does", "from_does",
                                      "where_does", "order_does"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.clauses[index][1]),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("uppercase") as t:
            self.say(t, "keywords in capitals, for whoever reads it next",
                     fraction=0.4)
            t.hold()

        with self.beat("quotes") as t:
            self.say(t, 'and text values in quotation marks: "Lahore"',
                     fraction=0.4)
            t.hold()

        with self.beat("clause_order") as t:
            self.wipe(t)
            self.title(t, "In this order, every time", fraction=0.12)
            query = CodeBlock(MAIN_QUERY, size=LABEL_SIZE)
            self.place(query, self.head, buff=GAP_LG * 0.9)
            self.query = query
            t.hold()

        with self.beat("order_list") as t:
            self.play(*[Write(line) for line in self.query.lines],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("example_query") as t:
            self.play(*self.query.light(0), run_time=t.fill(0.25))
            self.play(*self.query.light(1), run_time=t.fill(0.25))
            t.hold()

        with self.beat("at_least_70") as t:
            self.play(*self.query.light(2), run_time=t.fill(0.3))
            self.play(*self.query.light(3), run_time=t.fill(0.3))
            t.hold()

        with self.beat("physics") as t:
            self.play(*self.query.settle(), run_time=t.fill(0.2))
            self.say(t, "any field, any threshold, same four clauses",
                     fraction=0.35)
            t.hold()

        with self.beat("understand_each") as t:
            self.wipe(t)
            self.title(t, "What each clause decides", fraction=0.12)
            jobs = self.lines(*CLAUSE_JOBS, size=BODY_SIZE, align=LEFT)
            self.stack(jobs, self.head, buff=GAP_MD * 1.2)
            self.jobs = jobs
            t.hold()

        for index, name in enumerate(["select_controls", "from_tells",
                                      "where_decides", "order_controls"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.jobs[index]), run_time=t.fill(0.4))
                t.hold()

        with self.beat("not_ecommerce") as t:
            self.say(t, "nothing to do with an order you place",
                     fraction=0.35)
            t.hold()

    # ----------------------------------------------- 5. AND and OR

    def filtering(self):
        names = student_names()
        marks = list(zip(paid(), [a >= 80 for a in averages()]))

        with self.beat("filter_open") as t:
            self.section(t, "Two conditions at once", FILTER)
            query = CodeBlock(AND_QUERY, size=LABEL_SIZE)
            self.place(query, self.head, buff=GAP_LG * 0.9)
            self.and_query = query
            t.hold()

        with self.beat("paid_and_80") as t:
            self.play(Write(query.lines[0]), Write(query.lines[1]),
                      run_time=t.fill(0.35))
            self.play(Write(query.lines[2]), run_time=t.fill(0.3))
            t.hold()

        with self.beat("average_80") as t:
            self.play(Write(query.lines[3]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("two_conditions") as t:
            self.play(*query.light(2), run_time=t.fill(0.3))
            self.play(*query.light(3), run_time=t.fill(0.3))
            t.hold()

        and_grid = ConditionGrid(names,
                                 ["Fee Paid = TRUE", "Average >= 80"],
                                 marks, joiner="AND")

        with self.beat("and_means") as t:
            self.wipe(t)
            self.title(t, "AND: both, or neither", fraction=0.12)
            self.place(and_grid, self.head, buff=GAP_MD * 1.4)
            self.and_grid = and_grid
            self.play(FadeIn(and_grid.head), Create(and_grid.rule),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("only_if") as t:
            self.play(*[FadeIn(name) for name in and_grid.names],
                      run_time=t.fill(0.3))
            for row in range(len(names)):
                self.play(FadeIn(and_grid.marks_of(row)),
                          run_time=t.fill(0.12))
            t.hold()

        with self.beat("and_narrows") as t:
            self.play(*[FadeIn(and_grid.verdict_of(row))
                        for row in range(len(names))],
                      run_time=t.fill(0.3))
            kept = and_grid.result(names)
            # Said out of the grid's own verdict column rather than
            # typed: whatever the ticks say is what the caption says.
            self.say(t, f"of {len(names)} records, only "
                        f"{', '.join(kept)} meets both", fraction=0.3)
            t.hold()

        with self.beat("or_differs") as t:
            self.wipe(t)
            self.title(t, "OR: at least one", fraction=0.12)
            t.hold()

        or_marks = list(zip(paid(), [a > 90 for a in averages()]))
        or_grid = ConditionGrid(names,
                                ["Fee Paid = TRUE", "Average > 90"],
                                or_marks, joiner="OR")

        with self.beat("or_means") as t:
            self.place(or_grid, self.head, buff=GAP_MD * 1.4)
            self.or_grid = or_grid
            # Everything but the verdict column, which arrives three
            # beats later: the grid builds its joiner header terracotta
            # already, so re-colouring it there would animate nothing
            # and the beat would sit still.
            self.play(*[FadeIn(cell) for cell in or_grid.head[:-1]],
                      Create(or_grid.rule), run_time=t.fill(0.3))
            t.hold()

        with self.beat("or_example") as t:
            self.play(*[FadeIn(name) for name in or_grid.names],
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("either_or_both") as t:
            self.say(t, "either one true, or both true", fraction=0.4)
            t.hold()

        with self.beat("or_allows_more") as t:
            self.say(t, "so more records get through, not fewer",
                     fraction=0.4)
            t.hold()

        with self.beat("makes_sense") as t:
            self.play(FadeIn(or_grid.head[-1]), run_time=t.fill(0.35))
            t.hold()

        for row, name in enumerate(["aisha", "bilal", "chen"]):
            with self.beat(name) as t:
                self.play(FadeIn(or_grid.marks_of(row)),
                          run_time=t.fill(0.3))
                self.play(FadeIn(or_grid.verdict_of(row)),
                          run_time=t.fill(0.25))
                t.hold()

        with self.beat("results_are") as t:
            kept = or_grid.result(names)
            self.say(t, f"the result is {' and '.join(kept)}",
                     fraction=0.4, color=SAGE)
            t.hold()

        with self.beat("test_each") as t:
            self.wipe(t)
            self.title(t, "Test the whole condition", fraction=0.12)
            t.hold()

        with self.beat("dont_stop") as t:
            line = prose("Not just the first half of it.", TITLE_SIZE,
                         SAGE, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

    # ---------------------------------------------------- 6. ORDER BY

    def ordering(self):
        fields = ("Name", "Date of Birth", "Average")
        records = [(r[1], r[2], r[4]) for r in STUDENT_RECORDS]
        table = RecordTable(fields, records, size=LABEL_SIZE)

        with self.beat("sort_open") as t:
            self.section(t, "ORDER BY", SORT)
            self.place(table, self.head, buff=GAP_MD * 1.5)
            self.sorted_table = table
            self.play(FadeIn(table.head), Create(table.rule),
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(row) for row in table.rows],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("sorts_results") as t:
            self.say(t, "it sorts what comes back", fraction=0.4)
            t.hold()

        with self.beat("ascending") as t:
            self.say(t, "ascending: low to high", fraction=0.4)
            t.hold()

        with self.beat("a_to_z") as t:
            self.say(t, "ascending: low to high, or A to Z", fraction=0.4)
            t.hold()

        with self.beat("descending") as t:
            self.say(t, "descending: high to low, or Z to A", fraction=0.4)
            t.hold()

        # The orders are worked out from the records, not typed: a figure
        # that sorted them by hand could disagree with its own data.
        by_date = sorted(range(len(records)), key=lambda i: records[i][1])
        by_average = sorted(range(len(records)),
                            key=lambda i: -float(records[i][2]))

        with self.beat("dob_ascending") as t:
            self.drop_note(t)
            self.play(*table.light_field(1), run_time=t.fill(0.25))
            self.play(*table.reorder(by_date), run_time=t.fill(0.4))
            t.hold()

        with self.beat("average_descending") as t:
            self.play(*table.settle(), *table.settle_head(),
                      run_time=t.fill(0.2))
            self.play(*table.light_field(2), run_time=t.fill(0.2))
            self.play(*table.reorder(by_average), run_time=t.fill(0.4))
            t.hold()

        with self.beat("display_only") as t:
            self.play(*table.settle(), *table.settle_head(),
                      run_time=t.fill(0.25))
            self.say(t, "the display changes", fraction=0.3)
            t.hold()

        with self.beat("not_stored") as t:
            self.say(t, "the display changes; the stored table does not",
                     fraction=0.4, color=TERRACOTTA)
            t.hold()

        with self.beat("cambridge_words") as t:
            self.wipe(t)
            self.title(t, "The Cambridge wording", fraction=0.12)
            form = CodeBlock(CAMBRIDGE_FORM, size=LABEL_SIZE)
            self.place(form, self.head, buff=GAP_LG)
            self.form = form
            self.play(*[Write(line) for line in form.lines],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("key_thing") as t:
            self.play(*self.form.light_all(color=SAGE),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("shorter_forms") as t:
            self.say(t, "DESC and ASC are real SQL, not Cambridge "
                        "pseudocode", fraction=0.4)
            t.hold()

    # ------------------------------------------------- 7. SUM and COUNT

    def totals(self):
        fields = ("Name", "Fee Paid", "Average")
        records = [(r[1], r[3], r[4]) for r in STUDENT_RECORDS]
        table = RecordTable(fields, records, size=LABEL_SIZE)

        with self.beat("totals_open") as t:
            self.section(t, "SUM and COUNT", TOTALS)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.totals_table = table
            self.play(FadeIn(table.head), Create(table.rule),
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(row) for row in table.rows],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("sum_adds") as t:
            self.play(*table.light_field(2), run_time=t.fill(0.4))
            t.hold()

        # Both numbers come out of the records. A total typed into the
        # scene is a total that can be wrong without anything noticing.
        total = sum(averages())
        unpaid = sum(1 for ok in paid() if not ok)

        with self.beat("sum_example") as t:
            line = serif(f"SUM(Average)  =  {total:g}", BODY_SIZE, SAGE)
            self.place(line, table, buff=GAP_MD * 1.1)
            self.sum_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("count_counts") as t:
            self.play(FadeOut(self.sum_line), *table.settle(),
                      *table.settle_head(), run_time=t.fill(0.25))
            self.play(*table.light_field(1), run_time=t.fill(0.3))
            t.hold()

        with self.beat("count_example") as t:
            self.play(*table.reject(0), *table.reject(2), run_time=t.fill(0.3))
            self.play(*table.light_record(1), run_time=t.fill(0.3))
            t.hold()

        with self.beat("count_query") as t:
            line = serif(f"COUNT(StudentID)  =  {unpaid}", BODY_SIZE, SAGE)
            self.place(line, table, buff=GAP_MD * 1.1)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("distinguish") as t:
            self.wipe(t)
            self.title(t, "Not the same function", fraction=0.12,
                       color=TERRACOTTA)
            t.hold()

        with self.beat("sum_numeric") as t:
            pair = self.lines("SUM adds the numbers in a field.",
                              "COUNT counts the records.",
                              size=BODY_SIZE, align=LEFT)
            self.stack(pair, self.head, buff=GAP_MD * 1.4)
            self.play(FadeIn(pair[0]), run_time=t.fill(0.3))
            self.play(FadeIn(pair[1]), run_time=t.fill(0.3))
            t.hold()

    # --------------------------------------------- 8. predicting output

    def predicting(self):
        with self.beat("predict_open") as t:
            self.section(t, "Predicting the output", PREDICT)
            steps, rows = numbered(PREDICT_STEPS, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.3)
            self.place(steps, self.head, buff=GAP_MD * 1.3)
            self.steps = rows
            t.hold()

        with self.beat("disciplined") as t:
            self.say(t, "the same five moves, in the same order",
                     fraction=0.35)
            t.hold()

        for index, name in enumerate(["step_from", "step_where",
                                      "step_discard", "step_select",
                                      "step_order"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.steps[index]), run_time=t.fill(0.4))
                t.hold()

        fields = ("Student ID", "Name", "Fee Paid", "Average")
        records = [(r[0], r[1], r[3], r[4]) for r in STUDENT_RECORDS]
        # Tighter rows than the other tables, because this is the one
        # frame that holds a four-line query and a four-row table at
        # once: at the usual row gap the two of them need 5.78 units
        # under the heading and there are 5.67. The alternative was
        # folding SELECT and FROM onto one line, which would contradict
        # the figure in section 4 that teaches one clause per line.
        table = RecordTable(fields, records, size=MARGIN_SIZE,
                            row_gap=GAP_SM * 1.1)
        query = CodeBlock(MAIN_QUERY, size=MARGIN_SIZE)

        with self.beat("predict_example") as t:
            self.wipe(t)
            self.title(t, "Run it on three records", fraction=0.1)
            self.place(query, self.head, buff=GAP_MD * 1.1)
            self.place(table, query, buff=GAP_MD * 1.2)
            self.output = table
            self.play(Write(query.lines[0]), Write(query.lines[1]),
                      run_time=t.fill(0.3))
            self.play(FadeIn(table.head), Create(table.rule),
                      *[FadeIn(row) for row in table.rows],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("then_sorting") as t:
            self.play(Write(query.lines[2]), run_time=t.fill(0.3))
            self.play(Write(query.lines[3]), run_time=t.fill(0.3))
            t.hold()

        # Whether each record survives WHERE Average >= 70 is decided
        # here from the record's own average, so a mark cannot contradict
        # the number it sits beside.
        qualifies = [a >= 70 for a in averages()]
        marks = []
        for row, ok in enumerate(qualifies):
            mark = tick(LABEL_SIZE) if ok else cross(LABEL_SIZE)
            mark.move_to(table.right_of(row, gap=GAP_MD * 0.9))
            marks.append(mark)

        with self.beat("aisha_qualifies") as t:
            self.play(FadeIn(marks[0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("bilal_excluded") as t:
            self.play(FadeIn(marks[1]), *table.reject(1),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("chen_qualifies") as t:
            self.play(FadeIn(marks[2]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("chen_first") as t:
            # This is the output, so what is not in the output leaves:
            # the two fields SELECT did not ask for, the record WHERE
            # discarded, and every mark, because a tick beside a row
            # that is no longer being judged is a tick about nothing.
            # The discarded record has to go rather than stay grey --
            # it sits in the slot the sort is about to move Aisha into,
            # and two records in one slot is one unreadable row.
            keep = [i for i, ok in enumerate(qualifies) if ok]
            keep.sort(key=lambda i: -averages()[i])
            going = {}
            for mobject in (table.hide_field(0) + table.hide_field(2)
                            + marks
                            + [cell for row, ok in enumerate(qualifies)
                               if not ok for cell in table.rows[row]]):
                going[id(mobject)] = mobject
            self.play(*[FadeOut(m) for m in going.values()],
                      run_time=t.fill(0.25))
            self.play(*table.reorder(keep), run_time=t.fill(0.4))
            t.hold()

        with self.beat("prevents_mistakes") as t:
            self.say(t, "one pass, in order, every time", fraction=0.4,
                     color=SAGE)
            t.hold()

    # ------------------------------------------------ 9. designing a table

    def designing(self):
        with self.beat("design_open") as t:
            self.section(t, "Designing from the requirements", DESIGN)
            steps, rows = numbered(DESIGN_STEPS, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.3)
            self.place(steps, self.head, buff=GAP_MD * 1.3)
            self.design_rows = rows
            t.hold()

        with self.beat("identify_entity") as t:
            self.play(FadeIn(self.design_rows[0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("entity_examples") as t:
            self.say(t, "a book, a student, a product, an appointment",
                     fraction=0.4)
            t.hold()

        with self.beat("one_field_each") as t:
            self.play(FadeIn(self.design_rows[1]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("avoid_several") as t:
            self.say(t, "one fact per field, never two", fraction=0.4,
                     color=TERRACOTTA)
            t.hold()

        for index, name in enumerate(["choose_types", "select_key",
                                      "add_validation"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.design_rows[index + 2]),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("bookstore") as t:
            self.wipe(t)
            self.title(t, "A bookstore's table", fraction=0.12)
            table, cells, heads = columns(["Field", "Type", "Why this one"],
                                          BOOK_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.1)
            self.place(table, self.head, buff=GAP_MD * 1.3)
            self.book = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("book_fields") as t:
            self.play(*[FadeIn(row[0]) for row in self.book],
                      run_time=t.fill(0.4))
            t.hold()

        for index, name in enumerate(["code_key", "title_presence",
                                      "price_real", "date_field",
                                      "stock_boolean"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.book[index][1]),
                          FadeIn(self.book[index][2]),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("each_decision") as t:
            self.play(*[cell.animate.set_color(SAGE)
                        for cell in self.book[0]], run_time=t.fill(0.4))
            t.hold()

    # ------------------------------------------------------ 10. validation

    def validation(self):
        with self.beat("validation_open") as t:
            self.section(t, "Validation", VALIDATE)
            t.hold()

        with self.beat("validation_checks") as t:
            line = prose("Does the input follow the rules, and is it "
                         "reasonable?", TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_MD * 1.3)
            self.ask_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        price = VarBox("Price", "99", width=3.2)
        title_box = VarBox("Title", "The Pearl", width=3.6)
        rule = serif("Price > 0", LABEL_SIZE, GREY)
        present = serif("not blank", LABEL_SIZE, GREY)
        yes_price = tick(LABEL_SIZE)
        yes_title = tick(LABEL_SIZE)

        with self.beat("range_check") as t:
            price.move_to([-3.2, -0.2, 0])
            rule.next_to(price.box, DOWN, buff=GAP_SM * 0.9)
            yes_price.next_to(price.box, RIGHT, buff=GAP_SM * 0.9)
            self.price = price
            self.play(Create(price.box), FadeIn(price.name),
                      FadeIn(price.value), run_time=t.fill(0.3))
            self.play(FadeIn(rule), FadeIn(yes_price), run_time=t.fill(0.3))
            t.hold()

        with self.beat("presence_check") as t:
            title_box.move_to([3.2, -0.2, 0])
            present.next_to(title_box.box, DOWN, buff=GAP_SM * 0.9)
            yes_title.next_to(title_box.box, RIGHT, buff=GAP_SM * 0.9)
            self.play(Create(title_box.box), FadeIn(title_box.name),
                      FadeIn(title_box.value), run_time=t.fill(0.35))
            self.play(FadeIn(present), FadeIn(yes_title),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("cannot_prove") as t:
            # The heading stays charcoal. Terracotta is about to do real
            # work twice in this figure -- on the value that passes, and
            # then on the price it should have been -- and a terracotta
            # heading over a terracotta box over a terracotta line is
            # three things shouting at once.
            self.play(FadeOut(self.ask_line), run_time=t.fill(0.15))
            self.title_swap(t, "What it cannot prove", fraction=0.14)
            t.hold()

        with self.beat("ninety_nine") as t:
            self.play(*self.price.light(), run_time=t.fill(0.4))
            t.hold()

        with self.beat("could_be_wrong") as t:
            truth = prose("and the real price is 9.99", BODY_SIZE,
                          TERRACOTTA, 11.4)
            self.place(truth, rule, buff=GAP_MD * 1.2)
            truth.move_to([self.price.box.get_center()[0],
                           truth.get_center()[1], 0])
            # The box gives the colour back as the line takes it: what
            # the viewer should be looking at has moved from the value
            # that passed the check to the price it should have been.
            self.play(*self.price.settle(), run_time=t.fill(0.15))
            self.play(Write(truth), run_time=t.fill(0.45))
            t.hold()

        with self.beat("improves_quality") as t:
            # Above the boxes, not in the commentary band: the band is
            # where "and the real price is 9.99" already sits, and that
            # line is the point of the section -- it does not move for a
            # summary of itself.
            self.say(t, "better data, not true data", fraction=0.4,
                     y=1.6)
            t.hold()

        with self.beat("exam_answer") as t:
            self.wipe(t)
            self.title(t, "In an exam answer", fraction=0.12)
            pair = self.lines("Say what the rule checks.",
                              "Say what it cannot establish.",
                              size=TITLE_SIZE, align=LEFT)
            self.stack(pair, self.head, buff=GAP_MD * 1.4)
            self.play(FadeIn(pair[0]), run_time=t.fill(0.3))
            self.play(FadeIn(pair[1]), run_time=t.fill(0.3))
            t.hold()

    # ----------------------------------------------------------- 11. recap

    def recap(self):
        groups = [
            (["recap_open", "r_field", "r_record", "r_table"], 0),
            (["r_types", "r_key"], 1),
            (["r_select", "r_from"], 2),
            (["r_and", "r_or", "r_sum", "r_count"], 3),
            (["r_predict", "r_sort"], 4),
        ]
        for beats, index in groups:
            heading, lines = RECAP_CARDS[index]
            card = None
            for position, beat_name in enumerate(beats):
                with self.beat(beat_name) as t:
                    if position == 0:
                        if index == 0:
                            self.section(t, heading, RECAP)
                        else:
                            self.wipe(t)
                            self.title_swap(t, heading, fraction=0.14)
                        card = self.lines(*lines, size=BODY_SIZE, align=LEFT)
                        self.stack(card, self.head, buff=GAP_MD * 1.2)
                    share = len(lines) * (position + 1) // len(beats)
                    already = len(lines) * position // len(beats)
                    for line in card[already:share]:
                        self.play(FadeIn(line),
                                  run_time=t.fill(
                                      0.5 / max(1, share - already)))
                    t.hold()

    # ------------------------------------------------------ 12. the exam

    def habits(self):
        with self.beat("habits_open") as t:
            self.section(t, "In the exam", HABITS)
            rules, rows = numbered(EXAM_RULES, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.2)
            self.place(rules, self.head, buff=GAP_MD * 1.2)
            self.exam_rows = rows
            self.play(FadeIn(rows[0]), run_time=t.fill(0.35))
            t.hold()

        for index, name in enumerate(["habit_key", "habit_order",
                                      "habit_conditions",
                                      "habit_validation"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.exam_rows[index + 1]),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("not_prove") as t:
            self.play(*[cell.animate.set_color(TERRACOTTA)
                        for cell in self.exam_rows[4]],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("workbook") as t:
            self.wipe(t)
            self.title(t, "Then practise it", fraction=0.1)
            line = prose("The Chapter 9 questions in the O Level Computer "
                         "Science Interactive Exam Workbook.", BODY_SIZE,
                         CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG * 0.9)
            self.book_line = line
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

        with self.beat("ordered_it") as t:
            self.say(t, "the link is in the group", fraction=0.35)
            t.hold()

        with self.beat("practice") as t:
            self.drop_note(t)
            words = VGroup(*[serif(word, TITLE_SIZE, TERRACOTTA)
                             for word in ("Practice.", "Practice.",
                                          "Practice.")])
            words.arrange(RIGHT, buff=GAP_MD)
            self.place(words, self.book_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(words), run_time=t.fill(0.45))
            t.hold()

        with self.beat("close") as t:
            line = prose("Design the table, then trace the query.",
                         BODY_SIZE, SAGE, 11.4)
            self.place(line, None, buff=GAP_MD)
            line.move_to([0, FLOOR + 0.9, 0])
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

    # ------------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def section(self, t, text, index, fraction=0.14):
        """Open one of the twelve: clear, light the strip, name it."""
        self.wipe(t)
        if self.strip not in self.mobjects:
            self.play(FadeIn(self.strip), run_time=t.fill(0.05))
            self.keep = [self.margin, self.strip]
            self.floor = FLOOR
        head = fit(serif(text, TITLE_SIZE, CHARCOAL))
        head.to_edge(UP, buff=GAP_MD * 1.7)
        self.play(*self.strip.focus(index), Write(head),
                  run_time=t.fill(fraction))
        self.head = head
        return head

    def title(self, t, text, fraction=0.1, color=CHARCOAL):
        head = fit(serif(text, TITLE_SIZE, color))
        head.to_edge(UP, buff=GAP_MD * 1.7)
        self.play(Write(head), run_time=t.fill(fraction))
        self.head = head
        return head

    def title_swap(self, t, text, fraction=0.1, color=CHARCOAL):
        head = fit(serif(text, TITLE_SIZE, color))
        head.to_edge(UP, buff=GAP_MD * 1.7)
        if self.head is not None and self.head in self.mobjects:
            self.play(Transform(self.head, head), run_time=t.fill(fraction))
        else:
            self.play(Write(head), run_time=t.fill(fraction))
            self.head = head
        return self.head

    def lines(self, *texts, size=BODY_SIZE, color=CHARCOAL,
              buff=GAP_SM * 1.3, align=None, width=FRAME_SAFE):
        group = VGroup(*[prose(x, size, color, width) for x in texts])
        if align is None:
            group.arrange(DOWN, buff=buff)
        else:
            group.arrange(DOWN, buff=buff, aligned_edge=align)
        return group

    def stack(self, group, top=None, buff=GAP_MD, floor=None, align=ORIGIN):
        floor = self.floor if floor is None else floor
        for factor in (1.0, 0.85, 0.7, 0.55, 0.42, 0.32, 0.24):
            gap = buff * factor
            group.arrange(DOWN, buff=gap, aligned_edge=align)
            if top is None:
                group.move_to(ORIGIN)
            else:
                group.next_to(top, DOWN, buff=gap)
            if group.get_bottom()[1] >= floor:
                return group
        raise ValueError(
            f"Beat '{self._beat_name}': a stack {group.height:.2f} units "
            f"tall cannot clear y={floor} under this heading. Shorten it.")

    def place(self, mobject, top=None, buff=GAP_MD, floor=None):
        floor = self.floor if floor is None else floor
        for factor in (1.0, 0.9, 0.78, 0.66, 0.55, 0.45, 0.35):
            if top is None:
                mobject.move_to(ORIGIN)
            else:
                mobject.next_to(top, DOWN, buff=buff * factor)
                mobject.move_to([0, mobject.get_center()[1], 0])
            if mobject.get_bottom()[1] >= floor:
                return mobject
        raise ValueError(
            f"Beat '{self._beat_name}': there is no room under this content "
            f"for something {mobject.height:.2f} units tall above "
            f"y={floor}. It would land on the numbered strip.")

    def drop_note(self, t, fraction=0.08):
        """Take the commentary line away before a figure grows into it."""
        if self.note is not None and self.note in self.mobjects:
            self.play(FadeOut(self.note), run_time=t.fill(fraction))
        self.note = None

    def wipe(self, t, fraction=0.05):
        old = [m for m in self.mobjects if m not in self.keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=t.fill(fraction))
        self.head = self.note = self.side = None

    def say(self, t, text, fraction=0.2, color=GREY, size=LABEL_SIZE,
            y=None, anchor=None, buff=GAP_MD):
        """The running line of commentary, swapped in place."""
        line = prose(text, size, color, 12.0)
        if anchor is not None:
            self.place(line, anchor, buff=buff)
        else:
            line.move_to([0, self.floor + 0.35 if y is None else y, 0])
            self.band_is_clear(line)
        if self.note is None or self.note not in self.mobjects:
            self.note = line
            self.play(FadeIn(line), run_time=t.fill(fraction))
        else:
            line.move_to(self.note)
            self.play(Transform(self.note, line), run_time=t.fill(fraction))
        return self.note

    def band_is_clear(self, line, tol=0.05, clearance=0.08):
        """Refuse to print commentary through whatever is already there."""
        for mobject in self.mobjects:
            if mobject in self.keep or mobject is self.note:
                continue
            wide = (min(line.get_right()[0], mobject.get_right()[0])
                    - max(line.get_left()[0], mobject.get_left()[0]))
            high = (min(line.get_top()[1], mobject.get_top()[1])
                    - max(line.get_bottom()[1], mobject.get_bottom()[1]))
            if wide > tol and high > -clearance:
                what = getattr(mobject, "text", None) or type(mobject).__name__
                raise ValueError(
                    f"Beat '{self._beat_name}': the commentary band at "
                    f"y={line.get_center()[1]:.2f} "
                    f"(y {line.get_bottom()[1]:.2f} to "
                    f"{line.get_top()[1]:.2f}) runs through {what!r} "
                    f"(y {mobject.get_bottom()[1]:.2f} to "
                    f"{mobject.get_top()[1]:.2f}), overlapping "
                    f"{wide:.2f} x {high:.2f} units. Move the figure or "
                    f"drop the line."
                )
