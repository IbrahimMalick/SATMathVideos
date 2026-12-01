---
scene: cs.databases
---

<!-- Cambridge O Level 2210 Chapter 9: Databases. A recorded class, cut at the question time. Anchors copied from the transcript, mis-hearings and all. -->

[[beat:open]] So, welcome to chapter nine of Cambridge old level computer science,
2210 [[beat:organized]] in this lesson, we will look at how data is organized in a
database and how SQL retrieves and summarizes that date. Okay. [[beat:we_cover]] will
cover fields, records, data types, primary keys, validation, and SQL clauses you need
to write and understand. [[beat:precision]] The key habit is precision, okay? For this
chapter, the key habit, [[beat:for_exam]] certainly for the entire exam, but for this
specifically, is precision. [[beat:small_change]] A small change in a condition can,
you know, can change which records appear as an inquiry, and that can cost you more.
Alright, [[beat:stores_open]] so a database stores or organized data
[[beat:row_and_column]] in a single table database, each row is a record, and each
column is a field. [[beat:field_is]] A field stores one attribute about each record.
For example, [[beat:student_table]] a student table might contain a student ID, name,
date of birth, fee paid, and average the score, right? [[beat:each_row]] Each row
contains information about one student. [[beat:each_column]] Each column contains one
type of information about all the students. [[beat:record_is]] A record is the
complete set of fields about one entity, such as what a student, okay?
[[beat:table_is]] A table is a collection of related records with the same fields.
[[beat:remember]] Here's a useful way to remember the terms, all right?
[[beat:one_attribute]] So a field is one attribute, [[beat:one_row]] A record is one
complete row. [[beat:collection]] A table is a collection of related records, okay? So
choose, when you're asked, [[beat:types_open]] you need to choose a data type that
matches the information stored and the way it will be used. For example,
[[beat:text_type]] text or for numeric data, right? It's suitable for names, addresses
and identifiers that contain letters. [[beat:char_type]] A character stores one
symbol, for example, A or C, right? Or a question mark. [[beat:boolean_type]] A
Boolean stores one of two states, such as, as the student paid the fees or not paid
fees. [[beat:pass_or_fail]] Did you pass or did you fail, right? [[beat:integer_type]]
An integer stores a whole number, such as a stock quantity, I mean, or number of the
students that you have, right? [[beat:real_type]] A real stores a value that may
include a decimal part, okay? Such as an average or price. Or [[beat:half_student]]
you can't have 39 .5 students, but you could have an average score of 79 .5, right? So
a date or time, [[beat:date_type]] date or time type stores days or times in a form
that can be stored or used in calculations. [[beat:looks_numeric]] and identifier may
look like a number, okay? [[beat:not_integer]] But that does not mean it should use an
integer type. [[beat:phone_text]] A telephone number is usually, you know, text
because it may include a leading zero or a plus sign or spaces, right?
[[beat:no_arithmetic]] Arithmetic is not normally performed on it, right? So on text,
you don't wanna perform arithmetic. [[beat:codes_text]] Product codes and student
identifiers are also usually stored as text when they contain letters or when
formatting matters. [[beat:key_open]] So a primary key uniquely identifies each record
in a table. All right. [[beat:must_differ]] Every record must have a different primary
key and the key should not be blank. So in our case in a student table,
[[beat:id_better]] the student ID is usually a better primary key than name
[[beat:two_ibrahims]] because you can have two Ibrahims, right? [[beat:same_id]] But
both Ibrahims would not have the same student ID, right? [[beat:same_name]] So two
students may have the same name. [[beat:name_changes]] A student's name might also
change, right? [[beat:stable_id]] But each student should have a unique, stable
identifier. [[beat:not_just_example]] When you choose a primary key, We did not just
check the example values. Values happen to be different, right?
[[beat:future_records]] Ask whether the values will remain unique for all records,
including records added in the future. [[beat:sql_open]] Now let's look at SQL, which
stands for Structured Query Light. [[beat:retrieve]] So SQL is used to retrieve and
summarize data in a database. [[beat:four_clauses]] The main clauses in a simple query
are select, select from, where and order by, okay? [[beat:remember_that]] So remember
that, select from, where and order by. [[beat:select_does]] Select chooses the fields
or calculated result that should appear, okay? [[beat:from_does]] From identifies the
table that contains the data [[beat:where_does]] and where filters the records by
applying a condition. [[beat:order_does]] Orders by source the results, right?
[[beat:uppercase]] For readability, SQL keywords are often written in uppercase.
[[beat:quotes]] Text values are normally placed inside quotation marks.
[[beat:clause_order]] The clauses have a particular order when you write a query.
[[beat:order_list]] Select, then from, then where, and order by. For example,
[[beat:example_query]] a query could select a student names and averages from the
student table. right? [[beat:at_least_70]] Keep all these students whose average is at
least 70 and show the highest averages first, right? So these are the kind of filters
you can do, right? You can say [[beat:physics]] show me all the students who have at
least 70 marks in physics or in computer science, right? [[beat:understand_each]] The
important point is to understand what each clause does. So I'm going to repeat that.
[[beat:select_controls]] Select controls what appears in the result.
[[beat:from_tells]] From tells the database where to find the data,
[[beat:where_decides]] where decides which records qualify [[beat:order_controls]] and
order by controls the order in which the results are displayed. [[beat:not_ecommerce]]
So don't confuse this order by as it's not necessarily an e -commerce term. So it's
order by controls the order and read the results on display. All right,
[[beat:filter_open]] let's examine filtering a little more closely, right?
[[beat:paid_and_80]] Suppose we want the names and ID numbers of students who have
paid their fees [[beat:average_80]] and have an average of at least 80, okay?
[[beat:two_conditions]] The where clause contains two conditions joined by and, right?
[[beat:and_means]] And means both conditions must be true. [[beat:only_if]] The record
is included if the fee paid value is true and the average is at least 80.
[[beat:and_narrows]] So and there was a result because the record must meet every
connected condition [[beat:or_differs]] or works differently, right? [[beat:or_means]]
Or means at least one of the conditions must be true. [[beat:or_example]] Imagine we
select the students whose fees are paid or whose average is above nine.
[[beat:either_or_both]] So a student qualifies if either condition is true or if both
are true, right? [[beat:or_allows_more]] or he usually allows more records to qualify
than Ant, right? [[beat:makes_sense]] I mean, that makes sense, wouldn't it, right? So
using the example student table, [[beat:aisha]] Aisha has paid her fee so she
qualifies. [[beat:bilal]] The law has not paid his average, has not paid and his
average is not above 90, so it does not qualify, right? [[beat:chen]] She has paid her
fee and her average is also above 90 so she qualifies. [[beat:results_are]] The
results are Aisha and Chen, right? So [[beat:test_each]] when predicting query output,
test each record against the complete condition. [[beat:dont_stop]] Do not stop after
checking only the first part, okay? [[beat:sort_open]] So now let's talk about order
by, right? [[beat:sorts_results]] Order by source results. [[beat:ascending]] For
ascending order, values arranged from low to high, right? [[beat:a_to_z]] Or
alphabetically from A to Z. [[beat:descending]] For descending order, values are
arranged from high to low or from Z to A. [[beat:dob_ascending]] If a query source by
date of birth in an ascending order, the earliest date comes fresh.
[[beat:average_descending]] If a source average is in descending order, the highest
average comes fresh, right? [[beat:display_only]] Sorting changes the order in which
results are displayed, okay? [[beat:not_stored]] It does not permanently rearrange the
records stored in the table, right? So for Cambridge exam, [[beat:cambridge_words]]
Cambridge pseudocode for SQL uses the words ascending and descending after order bar.
Okay, [[beat:key_thing]] so that's the key thing you have to remember.
[[beat:shorter_forms]] Some real database systems use shorter forms, but use the
Cambridge form when answering Cambridge exam courses. All right, so next
[[beat:totals_open]] let's talk about SQL can also calculate totals and counts, right?
[[beat:sum_adds]] some adds together the values in a numeric field. For example,
[[beat:sum_example]] some of average would add the values in the average field for the
selected records. [[beat:count_counts]] Count, count selected records or values,
right? [[beat:count_example]] A query could count how many students have not paid
their fees. [[beat:count_query]] It selects count of a student ID from the student
table and filters for p -page equal to false. [[beat:distinguish]] Be careful to
distinguish the two functions, okay? [[beat:sum_numeric]] is some ads numeric values
count counts, all right? All right, [[beat:predict_open]] let's practice predicting a
query's output, okay? [[beat:disciplined]] Use a discipline process.
[[beat:step_from]] First, identify the table named after from, right?
[[beat:step_where]] Next, check each record against where condition.
[[beat:step_discard]] Discard any record that does not satisfy the condition, okay?
[[beat:step_select]] then keep only the fields requested by select or calculate the
requested function. [[beat:step_order]] Finally, apply order by to sort the remaining
results. For example, [[beat:predict_example]] imagine selecting name and average,
where average is at least 70, [[beat:then_sorting]] then sorting by average is in
descending order, right? [[beat:aisha_qualifies]] So Aisha's average is 78 .5, so she
calls. [[beat:bilal_excluded]] Bilal's average is 64. So he's excluded, right?
[[beat:chen_qualifies]] Chen's address is 91 .5, so she called. [[beat:chen_first]]
The output contains Chen first, followed by Aisha, because the highest average was
shown first. [[beat:prevents_mistakes]] This process helps prevent mistakes when a
query contains several causes, right? Now remember, [[beat:design_open]] a database
table should be designed from the requirements, right? [[beat:identify_entity]] It
starts by identifying the entity you need to store. [[beat:entity_examples]] An entity
might be a book, a student, a product, or an appointment. [[beat:one_field_each]] You
need one field for each required attribute. [[beat:avoid_several]] And avoid placing
several separate facts into one field. [[beat:choose_types]] Choose a data type that
suits each field. [[beat:select_key]] Then select primary key that uniquely identifies
every record. [[beat:add_validation]] And finally, add validation rules that match the
requirements. Now here's an example, so of course [[beat:bookstore]] the bookstore
needs to store each book's unique printed code, okay, [[beat:book_fields]] title,
price, publication dates, and whether the book is in stock. [[beat:code_key]] The book
code could be stored as text and used as the primary key. [[beat:title_presence]] The
title could be text and have a present set so it cannot be left back.
[[beat:price_real]] The price could be stored as a real number, check to make sure it
is greater than zero. right? [[beat:date_field]] The publication date could use a date
type, right? [[beat:stock_boolean]] The in -stock field could be Boolean because it
has only two possible states, right? In -stock or not in -stock.
[[beat:each_decision]] So each design decision should relate to the data and how the
system will use it. Okay? [[beat:validation_open]] And then validation is important,
right? [[beat:validation_checks]] Validation checks whether input follows rules and is
reasonable. [[beat:range_check]] Our range can make sure a price is above zero.
[[beat:presence_check]] A presence check can make sure a required title has been
entered, right? [[beat:cannot_prove]] Validation cannot prove that data is true,
right? [[beat:ninety_nine]] A price of 99 might be greater than zero and pass the
range check, it is still could be, you know, [[beat:could_be_wrong]] incorrect if the
actual price is 9 .99 cents, right? [[beat:improves_quality]] So validation improves
data quality, but it does not guarantee correctness. [[beat:exam_answer]] In an exam
answer, explain what the validation rule checks and what it cannot establish. Get it?
All right, [[beat:recap_open]] so let's recap chapter nine. [[beat:r_field]] A field
is one attribute or column, okay? [[beat:r_record]] A record is a a complete set of
fields about one entity, [[beat:r_table]] a table contains related records with the
same field. All right. [[beat:r_types]] So you should choose data types based on
information stored and the operations that will be performed. Get it? [[beat:r_key]] A
primary key must uniquely and reliably identify each record. [[beat:r_select]] So in
SQL, select chooses the result, all right. [[beat:r_from]] from identifies the table,
where filters records and order by source the output. [[beat:r_and]] And requires both
conditions to be true [[beat:r_or]] or requires at least one condition to be true.
[[beat:r_sum]] Some adds numeric values, right? [[beat:r_count]] Count counts records
are valid, all right? [[beat:r_predict]] So when predicting output, apply the where
condition to each record, keep the requested request, right? [[beat:r_sort]] and then
sort it, sort if ordered by its present. When you, in the exam, right,
[[beat:habits_open]] when you answer database questions, be precise about what each
field represents. [[beat:habit_key]] Choose a primary key that is stay unique, not
merely one that looks unique in a small example, right? [[beat:habit_order]] Write SQL
clauses in the correct order. [[beat:habit_conditions]] Check every condition in the
where clause. [[beat:habit_validation]] And remember that validation checks whether
data follows rule. [[beat:not_prove]] It does not provide prove that data is correct.
All right, [[beat:workbook]] so use the chapter nine questions in all level computer
science interactive exam workbook. [[beat:ordered_it]] I hope you've already ordered
it. If not, then the link isn't, you can, you already have the link, you can order it.
[[beat:practice]] Practice, practice, practice, all right. [[beat:close]] Practice
designing tables and tracing All right.
