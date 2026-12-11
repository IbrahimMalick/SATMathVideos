"""Chapter 10, Boolean Logic: Cambridge O Level 2210.

Fifteen numbered sections and an opening, every reveal anchored to the
narration by build/beats_ch10.py.

The chapter has one instruction -- work one gate at a time -- and the
figures are built so that watching them is doing that. ``Gate`` draws
each symbol in its standard shape, bubble included, because the bubble
is a thing the syllabus asks students to read off a diagram.
``TruthTable`` computes every cell from the gate functions in
components.logic, so a table on screen cannot print a row its own logic
does not produce, and the scene reads patterns back out of it rather
than typing them twice. ``Circuit`` keeps gates, wires and labels in
one group, so the diagram cannot come apart when it is placed.

Everything numeric here is computed: the worked example's X, the eight
rows of the three-input table, the XOR pattern the narration recites.
If a gate definition were wrong, the figures would disagree with each
other rather than agreeing on something false.

One thing on screen does not follow the audio. He closes with his
portal's address; the transcriber heard "academy.thedigitaltheatre.net"
and the uploaded summary repeats that spelling. Neither resolves, and
academy.thedigitaltutor.net does, so the closing card prints that.

Timing: timings/cs.boolean_logic.json
Render: python build/render.py scripts/CH10-boolean.md \\
    audio/CH10-boolean.m4a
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
from components.aws import headline
from components.editorial import columns, fit, numbered, prose
from components.logic import (
    GATE_ORDER,
    Circuit,
    Gate,
    TruthTable,
    apply,
)
from components.os_shape import grid
from components.syllabus_map import TopicStrip
from scenes.base import SATScene

FRAME_SAFE = 12.6
FLOOR = -3.05
BARE_FLOOR = -3.5

PARTS = ["Values and gates", "The six gates", "Truth tables",
         "OR against XOR", "Brackets", "A worked example", "Circuits",
         "Eight rows", "Reading a table", "Sentence to circuit",
         "Circuit to expression", "Table to expression", "The method",
         "Recap", "In the exam"]
(BASICS, SIX, TABLES, ORXOR, BRACKETS, WORKED, CIRCUITS, EIGHT, READING,
 SENTENCE, TOEXPR, FROMTABLE, METHOD, RECAP, EXAM) = range(15)

AGENDA = ["The six gates", "Truth tables", "Expressions", "Circuits"]

# What each gate's frame says underneath it, in his words.
GATE_RULES = {
    "NOT": "reverses its one input",
    "AND": "one only when both inputs are one",
    "OR": "one when at least one input is one",
    "NAND": "the opposite of AND",
    "NOR": "the opposite of OR",
    "XOR": "one when the two inputs are different",
}

SIGNAL_WORDS = [
    ("both, and", "AND"),
    ("at least one", "OR"),
    ("not, is not", "NOT"),
    ("exactly one", "XOR"),
]

PATTERN_ROWS = [
    ("1 only when both inputs are 1", "AND"),
    ("0 only when both inputs are 0", "OR"),
    ("1 when the inputs differ", "XOR"),
    ("the inverse of either", "NAND or NOR"),
]

METHOD_STEPS = [
    "Label every input and the final output.",
    "Copy the expression, brackets and all.",
    "One intermediate column for each gate.",
    "Every input combination, in counting order.",
    "One gate at a time, inputs first.",
    "Check the answer against the definition.",
    "Draw gates in the order the expression gives.",
]

EXAM_RULES = [
    "Never evaluate a circuit in one jump.",
    "List every input combination.",
    "An intermediate column for each gate.",
    "Read the wording: and, or, not, exactly one.",
    "Check the gates are connected in order.",
]

RECAP_CARDS = [
    ("The six gates", [
        "Boolean values are 0 and 1, false and true.",
        "NOT reverses its one input.",
        "AND gives 1 only when both inputs are 1.",
        "OR gives 1 when at least one input is 1.",
        "NAND and NOR invert AND and OR.",
        "XOR gives 1 when the two inputs differ.",
    ]),
    ("Tables, expressions, circuits", [
        "A truth table lists every combination.",
        "Brackets make the order of operations clear.",
        "A circuit follows the expression.",
        "Intermediate columns keep the working honest.",
    ]),
]

SITE = "academy.thedigitaltutor.net"

# The eight-row table is narrow and tall, so its commentary
# sits beside it instead of in the band along the bottom.
COUNTING_ASIDE = [-4.2, 0.4, 0]


def and_of(left, right):
    return lambda row: apply("AND", row[left], row[right])


def or_of(left, right):
    return lambda row: apply("OR", row[left], row[right])


def xor_of(left, right):
    return lambda row: apply("XOR", row[left], row[right])


def not_of(name):
    return lambda row: apply("NOT", row[name])


def gate_of(kind, left, right):
    return lambda row: apply(kind, row[left], row[right])


class BooleanLogic(SATScene):
    scene_id = "cs.boolean_logic"

    def construct(self):
        self.margin = mono("Boolean logic · Chapter 10", MARGIN_SIZE)
        self.margin.to_corner(UP + LEFT, buff=GAP_SM)
        self.add(self.margin)

        self.strip = TopicStrip(len(PARTS), lit=SLATE, side=0.56)
        self.strip.to_edge(DOWN, buff=GAP_SM * 0.5)

        self.keep = [self.margin]
        self.floor = BARE_FLOOR
        self.head = None
        self.note = None

        self.opening()
        self.values_and_gates()
        self.six_gates()
        self.truth_tables()
        self.or_against_xor()
        self.brackets()
        self.worked_example()
        self.circuits()
        self.eight_rows()
        self.reading_a_table()
        self.sentence_to_circuit()
        self.circuit_to_expression()
        self.table_to_expression()
        self.the_method()
        self.recap()
        self.in_the_exam()

    # --------------------------------------------------------- opening

    def opening(self):
        with self.beat("open") as t:
            chapter = serif("Chapter 10", LABEL_SIZE, SLATE)
            title = fit(serif("Boolean Logic", DISPLAY_SIZE, CHARCOAL))
            board = prose("Cambridge O Level Computer Science 2210",
                          LABEL_SIZE, GREY)
            card = VGroup(chapter, title, board).arrange(DOWN, buff=GAP_MD)
            card.move_to(ORIGIN)
            self.play(FadeIn(chapter), run_time=t.fill(0.25))
            self.play(Write(title), run_time=t.fill(0.4))
            self.card = card
            t.hold()

        with self.beat("about") as t:
            self.play(FadeIn(self.board_line()), run_time=t.fill(0.35))
            t.hold()

        with self.beat("youll_learn") as t:
            self.wipe(t)
            self.title(t, "What this chapter covers", fraction=0.12)
            plan, items = grid(AGENDA, columns=2, size=LABEL_SIZE,
                               h_gap=GAP_LG, v_gap=GAP_SM * 2.0)
            self.place(plan, self.head, buff=GAP_LG)
            self.agenda = items
            self.play(FadeIn(items[0]), FadeIn(items[1]),
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("evaluate") as t:
            self.play(FadeIn(self.agenda[2]), FadeIn(self.agenda[3]),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("key_accuracy") as t:
            self.wipe(t)
            self.title(t, "One gate at a time", fraction=0.12,
                       color=TERRACOTTA)
            t.hold()

        with self.beat("dont_guess") as t:
            line = prose("Never guess the final answer in one step.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.guess_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("biggest_mistake") as t:
            line = prose("It is where his students lose marks they had "
                         "earned.", BODY_SIZE, GREY, 11.4)
            self.place(line, self.guess_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.45))
            t.hold()

    def board_line(self):
        return self.card[2]

    # ------------------------------------------- 1. values, gates, bubble

    def values_and_gates(self):
        with self.beat("two_states") as t:
            self.section(t, "A value, a gate, a bubble", BASICS)
            row, items = headline([("0", "false"), ("1", "true")])
            self.place(row, self.head, buff=GAP_LG)
            self.states = items
            self.play(FadeIn(items[0]), run_time=t.fill(0.3))
            t.hold()

        with self.beat("zero_one") as t:
            self.play(FadeIn(self.states[1]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("gate_applies") as t:
            self.wipe(t)
            self.title(t, "A gate takes inputs and gives one output",
                       fraction=0.12)
            gate = Gate("AND", width=2.0, height=1.5, name=False)
            self.place(gate, self.head, buff=GAP_LG * 0.9)
            self.sample = gate
            self.play(Create(gate.outline()), run_time=t.fill(0.45))
            t.hold()

        with self.beat("not_one_input") as t:
            inverter = Gate("NOT", width=2.0, height=1.5, name=False)
            inverter.move_to(self.sample)
            # The outline, not the gate: Create added the outline group
            # to the scene, and fading the gate leaves it behind.
            self.play(FadeOut(self.sample.outline()), run_time=t.fill(0.12))
            self.play(Create(inverter.outline()), run_time=t.fill(0.3))
            self.sample = inverter
            self.say(t, "NOT takes one input", fraction=0.25)
            t.hold()

        with self.beat("others_two") as t:
            self.say(t, "every other gate in the syllabus takes two",
                     fraction=0.4)
            t.hold()

        with self.beat("bubble") as t:
            self.wipe(t)
            self.title(t, "A bubble means inverted", fraction=0.12,
                       color=TERRACOTTA)
            nand = Gate("NAND", width=2.4, height=1.7, name=False)
            self.place(nand, self.head, buff=GAP_LG * 0.9)
            self.nand = nand
            self.play(Create(nand.outline()), run_time=t.fill(0.35))
            self.play(nand.bubble.animate.set_stroke(TERRACOTTA),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("applies_not") as t:
            self.say(t, "the gate applies NOT to its own result",
                     fraction=0.4)
            t.hold()

        with self.beat("nand_is") as t:
            self.say(t, "NAND is an AND gate followed by NOT",
                     fraction=0.4)
            t.hold()

        with self.beat("nor_is") as t:
            nor = Gate("NOR", width=2.4, height=1.7, name=False)
            nor.move_to(self.nand)
            self.play(FadeOut(self.nand.outline()), run_time=t.fill(0.12))
            self.play(Create(nor.outline()), run_time=t.fill(0.3))
            self.say(t, "NOR is an OR gate followed by NOT",
                     fraction=0.25)
            self.nand = nor
            t.hold()

        with self.beat("xor_is") as t:
            # The heading goes with the figure. XOR has no bubble, and
            # a frame headed "a bubble means inverted" over a gate with
            # no bubble on it contradicts itself.
            xor = Gate("XOR", width=2.4, height=1.7, name=False)
            xor.move_to(self.nand)
            head = fit(serif("XOR, the odd one out", TITLE_SIZE, CHARCOAL))
            head.to_edge(UP, buff=GAP_MD * 1.7)
            self.play(FadeOut(self.nand.outline()),
                      Transform(self.head, head), run_time=t.fill(0.2))
            self.play(Create(xor.outline()), run_time=t.fill(0.3))
            self.say(t, "XOR, also written EOR", fraction=0.25)
            self.nand = xor
            t.hold()

        with self.beat("different") as t:
            self.say(t, "one when the two inputs are different",
                     fraction=0.4, color=TERRACOTTA)
            t.hold()

    # ------------------------------------------------- 2. the six gates

    def six_gates(self):
        with self.beat("define_each") as t:
            self.section(t, "The six gates", SIX)
            top = VGroup(*[Gate(kind) for kind in GATE_ORDER[:3]])
            top.arrange(RIGHT, buff=GAP_LG * 0.9)
            bottom = VGroup(*[Gate(kind) for kind in GATE_ORDER[3:]])
            bottom.arrange(RIGHT, buff=GAP_LG * 0.9)
            sheet = VGroup(top, bottom).arrange(DOWN, buff=GAP_MD * 1.2)
            self.place(sheet, self.head, buff=GAP_MD * 1.2)
            self.play(*[Create(gate.outline()) for gate in top],
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(gate.name) for gate in top],
                      *[Create(gate.outline()) for gate in bottom],
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(gate.name) for gate in bottom],
                      run_time=t.fill(0.2))
            t.hold()

        # One gate, its rule and its whole truth table, six times over.
        # The table is computed from the gate function, so the symbol on
        # the left and the column on the right cannot disagree.
        self.gate_frame(["not_reverses"], "NOT",
                        lights=[("not_zero_one", 0), ("not_one_zero", 1)])
        self.gate_frame(["and_gate"], "AND",
                        lights=[("all_conditions", 3)])
        self.gate_frame(["or_gate"], "OR", lights=[("or_both_zero", 0)])
        self.gate_frame(["nand_gate", "nand_opposite"], "NAND",
                        lights=[("nand_zero", 3)])
        self.gate_frame(["nor_gate"], "NOR", lights=[("nor_one", 0)])
        self.gate_frame(["xor_gate"], "XOR",
                        lights=[("exactly_one", (1, 2)),
                                ("same_zero", (0, 3))])

        with self.beat("pause_it") as t:
            self.say(t, "pause here and read it again if you need to",
                     fraction=0.4)
            t.hold()

    def gate_frame(self, open_beats, kind, lights=()):
        """One gate on the left, its truth table on the right."""
        gate = Gate(kind, width=2.2, height=1.6, name=False)
        inputs = ["A"] if kind == "NOT" else ["A", "B"]
        heading = f"NOT A" if kind == "NOT" else f"A {kind} B"
        rule = (not_of("A") if kind == "NOT"
                else gate_of(kind, "A", "B"))
        table = TruthTable(inputs, [(heading, rule)], size=LABEL_SIZE)

        with self.beat(open_beats[0]) as t:
            # Three plays, not five. "Let's go to the NAND gate" lasts
            # 1.82 seconds and the pacing floor is half a second a play,
            # so the gate, its table and its rule all arrive together.
            self.section_head(t, kind)
            pair = VGroup(gate, table).arrange(RIGHT, buff=GAP_LG * 1.4)
            self.place(pair, self.head, buff=GAP_MD * 1.3)
            caption = prose(GATE_RULES[kind], LABEL_SIZE, GREY, 12.0)
            caption.move_to([0, self.floor + 0.35, 0])
            self.band_is_clear(caption)
            self.note = caption
            self.play(Create(gate.outline()), FadeIn(table.head),
                      Create(table.rule),
                      *[FadeIn(row) for row in table.rows],
                      FadeIn(caption), run_time=t.fill(0.45))
            t.hold()

        for name in open_beats[1:]:
            with self.beat(name) as t:
                self.say(t, GATE_RULES[kind], fraction=0.4)
                t.hold()

        for name, rows in lights:
            with self.beat(name) as t:
                wanted = (rows,) if isinstance(rows, int) else rows
                self.play(*table.settle(), run_time=t.fill(0.12))
                self.play(*[a for row in wanted
                            for a in table.light_row(row)],
                          run_time=t.fill(0.3))
                t.hold()

    def light_cells(self, table, row, names, color=TERRACOTTA):
        """Recolour named cells of one row, and nothing else."""
        return [table.cell(row, name).animate.set_color(color)
                for name in names]

    def section_head(self, t, text, fraction=0.12):
        """Swap the heading without re-lighting the strip."""
        self.wipe(t)
        head = fit(serif(text, TITLE_SIZE, CHARCOAL))
        head.to_edge(UP, buff=GAP_MD * 1.7)
        self.play(Write(head), run_time=t.fill(fraction))
        self.head = head
        return head

    # ------------------------------------------------- 3. truth tables

    def truth_tables(self):
        two = TruthTable(["A", "B"], [], size=LABEL_SIZE)
        # Tighter rows than the two-input table: at the usual gap
        # eight rows and a heading need 5.63 units under a title
        # and there are 5.67, which the first line of commentary
        # then has nowhere to go under.
        three = TruthTable(["A", "B", "C"], [], size=LABEL_SIZE,
                           row_gap=GAP_SM * 0.9)

        with self.beat("truth_open") as t:
            self.section(t, "Every combination, in order", TABLES)
            t.hold()

        with self.beat("lists_every") as t:
            self.place(two, self.head, buff=GAP_MD * 1.4)
            self.two_table = two
            self.play(FadeIn(two.head), Create(two.rule),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("four_conditions") as t:
            self.say(t, "two inputs, four rows", fraction=0.4)
            t.hold()

        with self.beat("four_rows") as t:
            for row in two.rows:
                self.play(FadeIn(row), run_time=t.fill(0.14))
            t.hold()

        with self.beat("eight") as t:
            self.drop_note(t)
            # Its own parts, not the group they live in: the head, the
            # rule and the rows went on screen one at a time, and
            # fading the table they belong to leaves every one of them
            # behind, under the eight-row table that follows.
            self.play(FadeOut(two.head), FadeOut(two.rule),
                      *[FadeOut(row) for row in two.rows],
                      run_time=t.fill(0.1))
            self.place(three, self.head, buff=GAP_MD * 1.2)
            self.three_table = three
            self.play(FadeIn(three.head), Create(three.rule),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("counting_order") as t:
            self.say(t, "count up in binary and none can be "
                        "missed", fraction=0.35, at=COUNTING_ASIDE,
                     width=4.8)
            t.hold()

        with self.beat("rows_spoken") as t:
            for row in three.rows[:4]:
                self.play(FadeIn(row), run_time=t.fill(0.16))
            t.hold()

        with self.beat("rows_more") as t:
            for row in three.rows[4:]:
                self.play(FadeIn(row), run_time=t.fill(0.16))
            t.hold()

        with self.beat("common_mistake") as t:
            self.say(t, "skip one row and the whole table is "
                        "wrong", fraction=0.35, color=TERRACOTTA,
                     at=COUNTING_ASIDE, width=4.8)
            t.hold()

        with self.beat("use_order") as t:
            self.say(t, "so count, every time", fraction=0.4,
                     color=SAGE, at=COUNTING_ASIDE, width=4.8)
            t.hold()

    # ---------------------------------------------- 4. OR against XOR

    def or_against_xor(self):
        table = TruthTable(["A", "B"],
                           [("A OR B", or_of("A", "B")),
                            ("A XOR B", xor_of("A", "B"))],
                           size=LABEL_SIZE)

        with self.beat("compare_open") as t:
            self.section(t, "OR against XOR", ORXOR)
            self.place(table, self.head, buff=GAP_MD * 1.5)
            self.compare = table
            self.play(FadeIn(table.head), Create(table.rule),
                      run_time=t.fill(0.25))
            self.play(*[FadeIn(table.cell(row, name))
                        for row in range(4) for name in ("A", "B")],
                      run_time=t.fill(0.25))
            self.play(FadeIn(table.cell(0, "A OR B")),
                      FadeIn(table.cell(0, "A XOR B")),
                      run_time=t.fill(0.2))
            t.hold()

        for name, row in (("zero_one_both", 1), ("one_zero_both", 2)):
            with self.beat(name) as t:
                self.play(FadeIn(table.cell(row, "A OR B")),
                          FadeIn(table.cell(row, "A XOR B")),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("both_one_or") as t:
            self.play(FadeIn(table.cell(3, "A OR B")),
                      run_time=t.fill(0.3))
            self.play(table.cell(3, "A OR B").animate.set_color(SLATE),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("xor_zero") as t:
            self.play(FadeIn(table.cell(3, "A XOR B")),
                      run_time=t.fill(0.3))
            self.play(table.cell(3, "A XOR B").animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("do_you_get") as t:
            self.say(t, "the last row is the whole difference",
                     fraction=0.5)
            t.hold()

        for name, rows in (("repeat_one_zero", (1, 2)),
                           ("repeat_both", (3,)),
                           ("repeat_xor", (3,))):
            with self.beat(name) as t:
                self.play(*table.settle(),
                          table.cell(3, "A OR B").animate.set_color(SLATE),
                          run_time=t.fill(0.15))
                self.play(*[a for row in rows for a in table.light_row(row)],
                          run_time=t.fill(0.3))
                t.hold()

        with self.beat("remember_or") as t:
            self.play(*table.settle(), run_time=t.fill(0.12))
            self.say(t, "OR: one or more inputs are 1", fraction=0.4)
            t.hold()

        with self.beat("remember_xor") as t:
            self.say(t, "XOR: the inputs are different", fraction=0.4)
            t.hold()

        with self.beat("with_two") as t:
            self.say(t, "which with two inputs means exactly one is 1",
                     fraction=0.4, color=SAGE)
            t.hold()

    # ------------------------------------------------- 5. the brackets

    def brackets(self):
        with self.beat("expr_open") as t:
            self.section(t, "Brackets set the order", BRACKETS)
            t.hold()

        with self.beat("brackets_show") as t:
            line = prose("Brackets say what is evaluated first.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_MD * 1.4)
            self.bracket_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("example_expr") as t:
            spoken = prose("A OR B, then AND with C", BODY_SIZE, GREY,
                           11.4)
            self.place(spoken, self.bracket_line, buff=GAP_MD * 1.4)
            self.spoken_form = spoken
            self.play(FadeIn(spoken), run_time=t.fill(0.45))
            t.hold()

        with self.beat("written_with") as t:
            # Faded out and written, not transformed. Transform leaves
            # the old mobject in place wearing the new one's shape, so
            # the pieces of the expression would still be the glyphs of
            # a single line of prose and the next beat could not light
            # the bracketed half on its own.
            written = self.expression([("(A OR B)", CHARCOAL),
                                       ("AND C", CHARCOAL)])
            written.move_to(self.spoken_form)
            self.play(FadeOut(self.spoken_form), run_time=t.fill(0.12))
            self.play(Write(written), run_time=t.fill(0.35))
            self.written = written
            t.hold()

        with self.beat("evaluated_first") as t:
            self.play(self.written[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("another_expr") as t:
            self.wipe(t)
            self.title(t, "And where the NOT goes", fraction=0.12)
            other = self.expression([("NOT", CHARCOAL),
                                     ("(A AND B)", CHARCOAL)])
            self.place(other, self.head, buff=GAP_LG)
            self.other = other
            self.play(Write(other), run_time=t.fill(0.45))
            t.hold()

        with self.beat("inverted") as t:
            self.play(self.other[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.3))
            self.say(t, "the AND result is what gets inverted",
                     fraction=0.3)
            t.hold()

        with self.beat("always_pay") as t:
            self.say(t, "so read the brackets before anything else",
                     fraction=0.4)
            t.hold()

        with self.beat("define_order") as t:
            self.say(t, "they define the order of the whole expression",
                     fraction=0.4, color=SAGE)
            t.hold()

    def expression(self, pieces, size=TITLE_SIZE, gap=GAP_SM * 1.6):
        """An expression as separate pieces, so one can be lit."""
        group = VGroup(*[mono(text, size, color) for text, color in pieces])
        group.arrange(RIGHT, buff=gap)
        return fit(group)

    # ---------------------------------------------- 6. the worked example

    def worked_example(self):
        values = {"A": 0, "B": 1, "C": 0}
        first = apply("OR", values["A"], values["B"])
        second = apply("NOT", values["C"])
        answer = apply("AND", first, second)

        with self.beat("walk_through") as t:
            self.section(t, "Work it through", WORKED)
            t.hold()

        with self.beat("suppose_x") as t:
            line = self.expression([("X =", CHARCOAL), ("(A OR B)", CHARCOAL),
                                    ("AND NOT C", CHARCOAL)])
            self.place(line, self.head, buff=GAP_MD * 1.2)
            self.worked = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("the_expression") as t:
            self.play(self.worked[1].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("now_use") as t:
            self.play(self.worked[1].animate.set_color(CHARCOAL),
                      run_time=t.fill(0.12))
            given = mono(f"A = {values['A']}    B = {values['B']}    "
                         f"C = {values['C']}", LABEL_SIZE, SLATE)
            self.place(given, self.worked, buff=GAP_MD * 1.2)
            self.given = given
            self.play(FadeIn(given), run_time=t.fill(0.4))
            t.hold()

        steps = [f"A OR B  =  {first}",
                 f"NOT C  =  {second}",
                 f"{first} AND {second}  =  {answer}"]
        lines = VGroup(*[mono(step, BODY_SIZE, CHARCOAL) for step in steps])
        lines.arrange(DOWN, buff=GAP_SM * 1.5, aligned_edge=LEFT)
        self.place(lines, self.given, buff=GAP_MD * 1.2)

        for index, name in enumerate(["first_or", "next_not",
                                      "finally_and"]):
            with self.beat(name) as t:
                self.play(Write(lines[index]), run_time=t.fill(0.45))
                t.hold()

        with self.beat("therefore_x") as t:
            # Beside the working, not under it. Under it the answer
            # reaches y -3.00 and the next two beats have no room left
            # for the line of commentary they are.
            result = mono(f"X = {answer}", TITLE_SIZE, SAGE)
            result.move_to([3.6, lines.get_center()[1], 0])
            self.play(Write(result), run_time=t.fill(0.45))
            t.hold()

        with self.beat("not_jump") as t:
            self.say(t, "nothing here was done in one jump",
                     fraction=0.45)
            t.hold()

        with self.beat("each_part") as t:
            self.say(t, "every part was calculated in order",
                     fraction=0.45)
            t.hold()

        with self.beat("lose_marks") as t:
            self.wipe(t)
            self.title(t, "Where the marks go", fraction=0.12,
                       color=TERRACOTTA)
            line = prose("The best students lose marks by rushing to the "
                         "answer.", TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

    # ----------------------------------------------- 7. circuits in order

    def circuits(self):
        circuit = Circuit(column_gap=3.0, rail=-4.2)
        first = circuit.gate("or", "OR", 0, 0.9)
        second = circuit.gate("not", "NOT", 0, -1.5)
        final = circuit.gate("and", "AND", 1, -0.3)
        circuit.feed("A", first, 0)
        circuit.feed("B", first, 1)
        circuit.feed("C", second, 0)
        circuit.connect(first.out, final.inputs[0])
        circuit.connect(second.out, final.inputs[1])
        circuit.sink("X", final.out)
        circuit.fits()

        with self.beat("circuits_open") as t:
            self.section(t, "The same method, on a circuit", CIRCUITS)
            self.place(circuit, self.head, buff=GAP_MD * 1.1)
            self.circuit = circuit
            self.play(*[Create(circuit.gates[key].outline())
                        for key in ("or", "not", "and")],
                      run_time=t.fill(0.3))
            self.play(Create(circuit.wires), FadeIn(circuit.labels),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("start_inputs") as t:
            self.play(circuit.labels.animate.set_color(SLATE),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("first_gate") as t:
            self.play(*first.light(), run_time=t.fill(0.45))
            t.hold()

        with self.beat("treat_output") as t:
            self.play(circuit.wires[3].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("continue_until") as t:
            self.play(*first.settle(),
                      circuit.wires[3].animate.set_color(SLATE),
                      run_time=t.fill(0.15))
            self.play(*final.light(), run_time=t.fill(0.3))
            t.hold()

        with self.beat("intermediate_col") as t:
            self.play(*final.settle(), run_time=t.fill(0.12))
            self.say(t, "name what comes out of each gate", fraction=0.35)
            t.hold()

        with self.beat("name_p") as t:
            tag = circuit.tap(first.out, "P", color=TERRACOTTA)
            self.play(FadeIn(tag), run_time=t.fill(0.45))
            t.hold()

        with self.beat("name_q") as t:
            tag = circuit.tap(second.out, "Q", color=TERRACOTTA,
                              above=False)
            self.play(FadeIn(tag), run_time=t.fill(0.45))
            t.hold()

        with self.beat("final_gate") as t:
            self.play(*final.light(), run_time=t.fill(0.45))
            t.hold()

        with self.beat("easier_check") as t:
            self.play(*final.settle(), run_time=t.fill(0.12))
            self.say(t, "named results are results you can check",
                     fraction=0.4, color=SAGE)
            t.hold()

    # ------------------------------------------ 8. the three-input table

    def eight_rows(self):
        table = TruthTable(
            ["A", "B", "C"],
            [("P", and_of("A", "B")),
             ("Q", not_of("C")),
             ("X", or_of("P", "Q"))],
            size=MARGIN_SIZE, row_gap=GAP_SM * 0.9, col_gap=GAP_MD * 1.1)

        with self.beat("table_open") as t:
            self.section(t, "Three inputs, eight rows", EIGHT)
            t.hold()

        with self.beat("consider_x") as t:
            line = self.expression([("X =", CHARCOAL), ("(A AND B)",
                                                        CHARCOAL),
                                    ("OR NOT C", CHARCOAL)])
            self.place(line, self.head, buff=GAP_LG)
            self.consider = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("eight_rows") as t:
            self.play(FadeOut(self.consider), run_time=t.fill(0.1))
            self.place(table, self.head, buff=GAP_MD * 0.9)
            self.big = table
            self.play(*[FadeIn(table.head[i]) for i in range(3)],
                      Create(table.rule), run_time=t.fill(0.3))
            t.hold()

        with self.beat("columns_abc") as t:
            self.play(*[FadeIn(table.cell(row, name))
                        for row in range(8) for name in ("A", "B", "C")],
                      run_time=t.fill(0.45))
            t.hold()

        for name, column in (("column_p", "P"), ("column_q", "Q"),
                             ("column_x", "X")):
            with self.beat(name) as t:
                self.play(FadeIn(table.head[table.index_of(column)]),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("first_row") as t:
            # Only the cells that are on screen. light_row touches the
            # whole row, and manim adds any mobject an animation names
            # to the scene, so lighting a row would put P, Q and X on
            # screen three beats before he works them out.
            self.play(*self.light_cells(table, 0, ("A", "B", "C")),
                      run_time=t.fill(0.45))
            t.hold()

        for name, column in (("p_zero", "P"), ("q_one", "Q"),
                             ("x_one", "X")):
            with self.beat(name) as t:
                cell = table.cell(0, column)
                cell.set_color(TERRACOTTA)
                self.play(FadeIn(cell), run_time=t.fill(0.45))
                t.hold()

        with self.beat("next_row") as t:
            self.play(*self.light_cells(table, 0, ("A", "B", "C"),
                                        color=CHARCOAL),
                      *self.light_cells(table, 0, ("P", "Q", "X"),
                                        color=CHARCOAL),
                      run_time=t.fill(0.15))
            self.play(*self.light_cells(table, 1, ("A", "B", "C")),
                      run_time=t.fill(0.3))
            t.hold()

        for name, column in (("p_still", "P"), ("q_zero", "Q"),
                             ("x_zero", "X")):
            with self.beat(name) as t:
                cell = table.cell(1, column)
                cell.set_color(TERRACOTTA)
                self.play(FadeIn(cell), run_time=t.fill(0.45))
                t.hold()

        with self.beat("continue_rows") as t:
            self.play(*self.light_cells(table, 1, ("A", "B", "C"),
                                        color=CHARCOAL),
                      *self.light_cells(table, 1, ("P", "Q", "X"),
                                        color=CHARCOAL),
                      run_time=t.fill(0.12))
            rest = [table.cell(row, column) for row in range(2, 8)
                    for column in ("P", "Q", "X")]
            self.play(*[FadeIn(cell) for cell in rest],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("show_exactly") as t:
            self.play(*table.light_column("P", color=SAGE),
                      *table.light_column("Q", color=SAGE),
                      run_time=t.fill(0.45))
            t.hold()

    # ------------------------------------------- 9. reading a table back

    def reading_a_table(self):
        table = TruthTable(["A", "B"],
                           [("AND", and_of("A", "B")),
                            ("OR", or_of("A", "B")),
                            ("XOR", xor_of("A", "B"))],
                           size=LABEL_SIZE)

        with self.beat("identify_open") as t:
            self.section(t, "Reading a table backwards", READING)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.back = table
            self.play(FadeIn(table.head), Create(table.rule),
                      *[FadeIn(row) for row in table.rows],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("xor_pattern") as t:
            self.play(*table.light_column("XOR"), run_time=t.fill(0.3))
            # Said out of the table, not typed beside it.
            self.say(t, f"XOR reads {table.spoken('XOR')}", fraction=0.3)
            t.hold()

        with self.beat("pattern_tells") as t:
            self.say(t, "one whenever the two inputs differ",
                     fraction=0.45)
            t.hold()

        with self.beat("and_final_row") as t:
            self.play(*table.settle(), run_time=t.fill(0.12))
            self.play(*table.light_column("AND"), run_time=t.fill(0.3))
            self.say(t, "AND: a single 1, on the last row", fraction=0.3)
            t.hold()

        with self.beat("or_first_row") as t:
            self.play(*table.settle(), run_time=t.fill(0.12))
            self.play(*table.light_column("OR"), run_time=t.fill(0.3))
            self.say(t, "OR: a single 0, on the first row", fraction=0.3)
            t.hold()

        with self.beat("nand_nor_invert") as t:
            self.play(*table.settle(), run_time=t.fill(0.12))
            self.say(t, "NAND and NOR are those two upside down",
                     fraction=0.4)
            t.hold()

        with self.beat("compare_defs") as t:
            self.say(t, "so compare the pattern against the definition",
                     fraction=0.45, color=SAGE)
            t.hold()

    # -------------------------------------- 10. a sentence into a circuit

    def sentence_to_circuit(self):
        with self.beat("translate_open") as t:
            self.section(t, "From a sentence to a circuit", SENTENCE)
            t.hold()

        with self.beat("alarm") as t:
            line = prose("The alarm sounds when the door is open and the "
                         "system is armed,", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_MD * 1.3)
            self.alarm_line = line
            self.play(Write(line), run_time=t.fill(0.5))
            t.hold()

        with self.beat("or_smoke") as t:
            line = prose("or when smoke is detected.", BODY_SIZE,
                         CHARCOAL, 11.4)
            self.place(line, self.alarm_line, buff=GAP_MD * 0.9)
            self.smoke_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        letters = VGroup(mono("D  = door open", LABEL_SIZE, SLATE),
                         mono("Ar = system armed", LABEL_SIZE, SLATE),
                         mono("S  = smoke detected", LABEL_SIZE, SLATE))
        letters.arrange(DOWN, buff=GAP_SM * 1.2, aligned_edge=LEFT)

        with self.beat("define_d") as t:
            self.place(letters, self.smoke_line, buff=GAP_MD * 1.2)
            self.letters = letters
            self.play(*[FadeIn(line) for line in letters],
                      run_time=t.fill(0.5))
            t.hold()

        with self.beat("first_condition") as t:
            self.play(letters[0].animate.set_color(TERRACOTTA),
                      letters[1].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("d_and_ar") as t:
            self.wipe(t)
            self.title(t, "One condition, then the other", fraction=0.12)
            part = self.expression([("D AND Ar", CHARCOAL)])
            self.place(part, self.head, buff=GAP_LG)
            self.part = part
            self.play(Write(part), run_time=t.fill(0.4))
            t.hold()

        with self.beat("word_or") as t:
            self.say(t, "and “or” joins it to the smoke "
                        "detector", fraction=0.45)
            t.hold()

        with self.beat("full_expression") as t:
            full = self.expression([("D AND Ar OR S", CHARCOAL)])
            full.move_to(self.part)
            self.play(Transform(self.part, full), run_time=t.fill(0.45))
            t.hold()

        with self.beat("using_brackets") as t:
            bracketed = self.expression([("(D AND Ar)", TERRACOTTA),
                                         ("OR S", CHARCOAL)])
            bracketed.move_to(self.part)
            self.play(Transform(self.part, bracketed),
                      run_time=t.fill(0.45))
            t.hold()

        alarm = Circuit(column_gap=3.2, rail=-4.0)
        first = alarm.gate("and", "AND", 0, 0.8)
        second = alarm.gate("or", "OR", 1, 0.0)
        alarm.feed("D", first, 0)
        alarm.feed("Ar", first, 1)
        alarm.connect(first.out, second.inputs[0])
        alarm.feed("S", second, 1)
        alarm.sink("Alarm", second.out)
        alarm.fits()

        with self.beat("draw_circuit") as t:
            self.wipe(t)
            self.title(t, "The circuit follows the expression",
                       fraction=0.12)
            self.place(alarm, self.head, buff=GAP_MD * 1.2)
            self.alarm = alarm
            self.play(Create(first.outline()), run_time=t.fill(0.25))
            self.play(Create(alarm.wires[0]), Create(alarm.wires[1]),
                      FadeIn(alarm.labels[0]), FadeIn(alarm.labels[1]),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("then_or") as t:
            self.play(Create(second.outline()), run_time=t.fill(0.3))
            self.play(Create(alarm.wires[2]), Create(alarm.wires[3]),
                      FadeIn(alarm.labels[2]), run_time=t.fill(0.3))
            t.hold()

        with self.beat("alarm_signal") as t:
            self.play(FadeIn(alarm.labels[3]), run_time=t.fill(0.3))
            self.play(alarm.labels[3].animate.set_color(SAGE),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("same_order") as t:
            self.say(t, "the AND first, exactly as the brackets say",
                     fraction=0.45)
            t.hold()

        with self.beat("watch_words") as t:
            self.wipe(t)
            self.title(t, "Words that name a gate", fraction=0.12)
            # Tight rows: four commentary lines follow while this
            # table is still up, and at the usual row gap the table
            # reaches into the band they are printed in.
            table, cells, heads = columns(["The wording", "The gate"],
                                          SIGNAL_WORDS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.1)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.words = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.4))
            t.hold()

        for index, name in enumerate(["both_and", "at_least", "not_is_not",
                                      "exactly_one_xor"]):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.words[index])),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("forms_one") as t:
            self.say(t, "door and system are one condition together",
                     fraction=0.4)
            t.hold()

        with self.beat("connected_or") as t:
            self.say(t, "and smoke joins them with OR", fraction=0.4)
            t.hold()

        with self.beat("parentheses") as t:
            self.say(t, "the brackets say which happens first",
                     fraction=0.4)
            t.hold()

        with self.beat("dont_rely") as t:
            self.say(t, "never leave the reader to guess the order",
                     fraction=0.4, color=TERRACOTTA)
            t.hold()

    # ------------------------------------- 11. a circuit into an expression

    def circuit_to_expression(self):
        circuit = Circuit(column_gap=3.2, rail=-4.0)
        first = circuit.gate("xor", "XOR", 0, 0.8)
        second = circuit.gate("and", "AND", 1, 0.0)
        circuit.feed("A", first, 0)
        circuit.feed("B", first, 1)
        circuit.connect(first.out, second.inputs[0])
        circuit.feed("C", second, 1)
        circuit.sink("X", second.out)
        circuit.fits()

        with self.beat("convert_open") as t:
            self.section(t, "From a circuit to an expression", TOEXPR)
            self.place(circuit, self.head, buff=GAP_MD * 1.2)
            self.back_circuit = circuit
            self.play(Create(first.outline()), Create(second.outline()),
                      run_time=t.fill(0.3))
            self.play(Create(circuit.wires), FadeIn(circuit.labels),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("name_each") as t:
            self.say(t, "name what leaves each gate", fraction=0.45)
            t.hold()

        with self.beat("a_xor_b") as t:
            self.play(*first.light(), run_time=t.fill(0.25))
            tag = circuit.tap(first.out, "A XOR B", color=TERRACOTTA)
            self.play(FadeIn(tag), run_time=t.fill(0.3))
            t.hold()

        with self.beat("enters_and") as t:
            self.play(*first.settle(), run_time=t.fill(0.12))
            self.play(*second.light(), run_time=t.fill(0.35))
            t.hold()

        with self.beat("full_is") as t:
            self.play(*second.settle(), run_time=t.fill(0.1))
            self.drop_note(t)
            written = self.expression([("X =", CHARCOAL),
                                       ("(A XOR B)", CHARCOAL),
                                       ("AND C", CHARCOAL)])
            self.place(written, circuit, buff=GAP_MD * 0.9)
            self.written_back = written
            self.play(Write(written), run_time=t.fill(0.4))
            t.hold()

        with self.beat("brackets_show_xor") as t:
            self.play(self.written_back[1].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.45))
            t.hold()

        table = TruthTable(
            ["A", "B", "C"],
            [("A XOR B", xor_of("A", "B")),
             ("X", and_of("A XOR B", "C"))],
            size=MARGIN_SIZE, row_gap=GAP_SM * 0.9, col_gap=GAP_MD * 1.1)

        with self.beat("same_circuit_table") as t:
            self.wipe(t)
            self.title(t, "The same circuit, as a table", fraction=0.1)
            self.place(table, self.head, buff=GAP_MD * 0.9)
            self.back_table = table
            self.play(*[FadeIn(table.head[i]) for i in range(4)],
                      Create(table.rule), run_time=t.fill(0.25))
            self.play(*[FadeIn(table.cell(row, name)) for row in range(8)
                        for name in ("A", "B", "C", "A XOR B")],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("then_final") as t:
            self.play(FadeIn(table.head[table.index_of("X")]),
                      *[FadeIn(table.cell(row, "X")) for row in range(8)],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("one_at_a_time") as t:
            self.play(*table.light_column("A XOR B", color=SAGE),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("with_me") as t:
            self.play(*table.settle(), *table.settle_head(),
                      run_time=t.fill(0.15))
            self.say(t, "pause and rewind if that went quickly",
                     fraction=0.35)
            t.hold()

    # --------------------------------------- 12. a table into an expression

    def table_to_expression(self):
        with self.beat("table_to_expr") as t:
            self.section(t, "From a table to an expression", FROMTABLE)
            t.hold()

        with self.beat("rows_output_one") as t:
            line = prose("Start with the rows where the output is 1.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_MD * 1.3)
            self.start_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("may_match") as t:
            self.play(FadeOut(self.start_line), run_time=t.fill(0.1))
            table, cells, heads = columns(["The pattern", "The gate"],
                                          PATTERN_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.8)
            self.place(table, self.head, buff=GAP_MD * 1.4)
            self.patterns = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.4))
            t.hold()

        for index, name in enumerate(["is_and", "is_or", "is_xor",
                                      "is_nand"]):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.patterns[index])),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("several_circuits") as t:
            self.wipe(t)
            self.title(t, "More than one circuit can fit", fraction=0.12)
            t.hold()

        with self.beat("follow_form") as t:
            line = prose("So give the form the question asks for.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.form_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("asks_expression") as t:
            self.say(t, "an expression when it asks for an expression",
                     fraction=0.45)
            t.hold()

        with self.beat("asks_circuit") as t:
            self.say(t, "standard symbols when it asks for a circuit",
                     fraction=0.45, color=SAGE)
            t.hold()

    # ------------------------------------------------------ 13. the method

    def the_method(self):
        with self.beat("method_open") as t:
            self.section(t, "The method, every time", METHOD)
            steps, rows = numbered(METHOD_STEPS, size=MARGIN_SIZE,
                                   gap=GAP_SM * 0.9)
            self.place(steps, self.head, buff=GAP_MD * 1.2)
            self.method_rows = rows
            t.hold()

        for index, name in enumerate(["label_every", "write_expression",
                                      "one_column", "list_combinations",
                                      "calculate_one", "check_final",
                                      "standard_symbols"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.method_rows[index]),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("works_for_all") as t:
            self.say(t, "tables, expressions and circuits, all the same "
                        "way", fraction=0.45, color=SAGE)
            t.hold()

    # ----------------------------------------------------------- 14. recap

    def recap(self):
        groups = [
            (["recap_open", "r_values", "r_not", "r_and", "r_or",
              "r_nand_nor", "r_xor"], 0),
            (["r_tables", "r_expressions", "r_circuits",
              "r_intermediate"], 1),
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
                            self.title(t, heading, fraction=0.14)
                        card = self.lines(*lines, size=BODY_SIZE,
                                          align=LEFT)
                        self.stack(card, self.head, buff=GAP_MD * 1.1)
                    share = len(lines) * (position + 1) // len(beats)
                    already = len(lines) * position // len(beats)
                    for line in card[already:share]:
                        self.play(FadeIn(line),
                                  run_time=t.fill(
                                      0.5 / max(1, share - already)))
                    t.hold()

    # ------------------------------------------------------ 15. the exam

    def in_the_exam(self):
        with self.beat("exam_open") as t:
            self.section(t, "In the exam", EXAM)
            rules, rows = numbered(EXAM_RULES, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.3)
            self.place(rules, self.head, buff=GAP_MD * 1.3)
            self.exam_rows = rows
            t.hold()

        for index, name in enumerate(["no_jump", "list_all", "use_column",
                                      "check_wording", "before_submit"]):
            with self.beat(name) as t:
                self.play(FadeIn(self.exam_rows[index]),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("much_easier") as t:
            self.wipe(t)
            self.title(t, "The same careful method, every time",
                       fraction=0.12, color=SAGE)
            t.hold()

        with self.beat("workbook") as t:
            self.wipe(t)
            self.title(t, "The workbook", fraction=0.1)
            line = prose("O Level Computer Science 2210, all ten chapters.",
                         BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG * 0.9)
            self.book_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("scan_code") as t:
            line = prose("Scan the code inside it.", BODY_SIZE, GREY, 11.4)
            self.place(line, self.book_line, buff=GAP_MD * 1.2)
            self.scan_line = line
            self.play(FadeIn(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("portal") as t:
            line = prose("Practice questions, past papers, and the "
                         "questions likely to come up.", BODY_SIZE,
                         CHARCOAL, 11.4)
            self.place(line, self.scan_line, buff=GAP_MD * 1.2)
            self.portal_line = line
            self.play(FadeIn(line), run_time=t.fill(0.5))
            t.hold()

        with self.beat("guest_paper") as t:
            self.say(t, "a guess paper, in effect", fraction=0.4)
            t.hold()

        with self.beat("whatsapp") as t:
            self.say(t, "and WhatsApp support when you get stuck",
                     fraction=0.4)
            t.hold()

        with self.beat("close") as t:
            self.wipe(t)
            self.title(t, "See you in the forum", fraction=0.1)
            link = fit(mono(SITE, TITLE_SIZE, TERRACOTTA))
            self.place(link, self.head, buff=GAP_LG)
            self.play(Write(link), run_time=t.fill(0.5))
            t.hold()

    # ------------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def section(self, t, text, index, fraction=0.14):
        """Open one of the fifteen: clear, light the strip, name it."""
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
        self.head = self.note = None

    def say(self, t, text, fraction=0.2, color=GREY, size=LABEL_SIZE,
            y=None, at=None, width=12.0, anchor=None, buff=GAP_MD):
        """The running line of commentary, swapped in place.

        ``at`` puts it somewhere other than the band along the bottom.
        An eight-row truth table reaches to y -2.87 and the band starts
        at -2.75, so this chapter's longest figure needs its commentary
        beside it rather than under it.
        """
        line = prose(text, size, color, width)
        if at is not None:
            line.move_to(at)
            self.band_is_clear(line)
        elif anchor is not None:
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
