"""Beat placement for Chapter 3, Introduction to Python Programming.

Punjab Board Class 10 Computer Science, 2027 annual examination.

Run from the repo root:

    python build/beats_pb10.py

It is called Chapter 3 on screen and nowhere Lecture 2. PECTAA's revised
smart syllabus of 20 November 2026 removes Unit 2 whole, so the course
runs Chapter 1, Chapter 3, Chapter 4, and a student who meets a
"Lecture 2" wonders what they missed.

One take of a live class. The recording was prepared in three passes:

    python build/transcribe.py audio/PB10-python-raw.m4a \\
        --model small --language en
    python build/repair_loops.py audio/PB10-python-raw.words.json \\
        --audio audio/PB10-python-raw.m4a --language en \\
        --model large-v3 --min-run 4
    python build/segment.py audio/PB10-python-raw.words.json \\
        --audio audio/PB10-python-raw.m4a \\
        --cut PB10-python="Alright, Assalamu alaikum students" \\
        --cut PB10-python-qa="If you have any questions, please let me \\
know" --pad 0.5

That leaves audio/PB10-python.m4a, 1468.3 seconds of 2739 words. The
second cut is the three seconds of live-class question time at the end
-- "I am waiting for 5 minutes" -- which belongs to the room and not to
the video, so that file was discarded rather than kept.

The repair pass mattered here. The transcriber locked onto "name" and
repeated it 221 times across 588.1 to 613.2, swallowing twenty-five
seconds of the naming rules; transcribed on its own that stretch came
back clean, and it is the lesson's advice on meaningful names -- x = 450
against total_marks = 450 -- which would otherwise not be on screen at
all.

It also stuttered "what, 3 times 4 equals" 26 times at 1177.74, every
copy stamped at that one instant, between "then 12 plus 2 is what," and
"14." Those words occupy no audio, so there was nothing to re-transcribe
and nothing lost; the run was dropped and the one real "14." kept. A
zero-length pile like that is worth removing rather than leaving: an
anchor placed inside it would resolve to an instant, and the beat would
have no span to animate in.

Anchors are copied from the transcript as it came out, mis-hearings and
all, never from the written script. He teaches in Urdu with the
technical terms in English, and the English-language model hears the
Urdu as near-English: "Punjab Board Class 10 Computer Science Cup" for
ka, "Introduction to Python Program" for Programming, "Ideally" for
IDLE, "Byton makes marks equals 85" for Python mein, "the student M .I"
for "student am I", "This string is inside the court" for quotes, "You
will write in the course" for quotes again, "Bullion" for Boolean,
"passed equals true" for passed, "Aligoprent" for Ali, go print,
"packet open" for bracket, "Arthematic" for arithmetic, "print 10 2
lines to divide divided by 3" for two slashes, "print 10 model is 3" for
modulus, "a person of three" for percent, "python shorten yoga" for
shorten ho jayega, "mcql" for MCQ, "operative precedence" for operator,
"Example principle cat parenthesis" for parentheses ka, "chapter 307
anchors may other game" for chapter 3 ke, "Backtest current model
papers" for past. A phrase corrected to the script would not be in the
audio, and the aligner would not find it.

Three stretches are deliberately left without anchors. The memory rule
he gives in Urdu at 1131 to 1141 comes back as word salad, and the
eleven seconds after it are a pause; the frame that opened on "or at
least one condition true" simply holds through both. The screen never
prints a line the transcript cannot support.

Everything on screen follows the audio, including the places where the
delivery and the written script part ways: the script closes on "Bhalay
Bhalay" and the recording closes on the homework, so the closing card is
the homework.
"""

from mkbeats import build

BEATS = [
    # ------------------------------------------------------- 0. opening
    ("open", "Alright, Assalamu alaikum students"),
    ("chapter", "Today we are starting a very important chapter of Punjab "
                "Board Class 10 Computer Science"),
    ("title", "Introduction to Python Program"),
    ("promise", "And I promise you that if you properly understand this "
                "lecture"),
    ("not_copy", "And not just copy the code, you will understand what the "
                 "computer is doing on every line"),
    ("dont_take_lightly", "Do not take this chapter lightly"),
    ("pairing", "According to the current pairing scheme of the board"),
    ("clear_today", "So concepts should be clear today"),
    ("agenda_open", "We will understand what Python is"),
    ("not_a_snake", "This is not a snake"),
    ("agenda_syntax", "How does Python syntax be written"),
    ("agenda_comments", "What are the comments"),
    ("agenda_variables", "What are the variables"),
    ("agenda_types", "What are the data types"),
    ("agenda_operators", "Input, output, arithmetic operations, relational "
                         "operations"),
    ("mcq_and_short", "If you clear all these things, then you will get "
                      "help in both MCQ and short answer"),
    ("lets_start", "So let's start programming"),

    # ------------------------------------------------ 1. what Python is
    ("what_is", "First of all, tell me what is Python"),
    ("high_level", "Python is a high -level programming language"),
    ("not_advanced", "High -level doesn't mean that Python is only for "
                     "advanced programmers"),
    ("easy_to_read", "Actually, this means that Python's syntax is "
                     "comparatively easy to read for human beings"),
    ("print_hello", "For example, print hello"),
    ("you_can_guess", "If you are never programming, then you can guess "
                      "what it is saying"),
    ("on_the_screen", "Hello on the screen"),
    ("the_strength", "Display will be, this is the strength of Python"),
    ("three_words", "Python is readable, simple, and very powerful"),
    ("used_in", "Python is used in software development, web development, "
                "data science"),
    ("this_class", "And the interesting thing is that in this class 10, we "
                   "will study data science"),
    ("foundation", "Python is the foundation of the chapters ahead"),

    # --------------------------------------------- 2. where you write it
    ("env_open", "so now tell us what is the programming environment"),
    ("write_somewhere", "Python code, we'll write it somewhere"),
    ("not_a_notebook", "No, you're not taking a notebook pad"),
    ("different_envs", "You can use Python in different environments"),
    ("textbook", "In the text book, you will get an idea of the concept"),
    ("idle", "Ideally, meaning integrated development and learning "
             "environment"),
    ("after_install", "After installing Python, it can be ideally "
                      "available"),
    ("print_pakistan", "for example, print in parentheses, bracket open, "
                       "parentheses, Pakistan"),
    ("see_it_run", "if you run, then you will see Pakistan written on your "
                   "screen"),
    ("vs_code", "You can also use a coding environment like VS code"),
    ("for_the_exam", "But for the exam, the concept is more important than "
                     "the name of the tool"),
    ("write_and_run", "we have a code to write and run the facility"),

    # ------------------------------------- 3. an interpreted language
    ("interpreted_open", "Another thing you should remember is that Python "
                         "is an interpreted language"),
    ("generally", "Python is generally an interpreted language"),
    ("executes", "Interpreter executes Python instructions"),
    ("compiler", "Its important distinction is that compilers usually "
                 "translate the complete program"),
    ("interprets", "Interpreter interprets the instructions"),
    ("exam_asks", "If you are asked in the exam, what is an interpreter"),
    ("interpreter_def", "The answer is an interpreter is software that "
                        "translates and executes program instructions"),

    # ----------------------------------------------- 4. syntax and case
    ("syntax_open", "All right, so what is Python syntax"),
    ("grammar", "Grammar is syntax"),
    ("english_right", "The grammar rules of every language are correct in "
                      "English, I am a student"),
    ("english_wrong", "But the student M .I is incorrect"),
    ("rules_too", "The programming language also has rules"),
    ("print_correct", "For example, print hello is correct"),
    ("bracket_missing", "But if we take it like this, print hello and close "
                        "our brackets"),
    ("syntax_error", "It's called the syntax error"),
    ("syntax_def", "syntax is the set of rules that defines how statements "
                   "are written correctly"),
    ("case_open", "Important thing to Remember, Python is a case sensitive"),
    ("name_and_name", "If you write a name, Ali A's capital L I"),
    ("they_differ", "Python has no name or name variable"),
    ("print_capital", "In the same way, print, correct, but print with a "
                      "capital P"),

    # ---------------------------------------------------- 5. comments
    ("comment_open", "so what is the comment, comment programmers "
                     "explaination"),
    ("hash_sign", "Python comment is start, you know, pound sign, hash "
                  "sign"),
    ("comment_example", "this program displays a message print hello"),
    ("a_note", "So this is basically a note that you can read, some other "
               "programmer can read"),
    ("not_executed", "Python will not execute it, but the programmer will "
                     "understand the purpose of the code"),
    ("why_comment", "Now you will ask why the comments"),
    ("easier", "Comments code is easier to understand, easier to maintain"),
    ("comment_def", "A comment is explanatory text in a program"),

    # --------------------------------------------------- 6. variables
    ("var_open", "Alright, let's go to variables"),
    ("fundamental", "Now, the fundamental concept of programming is "
                    "variables"),
    ("a_box", "Suppose I have a box"),
    ("a_label", "Okay, I put a label on that box, marks"),
    ("storage_location", "So, in programming, you can consider the "
                         "variable as a name storage location"),
    ("marks_85", "Byton makes marks equals 85"),
    ("associated", "With marks, the value will be 85"),
    ("print_marks", "If I write print marks, the output will be 85"),
    ("can_change", "Variable can change"),
    ("look_at_the_name", "Look at the name"),
    ("marks_95", "If marks 95 and I do print marks, then it should be 95"),
    ("both_outputs", "If I do, the output should be 85 and 95"),
    ("value_changed", "So if I type my value change, 85 to 95"),

    # -------------------------------------------- 7. naming a variable
    ("naming_open", "So the name of the variable, now the name of the "
                    "variable can't be kept"),
    ("good_age", "It's age equals 15"),
    ("good_student", "Marks equals 19. Student underscore name Ali"),
    ("good_total", "Total marks for 15"),
    ("bad_digit", "its problematic example is if I give it 2 marks equal "
                  "90"),
    ("no_digits", "So variable name should not start from digits"),
    ("space_problem", "This page also creates problems"),
    ("use_underscore", "students space name, you will write stay student "
                       "underscore name"),
    ("meaningful", "Alright, so like using meaningful names"),
    ("x_450", "For example, I will write x equals 450"),
    ("meaning_unclear", "Sometimes it is valid, but the meaning is "
                        "unclear"),
    ("total_marks_450", "So instead of that, if I do this, total "
                        "underscore marks equals 450"),
    ("read_it_later", "Later, if you want can read it too"),

    # --------------------------------------------------- 8. data types
    ("types_open", "Now let's move on to data types"),
    ("four_basic", "Now we give different types of data to Python, "
                   "understand important basic data types"),
    ("integer", "Integer and int are whole numbers"),
    ("int_age", "Age is 15. 15 is an integer"),
    ("int_more", "The second example is 10, 200, minus 5, 0"),
    ("float_open", "What is in the float"),
    ("decimals", "Decimal numbers are there"),
    ("temperature", "Like your temperature, 36 .5, 28 .9"),
    ("float_example", "Example 3 .14, 0 .25"),
    ("string_open", "What is the string"),
    ("string_is_text", "The string is the text"),
    ("in_quotes", "This string is inside the court"),
    ("city_name", "What is the name of the city"),
    ("boolean_open", "Bullion is only of two basic values"),
    ("true_false", "True or false"),
    ("passed_true", "Example will be passed equals true"),
    ("quiz_open", "Now if you check something"),
    ("quiz_age", "Age equals 15. What is the type"),
    ("quiz_price", "Integer, right? Price equals 99 .5"),
    ("quiz_float", "What is this type? Float"),
    ("quiz_name", "Name Aisha. What is the type of this"),
    ("quiz_boolean", "Student equals true. What is the boolean"),

    # ------------------------------------------ 9. output with print()
    ("print_open", "Now, output with print"),
    ("display_it", "if you want to display something on the Python screen"),
    ("print_hello_again", "print, like I said, hello, it was a hello show "
                          "in the output"),
    ("print_a_variable", "it can print a variable too, like name equals"),
    ("name_prints_ali", "print name, output alie will come"),
    ("multiple_things", "but multiple things can also be displayed"),
    ("name_and_age", "for example, name equals alie age 15"),
    ("prints_ali_15", "so if I do it like print name age, then output will "
                      "be Ali 15"),
    ("quotes_matter", "Here the important name, but the print is in the "
                      "brackets"),
    ("not_the_same", "It's not the same"),
    ("literally", "The first one literally, if we do it without the first "
                  "one"),
    ("second_prints_value", "Second variable will print the value"),

    # ------------------------------------------- 10. input with input()
    ("input_open", "Now what is input with input"),
    ("values_inside", "We have to write values within the program"),
    ("from_the_user", "But you have to take value from the user"),
    ("input_name", "name equals input, enter your name"),
    ("user_types", "the user type will be Ibrahim"),
    ("now_stored", "Now Ibrahim is in the variable, it will be stored"),
    ("print_gives_it_back", "Then if you do print name, you will get "
                            "Ibrahim"),
    ("exam_concept", "And this is a very important exam concept"),
    ("returns_string", "the input of Python normally returns the input as a "
                       "string"),
    ("age_input", "for example age equals input, enter age"),
    ("treated_as_text", "If the user type 15, then Python initially it is "
                        "treated like text 15"),
    ("need_conversion", "For numeric calculation, you need conversions"),
    ("int_input", "For example, input enter H"),
    ("now_converted", "Now the integer is converted"),

    # ------------------------------------- 11. arithmetic operators
    ("arith_open", "Now let's look at Arthematic operations"),
    ("four_ops", "what are Python Arthematic Operators, Additions, "
                 "Subtraction, Multiplication and Division"),
    ("plus", "now we will do print 10 plus 5, the output will be 15"),
    ("minus", "if we print 10 minus 5, the output will be 5"),
    ("times", "now if we print 10 times 5, the output 50 comes"),
    ("divide", "Print divided by 5 will be output 2"),
    ("often_confused", "but some of the Python operators students "
                       "frequently confuse"),
    ("floor_open", "Okay, now just what happened to the floor division"),
    ("floor_example", "Okay now print 10 2 lines to divide divided by 3"),
    ("floor_answer", "What is the output? 3"),
    ("normal_division", "What is the normal division"),
    ("three_point_three", "10 divided by 3 approximately 3 .333"),
    ("floor_gives_three", "So, if you want to do a floor division, then "
                          "you will get 3"),
    ("model_paper", "So, in the current Punjab board model paper, MCQ has "
                    "been given the same concept"),
    ("modulus_open", "After that, the modulus percentage is given, the "
                     "modulus remainder is given"),
    ("mod_example", "print 10 model is 3 so 10 divided by 3"),
    ("remainder_one", "remind a remainder 1 right so output would be 1"),
    ("exponent_open", "or exponentiation kiya uti power ki liye 2 stars"),
    ("two_cubed", "For example, 2 to the power 3 means 2 to the power 3"),
    ("output_eight", "The output will be 8"),
    ("mcq_question", "This is an important MCQ question"),
    ("which_operator", "Which operator is used for exponentiation in "
                       "Python"),
    ("answer_stars", "The answer will be 2 stars"),
    ("papers_test_it", "Backtest current model papers specifically test "
                       "this"),

    # ------------------------------------------- 12. comparing values
    ("rel_open", "Okay, what are the relational operators"),
    ("compare_two", "Relational operators compare two values"),
    ("true_or_false", "Results are usually true or false"),
    ("five_gt_three", "Example is greater than three"),
    ("result_true", "Results are true"),
    ("six_operators", "Greater than, less than, greater than or equal to, "
                      "less than or equal to"),
    ("eq_vs_eqeq", "Equal or double equal different"),
    ("eq_assigns", "Equal means assignment"),
    ("eqeq_compares", "Double equal means comparison"),
    ("age_eqeq_15", "Example age equal equal 15"),
    ("it_asks", "The question is age equal to 15"),
    ("is_this_person", "Is this person 15"),

    # ---------------------------------------- 13. assignment operators
    ("assign_open", "Okay. Assignment operators"),
    ("x_is_five", "you say I'm gonna x equals five"),
    ("x_plus_two", "suppose x equals five x equals x plus two"),
    ("x_becomes_seven", "now x becomes seven"),
    ("shorten_it", "so python shorten yoga x plus equal two"),
    ("same_idea", "all right same basic idea"),
    ("other_examples", "other examples would be x minus equals on two x "
                       "times equals on two"),
    ("mcq_plus_equal", "so important mcql concept what does plus equal "
                       "sign do"),
    ("adds_and_assigns", "adds a value and assign the result back to the "
                         "variable"),

    # ------------------------------------------- 14. logical operators
    ("logic_open", "all right logical operators"),
    ("three_logical", "what are python's three important logical operators "
                      "and or not"),
    ("and_needs_both", "and what they do both conditions should be true"),
    ("and_true", "for example 5 is greater than 3 and 10 is greater than 2 "
                 "both true"),
    ("and_false", "but 5 is greater than 3 and 2 is greater than 2 one "
                  "false"),
    ("will_be_false", "right it will be false"),
    ("and_rule", "memory rule and equals two"),
    ("or_needs_one", "or at least one condition true"),
    ("or_example", "so five is greater than two or two is greater than "
                   "ten"),
    ("or_true", "first one is true right the result can be true"),

    # ----------------------------------------- 15. order of operations
    ("prec_open", "Now let's see what is the operative precedence"),
    ("two_plus_three", "suppose 2 plus 3 multiplied by 4"),
    ("not_twenty", "then what is the answer, 20 right, no"),
    ("times_first", "multiplication first is 3 times 4 equals what, 12"),
    ("then_add", "then 12 plus 2 is what"),
    ("fourteen", "The answer is 14"),
    ("brackets_control", "So parenthesis is a priority control"),
    ("brackets_first", "If you are 2 plus 3, you know, brackets, now it "
                       "times 4"),
    ("now_twenty", "Now, 5 times 4 is 40 is 20"),
    ("high_priority", "Example principle cat parenthesis have very high "
                      "priority"),
    ("power_higher", "Exponentiation also has higher precedence than "
                     "normal multiplication and addition"),
    ("best_habit", "Alright, best programming habit"),
    ("use_brackets", "Other expression confusing or parentheses use "
                     "correct"),
    ("readable_code", "Code readable be over or mistakes become only "
                      "archer thing"),

    # ------------------------------------------ 16. a complete program
    ("program_open", "I'll get program complete everything combined"),
    ("line_name", "Name equals input. Enter your name"),
    ("line_marks", "Marks one equals integer input for enter first mark"),
    ("line_total", "Total is marks one plus mark two"),
    ("line_print", "Now print a student name, print total marks"),
    ("walk_name", "straight name equals input user's name"),
    ("walk_convert", "then marks one number let's say or integer may "
                     "convert"),
    ("walk_total", "so total marks how to get total equals marks one plus "
                   "mark two"),
    ("walk_print", "finally I'm going to print output"),
    ("ipo", "is programming key input processing and up"),
    ("ipo_input", "input care name marks one marks two"),

    # ---------------------------------------------- 17. exam questions
    ("exam_open", "So, what is Python"),
    ("q1_answer", "Python is a high level interpreted programming language "
                  "with simple and readable syntax"),
    ("q2_syntax", "What is syntax? Syntax is a set of rules that "
                  "determines"),
    ("q3_variable", "What is variable? Answer, a variable is a name "
                    "location or identifier"),
    ("q4_input", "What does input bracket return by default"),
    ("q4_answer", "Answer a string"),
    ("q5_equals", "Difference between equal and equal equal"),
    ("q5_answer", "Answer equal is the assignment operator"),
    ("q6_floor", "What is the output? Print 10 backslash backslash 3"),
    ("q6_answer", "answer will be three"),
    ("q7_modulus", "What is the output print divided by a person of three"),
    ("q8_power", "Which operator represents exponentiation"),
    ("q8_answer", "Answer is a star star"),
    ("q9_logic", "Question number nine, what is the result of five is "
                 "greater than three"),
    ("q9_first", "first five is greater than three is true"),
    ("q9_second", "second two is great is smaller than one is false"),
    ("q9_answer", "true and false right so false"),

    # ------------------------------------------------ 18. recap, close
    ("recap_open", "all right final recap"),
    ("recap_python", "python high -level interpreted programming language"),
    ("recap_syntax", "syntax The rules of programming language are"),
    ("recap_variable", "variable, data is stored"),
    ("recap_types", "data type tells us the type of data"),
    ("recap_input", "What is input? It takes data from the user"),
    ("recap_output", "What is output? It displays the result"),
    ("recap_operators", "Operators have data for calculation or "
                        "comparison"),
    ("must_practise", "And the most important programming can only be seen "
                      "and not learned"),
    ("run_it_yourself", "You have to run the code on your own"),
    ("not_scared", "So after today, we don't have to be scared of Python"),
    ("instructing", "We have started giving instructions to the computer "
                    "from Python"),
    ("next_chapter", "So what will we do next lecture in chapter 4"),
    ("control_structures", "Control structures in Python, where we will "
                           "learn how to make computer decisions"),
    ("homework", "I am giving you my homework, please complete it before "
                 "the next class"),
]

NOTE = ("Punjab Board Class 10 Computer Science Chapter 3: Introduction "
        "to Python Programming. One live take; the loops at 588s and "
        "1178s repaired, the question time at the end cut. Anchors "
        "copied from the transcript, mis-hearings and all.")

if __name__ == "__main__":
    build("PB10-python", "pb.python_intro", BEATS, "PB10-python", NOTE)
