---
scene: cs.boolean_logic
---

<!-- Cambridge O Level 2210 Chapter 10: Boolean Logic. One take, trimmed at both ends only. Anchors copied from the transcript, mis-hearings and all. -->

[[beat:open]] Hey guys, welcome to chapter 10 of Cambridge O -Level Computer Science,
2210. [[beat:about]] This chapter is about Boolean logic, using binary values to
represent conditions and make decisions. [[beat:youll_learn]] You'll learn the six
logic gates and the syllabus and complete truth tables, okay? [[beat:evaluate]]
Evaluate logic expressions and translate between a problem statement and expression, a
circuit and a truth table. [[beat:key_accuracy]] The key to accuracy is to walk
through one gate at a time, okay? [[beat:dont_guess]] Don't try to guess the final
answer in one mental step. [[beat:biggest_mistake]] That's the biggest mistakes my
students make and I need them to overcome that trap. Okay, alright so let's start.
[[beat:two_states]] A Boolean value is one of two possible states. [[beat:zero_one]]
It can be represented as zero or one or as false or true [[beat:gate_applies]] a logic
gate applies to a rule to one or more inputs and produces a single output
[[beat:not_one_input]] the not gate has one input okay [[beat:others_two]] every other
gate in the syllabus uses two inputs [[beat:bubble]] a small bubble on the output of a
logic gates symbol means that the output is inverted, okay? [[beat:applies_not]] In
other words, the gate applies not to its result. [[beat:nand_is]] NAND means AND gate
follows by NOT. [[beat:nor_is]] NOR means an OR gate followed by NOT. [[beat:xor_is]]
And XOR is also called EOR. [[beat:different]] It produces one when it's, when it's
two inputs are different, either or XOR, okay? It produces one when it's two inputs
are different, right? [[beat:define_each]] So let's define each gate clearly, alright?
[[beat:not_reverses]] A not gate reverses its inputs, okay? It reverses its input.
[[beat:not_zero_one]] So if the input is zero, the output is one.
[[beat:not_one_zero]] If the input is 1, the output is 0, [[beat:and_gate]] and AND
gate produces 1, only when both inputs are 1. [[beat:all_conditions]] Think of AND as
requiring all the conditions to be true, [[beat:or_gate]] and OR gate produces 1, when
at least 1 input is 1. [[beat:or_both_zero]] If both inputs are 0, the output is 0.
[[beat:nand_gate]] Let's go to the NAND gate, right? [[beat:nand_opposite]] Nan
produces the opposite of an AND gate, all right? [[beat:nand_zero]] It produces zero
only when both inputs are one [[beat:nor_gate]] and then NOR produces the opposite of
an OR, okay? [[beat:nor_one]] It produces only one, only when both inputs are zero,
all right? [[beat:xor_gate]] XOR or EOR produces one when it's two inputs are
different, either or, right? [[beat:exactly_one]] For two inputs, that means exactly
one input is one. [[beat:same_zero]] If both inputs are the same, the output is zero.
This is extremely important to remember. [[beat:pause_it]] You may want to pause it,
remind it, listen to it a couple of times. [[beat:truth_open]] Now let's go to the
truth table. [[beat:lists_every]] A truth table lists every possible combination of
inputs that shows the output for each one. [[beat:four_conditions]] For two inputs
three there are four conditions okay [[beat:four_rows]] for two inputs there are four
conditions zero zero zero one one zero and one one [[beat:eight]] for three inputs
there are eight combinations right [[beat:counting_order]] and you can list them in
binary counting order so So let, you know, not our master, okay, [[beat:rows_spoken]]
0, 0, 0, 0, 0, 1, 0, 1, 0, 1, [[beat:rows_more]] 1, 0, 0, 1, 0, 1, and then 1, 1, 0
and 1, 1, 1, right. [[beat:common_mistake]] A common mistake is to skip a row or
repeat one. [[beat:use_order]] Use the countering order every time, okay.
[[beat:compare_open]] So let's compare OR and XOR because they are often confused,
right? [[beat:zero_one_both]] If the inputs are 0 and 1, both OR and XOR produce 1,
okay? [[beat:one_zero_both]] If the inputs are 1 and 0, both also produce 1.
[[beat:both_one_or]] But if both inputs are 1 OR produces 1 because at least one input
is 1, right? [[beat:xor_zero]] XOR produces 0 because the inputs are not different.
[[beat:do_you_get]] Do you get it? [[beat:repeat_one_zero]] if the inputs are one and
zero, both OR and XOR will produce one. [[beat:repeat_both]] But if both inputs are
one OR produces one, because at least one input is true, right? [[beat:repeat_xor]]
XOR produces zero because the inputs are not different. [[beat:remember_or]] So
remember, OR means one or more inputs are one, [[beat:remember_xor]] XOR means the
inputs are different. [[beat:with_two]] With two inputs, XOR means exactly one input
is one. It sets? Perfect. [[beat:expr_open]] The logic expression describes how gates
and inputs are combined. [[beat:brackets_show]] Brackets show the order of operations.
For example, [[beat:example_expr]] the expression, you know, A or B, then and with C
[[beat:written_with]] is written with A or B inside brackets followed by and C right.
[[beat:evaluated_first]] The brackets tell us that A or B is evaluated first.
[[beat:another_expr]] Another expression might say not of A and B right.
[[beat:inverted]] If the brackets from A and B, the end result that is inverted okay.
You see how why that would be? [[beat:always_pay]] Always pay attention to the
brackets. [[beat:define_order]] They define the order in which the expression is
evaluated. [[beat:walk_through]] Alright, let's walk through an example, okay?
[[beat:suppose_x]] Suppose x equals a or b and not c. [[beat:the_expression]] The
expression is x equals open bracket a or b close bracket and not c, right?
[[beat:now_use]] Now use the inputs a equals 0, b equals 1 and c equals 0, right?
[[beat:first_or]] So first evaluate a or b, 0 or 1 produces 1, right?
[[beat:next_not]] Next, evaluate not C. C is 0, so not C is 1. [[beat:finally_and]]
Finally, those two intermediate results, 1 and 1 produces 1. [[beat:therefore_x]]
Therefore, X is 1. [[beat:not_jump]] Notice that we did not jump straight to the
answer, right? [[beat:each_part]] We calculated each part in order. That is the best
practice. That is the way to do it. If you don't want to be making silly mistakes, an
exam, right? Even when you know the answer, [[beat:lose_marks]] the best of the
students, they lose marks because they're rushed to the answer. They think they can do
everything mentally, right? All right. [[beat:circuits_open]] The same method works
for circus. [[beat:start_inputs]] Start with this input values, right?
[[beat:first_gate]] Find the output of the first gate. [[beat:treat_output]] Treat
that output as an input to the next gate, okay? [[beat:continue_until]] Continue until
you reach the final output. [[beat:intermediate_col]] If a circuit contains several
gates, create an intermediate column or write down each gate output. For example,
[[beat:name_p]] if the first gate calculates A or B, give that result a name such as
B. [[beat:name_q]] If another gate calculates not C, call that result Q.
[[beat:final_gate]] Then calculate the final gate using p and q. [[beat:easier_check]]
Intermediate results make your working easier to check and reduce mistakes.
[[beat:table_open]] Now let's complete a truth table from an expression with three
inputs. [[beat:consider_x]] Consider x equals a and b or not c. [[beat:eight_rows]] So
we have three inputs, right? So we need eight rows, right? [[beat:columns_abc]] First
make columns a, a, b and c, okay? [[beat:column_p]] Then add an intermediate column
for p where p equals a and b. [[beat:column_q]] Add another intermediate column for q
where q equals not c. [[beat:column_x]] Finally, add a column for x, where x equals p
or q. [[beat:first_row]] For the first row, a, b and c are all zero, right? p is zero
and [[beat:p_zero]] p is zero and zero, which gives it zero. [[beat:q_one]] q is not
zero which gives one right [[beat:x_one]] x is zero or one which gives us one
[[beat:next_row]] for the next row a and b are zero while c is one [[beat:p_still]] so
p is still zero [[beat:q_zero]] q is not one which gives zero right [[beat:x_zero]] x
is zero or zero so that i'll put zero [[beat:continue_rows]] continue the same way for
every row okay the [[beat:show_exactly]] The intermediate columns show exactly how
each output is calculated. Get it? All right. [[beat:identify_open]] Truth tables also
help us identify gays, all right? [[beat:xor_pattern]] For two inputs in the standard
row order, the XOR outputs a 0, 1, 1, 0. [[beat:pattern_tells]] That pattern tells us
the output is 1 when the inputs are different. [[beat:and_final_row]] The AND gate has
an output of 1 only on the final row. When both inputs are 1, [[beat:or_first_row]]
the OR gate has an output of 0. Only on the first row, when both inputs are 0
[[beat:nand_nor_invert]] and AND or NOR are inversions of those results. When, of
course, that gives you a trick table, right? And [[beat:compare_defs]] ask you to
identify a gate, compare the output pattern with the gate definitions. All right,
[[beat:translate_open]] let's translate a problem statement into an expression and
then into a circuit. [[beat:alarm]] Imagine an alarm sounds when the door is open and
the system is armed, okay? [[beat:or_smoke]] Or when smoke is detected.
[[beat:define_d]] Define D as door open, define A as system arm, define S as a smoke
detector. [[beat:first_condition]] The first condition requires both the door to be
open and the system to be on. [[beat:d_and_ar]] That part is D and AR.
[[beat:word_or]] The word or connects that condition to smoke being detected.
[[beat:full_expression]] So the full expression is D and AR or S.
[[beat:using_brackets]] Using brackets we write open bracket D and AR. Close bracket
or S. [[beat:draw_circuit]] To draw the circuit, connect D and AR to an AND gate,
[[beat:then_or]] then connect the output of the F that AND gate and S to an OR gate.
[[beat:alarm_signal]] The output of the OR gate is the alarm signal.
[[beat:same_order]] The circuit follows the expression in the same order.
[[beat:watch_words]] When translating a statement watch for words that signal Boolean
operations [[beat:both_and]] both or and usually indicates and [[beat:at_least]] at
least one usually indicates or [[beat:not_is_not]] nor or is not indicates inversion
[[beat:exactly_one_xor]] exactly one for two inputs indicates or xor for the alarmist
statement [[beat:forms_one]] the door is open and the system is armed forms one
condition [[beat:connected_or]] This mode condition is connected using OR.
[[beat:parentheses]] Parentheses make it clear that the AND condition is evaluated
before the OR operations. We use brackets to show the intended grouping.
[[beat:dont_rely]] Do not rely on the reader to guess your intended order.
[[beat:convert_open]] A circuit can also be converted into an expression.
[[beat:name_each]] Start at the inputs and name the output of each gate.
[[beat:a_xor_b]] If A and B enter an XOR gate, write A XOR B. [[beat:enters_and]] If
that result then enters an AND gate with C, [[beat:full_is]] the full expression is
open bracket A XOR B, close bracket ANSI. [[beat:brackets_show_xor]] The brackets show
that the XOR operation happens first [[beat:same_circuit_table]] to complete a truth
table for the same circuit calculate the XOR result in an intermediate column.
[[beat:then_final]] Then use the intermediate result and see to calculate the final
and output [[beat:one_at_a_time]] again one gate at a time. Okay [[beat:with_me]] Are
you with me? If not pause, rewind, listen again. [[beat:table_to_expr]] You can also
use a truth table to help form an expression Okay, [[beat:rows_output_one]] first look
at the roads where the output is one. [[beat:may_match]] For a simple two -input gate
the pattern may match a familiar gate [[beat:is_and]] if the output is only is one
only when both inputs are one the gate the gate is and [[beat:is_or]] if the output is
zero only when both inputs are zero the gate is or [[beat:is_xor]] if the output is
one when the inputs differ the gate is XOR [[beat:is_nand]] if the pattern is the
inverse of and or or it may be an and NAND or NOR. For example, to tables, I mean more
complex tables, [[beat:several_circuits]] there may be several possible circuits that
produce the same results. [[beat:follow_form]] Follow the form the question request.
[[beat:asks_expression]] If it asks for an expression, write an expression.
[[beat:asks_circuit]] If it asks for a circuit, draw the circuit using standard
symbols. [[beat:method_open]] Here is a reliable method for Boolean logic exam
questions. [[beat:label_every]] First, label every input and the final output.
[[beat:write_expression]] Next, write or copy the expression carefully, including its
brackets. [[beat:one_column]] Then create one intermediate variable or truth table
call for each gate. [[beat:list_combinations]] List all input combinations and binary
counting over. [[beat:calculate_one]] Calculate one gate at a time following the
circuit expression from inputs toward the final output. [[beat:check_final]] Check the
final output against the gate definition or the problem state.
[[beat:standard_symbols]] When drawing a circuit, use standard symbols and connect the
gates in the order shown by expression. [[beat:works_for_all]] This method works for
truth -regal expressions and circuits. [[beat:recap_open]] Let's recap chapter 10.
[[beat:r_values]] Boolean values are 0 and 1 or false and true. [[beat:r_not]] not
reverses one output [[beat:r_and]] and produces one only when both inputs are one
[[beat:r_or]] or produces one when at least one input is one [[beat:r_nand_nor]] man
and nor invert the outputs of and and or okay [[beat:r_xor]] so our EOR produces one
when it's two inputs are different [[beat:r_tables]] with tables list every possible
input combination Okay. [[beat:r_expressions]] Expressions use brackets to make the
order of operations clear. [[beat:r_circuits]] Circuits should follow the expression
and problem statement. [[beat:r_intermediate]] And intermediate columns help you
calculate multigate results accurately. [[beat:exam_open]] So when answering exam
questions, make the logic visible in your work. [[beat:no_jump]] Do not evaluate a
multigate circuit in one jump. [[beat:list_all]] List all input combinations,
[[beat:use_column]] use an intermediate column for each gate, and
[[beat:check_wording]] check whether the wording means and or not or exactly one. And
below, [[beat:before_submit]] before you submit a circuit, make sure the gates are
connected in the correct order. [[beat:much_easier]] Bullion logic becomes much easier
when you follow the same careful method every time. Alright guys, so [[beat:workbook]]
if you've watched all the 10 chapters, I'm assuming that you're following my workbook
for all -level Cambridge 22 -ton exam prep, [[beat:scan_code]] there's a scan code in
it after you purchase it. [[beat:portal]] Scan that code, it will bring you to a
portal where you have practice questions, pass your questions and possible questions
that you may see in the exam. [[beat:guest_paper]] These are kind of a guest paper,
very powerful. And if you get stuck anywhere, there's a video showing you also,
[[beat:whatsapp]] if you get stuck, you can actually WhatsApp me for support.
[[beat:close]] I'll see you guys in our forum and academy .thedigitaltheatre .net.
Thank you.
