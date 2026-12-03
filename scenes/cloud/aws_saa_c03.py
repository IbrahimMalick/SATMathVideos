"""AWS SAA-C03: what changed in the exam guide, and how to study for it.

Nine numbered sections and an opening, every reveal anchored to the
narration by build/beats_aws01.py.

This is a certification explainer rather than a syllabus chapter, so
most of it is editorial furniture -- a bench, a table, a numbered list,
a chain of weeks -- and three figures carry the parts that a sentence
cannot:

  * ``DomainSplit``  one bar cut four ways by the domain weights. The
                     narration's claim is that two domains are worth
                     more than half the paper, and a bar shows that
                     where four percentages in a row do not.
  * ``VpcDiagram``   a boundary with a public and a private subnet.
                     "Why does this sit in the private subnet" needs a
                     line around something.
  * ``headline``     65, 130, 720: the numbers that decide how the two
                     hours are spent.

One place where the screen and the audio do not say the same thing, on
purpose. At the "resilient" beat he skips Design High-Performing
Architectures and gives its 24% to Resilient, which the guide weights
at 26%. The bar is built from the guide's weights, because the widths
and the printed numbers come from the same list and a figure that
agreed with the slip would be wrong; but only the two percentages he
states correctly are ever printed, so nothing on screen contradicts him
while he is speaking. If he re-records that sentence, the fix is to
reveal the other two shares in the same two beats.

Timing: timings/cloud.aws_saa_c03.json
Render: python build/render.py scripts/AWS01-saa-c03.md \\
    audio/AWS01-saa-c03.m4a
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
from components.aws import DOMAINS, DomainSplit, VpcDiagram, headline
from components.editorial import columns, fit, numbered, prose
from components.os_core import Chain
from components.os_shape import SortBench, chips, grid
from components.syllabus_map import TopicStrip
from scenes.base import SATScene

FRAME_SAFE = 12.6
FLOOR = -3.05
BARE_FLOOR = -3.5

PARTS = ["The guide update", "Short names", "Four domains", "The format",
         "Compare by problem", "Six weeks", "Hands-on", "Scenarios",
         "Practice"]
(UPDATE, NAMES, DOMAINS_PART, FORMAT, COMPARE, PLAN, HANDS, SCENARIO,
 PRACTICE) = range(9)

AGENDA = ["What changed", "What the exam tests", "A six-week plan",
          "How to answer"]

# The October 2026 revision, as his script lists it.
LEFT_IN_SCOPE = ["Amazon Elastic Transcoder"]
LEFT_OUT_OF_SCOPE = ["AWS DeepComposer", "Amazon DevOps Guru",
                     "Amazon Elastic Inference", "Amazon Managed Blockchain",
                     "Amazon Sumerian"]

LONG_NAME = "Amazon Simple Notification Service"
SHORT_NAME = "Amazon SNS"
ABBREVIATIONS = ["S3", "EC2", "IAM", "VPC"]

REQUIREMENT_WORDS = ["lowest cost", "high availability",
                     "minimal operations", "fewest changes"]

# Two columns, not three. The question each row asks -- object, block
# or file; relational or not; queue, publish or route -- is said in the
# commentary band as the row arrives, because a third column of
# questions takes the table to 14.72 units in a 12.6-unit frame and the
# narration says each question at exactly the moment its row appears.
COMPARE_ROWS = [
    ("Storage", "S3 · EBS · EFS"),
    ("Databases", "RDS · Aurora · DynamoDB"),
    ("Messaging", "SQS · SNS · EventBridge"),
]

COMPARE_ASKS = [
    "object, block, or file?",
    "relational or not?",
    "queue, publish, or route?",
]

SERVICE_QUESTIONS = [
    "What problem does it solve?",
    "When would you choose it?",
    "What does it cost to run?",
    "What does it not do?",
]

WEEKS = ["Week 1", "Weeks 2-3", "Weeks 4-5", "Week 6"]

SECURITY_TOPICS = ["identity and access", "encryption", "network controls",
                   "backups", "disaster recovery", "high availability",
                   "scaling", "loose coupling"]

PERFORMANCE_TOPICS = ["compute", "storage", "databases", "networking"]

MISTAKE_KINDS = ["missing knowledge", "missed requirement",
                 "two services confused", "rushing"]

SCENARIO_STEPS = [
    "Name the goal: security, availability, performance, cost, operations.",
    "Find the constraints the scenario gives you.",
    "Eliminate whatever breaks a requirement.",
    "Choose the fewest avoidable trade-offs.",
]

CLOSING_LINES = [
    "Understand the requirements.",
    "Compare the trade-offs.",
    "Choose the design that fits.",
]

SITE = "thedigitaltutor.net/aws-saa"


class AwsSaaC03(SATScene):
    scene_id = "cloud.aws_saa_c03"

    def construct(self):
        self.margin = mono("AWS SAA-C03 · Exam update", MARGIN_SIZE)
        self.margin.to_corner(UP + LEFT, buff=GAP_SM)
        self.add(self.margin)

        self.strip = TopicStrip(len(PARTS), lit=SLATE, side=0.56)
        self.strip.to_edge(DOWN, buff=GAP_SM * 0.5)

        self.keep = [self.margin]
        self.floor = BARE_FLOOR
        self.head = None
        self.note = None

        self.opening()
        self.guide_update()
        self.short_names()
        self.four_domains()
        self.exam_format()
        self.compare_services()
        self.study_plan()
        self.hands_on()
        self.scenarios()
        self.practice()

    # --------------------------------------------------------- opening

    def opening(self):
        with self.beat("open") as t:
            kicker = serif("AWS Certified", LABEL_SIZE, SLATE)
            title = fit(serif("Solutions Architect - Associate",
                              TITLE_SIZE, CHARCOAL))
            code = fit(serif("SAA-C03", DISPLAY_SIZE, CHARCOAL))
            card = VGroup(kicker, title, code).arrange(DOWN, buff=GAP_MD)
            card.move_to(ORIGIN)
            self.play(FadeIn(kicker), run_time=t.fill(0.2))
            self.play(Write(title), run_time=t.fill(0.3))
            self.play(Write(code), run_time=t.fill(0.25))
            self.card = card
            t.hold()

        with self.beat("current_guide") as t:
            line = prose("Start from the current exam guide.", BODY_SIZE,
                         GREY, 11.4)
            self.place(line, self.card, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.35))
            t.hold()

        with self.beat("still_c03") as t:
            self.wipe(t)
            self.title(t, "Still SAA-C03", fraction=0.14)
            t.hold()

        with self.beat("recent_updates") as t:
            line = prose("AWS has revised the guide.", TITLE_SIZE,
                         CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.first_line = line
            self.play(Write(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("not_new_exam") as t:
            line = prose("A limited change to the service references - not "
                         "a new exam.", BODY_SIZE, SAGE, 11.4)
            self.place(line, self.first_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("in_this_video") as t:
            self.wipe(t)
            self.title(t, "What this video covers", fraction=0.12)
            plan, items = grid(AGENDA, columns=2, size=LABEL_SIZE,
                               h_gap=GAP_LG, v_gap=GAP_SM * 2.0)
            self.place(plan, self.head, buff=GAP_LG)
            self.agenda = items
            self.play(FadeIn(items[0]), FadeIn(items[1]),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("study_plan") as t:
            self.play(FadeIn(self.agenda[2]), run_time=t.fill(0.3))
            t.hold()

        with self.beat("ace_it") as t:
            self.play(FadeIn(self.agenda[3]), run_time=t.fill(0.35))
            t.hold()

    # --------------------------------------------------- 1. guide update

    def guide_update(self):
        with self.beat("version") as t:
            self.section(t, "The October 2026 revision", UPDATE)
            # One line, not a stacked card. Stacked, the version and the
            # date took 1.24 units off the top and the bench of removed
            # services below ran its last row through the numbered strip
            # -- which nothing caught, because the bench was placed with
            # next_to rather than through place() and so never met the
            # floor check.
            card = VGroup(serif("Exam guide 1.1", TITLE_SIZE, CHARCOAL),
                          mono("· 29 October 2026", LABEL_SIZE, GREY))
            card.arrange(RIGHT, buff=GAP_MD * 0.9)
            self.place(card, self.head, buff=GAP_MD * 1.1)
            self.version_card = card
            self.play(Write(card[0]), run_time=t.fill(0.3))
            self.play(FadeIn(card[1]), run_time=t.fill(0.2))
            t.hold()

        # Every item built before the bench is placed. SortBench grows
        # downward as items are added, so a bench placed while it is
        # still two headings tall passes the floor check and then grows
        # through the strip anyway.
        bench = SortBench("Left the in-scope list",
                          "Left the out-of-scope list",
                          size=MARGIN_SIZE, head_size=LABEL_SIZE)
        went = [[bench.item(0, name) for name in LEFT_IN_SCOPE],
                [bench.item(1, name) for name in LEFT_OUT_OF_SCOPE]]

        with self.beat("transcoder_out") as t:
            self.place(bench, self.version_card, buff=GAP_MD * 1.1)
            self.bench = bench
            self.play(FadeIn(bench.heads), Create(bench.rules),
                      run_time=t.fill(0.25))
            self.play(FadeIn(went[0][0]), run_time=t.fill(0.3))
            t.hold()

        with self.beat("five_removed") as t:
            self.play(*[FadeIn(item) for item in went[1][:3]],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("blockchain") as t:
            self.play(*[FadeIn(item) for item in went[1][3:]],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("treat_as") as t:
            self.wipe(t)
            self.title(t, "A change to the service references",
                       fraction=0.14)
            t.hold()

        with self.beat("not_throw_out") as t:
            line = prose("Not a reason to throw out your study plan.",
                         TITLE_SIZE, SAGE, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("check_again") as t:
            self.wipe(t)
            self.title(t, "Check the guide again before you book",
                       fraction=0.14, color=TERRACOTTA)
            t.hold()

    # --------------------------------------------------- 2. short names

    def short_names(self):
        with self.beat("short_forms") as t:
            self.section(t, "Names arrive in short form", NAMES)
            t.hold()

        long_name = fit(serif(LONG_NAME, TITLE_SIZE, CHARCOAL))
        long_name.move_to([0, 0.9, 0])
        short_name = serif(SHORT_NAME, DISPLAY_SIZE, TERRACOTTA)
        short_name.move_to([0, 0.9, 0])

        with self.beat("sns_example") as t:
            self.play(Write(long_name), run_time=t.fill(0.3))
            self.play(Transform(long_name, short_name), run_time=t.fill(0.3))
            self.shown_name = long_name
            t.hold()

        with self.beat("help_feature") as t:
            self.say(t, "the exam's Help lists both forms", fraction=0.35,
                     y=-0.6)
            t.hold()

        with self.beat("learn_common") as t:
            self.wipe(t)
            self.title(t, "Know these on sight", fraction=0.12)
            t.hold()

        with self.beat("abbrevs") as t:
            row, _ = chips(ABBREVIATIONS, size=DISPLAY_SIZE, rows=1,
                           gap=GAP_LG)
            self.place(row, self.head, buff=GAP_LG)
            self.play(FadeIn(row), run_time=t.fill(0.45))
            t.hold()

    # -------------------------------------------------- 3. four domains

    def four_domains(self):
        split = DomainSplit(DOMAINS)

        with self.beat("four_domains") as t:
            self.section(t, "Four scored domains", DOMAINS_PART)
            self.place(split, self.head, buff=GAP_MD * 1.6)
            self.split = split
            self.play(*[Create(block) for block in split.blocks],
                      run_time=t.fill(0.3))
            self.play(FadeIn(split.labels), run_time=t.fill(0.25))
            t.hold()

        # Only the two shares he states correctly are ever printed. At
        # the "resilient" beat he says 24%, which is High-Performing's
        # weight, not Resilient's 26% -- so that block lights with its
        # name and no number, and the figure stays silent rather than
        # contradicting him mid-sentence.
        with self.beat("secure_30") as t:
            self.play(*split.light(0), run_time=t.fill(0.25))
            self.play(FadeIn(split.shares[0]), run_time=t.fill(0.2))
            self.say(t, split.names[0], fraction=0.25)
            t.hold()

        with self.beat("resilient") as t:
            self.play(*split.settle(0), *split.light(1),
                      run_time=t.fill(0.3))
            self.say(t, split.names[1], fraction=0.3)
            t.hold()

        with self.beat("cost_20") as t:
            self.play(*split.settle(1), *split.light(3),
                      run_time=t.fill(0.25))
            self.play(FadeIn(split.shares[3]), run_time=t.fill(0.2))
            self.say(t, split.names[3], fraction=0.25)
            t.hold()

        with self.beat("more_than_half") as t:
            self.play(*split.settle(3), run_time=t.fill(0.15))
            self.drop_note(t)
            line, label = split.through(2)
            self.sweep = VGroup(line, label)
            self.play(Create(line), run_time=t.fill(0.25))
            self.play(FadeIn(label), run_time=t.fill(0.25))
            t.hold()

        with self.beat("strong_attention") as t:
            self.say(t, "so most of the studying belongs there",
                     fraction=0.4)
            t.hold()

        with self.beat("dont_neglect") as t:
            self.say(t, "without neglecting performance or cost",
                     fraction=0.4)
            t.hold()

        with self.beat("select_architecture") as t:
            self.wipe(t)
            self.title(t, "It tests the decision", fraction=0.12,
                       color=TERRACOTTA)
            line = prose("Choose the architecture that meets the "
                         "requirements.", TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.decision_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("not_names") as t:
            line = prose("Not whether you recognise the service name.",
                         BODY_SIZE, GREY, 11.4)
            self.place(line, self.decision_line, buff=GAP_MD * 1.4)
            self.play(FadeIn(line), run_time=t.fill(0.45))
            t.hold()

    # --------------------------------------------------- 4. the format

    def exam_format(self):
        with self.beat("time_questions") as t:
            self.section(t, "Sixty-five questions, two hours", FORMAT)
            row, items = headline([("65", "questions"), ("130", "minutes")])
            self.place(row, self.head, buff=GAP_LG)
            self.format_row = row
            self.play(FadeIn(items[0]), run_time=t.fill(0.25))
            self.play(FadeIn(items[1]), run_time=t.fill(0.25))
            t.hold()

        with self.beat("unscored") as t:
            line = prose("15 of them are unscored, and AWS does not say "
                         "which.", BODY_SIZE, GREY, 11.4)
            self.place(line, self.format_row, buff=GAP_MD * 1.6)
            self.unscored_line = line
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("every_counts") as t:
            line = prose("So every question counts.", TITLE_SIZE,
                         TERRACOTTA, 11.4)
            self.place(line, self.unscored_line, buff=GAP_MD * 1.2)
            self.play(Write(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("passing_720") as t:
            self.wipe(t)
            self.title(t, "The score", fraction=0.1)
            row, items = headline([("100-1000", "the scale"),
                                   ("720", "to pass")])
            self.place(row, self.head, buff=GAP_LG)
            self.score_items = items
            self.play(FadeIn(items[0]), run_time=t.fill(0.3))
            t.hold()

        with self.beat("need_720") as t:
            self.play(FadeIn(self.score_items[1]), run_time=t.fill(0.3))
            self.play(self.score_items[1][0].animate.set_color(TERRACOTTA),
                      run_time=t.fill(0.2))
            t.hold()

        with self.beat("compensatory") as t:
            self.say(t, "compensatory scoring", fraction=0.35)
            t.hold()

        with self.beat("pass_overall") as t:
            self.say(t, "pass overall; there is no per-domain minimum",
                     fraction=0.4, color=SAGE)
            t.hold()

        with self.beat("scenarios") as t:
            self.wipe(t)
            self.title(t, "Most of them are scenarios", fraction=0.12)
            t.hold()

        with self.beat("watch_for") as t:
            row, items = chips(REQUIREMENT_WORDS, size=LABEL_SIZE, rows=2,
                               gap=GAP_LG * 0.8)
            self.place(row, self.head, buff=GAP_LG)
            self.chip_block = row
            self.play(*[FadeIn(item) for item in items],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("determine") as t:
            # A sweep under the block rather than four terracotta
            # phrases: terracotta means look at this one thing, and
            # four of them at once means none of them.
            from manim import Line

            sweep = Line(self.chip_block.get_corner(DOWN + LEFT),
                         self.chip_block.get_corner(DOWN + RIGHT),
                         color=SAGE, stroke_width=5)
            sweep.shift([0, -GAP_SM * 0.8, 0])
            self.play(Create(sweep), run_time=t.fill(0.4))
            t.hold()

    # ------------------------------------------- 5. compare by the problem

    def compare_services(self):
        with self.beat("mistake") as t:
            self.section(t, "Compare by the problem", COMPARE)
            self.say(t, "memorising the service list is the common mistake",
                     fraction=0.35)
            t.hold()

        with self.beat("instead_compare") as t:
            self.drop_note(t)
            table, cells, heads = columns(["Problem", "Services"],
                                          COMPARE_ROWS, size=LABEL_SIZE,
                                          row_gap=GAP_SM * 1.8)
            self.place(table, self.head, buff=GAP_MD * 1.5)
            self.compare = cells
            self.play(FadeIn(VGroup(*heads)), Create(table.rule),
                      run_time=t.fill(0.4))
            t.hold()

        for index, name in enumerate(["storage", "databases"]):
            with self.beat(name) as t:
                self.play(FadeIn(VGroup(*self.compare[index])),
                          run_time=t.fill(0.35))
                self.say(t, COMPARE_ASKS[index], fraction=0.3)
                t.hold()

        with self.beat("access_patterns") as t:
            self.say(t, "access patterns, scaling, and who runs it",
                     fraction=0.4)
            t.hold()

        with self.beat("messaging") as t:
            self.play(FadeIn(VGroup(*self.compare[2])),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("queue_or_route") as t:
            self.say(t, COMPARE_ASKS[2], fraction=0.4, color=TERRACOTTA)
            t.hold()

        with self.beat("write_down") as t:
            self.wipe(t)
            self.title(t, "Four lines per service", fraction=0.12)
            asks, rows = numbered(SERVICE_QUESTIONS, size=LABEL_SIZE,
                                  gap=GAP_SM * 1.5)
            self.place(asks, self.head, buff=GAP_MD * 1.4)
            self.asks = rows
            self.play(FadeIn(rows[0]), run_time=t.fill(0.35))
            t.hold()

        with self.beat("what_it_costs") as t:
            self.play(FadeIn(self.asks[1]), FadeIn(self.asks[2]),
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("what_it_doesnt") as t:
            self.play(FadeIn(self.asks[3]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("separate_similar") as t:
            self.play(*[cell.animate.set_color(SAGE)
                        for cell in self.asks[3]], run_time=t.fill(0.4))
            t.hold()

    # ---------------------------------------------- 6. the six-week plan

    def study_plan(self):
        weeks = Chain(WEEKS, width=2.6, height=1.0, gap=GAP_MD)

        with self.beat("six_weeks") as t:
            self.section(t, "Six weeks, adjustable", PLAN)
            self.place(weeks, self.head, buff=GAP_MD * 1.4)
            self.weeks = weeks
            self.play(FadeIn(weeks.boxes), FadeIn(weeks.labels),
                      Create(weeks.arrows), run_time=t.fill(0.4))
            t.hold()

        with self.beat("week_one") as t:
            self.play(*weeks.light(0), run_time=t.fill(0.25))
            self.say(t, "read the guide, then take a question set",
                     fraction=0.3, anchor=weeks, buff=GAP_MD * 1.4)
            t.hold()

        with self.beat("dont_worry") as t:
            self.say(t, "the score does not matter yet", fraction=0.35,
                     anchor=weeks, buff=GAP_MD * 1.4)
            t.hold()

        with self.beat("identify_gaps") as t:
            self.say(t, "it is there to show you the gaps", fraction=0.35,
                     color=SAGE, anchor=weeks, buff=GAP_MD * 1.4)
            t.hold()

        with self.beat("weeks_two_three") as t:
            self.drop_note(t)
            self.play(*weeks.settle(0), *weeks.light(1),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("topics_list") as t:
            # Two columns, not four: at four the eight topics run
            # 14.84 units wide in a frame that allows 12.60.
            block, items = grid(SECURITY_TOPICS, columns=2,
                                size=MARGIN_SIZE, h_gap=GAP_LG,
                                v_gap=GAP_SM * 1.3)
            self.place(block, weeks, buff=GAP_MD * 1.2)
            # The items, not the group they came in. They are faded in
            # one at a time, so the scene holds the items and fading out
            # the group leaves every one of them on screen -- under the
            # next section's own grid.
            self.topics = items
            self.play(*[FadeIn(item) for item in items],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("sketch") as t:
            self.say(t, "sketch the design, then say why each piece is "
                        "there", fraction=0.4)
            t.hold()

        with self.beat("weeks_four_five") as t:
            self.drop_note(t)
            self.play(*[FadeOut(item) for item in self.topics],
                      *self.weeks.settle(1), *self.weeks.light(2),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("compare_options") as t:
            block, items = grid(PERFORMANCE_TOPICS, columns=4,
                                size=LABEL_SIZE, h_gap=GAP_MD * 1.4)
            self.place(block, self.weeks, buff=GAP_MD * 1.4)
            self.options = items
            self.play(*[FadeIn(item) for item in items],
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("ask_what_changes") as t:
            self.say(t, "what changes when reads far outnumber writes?",
                     fraction=0.4)
            t.hold()

        with self.beat("regions") as t:
            self.say(t, "when users span regions? when it runs once a "
                        "month?", fraction=0.4)
            t.hold()

        with self.beat("week_six") as t:
            self.drop_note(t)
            self.play(*[FadeOut(item) for item in self.options],
                      *self.weeks.settle(2), *self.weeks.light(3),
                      run_time=t.fill(0.4))
            t.hold()

        with self.beat("review_every") as t:
            self.say(t, "review every answer, including the ones you "
                        "guessed right", fraction=0.4,
                     anchor=self.weeks, buff=GAP_MD * 1.4)
            t.hold()

        with self.beat("group_mistakes") as t:
            self.drop_note(t)
            block, items = chips(MISTAKE_KINDS, size=LABEL_SIZE, rows=2,
                                 gap=GAP_LG * 0.8)
            self.place(block, self.weeks, buff=GAP_MD * 1.4)
            self.kinds = items
            self.play(*[FadeIn(item) for item in items],
                      run_time=t.fill(0.45))
            t.hold()

        with self.beat("then_study") as t:
            self.play(*[item.animate.set_color(SAGE)
                        for item in self.kinds], run_time=t.fill(0.4))
            t.hold()

    # ------------------------------------------------------ 7. hands-on

    def hands_on(self):
        # Shorter than the component's default. At its full 4.30 units
        # the diagram's own outline reaches y -2.30 and the commentary
        # band starts at -2.31, so the first caption of the section was
        # printed through the bottom edge of the VPC.
        vpc = VpcDiagram(height=3.7)

        with self.beat("hands_on") as t:
            self.section(t, "Build one, then change it", HANDS)
            t.hold()

        with self.beat("build_vpc") as t:
            self.place(vpc, self.head, buff=GAP_MD * 1.1)
            self.vpc = vpc
            self.play(Create(vpc.shell), FadeIn(vpc.name),
                      run_time=t.fill(0.3))
            self.play(Create(vpc.frames), FadeIn(vpc.subnet_names),
                      run_time=t.fill(0.3))
            t.hold()

        with self.beat("add_workload") as t:
            self.play(FadeIn(vpc.stacks), run_time=t.fill(0.45))
            t.hold()

        with self.beat("change_requirement") as t:
            self.say(t, "restrict access · add redundancy · cut the "
                        "response time · cut the bill", fraction=0.4)
            t.hold()

        with self.beat("explain_reason") as t:
            self.say(t, "and say out loud why each choice is the right one",
                     fraction=0.4)
            t.hold()

        with self.beat("why_private") as t:
            self.drop_note(t)
            self.play(*vpc.light(1, 1), run_time=t.fill(0.45))
            t.hold()

        with self.beat("managed_service") as t:
            self.say(t, "when does a managed service save operational "
                        "work?", fraction=0.4)
            t.hold()

        with self.beat("az_failure") as t:
            self.say(t, "and what changes if an Availability Zone fails?",
                     fraction=0.4)
            t.hold()

        with self.beat("billable") as t:
            self.wipe(t)
            self.title(t, "Then delete what you built", fraction=0.12)
            line = prose("Check whether the lab creates billable "
                         "resources.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.billing_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("dont_let_run") as t:
            line = prose("Never leave them running.", TITLE_SIZE,
                         TERRACOTTA, 11.4)
            self.place(line, self.billing_line, buff=GAP_MD * 1.4)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

    # --------------------------------------------- 8. scenario questions

    def scenarios(self):
        with self.beat("plausible") as t:
            self.section(t, "When two answers both look right", SCENARIO)
            steps, rows = numbered(SCENARIO_STEPS, size=LABEL_SIZE,
                                   gap=GAP_SM * 1.5)
            self.place(steps, self.head, buff=GAP_MD * 1.4)
            self.steps = rows
            t.hold()

        with self.beat("main_goal") as t:
            self.play(FadeIn(self.steps[0]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("constraints") as t:
            self.play(FadeIn(self.steps[1]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("look_for") as t:
            self.say(t, "databases in place, traffic, recovery targets, "
                        "retention, limits on code changes", fraction=0.4)
            t.hold()

        with self.beat("eliminate") as t:
            self.drop_note(t)
            self.play(FadeIn(self.steps[2]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("best_fit") as t:
            self.play(FadeIn(self.steps[3]), run_time=t.fill(0.4))
            t.hold()

        with self.beat("not_just_works") as t:
            self.wipe(t)
            self.title(t, "“It could work” is not the test",
                       fraction=0.14)
            t.hold()

        with self.beat("must_fit") as t:
            line = prose("It has to fit the scenario in front of you.",
                         TITLE_SIZE, TERRACOTTA, 11.4)
            self.place(line, self.head, buff=GAP_LG)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

    # --------------------------------------- 9. practice, and the close

    def practice(self):
        with self.beat("practice_exams") as t:
            self.section(t, "Practice with a purpose", PRACTICE)
            line = prose("Practice exams find weaknesses. They do not "
                         "replace learning.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_LG * 0.9)
            self.practice_line = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("explain_why") as t:
            pair = self.lines("Say why the right answer fits.",
                              "Say why each tempting one does not.",
                              size=BODY_SIZE, align=LEFT)
            self.stack(pair, self.practice_line, buff=GAP_MD * 1.3)
            self.play(FadeIn(pair[0]), run_time=t.fill(0.25))
            self.play(FadeIn(pair[1]), run_time=t.fill(0.25))
            t.hold()

        with self.beat("error_log") as t:
            self.say(t, "keep a short error log, and reread it every few "
                        "days", fraction=0.4, color=SAGE)
            t.hold()

        with self.beat("exam_day") as t:
            self.wipe(t)
            self.title(t, "On the day", fraction=0.1)
            row, items = headline([("2", "minutes a question")])
            self.place(row, self.head, buff=GAP_LG)
            self.day_row = row
            self.play(FadeIn(row), run_time=t.fill(0.35))
            t.hold()

        with self.beat("flag_return") as t:
            line = prose("Answer what you know, flag the rest, come back.",
                         BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.day_row, buff=GAP_MD * 1.6)
            self.day_line = line
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("multi_response") as t:
            line = prose("Check how many answers the question asks for.",
                         BODY_SIZE, GREY, 11.4)
            self.place(line, self.day_line, buff=GAP_MD * 1.2)
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("reminder") as t:
            self.wipe(t)
            self.title(t, "The revision is a reminder", fraction=0.12)
            t.hold()

        with self.beat("core_skill") as t:
            line = prose("The skill underneath it is architectural "
                         "judgment.", TITLE_SIZE, CHARCOAL, 11.4)
            self.place(line, self.head, buff=GAP_MD * 1.4)
            self.judgment = line
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

        with self.beat("understand_compare") as t:
            card = self.lines(*CLOSING_LINES, size=BODY_SIZE, align=LEFT)
            self.stack(card, self.judgment, buff=GAP_MD * 1.2)
            for line in card:
                self.play(FadeIn(line), run_time=t.fill(0.14))
            t.hold()

        with self.beat("cta") as t:
            self.wipe(t)
            self.title(t, "Guided support for SAA-C03", fraction=0.1)
            link = fit(mono(SITE, TITLE_SIZE, TERRACOTTA))
            self.place(link, self.head, buff=GAP_LG)
            self.link = link
            self.play(Write(link), run_time=t.fill(0.45))
            t.hold()

        with self.beat("subscribe") as t:
            line = prose("Subscribe for more cloud and certification "
                         "lessons.", BODY_SIZE, CHARCOAL, 11.4)
            self.place(line, self.link, buff=GAP_LG * 0.9)
            self.subscribe_line = line
            self.play(FadeIn(line), run_time=t.fill(0.4))
            t.hold()

        with self.beat("comments") as t:
            line = prose("Which SAA-C03 topic are you studying now?",
                         BODY_SIZE, SAGE, 11.4)
            self.place(line, self.subscribe_line, buff=GAP_MD * 1.3)
            self.play(Write(line), run_time=t.fill(0.45))
            t.hold()

    # ------------------------------------------------------- scaffolding

    @contextmanager
    def beat(self, name):
        self._beat_name = name
        with super().beat(name) as timer:
            yield timer

    def section(self, t, text, index, fraction=0.14):
        """Open one of the nine: clear, light the strip, name it."""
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
