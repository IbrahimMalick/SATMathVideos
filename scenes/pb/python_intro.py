"""Chapter 3, Introduction to Python Programming.

Punjab Board Class 10 Computer Science, 2027 annual examination.
Seventeen numbered sections, an opening and a recap, every reveal
anchored to the narration by build/beats_pb10.py.

It is Chapter 3 on screen and in the margin, never "Lecture 2". PECTAA's
revised smart syllabus of 20 November 2026 removes Unit 2 whole, so the
course runs Chapter 1, Chapter 3, Chapter 4, and a student who meets a
"Lecture 2" spends the first minute wondering what they missed.

The chapter is "type this, see that" from end to end, so nearly every
frame is a ``RunBox``: the snippet on the left, the output panel beside
it. The panel is drawn empty and filled on the beat where he says the
answer, which leaves the student a moment to answer first. Nothing on
screen prints a result the snippet would not produce -- the outputs here
were run, not typed from memory, and where Python disagrees with the
lecture the screen shows what Python does and the caption says so.

One frame does that. He says ``print(10 / 5)`` gives 2; Python gives
2.0, because a single slash is always float division, and that is
exactly the distinction the next three minutes are about. The frame
prints 2.0 with a grey aside, because a student who types it will see
2.0.

The pairing-scheme numbers on the opening card are the board's, not the
recording's: he says the chapter carries significant coverage, and the
card says what that coverage is -- two MCQs, four of the six short
questions in Q.2, no long question.

Timing: timings/pb.python_intro.json
Render: python build/render.py scripts/PB10-python.md \\
    audio/PB10-python.m4a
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
from components.database import cross, tick
from components.editorial import columns, fit, numbered, prose
from components.os_shape import align_baselines, grid
from components.python import RunBox, ValueBox, prompt
from components.software import CodeBlock
from components.syllabus_map import TopicStrip
from scenes.base import SATScene

FRAME_SAFE = 12.6
FLOOR = -3.05
BARE_FLOOR = -3.5

PARTS = ["What Python is", "Where you write it", "An interpreted language",
         "Syntax and case", "Comments", "Variables", "Naming a variable",
         "Data types", "Output with print()", "Input with input()",
         "Arithmetic operators", "Comparing values",
         "Assignment operators", "Logical operators",
         "Order of operations", "A complete program", "Exam questions"]
(WHATIS, WHERE, INTERPRETED, SYNTAX, COMMENTS, VARIABLES, NAMING, TYPES,
 OUTPUT, INPUT, ARITHMETIC, COMPARING, ASSIGNMENT, LOGICAL, ORDER,
 PROGRAM, EXAM) = range(17)

AGENDA = ["What Python is", "Where you write it",
          "How a program runs", "Syntax and case",
          "Comments", "Variables",
          "Data types", "Input and output",
          "Arithmetic and comparison", "Assignment and logic"]

USES = ["Software development", "Artificial intelligence",
        "Web development", "Machine learning",
        "Data science", "Automation"]

RECAP = ["Python is a high-level, interpreted language.",
         "Syntax is the rules for writing statements.",
         "A variable stores data that can change.",
         "A data type says what kind of data it is.",
         "input() takes data from the user.",
         "print() displays the result.",
         "Operators calculate and compare."]

ORDER_OF_OPERATIONS = ["Brackets", "Exponentiation, **",
                       "Multiply, divide, floor divide, modulus",
                       "Add and subtract"]

PROGRAM_LINES = ['name = input("Enter your name: ")',
                 'marks1 = int(input("Enter first marks: "))',
                 'marks2 = int(input("Enter second marks: "))',
                 "total = marks1 + marks2",
                 'print("Student:", name)',
                 'print("Total Marks:", total)']


class PythonIntro(SATScene):
    scene_id = "pb.python_intro"

    def construct(self):
        self.margin = mono("Python · Chapter 3", MARGIN_SIZE)
        self.margin.to_corner(UP + LEFT, buff=GAP_SM)
        self.add(self.margin)

        self.strip = TopicStrip(len(PARTS), lit=SLATE, side=0.56)
        self.strip.to_edge(DOWN, buff=GAP_SM * 0.5)

        self.keep = [self.margin]
        self.floor = BARE_FLOOR
        self.head = None
        self.note = None

        self.opening()
        self.what_python_is()
        self.where_you_write_it()
        self.an_interpreted_language()
        self.syntax_and_case()
        self.comments()
        self.variables()
        self.naming_a_variable()
        self.data_types()
        self.output_with_print()
        self.input_with_input()
        self.arithmetic_operators()
        self.comparing_values()
        self.assignment_operators()
        self.logical_operators()
        self.order_of_operations()
        self.a_complete_program()
        self.exam_questions()
        self.recap_and_close()

    # --------------------------------------------------------- opening

    def opening(self):
        with self.beat("open") as t:
            chapter = serif("Chapter 3", LABEL_SIZE, SLATE)
            title = fit(serif("Introduction to Python Programming",
                              DISPLAY_SIZE, CHARCOAL))
            board = prose("Punjab Board Class 10 Computer Science",
                          LABEL_SIZE, GREY)
            card = VGroup(chapter, title, board).arrange(DOWN, buff=GAP_MD)
            card.move_to(ORIGIN)
            self.card = card
            self.play(FadeIn(chapter), run_time=t.fill(0.3))
            t.hold()

        with self.beat("chapter") as t:
            self.play(FadeIn(self.card[2]), run_time=t.fill(0.35))
            t.hold()

        with self.beat("title") as t:
            self.play(Write(self.card[1]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("promise") as t:
            self.wipe(t)
            self.title(t, "By the end of this lecture", fraction=0.12)
            line = prose("You will write a basic Python program yourself.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.promise_line = line
            self.play(Write(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("not_copy") as t:
            line = prose("Not copied. You will know what every line does, "
                         "and why.", BODY_SIZE, GREY, 11.4)
            self.place(line, self.promise_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("dont_take_lightly") as t:
            self.wipe(t)
            self.title(t, "Do not take this chapter lightly",
                       fraction=0.14, color=TERRACOTTA)
            t.hold()

        with self.beat("pairing") as t:
            row, items = headline([("2", "MCQs"),
                                   ("4 of 6", "short questions"),
                                   ("0", "long questions")])
            self.place(row, self.head, buff=GAP_LG)
            self.pairing = items
            self.play(FadeIn(items[0]), FadeIn(items[1]),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("clear_today") as t:
            self.play(FadeIn(self.pairing[2]), run_time=t.fill(0.3))
            self.say(t, "the board's current pairing scheme for Chapter 3",
                     fraction=0.3)
            t.hold()

        with self.beat("agenda_open") as t:
            self.wipe(t)
            self.title(t, "What this chapter covers", fraction=0.1)
            plan, items = grid(AGENDA, columns=2, size=LABEL_SIZE,
                               h_gap=GAP_LG * 0.8, v_gap=GAP_SM * 1.6)
            self.place(plan, self.head, buff=GAP_MD * 1.3)
            self.agenda = items
            self.play(FadeIn(items[0]), FadeIn(items[1]),
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("not_a_snake") as t:
            self.say(t, "a programming language, not the snake",
                     fraction=0.4)
            t.hold()

        with self.beat("agenda_syntax") as t:
            self.play(FadeIn(self.agenda[2]), FadeIn(self.agenda[3]),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("agenda_comments") as t:
            self.play(FadeIn(self.agenda[4]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("agenda_variables") as t:
            self.play(FadeIn(self.agenda[5]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("agenda_types") as t:
            self.play(FadeIn(self.agenda[6]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("agenda_operators") as t:
            self.play(FadeIn(self.agenda[7]), FadeIn(self.agenda[8]),
                      FadeIn(self.agenda[9]), run_time=t.fill(0.35))
            t.hold()

        with self.beat("mcq_and_short") as t:
            self.say(t, "all of it is MCQ and short-answer material",
                     fraction=0.3)
            t.hold()

        with self.beat("lets_start") as t:
            self.say(t, "so let's start", fraction=0.4)
            t.hold()

    # ------------------------------------------- 1. what Python is

    def what_python_is(self):
        with self.beat("what_is") as t:
            self.section(t, "What Python is", WHATIS)
            t.hold()

        with self.beat("high_level") as t:
            line = fit(serif("a high-level programming language",
                             TITLE_SIZE, CHARCOAL))
            self.show(t, line, how=Write, fraction=0.4)
            t.hold()

        with self.beat("not_advanced") as t:
            self.say(t, "high-level does not mean it is only for advanced "
                        "programmers", fraction=0.3)
            t.hold()

        with self.beat("easy_to_read") as t:
            self.say(t, "it means the code reads close to English",
                     fraction=0.35)
            t.hold()

        with self.beat("print_hello") as t:
            box = RunBox(['print("Hello")'], ["Hello"])
            self.hello = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.4)
            t.hold()

        with self.beat("you_can_guess") as t:
            self.play(Create(self.hello.frame()), run_time=t.fill(0.3))
            self.say(t, "you can guess what it says before you run it",
                     fraction=0.3)
            t.hold()

        with self.beat("on_the_screen") as t:
            self.play(FadeIn(self.hello.output(0)), run_time=t.fill(0.4))
            t.hold()

        with self.beat("the_strength") as t:
            self.say(t, "that readability is Python's strength",
                     fraction=0.4)
            t.hold()

        with self.beat("three_words") as t:
            row, _ = headline([("readable", ""), ("simple", ""),
                               ("powerful", "")], size=TITLE_SIZE)
            self.show(t, row, fraction=0.4)
            t.hold()

        with self.beat("used_in") as t:
            uses, items = grid(USES, columns=2, size=LABEL_SIZE,
                               h_gap=GAP_LG, v_gap=GAP_SM * 1.6)
            self.show(t, uses, fraction=0.35)
            self.uses = items
            t.hold()

        with self.beat("this_class") as t:
            self.play(*[item.animate.set_color(SLATE)
                        for item in (self.uses[1], self.uses[4])],
                      run_time=t.fill(0.3))
            self.say(t, "two of them are on your own Class 10 course",
                     fraction=0.3)
            t.hold()

        with self.beat("foundation") as t:
            line = prose("Python is the foundation of the chapters ahead.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.show(t, line, how=Write, fraction=0.45)
            t.hold()

    # ---------------------------------------- 2. where you write it

    def where_you_write_it(self):
        with self.beat("env_open") as t:
            self.section(t, "Where you write it", WHERE)
            t.hold()

        with self.beat("write_somewhere") as t:
            self.say(t, "the code has to be typed somewhere",
                     fraction=0.35)
            t.hold()

        with self.beat("not_a_notebook") as t:
            self.say(t, "and a notebook is not that somewhere",
                     fraction=0.4)
            t.hold()

        with self.beat("different_envs") as t:
            row, items = headline([("IDLE", "comes with Python"),
                                   ("VS Code", "a code editor")],
                                  size=TITLE_SIZE)
            self.show(t, row, fraction=0.35)
            self.tools = items
            t.hold()

        with self.beat("textbook") as t:
            self.say(t, "your textbook uses the first one",
                     fraction=0.35)
            t.hold()

        with self.beat("idle") as t:
            block = VGroup(
                mono("IDLE", DISPLAY_SIZE, SLATE),
                prose("Integrated Development and Learning Environment",
                      LABEL_SIZE, GREY)).arrange(DOWN, buff=GAP_MD)
            self.show(t, block, how=Write, fraction=0.45)
            t.hold()

        with self.beat("after_install") as t:
            self.say(t, "install Python and IDLE is already there",
                     fraction=0.35)
            t.hold()

        with self.beat("print_pakistan") as t:
            box = RunBox(['print("Pakistan")'], ["Pakistan"])
            self.pakistan = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.35)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("see_it_run") as t:
            self.play(FadeIn(self.pakistan.output(0)),
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("vs_code") as t:
            self.say(t, "or type the same line in VS Code",
                     fraction=0.35)
            t.hold()

        with self.beat("for_the_exam") as t:
            line = prose("In the exam the idea matters, not the name of "
                         "the tool.", TITLE_SIZE, CHARCOAL, 11.4)
            self.show(t, line, how=Write, fraction=0.4)
            t.hold()

        with self.beat("write_and_run") as t:
            self.say(t, "a programming environment lets you write code "
                        "and run it", fraction=0.35)
            t.hold()

    # ------------------------------------ 3. an interpreted language

    def an_interpreted_language(self):
        with self.beat("interpreted_open") as t:
            self.section(t, "An interpreted language", INTERPRETED)
            t.hold()

        with self.beat("generally") as t:
            line = fit(serif("Python is an interpreted language",
                             TITLE_SIZE, CHARCOAL))
            self.show(t, line, how=Write, fraction=0.4)
            t.hold()

        with self.beat("executes") as t:
            self.say(t, "the interpreter executes your instructions",
                     fraction=0.35)
            t.hold()

        with self.beat("compiler") as t:
            table, rows, heads = columns(
                ["", "Compiler", "Interpreter"],
                [["Translates", "the whole program", "one instruction"],
                 ["Then", "runs the translated file", "runs as it reads"]],
                size=LABEL_SIZE)
            self.compare = (table, rows, heads)
            self.show(t, table, fraction=0.3, parts=[
                VGroup(*heads), table.rule, VGroup(*rows[0])])
            t.hold()

        with self.beat("interprets") as t:
            table, rows, _ = self.compare
            self.play(FadeIn(VGroup(*rows[1])), run_time=t.fill(0.3))
            self.play(rows[0][2].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("exam_asks") as t:
            self.say(t, "a short question, almost every year",
                     fraction=0.35)
            t.hold()

        with self.beat("interpreter_def") as t:
            line = prose("An interpreter is software that translates and "
                         "executes program instructions during program "
                         "execution.", BODY_SIZE, CHARCOAL, 11.6)
            self.show(t, line, how=Write, fraction=0.5)
            t.hold()

    # ------------------------------------------- 4. syntax and case

    def syntax_and_case(self):
        with self.beat("syntax_open") as t:
            self.section(t, "Syntax and case", SYNTAX)
            t.hold()

        with self.beat("grammar") as t:
            line = fit(serif("syntax is the grammar of a language",
                             TITLE_SIZE, CHARCOAL))
            self.show(t, line, how=Write, fraction=0.4)
            t.hold()

        with self.beat("english_right") as t:
            right = prose("I am a student.", TITLE_SIZE, CHARCOAL)
            wrong = prose("Student am I.", TITLE_SIZE, GREY)
            pair = VGroup(right, wrong).arrange(DOWN, buff=GAP_MD * 1.4,
                                                aligned_edge=LEFT)
            self.grammar = (right, wrong)
            self.show(t, pair, fraction=0.3, parts=[right])
            mark = tick()
            mark.next_to(right, RIGHT, buff=GAP_MD)
            self.play(FadeIn(mark), run_time=t.fill(0.2))
            t.hold()

        with self.beat("english_wrong") as t:
            wrong = self.grammar[1]
            mark = cross()
            mark.next_to(wrong, RIGHT, buff=GAP_MD)
            self.play(FadeIn(wrong), FadeIn(mark), run_time=t.fill(0.35))
            t.hold()

        with self.beat("rules_too") as t:
            self.say(t, "a programming language has rules in the same way",
                     fraction=0.35)
            t.hold()

        with self.beat("print_correct") as t:
            box = RunBox(['print("Hello")'], ["Hello"])
            self.good_print = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), FadeIn(box.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("bracket_missing") as t:
            box = RunBox(['print("Hello"'], ["SyntaxError"],
                         out_color=TERRACOTTA)
            self.bad_print = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("syntax_error") as t:
            self.play(FadeIn(self.bad_print.output(0)),
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("syntax_def") as t:
            line = prose("Syntax is the set of rules that defines how "
                         "statements are written correctly in a "
                         "programming language.", BODY_SIZE, CHARCOAL,
                         11.6)
            self.show(t, line, how=Write, fraction=0.45)
            t.hold()

        with self.beat("case_open") as t:
            self.reframe(t, "Python is case sensitive")
            t.hold()

        with self.beat("name_and_name") as t:
            block = CodeBlock(['name = "Ali"', 'Name = "Ahmed"'],
                              size=LABEL_SIZE)
            self.case = block
            self.show(t, block, how=lambda m: Write(m.lines),
                      fraction=0.4)
            t.hold()

        with self.beat("they_differ") as t:
            self.play(*self.case.light_all(TERRACOTTA),
                      run_time=t.fill(0.25))
            self.say(t, "two different variables", fraction=0.3)
            t.hold()

        with self.beat("print_capital") as t:
            block = CodeBlock(['print("Hello")', 'Print("Hello")'],
                              size=LABEL_SIZE)
            self.show(t, block, how=lambda m: Write(m.lines), fraction=0.3)
            self.play(block.lines[0].animate.set_color(SAGE),
                      block.lines[1].animate.set_color(GREY),
                      run_time=t.fill(0.25))
            self.say(t, "print works, Print does not", fraction=0.25)
            t.hold()

    # ----------------------------------------------- 5. comments

    def comments(self):
        with self.beat("comment_open") as t:
            self.section(t, "Comments", COMMENTS)
            t.hold()

        with self.beat("hash_sign") as t:
            box = RunBox(["# This program displays a message",
                          'print("Hello")'], ["Hello"])
            self.comment_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.35)
            t.hold()

        with self.beat("comment_example") as t:
            self.play(self.comment_box.lines[0].animate.set_color(GREY),
                      run_time=t.fill(0.25))
            self.play(Create(self.comment_box.frame()),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("a_note") as t:
            self.say(t, "a note for whoever reads the code next",
                     fraction=0.3)
            t.hold()

        with self.beat("not_executed") as t:
            self.play(FadeIn(self.comment_box.output(0)),
                      run_time=t.fill(0.3))
            self.say(t, "the comment line is not executed", fraction=0.3)
            t.hold()

        with self.beat("why_comment") as t:
            self.say(t, "so why write them", fraction=0.4)
            t.hold()

        with self.beat("easier") as t:
            block, _ = grid(["easier to understand", "easier to maintain",
                             "easier to document"], columns=1,
                            size=LABEL_SIZE, v_gap=GAP_SM * 1.8)
            self.show(t, block, fraction=0.4)
            t.hold()

        with self.beat("comment_def") as t:
            line = prose("A comment is explanatory text in a program that "
                         "is ignored by the interpreter during execution.",
                         BODY_SIZE, CHARCOAL, 11.6)
            self.show(t, line, how=Write, fraction=0.45)
            t.hold()

    # ----------------------------------------------- 6. variables

    def variables(self):
        with self.beat("var_open") as t:
            self.section(t, "Variables", VARIABLES)
            t.hold()

        with self.beat("fundamental") as t:
            self.say(t, "the most fundamental idea in programming",
                     fraction=0.4)
            t.hold()

        with self.beat("a_box") as t:
            box = ValueBox("marks", 85)
            self.marks_box = box
            self.show(t, box, fraction=0.3,
                      parts=[box.box])
            t.hold()

        with self.beat("a_label") as t:
            self.play(Write(self.marks_box.name), run_time=t.fill(0.4))
            t.hold()

        with self.beat("storage_location") as t:
            self.play(FadeIn(self.marks_box.value), run_time=t.fill(0.3))
            self.say(t, "a named storage location", fraction=0.3)
            t.hold()

        with self.beat("marks_85") as t:
            box = RunBox(["marks = 85", "print(marks)", "",
                          "marks = 95", "print(marks)"], ["85", "95"])
            self.marks_run = box
            self.show(t, box, fraction=0.3,
                      parts=[box.lines[0]])
            t.hold()

        with self.beat("associated") as t:
            self.play(self.marks_run.lines[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("print_marks") as t:
            self.play(Write(self.marks_run.lines[1]),
                      run_time=t.fill(0.3))
            self.play(Create(self.marks_run.frame()),
                      FadeIn(self.marks_run.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("can_change") as t:
            # Only the line that is on screen. ``settle()`` animates
            # every line in the block, and animating a line that has not
            # been written yet is how it gets added -- the last two
            # lines would appear three beats early.
            self.play(self.marks_run.lines[0].animate.set_color(CHARCOAL),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("look_at_the_name") as t:
            self.say(t, "the name stays, the value need not",
                     fraction=0.4)
            t.hold()

        with self.beat("marks_95") as t:
            self.play(Write(self.marks_run.lines[3]),
                      Write(self.marks_run.lines[4]),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("both_outputs") as t:
            self.play(FadeIn(self.marks_run.output(1)),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("value_changed") as t:
            self.play(self.marks_run.lines[3].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.3))
            self.say(t, "one name, two values, in that order",
                     fraction=0.3)
            t.hold()

    # ------------------------------------- 7. naming a variable

    def naming_a_variable(self):
        with self.beat("naming_open") as t:
            self.section(t, "Naming a variable", NAMING)
            t.hold()

        with self.beat("good_age") as t:
            block = CodeBlock(["age = 15", "marks = 19",
                               'student_name = "Ali"',
                               "total_marks = 450"], size=LABEL_SIZE)
            self.good_names = block
            self.show(t, block, fraction=0.3, parts=[block.lines[0]])
            t.hold()

        with self.beat("good_student") as t:
            self.play(Write(self.good_names.lines[1]),
                      Write(self.good_names.lines[2]),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("good_total") as t:
            self.play(Write(self.good_names.lines[3]),
                      run_time=t.fill(0.35))
            mark = tick()
            mark.next_to(self.good_names, RIGHT, buff=GAP_MD * 1.2)
            self.play(FadeIn(mark), run_time=t.fill(0.2))
            t.hold()

        with self.beat("bad_digit") as t:
            block = CodeBlock(["2marks = 90"], size=LABEL_SIZE)
            self.show(t, block, how=lambda m: Write(m.lines), fraction=0.4)
            self.bad_names = block
            t.hold()

        with self.beat("no_digits") as t:
            self.play(self.bad_names.lines[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.25))
            self.say(t, "a name may not start with a digit", fraction=0.3)
            t.hold()

        with self.beat("space_problem") as t:
            block = CodeBlock(['student name = "Ali"'], size=LABEL_SIZE)
            self.show(t, block, how=lambda m: Write(m.lines), fraction=0.35)
            self.play(block.lines[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("use_underscore") as t:
            block = CodeBlock(['student_name = "Ali"'], size=LABEL_SIZE)
            self.show(t, block, how=lambda m: Write(m.lines), fraction=0.35)
            self.play(block.lines[0].animate.set_color(SAGE),
                      run_time=t.fill(0.2))
            self.say(t, "an underscore instead of the space",
                     fraction=0.25)
            t.hold()

        with self.beat("meaningful") as t:
            self.reframe(t, "Use a name that means something")
            t.hold()

        with self.beat("x_450") as t:
            block = CodeBlock(["x = 450", "total_marks = 450"],
                              size=LABEL_SIZE)
            self.meaningful = block
            self.show(t, block, fraction=0.35, parts=[block.lines[0]])
            t.hold()

        with self.beat("meaning_unclear") as t:
            self.play(self.meaningful.lines[0].animate.set_color(GREY),
                      run_time=t.fill(0.3))
            self.say(t, "valid, but it tells you nothing", fraction=0.3)
            t.hold()

        with self.beat("total_marks_450") as t:
            self.play(Write(self.meaningful.lines[1]),
                      run_time=t.fill(0.35))
            self.play(self.meaningful.lines[1].animate.set_color(SAGE),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("read_it_later") as t:
            self.say(t, "you are the one who reads it next month",
                     fraction=0.35)
            t.hold()

    # ---------------------------------------------- 8. data types

    def data_types(self):
        with self.beat("types_open") as t:
            self.section(t, "Data types", TYPES)
            t.hold()

        with self.beat("four_basic") as t:
            table, rows, heads = columns(
                ["Type", "Holds", "Example"],
                [["int", "whole numbers", "15"],
                 ["float", "decimal numbers", "3.14"],
                 ["str", "text inside quotes", '"Ali"'],
                 ["bool", "True or False", "True"]], size=LABEL_SIZE)
            self.types = (table, rows)
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            t.hold()

        for name, index in (("integer", 0), ("float_open", 1),
                            ("string_open", 2), ("boolean_open", 3)):
            with self.beat(name) as t:
                _, rows = self.types
                self.play(FadeIn(VGroup(*rows[index])),
                          run_time=t.fill(0.4))
                t.hold()

            if index == 0:
                with self.beat("int_age") as t:
                    self.say(t, "age = 15, and 15 is an integer",
                             fraction=0.35)
                    t.hold()
                with self.beat("int_more") as t:
                    self.say(t, "10, 200, minus 5, zero", fraction=0.35)
                    t.hold()
            elif index == 1:
                with self.beat("decimals") as t:
                    self.say(t, "anything with a decimal point",
                             fraction=0.35)
                    t.hold()
                with self.beat("temperature") as t:
                    self.say(t, "a temperature of 36.5, say", fraction=0.35)
                    t.hold()
                with self.beat("float_example") as t:
                    self.say(t, "3.14, or 0.25", fraction=0.35)
                    t.hold()
            elif index == 2:
                with self.beat("string_is_text") as t:
                    self.say(t, "a string is text", fraction=0.4)
                    t.hold()
                with self.beat("in_quotes") as t:
                    self.say(t, "and text goes inside quotes",
                             fraction=0.35)
                    t.hold()
                with self.beat("city_name") as t:
                    self.say(t, "a name, a city, a subject",
                             fraction=0.35)
                    t.hold()
            else:
                with self.beat("true_false") as t:
                    self.say(t, "two values only", fraction=0.4)
                    t.hold()
                with self.beat("passed_true") as t:
                    block = CodeBlock(["passed = True"], size=LABEL_SIZE)
                    self.show(t, block, how=lambda m: Write(m.lines),
                              fraction=0.4)
                    t.hold()

        with self.beat("quiz_open") as t:
            table, rows, heads = columns(
                ["Statement", "Type"],
                [["age = 15", "int"],
                 ["price = 99.5", "float"],
                 ['name = "Aisha"', "str"],
                 ["student = True", "bool"]], size=LABEL_SIZE)
            self.quiz = rows
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            t.hold()

        for name, index in (("quiz_age", 0), ("quiz_price", 1),
                            ("quiz_name", 2), ("quiz_boolean", 3)):
            with self.beat(name) as t:
                row = self.quiz[index]
                # The float aside belongs to the float row only. Left
                # standing it reads as a caption on the string and
                # boolean rows underneath it.
                self.drop_note(t)
                # Coloured before it is faded in, not with it: an
                # ``.animate`` and a ``FadeIn`` of the same mobject in
                # one play fight over its opacity.
                row[1].set_color(SAGE)
                self.play(FadeIn(row[0]), run_time=t.fill(0.3))
                self.play(FadeIn(row[1]), run_time=t.fill(0.25))
                t.hold()
            if name == "quiz_price":
                with self.beat("quiz_float") as t:
                    self.say(t, "a decimal point makes it a float",
                             fraction=0.4)
                    t.hold()

    # ---------------------------------------- 9. output with print()

    def output_with_print(self):
        with self.beat("print_open") as t:
            self.section(t, "Output with print()", OUTPUT)
            t.hold()

        with self.beat("display_it") as t:
            box = RunBox(['print("Hello")'], ["Hello"])
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), FadeIn(box.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("print_hello_again") as t:
            self.say(t, "text in quotes prints as it stands",
                     fraction=0.35)
            t.hold()

        with self.beat("print_a_variable") as t:
            box = RunBox(['name = "Ali"', "print(name)"], ["Ali"])
            self.print_var = box
            self.show(t, box, fraction=0.3, parts=[box.lines[0]])
            self.play(Write(box.lines[1]), Create(box.frame()),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("name_prints_ali") as t:
            self.play(FadeIn(self.print_var.output(0)),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("multiple_things") as t:
            self.say(t, "print can take more than one thing",
                     fraction=0.4)
            t.hold()

        with self.beat("name_and_age") as t:
            box = RunBox(['name = "Ali"', "age = 15",
                          "print(name, age)"], ["Ali 15"])
            self.print_two = box
            self.show(t, box, fraction=0.3,
                      parts=[box.lines[0], box.lines[1]])
            t.hold()

        with self.beat("prints_ali_15") as t:
            self.play(Write(self.print_two.lines[2]),
                      run_time=t.fill(0.3))
            self.play(Create(self.print_two.frame()),
                      FadeIn(self.print_two.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("quotes_matter") as t:
            # The assignment stays in the snippet. The two print lines
            # are the lesson, but a frame that prints Ali without ever
            # setting name is a frame a student cannot type out.
            box = RunBox(['name = "Ali"', 'print("name")', "print(name)"],
                         ["name", "Ali"])
            self.quotes = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("not_the_same") as t:
            self.play(self.quotes.lines[1].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("literally") as t:
            self.play(FadeIn(self.quotes.output(0)), run_time=t.fill(0.2))
            self.say(t, "in quotes, you get the word itself",
                     fraction=0.2)
            t.hold()

        with self.beat("second_prints_value") as t:
            self.play(self.quotes.lines[1].animate.set_color(CHARCOAL),
                      self.quotes.lines[2].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.25))
            self.play(FadeIn(self.quotes.output(1)), run_time=t.fill(0.25))
            self.say(t, "without them, you get what it holds",
                     fraction=0.25)
            t.hold()

    # ---------------------------------------- 10. input with input()

    def input_with_input(self):
        with self.beat("input_open") as t:
            self.section(t, "Input with input()", INPUT)
            t.hold()

        with self.beat("values_inside") as t:
            self.say(t, "so far every value was typed into the program",
                     fraction=0.35)
            t.hold()

        with self.beat("from_the_user") as t:
            self.say(t, "now the user types it instead", fraction=0.4)
            t.hold()

        with self.beat("input_name") as t:
            box = RunBox(['name = input("Enter your name: ")',
                          "print(name)"], ["Ibrahim"])
            self.input_box = box
            self.show(t, box, fraction=0.3, parts=[box.lines[0]])
            t.hold()

        with self.beat("user_types") as t:
            line = prompt("Enter your name: Ibrahim", LABEL_SIZE)
            self.place(line, self.input_box, buff=GAP_MD * 1.2)
            self.typed = line
            self.play(Write(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("now_stored") as t:
            box = ValueBox("name", "Ibrahim")
            self.place(box, self.typed, buff=GAP_MD)
            self.play(FadeOut(self.typed), FadeIn(box),
                      run_time=t.fill(0.35))
            self.stored = box
            t.hold()

        with self.beat("print_gives_it_back") as t:
            self.play(FadeOut(self.stored),
                      Write(self.input_box.lines[1]),
                      run_time=t.fill(0.3))
            self.play(Create(self.input_box.frame()),
                      FadeIn(self.input_box.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("exam_concept") as t:
            self.reframe(t, "input() always hands back a string",
                        color=TERRACOTTA)
            t.hold()

        with self.beat("returns_string") as t:
            self.say(t, "whatever the user types, it arrives as text",
                     fraction=0.35)
            t.hold()

        with self.beat("age_input") as t:
            block = CodeBlock(['age = input("Enter age: ")'],
                              size=LABEL_SIZE)
            self.show(t, block, how=lambda m: Write(m.lines), fraction=0.4)
            t.hold()

        with self.beat("treated_as_text") as t:
            box = ValueBox("age", '"15"')
            self.show(t, box, fraction=0.4)
            self.say(t, "the quotes are the whole problem", fraction=0.3)
            t.hold()

        with self.beat("need_conversion") as t:
            self.say(t, "for arithmetic you have to convert it",
                     fraction=0.4)
            t.hold()

        with self.beat("int_input") as t:
            box = RunBox(['age = int(input("Enter age: "))',
                          "print(age + 1)"], ["16"])
            self.int_box = box
            self.show(t, box, fraction=0.3, parts=[box.lines[0]])
            self.play(box.lines[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("now_converted") as t:
            self.play(Write(self.int_box.lines[1]),
                      run_time=t.fill(0.3))
            self.play(Create(self.int_box.frame()),
                      FadeIn(self.int_box.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

    # ------------------------------------- 11. arithmetic operators

    def arithmetic_operators(self):
        with self.beat("arith_open") as t:
            self.section(t, "Arithmetic operators", ARITHMETIC)
            t.hold()

        with self.beat("four_ops") as t:
            table, rows, heads = columns(
                ["", "Operator", "Example", "Output"],
                [["Add", "+", "10 + 5", "15"],
                 ["Subtract", "-", "10 - 5", "5"],
                 ["Multiply", "*", "10 * 5", "50"],
                 ["Divide", "/", "10 / 5", "2.0"]], size=LABEL_SIZE)
            self.arith = rows
            # Tight under the heading, because this is the one table
            # that gets a line of commentary under it as well: at the
            # usual gap its last row ends 0.07 units above the band.
            self.show(t, table, fraction=0.3, buff=GAP_SM,
                      parts=[VGroup(*heads), table.rule])
            t.hold()

        for name, index in (("plus", 0), ("minus", 1), ("times", 2)):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.arith[index])),
                          run_time=t.fill(0.45))
                t.hold()

        with self.beat("divide") as t:
            self.play(FadeIn(VGroup(*self.arith[3])),
                      run_time=t.fill(0.3))
            self.play(self.arith[3][3].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            self.say(t, "one slash always gives a decimal, so 2.0",
                     fraction=0.3)
            t.hold()

        with self.beat("often_confused") as t:
            self.reframe(t, "The three that cost marks")
            t.hold()

        with self.beat("floor_open") as t:
            table, rows, heads = columns(
                ["", "Operator", "Example", "Output"],
                [["Floor divide", "//", "10 // 3", "3"],
                 ["Modulus", "%", "10 % 3", "1"],
                 ["Power", "**", "2 ** 3", "8"]], size=LABEL_SIZE)
            self.tricky = rows
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            t.hold()

        with self.beat("floor_example") as t:
            self.play(FadeIn(self.tricky[0][0]),
                      FadeIn(self.tricky[0][1]),
                      FadeIn(self.tricky[0][2]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("floor_answer") as t:
            self.play(FadeIn(self.tricky[0][3]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("normal_division") as t:
            self.say(t, "and the ordinary division", fraction=0.5)
            t.hold()

        with self.beat("three_point_three") as t:
            box = RunBox(["print(10 // 3)", "print(10 / 3)"],
                         ["3", "3.3333333333333335"])
            self.floor_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), FadeIn(box.output(1)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("floor_gives_three") as t:
            self.play(FadeIn(self.floor_box.output(0)),
                      run_time=t.fill(0.3))
            self.play(self.floor_box.lines[0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            self.say(t, "two slashes throw the fraction away",
                     fraction=0.25)
            t.hold()

        with self.beat("model_paper") as t:
            self.say(t, "this one is in the current Punjab board model "
                        "paper", fraction=0.4)
            t.hold()

        with self.beat("modulus_open") as t:
            box = RunBox(["print(10 % 3)"], ["1"])
            self.mod_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("mod_example") as t:
            self.say(t, "ten divided by three, three times", fraction=0.4)
            t.hold()

        with self.beat("remainder_one") as t:
            self.play(FadeIn(self.mod_box.output(0)), run_time=t.fill(0.3))
            self.say(t, "the remainder is what is left over",
                     fraction=0.3)
            t.hold()

        with self.beat("exponent_open") as t:
            box = RunBox(["print(2 ** 3)"], ["8"])
            self.power_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.35)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("two_cubed") as t:
            self.say(t, "two multiplied by itself three times",
                     fraction=0.4)
            t.hold()

        with self.beat("output_eight") as t:
            self.play(FadeIn(self.power_box.output(0)),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("mcq_question") as t:
            self.reframe(t, "An MCQ you will meet")
            t.hold()

        with self.beat("which_operator") as t:
            line = prose("Which operator is used for exponentiation in "
                         "Python?", TITLE_SIZE, CHARCOAL, 11.4)
            self.show(t, line, how=Write, fraction=0.4)
            self.question_line = line
            t.hold()

        with self.beat("answer_stars") as t:
            answer = mono("**", DISPLAY_SIZE, SAGE)
            self.place(answer, self.question_line, buff=GAP_LG)
            self.play(Write(answer), run_time=t.fill(0.4))
            t.hold()

        with self.beat("papers_test_it") as t:
            self.say(t, "past papers test it by name", fraction=0.35)
            t.hold()

    # ---------------------------------------- 12. comparing values

    def comparing_values(self):
        with self.beat("rel_open") as t:
            self.section(t, "Comparing values", COMPARING)
            t.hold()

        with self.beat("compare_two") as t:
            self.say(t, "a relational operator compares two values",
                     fraction=0.4)
            t.hold()

        with self.beat("true_or_false") as t:
            row, _ = headline([("True", ""), ("False", "")],
                              size=TITLE_SIZE)
            self.show(t, row, fraction=0.4)
            self.say(t, "and the answer is one of these two",
                     fraction=0.3)
            t.hold()

        with self.beat("five_gt_three") as t:
            box = RunBox(["print(5 > 3)"], ["True"])
            self.rel_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.35)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("result_true") as t:
            self.play(FadeIn(self.rel_box.output(0)), run_time=t.fill(0.4))
            t.hold()

        with self.beat("six_operators") as t:
            table, rows, heads = columns(
                ["Operator", "Means"],
                [[">", "greater than"],
                 ["<", "less than"],
                 [">=", "greater than or equal to"],
                 ["<=", "less than or equal to"],
                 ["==", "equal to"],
                 ["!=", "not equal to"]], size=LABEL_SIZE,
                row_gap=GAP_SM * 1.15)
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            self.play(*[FadeIn(VGroup(*row)) for row in rows],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("eq_vs_eqeq") as t:
            table, rows, heads = columns(
                ["", "Does", "Example"],
                [["=", "assigns a value", "age = 15"],
                 ["==", "compares two values", "age == 15"]],
                size=LABEL_SIZE)
            self.equals = rows
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            t.hold()

        with self.beat("eq_assigns") as t:
            self.play(FadeIn(VGroup(*self.equals[0])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("eqeq_compares") as t:
            self.play(FadeIn(VGroup(*self.equals[1])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("age_eqeq_15") as t:
            self.play(self.equals[1][0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("it_asks") as t:
            self.say(t, "it does not set the age", fraction=0.4)
            t.hold()

        with self.beat("is_this_person") as t:
            self.say(t, "it asks whether the age is 15", fraction=0.4)
            t.hold()

    # ------------------------------------- 13. assignment operators

    def assignment_operators(self):
        with self.beat("assign_open") as t:
            self.section(t, "Assignment operators", ASSIGNMENT)
            t.hold()

        with self.beat("x_is_five") as t:
            box = RunBox(["x = 5", "x = x + 2", "print(x)"], ["7"])
            self.assign_box = box
            self.show(t, box, fraction=0.35, parts=[box.lines[0]])
            t.hold()

        with self.beat("x_plus_two") as t:
            self.play(Write(self.assign_box.lines[1]),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("x_becomes_seven") as t:
            self.play(Write(self.assign_box.lines[2]),
                      Create(self.assign_box.frame()),
                      run_time=t.fill(0.3))
            self.play(FadeIn(self.assign_box.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("shorten_it") as t:
            box = RunBox(["x = 5", "x += 2", "print(x)"], ["7"])
            self.short_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(box.lines[1].animate.set_color(TERRACOTTA),
                      Create(box.frame()), FadeIn(box.output(0)),
                      run_time=t.fill(0.25))
            t.hold()

        with self.beat("same_idea") as t:
            self.say(t, "the same thing, written shorter", fraction=0.4)
            t.hold()

        with self.beat("other_examples") as t:
            table, rows, heads = columns(
                ["Shorthand", "Means"],
                [["x += 2", "x = x + 2"],
                 ["x -= 2", "x = x - 2"],
                 ["x *= 2", "x = x * 2"],
                 ["x /= 2", "x = x / 2"]], size=LABEL_SIZE)
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            self.play(*[FadeIn(VGroup(*row)) for row in rows],
                      run_time=t.fill(0.35))
            t.hold()

        with self.beat("mcq_plus_equal") as t:
            self.reframe(t, "What does += do?")
            t.hold()

        with self.beat("adds_and_assigns") as t:
            line = prose("It adds the value and assigns the result back "
                         "to the variable.", TITLE_SIZE, SAGE, 11.4)
            self.show(t, line, how=Write, fraction=0.45)
            t.hold()

    # --------------------------------------- 14. logical operators

    def logical_operators(self):
        with self.beat("logic_open") as t:
            self.section(t, "Logical operators", LOGICAL)
            t.hold()

        with self.beat("three_logical") as t:
            table, rows, heads = columns(
                ["Operator", "Gives True when"],
                [["and", "both conditions are true"],
                 ["or", "at least one condition is true"],
                 ["not", "the condition is false"]], size=LABEL_SIZE)
            self.logic = rows
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            self.play(*[FadeIn(VGroup(*row)) for row in rows],
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("and_needs_both") as t:
            self.play(self.logic[0][0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("and_true") as t:
            table, rows, heads = columns(
                ["Expression", "Result"],
                [["5 > 3 and 10 > 2", "True"],
                 ["5 > 3 and 2 > 2", "False"],
                 ["5 > 2 or 2 > 10", "True"]], size=LABEL_SIZE)
            self.worked = rows
            rows[0][1].set_color(SAGE)
            rows[1][1].set_color(GREY)
            rows[2][1].set_color(SAGE)
            self.show(t, table, fraction=0.3,
                      parts=[VGroup(*heads), table.rule])
            self.play(FadeIn(self.worked[0][0]), run_time=t.fill(0.2))
            self.play(FadeIn(self.worked[0][1]), run_time=t.fill(0.2))
            t.hold()

        with self.beat("and_false") as t:
            self.play(FadeIn(self.worked[1][0]), run_time=t.fill(0.45))
            t.hold()

        with self.beat("will_be_false") as t:
            self.play(FadeIn(self.worked[1][1]), run_time=t.fill(0.45))
            t.hold()

        with self.beat("and_rule") as t:
            self.say(t, "and wants both of them", fraction=0.4)
            t.hold()

        with self.beat("or_needs_one") as t:
            self.play(self.logic[0][0].animate.set_color(CHARCOAL),
                      self.logic[1][0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("or_example") as t:
            self.play(FadeIn(self.worked[2][0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("or_true") as t:
            self.play(FadeIn(self.worked[2][1]), run_time=t.fill(0.12))
            self.show(t, self.two_rules(), fraction=0.12)
            t.hold()

    def two_rules(self):
        """and / or with their captions, built on one baseline.

        ``headline`` arranges its columns by their top edges, which is
        right for digits and wrong here: the d in "and" is an ascender
        and the o and r in "or" are not, so the two captions end up a
        tenth of a unit apart and the row reads as crooked.
        """
        words = VGroup(serif("and", TITLE_SIZE, CHARCOAL),
                       serif("or", TITLE_SIZE, CHARCOAL))
        words.arrange(RIGHT, buff=GAP_LG * 2.4, aligned_edge=DOWN)
        labels = ("wants both", "wants one")
        captions = VGroup()
        for word, text in zip(words, labels):
            caption = serif(text, LABEL_SIZE, GREY)
            caption.next_to(words, DOWN, buff=GAP_SM * 0.9)
            caption.move_to([word.get_center()[0],
                             caption.get_center()[1], 0])
            captions.add(caption)
        # next_to lines up ink tops, and "wants both" has ascenders
        # where "wants one" has none, so its baseline ends up lower.
        align_baselines(list(captions), list(labels), LABEL_SIZE)
        return VGroup(words, captions)

    # ------------------------------------- 15. order of operations

    def order_of_operations(self):
        with self.beat("prec_open") as t:
            self.section(t, "Order of operations", ORDER)
            t.hold()

        with self.beat("two_plus_three") as t:
            box = RunBox(["print(2 + 3 * 4)"], ["14"])
            self.prec_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.35)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("not_twenty") as t:
            self.say(t, "twenty is the answer most students give",
                     fraction=0.4)
            t.hold()

        with self.beat("times_first") as t:
            self.say(t, "the multiplication happens first, giving 12",
                     fraction=0.4)
            t.hold()

        with self.beat("then_add") as t:
            self.say(t, "then the two is added", fraction=0.4)
            t.hold()

        with self.beat("fourteen") as t:
            self.play(FadeIn(self.prec_box.output(0)),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("brackets_control") as t:
            self.reframe(t, "Brackets control the order")
            t.hold()

        with self.beat("brackets_first") as t:
            box = RunBox(["print((2 + 3) * 4)"], ["20"])
            self.bracket_box = box
            self.show(t, box, how=lambda m: Write(m.code), fraction=0.3)
            self.play(Create(box.frame()), run_time=t.fill(0.2))
            t.hold()

        with self.beat("now_twenty") as t:
            self.play(FadeIn(self.bracket_box.output(0)),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("high_priority") as t:
            order, rows = numbered(ORDER_OF_OPERATIONS, size=LABEL_SIZE)
            self.order = rows
            self.show(t, order, fraction=0.4)
            t.hold()

        with self.beat("power_higher") as t:
            self.play(self.order[1].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("best_habit") as t:
            self.reframe(t, "A habit worth keeping")
            t.hold()

        with self.beat("use_brackets") as t:
            line = prose("If an expression looks confusing, put the "
                         "brackets in.", TITLE_SIZE, CHARCOAL, 11.4)
            self.habit_line = line
            self.show(t, line, how=Write, fraction=0.4)
            t.hold()

        with self.beat("readable_code") as t:
            line = prose("The code reads better and the mistakes go away.",
                         BODY_SIZE, GREY, 11.4)
            self.place(line, self.habit_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

    # -------------------------------------- 16. a complete program

    def a_complete_program(self):
        with self.beat("program_open") as t:
            self.section(t, "A complete program", PROGRAM)
            t.hold()

        with self.beat("line_name") as t:
            box = RunBox(PROGRAM_LINES, panel=False)
            self.program = box
            self.show(t, box, fraction=0.3, parts=[box.lines[0]])
            t.hold()

        with self.beat("line_marks") as t:
            self.play(Write(self.program.lines[1]),
                      Write(self.program.lines[2]),
                      run_time=t.fill(0.5))
            t.hold()

        with self.beat("line_total") as t:
            self.play(Write(self.program.lines[3]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("line_print") as t:
            self.play(Write(self.program.lines[4]),
                      Write(self.program.lines[5]),
                      run_time=t.fill(0.5))
            t.hold()

        with self.beat("walk_name") as t:
            self.play(*self.program.light(0), run_time=t.fill(0.4))
            t.hold()

        with self.beat("walk_convert") as t:
            self.play(self.program.lines[1].animate.set_color(TERRACOTTA),
                      self.program.lines[2].animate.set_color(TERRACOTTA),
                      self.program.lines[0].animate.set_color(CHARCOAL),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("walk_total") as t:
            self.play(*self.program.light(3), run_time=t.fill(0.4))
            t.hold()

        with self.beat("walk_print") as t:
            self.play(self.program.lines[4].animate.set_color(TERRACOTTA),
                      self.program.lines[5].animate.set_color(TERRACOTTA),
                      self.program.lines[3].animate.set_color(CHARCOAL),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("ipo") as t:
            # What the student sees in the window when they run it:
            # three lines they type, two the program prints back.
            console = CodeBlock(["Enter your name: Ali",
                                 "Enter first marks: 80",
                                 "Enter second marks: 90",
                                 "Student: Ali",
                                 "Total Marks: 170"], size=MARGIN_SIZE,
                                color=GREY)
            console.lines[3].set_color(SAGE)
            console.lines[4].set_color(SAGE)
            self.console = console
            self.show(t, console, fraction=0.45)
            t.hold()

        with self.beat("ipo_input") as t:
            row, _ = headline([("Input", "name, marks"),
                               ("Processing", "the addition"),
                               ("Output", "two print lines")],
                              size=TITLE_SIZE, label_size=MARGIN_SIZE,
                              gap=GAP_MD * 1.6)
            self.show(t, row, fraction=0.35)
            t.hold()

    # -------------------------------------------- 17. exam questions

    def exam_questions(self):
        QA = [
            ("exam_open", "q1_answer", "What is Python?",
             "Python is a high-level, interpreted programming language "
             "with simple and readable syntax."),
            ("q2_syntax", None, "What is syntax?",
             "Syntax is the set of rules that determines how statements "
             "are correctly written in a programming language."),
            ("q3_variable", None, "What is a variable?",
             "A variable is a named storage location, or identifier, used "
             "to store data whose value may change during execution."),
            ("q4_input", "q4_answer", "What does input() return by "
                                      "default?", "A string."),
            ("q5_equals", "q5_answer", "Difference between = and ==?",
             "= assigns a value; == compares two values."),
            ("q6_floor", "q6_answer", "What does print(10 // 3) show?",
             "3"),
            ("q7_modulus", None, "What does print(10 % 3) show?", "1"),
            ("q8_power", "q8_answer",
             "Which operator represents exponentiation?", "**"),
        ]

        for index, (ask, reply, question, answer) in enumerate(QA):
            with self.beat(ask) as t:
                if index == 0:
                    self.section(t, "Exam questions", EXAM)
                self.ask(t, question)
                if reply is None:
                    self.answer(t, answer)
                t.hold()
            if reply is not None:
                with self.beat(reply) as t:
                    self.answer(t, answer)
                    t.hold()

        with self.beat("q9_logic") as t:
            self.ask(t, "What is 5 > 3 and 2 < 1?")
            t.hold()

        with self.beat("q9_first") as t:
            block = CodeBlock(["5 > 3   ->  True", "2 < 1   ->  False"],
                              size=LABEL_SIZE)
            self.steps = block
            self.show(t, block, top=self.question, buff=GAP_MD * 1.3,
                      fraction=0.3, parts=[block.lines[0]])
            self.play(self.steps.lines[0].animate.set_color(SAGE),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("q9_second") as t:
            self.play(Write(self.steps.lines[1]), run_time=t.fill(0.3))
            self.play(self.steps.lines[1].animate.set_color(GREY),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("q9_answer") as t:
            # Under the working, not under the question: the two steps
            # are still on screen and the answer is what they lead to.
            self.answer(t, "False, because and needs both of them.",
                        under=self.steps, buff=GAP_MD * 1.4)
            t.hold()

    # ------------------------------------------------ recap, close

    def recap_and_close(self):
        with self.beat("recap_open") as t:
            self.close_strip(t)
            self.title(t, "Chapter 3, in seven lines", fraction=0.1)
            recap, rows = numbered(RECAP, size=LABEL_SIZE)
            self.place(recap, self.head, buff=GAP_MD * 1.2)
            self.recap = rows
            t.hold()

        for name, index in (("recap_python", 0), ("recap_syntax", 1),
                            ("recap_variable", 2), ("recap_types", 3)):
            with self.beat(name) as t:
                self.play(FadeIn(self.recap[index]), run_time=t.fill(0.5))
                t.hold()

        with self.beat("recap_input") as t:
            self.play(FadeIn(self.recap[4]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("recap_output") as t:
            self.play(FadeIn(self.recap[5]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("recap_operators") as t:
            self.play(FadeIn(self.recap[6]), run_time=t.fill(0.5))
            t.hold()

        with self.beat("must_practise") as t:
            self.wipe(t)
            self.title(t, "Programming is not learned by watching",
                       fraction=0.12, color=TERRACOTTA)
            t.hold()

        with self.beat("run_it_yourself") as t:
            line = prose("Type the code yourself and run it.",
                         TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.practise_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("not_scared") as t:
            line = prose("Python stops being frightening the first time "
                         "it answers you.", BODY_SIZE, GREY, 11.4)
            self.place(line, self.practise_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("instructing") as t:
            self.say(t, "you are already instructing a computer",
                     fraction=0.35, y=BARE_FLOOR + 0.35)
            t.hold()

        with self.beat("next_chapter") as t:
            self.wipe(t)
            chapter = serif("Chapter 4", LABEL_SIZE, SLATE)
            title = fit(serif("Control Structures in Python", TITLE_SIZE,
                              CHARCOAL))
            card = VGroup(chapter, title).arrange(DOWN, buff=GAP_MD)
            card.move_to(ORIGIN)
            self.next_card = card
            self.play(FadeIn(chapter), Write(title), run_time=t.fill(0.4))
            t.hold()

        with self.beat("control_structures") as t:
            line = prose("if, else, for, while", LABEL_SIZE, GREY)
            self.place(line, self.next_card, buff=GAP_LG)
            self.play(FadeIn(line), run_time=t.fill(0.3))
            t.hold()

        with self.beat("homework") as t:
            self.say(t, "Homework first, before the next class.",
                     fraction=0.4, color=SAGE, size=TITLE_SIZE,
                     y=BARE_FLOOR + 0.5)
            t.hold()

    # ------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def section(self, t, text, index, fraction=0.14):
        """Open one of the seventeen: clear, light the strip, name it."""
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

    def close_strip(self, t, fraction=0.05):
        """Take the numbered strip away for the closing frames."""
        self.wipe(t)
        if self.strip in self.mobjects:
            self.play(FadeOut(self.strip), run_time=t.fill(fraction))
        self.keep = [self.margin]
        self.floor = BARE_FLOOR

    def title(self, t, text, fraction=0.1, color=CHARCOAL):
        head = fit(serif(text, TITLE_SIZE, color))
        head.to_edge(UP, buff=GAP_MD * 1.7)
        self.play(Write(head), run_time=t.fill(fraction))
        self.head = head
        return head

    def reframe(self, t, text, fraction=0.3, color=CHARCOAL):
        """A new heading over a cleared body, in one play.

        The chapter changes subject inside a section often enough -- the
        three awkward operators, the case rule, the += question -- that
        doing it as wipe-then-title would spend two plays of a two-second
        beat on housekeeping.
        """
        head = fit(serif(text, TITLE_SIZE, color))
        head.to_edge(UP, buff=GAP_MD * 1.7)
        going = [FadeOut(m) for m in self.mobjects if m not in self.keep]
        self.play(*going, Write(head), run_time=t.fill(fraction))
        self.head = head
        self.note = None
        return head

    def show(self, t, mobject, top=None, buff=GAP_MD, fraction=0.3,
             how=FadeIn, parts=None):
        """Put one figure under the heading, taking the last one away.

        ``parts`` brings in only those pieces of the figure, for the
        tables and snippets that are revealed a row or a line at a time.
        The rest of the figure is placed but not added, so a later beat
        can fade it in where it already sits.

        Everything going out is read off ``self.mobjects`` rather than
        off a group. A table whose header, rule and rows were faded in
        one at a time has those pieces in the scene individually, and
        fading out the group that contains them leaves every one of them
        on screen under the next figure.
        """
        anchor = self.head if top is None else top
        self.place(mobject, anchor, buff=buff)
        keeping = set(self.keep) | {anchor}
        going = [FadeOut(m) for m in self.mobjects
                 if m not in keeping and m is not mobject]
        coming = [how(part) for part in parts] if parts else [how(mobject)]
        self.play(*going, *coming, run_time=t.fill(fraction))
        self.note = None
        self.figure = mobject
        return mobject

    def ask(self, t, text, fraction=0.3):
        """One exam question, replacing the one before it.

        The question takes the heading's place at the top of the frame,
        so the old heading has to go in the same play rather than after
        it: two things at ``to_edge(UP)`` for a frame is two things on
        top of each other.
        """
        question = prose(text, TITLE_SIZE, CHARCOAL, 11.6)
        question.to_edge(UP, buff=GAP_MD * 1.7)
        going = [FadeOut(m) for m in self.mobjects if m not in self.keep]
        self.play(*going, Write(question), run_time=t.fill(fraction))
        self.head = self.question = question
        self.note = None
        return question

    def answer(self, t, text, fraction=0.35, under=None, buff=GAP_LG):
        reply = prose(text, BODY_SIZE, SAGE, 11.6)
        self.place(reply, self.question if under is None else under,
                   buff=buff)
        self.play(FadeIn(reply), run_time=t.fill(fraction))
        return reply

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
            f"Beat '{self._beat_name}': there is no room under this "
            f"content for something {mobject.height:.2f} units tall above "
            f"y={floor}. It would land on the numbered strip.")

    def drop_note(self, t, fraction=0.06):
        """Take the commentary line away when it has stopped being true."""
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
        """The running line of commentary, swapped in place."""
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
