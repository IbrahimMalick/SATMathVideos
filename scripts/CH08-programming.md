---
scene: cs.programming
---

<!-- Cambridge O Level 2210 Chapter 8: Programming. Anchors copied from the transcript, mis-hearings and all. -->

[[beat:open]] Chapter 8. Programming. Welcome to chapter 8 of Cambridge O -Level
Computer Science 221. Oh, in this chapter, [[beat:move_from]] we move from designing
algorithms to writing precise pseudocode. [[beat:we_work]] We'll work with data types,
variables, constants, input and output, [[beat:more_topics]] selection, loops,
operators, procedures, functions, arrays and files. [[beat:not_memorize]] The goal is
not to memorize isolated commands. [[beat:understand]] It is to understand how each
part of a program works and how to combine them into a complete solution.
[[beat:store_open]] A program needs places to store data. [[beat:variable_is]] A
variable is a named location whose value can change while the program runs. For
example, [[beat:score_example]] a variable called the score might store a student's
mark. [[beat:can_change]] Later the program can change that value.
[[beat:constant_is]] A constant is a name value that should not change during the
program. For example, [[beat:max_mark]] a program could define max mark as 100 and use
it whenever it checks the highest possible mark. [[beat:easier_update]] Using a
constant makes the program easier to update. If the maximum mark changes,
[[beat:one_place]] the programmer can change the constant in one place.
[[beat:types_open]] Cambridge pseudocode declares variables with a data type.
[[beat:integer]] An integer stores a whole number such as negative 7, 0 or 42.
[[beat:real]] A real stores a number that may have a fractional part, such as 3 .14.
[[beat:character]] A character stores one character, such as the letter A or a
question mark. [[beat:string_type]] A string stores a sequence of characters, such as
a name or a city. [[beat:boolean]] A boolean stores one of two logical values, true or
false, [[beat:choose_type]] choose the data type that matches the data.
[[beat:price_real]] A price with a fractional part might need a real.
[[beat:mark_integer]] A mark entered as a whole number might use an integer.
[[beat:attendance]] An attendance flag, such as present or absent, could be
represented as a Boolean. [[beat:ioa_open]] Programs receive input, display output,
and assign values to variables. [[beat:input_is]] Input brings data into the program.
[[beat:output_is]] Output displays information to the user, or sends is somewhere
else. [[beat:assign_is]] Assignment stores a value in a variable. In Cambridge
pseudocode, [[beat:left_arrow]] assignment is shown with a left arrow.
[[beat:say_gets]] When reading it aloud, you can say gets. For example,
[[beat:score_gets]] score gets 75 means that the value 75 is stored in the variable
score. [[beat:equals_different]] The equal sign has a different purpose in a
condition. [[beat:compares]] It compares values to check whether they are equal.
[[beat:remember_both]] So remember, the assignment arrow stores a value. The equals
sign compares values. [[beat:prompt_name]] A program may display a prompt, receive a
name as input, assign a value to a variable, and then display the name and value.
[[beat:basic_ops]] These are basic operations but they appear inside almost every
larger program. [[beat:select_open]] A program's instructions are organized using
sequence, selection, and iteration. [[beat:sequence_is]] Sequence means instructions
run in order. For example, [[beat:two_numbers]] a program might input two numbers, add
them, and output the result. [[beat:selection_is]] Selection allows the program to
choose between different actions. [[beat:if_tests]] An IF statement tests a condition.
[[beat:grade_a]] Suppose a mark of 80 or higher earns grade A. [[beat:checks_mark]]
The program checks whether mark is greater than or equal to 80. [[beat:if_true]] If
the condition is true, it assigns grade A. [[beat:otherwise]] Otherwise, it assigns
another result. [[beat:exact]] The condition must be exact. [[beat:too_vague]] Check
whether the mark is good is too vague. Check whether mark is greater than or equal to
80 [[beat:clear_test]] gives the computer a clear test. [[beat:case_is]] A case
statement is useful when one value can have several possible options. For example,
[[beat:menu]] a menu choice of one might output add, a choice of two might output
search, and any other value might output invalid. [[beat:use_if]] Use if when you are
making a condition -based decision. [[beat:use_case]] Use case when you are choosing
among several possible values of one expression. [[beat:loops_open]] Iteration means
repeating instructions. Cambridge The language pseudocode [[beat:three_loops]] uses
three main loop structures, four while and repeat until. [[beat:for_known]] A four
loop is suitable when the number of repetitions is known. For example,
[[beat:for_example]] a program could use a four loop to output the numbers one through
ten. [[beat:counter]] The loop uses a counter, such as index, that changes after each
repetition. [[beat:while_is]] A while loop repeats while a condition is true.
[[beat:checked_before]] The condition is checked before the loop body runs. That means
[[beat:zero_times]] the body may run zero times if the condition is false at the
start. [[beat:password]] Imagine asking a user to enter a password until it matches
the word open. [[beat:keep_asking]] The program can keep asking while the password is
not open. [[beat:already_correct]] If the first password entered is already correct,
the loop may not need to repeat. [[beat:repeat_is]] A repeat until loop checks its
condition after the loop body. [[beat:at_least_once]] Therefore, the body runs at
least once. For example, [[beat:mark_range]] a program could ask for a mark and repeat
until the mark is between 0 and 100. [[beat:first_input]] The first input is taken
before the condition is checked. [[beat:useful_when]] That makes repeat until useful
when the user must enter a value at least once. [[beat:key_difference]] The key
difference is when the condition is checked. [[beat:while_before]] while checks before
the body and may run zero times. [[beat:repeat_after]] Repeat until checks after the
body and always runs at least once. [[beat:count_open]] Loops are often used to count
and total data. [[beat:twenty_marks]] Suppose a program inputs 20 marks, calculates
the total and counts how many students passed. [[beat:set_total]] Set total to zero
before the loop, [[beat:set_count]] set pass count to zero as well. [[beat:for_each]]
For each of the 20 marks, input the value and add it to the total.
[[beat:check_fifty]] Then check whether the mark is at least 50. [[beat:increase]] If
it is, increase pass count by 1. [[beat:average]] After the loop, calculate the
average by dividing total by 20. [[beat:init_matters]] Initialization matters.
[[beat:unpredictable]] If total is not set to zero before the loop, it may begin with
an unpredictable value. Likewise, [[beat:counter_init]] a counter must be initialized
before it is used. A loop must also update its variables correctly.
[[beat:never_stop]] If an index never changes, a loop may never stop.
[[beat:ops_open]] Now let's review the operators used in pseudocode.
[[beat:arithmetic]] Arithmetic operators perform calculations. [[beat:five_ops]] These
include addition, subtraction, multiplication, division, and exponentiation.
[[beat:divmod_important]] DIV and MOD are especially important. [[beat:div_is]] DIV
returns the integer quotient after division. [[beat:mod_is]] MOD D returns the
remainder. For example, [[beat:seventeen]] 17 divided by 5 gives a quotient of 3 with
a remainder of 2. [[beat:div_result]] So div of 17 and 5 is 3. [[beat:mod_result]] Mod
of 17 and 5 is 2. [[beat:relational]] Relational operators compare values.
[[beat:six_relational]] They include equal to, less than, less than, or equal to,
greater than, greater than, or equal to, and not equal to. [[beat:logical]] Logical
operators combine or change conditions. [[beat:and_is]] Manned is true only when both
conditions are true. [[beat:or_is]] Or is true when at least one condition is true.
[[beat:not_is]] Not reverses a logical value. For example, [[beat:valid_mark]] a mark
may be valid only if it is greater than or equal to 0 and less than or equal to 100.
[[beat:both_parts]] Both parts of condition must be true. [[beat:strings_open]] Pseudo
code can also work with the strings. [[beat:string_is]] A string is a sequence of
characters. [[beat:length_is]] Length returns the number of characters in a string.
[[beat:code_four]] The length of the word code is 4. [[beat:substring_is]] Sub string
returns part of a string. For example, [[beat:substring_ex]] a substring operation can
select three characters starting at a chosen position. [[beat:ucase]] U case converts
letters to uppercase, L case converts letters to lowercase. [[beat:useful_for]] These
operations can be useful when comparing names or processing text entered by a user.
[[beat:read_carefully]] Always read the question carefully to understand how positions
are numbered and how many characters should be selected. [[beat:nesting_open]] A
selection statement or loop can be placed inside another statement.
[[beat:called_nesting]] This is called nesting. For example, [[beat:loop_student]] a
loop might process each student and a selection inside the loop might check whether
that student passed. [[beat:indentation]] Indentation should make the structure clear.
[[beat:match_ending]] Every IFN loop needs to match its ending statement.
[[beat:three_levels]] Cambridge limits required answers to no more than three levels
of nesting. [[beat:avoid]] Avoid unnecessary nesting. [[beat:clear_easier]] A clear
algorithm is easier to read, trace, and debug. [[beat:modules_open]] Programs can be
organized into procedures and functions. [[beat:procedure_is]] A procedure performs a
name task. It may receive data through parameters, but [[beat:no_return]] it does not
return a value in the same way as a function. [[beat:function_is]] A function performs
a task and returns a value that can be used in an expression. For example,
[[beat:square_fn]] a function called a square might receive a number and return that
number multiplied by itself. [[beat:display_proc]] A procedure called display result
might receive a student's name and mark, then display them. [[beat:call]] A procedure
is invoked using call. [[beat:in_expression]] A function can be used as part of an
expression. For example, [[beat:assigned]] the result returned by square could be
assigned to another variable. [[beat:params_open]] Let's clarify parameters and
arguments. [[beat:parameter_is]] A parameter is a named value that appears in the
definition of a procedure or function. [[beat:argument_is]] An argument is the actual
value supplied when that module is called. If a procedure is defined with parameters
name and mark, [[beat:aisha]] a call might pass the values Aisha and 78 as arguments.
[[beat:local_is]] A local variable exists only within the procedure or function where
it is declared. [[beat:global_is]] A global variable is available throughout the
program. [[beat:reduce_dependence]] Using parameters and local variables can reduce a
module's dependence on global variables. [[beat:easier_maintain]] This makes the
program easier to understand and maintain. [[beat:returns_value]] A function also
returns a value. [[beat:used_by]] That returned value can be used by the part of the
program that called the function. [[beat:style_open]] Modular design improves
maintainability. [[beat:meaningful]] Use meaningful identifiers so that a variable's
purpose is clear. [[beat:indentation2]] Use consistent indentations so that the
program structure is visible, [[beat:use_constants]] use constants for values that
should not change, [[beat:comments]] add comments when they explain something that is
not obvious from the code, [[beat:avoid_comments]] avoid comments that simply repeat
the instruction. For example, [[beat:add_one]] a comment that says add one to count
above an instruction that clearly adds one to count does not explain anything useful.
[[beat:small_modules]] Small procedures and functions make a large program easier to
understand and test. [[beat:library]] pseudocode may also use library routines.
[[beat:div_lib]] DIV returns the integer quotient. MOD returns the remainder.
[[beat:round]] Round rounds a value to a specified number of decimal places.
[[beat:random]] Random returns a random number between zero and one inclusive. For
example, [[beat:random_six]] a program can multiply a random value by six and round it
to create a value for a simple random number task. [[beat:understand_returns]] When
using a library routine understand what value it returns and how that result is used.
[[beat:arrays_open]] An array stores multiple values of the same data type under one
identifier. [[beat:index_access]] Each value is accessed using an index. For example,
[[beat:mark_array]] an array called mark could store 30 integer marks.
[[beat:loop_input]] A loop can input one mark at a time into positions 1 through 30.
[[beat:zero_or_one]] The question will tell you whether the first index is zero or
one? [[beat:dont_assume]] Do not assume the index range. Use the range given in the
question. [[beat:why_arrays]] Arrays are useful when a program needs to process a set
of related values. For example, [[beat:thirty_vars]] storing 30 marks in one array is
clearer than creating 30 unrelated variables. [[beat:loop_every]] The program can use
a loop to process every element. [[beat:twod_open]] A two -dimensional array uses two
indexes. [[beat:rows_cols]] It is useful for data arranged in rows and columns.
[[beat:seating]] A seating plan could use one index for the row and another for the
seat in that row. [[beat:attendance_table]] A classroom attendance table could use one
index for the student and another for the day. [[beat:nested_loops]] To process every
element use nested loops. [[beat:outer]] The outer loop can move through the rows.
[[beat:inner]] The inner loop can move through the columns. [[beat:each_position]] For
each position the program can read or update the corresponding value.
[[beat:common_error]] A common error is to use only one index when working with a two
-dimensional array. [[beat:check_both]] Check that every element is accessed with the
correct row and column. [[beat:files_open]] Programs can also read from and write to
files. [[beat:remain]] Files allow data to remain available after a program ends.
[[beat:open_mode]] Before using a file, the program opens it in the correct mode.
[[beat:read_mode]] Read mode is used to retrieve existing data. [[beat:write_mode]]
Right mode is used to write output. Depending on the system convention,
[[beat:may_create]] this may create a new file or replace existing contents.
[[beat:close_it]] After the program has finished using the file, it should close it.
[[beat:closing_helps]] Closing the file helps release resources and make sure buffered
data is handled correctly. [[beat:not_read]] A program must not try to read from a
file that it has opened only for writing and [[beat:every_closed]] every file that is
open should be closed. For example, [[beat:names_example]] a program could open a text
file of names for reading, read and display 10 names and then close the file.
[[beat:results_example]] Another program could open a results file for writing, write
a name or result and then close the file. [[beat:plan_open]] When a question describes
a larger scenario, plan before writing the pseudocode. [[beat:identify]] First,
identify the inputs, outputs, and stored data, [[beat:choose_types]] then choose
suitable data types. Constants, arrays, or files. [[beat:validation]] Decide whether
the program needs validation or repeated input. [[beat:separate]] Separate major tasks
into procedures and functions where that improves clarity. [[beat:use_loops]] Use
loops to process arrays and records. [[beat:trace_cases]] Before writing the final
algorithm, trace normal and boundary cases. For example, [[beat:zero_hundred]] if a
program accepts marks from 0 to 100, test a typical mark, both allowed limits and
values just outside the range. [[beat:reduces_errors]] Planning this way reduces
errors and makes the final pseudocode easier to follow. [[beat:recap_open]] Let's
recap Chapter 8. [[beat:r_variables]] Variables store values that can change,
[[beat:r_constants]] constant store named values that should remain fixed.
[[beat:r_types]] Data types tell us what kind of value is being stored. [[beat:r_ioa]]
Input receives data, output displays information, and assignment stores a value.
[[beat:r_selection]] Selection makes decisions. Iteration repeats instructions.
[[beat:r_for]] Four is useful when the number of repetitions is known.
[[beat:r_while]] While checks is conditioned before running the loop body.
[[beat:r_repeat]] Repeat until checks after the body, so it runs at least once. Tools,
[[beat:r_modules]] Procedures and Functions divide a program into manageable modules,
[[beat:r_params]] parameters pass information into a module, functions return values,
[[beat:r_arrays]] arrays store multiple values of the same type, and two -dimensional
arrays use two indexes. [[beat:r_files]] Files preserve data beyond one run of a
program. [[beat:exam_open]] When answering programming questions, be exact.
[[beat:exam_arrow]] Use the assignment arrow to store a value and the equals sign to
compare values. [[beat:exam_init]] Initialize counters and totals before using them.
[[beat:exam_loop]] Choose the loop that matches the task. [[beat:exam_index]] Check
the index range of each array. [[beat:exam_twod]] Use the correct number of indexes
for a two -dimensional array. [[beat:exam_indent]] Show clear indentation and match
every IF loop procedure and function with this closing statement. [[beat:exam_trace]]
Finally trace your solution with carefully selected data. A small trace can reveal a
mistake before it becomes a larger problem. [[beat:close]] That's the foundation of
chapter 8. Write clear pseudocode, follow the program's logic, and check each step.
