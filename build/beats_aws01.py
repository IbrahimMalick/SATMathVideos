"""Beat placement for AWS01, the SAA-C03 exam-update explainer.

Run from the repo root:

    python build/beats_aws01.py

The recording holds two takes. He reads the opening, stops with "I'll
take it again", and reads it through properly from there, then adds a
few words of chatter after the sign-off. So the upload is cut into
three on anchors, and only the middle piece is the video:

    python build/transcribe.py audio/AWS01-saa-c03-raw.m4a \\
        --model small --language en
    python build/segment.py audio/AWS01-saa-c03-raw.words.json \\
        --audio audio/AWS01-saa-c03-raw.m4a \\
        --cut AWS01-discard-take1 \\
        --cut AWS01-saa-c03="are you preparing for the AWS Solutions \\
Architect Associate exam Before you study make sure you're using the \\
current exam guide okay" \\
        --cut AWS01-tail="but that'd be cool" \\
        --pad 0.5

That leaves audio/AWS01-saa-c03.m4a, 548.6 seconds of 1142 words, with
half a second of room at each end. The first take (55.8s) and the tail
(11.4s) are not kept: neither holds anything the second take does not
say better. Re-running the command above rebuilds all three from the
raw file.

``build/repair_loops.find_loops`` reports no loops.

Anchors are copied from the transcript as it came out, mis-hearings and
all, never from the written script. The transcriber heard "SAACO3" and
"SAA CO3" for SAA-C03, "the exact test now" for what the exam tests,
"Elastic Reference, Inference" where he corrected himself mid-word, "15
questions are on a score" for unscored, "this core content" and "this
code content" for the scored content, "public and private subjects" and
"a private settlement" for subnets, "an availability zone field" for a
failure, "And shift to your lab" for check whether your lab, "It must
fix the scenario" for fit, and "The fastest guide revision" for the
latest. A phrase corrected to the script would not be in the audio.

One thing he says differs from his script in substance rather than
spelling. At "Design resilient accounts for 24%" he skips Design
High-Performing Architectures and gives its 24% to Resilient, which the
guide weights at 26%. The figure is built from the guide's weights --
four blocks, correctly sized -- but only the two percentages he says
correctly are printed on it, so nothing on screen contradicts what he
is saying while he says it. scenes/cloud/aws_saa_c03.py says the same
where the beats are spent.
"""

from mkbeats import build

BEATS = [
    # ------------------------------------------------------- 0. opening
    ("open", "are you preparing for the AWS Solutions Architect Associate "
             "exam"),
    ("current_guide", "Before you study make sure you're using the current "
                      "exam guide"),
    ("still_c03", "The exam is still called SAACO3"),
    ("recent_updates", "but AWS has made some recent updates"),
    ("not_new_exam", "The exam content hasn't changed a lot but there have "
                     "been some changes"),
    ("in_this_video", "So in this video I will explain what changed"),
    ("study_plan", "how to build a practical study plan that helps you "
                   "understand the architecture decisions"),
    ("ace_it", "and how to actually ace the exam"),

    # --------------------------------------------------- 1. the guide update
    ("version", "So the latest version is one that one published on October "
                "29th"),
    ("transcoder_out", "Amazon Elastic Transcoder was removed from the in "
                       "-scope service list"),
    ("five_removed", "AWS Deep Composer Amazon DevOps Guru Amazon Elastic"),
    ("blockchain", "Inference Amazon Managed Blockchain Amazon Sumerian "
                   "were removed from the out -of -scope list"),
    ("treat_as", "So treat this as change to the service references"),
    ("not_throw_out", "Not a reason to throw out this study plan"),
    ("check_again", "AWS reviews exam guides periodically so check the "
                    "current guide again before your exam"),

    # ------------------------------------------------- 2. shortened names
    ("short_forms", "Some service names may also appear in shorter forms"),
    ("sns_example", "a question may say Amazon SNS instead of spelling out "
                    "Amazon Simple Notification Service"),
    ("help_feature", "AWS says the exams help features includes a list of "
                     "these short names"),
    ("learn_common", "Still learn the common abbreviations you will see in "
                     "AWS architecture"),
    ("abbrevs", "such as S3 EC2 IAM and VPC"),

    # ----------------------------------------------- 3. the four domains
    ("four_domains", "The exam has four content domains"),
    ("secure_30", "Design secure architecture accounts for 30 % of this "
                  "core content"),
    ("resilient", "Design resilient accounts for 24 %"),
    ("cost_20", "and design cost -optimized architectures account for 20%"),
    ("more_than_half", "Security and resilience together make up more than "
                       "half of this code content"),
    ("strong_attention", "So give those areas a strong attention"),
    ("dont_neglect", "But don't neglect performance or cost"),
    ("select_architecture", "The exam is testing your ability to select an "
                            "architecture that meets the requirements"),
    ("not_names", "Not simply your ability to recognize service names"),

    # --------------------------------------------------- 4. the exam format
    ("time_questions", "You'll have 130 minutes to answer 65 questions"),
    ("unscored", "15 questions are on a score and AWS doesn't identify "
                 "which ones"),
    ("every_counts", "So treat every question as if it counts"),
    ("passing_720", "The passing score is 720 on a scale the score from 100 "
                    "-1000"),
    ("need_720", "you need to get 720"),
    ("compensatory", "AWS uses you know compensatory scoring"),
    ("pass_overall", "So you need to pass overall You don't have to pass "
                     "each domain separately"),
    ("scenarios", "So many questions describe a situation and ask you to "
                  "choose the solution that best fits"),
    ("watch_for", "So watch for requirements like lowest cost high "
                  "availability minimal operation work"),
    ("determine", "Those details often determine which answer is best"),

    # ------------------------------------------ 5. compare by the problem
    ("mistake", "A common study mistake is memorizing a long service list"),
    ("instead_compare", "Instead compare services by the problem they "
                        "solve"),
    ("storage", "For storage note the difference between object storage and "
                "S3 block storage and EBS"),
    ("databases", "For database compare relational options such as RDS and "
                  "Aurora with non -relational options such as DynamoDB"),
    ("access_patterns", "Think about the application access patterns the "
                        "scaling needs"),
    ("messaging", "For messaging and events learn the different roles of "
                  "SQS SNS and EventBridge"),
    ("queue_or_route", "does the design need a queue publish and subscribe "
                       "messaging or event routing"),
    ("write_down", "For every service write down what problem it solves"),
    ("what_it_costs", "what it costs or requires operationally"),
    ("what_it_doesnt", "And what it does not do"),
    ("separate_similar", "That last question helps you separate you know "
                         "services that sound similar"),

    # ---------------------------------------------- 6. the six-week plan
    ("six_weeks", "here is a six week plan you can adjust to your "
                  "experience"),
    ("week_one", "In week one read the exam guide and take a practice "
                 "question set"),
    ("dont_worry", "Don't worry about the score yet"),
    ("identify_gaps", "that use it to identify gaps"),
    ("weeks_two_three", "In weeks two and three focus on security and "
                        "resilience"),
    ("topics_list", "identity and access encryption network controls "
                    "backups disaster recovery"),
    ("sketch", "A sketch of small designs and explain why each component"),
    ("weeks_four_five", "In weeks four and five focus on performance and "
                        "cost"),
    ("compare_options", "compare compute the storage database and "
                        "networking options"),
    ("ask_what_changes", "Ask what changes when you know when reads greatly "
                         "outnumber writes"),
    ("regions", "when users are spread across regions or when a workload "
                "runs only occasionally"),
    ("week_six", "In week six take a time practice exam"),
    ("review_every", "review every answer including correct answers you "
                     "guessed"),
    ("group_mistakes", "Group mistakes by cause right missing knowledge"),
    ("then_study", "or rushing right then study those gaps"),

    # -------------------------------------------------- 7. hands-on work
    ("hands_on", "Small hands -on exercises make architecture concepts "
                 "easier to remember"),
    ("build_vpc", "Try building a basic VPC with public and private "
                  "subjects"),
    ("add_workload", "Add a simple compute workload so with a storage and a "
                     "database or queue"),
    ("change_requirement", "Then change your requirement restrict access "
                           "add redundancy"),
    ("explain_reason", "As you work explain the reason for each choice"),
    ("why_private", "Why put a resource in a private settlement"),
    ("managed_service", "When would a managed service reduce operational "
                        "effort"),
    ("az_failure", "What needs to change if the application must keep "
                   "working through an availability zone field"),
    ("billable", "And shift to your lab creates billable resources and "
                 "delete them when you are finished"),
    ("dont_let_run", "don't let the billable services run"),

    # --------------------------------------------- 8. scenario questions
    ("plausible", "When several answers look plausible use a simple "
                  "process"),
    ("main_goal", "First identify the main goal security availability "
                  "performance costs or reduced operations"),
    ("constraints", "Next find the constraints"),
    ("look_for", "Look for the existing databases traffic patterns recovery "
                 "targets"),
    ("eliminate", "Then eliminate answers that violate a requirement"),
    ("best_fit", "Finally choose the option that best meets the "
                 "requirements with the fewest avoidable tradeoffs"),
    ("not_just_works", "Don't choose an answer just because it could"),
    ("must_fit", "It must fix the scenario in front of you in the "
                 "question"),

    # ------------------------------------------- 9. practice, and the close
    ("practice_exams", "And use practice exams to find weaknesses not as a "
                       "substitute for learning"),
    ("explain_why", "After every question explain why the right answer "
                    "fits"),
    ("error_log", "Keep a short error log and review it every few days"),
    ("exam_day", "On exam day you'll have about two minutes per question on "
                 "average"),
    ("flag_return", "Flags one that need another look and return to them"),
    ("multi_response", "For multiple response questions check how many "
                       "answers are requested"),
    ("reminder", "The fastest guide revision is a reminder to study current "
                 "material"),
    ("core_skill", "But the core skill is sound architectural judgment"),
    ("understand_compare", "understand the requirements compare the trade "
                           "-offs and choose the design that fits"),
    ("cta", "If you're preparing for an SAA CO3 and one guided support "
            "visit the digital tutor"),
    ("subscribe", "or subscribe for more practical cloud and certification "
                  "lessons"),
    ("comments", "Let me know in the comments which SAA CO3 topic you are"),
]

NOTE = ("AWS SAA-C03 exam-update explainer. The second take, cut out of a "
        "two-take recording. Anchors copied from the transcript, "
        "mis-hearings and all.")

if __name__ == "__main__":
    build("AWS01-saa-c03", "cloud.aws_saa_c03", BEATS, "AWS01-saa-c03", NOTE)
