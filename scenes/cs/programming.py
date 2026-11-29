"""Chapter 8, Programming: Cambridge O Level 2210.

Sixteen numbered sections and an opening, every reveal anchored to the
narration by build/beats_ch08.py.

This chapter is pseudocode, so most of it is ``CodeBlock`` lighting one
line at a time -- which is the right figure, because the thing being
taught is what each line does and in what order. Four pictures carry
what code cannot say:

  * ``VarBox``     a variable's value is replaced on screen and a
                   constant's refuses to be. The component raises if a
                   scene tries to assign to a constant, so the figure
                   cannot contradict the lesson.
  * ``Remainder``  seventeen squares in three groups of five with two
                   over. DIV and MOD are the pair students swap, and
                   this is the one frame where which is which is
                   visible rather than asserted.
  * ``ModuleBox``  a function with a value coming back and a procedure
                   without one, side by side.
  * ``Grid2D``     a seating plan with both indices showing, for the
                   error the syllabus names: one index where two are
                   needed.

``ValueRow`` from Chapter 7 comes back twice, with position numbers
under it this time: once as the letters of CODE for LENGTH and
SUBSTRING, once as an array of marks.

The reading is a clean synthetic one. Where a caption and the audio
seem to disagree, the transcriber is what the beats were anchored to: it
heard "four" for FOR, "Manned" for AND, and "Right mode" for WRITE mode.
build/beats_ch08.py lists them.

Timing: timings/cs.programming.json
Render: python build/render.py scripts/CH08-programming.md \\
    audio/CH08-programming.mp3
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
from components.algorithms import ValueRow
from components.editorial import columns, fit, numbered, prose
from components.os_core import Chain, callout
from components.os_shape import SortBench, chips, grid
from components.programming import Grid2D, ModuleBox, Remainder, VarBox
from components.software import CodeBlock
from components.syllabus_map import TopicStrip
from scenes.base import SATScene

FRAME_SAFE = 12.6
FLOOR = -3.05
BARE_FLOOR = -3.5

PARTS = ["Variables and constants", "Data types", "In, out, assign",
         "Selection", "The three loops", "Counting in a loop",
         "Operators", "Strings", "Nesting", "Procedures and functions",
         "Parameters", "Style", "Arrays", "Files", "Planning", "Recap"]
(STORE, TYPES, IOA, SELECT, LOOPS, COUNTING, OPS, STRINGS, NESTING,
 MODULES, PARAMS, STYLE, ARRAYS, FILES, PLAN, RECAP) = range(16)

AGENDA = ["Data types", "Selection", "Loops", "Operators",
          "Procedures", "Arrays and files"]

TYPE_ROWS = [
    ("INTEGER", "a whole number", "-7, 0, 42"),
    ("REAL", "a number with a fraction", "3.14"),
    ("CHAR", "one character", "'A'"),
    ("STRING", "characters together", '"Lahore"'),
    ("BOOLEAN", "one of two values", "TRUE"),
]

IOA_CODE = [
    'OUTPUT "Enter your name"',
    "INPUT Name",
    "Score <- 75",
    "OUTPUT Name, Score",
]

IF_CODE = [
    "IF Mark >= 80 THEN",
    '    Grade <- "A"',
    "ELSE",
    '    Grade <- "B or lower"',
    "ENDIF",
    "OUTPUT Grade",
]

CASE_CODE = [
    "CASE OF Choice",
    '    1: OUTPUT "Add"',
    '    2: OUTPUT "Search"',
    '    OTHERWISE OUTPUT "Invalid"',
    "ENDCASE",
]

# Measured against the frame, not judged by eye: the first wording of
# this table needed 13.42 units.
LOOP_ROWS = [
    ("FOR", "a known count", "counter runs out"),
    ("WHILE", "zero or more", "tested first"),
    ("REPEAT", "at least once", "tested last"),
]

FOR_CODE = [
    "FOR Index <- 1 TO 10",
    "    OUTPUT Index",
    "NEXT Index",
]

WHILE_CODE = [
    'Password <- ""',
    'WHILE Password <> "OPEN" DO',
    "    INPUT Password",
    "ENDWHILE",
]

REPEAT_CODE = [
    "REPEAT",
    "    INPUT Mark",
    "UNTIL Mark >= 0 AND Mark <= 100",
]

TOTAL_CODE = [
    "Total <- 0",
    "PassCount <- 0",
    "FOR Index <- 1 TO 20",
    "    INPUT Mark",
    "    Total <- Total + Mark",
    "    IF Mark >= 50 THEN",
    "        PassCount <- PassCount + 1",
    "    ENDIF",
    "NEXT Index",
    "Average <- Total / 20",
]

RELATIONAL = ["=", "<", "<=", ">", ">=", "<>"]

LOGICAL_ROWS = [
    ("AND", "both conditions true"),
    ("OR", "at least one true"),
    ("NOT", "turns it round"),
]

NEST_CODE = [
    "FOR Index <- 1 TO 30",
    "    INPUT Mark",
    "    IF Mark >= 50 THEN",
    "        PassCount <- PassCount + 1",
    "    ENDIF",
    "NEXT Index",
]

PARAM_CODE = [
    "PROCEDURE DisplayResult(Name : STRING, Mark : INTEGER)",
    "    OUTPUT Name, Mark",
    "ENDPROCEDURE",
    "",
    'CALL DisplayResult("Aisha", 78)',
]

STYLE_RULES = [
    "Names that say what they hold.",
    "Indentation that shows the structure.",
    "Constants for what must not change.",
    "Comments that explain, not repeat.",
    "Modules small enough to test.",
]

LIBRARY_ROWS = [
    ("DIV", "the whole quotient"),
    ("MOD", "the remainder"),
    ("ROUND", "to so many decimal places"),
    ("RANDOM", "a number from 0 to 1"),
]

ARRAY_CODE = [
    "DECLARE Mark : ARRAY[1:30] OF INTEGER",
    "FOR Index <- 1 TO 30",
    "    INPUT Mark[Index]",
    "NEXT Index",
]

TWOD_CODE = [
    "FOR Row <- 1 TO 4",
    "    FOR Seat <- 1 TO 5",
    "        OUTPUT Plan[Row, Seat]",
    "    NEXT Seat",
    "NEXT Row",
]

FILE_CODE = [
    'OPENFILE "names.txt" FOR READ',
    "FOR Index <- 1 TO 10",
    '    READFILE "names.txt", Name',
    "    OUTPUT Name",
    "NEXT Index",
    'CLOSEFILE "names.txt"',
]

PLAN_STEPS = [
    "Inputs, outputs, and what must be stored.",
    "Types, constants, arrays, files.",
    "Validation, and input that repeats.",
    "Procedures and functions for the big tasks.",
    "Trace a normal case and both limits.",
]

RECAP_CARDS = [
    ("What a program stores", [
        "Variables change; constants do not.",
        "A data type says what kind of value it is.",
        "Input, output, and the assignment arrow.",
    ]),
    ("How it chooses and repeats", [
        "Selection decides; iteration repeats.",
        "FOR when the count is known.",
        "WHILE tests first; REPEAT tests last.",
    ]),
    ("How it is organized", [
        "Procedures and functions split the work.",
        "Parameters carry data in; functions return.",
        "Arrays hold many values; 2-D needs two indices.",
        "Files keep data after the program ends.",
    ]),
]

EXAM_RULES = [
    "Arrow to store, equals to compare.",
    "Initialize every counter and total.",
    "Pick the loop that fits the task.",
    "Check the index range you were given.",
    "Two indices for a two-dimensional array.",
    "Close every IF, loop and module.",
]


class Programming(SATScene):
    scene_id = "cs.programming"

    def construct(self):
        self.margin = mono("Programming · Chapter 8", MARGIN_SIZE)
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
        self.variables_and_constants()
        self.data_types()
        self.in_out_assign()
        self.selection()
        self.the_loops()
        self.counting()
        self.operators()
        self.strings()
        self.nesting()
        self.modules()
        self.parameters()
        self.style()
        self.arrays()
        self.files()
        self.planning()
        self.recap()

    # --------------------------------------------------------- opening

    def opening(self):
        with self.beat("open") as t:
            chapter = serif("Chapter 8", LABEL_SIZE, SLATE)
            title = fit(serif("Programming", DISPLAY_SIZE, CHARCOAL))
            board = prose("Cambridge O Level Computer Science 2210",
                          LABEL_SIZE, GREY)
            card = VGroup(chapter, title, board).arrange(DOWN, buff=GAP_MD)
            card.move_to(ORIGIN)
            self.play(FadeIn(chapter), run_time=t.fill(0.25))
            self.play(Write(title), run_time=t.fill(0.4))
            self.board = board
            t.hold()

        with self.beat("move_from") as t:
            self.play(FadeIn(self.board), run_time=t.fill(0.35))
            t.hold()

        with self.beat("we_work") as t:
            self.wipe(t)
            self.title(t, "What this chapter covers", fraction=0.12)
            plan, items = grid(AGENDA, columns=3, size=LABEL_SIZE,
                               h_gap=GAP_MD * 1.1, v_gap=GAP_SM * 1.8)
            self.place(plan, self.head, buff=GAP_LG)
            self.plan_items = items
            self.play(FadeIn(items[0]), FadeIn(items[1]),
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("more_topics") as t:
            self.play(*[FadeIn(self.plan_items[i]) for i in (2, 3, 4, 5)],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("not_memorize") as t:
            self.wipe(t)
            self.title(t, "Not a list to memorize", fraction=0.12,
                       color=TERRACOTTA)
            t.hold()

        with self.beat("understand") as t:
            line = prose("What each part does, and how they go together.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

    # ----------------------------------- 1. variables and constants

    def variables_and_constants(self):
        score = VarBox("Score", 75)
        fixed = VarBox("MaxMark", 100, color=SAGE, fixed=True)

        with self.beat("store_open") as t:
            self.section(t, "Somewhere to put the data", STORE)
            t.hold()

        with self.beat("variable_is") as t:
            score.move_to([-3.3, 0.4, 0])
            self.score = score
            self.play(Create(score.box), FadeIn(score.name),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("score_example") as t:
            self.play(FadeIn(score.value), run_time=t.fill(0.4))
            t.hold()

        with self.beat("can_change") as t:
            old, new = score.assign(82)
            self.play(Transform(old, new), run_time=t.fill(0.45))
            t.hold()

        with self.beat("constant_is") as t:
            fixed.move_to([3.3, 0.4, 0])
            self.fixed = fixed
            self.play(Create(fixed.box), FadeIn(fixed.name),
                      FadeIn(fixed.value), run_time=t.fill(0.45))
            t.hold()

        with self.beat("max_mark") as t:
            self.say(t, "and it stays 100 wherever the program checks it",
                     fraction=0.4)
            t.hold()

        with self.beat("easier_update") as t:
            self.say(t, "if the maximum ever changes, it changes here",
                     fraction=0.4)
            t.hold()

        with self.beat("one_place") as t:
            self.say(t, "in one place, not in twenty", fraction=0.4,
                     color=SAGE)
            t.hold()

    # ------------------------------------------------- 2. the data types

    def data_types(self):
        with self.beat("types_open") as t:
            self.section(t, "Five data types", TYPES)
            # Tight rows: at the usual gap six rows reach y -2.48 and
            # the commentary band starts there, and this section has
            # three commentary beats under the table.
            table, cells, heads = columns(["Type", "Holds", "For example"],
                                          TYPE_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 0.9)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.types = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.3))
            t.hold()

        for index, name in enumerate(["integer", "real", "character",
                                      "string_type", "boolean"]):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.types[index])),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("choose_type") as t:
            self.say(t, "pick the type that fits the data", fraction=0.4)
            t.hold()

        with self.beat("price_real") as t:
            self.play(*[cell.animate.set_color(TERRACOTTA)
                        for cell in self.types[1]], run_time=t.fill(0.4))
            t.hold()

        with self.beat("mark_integer") as t:
            self.play(*[cell.animate.set_color(GREY if i == 0 else CHARCOAL)
                        for i, cell in enumerate(self.types[1])],
                      *[cell.animate.set_color(TERRACOTTA)
                        for cell in self.types[0]], run_time=t.fill(0.4))
            t.hold()

        with self.beat("attendance") as t:
            self.play(*[cell.animate.set_color(GREY if i == 0 else CHARCOAL)
                        for i, cell in enumerate(self.types[0])],
                      *[cell.animate.set_color(TERRACOTTA)
                        for cell in self.types[4]], run_time=t.fill(0.4))
            t.hold()

    # ------------------------------------ 3. input, output and assignment

    def in_out_assign(self):
        with self.beat("ioa_open") as t:
            self.section(t, "In, out, and stored", IOA)
            three, each = chips(["INPUT", "OUTPUT", "Assignment"],
                                size=LABEL_SIZE, rows=1)
            self.place(three, self.head, buff=GAP_LG)
            self.three = each
            t.hold()

        with self.beat("input_is") as t:
            self.play(FadeIn(self.three[0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("output_is") as t:
            self.play(FadeIn(self.three[1]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("assign_is") as t:
            self.play(FadeIn(self.three[2]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("left_arrow") as t:
            arrow = fit(mono("Score <- 75", DISPLAY_SIZE, CHARCOAL))
            self.place(arrow, self.three[0], buff=GAP_LG)
            self.arrow_line = arrow
            self.play(Write(arrow), run_time=t.fill(0.45))
            t.hold()

        with self.beat("say_gets") as t:
            self.say(t, "read it as: Score gets 75", fraction=0.4)
            t.hold()

        with self.beat("score_gets") as t:
            self.say(t, "75 is now in the box called Score", fraction=0.4)
            t.hold()

        bench = None
        with self.beat("equals_different") as t:
            self.wipe(t)
            self.title(t, "One arrow, one equals sign", fraction=0.14)
            bench = SortBench("Stores a value", "Compares values")
            bench.next_to(self.head, DOWN, buff=GAP_MD)
            self.bench = bench
            self.play(Write(bench.heads[0]), Write(bench.heads[1]),
                      Create(bench.rules), run_time=t.fill(0.35))
            self.play(FadeIn(bench.item(0, "Score <- 75")),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("compares") as t:
            self.play(FadeIn(bench.item(1, "IF Score = 75")),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("remember_both") as t:
            self.say(t, "the arrow puts a value in; the equals sign asks "
                        "a question", fraction=0.45, color=TERRACOTTA)
            t.hold()

        code = CodeBlock(IOA_CODE, size=LABEL_SIZE)
        with self.beat("prompt_name") as t:
            self.wipe(t)
            self.title(t, "All four, in order", fraction=0.12)
            self.place(code, self.head, buff=GAP_LG * 0.9)
            self.ioa_code = code
            self.play(FadeIn(code), run_time=t.fill(0.45))
            t.hold()

        with self.beat("basic_ops") as t:
            self.say(t, "these four are inside almost every program",
                     fraction=0.45)
            t.hold()

    # -------------------------------------- 4. sequence and selection

    def selection(self):
        with self.beat("select_open") as t:
            self.section(t, "Sequence, selection, iteration", SELECT)
            three, each = chips(["Sequence", "Selection", "Iteration"],
                                size=LABEL_SIZE, rows=1)
            self.place(three, self.head, buff=GAP_LG)
            self.order = each
            self.play(FadeIn(three), run_time=t.fill(0.4))
            t.hold()

        with self.beat("sequence_is") as t:
            self.play(self.order[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("two_numbers") as t:
            self.say(t, "input two numbers, add them, output the answer",
                     fraction=0.45)
            t.hold()

        with self.beat("selection_is") as t:
            self.play(self.order[0].animate.set_color(CHARCOAL),
                      self.order[1].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        code = CodeBlock(IF_CODE, size=LABEL_SIZE)
        with self.beat("if_tests") as t:
            self.wipe(t)
            self.title(t, "IF: one condition", fraction=0.12)
            self.place(code, self.head, buff=GAP_MD * 1.3)
            self.if_code = code
            self.play(FadeIn(code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("grade_a") as t:
            self.say(t, "eighty or more earns an A", fraction=0.4)
            t.hold()

        with self.beat("checks_mark") as t:
            self.play(*code.light(0), run_time=t.fill(0.4))
            t.hold()

        with self.beat("if_true") as t:
            self.play(*code.light(1), run_time=t.fill(0.4))
            t.hold()

        with self.beat("otherwise") as t:
            self.play(*code.light(3), run_time=t.fill(0.4))
            t.hold()

        with self.beat("exact") as t:
            self.play(*code.light(0), run_time=t.fill(0.3))
            self.say(t, "and the condition has to be exact", fraction=0.3)
            t.hold()

        bench = None
        with self.beat("too_vague") as t:
            self.wipe(t)
            self.title(t, "Vague, or testable", fraction=0.12)
            bench = SortBench("A computer cannot test", "A computer can")
            bench.next_to(self.head, DOWN, buff=GAP_MD)
            self.vague = bench
            self.play(Write(bench.heads[0]), Write(bench.heads[1]),
                      Create(bench.rules), run_time=t.fill(0.3))
            self.play(FadeIn(bench.item(0, "the mark is good")),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("clear_test") as t:
            self.play(FadeIn(bench.item(1, "Mark >= 80", color=SAGE)),
                      run_time=t.fill(0.45))
            t.hold()

        case_code = CodeBlock(CASE_CODE, size=LABEL_SIZE)
        with self.beat("case_is") as t:
            self.wipe(t)
            self.title(t, "CASE: one value, several options",
                       fraction=0.14)
            self.place(case_code, self.head, buff=GAP_MD * 1.3)
            self.case_code = case_code
            self.play(FadeIn(case_code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("menu") as t:
            self.play(*case_code.light(1), run_time=t.fill(0.4))
            t.hold()

        with self.beat("use_if") as t:
            self.say(t, "IF for a condition", fraction=0.4)
            t.hold()

        with self.beat("use_case") as t:
            self.say(t, "CASE for several values of one expression",
                     fraction=0.4)
            t.hold()

    # ----------------------------------------------- 5. the three loops

    def the_loops(self):
        with self.beat("loops_open") as t:
            self.section(t, "The three loops", LOOPS)
            table, cells, heads = columns(["", "Runs", "The condition"],
                                          LOOP_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.3)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.loop_rows = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("three_loops") as t:
            self.play(FadeIn(self.loop_rows[0][0]),
                      FadeIn(self.loop_rows[1][0]),
                      FadeIn(self.loop_rows[2][0]), run_time=t.fill(0.4))
            t.hold()

        for_code = CodeBlock(FOR_CODE, size=LABEL_SIZE)
        with self.beat("for_known") as t:
            self.play(FadeIn(self.loop_rows[0][1]),
                      FadeIn(self.loop_rows[0][2]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("for_example") as t:
            self.wipe(t)
            self.title(t, "FOR: a known number of times", fraction=0.14)
            self.place(for_code, self.head, buff=GAP_LG * 0.9)
            self.for_code = for_code
            self.play(FadeIn(for_code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("counter") as t:
            self.play(*for_code.light(0), run_time=t.fill(0.4))
            t.hold()

        while_code = CodeBlock(WHILE_CODE, size=LABEL_SIZE)
        with self.beat("while_is") as t:
            self.wipe(t)
            self.title(t, "WHILE: tested before the body", fraction=0.14)
            self.place(while_code, self.head, buff=GAP_LG * 0.9)
            self.while_code = while_code
            self.play(FadeIn(while_code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("checked_before") as t:
            self.play(*while_code.light(1), run_time=t.fill(0.4))
            t.hold()

        with self.beat("zero_times") as t:
            self.say(t, "so the body may never run at all", fraction=0.45,
                     color=TERRACOTTA)
            t.hold()

        with self.beat("password") as t:
            self.say(t, "keep asking until the password is OPEN",
                     fraction=0.45)
            t.hold()

        with self.beat("keep_asking") as t:
            self.play(*while_code.light(2), run_time=t.fill(0.4))
            t.hold()

        with self.beat("already_correct") as t:
            self.say(t, "right first time, and it does not repeat",
                     fraction=0.45)
            t.hold()

        repeat_code = CodeBlock(REPEAT_CODE, size=LABEL_SIZE)
        with self.beat("repeat_is") as t:
            self.wipe(t)
            self.title(t, "REPEAT: tested after the body", fraction=0.14)
            self.place(repeat_code, self.head, buff=GAP_LG * 0.9)
            self.repeat_code = repeat_code
            self.play(FadeIn(repeat_code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("at_least_once") as t:
            self.play(*repeat_code.light(1), run_time=t.fill(0.4))
            t.hold()

        with self.beat("mark_range") as t:
            self.play(*repeat_code.light(2), run_time=t.fill(0.4))
            t.hold()

        with self.beat("first_input") as t:
            self.say(t, "the input happens before the test", fraction=0.45)
            t.hold()

        with self.beat("useful_when") as t:
            self.say(t, "which is what you want when a value must be "
                        "entered", fraction=0.45)
            t.hold()

        with self.beat("key_difference") as t:
            self.wipe(t)
            self.title(t, "The difference is when it is tested",
                       fraction=0.14)
            t.hold()

        with self.beat("while_before") as t:
            first = prose("WHILE tests first, and may run zero times.",
                          BODY_SIZE, CHARCOAL, 11.4)
            self.place(first, self.head, buff=GAP_LG * 0.9)
            self.while_line = first
            self.play(FadeIn(first), run_time=t.fill(0.45))
            t.hold()

        with self.beat("repeat_after") as t:
            second = prose("REPEAT tests last, and always runs once.",
                           BODY_SIZE, SAGE, 11.4)
            self.place(second, self.while_line, buff=GAP_MD * 1.3)
            self.play(FadeIn(second), run_time=t.fill(0.45))
            t.hold()

    # --------------------------------------- 6. counting and totalling

    def counting(self):
        # Ten lines: at the default leading the block is 5.88 units
        # tall and there is nowhere under a heading to put it.
        code = CodeBlock(TOTAL_CODE, size=MARGIN_SIZE,
                         leading=GAP_SM * 0.65)

        with self.beat("count_open") as t:
            self.section(t, "Counting and totalling", COUNTING)
            self.place(code, self.head, buff=GAP_MD)
            self.total_code = code
            t.hold()

        with self.beat("twenty_marks") as t:
            self.play(FadeIn(code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("set_total") as t:
            self.play(*code.light(0), run_time=t.fill(0.4))
            t.hold()

        with self.beat("set_count") as t:
            self.play(*code.light(1), run_time=t.fill(0.4))
            t.hold()

        with self.beat("for_each") as t:
            self.play(*code.light(4), run_time=t.fill(0.4))
            t.hold()

        with self.beat("check_fifty") as t:
            self.play(*code.light(5), run_time=t.fill(0.4))
            t.hold()

        with self.beat("increase") as t:
            self.play(*code.light(6), run_time=t.fill(0.4))
            t.hold()

        with self.beat("average") as t:
            self.play(*code.light(9), run_time=t.fill(0.4))
            t.hold()

        with self.beat("init_matters") as t:
            self.wipe(t)
            self.title(t, "Set them before the loop", fraction=0.12,
                       color=TERRACOTTA)
            t.hold()

        with self.beat("unpredictable") as t:
            line = prose("A total that was never set to zero starts at "
                         "whatever was there.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG * 0.9)
            self.unpredictable = line
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

        with self.beat("counter_init") as t:
            line = prose("The same goes for every counter.", BODY_SIZE,
                         CHARCOAL, 11.4)
            self.place(line, self.unpredictable, buff=GAP_MD * 1.3)
            self.counter_line = line
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("never_stop") as t:
            line = prose("And an index that never changes is a loop that "
                         "never ends.", BODY_SIZE, TERRACOTTA, 11.4)
            self.place(line, self.counter_line, buff=GAP_MD * 1.3)
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

    # ------------------------------------------------------ 7. operators

    def operators(self):
        with self.beat("ops_open") as t:
            self.section(t, "The operators", OPS)
            kinds, each = chips(["Arithmetic", "Relational", "Logical"],
                                size=LABEL_SIZE, rows=1)
            self.place(kinds, self.head, buff=GAP_LG)
            self.kinds = each
            self.play(FadeIn(kinds), run_time=t.fill(0.4))
            t.hold()

        with self.beat("arithmetic") as t:
            self.play(self.kinds[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("five_ops") as t:
            row, each = chips(["+", "-", "*", "/", "^"], size=LABEL_SIZE,
                              rows=1)
            self.place(row, self.kinds[0], buff=GAP_LG * 0.9)
            self.symbols = row
            self.play(FadeIn(row), run_time=t.fill(0.4))
            t.hold()

        rest = Remainder()
        div_label, mod_label = rest.labels_under()
        with self.beat("divmod_important") as t:
            self.wipe(t)
            self.title(t, "DIV and MOD", fraction=0.12)
            figure = VGroup(rest, div_label, mod_label)
            figure.move_to([0, 0.1, 0])
            self.rest = rest
            self.div_label, self.mod_label = div_label, mod_label
            t.hold()

        with self.beat("div_is") as t:
            self.play(Create(VGroup(*rest.groups)), run_time=t.fill(0.45))
            t.hold()

        with self.beat("mod_is") as t:
            self.play(Create(rest.left_over), run_time=t.fill(0.45))
            t.hold()

        with self.beat("seventeen") as t:
            self.say(t, "seventeen, in groups of five", fraction=0.45)
            t.hold()

        with self.beat("div_result") as t:
            self.play(FadeIn(div_label), run_time=t.fill(0.45))
            t.hold()

        with self.beat("mod_result") as t:
            self.play(FadeIn(mod_label), run_time=t.fill(0.45))
            t.hold()

        with self.beat("relational") as t:
            self.wipe(t)
            self.title(t, "Relational: comparing two values",
                       fraction=0.14)
            t.hold()

        with self.beat("six_relational") as t:
            row, each = chips(RELATIONAL, size=LABEL_SIZE, rows=1)
            self.place(row, self.head, buff=GAP_LG)
            self.relational = row
            self.play(FadeIn(row), run_time=t.fill(0.45))
            t.hold()

        with self.beat("logical") as t:
            self.wipe(t)
            self.title(t, "Logical: joining conditions", fraction=0.12)
            table, cells, heads = columns(["", "True when"], LOGICAL_ROWS,
                                          size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.4)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.logical = cells
            self.play(Create(table.rule), run_time=t.fill(0.2))
            t.hold()

        for index, name in enumerate(["and_is", "or_is", "not_is"]):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.logical[index])),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("valid_mark") as t:
            line = fit(mono("Mark >= 0 AND Mark <= 100", TITLE_SIZE,
                            CHARCOAL))
            self.place(line, self.logical[2][1], buff=GAP_LG * 0.8)
            self.valid = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("both_parts") as t:
            self.play(self.valid.animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.45))
            t.hold()

    # -------------------------------------------------------- 8. strings

    def strings(self):
        row = ValueRow(list("CODE"), width=1.4, size=LABEL_SIZE)

        with self.beat("strings_open") as t:
            self.section(t, "Working with strings", STRINGS)
            t.hold()

        with self.beat("string_is") as t:
            self.place(row, self.head, buff=GAP_LG)
            numbers = row.indices()
            self.letters, self.numbers = row, numbers
            self.play(Create(row.boxes), FadeIn(row.texts),
                      FadeIn(numbers), run_time=t.fill(0.45))
            t.hold()

        with self.beat("length_is") as t:
            line = fit(mono('LENGTH("CODE")', TITLE_SIZE, CHARCOAL))
            self.place(line, self.numbers, buff=GAP_LG * 0.8)
            self.length_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("code_four") as t:
            answer = fit(mono("4", TITLE_SIZE, SAGE))
            self.place(answer, self.length_line, buff=GAP_MD)
            self.play(Write(answer), run_time=t.fill(0.45))
            t.hold()

        with self.beat("substring_is") as t:
            self.wipe(t)
            self.title(t, "SUBSTRING: part of a string", fraction=0.14)
            t.hold()

        with self.beat("substring_ex") as t:
            line = prose("Three characters, starting where the question "
                         "says to start.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG * 0.9)
            self.substring_line = line
            self.play(FadeIn(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("ucase") as t:
            pair, each = chips(["UCASE", "LCASE"], size=LABEL_SIZE, rows=1)
            self.place(pair, self.substring_line, buff=GAP_LG * 0.8)
            self.cases = pair
            self.play(FadeIn(pair), run_time=t.fill(0.45))
            t.hold()

        with self.beat("useful_for") as t:
            self.say(t, "useful when two names should match whatever the "
                        "capitals", fraction=0.45)
            t.hold()

        with self.beat("read_carefully") as t:
            self.say(t, "and check how the question numbers the positions",
                     fraction=0.45, color=TERRACOTTA)
            t.hold()

    # -------------------------------------------------------- 9. nesting

    def nesting(self):
        code = CodeBlock(NEST_CODE, size=LABEL_SIZE)

        with self.beat("nesting_open") as t:
            self.section(t, "One inside another", NESTING)
            self.place(code, self.head, buff=GAP_MD * 1.2)
            self.nest_code = code
            t.hold()

        with self.beat("called_nesting") as t:
            self.play(FadeIn(code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("loop_student") as t:
            self.play(*code.light(2), run_time=t.fill(0.45))
            t.hold()

        with self.beat("indentation") as t:
            self.play(*code.light_all(color=SLATE), run_time=t.fill(0.3))
            self.say(t, "the indentation is the structure", fraction=0.3)
            t.hold()

        with self.beat("match_ending") as t:
            self.play(*code.light(4), run_time=t.fill(0.45))
            t.hold()

        with self.beat("three_levels") as t:
            self.say(t, "three levels is as deep as the exam asks for",
                     fraction=0.45)
            t.hold()

        with self.beat("avoid") as t:
            self.say(t, "deeper is rarely clearer", fraction=0.4)
            t.hold()

        with self.beat("clear_easier") as t:
            self.say(t, "and a clear algorithm is easier to trace",
                     fraction=0.4, color=SAGE)
            t.hold()

    # ------------------------------------- 10. procedures and functions

    def modules(self):
        function = ModuleBox("Square", ["Number"],
                             returns="Number * Number")
        procedure = ModuleBox("DisplayResult", ["Name", "Mark"])

        with self.beat("modules_open") as t:
            self.section(t, "Procedures and functions", MODULES)
            # Line the two boxes up on the boxes, not on the groups: the
            # function's group is wider by its return arrow, and
            # centring the groups puts the boxes out of line.
            function.all.shift([-function.box.get_center()[0], 0.85, 0])
            procedure.all.shift([-procedure.box.get_center()[0], -1.25, 0])
            self.function, self.procedure = function, procedure
            t.hold()

        with self.beat("procedure_is") as t:
            self.play(Create(procedure.box), FadeIn(procedure.label),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("no_return") as t:
            self.play(FadeIn(procedure.params), Create(procedure.into),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("function_is") as t:
            self.play(Create(function.box), FadeIn(function.label),
                      FadeIn(function.params), Create(function.into),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("square_fn") as t:
            self.play(Create(function.back), FadeIn(function.returns),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("display_proc") as t:
            self.say(t, "the procedure shows them; it hands nothing back",
                     fraction=0.45)
            t.hold()

        with self.beat("call") as t:
            line = fit(mono('CALL DisplayResult("Aisha", 78)', LABEL_SIZE,
                            CHARCOAL))
            line.move_to([0, -2.3, 0])
            self.band_is_clear(line)
            self.call_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("in_expression") as t:
            self.play(*[m.animate.set_color(SAGE)
                        for m in (function.returns,)],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("assigned") as t:
            line = fit(mono("Answer <- Square(7)", LABEL_SIZE, SAGE))
            line.move_to(self.call_line)
            self.play(Transform(self.call_line, line), run_time=t.fill(0.45))
            t.hold()

    # --------------------------------- 11. parameters, arguments, scope

    def parameters(self):
        code = CodeBlock(PARAM_CODE, size=MARGIN_SIZE)

        with self.beat("params_open") as t:
            self.section(t, "Parameters and arguments", PARAMS)
            self.place(code, self.head, buff=GAP_MD * 1.2)
            self.param_code = code
            self.play(FadeIn(code), run_time=t.fill(0.4))
            t.hold()

        with self.beat("parameter_is") as t:
            self.play(*code.light(0), run_time=t.fill(0.45))
            t.hold()

        with self.beat("argument_is") as t:
            self.play(*code.light(4), run_time=t.fill(0.45))
            t.hold()

        with self.beat("aisha") as t:
            self.say(t, "Aisha and 78 are the arguments", fraction=0.45)
            t.hold()

        bench = None
        with self.beat("local_is") as t:
            self.wipe(t)
            self.title(t, "Where a variable can be seen", fraction=0.14)
            bench = SortBench("Local", "Global")
            bench.next_to(self.head, DOWN, buff=GAP_MD)
            self.scope = bench
            self.play(Write(bench.heads[0]), Write(bench.heads[1]),
                      Create(bench.rules), run_time=t.fill(0.3))
            self.play(FadeIn(bench.item(0, "inside its own module")),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("global_is") as t:
            self.play(FadeIn(bench.item(1, "anywhere in the program")),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("reduce_dependence") as t:
            self.play(FadeIn(bench.item(0, "fewer surprises")),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("easier_maintain") as t:
            self.say(t, "which makes a program easier to change later",
                     fraction=0.45)
            t.hold()

        with self.beat("returns_value") as t:
            self.wipe(t)
            self.title(t, "And a function hands one back", fraction=0.14)
            t.hold()

        with self.beat("used_by") as t:
            line = fit(mono("Answer <- Square(7)", TITLE_SIZE, SAGE))
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

    # ------------------------------------------ 12. style and the library

    def style(self):
        with self.beat("style_open") as t:
            self.section(t, "Writing it so it can be read", STYLE)
            rules, rows = numbered(STYLE_RULES, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.3)
            self.place(rules, self.head, buff=GAP_MD * 1.3)
            self.style_rows = rows
            t.hold()

        for index, name in enumerate(["meaningful", "indentation2",
                                      "use_constants", "comments"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.style_rows[index]),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("avoid_comments") as t:
            self.say(t, "a comment that repeats the line explains nothing",
                     fraction=0.45, color=TERRACOTTA)
            t.hold()

        with self.beat("add_one") as t:
            self.say(t, '"add one to Count" above Count <- Count + 1',
                     fraction=0.45, color=TERRACOTTA)
            t.hold()

        with self.beat("small_modules") as t:
            self.play(FadeIn(self.style_rows[4]), run_time=t.fill(0.45))
            t.hold()

        with self.beat("library") as t:
            self.wipe(t)
            self.title(t, "Four library routines", fraction=0.12)
            table, cells, heads = columns(["", "Gives back"], LIBRARY_ROWS,
                                          size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.4)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.library = cells
            self.play(Create(table.rule), run_time=t.fill(0.2))
            t.hold()

        with self.beat("div_lib") as t:
            self.play(FadeIn(VGroup(*self.library[0])),
                      FadeIn(VGroup(*self.library[1])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("round") as t:
            self.play(FadeIn(VGroup(*self.library[2])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("random") as t:
            self.play(FadeIn(VGroup(*self.library[3])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("random_six") as t:
            self.say(t, "times six, then rounded", fraction=0.45)
            t.hold()

        with self.beat("understand_returns") as t:
            self.say(t, "know what comes back before you use it",
                     fraction=0.45)
            t.hold()

    # --------------------------------------------------------- 13. arrays

    def arrays(self):
        marks = ValueRow([72, 65, 88, 54, 91, 47], width=1.5,
                         size=LABEL_SIZE)

        with self.beat("arrays_open") as t:
            self.section(t, "One name, many values", ARRAYS)
            self.place(marks, self.head, buff=GAP_LG * 0.9)
            numbers = marks.indices()
            self.marks, self.marks_index = marks, numbers
            self.play(Create(marks.boxes), FadeIn(marks.texts),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("index_access") as t:
            self.play(FadeIn(numbers), run_time=t.fill(0.45))
            t.hold()

        with self.beat("mark_array") as t:
            self.say(t, "thirty marks under one name: Mark", fraction=0.45)
            t.hold()

        code = CodeBlock(ARRAY_CODE, size=MARGIN_SIZE)
        with self.beat("loop_input") as t:
            self.wipe(t)
            self.title(t, "A loop fills it", fraction=0.12)
            self.place(code, self.head, buff=GAP_MD * 1.3)
            self.array_code = code
            self.play(FadeIn(code), run_time=t.fill(0.45))
            t.hold()

        with self.beat("zero_or_one") as t:
            self.play(*code.light(0), run_time=t.fill(0.45))
            t.hold()

        with self.beat("dont_assume") as t:
            self.say(t, "never assume: use the range the question gives",
                     fraction=0.45, color=TERRACOTTA)
            t.hold()

        with self.beat("why_arrays") as t:
            self.play(*code.light(2), run_time=t.fill(0.45))
            t.hold()

        with self.beat("thirty_vars") as t:
            self.say(t, "one array beats thirty separate variables",
                     fraction=0.45)
            t.hold()

        with self.beat("loop_every") as t:
            self.say(t, "and one loop reaches every element", fraction=0.45)
            t.hold()

        seats = Grid2D()
        with self.beat("twod_open") as t:
            self.wipe(t)
            self.title(t, "Two indices: row and column", fraction=0.14)
            seats.move_to([0, -0.15, 0])
            self.seats = seats
            self.play(Create(VGroup(*[c for row in seats.cells
                                      for c in row])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("rows_cols") as t:
            self.play(FadeIn(seats.row_numbers),
                      FadeIn(seats.col_numbers), run_time=t.fill(0.45))
            t.hold()

        with self.beat("seating") as t:
            self.play(*seats.light(2, 3), run_time=t.fill(0.45))
            t.hold()

        with self.beat("attendance_table") as t:
            self.play(*seats.settle(2, 3), run_time=t.fill(0.2))
            self.say(t, "or student and day, in an attendance table",
                     fraction=0.3)
            t.hold()

        twod = CodeBlock(TWOD_CODE, size=MARGIN_SIZE)
        with self.beat("nested_loops") as t:
            self.wipe(t)
            self.title(t, "A loop inside a loop", fraction=0.12)
            self.place(twod, self.head, buff=GAP_MD * 1.3)
            self.twod_code = twod
            self.play(FadeIn(twod), run_time=t.fill(0.45))
            t.hold()

        with self.beat("outer") as t:
            self.play(*twod.light(0), run_time=t.fill(0.45))
            t.hold()

        with self.beat("inner") as t:
            self.play(*twod.light(1), run_time=t.fill(0.45))
            t.hold()

        with self.beat("each_position") as t:
            self.play(*twod.light(2), run_time=t.fill(0.45))
            t.hold()

        with self.beat("common_error") as t:
            self.say(t, "one index where two are needed", fraction=0.45,
                     color=TERRACOTTA)
            t.hold()

        with self.beat("check_both") as t:
            self.say(t, "row first, then column, every time", fraction=0.45)
            t.hold()

    # ---------------------------------------------------------- 14. files

    def files(self):
        chain = Chain(["OPEN", "READ\nor WRITE", "CLOSE"], width=3.3,
                      height=1.2)

        with self.beat("files_open") as t:
            self.section(t, "Files outlive the program", FILES)
            self.place(chain, self.head, buff=GAP_LG * 0.9)
            self.chain = chain
            self.play(Create(chain.boxes), FadeIn(chain.labels),
                      Create(chain.arrows), run_time=t.fill(0.45))
            t.hold()

        with self.beat("remain") as t:
            self.say(t, "the data is still there after it stops running",
                     fraction=0.45)
            t.hold()

        with self.beat("open_mode") as t:
            self.play(*chain.light(0), run_time=t.fill(0.45))
            t.hold()

        with self.beat("read_mode") as t:
            self.play(*chain.settle(0), *chain.light(1),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("write_mode") as t:
            self.say(t, "WRITE mode sends data out to the file",
                     fraction=0.45)
            t.hold()

        with self.beat("may_create") as t:
            self.say(t, "which may make a new file, or replace what was "
                        "in it", fraction=0.45)
            t.hold()

        with self.beat("close_it") as t:
            self.play(*chain.settle(1), *chain.light(2),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("closing_helps") as t:
            self.say(t, "closing releases it, and finishes the writing",
                     fraction=0.45)
            t.hold()

        with self.beat("not_read") as t:
            self.play(*chain.settle(2), run_time=t.fill(0.2))
            self.say(t, "never read a file you opened only for writing",
                     fraction=0.3, color=TERRACOTTA)
            t.hold()

        code = CodeBlock(FILE_CODE, size=MARGIN_SIZE)
        with self.beat("every_closed") as t:
            self.wipe(t)
            self.title(t, "Open it, use it, close it", fraction=0.12)
            self.place(code, self.head, buff=GAP_MD * 1.2)
            self.file_code = code
            self.play(FadeIn(code), run_time=t.fill(0.45))
            t.hold()

        with self.beat("names_example") as t:
            self.play(*code.light(0), run_time=t.fill(0.45))
            t.hold()

        with self.beat("results_example") as t:
            self.play(*code.light(5), run_time=t.fill(0.45))
            t.hold()

    # ------------------------------------------- 15. planning a solution

    def planning(self):
        with self.beat("plan_open") as t:
            self.section(t, "Plan before you write", PLAN)
            steps, rows = numbered(PLAN_STEPS, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.3)
            self.place(steps, self.head, buff=GAP_MD * 1.3)
            self.plan_rows = rows
            t.hold()

        for index, name in enumerate(["identify", "choose_types",
                                      "validation", "separate"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.plan_rows[index]),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("use_loops") as t:
            self.say(t, "loops do the repeating work", fraction=0.4)
            t.hold()

        with self.beat("trace_cases") as t:
            self.play(FadeIn(self.plan_rows[4]), run_time=t.fill(0.45))
            t.hold()

        with self.beat("zero_hundred") as t:
            self.say(t, "a normal mark, 0 and 100, and one outside",
                     fraction=0.45)
            t.hold()

        with self.beat("reduces_errors") as t:
            self.say(t, "planning first is cheaper than debugging later",
                     fraction=0.45, color=SAGE)
            t.hold()

    # ---------------------------------------------------------- 16. recap

    def recap(self):
        groups = [
            (["recap_open", "r_variables", "r_constants", "r_types",
              "r_ioa"], 0),
            (["r_selection", "r_for", "r_while", "r_repeat"], 1),
            (["r_modules", "r_params", "r_arrays", "r_files"], 2),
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
                        card = self.lines(*lines, size=BODY_SIZE)
                        self.stack(card, self.head, buff=GAP_MD * 1.1)
                    share = len(lines) * (position + 1) // len(beats)
                    already = len(lines) * position // len(beats)
                    for line in card[already:share]:
                        self.play(FadeIn(line),
                                  run_time=t.fill(
                                      0.5 / max(1, share - already)))
                    t.hold()

        with self.beat("exam_open") as t:
            self.wipe(t)
            self.title(t, "In the exam", fraction=0.1)
            rules, rows = numbered(EXAM_RULES, size=MARGIN_SIZE,
                                   gap=GAP_SM * 1.2)
            self.place(rules, self.head, buff=GAP_MD * 1.2)
            self.exam_rows = rows
            self.play(FadeIn(rows[0]), run_time=t.fill(0.35))
            t.hold()

        for index, name in enumerate(["exam_arrow", "exam_init",
                                      "exam_loop", "exam_index",
                                      "exam_twod"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.exam_rows[index + 1]),
                          run_time=t.fill(0.4))
                t.hold()

        with self.beat("exam_indent") as t:
            self.say(t, "and close everything you opened", fraction=0.4)
            t.hold()

        with self.beat("exam_trace") as t:
            self.wipe(t)
            self.title(t, "Then trace it", fraction=0.1)
            line = prose("A small trace finds the mistake while it is "
                         "still small.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.last_line = line
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

        with self.beat("close") as t:
            line = prose("Write it clearly, follow the logic, check each "
                         "step.", BODY_SIZE, SAGE, 11.4)
            self.place(line, self.last_line, buff=GAP_LG * 0.8)
            self.play(FadeIn(line), run_time=t.fill(0.5))
            t.hold()

    # ------------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def section(self, t, text, index, fraction=0.14):
        """Open one of the sixteen: clear, light the strip, name it."""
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
