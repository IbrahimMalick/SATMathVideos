"""Beat placement for Chapter 8, Programming.

Run from the repo root:

    python build/beats_ch08.py

No edit to the recording. It is a synthetic reading that starts on its
first word and stops on its last: the file is 1017.99 seconds, the first
word begins at 0.00 and the last ends at 1017.47, so
audio/CH08-programming.mp3 is the upload copied, not trimmed.

    python build/transcribe.py audio/CH08-programming-raw.mp3 \\
        --model small --language en

``build/repair_loops.find_loops`` reports no loops.

Anchors are copied from the transcript as it came out, mis-hearings and
all, never from the written script. The reading is correct; the
transcriber is what these are matched against, and it heard "221. Oh"
for 2210, "a name value" and "a name task" for named, "four" for FOR
every time it appears, "Manned" for AND, "MOD D" for MOD, "Every IFN
loop" for every IF and loop, "Right mode" for WRITE mode, "U case" and
"L case" for UCASE and LCASE, "Sub string" for SUBSTRING, and "with
this closing statement" for its. A phrase corrected to the script would
not be in the audio, and would either fail to match or -- far worse --
match somewhere else.

This chapter repeats itself more than any so far: the grade-A condition,
the three loops, DIV and MOD, parameters, arrays and files are each
named once where they are taught and again in the recap, and the recap
uses nearly the same words. Matching runs forward from the previous
beat, so each pass finds its own occurrence, and an anchor that resolved
out of order would fail loudly rather than quietly marking the wrong
sentence.
"""

from mkbeats import build

BEATS = [
    # ------------------------------------------------------- 0. opening
    ("open", "Chapter 8. Programming. Welcome to chapter 8 of Cambridge"),
    ("move_from", "we move from designing algorithms to writing precise "
                  "pseudocode"),
    ("we_work", "We'll work with data types, variables, constants, input "
                "and output"),
    ("more_topics", "selection, loops, operators, procedures, functions, "
                    "arrays and files"),
    ("not_memorize", "The goal is not to memorize isolated commands"),
    ("understand", "It is to understand how each part of a program works"),

    # ------------------------------------------ 1. variables and constants
    ("store_open", "A program needs places to store data"),
    ("variable_is", "A variable is a named location whose value can "
                    "change"),
    ("score_example", "a variable called the score might store a student's "
                      "mark"),
    ("can_change", "Later the program can change that value"),
    ("constant_is", "A constant is a name value that should not change "
                    "during the program"),
    ("max_mark", "a program could define max mark as 100"),
    ("easier_update", "Using a constant makes the program easier to "
                      "update"),
    ("one_place", "the programmer can change the constant in one place"),

    # --------------------------------------------------- 2. the data types
    ("types_open", "Cambridge pseudocode declares variables with a data "
                   "type"),
    ("integer", "An integer stores a whole number such as negative 7"),
    ("real", "A real stores a number that may have a fractional part"),
    ("character", "A character stores one character"),
    ("string_type", "A string stores a sequence of characters"),
    ("boolean", "A boolean stores one of two logical values"),
    ("choose_type", "choose the data type that matches the data"),
    ("price_real", "A price with a fractional part might need a real"),
    ("mark_integer", "A mark entered as a whole number might use an "
                     "integer"),
    ("attendance", "An attendance flag, such as present or absent"),

    # ------------------------------------- 3. input, output and assignment
    ("ioa_open", "Programs receive input, display output, and assign "
                 "values to variables"),
    ("input_is", "Input brings data into the program"),
    ("output_is", "Output displays information to the user"),
    ("assign_is", "Assignment stores a value in a variable"),
    ("left_arrow", "assignment is shown with a left arrow"),
    ("say_gets", "When reading it aloud, you can say gets"),
    ("score_gets", "score gets 75 means that the value 75 is stored"),
    ("equals_different", "The equal sign has a different purpose in a "
                         "condition"),
    ("compares", "It compares values to check whether they are equal"),
    ("remember_both", "So remember, the assignment arrow stores a value"),
    ("prompt_name", "A program may display a prompt, receive a name as "
                    "input"),
    ("basic_ops", "These are basic operations but they appear inside "
                  "almost every larger program"),

    # ------------------------------------------- 4. sequence and selection
    ("select_open", "A program's instructions are organized using "
                    "sequence, selection"),
    ("sequence_is", "Sequence means instructions run in order"),
    ("two_numbers", "a program might input two numbers, add them, and "
                    "output the result"),
    ("selection_is", "Selection allows the program to choose between "
                     "different actions"),
    ("if_tests", "An IF statement tests a condition"),
    ("grade_a", "Suppose a mark of 80 or higher earns grade A"),
    ("checks_mark", "The program checks whether mark is greater than or "
                    "equal to 80"),
    ("if_true", "If the condition is true, it assigns grade A"),
    ("otherwise", "Otherwise, it assigns another result"),
    ("exact", "The condition must be exact"),
    ("too_vague", "Check whether the mark is good is too vague"),
    ("clear_test", "gives the computer a clear test"),
    ("case_is", "A case statement is useful when one value can have "
                "several possible options"),
    ("menu", "a menu choice of one might output add"),
    ("use_if", "Use if when you are making a condition -based decision"),
    ("use_case", "Use case when you are choosing among several possible "
                 "values of one expression"),

    # -------------------------------------------------- 5. the three loops
    ("loops_open", "Iteration means repeating instructions"),
    ("three_loops", "uses three main loop structures, four while and "
                    "repeat until"),
    ("for_known", "A four loop is suitable when the number of repetitions "
                  "is known"),
    ("for_example", "a program could use a four loop to output the numbers "
                    "one through ten"),
    ("counter", "The loop uses a counter, such as index"),
    ("while_is", "A while loop repeats while a condition is true"),
    ("checked_before", "The condition is checked before the loop body "
                       "runs"),
    ("zero_times", "the body may run zero times if the condition is false "
                   "at the start"),
    ("password", "Imagine asking a user to enter a password until it "
                 "matches the word open"),
    ("keep_asking", "The program can keep asking while the password is not "
                    "open"),
    ("already_correct", "If the first password entered is already "
                        "correct"),
    ("repeat_is", "A repeat until loop checks its condition after the loop "
                  "body"),
    ("at_least_once", "Therefore, the body runs at least once"),
    ("mark_range", "a program could ask for a mark and repeat until the "
                   "mark is between 0 and 100"),
    ("first_input", "The first input is taken before the condition is "
                    "checked"),
    ("useful_when", "That makes repeat until useful when the user must "
                    "enter a value at least once"),
    ("key_difference", "The key difference is when the condition is "
                       "checked"),
    ("while_before", "while checks before the body and may run zero "
                     "times"),
    ("repeat_after", "Repeat until checks after the body and always runs "
                     "at least once"),

    # ------------------------------------------ 6. counting and totalling
    ("count_open", "Loops are often used to count and total data"),
    ("twenty_marks", "Suppose a program inputs 20 marks, calculates the "
                     "total"),
    ("set_total", "Set total to zero before the loop"),
    ("set_count", "set pass count to zero as well"),
    ("for_each", "For each of the 20 marks, input the value and add it to "
                 "the total"),
    ("check_fifty", "Then check whether the mark is at least 50"),
    ("increase", "If it is, increase pass count by 1"),
    ("average", "After the loop, calculate the average by dividing total "
                "by 20"),
    ("init_matters", "Initialization matters"),
    ("unpredictable", "If total is not set to zero before the loop, it may "
                      "begin with an unpredictable value"),
    ("counter_init", "a counter must be initialized before it is used"),
    ("never_stop", "If an index never changes, a loop may never stop"),

    # ------------------------------------------------------ 7. operators
    ("ops_open", "Now let's review the operators used in pseudocode"),
    ("arithmetic", "Arithmetic operators perform calculations"),
    ("five_ops", "These include addition, subtraction, multiplication, "
                 "division, and exponentiation"),
    ("divmod_important", "DIV and MOD are especially important"),
    ("div_is", "DIV returns the integer quotient after division"),
    ("mod_is", "MOD D returns the remainder"),
    ("seventeen", "17 divided by 5 gives a quotient of 3 with a remainder "
                  "of 2"),
    ("div_result", "So div of 17 and 5 is 3"),
    ("mod_result", "Mod of 17 and 5 is 2"),
    ("relational", "Relational operators compare values"),
    ("six_relational", "They include equal to, less than, less than, or "
                       "equal to"),
    ("logical", "Logical operators combine or change conditions"),
    ("and_is", "Manned is true only when both conditions are true"),
    ("or_is", "Or is true when at least one condition is true"),
    ("not_is", "Not reverses a logical value"),
    ("valid_mark", "a mark may be valid only if it is greater than or "
                   "equal to 0"),
    ("both_parts", "Both parts of condition must be true"),

    # -------------------------------------------------------- 8. strings
    ("strings_open", "Pseudo code can also work with the strings"),
    ("string_is", "A string is a sequence of characters"),
    ("length_is", "Length returns the number of characters in a string"),
    ("code_four", "The length of the word code is 4"),
    ("substring_is", "Sub string returns part of a string"),
    ("substring_ex", "a substring operation can select three characters "
                     "starting at a chosen position"),
    ("ucase", "U case converts letters to uppercase"),
    ("useful_for", "These operations can be useful when comparing names"),
    ("read_carefully", "Always read the question carefully to understand "
                       "how positions are numbered"),

    # -------------------------------------------------------- 9. nesting
    ("nesting_open", "A selection statement or loop can be placed inside "
                     "another statement"),
    ("called_nesting", "This is called nesting"),
    ("loop_student", "a loop might process each student and a selection "
                     "inside the loop"),
    ("indentation", "Indentation should make the structure clear"),
    ("match_ending", "Every IFN loop needs to match its ending statement"),
    ("three_levels", "Cambridge limits required answers to no more than "
                     "three levels of nesting"),
    ("avoid", "Avoid unnecessary nesting"),
    ("clear_easier", "A clear algorithm is easier to read, trace, and "
                     "debug"),

    # ------------------------------------- 10. procedures and functions
    ("modules_open", "Programs can be organized into procedures and "
                     "functions"),
    ("procedure_is", "A procedure performs a name task"),
    ("no_return", "it does not return a value in the same way as a "
                  "function"),
    ("function_is", "A function performs a task and returns a value"),
    ("square_fn", "a function called a square might receive a number and "
                  "return that number multiplied by itself"),
    ("display_proc", "A procedure called display result might receive a "
                     "student's name and mark"),
    ("call", "A procedure is invoked using call"),
    ("in_expression", "A function can be used as part of an expression"),
    ("assigned", "the result returned by square could be assigned to "
                 "another variable"),

    # ------------------------------------ 11. parameters, arguments, scope
    ("params_open", "Let's clarify parameters and arguments"),
    ("parameter_is", "A parameter is a named value that appears in the "
                     "definition"),
    ("argument_is", "An argument is the actual value supplied when that "
                    "module is called"),
    ("aisha", "a call might pass the values Aisha and 78 as arguments"),
    ("local_is", "A local variable exists only within the procedure or "
                 "function"),
    ("global_is", "A global variable is available throughout the program"),
    ("reduce_dependence", "Using parameters and local variables can reduce "
                          "a module's dependence"),
    ("easier_maintain", "This makes the program easier to understand and "
                        "maintain"),
    ("returns_value", "A function also returns a value"),
    ("used_by", "That returned value can be used by the part of the "
                "program that called the function"),

    # ----------------------------------------- 12. style, and the library
    ("style_open", "Modular design improves maintainability"),
    ("meaningful", "Use meaningful identifiers so that a variable's "
                   "purpose is clear"),
    ("indentation2", "Use consistent indentations so that the program "
                     "structure is visible"),
    ("use_constants", "use constants for values that should not change"),
    ("comments", "add comments when they explain something that is not "
                 "obvious from the code"),
    ("avoid_comments", "avoid comments that simply repeat the "
                       "instruction"),
    ("add_one", "a comment that says add one to count above an "
                "instruction"),
    ("small_modules", "Small procedures and functions make a large program "
                      "easier to understand"),
    ("library", "pseudocode may also use library routines"),
    ("div_lib", "DIV returns the integer quotient. MOD returns the "
                "remainder"),
    ("round", "Round rounds a value to a specified number of decimal "
              "places"),
    ("random", "Random returns a random number between zero and one "
               "inclusive"),
    ("random_six", "a program can multiply a random value by six"),
    ("understand_returns", "When using a library routine understand what "
                           "value it returns"),

    # --------------------------------------------------------- 13. arrays
    ("arrays_open", "An array stores multiple values of the same data type "
                    "under one identifier"),
    ("index_access", "Each value is accessed using an index"),
    ("mark_array", "an array called mark could store 30 integer marks"),
    ("loop_input", "A loop can input one mark at a time into positions 1 "
                   "through 30"),
    ("zero_or_one", "The question will tell you whether the first index is "
                    "zero or one"),
    ("dont_assume", "Do not assume the index range"),
    ("why_arrays", "Arrays are useful when a program needs to process a "
                   "set of related values"),
    ("thirty_vars", "storing 30 marks in one array is clearer than "
                    "creating 30 unrelated variables"),
    ("loop_every", "The program can use a loop to process every element"),
    ("twod_open", "A two -dimensional array uses two indexes"),
    ("rows_cols", "It is useful for data arranged in rows and columns"),
    ("seating", "A seating plan could use one index for the row"),
    ("attendance_table", "A classroom attendance table could use one index "
                         "for the student"),
    ("nested_loops", "To process every element use nested loops"),
    ("outer", "The outer loop can move through the rows"),
    ("inner", "The inner loop can move through the columns"),
    ("each_position", "For each position the program can read or update "
                      "the corresponding value"),
    ("common_error", "A common error is to use only one index"),
    ("check_both", "Check that every element is accessed with the correct "
                   "row and column"),

    # ---------------------------------------------------------- 14. files
    ("files_open", "Programs can also read from and write to files"),
    ("remain", "Files allow data to remain available after a program "
               "ends"),
    ("open_mode", "Before using a file, the program opens it in the "
                  "correct mode"),
    ("read_mode", "Read mode is used to retrieve existing data"),
    ("write_mode", "Right mode is used to write output"),
    ("may_create", "this may create a new file or replace existing "
                   "contents"),
    ("close_it", "After the program has finished using the file, it should "
                 "close it"),
    ("closing_helps", "Closing the file helps release resources"),
    ("not_read", "A program must not try to read from a file that it has "
                 "opened only for writing"),
    ("every_closed", "every file that is open should be closed"),
    ("names_example", "a program could open a text file of names for "
                      "reading"),
    ("results_example", "Another program could open a results file for "
                        "writing"),

    # ----------------------------------------------- 15. planning a solution
    ("plan_open", "When a question describes a larger scenario, plan "
                  "before writing the pseudocode"),
    ("identify", "First, identify the inputs, outputs, and stored data"),
    ("choose_types", "then choose suitable data types"),
    ("validation", "Decide whether the program needs validation or "
                   "repeated input"),
    ("separate", "Separate major tasks into procedures and functions"),
    ("use_loops", "Use loops to process arrays and records"),
    ("trace_cases", "Before writing the final algorithm, trace normal and "
                    "boundary cases"),
    ("zero_hundred", "if a program accepts marks from 0 to 100, test a "
                     "typical mark"),
    ("reduces_errors", "Planning this way reduces errors"),

    # ---------------------------------------------------------- 16. recap
    ("recap_open", "Let's recap Chapter 8"),
    ("r_variables", "Variables store values that can change"),
    ("r_constants", "constant store named values that should remain "
                    "fixed"),
    ("r_types", "Data types tell us what kind of value is being stored"),
    ("r_ioa", "Input receives data, output displays information"),
    ("r_selection", "Selection makes decisions. Iteration repeats "
                    "instructions"),
    ("r_for", "Four is useful when the number of repetitions is known"),
    ("r_while", "While checks is conditioned before running the loop "
                "body"),
    ("r_repeat", "Repeat until checks after the body, so it runs at least "
                 "once"),
    ("r_modules", "Procedures and Functions divide a program into "
                  "manageable modules"),
    ("r_params", "parameters pass information into a module"),
    ("r_arrays", "arrays store multiple values of the same type"),
    ("r_files", "Files preserve data beyond one run of a program"),
    ("exam_open", "When answering programming questions, be exact"),
    ("exam_arrow", "Use the assignment arrow to store a value and the "
                   "equals sign to compare values"),
    ("exam_init", "Initialize counters and totals before using them"),
    ("exam_loop", "Choose the loop that matches the task"),
    ("exam_index", "Check the index range of each array"),
    ("exam_twod", "Use the correct number of indexes for a two "
                  "-dimensional array"),
    ("exam_indent", "Show clear indentation and match every IF loop "
                    "procedure and function"),
    ("exam_trace", "Finally trace your solution with carefully selected "
                   "data"),
    ("close", "That's the foundation of chapter 8"),
]

if __name__ == "__main__":
    build("CH08-programming", "cs.programming", BEATS, "CH08-programming",
          "Cambridge O Level 2210 Chapter 8: Programming. Anchors copied "
          "from the transcript, mis-hearings and all.")
