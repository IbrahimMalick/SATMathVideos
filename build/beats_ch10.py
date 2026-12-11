"""Beat placement for Chapter 10, Boolean Logic.

Run from the repo root:

    python build/beats_ch10.py

One clean take. The only edit is the room at each end -- 7.7 seconds
before his first word and 6.3 after his last:

    python build/transcribe.py audio/CH10-boolean-raw.m4a \\
        --model small --language en
    python build/segment.py audio/CH10-boolean-raw.words.json \\
        --audio audio/CH10-boolean-raw.m4a \\
        --cut CH10-boolean="Hey guys welcome to chapter 10 of Cambridge \\
O -Level Computer Science" --pad 0.5

That leaves audio/CH10-boolean.m4a, 1037.4 seconds of 2197 words.

``build/repair_loops.find_loops`` reports three runs -- "zero" three
times at 219.9, "0," five times at 236.3, "1," three times at 248.4 --
and none of them is repaired. They are him reading the eight rows of a
three-input truth table out loud, which is the one thing this chapter
asks a student to do without skipping a row. A repair pass would delete
the lesson.

Anchors are copied from the transcript as it came out, mis-hearings and
all, never from the written script. The transcriber heard "walk through
one gate at a time" for work through, "the six logic gates and the
syllabus" for in, "a logic gate applies to a rule" for applies a rule,
"Nan" for NAND and "man and nor" for NAND and NOR, "the countering
order" for counting, "It sets?" for Is that set, "If the brackets from
A and B" for surround, "works for circus" for circuits, "a name such as
B" where he means P, "identify gays" for gates, "close bracket ANSI"
for AND C, "look at the roads" for rows, "truth table call" for column,
"binary counting over" for order, "truth -regal expressions" for truth
tables, "not reverses one output" for one input, and "with tables list
every possible input combination" for truth tables. A phrase corrected
to the script would not be in the audio.

Two things he says are worth a beat of their own because they are not
in the script: that rushing to the answer is where his best students
lose marks, and the invitation to pause and listen again. Both are the
kind of line a reveal should land on rather than sit through.

The closing URL is the one place the screen does not follow the
transcript. He says his portal's address and the transcriber heard
"academy.thedigitaltheatre.net"; the uploaded summary repeats it as
"thedigitaltheater.net". Neither resolves. academy.thedigitaltutor.net
does, as does the thedigitaltutor.net he gives in the AWS video, so the
card prints that. A URL on screen has to be the one that works.
"""

from mkbeats import build

BEATS = [
    # ------------------------------------------------------- 0. opening
    ("open", "Hey guys welcome to chapter 10 of Cambridge O -Level "
             "Computer Science"),
    ("about", "This chapter is about Boolean logic using binary values to "
              "represent conditions"),
    ("youll_learn", "You'll learn the six logic gates and the syllabus and "
                    "complete truth tables"),
    ("evaluate", "Evaluate logic expressions and translate between a "
                 "problem statement and expression"),
    ("key_accuracy", "The key to accuracy is to walk through one gate at a "
                     "time"),
    ("dont_guess", "Don't try to guess the final answer in one mental "
                   "step"),
    ("biggest_mistake", "That's the biggest mistakes my students make"),

    # --------------------------------------- 1. Boolean values and gates
    ("two_states", "A Boolean value is one of two possible states"),
    ("zero_one", "It can be represented as zero or one or as false or "
                 "true"),
    ("gate_applies", "a logic gate applies to a rule to one or more inputs "
                     "and produces a single output"),
    ("not_one_input", "the not gate has one input"),
    ("others_two", "every other gate in the syllabus uses two inputs"),
    ("bubble", "a small bubble on the output of a logic gates symbol means "
               "that the output is inverted"),
    ("applies_not", "In other words the gate applies not to its result"),
    ("nand_is", "NAND means AND gate follows by NOT"),
    ("nor_is", "NOR means an OR gate followed by NOT"),
    ("xor_is", "And XOR is also called EOR"),
    ("different", "It produces one when it's when it's two inputs are "
                  "different"),

    # --------------------------------------------------- 2. the six gates
    ("define_each", "So let's define each gate clearly"),
    ("not_reverses", "A not gate reverses its inputs"),
    ("not_zero_one", "So if the input is zero the output is one"),
    ("not_one_zero", "If the input is 1 the output is 0"),
    ("and_gate", "and AND gate produces 1 only when both inputs are 1"),
    ("all_conditions", "Think of AND as requiring all the conditions to be "
                       "true"),
    ("or_gate", "and OR gate produces 1 when at least 1 input is 1"),
    ("or_both_zero", "If both inputs are 0 the output is 0"),
    ("nand_gate", "Let's go to the NAND gate"),
    ("nand_opposite", "Nan produces the opposite of an AND gate"),
    ("nand_zero", "It produces zero only when both inputs are one"),
    ("nor_gate", "and then NOR produces the opposite of an OR"),
    ("nor_one", "It produces only one only when both inputs are zero"),
    ("xor_gate", "XOR or EOR produces one when it's two inputs are "
                 "different either or"),
    ("exactly_one", "For two inputs that means exactly one input is one"),
    ("same_zero", "If both inputs are the same the output is zero"),
    ("pause_it", "You may want to pause it remind it listen to it a couple "
                 "of times"),

    # ------------------------------------------------- 3. truth tables
    ("truth_open", "Now let's go to the truth table"),
    ("lists_every", "A truth table lists every possible combination of "
                    "inputs"),
    ("four_conditions", "For two inputs three there are four conditions"),
    ("four_rows", "for two inputs there are four conditions zero zero zero "
                  "one one zero and one one"),
    ("eight", "for three inputs there are eight combinations"),
    ("counting_order", "and you can list them in binary counting order"),
    ("rows_spoken", "0, 0, 0, 0, 0, 1, 0, 1, 0, 1,"),
    ("rows_more", "1, 0, 0, 1, 0, 1, and then 1, 1, 0 and 1, 1, 1"),
    ("common_mistake", "A common mistake is to skip a row or repeat one"),
    ("use_order", "Use the countering order every time"),

    # ------------------------------------------------- 4. OR against XOR
    ("compare_open", "So let's compare OR and XOR because they are often "
                     "confused"),
    ("zero_one_both", "If the inputs are 0 and 1 both OR and XOR produce "
                      "1"),
    ("one_zero_both", "If the inputs are 1 and 0 both also produce 1"),
    ("both_one_or", "But if both inputs are 1 OR produces 1 because at "
                    "least one input is 1"),
    ("xor_zero", "XOR produces 0 because the inputs are not different"),
    ("do_you_get", "Do you get it"),
    ("repeat_one_zero", "if the inputs are one and zero both OR and XOR "
                        "will produce one"),
    ("repeat_both", "But if both inputs are one OR produces one because at "
                    "least one input is true"),
    ("repeat_xor", "XOR produces zero because the inputs are not "
                   "different"),
    ("remember_or", "So remember OR means one or more inputs are one"),
    ("remember_xor", "XOR means the inputs are different"),
    ("with_two", "With two inputs XOR means exactly one input is one"),

    # ------------------------------------------ 5. expressions and brackets
    ("expr_open", "The logic expression describes how gates and inputs are "
                  "combined"),
    ("brackets_show", "Brackets show the order of operations"),
    ("example_expr", "the expression you know A or B then and with C"),
    ("written_with", "is written with A or B inside brackets followed by "
                     "and C"),
    ("evaluated_first", "The brackets tell us that A or B is evaluated "
                        "first"),
    ("another_expr", "Another expression might say not of A and B"),
    ("inverted", "If the brackets from A and B the end result that is "
                 "inverted"),
    ("always_pay", "Always pay attention to the brackets"),
    ("define_order", "They define the order in which the expression is "
                     "evaluated"),

    # ---------------------------------------------- 6. the worked example
    ("walk_through", "Alright let's walk through an example"),
    ("suppose_x", "Suppose x equals a or b and not c"),
    ("the_expression", "The expression is x equals open bracket a or b "
                       "close bracket and not c"),
    ("now_use", "Now use the inputs a equals 0 b equals 1 and c equals 0"),
    ("first_or", "So first evaluate a or b 0 or 1 produces 1"),
    ("next_not", "Next evaluate not C C is 0 so not C is 1"),
    ("finally_and", "Finally those two intermediate results 1 and 1 "
                    "produces 1"),
    ("therefore_x", "Therefore X is 1"),
    ("not_jump", "Notice that we did not jump straight to the answer"),
    ("each_part", "We calculated each part in order"),
    ("lose_marks", "the best of the students they lose marks because "
                   "they're rushed to the answer"),

    # ------------------------------------------ 7. circuits, gate by gate
    ("circuits_open", "The same method works for circus"),
    ("start_inputs", "Start with this input values"),
    ("first_gate", "Find the output of the first gate"),
    ("treat_output", "Treat that output as an input to the next gate"),
    ("continue_until", "Continue until you reach the final output"),
    ("intermediate_col", "If a circuit contains several gates create an "
                         "intermediate column"),
    ("name_p", "if the first gate calculates A or B give that result a "
               "name such as B"),
    ("name_q", "If another gate calculates not C call that result Q"),
    ("final_gate", "Then calculate the final gate using p and q"),
    ("easier_check", "Intermediate results make your working easier to "
                     "check and reduce mistakes"),

    # --------------------------------------- 8. a three-input truth table
    ("table_open", "Now let's complete a truth table from an expression "
                   "with three inputs"),
    ("consider_x", "Consider x equals a and b or not c"),
    ("eight_rows", "So we have three inputs right So we need eight rows"),
    ("columns_abc", "First make columns a a b and c"),
    ("column_p", "Then add an intermediate column for p where p equals a "
                 "and b"),
    ("column_q", "Add another intermediate column for q where q equals not "
                 "c"),
    ("column_x", "Finally add a column for x where x equals p or q"),
    ("first_row", "For the first row a b and c are all zero"),
    ("p_zero", "p is zero and zero which gives it zero"),
    ("q_one", "q is not zero which gives one"),
    ("x_one", "x is zero or one which gives us one"),
    ("next_row", "for the next row a and b are zero while c is one"),
    ("p_still", "so p is still zero"),
    ("q_zero", "q is not one which gives zero"),
    ("x_zero", "x is zero or zero so that i'll put zero"),
    ("continue_rows", "continue the same way for every row"),
    ("show_exactly", "The intermediate columns show exactly how each "
                     "output is calculated"),

    # ------------------------------------------- 9. identifying the gate
    ("identify_open", "Truth tables also help us identify gays"),
    ("xor_pattern", "For two inputs in the standard row order the XOR "
                    "outputs a 0, 1, 1, 0"),
    ("pattern_tells", "That pattern tells us the output is 1 when the "
                      "inputs are different"),
    ("and_final_row", "The AND gate has an output of 1 only on the final "
                      "row"),
    ("or_first_row", "the OR gate has an output of 0 Only on the first "
                     "row"),
    ("nand_nor_invert", "and AND or NOR are inversions of those results"),
    ("compare_defs", "ask you to identify a gate compare the output "
                     "pattern with the gate definitions"),

    # ---------------------------------- 10. statement, expression, circuit
    ("translate_open", "let's translate a problem statement into an "
                       "expression and then into a circuit"),
    ("alarm", "Imagine an alarm sounds when the door is open and the "
              "system is armed"),
    ("or_smoke", "Or when smoke is detected"),
    ("define_d", "Define D as door open define A as system arm define S as "
                 "a smoke detector"),
    ("first_condition", "The first condition requires both the door to be "
                        "open and the system to be on"),
    ("d_and_ar", "That part is D and AR"),
    ("word_or", "The word or connects that condition to smoke being "
                "detected"),
    ("full_expression", "So the full expression is D and AR or S"),
    ("using_brackets", "Using brackets we write open bracket D and AR "
                       "Close bracket or S"),
    ("draw_circuit", "To draw the circuit connect D and AR to an AND "
                     "gate"),
    ("then_or", "then connect the output of the F that AND gate and S to "
                "an OR gate"),
    ("alarm_signal", "The output of the OR gate is the alarm signal"),
    ("same_order", "The circuit follows the expression in the same order"),
    ("watch_words", "When translating a statement watch for words that "
                    "signal Boolean operations"),
    ("both_and", "both or and usually indicates and"),
    ("at_least", "at least one usually indicates or"),
    ("not_is_not", "nor or is not indicates inversion"),
    ("exactly_one_xor", "exactly one for two inputs indicates or xor"),
    ("forms_one", "the door is open and the system is armed forms one "
                  "condition"),
    ("connected_or", "This mode condition is connected using OR"),
    ("parentheses", "Parentheses make it clear that the AND condition is "
                    "evaluated before the OR"),
    ("dont_rely", "Do not rely on the reader to guess your intended "
                  "order"),

    # ------------------------------------------- 11. circuit to expression
    ("convert_open", "A circuit can also be converted into an expression"),
    ("name_each", "Start at the inputs and name the output of each gate"),
    ("a_xor_b", "If A and B enter an XOR gate write A XOR B"),
    ("enters_and", "If that result then enters an AND gate with C"),
    ("full_is", "the full expression is open bracket A XOR B close bracket "
                "ANSI"),
    ("brackets_show_xor", "The brackets show that the XOR operation "
                          "happens first"),
    ("same_circuit_table", "to complete a truth table for the same circuit "
                           "calculate the XOR result in an intermediate "
                           "column"),
    ("then_final", "Then use the intermediate result and see to calculate "
                   "the final and output"),
    ("one_at_a_time", "again one gate at a time"),
    ("with_me", "Are you with me If not pause rewind listen again"),

    # --------------------------------------------- 12. table to expression
    ("table_to_expr", "You can also use a truth table to help form an "
                      "expression"),
    ("rows_output_one", "first look at the roads where the output is one"),
    ("may_match", "For a simple two -input gate the pattern may match a "
                  "familiar gate"),
    ("is_and", "if the output is only is one only when both inputs are one "
               "the gate the gate is and"),
    ("is_or", "if the output is zero only when both inputs are zero the "
              "gate is or"),
    ("is_xor", "if the output is one when the inputs differ the gate is "
               "XOR"),
    ("is_nand", "if the pattern is the inverse of and or or it may be an "
                "and NAND or NOR"),
    ("several_circuits", "there may be several possible circuits that "
                         "produce the same results"),
    ("follow_form", "Follow the form the question request"),
    ("asks_expression", "If it asks for an expression write an "
                        "expression"),
    ("asks_circuit", "If it asks for a circuit draw the circuit using "
                     "standard symbols"),

    # ------------------------------------------------------ 13. the method
    ("method_open", "Here is a reliable method for Boolean logic exam "
                    "questions"),
    ("label_every", "First label every input and the final output"),
    ("write_expression", "Next write or copy the expression carefully "
                         "including its brackets"),
    ("one_column", "Then create one intermediate variable or truth table "
                   "call for each gate"),
    ("list_combinations", "List all input combinations and binary counting "
                          "over"),
    ("calculate_one", "Calculate one gate at a time following the circuit "
                      "expression"),
    ("check_final", "Check the final output against the gate definition or "
                    "the problem state"),
    ("standard_symbols", "When drawing a circuit use standard symbols and "
                         "connect the gates in the order shown"),
    ("works_for_all", "This method works for truth -regal expressions and "
                      "circuits"),

    # ----------------------------------------------------------- 14. recap
    ("recap_open", "Let's recap chapter 10"),
    ("r_values", "Boolean values are 0 and 1 or false and true"),
    ("r_not", "not reverses one output"),
    ("r_and", "and produces one only when both inputs are one"),
    ("r_or", "or produces one when at least one input is one"),
    ("r_nand_nor", "man and nor invert the outputs of and and or"),
    ("r_xor", "so our EOR produces one when it's two inputs are "
              "different"),
    ("r_tables", "with tables list every possible input combination"),
    ("r_expressions", "Expressions use brackets to make the order of "
                      "operations clear"),
    ("r_circuits", "Circuits should follow the expression and problem "
                   "statement"),
    ("r_intermediate", "And intermediate columns help you calculate "
                       "multigate results accurately"),

    # --------------------------------------------------- 15. in the exam
    ("exam_open", "So when answering exam questions make the logic visible "
                  "in your work"),
    ("no_jump", "Do not evaluate a multigate circuit in one jump"),
    ("list_all", "List all input combinations"),
    ("use_column", "use an intermediate column for each gate"),
    ("check_wording", "check whether the wording means and or not or "
                      "exactly one"),
    ("before_submit", "before you submit a circuit make sure the gates are "
                      "connected in the correct order"),
    ("much_easier", "Bullion logic becomes much easier when you follow the "
                    "same careful method every time"),
    ("workbook", "if you've watched all the 10 chapters I'm assuming that "
                 "you're following my workbook"),
    ("scan_code", "there's a scan code in it after you purchase it"),
    ("portal", "Scan that code it will bring you to a portal where you "
               "have practice questions"),
    ("guest_paper", "These are kind of a guest paper very powerful"),
    ("whatsapp", "if you get stuck you can actually WhatsApp me for "
                 "support"),
    ("close", "I'll see you guys in our forum and academy"),
]

NOTE = ("Cambridge O Level 2210 Chapter 10: Boolean Logic. One take, "
        "trimmed at both ends only. Anchors copied from the transcript, "
        "mis-hearings and all.")

if __name__ == "__main__":
    build("CH10-boolean", "cs.boolean_logic", BEATS, "CH10-boolean", NOTE)
