"""Beat placement for Chapter 9, Databases.

Run from the repo root:

    python build/beats_ch09.py

This one is a recorded class, not a reading. He teaches the script and
then takes questions, so the upload is cut in two before anything else
happens:

    python build/transcribe.py audio/CH09-databases-raw.m4a \\
        --model small --language en
    python build/segment.py audio/CH09-databases-raw.words.json \\
        --audio audio/CH09-databases-raw.m4a \\
        --cut CH09-databases="So welcome to chapter nine of Cambridge old \\
level computer science" \\
        --cut CH09-databases-qa="If you have any questions now you can \\
raise your hand and we can take your questions" \\
        --pad 0.5

The lesson is audio/CH09-databases.m4a, 918.1 seconds of 2025 words.
Two things came off it. The recording opens with 14.19 seconds of room
before his first word, which is a slate, not delivery. And it closes
with 199.9 seconds of question time, which is kept whole as
audio/CH09-databases-qa.m4a rather than thrown away: four of those
answers are teaching -- why a name cannot be a key, AND against OR with
a scholarship example, when a Boolean is the right type -- and they can
have their own clip if he wants one. What is not in them is anything the
lesson needs, and most of their length is the pause while a student
speaks off-mic, which no visual can sit under.

Both cuts land in silence, and neither touches a word: --pad 0.5 keeps
half a second of room at each end.

``build/repair_loops.find_loops`` reports no loops.

Anchors are copied from the transcript as it came out, mis-hearings and
all, never from the written script. He read it correctly; the
transcriber is what these are matched against, and it heard "old level"
for O Level, "Structured Query Light" for Language, "some" and "some of
average" for SUM throughout, "Orders by source the results" and "order
bar" for ORDER BY sorts, "p -page" for Fee Paid, "a present set" for a
presence check, "left back" for left blank, "Our range can" for a range
check, "she calls" and "she called" for she qualifies, "Chen's address"
for Chen's average, "The law has not paid" for Bilal, "comes fresh" for
comes first, "several causes" for several clauses, "the requested
request" for the requested result, "records are valid" for records or
values, and "all level" for O Level in the closing plug. A phrase
corrected to the script would not be in the audio.

He also says things the script does not. Two Ibrahims with one student
ID, half a student against an average of 79.5, a scholarship for
everyone over 90, and "don't confuse ORDER BY with an e-commerce term"
are all his, and all have beats of their own, because an aside with no
beat is a reveal sitting still through the best line in the section.

This chapter names its tables and conditions repeatedly -- SELECT, FROM,
WHERE and ORDER BY are each described twice over and then again in the
recap, in nearly the same words. Matching runs forward from the previous
beat, so each pass finds its own occurrence, and an anchor that resolved
out of order would fail loudly rather than quietly marking the wrong
sentence.
"""

from mkbeats import build

BEATS = [
    # ------------------------------------------------------- 0. opening
    ("open", "So welcome to chapter nine of Cambridge old level computer "
             "science"),
    ("organized", "in this lesson we will look at how data is organized in "
                  "a database"),
    ("we_cover", "will cover fields, records, data types, primary keys, "
                 "validation"),
    ("precision", "The key habit is precision"),
    ("for_exam", "certainly for the entire exam but for this specifically "
                 "is precision"),
    ("small_change", "A small change in a condition can you know can "
                     "change which records appear"),

    # --------------------------------------- 1. fields, records, tables
    ("stores_open", "so a database stores or organized data"),
    ("row_and_column", "in a single table database each row is a record "
                       "and each column is a field"),
    ("field_is", "A field stores one attribute about each record"),
    ("student_table", "a student table might contain a student ID, name, "
                      "date of birth, fee paid"),
    ("each_row", "Each row contains information about one student"),
    ("each_column", "Each column contains one type of information about "
                    "all the students"),
    ("record_is", "A record is the complete set of fields about one "
                  "entity"),
    ("table_is", "A table is a collection of related records with the same "
                 "fields"),
    ("remember", "Here's a useful way to remember the terms"),
    ("one_attribute", "So a field is one attribute"),
    ("one_row", "A record is one complete row"),
    ("collection", "A table is a collection of related records, okay"),

    # ------------------------------------------------- 2. the data types
    ("types_open", "you need to choose a data type that matches the "
                   "information stored"),
    ("text_type", "text or for numeric data right it's suitable for names "
                  "addresses and identifiers"),
    ("char_type", "A character stores one symbol for example A or C"),
    ("boolean_type", "A Boolean stores one of two states"),
    ("pass_or_fail", "Did you pass or did you fail"),
    ("integer_type", "An integer stores a whole number such as a stock "
                     "quantity"),
    ("real_type", "A real stores a value that may include a decimal part"),
    ("half_student", "you can't have 39 .5 students but you could have an "
                     "average score of 79 .5"),
    ("date_type", "date or time type stores days or times in a form that "
                  "can be stored"),
    ("looks_numeric", "and identifier may look like a number"),
    ("not_integer", "But that does not mean it should use an integer type"),
    ("phone_text", "A telephone number is usually you know text because it "
                   "may include a leading zero"),
    ("no_arithmetic", "Arithmetic is not normally performed on it"),
    ("codes_text", "Product codes and student identifiers are also usually "
                   "stored as text"),

    # ------------------------------------------------- 3. the primary key
    ("key_open", "So a primary key uniquely identifies each record in a "
                 "table"),
    ("must_differ", "Every record must have a different primary key and "
                    "the key should not be blank"),
    ("id_better", "the student ID is usually a better primary key than "
                  "name"),
    ("two_ibrahims", "because you can have two Ibrahims"),
    ("same_id", "But both Ibrahims would not have the same student ID"),
    ("same_name", "So two students may have the same name"),
    ("name_changes", "A student's name might also change"),
    ("stable_id", "But each student should have a unique, stable "
                  "identifier"),
    ("not_just_example", "When you choose a primary key We did not just "
                         "check the example values"),
    ("future_records", "Ask whether the values will remain unique for all "
                       "records including records added"),

    # ------------------------------------------------- 4. the SQL clauses
    ("sql_open", "Now let's look at SQL which stands for Structured Query "
                 "Light"),
    ("retrieve", "So SQL is used to retrieve and summarize data in a "
                 "database"),
    ("four_clauses", "The main clauses in a simple query are select, "
                     "select from, where and order by"),
    ("remember_that", "So remember that select from where and order by"),
    ("select_does", "Select chooses the fields or calculated result that "
                    "should appear"),
    ("from_does", "From identifies the table that contains the data"),
    ("where_does", "and where filters the records by applying a condition"),
    ("order_does", "Orders by source the results"),
    ("uppercase", "For readability SQL keywords are often written in "
                  "uppercase"),
    ("quotes", "Text values are normally placed inside quotation marks"),
    ("clause_order", "The clauses have a particular order when you write a "
                     "query"),
    ("order_list", "Select, then from, then where, and order by"),
    ("example_query", "a query could select a student names and averages "
                      "from the student table"),
    ("at_least_70", "Keep all these students whose average is at least 70 "
                    "and show the highest averages first"),
    ("physics", "show me all the students who have at least 70 marks in "
                "physics"),
    ("understand_each", "The important point is to understand what each "
                        "clause does"),
    ("select_controls", "Select controls what appears in the result"),
    ("from_tells", "From tells the database where to find the data"),
    ("where_decides", "where decides which records qualify"),
    ("order_controls", "and order by controls the order in which the "
                       "results are displayed"),
    ("not_ecommerce", "So don't confuse this order by as it's not "
                      "necessarily an e -commerce term"),

    # ----------------------------------------------- 5. AND, OR, filtering
    ("filter_open", "let's examine filtering a little more closely"),
    ("paid_and_80", "Suppose we want the names and ID numbers of students "
                    "who have paid their fees"),
    ("average_80", "and have an average of at least 80"),
    ("two_conditions", "The where clause contains two conditions joined by "
                       "and"),
    ("and_means", "And means both conditions must be true"),
    ("only_if", "The record is included if the fee paid value is true and "
                "the average is at least"),
    ("and_narrows", "So and there was a result because the record must "
                    "meet every connected condition"),
    ("or_differs", "or works differently"),
    ("or_means", "Or means at least one of the conditions must be true"),
    ("or_example", "Imagine we select the students whose fees are paid or "
                   "whose average is above nine"),
    ("either_or_both", "So a student qualifies if either condition is true "
                       "or if both are true"),
    ("or_allows_more", "or he usually allows more records to qualify than "
                       "Ant"),
    ("makes_sense", "I mean that makes sense wouldn't it"),
    ("aisha", "Aisha has paid her fee so she qualifies"),
    ("bilal", "The law has not paid his average, has not paid and his "
              "average is not above 90"),
    ("chen", "She has paid her fee and her average is also above 90 so she "
             "qualifies"),
    ("results_are", "The results are Aisha and Chen"),
    ("test_each", "when predicting query output test each record against "
                  "the complete condition"),
    ("dont_stop", "Do not stop after checking only the first part"),

    # ---------------------------------------------------- 6. ORDER BY
    ("sort_open", "So now let's talk about order by"),
    ("sorts_results", "Order by source results"),
    ("ascending", "For ascending order values arranged from low to high"),
    ("a_to_z", "Or alphabetically from A to Z"),
    ("descending", "For descending order values are arranged from high to "
                   "low"),
    ("dob_ascending", "If a query source by date of birth in an ascending "
                      "order the earliest date comes fresh"),
    ("average_descending", "If a source average is in descending order the "
                           "highest average comes fresh"),
    ("display_only", "Sorting changes the order in which results are "
                     "displayed"),
    ("not_stored", "It does not permanently rearrange the records stored "
                   "in the table"),
    ("cambridge_words", "Cambridge pseudocode for SQL uses the words "
                        "ascending and descending after order bar"),
    ("key_thing", "so that's the key thing you have to remember"),
    ("shorter_forms", "Some real database systems use shorter forms but "
                      "use the Cambridge form"),

    # ------------------------------------------------- 7. SUM and COUNT
    ("totals_open", "let's talk about SQL can also calculate totals and "
                    "counts"),
    ("sum_adds", "some adds together the values in a numeric field"),
    ("sum_example", "some of average would add the values in the average "
                    "field for the selected records"),
    ("count_counts", "Count, count selected records or values"),
    ("count_example", "A query could count how many students have not paid "
                      "their fees"),
    ("count_query", "It selects count of a student ID from the student "
                    "table and filters for"),
    ("distinguish", "Be careful to distinguish the two functions"),
    ("sum_numeric", "is some ads numeric values count counts"),

    # --------------------------------------------- 8. predicting output
    ("predict_open", "let's practice predicting a query's output"),
    ("disciplined", "Use a discipline process"),
    ("step_from", "First identify the table named after from"),
    ("step_where", "Next check each record against where condition"),
    ("step_discard", "Discard any record that does not satisfy the "
                     "condition"),
    ("step_select", "then keep only the fields requested by select or "
                    "calculate the requested function"),
    ("step_order", "Finally apply order by to sort the remaining results"),
    ("predict_example", "imagine selecting name and average where average "
                        "is at least 70"),
    ("then_sorting", "then sorting by average is in descending order"),
    ("aisha_qualifies", "So Aisha's average is 78 .5 so she calls"),
    ("bilal_excluded", "Bilal's average is 64 So he's excluded"),
    ("chen_qualifies", "Chen's address is 91 .5 so she called"),
    ("chen_first", "The output contains Chen first followed by Aisha"),
    ("prevents_mistakes", "This process helps prevent mistakes when a "
                          "query contains several causes"),

    # ------------------------------------------------ 9. designing a table
    ("design_open", "a database table should be designed from the "
                    "requirements"),
    ("identify_entity", "It starts by identifying the entity you need to "
                        "store"),
    ("entity_examples", "An entity might be a book, a student, a product, "
                        "or an appointment"),
    ("one_field_each", "You need one field for each required attribute"),
    ("avoid_several", "And avoid placing several separate facts into one "
                      "field"),
    ("choose_types", "Choose a data type that suits each field"),
    ("select_key", "Then select primary key that uniquely identifies every "
                   "record"),
    ("add_validation", "And finally add validation rules that match the "
                       "requirements"),
    ("bookstore", "the bookstore needs to store each book's unique printed "
                  "code"),
    ("book_fields", "title, price, publication dates, and whether the book "
                    "is in stock"),
    ("code_key", "The book code could be stored as text and used as the "
                 "primary key"),
    ("title_presence", "The title could be text and have a present set so "
                       "it cannot be left back"),
    ("price_real", "The price could be stored as a real number, check to "
                   "make sure it is greater than zero"),
    ("date_field", "The publication date could use a date type"),
    ("stock_boolean", "The in -stock field could be Boolean because it has "
                      "only two possible states"),
    ("each_decision", "So each design decision should relate to the data "
                      "and how the system will use it"),

    # ------------------------------------------------------ 10. validation
    ("validation_open", "And then validation is important"),
    ("validation_checks", "Validation checks whether input follows rules "
                          "and is reasonable"),
    ("range_check", "Our range can make sure a price is above zero"),
    ("presence_check", "A presence check can make sure a required title "
                       "has been entered"),
    ("cannot_prove", "Validation cannot prove that data is true"),
    ("ninety_nine", "A price of 99 might be greater than zero and pass the "
                    "range check"),
    ("could_be_wrong", "incorrect if the actual price is 9 .99 cents"),
    ("improves_quality", "So validation improves data quality but it does "
                         "not guarantee correctness"),
    ("exam_answer", "In an exam answer explain what the validation rule "
                    "checks and what it cannot establish"),

    # ----------------------------------------------------------- 11. recap
    ("recap_open", "so let's recap chapter nine"),
    ("r_field", "A field is one attribute or column"),
    ("r_record", "A record is a a complete set of fields about one entity"),
    ("r_table", "a table contains related records with the same field"),
    ("r_types", "So you should choose data types based on information "
                "stored and the operations"),
    ("r_key", "A primary key must uniquely and reliably identify each "
              "record"),
    ("r_select", "So in SQL select chooses the result"),
    ("r_from", "from identifies the table where filters records and order "
               "by source the output"),
    ("r_and", "And requires both conditions to be true"),
    ("r_or", "or requires at least one condition to be true"),
    ("r_sum", "Some adds numeric values"),
    ("r_count", "Count counts records are valid"),
    ("r_predict", "So when predicting output apply the where condition to "
                  "each record"),
    ("r_sort", "and then sort it sort if ordered by its present"),

    # ----------------------------------------------------- 12. exam habits
    ("habits_open", "when you answer database questions be precise about "
                    "what each field represents"),
    ("habit_key", "Choose a primary key that is stay unique not merely one "
                  "that looks unique in a small example"),
    ("habit_order", "Write SQL clauses in the correct order"),
    ("habit_conditions", "Check every condition in the where clause"),
    ("habit_validation", "And remember that validation checks whether data "
                         "follows rule"),
    ("not_prove", "It does not provide prove that data is correct"),
    ("workbook", "so use the chapter nine questions in all level computer "
                 "science interactive exam workbook"),
    ("ordered_it", "I hope you've already ordered it"),
    ("practice", "Practice, practice, practice"),
    ("close", "Practice designing tables and tracing"),
]

NOTE = ("Cambridge O Level 2210 Chapter 9: Databases. A recorded class, "
        "cut at the question time. Anchors copied from the transcript, "
        "mis-hearings and all.")

if __name__ == "__main__":
    build("CH09-databases", "cs.databases", BEATS, "CH09-databases", NOTE)
