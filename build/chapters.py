"""Emit YouTube chapter timestamps from a scene's beat timings.

    python build/chapters.py concept.data_transmission

Chapters are named in CHAPTERS below, one entry per scene: a list of
(beat name, chapter title). The times come from timings/<scene>.json, never
from scrubbing the video — the beats are already anchored to the words, so
a chapter opens exactly where the narration turns.

The format is the one YouTube accepts, and the rules it enforces are
checked rather than assumed: the first entry is 00:00, entries ascend, and
no chapter is shorter than ten seconds. A list that breaks one of those is
silently ignored by YouTube, which looks like the feature not working.
"""

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

MIN_CHAPTER = 10.0   # YouTube drops the whole list if any chapter is shorter

CHAPTERS = {
    "cs.software": [
        ("open", "Hardware cannot do anything on its own"),
        ("two_categories", "System software against application software"),
        ("utility_case", "The test: purpose, not who opens it"),
        ("os_central", "The operating system as the link to the hardware"),
        ("functions_open", "What the operating system manages"),
        ("startup_open", "Start-up: firmware, bootloader, operating system"),
        ("interrupt_open", "What an interrupt is, and why polling wastes time"),
        ("hw_interrupt", "Hardware interrupts and software interrupts"),
        ("steps_open", "Handling an interrupt, step by step"),
        ("sequence_open", "The five steps to remember"),
        ("lang_open", "High-level and low-level languages"),
        ("machine_open", "Machine code, mnemonics, and the assembler"),
        ("compiler_open", "The compiler, and what it cannot tell you"),
        ("interp_open", "The interpreter, a line at a time"),
        ("compare_open", "Compiler and interpreter, side by side"),
        ("ide_open", "Inside an IDE"),
        ("together_open", "One example: a temperature sensor"),
        ("recap_open", "Recap"),
        ("pause", "Questions to answer yourself"),
    ],
    "cs.programming": [
        ("open", "What this chapter covers"),
        ("we_work", "The six things we build with"),
        ("store_open", "Variables: a box whose value changes"),
        ("constant_is", "Constants: the value that stays put"),
        ("types_open", "The five data types"),
        ("ioa_open", "Input, output and assignment"),
        ("equals_different", "The arrow stores, the equals sign asks"),
        ("select_open", "Sequence, selection, iteration"),
        ("if_tests", "IF: one condition"),
        ("case_is", "CASE: one value, several options"),
        ("loops_open", "The three loops"),
        ("for_example", "FOR: a known number of times"),
        ("while_is", "WHILE: tested before the body"),
        ("repeat_is", "REPEAT: tested after the body"),
        ("key_difference", "Which loop, and why"),
        ("count_open", "Counting and totalling in a loop"),
        ("init_matters", "Set totals and counters first"),
        ("ops_open", "The operators"),
        ("divmod_important", "DIV and MOD, drawn"),
        ("relational", "Relational operators"),
        ("logical", "AND, OR and NOT"),
        ("strings_open", "Strings: LENGTH"),
        ("substring_is", "SUBSTRING, UCASE and LCASE"),
        ("nesting_open", "Nesting: one inside another"),
        ("modules_open", "Procedures and functions"),
        ("params_open", "Parameters and arguments"),
        ("local_is", "Local and global variables"),
        ("style_open", "Writing it so it can be read"),
        ("library", "Four library routines"),
        ("arrays_open", "Arrays: one name, many values"),
        ("loop_input", "A loop fills the array"),
        ("twod_open", "Two-dimensional arrays"),
        ("nested_loops", "A loop inside a loop"),
        ("files_open", "Files: open, use, close"),
        ("every_closed", "One file, start to finish"),
        ("plan_open", "Planning a longer answer"),
        ("recap_open", "Recap"),
        ("exam_open", "In the exam"),
        ("exam_trace", "Then trace it"),
    ],
    "cs.algorithms": [
        ("open", "What this chapter covers"),
        ("precision", "One habit: precision"),
        ("pdlc_open", "The development life cycle"),
        ("design", "Design, coding and testing"),
        ("connected", "Iterative: test as you go"),
        ("break_open", "Abstraction and decomposition"),
        ("decomposition_is", "Decomposition: a library system"),
        ("ipos_open", "Inputs, processes, outputs, storage"),
        ("four_questions", "Four questions, every time"),
        ("algo_open", "What an algorithm is"),
        ("grade_example", "Grade A at eighty"),
        ("specific", "Vague, or exact"),
        ("ways_open", "Three ways to write an algorithm"),
        ("symbols_open", "The flowchart symbols"),
        ("precise_open", "One algorithm, drawn"),
        ("not_enough", "The condition must be exact"),
        ("search_open", "Linear search"),
        ("found_var", "The search in pseudocode"),
        ("sort_open", "Bubble sort"),
        ("lets_sort", "Pass one, swap by swap"),
        ("next_pass", "Pass two"),
        ("exam_passes", "Showing your working"),
        ("count_open", "Count, total, largest, average"),
        ("not_zero", "Never start a maximum at zero"),
        ("check_open", "Validation and verification"),
        ("verification_is", "Verification: was it copied right?"),
        ("key_distinction", "Two different questions"),
        ("test_open", "Normal, abnormal, extreme, boundary"),
        ("remember_diff", "Extreme, or boundary?"),
        ("trace_open", "Trace tables"),
        ("lets_trace", "Tracing one algorithm"),
        ("follow_order", "Filling a trace table in"),
        ("errors_open", "Six ways an algorithm goes wrong"),
        ("debugging", "Debugging is tracing"),
        ("recap_open", "Recap"),
        ("exam_open", "In the exam"),
        ("pause", "Answer these yourself"),
    ],
    "cs.automation": [
        ("open", "What this chapter covers"),
        ("sensors_actuators", "Three connected areas"),
        ("auto_open", "What an automated system is"),
        ("greenhouse", "An automated greenhouse"),
        ("loop_open", "The feedback loop, step by step"),
        ("heating", "A heating system"),
        ("exam_cycle", "The five words the exam wants"),
        ("uses_open", "Four systems, one shape"),
        ("identify_three", "Name three things, every time"),
        ("weigh_open", "What automation gives"),
        ("costs_open", "What automation costs"),
        ("robot_open", "Robotics: what makes a robot"),
        ("washing_machine", "Is a washing machine a robot?"),
        ("checklist", "The test to apply"),
        ("robot_uses_open", "Where robots work"),
        ("depends", "Which example to give, and its limits"),
        ("ai_open", "Artificial intelligence"),
        ("mistake", "The AI answer that earns nothing"),
        ("instead", "Say this instead"),
        ("expert_open", "Expert systems"),
        ("four_parts", "The four components"),
        ("follow_open", "How it reaches an answer"),
        ("engine_role", "Keeping the four roles apart"),
        ("strengths_open", "Strengths of an expert system"),
        ("depends_quality", "And its limits"),
        ("ml_open", "Machine learning: patterns, not rules"),
        ("leaves", "Training on labelled examples"),
        ("stages_open", "The six stages, in order"),
        ("no_guarantee", "No guarantee: the data decides"),
        ("compare_open", "Expert system against machine learning"),
        ("neither", "Neither suits every problem"),
        ("example_open", "Back to the greenhouse"),
        ("ex_robot", "A robot in the same greenhouse"),
        ("ex_ai", "And AI on the readings"),
        ("recap_open", "Recap"),
        ("exam_order", "In the exam"),
        ("close", "Answer these yourself"),
    ],
    "cs.internet": [
        ("open", "What this chapter covers"),
        ("distinguish", "The internet against the World Wide Web"),
        ("browser_intro", "What a web browser does"),
        ("url_open", "URL: the parts of a web address"),
        ("extract_domain", "From an address to a page: the domain name"),
        ("dns_returns", "DNS returns the address, not the page"),
        ("connects", "Connecting to the server: HTTP and HTTPS"),
        ("server_returns", "What the server sends back"),
        ("recap_1", "The six steps, in order"),
        ("distinction", "DNS resolves, the web server returns"),
        ("cookies_open", "Cookies: remembering you between requests"),
        ("two_types", "Session cookies and persistent cookies"),
        ("privacy", "Convenience against privacy"),
        ("currency_open", "Digital currency"),
        ("ledger", "A blockchain is a linked ledger"),
        ("changing_older", "Why altering an older record is difficult"),
        ("threats_open", "Cybersecurity threats"),
        ("ddos", "DDoS: the attack that targets availability"),
        ("malware_open", "Malware, type by type"),
        ("mechanisms", "Which mechanism each type uses"),
        ("deceive_open", "Attacks that target people: phishing"),
        ("pharming_is", "Pharming redirects you"),
        ("social_is", "Social engineering"),
        ("controls_open", "Matching controls to risks"),
        ("two_step", "Two-step verification"),
        ("access_levels", "Access levels and firewalls"),
        ("antimalware", "Anti-malware and automatic updates"),
        ("encryption", "Encryption, HTTPS and certificates"),
        ("https_limit", "What HTTPS does not prove"),
        ("proxy", "Proxy servers and privacy settings"),
        ("example_open", "A message asking for bank details"),
        ("check_destination", "Check the destination before you click"),
        ("contact_directly", "Contact the bank yourself instead"),
        ("recap_open", "Recap"),
        ("exam_advice", "In the exam"),
    ],
    # The titles are the ones already given to the channel for this
    # video, so the description and this list cannot disagree.
    "cs.os_chapter1": [
        ("open", "What an operating system is"),
        ("definition", "What it does: hardware, applications, your request"),
        ("many_users", "Managing user accounts"),
        ("kernel_shell", "The kernel and the shell"),
        ("layers", "Layers, libraries and device drivers"),
        ("process", "Processes and the process lifecycle"),
        ("fcfs", "FCFS scheduling, worked through"),
        ("multitasking", "Multitasking and concurrency"),
        ("ram", "RAM and virtual memory"),
        ("thread_def", "Threads and multithreading"),
        ("syscalls", "System calls"),
        ("filesystem", "File systems and metadata"),
        ("journey", "From your keyboard to a server and back"),
        ("recap", "Recap"),
        ("pause", "Questions to answer yourself"),
    ],
    "cs.system_software": [
        ("open", "What software is, and the two kinds of it"),
        ("bins", "System software against application software"),
        ("simplest", "The rule: who is it helping?"),
        ("mistake", "The mistake: judging by the interface"),
        ("quick_check", "Quick check: a spreadsheet, and disk cleanup"),
        ("part2", "Part 2: the operating system"),
        ("files", "Managing files"),
        ("ui", "Providing an interface: windows, or a command line"),
        ("periph", "Peripherals, drivers, and the path a request takes"),
        ("memory", "Managing memory, and virtual memory"),
        ("multi", "Multitasking: one core, several processes"),
        ("security", "Providing system security"),
        ("accounts", "Managing user accounts"),
        ("platform", "A platform for applications"),
        ("interrupts", "Handling interrupts, and what comes next"),
    ],
    "cs.ap_csa_strategy": [
        ("open", "Which exam you are actually preparing for"),
        ("exam", "The format: two sections, 42 questions, four FRQs"),
        ("quickref", "The Java Quick Reference, and your pacing"),
        ("units", "The four units"),
        ("weighting", "Where the marks are, unit by unit"),
        ("changed", "What the revision added: data, ethics, text files"),
        ("inheritance", "What is out, and what is still in"),
        ("trace", "Multiple choice: trace the code"),
        ("watch", "Where the marks are lost"),
        ("frq_spec", "Free response: the prompt is a checklist"),
        ("four_frq", "The four free-response focuses"),
        ("practice", "Building a practice routine"),
        ("recap", "Recap: your exam strategy"),
    ],
    "concept.cpu_cycle": [
        ("open", "The question: how a program becomes actions"),
        ("stored", "The stored-program idea, and the Von Neumann model"),
        ("inside", "Inside the processor: the CU, the ALU, the registers"),
        ("four_regs", "The four registers: PC, MAR, MDR, CIR"),
        ("mix_up", "MAR against MDR: the two that get mixed up"),
        ("follow", "The fetch stage, traced through the diagram"),
        ("once_more", "The fetch stage in five steps"),
        ("cir_holds", "Decode: the operation and the operand address"),
        ("two_accesses", "Two separate trips to memory"),
        ("example", "One instruction, with real values"),
        ("buses", "What the address, data and control buses carry"),
        ("as_level", "AS Level: the accumulator, index and status registers"),
        ("rtn", "Register-transfer notation, one step at a time"),
        ("challenge", "Your turn: predict the accumulator"),
        ("mistakes", "Three mistakes to avoid"),
        ("recap", "The whole cycle, once"),
    ],
    "concept.g9_model_paper": [
        ("open", "Grade 9 Mathematics 2026: model paper, Chapters 1 to 4"),
        ("mcq1", "MCQ: conjugates, and why the answer is rational"),
        ("mcq2", "MCQ: the base of a common logarithm"),
        ("mcq3", "MCQ: the power set of the empty set"),
        ("mcq4", "MCQ: finding an intersection from a union"),
        ("mcq5", "MCQ: the LCM of algebraic terms"),
        ("mcq6", "MCQ: taking out a common factor"),
        ("sq1", "Short: two rational numbers between 2 and 3"),
        ("sq2", "Short: negative and fractional indices"),
        ("sq3", "Short: solving a logarithmic equation"),
        ("sq4", "Short: the characteristic of a small decimal"),
        ("sq5", "Short: writing out a power set"),
        ("sq6", "Short: defining the difference of two sets"),
        ("sq7", "Short: factorizing a quadratic by splitting"),
        ("sq8", "Short: the difference of two cubes"),
        ("lq1", "Question 5(a): simplifying with fractional indices"),
        ("lq2", "Question 5(b): finding x from its logarithm"),
        ("lq3", "Question 6(a): overlapping sets at the sports club"),
        ("lq4", "Question 6(b): factorizing a quartic expression"),
        ("recap", "Recap, and what to do before the next video"),
    ],
    "concept.matrices": [
        ("title", "Matrices are not just a table of numbers"),
        ("students_come", "A cricket tournament: three students, two samosas each"),
        ("not_only", "Teachers and players too, and they need different things"),
        ("calc_students", "Counting the samosas group by group"),
        ("more_items", "Water and bananas: one table for every need"),
        ("matrix_named", "This table is a matrix"),
        ("vector", "The column vector: how many people in each group"),
        ("how", "Multiplying the matrix by the vector"),
        ("output", "The shopping list that comes out"),
        ("order", "Why the order of the columns matters"),
        ("function", "A matrix as a function: inputs to outputs"),
        ("scaling", "Scaling: double the people, double the order"),
        ("additivity", "Additivity: two groups, two routes, one answer"),
        ("linear", "Scaling plus additivity is a linear function"),
        ("geometry", "Matrices in geometry: stretch and rotate"),
        ("not_just", "What to remember next time you see a matrix"),
    ],
    "concept.data_transmission": [
        ("open", "Data transmission: the questions this chapter answers"),
        ("part1", "Packets: header, payload, trailer"),
        ("exam_point", "The exam point: what belongs in the header"),
        ("switching", "Packet switching, step by step"),
        ("ps_sequence", "The five-step sequence to write"),
        ("ps_why", "Why packet switching helps, and what it does not promise"),
        ("part2", "Serial and parallel transmission"),
        ("skew", "Skew: the argument against parallel"),
        ("recommend", "Recommending a method in a scenario"),
        ("direction", "Simplex, half-duplex and full-duplex"),
        ("memory", "The memory check, and the trap"),
        ("part3", "USB: a serial interface"),
        ("usb_benefits", "USB benefits and limitations"),
        ("part4", "Why transmission errors happen"),
        ("parity", "Parity checks, worked through"),
        ("parity_limit", "Where parity fails"),
        ("block", "Parity block check: locating the bit"),
        ("four", "Checksum, echo check and check digit"),
        ("part5", "Automatic repeat request"),
        ("arq_why", "Why the timeout matters"),
        ("part6", "Encryption: plaintext, ciphertext, key"),
        ("sym", "Symmetric encryption"),
        ("asym", "Asymmetric encryption"),
        ("hybrid", "Hybrid encryption"),
        ("review", "The chapter in eight lines"),
        ("practise", "How to practise, and your next step"),
    ],
    "cs.boolean_logic": [
        ("open", "What this chapter covers"),
        ("key_accuracy", "One gate at a time"),
        ("two_states", "Boolean values, gates and the bubble"),
        ("define_each", "The six gates"),
        ("and_gate", "AND"),
        ("or_gate", "OR"),
        ("nand_gate", "NAND and NOR"),
        ("xor_gate", "XOR"),
        ("truth_open", "Truth tables, in counting order"),
        ("compare_open", "OR against XOR"),
        ("expr_open", "Brackets set the order"),
        ("walk_through", "A worked example"),
        ("circuits_open", "The same method on a circuit"),
        ("table_open", "Three inputs, eight rows"),
        ("identify_open", "Reading a table backwards"),
        ("translate_open", "From a sentence to a circuit"),
        ("watch_words", "Words that name a gate"),
        ("convert_open", "From a circuit to an expression"),
        ("table_to_expr", "From a table to an expression"),
        ("method_open", "The method, every time"),
        ("recap_open", "Recap"),
        ("exam_open", "In the exam"),
        ("workbook", "The workbook and the portal"),
    ],
    "cloud.aws_saa_c03": [
        ("open", "What this video covers"),
        ("version", "The October 2026 guide revision"),
        ("short_forms", "Short service names in the questions"),
        ("four_domains", "The four scored domains"),
        ("time_questions", "65 questions in 130 minutes"),
        ("passing_720", "720 to pass, and compensatory scoring"),
        ("scenarios", "Scenario questions, and what to watch for"),
        ("mistake", "Compare services by the problem they solve"),
        ("write_down", "Four lines to write for every service"),
        ("six_weeks", "A six-week study plan"),
        ("weeks_two_three", "Weeks 2-3: security and resilience"),
        ("weeks_four_five", "Weeks 4-5: performance and cost"),
        ("week_six", "Week 6: a timed practice exam"),
        ("hands_on", "Build a VPC, then change a requirement"),
        ("billable", "Delete what the lab created"),
        ("plausible", "When two answers both look right"),
        ("practice_exams", "Practice with a purpose"),
        ("exam_day", "On the day"),
        ("cta", "Where to get guided support"),
    ],
    "cs.databases": [
        ("open", "What this chapter covers"),
        ("precision", "One habit: precision"),
        ("stores_open", "Fields, records and tables"),
        ("remember", "The three words"),
        ("types_open", "Choosing a data type"),
        ("looks_numeric", "When a number should be text"),
        ("key_open", "The primary key"),
        ("not_just_example", "Unique for every record to come"),
        ("sql_open", "SQL, and its four clauses"),
        ("clause_order", "Writing a query in order"),
        ("understand_each", "What each clause decides"),
        ("filter_open", "Two conditions joined by AND"),
        ("or_differs", "OR: at least one"),
        ("sort_open", "ORDER BY, ascending and descending"),
        ("cambridge_words", "The Cambridge wording"),
        ("totals_open", "SUM and COUNT"),
        ("predict_open", "Predicting a query's output"),
        ("predict_example", "Running it on three records"),
        ("design_open", "Designing a table from requirements"),
        ("bookstore", "A bookstore's table"),
        ("validation_open", "Validation, and what it cannot prove"),
        ("recap_open", "Recap"),
        ("habits_open", "In the exam"),
    ],
}


def stamp(seconds):
    total = int(seconds)
    if total >= 3600:
        return f"{total // 3600}:{total // 60 % 60:02d}:{total % 60:02d}"
    return f"{total // 60:02d}:{total % 60:02d}"


def build(scene_id):
    path = REPO_ROOT / "timings" / f"{scene_id}.json"
    if not path.exists():
        sys.exit(f"No timing file at {path}")
    timing = json.loads(path.read_text())
    starts = {b["name"]: b["start"] for b in timing["beats"]}

    named = CHAPTERS.get(scene_id)
    if not named:
        sys.exit(f"No chapter list for {scene_id}; add one to CHAPTERS.")

    rows = []
    for beat, title in named:
        if beat not in starts:
            sys.exit(f"Chapter '{title}' names beat {beat!r}, which is not "
                     f"in {path.name}.")
        rows.append([starts[beat], title])

    # The first chapter has to start at zero whatever its beat says, so the
    # opening belongs to it rather than to nothing.
    rows[0][0] = 0.0

    for (start, title), (nxt, _) in zip(rows, rows[1:]):
        if nxt <= start:
            sys.exit(f"Chapters are out of order at {title!r}.")
        if nxt - start < MIN_CHAPTER:
            sys.exit(f"Chapter {title!r} is only {nxt - start:.1f}s long; "
                     f"YouTube needs {MIN_CHAPTER:.0f}s or it ignores the "
                     "whole list.")
    if timing["duration"] - rows[-1][0] < MIN_CHAPTER:
        sys.exit(f"The last chapter {rows[-1][1]!r} is shorter than "
                 f"{MIN_CHAPTER:.0f}s.")

    lines = ["TIMESTAMPS:"]
    lines += [f"{stamp(start)} - {title}" for start, title in rows]
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python build/chapters.py <scene id>")
    print(build(sys.argv[1]))
