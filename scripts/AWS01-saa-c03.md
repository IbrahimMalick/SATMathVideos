---
scene: cloud.aws_saa_c03
---

<!-- AWS SAA-C03 exam-update explainer. The second take, cut out of a two-take recording. Anchors copied from the transcript, mis-hearings and all. -->

[[beat:open]] are you preparing for the AWS Solutions Architect Associate exam?
[[beat:current_guide]] Before you study, make sure you're using the current exam
guide, okay? [[beat:still_c03]] The exam is still called SAACO3,
[[beat:recent_updates]] but AWS has made some recent updates. [[beat:not_new_exam]]
The exam content hasn't changed a lot, but there have been some changes.
[[beat:in_this_video]] So in this video, I will explain what changed and what the
exact test now, and [[beat:study_plan]] how to build a practical study plan that helps
you understand the architecture decisions behind the questions [[beat:ace_it]] and how
to actually ace the exam. [[beat:version]] So the latest version is one that one
published on October 29th, 2026. [[beat:transcoder_out]] Amazon Elastic Transcoder was
removed from the in -scope service list. [[beat:five_removed]] AWS Deep Composer,
Amazon DevOps Guru, Amazon Elastic Reference, [[beat:blockchain]] Inference Amazon
Managed Blockchain, Amazon Sumerian were removed from the out -of -scope list.
[[beat:treat_as]] So treat this as change to the service references, right?
[[beat:not_throw_out]] Not a reason to throw out this study plan. [[beat:check_again]]
AWS reviews exam guides periodically, so check the current guide again before your
exam. [[beat:short_forms]] Some service names may also appear in shorter forms. For
example, [[beat:sns_example]] a question may say Amazon SNS instead of spelling out
Amazon Simple Notification Service, okay? [[beat:help_feature]] AWS says the exams
help features includes a list of these short names and their full names.
[[beat:learn_common]] Still, learn the common abbreviations you will see in AWS
architecture [[beat:abbrevs]] such as S3, EC2, IAM, and VPC. [[beat:four_domains]] The
exam has four content domains. [[beat:secure_30]] Design, secure architecture accounts
for 30 % of this core content. [[beat:resilient]] Design resilient accounts for 24 %
[[beat:cost_20]] and design cost -optimized architectures account for 20%.
[[beat:more_than_half]] Security and resilience together make up more than half of
this code content. [[beat:strong_attention]] So give those areas a strong attention.
[[beat:dont_neglect]] But don't neglect performance or cost.
[[beat:select_architecture]] The exam is testing your ability to select an
architecture that meets the requirements, [[beat:not_names]] Not simply your ability
to recognize service names, okay? [[beat:time_questions]] You'll have 130 minutes to
answer 65 questions. [[beat:unscored]] 15 questions are on a score, and AWS doesn't
identify which ones. [[beat:every_counts]] So treat every question as if it counts.
[[beat:passing_720]] The passing score is 720 on a scale, the score from 100 -1000.
Out of 1100, [[beat:need_720]] you need to get 720. and 20. [[beat:compensatory]] AWS
uses, you know, compensatory scoring. [[beat:pass_overall]] So you need to pass
overall. You don't have to pass each domain separately. [[beat:scenarios]] So many
questions describe a situation and ask you to choose the solution that best fits.
[[beat:watch_for]] So watch for requirements like lowest cost, high availability,
minimal operation work, or few changes to an existing application. [[beat:determine]]
Those details often determine which answer is best. [[beat:mistake]] A common study
mistake is memorizing a long service list without learning what to use a service or
when to use a service. [[beat:instead_compare]] Instead, compare services by the
problem they solve. [[beat:storage]] For storage, note the difference between object
storage and S3, block storage and EBS, and file storage in EFS. [[beat:databases]] For
database, compare relational options such as RDS and Aurora with non -relational
options such as DynamoDB. [[beat:access_patterns]] Think about the application access
patterns, the scaling needs, and how much operation work the team can manage.
[[beat:messaging]] For messaging and events, learn the different roles of SQS, SNS,
and EventBridge. Ask yourself, [[beat:queue_or_route]] does the design need a queue,
publish and subscribe messaging, or event routing? [[beat:write_down]] For every
service, write down what problem it solves. When you would, when you would choose it,
[[beat:what_it_costs]] what it costs or requires operationally, right?
[[beat:what_it_doesnt]] And what it does not do. [[beat:separate_similar]] That last
question helps you separate, you know, services that sound similar. Now,
[[beat:six_weeks]] here is a six week plan you can adjust to your experience in a
schedule. [[beat:week_one]] In week one, read the exam guide and take a practice
question set to find your starting point, right? [[beat:dont_worry]] Don't worry about
the score yet. [[beat:identify_gaps]] that use it to identify gaps.
[[beat:weeks_two_three]] In weeks two and three, focus on security and resilience,
[[beat:topics_list]] identity and access, encryption, network controls, backups,
disaster recovery, high availability, scaling, and loosely coupled architecture, okay?
[[beat:sketch]] A sketch of small designs and explain why each component, you know,
belongs there. [[beat:weeks_four_five]] In weeks four and five, focus on performance
and cost. you know, [[beat:compare_options]] compare compute, the storage database and
networking options. [[beat:ask_what_changes]] Ask what changes when, you know, when
reads greatly outnumber writes, okay, [[beat:regions]] when users are spread across
regions, or when a workload runs only occasionally. [[beat:week_six]] In week six,
take a time practice exam, [[beat:review_every]] review every answer, including
correct answers you guessed. [[beat:group_mistakes]] Group mistakes by cause, right,
missing knowledge, or a misrequirement, or confusing two services, [[beat:then_study]]
or rushing, right, then study those gaps. [[beat:hands_on]] Small hands -on exercises
make architecture concepts easier to remember. [[beat:build_vpc]] Try building a basic
VPC with public and private subjects. [[beat:add_workload]] Add a simple compute
workload, so with a storage and a database or queue, right?
[[beat:change_requirement]] Then change your requirement, restrict access, add
redundancy, improve response time, reduce cost. [[beat:explain_reason]] As you work,
explain the reason for each choice, okay? [[beat:why_private]] Why put a resource in a
private settlement? [[beat:managed_service]] When would a managed service reduce
operational effort? [[beat:az_failure]] What needs to change if the application must
keep working through an availability zone field, okay? [[beat:billable]] And shift to
your lab, creates billable resources and delete them when you are finished, right?
That's the extremely important thing. One thing that if you wanna keep away from this
lesson is that [[beat:dont_let_run]] don't let the billable services run, okay?
[[beat:plausible]] When several answers look plausible, use a simple process, okay?
[[beat:main_goal]] First, identify the main goal, security, availability, performance
costs or reduced operations. [[beat:constraints]] Next, find the constraints.
[[beat:look_for]] Look for the existing databases, traffic patterns, recovery targets,
data retention requirements, and limits on code changes. [[beat:eliminate]] Then
eliminate answers that violate a requirement, add unnecessary complexity, or don't
solve the problem. [[beat:best_fit]] Finally, choose the option that best meets the
requirements with the fewest avoidable tradeoffs. [[beat:not_just_works]] Don't choose
an answer just because it could, you know, it could work in some ways and works.
[[beat:must_fit]] It must fix the scenario in front of you in the question.
[[beat:practice_exams]] And use practice exams to find weaknesses, not as a substitute
for learning, okay? [[beat:explain_why]] After every question, explain why the right
answer fits and why the tempting alternatives don't, right? [[beat:error_log]] Keep a
short error log and review it every few days, all right? [[beat:exam_day]] On exam
day, you'll have about two minutes per question on average. So answer questions you
understand. [[beat:flag_return]] Flags one that need another look and return to them.
[[beat:multi_response]] For multiple response questions, check how many answers are
requested and test each choice against the scenario. [[beat:reminder]] The fastest
guide revision is a reminder to study current material. [[beat:core_skill]] But the
core skill is sound architectural judgment, [[beat:understand_compare]] understand the
requirements, compare the trade -offs, and choose the design that fits. [[beat:cta]]
If you're preparing for an SAA CO3 and one guided support, visit the digital tutor
.net slash aws dash SAA, [[beat:subscribe]] or subscribe for more practical cloud and
certification lessons. [[beat:comments]] Let me know in the comments which SAA CO3
topic you are studying
