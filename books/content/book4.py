"""Balbal Book 4 · Foundation (Stage 4, B1 → B1+). Single source for build_level.py.

Same format as book3.py. arabic="none": only the word meanings are printed in Arabic, so goals,
grammar (`ar`), say, dialog, talk and challenge carry "-" in their Arabic field, and the grammar
box shows the English note in `en` instead.

Topics follow the platform's Stage 4 General English units (content/general/stage4.ts): turning
points, sorting problems out, better habits, on the move, people in our lives, home and housing,
life online, sport and competition, arts and entertainment, getting a job, plus learning and
science. Grammar moves from B1 to B1+: past perfect continuous, indirect questions, present
perfect continuous, modifying comparatives, reported speech, have something done, modals of
deduction, non-defining relative clauses, the third conditional and wish, linking words for
contrast, and the passive in every tense.
"""

BOOK = {
    "n": 4, "level": "B1+", "stage": "Stage 4 · B1 → B1+", "title": "Foundation",
    "title_ar": "الأساس", "arabic": "none", "prev_words": 2483,
    "audio_path": "/books/b4",  # audio page on the site; QR codes open <site>/books/b4#<unit>.<n>
    "cover_pics": ["🔀", "🛠️", "🏃", "🚆", "👥", "🏠", "🌐", "🏆", "🎭", "💼", "📚", "🔬"],
    "promise": "Twelve units for a solid B1+: about 800 new words, the grammar for longer answers, and IELTS speaking practice in every unit.",
    "promise_ar": "اثنتا عشرة وحدة لمستوى B1+ متين: نحو 800 كلمة جديدة، والقواعد التي تحتاجها لإجابات أطول، وتدريب على محادثة الآيلتس في كل وحدة.",
    # The IELTS speaking page (templates/level.html): what it asks grows from book to book.
    "ielts": {
        "part1": "Answer in 2–3 sentences: your answer, a reason and an example.",
        "part2": "One minute to prepare: write notes, not sentences. Then speak for up to two minutes.",
        "part3": "Give your opinion, a reason and an example.",
        "checks": [("Fluency and Coherence", "I linked my ideas: first, also, however, so."),
                   ("Lexical Resource", "I used 6+ words and a word partner from this unit."),
                   ("Grammatical Range and Accuracy", "I used this unit's grammar and some longer sentences."),
                   ("Pronunciation", "I stressed the important words.")],
        "part2_marks": ["1½ minutes", "2 minutes", "all four points", "I spoke from notes"],
    },
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["8+ new words", "3 word partners", "the grammar", "however, so, although"],
    "outcomes": [
        ("🗣️", "Explain problems, choices and changes in your life", "تشرح المشكلات والقرارات والتغييرات في حياتك"),
        ("🔁", "Report what people said and asked", "تنقل كلام الناس وأسئلتهم"),
        ("🎯", "Give longer IELTS answers with linking words", "تعطي إجابات آيلتس أطول بأدوات الربط"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="turningpoints", icon="🔀", title="Turning points", ar="نقاط التحوّل",
goals=[("I can talk about important moments and decisions in my life.", "-"),
       ("I can say what had been happening before something else happened.", "-"),
       ("I can explain how a moment changed my life.", "-")],
words="""
🔀 | turning point | نقطة تحوّل | Moving to Riyadh was a turning point in my life.
🧭 | milestone | محطة مهمة | Graduating was a big milestone.
🎯 | decisive | حاسم | It was a decisive moment.
🔁 | life-changing | يغيّر الحياة | It was a life-changing experience.
⚖️ | dilemma | معضلة | I faced a difficult dilemma.
🤔 | hesitate | يتردّد | Don't hesitate to ask for help.
🎲 | take a risk | يخاطر | Sometimes you have to take a risk.
🧗 | leap of faith | قفزة إيمان (مخاطرة بثقة) | Quitting my job was a leap of faith.
🔚 | resign | يستقيل | I decided to resign.
🆕 | fresh start | بداية جديدة | I needed a fresh start.
🧳 | relocate | ينتقل (للعيش أو العمل) | The company asked me to relocate to Dammam.
🌍 | emigrate | يهاجر | His family decided to emigrate to Canada.
🏠 | settle in | يتأقلم في مكان جديد | It took a year to settle in.
🧑‍🤝‍🧑 | adapt | يتكيّف | Children adapt quickly.
🔄 | adjust | يتأقلم | It's hard to adjust to a new culture.
😰 | overwhelmed | مثقل، مغمور | I felt overwhelmed at first.
😟 | uncertain | غير متأكد | The future was uncertain.
😮‍💨 | a weight off my shoulders | حمل أُزيح عن كاهلي | Finishing the exam was a weight off my shoulders.
🙌 | breakthrough | إنجاز مفاجئ | The new method was a real breakthrough.
💡 | realisation | إدراك | I came to the realisation that I needed a change.
🧠 | eye-opening | مُنير، يكشف الحقيقة | Living abroad was eye-opening.
🪞 | reflect on | يتأمّل في | I often reflect on that year.
🔙 | look back | ينظر إلى الوراء | When I look back, I have no regrets.
😔 | no regrets | بلا ندم | I have no regrets.
🍀 | stroke of luck | ضربة حظ | Meeting him was a stroke of luck.
🤝 | by chance | بالصدفة | We met by chance at the airport.
⏳ | at the time | في ذلك الوقت | At the time, I didn't understand.
🕰️ | in hindsight | بعد فوات الأوان، عند التفكير لاحقًا | In hindsight, it was the right decision.
⏱️ | out of the blue | فجأة دون مقدمات | The offer came out of the blue.
🔑 | crucial | حاسم، مهم جدًا | It was a crucial decision.
🧩 | consequence | عاقبة، نتيجة | Every choice has a consequence.
🌱 | outcome | نتيجة | I was happy with the outcome.
📉 | setback | انتكاسة | Losing the job was a setback.
🧗 | overcome | يتغلّب على | She managed to overcome many problems.
💪 | resilient | قادر على التعافي، صامد | Children are very resilient.
🙏 | supportive | داعم | My family was very supportive.
🧑‍🏫 | influential | مؤثّر | My teacher was very influential.
🗣️ | inspire | يُلهم | Her story will inspire you.
✨ | inspiring | مُلهِم | It was an inspiring speech.
🌟 | role | دور | He played a big role in my success.
🎓 | graduate from | يتخرّج من | I'm going to graduate from King Saud University.
💼 | first job | أول وظيفة | My first job was in a bank.
🏢 | career change | تغيير المسار المهني | A career change at 35 isn't easy.
👶 | become a parent | يصبح والدًا | Nothing prepares you to become a parent.
💍 | engagement | خطوبة | Their engagement was a big surprise.
🏡 | leave home | يغادر بيت العائلة | I was eighteen when I had to leave home.
🧑‍🎓 | independent | مستقل | Living alone made me independent.
💸 | financial | مالي | We had some financial problems.
🩺 | health scare | قلق صحي مفاجئ | A health scare made me change my habits.
🔥 | wake-up call | جرس إنذار | The illness was a wake-up call.
🔁 | turn around | يغيّر الوضع للأفضل | She managed to turn around her life.
🧱 | rebuild | يعيد بناء | I had to rebuild my life.
🌄 | new chapter | فصل جديد | Moving abroad started a new chapter.
⛰️ | ups and downs | تقلّبات الحياة | Life has its ups and downs.
🛤️ | path | طريق، مسار | I chose a different path.
⚖️ | weigh up | يوازن بين | Weigh up the pros and cons.
➕ | pros and cons | الإيجابيات والسلبيات | What are the pros and cons?
🔐 | commit to | يلتزم بـ | I decided to commit to the plan.
📆 | from then on | منذ ذلك الحين | From then on, I studied every day.
🧭 | had been working | كان يعمل (لفترة قبل ذلك) | I had been working there for five years when I left.
🌧️ | had been raining | كانت تمطر (لفترة) | It had been raining all day.
😴 | had been waiting | كان ينتظر (لفترة) | We had been waiting for an hour when the bus came.
🎬 | memorable moment | لحظة لا تُنسى | It was a memorable moment.
🙂 | content | راضٍ | I'm content with my life now.
🔄 | change of heart | تغيّر الرأي | He had a change of heart.
""",
partners="""
a turning point in my life | نقطة تحوّل في حياتي
take a risk | يخاطر
make a fresh start | يبدأ بداية جديدة
settle in | يتأقلم
in hindsight | عند التفكير لاحقًا
weigh up the pros and cons | يوازن بين الإيجابيات والسلبيات
a wake-up call | جرس إنذار
start from scratch | يبدأ من الصفر
"""
,
grammar=dict(title="Past perfect continuous: had been doing", ar="-",
en="Use had been + -ing for an action that was in progress for some time before another moment in the past: I had been working there for ten years when I decided to leave. Use the past perfect simple for a finished action before that moment: I had saved enough money.",
rows=[("Duration before", "had been + -ing", "She had been studying for hours."), ("Finished before", "had + past participle", "He had already left."),
      ("With how long", "How long had you been…?", "How long had you been living there?"), ("Reason", "…because I had been…", "I was tired because I had been running.")],
practice="""
I ___ (work) there for five years when I quit. | had been working
They were wet because they ___ (walk) in the rain. | had been walking
When she finally arrived, I ___ been waiting for an hour. | had
By 2020, she ___ (save) enough money. | had saved
We had been ___ (live) in Abha for years before we moved. | living
"""),
say="""
Moving abroad was a turning point in my life. | -
I had been working in the same job for ten years, so I needed a fresh start. | -
In hindsight, it was the best decision I've ever made. | -
It wasn't easy to settle in, but I learned to adapt. | -
Before I decided, I weighed up the pros and cons. | -
Life has its ups and downs, but I have no regrets. | -
""",
dialog="""
A | What made you change career? | -
B | I had been working as an accountant for years, and I wasn't happy. | -
A | Was it a difficult decision? | -
B | Very. It felt like a leap of faith, but my family was really supportive. | -
A | And now? | -
B | I'm a designer. I had to start from scratch, but in hindsight, it was the right choice. | -
""",
talk=[("What was a turning point in your life?", "-", "A turning point was when ___."),
      ("Describe a difficult decision you made.", "-", "I had been ___, so I decided to ___."),
      ("Who has influenced you the most?", "-", "___ has influenced me because ___."),
      ("Do you have any regrets?", "-", "In hindsight, I wish ___.")],
challenge=("Talk for 60 seconds about a turning point in your life: what had been happening before, what you decided and how it changed you.", "-"),
speaking=dict(
    part1=["Do you like change, or do you prefer routine?", "What's an important decision you made recently?",
           "Have you ever moved to a new place?", "Who do you talk to before big decisions?"],
    part2=dict(topic="Describe an important decision you made.",
               points=["what the decision was", "when you made it", "what you had been doing before it", "and explain how it changed your life"]),
    part3=["Why do some people find it hard to make decisions?", "Should young people make big decisions on their own?",
           "How do important life events change people?"])),

# ─────────────────────────────────────────────── 2
dict(id="sortingout", icon="🛠️", title="Sorting it out", ar="حل المشكلات",
goals=[("I can explain a problem and ask for a solution politely.", "-"),
       ("I can ask indirect questions: Could you tell me…?", "-"),
       ("I can negotiate and reach an agreement.", "-")],
words="""
🛠️ | get to the bottom of | يصل إلى أصل (المشكلة) | Let's get to the bottom of this problem.
🧩 | resolve | يحل (خلافًا) | We managed to resolve the issue.
❓ | issue | مسألة، مشكلة | There's an issue with my account.
⚠️ | misunderstanding | سوء فهم | It was just a misunderstanding.
🔀 | mix-up | خلط، لخبطة | There was a mix-up with the booking.
🧾 | billing error | خطأ في الفاتورة | There's a billing error on my statement.
📄 | bank statement | كشف حساب بنكي | Check your bank statement.
🧑‍💼 | customer services | خدمة العملاء | I called customer services three times.
☎️ | helpline | خط المساعدة | Call the helpline for free.
⏳ | on hold | قيد الانتظار (على الهاتف) | I was on hold for forty minutes.
🔢 | reference number | رقم مرجعي | Can I have your reference number?
🎫 | ticket number | رقم الطلب | Your ticket number is 4521.
📧 | follow up | يتابع | I'll follow up by email.
🆙 | escalate | يرفع (الشكوى لمستوى أعلى) | Please escalate this to your manager.
🧑‍⚖️ | dispute | نزاع | We have a dispute with the landlord.
🤝 | compromise | حل وسط | Let's find a compromise.
⚖️ | negotiate | يتفاوض | You can negotiate the price.
🤝 | reach an agreement | يتوصّل إلى اتفاق | We finally managed to reach an agreement.
✅ | settle | يسوّي (خلافًا) | They want to settle the dispute.
💬 | point of view | وجهة نظر | I understand your point of view.
🙋 | concern | قلق، مخاوف | I have a concern about the contract.
😤 | dissatisfied | غير راضٍ | I'm dissatisfied with the service.
😠 | unacceptable | غير مقبول | This delay is unacceptable.
🙇 | apology | اعتذار | I'm still waiting for an apology.
🧾 | compensate | يعوّض | They agreed to compensate us.
💳 | charge twice | يخصم مرتين | Did they charge twice for the same order?
🔙 | reimburse | يعيد المبلغ | The company will reimburse your costs.
🧾 | cancel a subscription | يلغي اشتراكًا | How do I cancel a subscription?
📆 | renew | يجدّد | I forgot to renew my contract.
⏰ | valid | ساري المفعول | Is my membership still valid?
🔒 | frozen | مجمّد | My card is frozen.
🔓 | unlock | يفتح القفل | Can you unlock my account?
🪪 | verify | يتحقّق من | We need to verify your identity.
🧑‍💻 | identity | الهوية | Please confirm your identity.
📑 | paperwork | الأوراق الرسمية | There's a lot of paperwork.
🏛️ | bureaucracy | البيروقراطية | I hate bureaucracy.
🧾 | form | استمارة | Please fill in this form.
📝 | fill in | يملأ (استمارة) | Fill in your name and address.
📤 | submit | يقدّم، يرسل | Submit the form online.
⌛ | processing time | مدة المعالجة | The processing time is five days.
📬 | in writing | كتابيًا | Can I have that in writing?
📨 | formal complaint | شكوى رسمية | I'd like to make a formal complaint.
🧑‍⚖️ | rights | حقوق | Know your rights as a customer.
🔎 | look into | يبحث في (مشكلة) | I'll look into it right away.
📞 | get back to | يعاود التواصل مع | I'll get back to you tomorrow.
🗂️ | deal with | يتعامل مع | Who can deal with my complaint?
🧘 | stay calm | يبقى هادئًا | Try to stay calm.
🙂 | courteous | لبق | Being courteous usually works.
😡 | lose your temper | يفقد أعصابه | Don't lose your temper.
🤬 | dismissive | مستخِف | The receptionist was dismissive.
🙏 | tolerant | متسامح، صبور | Thank you for being so tolerant.
🧑‍🤝‍🧑 | flatmate | شريك السكن | My flatmate never cleans.
🧽 | chores | أعمال المنزل | Let's share the chores.
🔊 | noisy neighbours | جيران مزعجون | We have noisy neighbours.
📜 | agreement | اتفاق | We signed an agreement.
🗳️ | fair solution | حل عادل | We need a fair solution.
🧭 | option | خيار | Is there another option?
🔁 | backup plan | خطة احتياطية | Is there a backup plan?
💡 | workable | قابل للتطبيق | It's a workable solution.
🧠 | approach | أسلوب، طريقة | We need a different approach.
🤷 | I was wondering | كنت أتساءل | I was wondering if you could help me.
❔ | could you tell me | هل يمكنك أن تخبرني | Could you tell me where the office is?
❓ | do you know | هل تعرف | Do you know when it opens?
🙋 | I'd like to know | أود أن أعرف | I'd like to know why my card was blocked.
🧾 | at your earliest convenience | في أقرب فرصة ممكنة | Please reply at your earliest convenience.
🔄 | in the meantime | في هذه الأثناء | In the meantime, please wait.
""",
partners="""
sort out a problem | يحل مشكلة
put someone on hold | يضع شخصًا على الانتظار
reach an agreement | يتوصّل إلى اتفاق
find a compromise | يجد حلًا وسطًا
make a formal complaint | يقدّم شكوى رسمية
look into it | يبحث في الأمر
get back to you | يعاود التواصل معك
lose your temper | يفقد أعصابه
"""
,
grammar=dict(title="Indirect questions: Could you tell me where…?", ar="-",
en="Indirect questions are more polite. Start with Could you tell me…? / Do you know…? / I was wondering… and use normal word order after the question word: Where is the office? → Could you tell me where the office is? For yes/no questions, use if or whether: Do you know if the shop is open?",
rows=[("Wh- question", "Could you tell me + wh- + subject + verb", "Could you tell me where the bank is?"), ("Yes/no question", "Do you know if / whether…", "Do you know if it's open?"),
      ("No do/does/did", "…when the train leaves", "Do you know when the train leaves?"), ("Very polite", "I was wondering if you could…", "I was wondering if you could help me.")],
practice="""
Could you tell me where the station ___? | is
Do you know ___ the shop is open on Friday? | if
Can you tell me when the bus ___ (leave)? | leaves
I was ___ if you could help me. | wondering
Do you know how much it ___ (cost)? | costs
"""),
say="""
I was wondering if you could help me with a problem. | -
Could you tell me why my card was blocked? | -
I've been on hold for forty minutes. This is unacceptable. | -
Can I have a reference number, please? | -
I'd like to make a formal complaint. | -
Let's find a compromise that works for both of us. | -
""",
dialog="""
A | Good morning. I was wondering if you could help me. I've been charged twice for my order. | -
B | I'm sorry about that. Could you tell me your reference number? | -
A | Yes, it's 4521. Do you know how long a refund takes? | -
B | Usually five working days. I'll look into it and get back to you today. | -
A | Could I have that in writing, please? | -
B | Of course. I'll send you an email with all the details. | -
""",
talk=[("Describe a problem you had with a company.", "-", "I had a problem with ___. They ___."),
      ("How do you deal with problems with friends or family?", "-", "I try to stay calm and ___."),
      ("Ask three polite questions to someone at a hotel.", "-", "Could you tell me ___? Do you know if ___?"),
      ("Are you good at negotiating?", "-", "I think I'm ___ because ___.")],
challenge=("Talk for 60 seconds about a problem you sorted out: what went wrong, who you spoke to, what you said and how it ended.", "-"),
speaking=dict(
    part1=["Do you often complain when something is wrong?", "How do you usually contact a company?",
           "Are you a patient person?", "Do you prefer to solve problems alone or with help?"],
    part2=dict(topic="Describe a time when you solved a problem.",
               points=["what the problem was", "who was involved", "how you solved it", "and explain how you felt afterwards"]),
    part3=["Why do people find it hard to complain?", "Is customer service better now than in the past?",
           "How can people solve disagreements without arguing?"])),

# ─────────────────────────────────────────────── 3
dict(id="habits", icon="🏃", title="Better habits", ar="عادات أفضل",
goals=[("I can talk about good and bad habits and how to change them.", "-"),
       ("I can say what I've been doing recently with the present perfect continuous.", "-"),
       ("I can give advice about health and wellbeing.", "-")],
words="""
🔁 | daily schedule | جدول يومي | I have a busy daily schedule.
🧠 | habit-forming | يسبّب التعوّد | Social media is very habit-forming.
🚭 | break a habit | يتخلّص من عادة | It's hard to break a habit.
🌱 | form a habit | يكوّن عادة | It takes about two months to form a habit.
🧘 | wellbeing | الرفاهية، الصحة النفسية والجسدية | Sleep is important for your wellbeing.
😴 | sleep pattern | نمط النوم | My sleep pattern is terrible.
🌙 | stay up | يسهر | I always stay up too late.
⏰ | oversleep | يستغرق في النوم (يتأخر) | I overslept and missed the meeting. Don't oversleep tomorrow!
🛌 | lie in | يبقى في السرير متأخرًا | I like to lie in on Fridays.
📵 | screen-free | بدون شاشات | We have screen-free evenings.
🍽️ | graze | يأكل على فترات متقاربة | I graze on biscuits all day.
🍬 | cut down on | يقلّل من | I'm cutting down on sugar. Try to cut down on coffee.
🚫 | kick the habit | يتخلّص من العادة | He finally managed to kick the habit.
🥤 | fizzy drink | مشروب غازي | A fizzy drink is bad for your teeth.
💧 | hydrated | مرتوٍ (بالماء) | Stay hydrated in summer.
🥗 | nutritious | مغذٍّ | Eat nutritious food.
🍎 | nutrition | التغذية | Good nutrition is important for children.
🥩 | protein | بروتين | Eggs are full of protein.
🍞 | carbohydrates | الكربوهيدرات | Rice is full of carbohydrates.
🧈 | fat | دهون | Fried food has a lot of fat.
🍬 | calories | سعرات حرارية | How many calories are in this?
🥦 | vegetarian diet | نظام غذائي نباتي | She follows a vegetarian diet.
⚖️ | portion control | التحكّم في الكميات | Portion control helps you lose weight.
🏋️ | physical activity | النشاط البدني | Do some physical activity every day.
🚶 | sedentary | قليل الحركة | Office work is very sedentary.
🪑 | sit still | يجلس بلا حركة | I can't sit still for long.
🧍 | posture | وضعية الجسم | Bad posture causes back pain.
🧘 | meditation | التأمّل | Meditation helps me relax.
😮‍💨 | deep breath | نفس عميق | Take a deep breath.
😟 | anxiety | قلق | Exercise can reduce anxiety.
😩 | burnout | الإنهاك (من العمل) | Long hours can lead to burnout.
⚖️ | work-life balance | التوازن بين العمل والحياة | I need a better work-life balance.
🎯 | self-discipline | الانضباط الذاتي | Self-discipline is the key.
🧠 | willpower | قوة الإرادة | I don't have enough willpower.
🔥 | ambition to succeed | الطموح للنجاح | Her ambition to succeed keeps her going.
📲 | habit tracker | متتبّع العادات | I use a habit tracker app.
📆 | consistent | منتظم، ثابت | Be consistent: a little every day.
⏳ | procrastinate | يماطل | I always procrastinate before exams.
📋 | to-do list | قائمة المهام | I write a to-do list every morning.
⏰ | time management | إدارة الوقت | Time management is a useful skill.
⌛ | waste time | يضيع الوقت | I waste time on my phone.
🧹 | declutter | يتخلّص من الفوضى | I want to declutter my room.
🧽 | organise | ينظّم | Organise your desk every evening.
💤 | power nap | قيلولة قصيرة | A power nap gives me energy.
🌅 | early riser | من يستيقظ مبكرًا | I'm an early riser.
🦉 | night owl | من يسهر ليلًا | My brother is a night owl.
☕ | caffeine | الكافيين | Too much caffeine keeps me awake.
🚰 | tap water | ماء الصنبور | Can you drink tap water here?
🦷 | floss | خيط الأسنان | Floss your teeth every night.
🧴 | skincare | العناية بالبشرة | She has a skincare routine.
🌞 | sunlight | ضوء الشمس | Get some sunlight in the morning.
🫁 | energetic | نشيط | I feel energetic after a walk.
😌 | refreshed | منتعش | I woke up refreshed.
🧠 | mental health | الصحة النفسية | Mental health is as important as physical health.
💬 | open up | يبوح، يصارح | It's good to open up to someone.
🤝 | support network | شبكة دعم | Friends are part of your support network.
🧑‍⚕️ | health check | فحص صحي | I have a health check every year.
🎯 | small steps | خطوات صغيرة | Make changes in small steps.
🔁 | stick with | يستمر في، يلتزم بـ | It's hard to stick with a new habit.
😬 | relapse | انتكاسة | A relapse is normal. Start again.
🏁 | improvement | تحسّن | Track your improvement.
🎉 | reward yourself | كافئ نفسك | Reward yourself after a good week.
🏃 | have been running | كنت أركض (منذ مدة) | I have been running every morning since January.
😴 | have been sleeping | كنت أنام (منذ مدة) | I have been sleeping better lately.
🥗 | have been trying | أحاول (منذ مدة) | I have been trying to eat less sugar.
🧠 | mindful | واعٍ، منتبه | Try to be mindful when you eat.
""",
partners="""
break a bad habit | يتخلّص من عادة سيئة
form a new habit | يكوّن عادة جديدة
cut down on sugar | يقلّل من السكر
stay hydrated | يشرب ماء كافيًا
work-life balance | التوازن بين العمل والحياة
take a deep breath | يأخذ نفسًا عميقًا
stick with it | يستمر في الأمر
an early riser | شخص يستيقظ مبكرًا
"""
,
grammar=dict(title="Present perfect continuous: I've been trying", ar="-",
en="Use have / has been + -ing for an activity that started in the past and is still going on, or has just stopped, often with for, since or lately: I've been running every morning for a month. Use the present perfect simple for a result or a number: I've lost three kilos. Verbs like know, like and believe stay simple: I've known her for years.",
rows=[("Continuing", "have / has been + -ing", "I've been sleeping better lately."), ("Result", "have / has + past participle", "I've lost three kilos."),
      ("Question", "How long have you been…?", "How long have you been learning English?"), ("State verbs", "simple, not continuous", "I've known him since school.")],
practice="""
I've ___ (try) to eat less sugar for two weeks. | been trying
She ___ (run) every morning since January. | has been running
How long have you ___ (learn) English? | been learning
I've ___ (lose) five kilos so far. | lost
I've ___ (know) him for ten years. | known
"""),
say="""
I've been trying to cut down on sugar for a month. | -
I've lost three kilos, and I've been sleeping much better. | -
Small steps are the key to forming a new habit. | -
I need a better work-life balance. | -
I'm a night owl, but I've been going to bed earlier lately. | -
If you miss a day, don't give up. Just stick with it. | -
""",
dialog="""
A | You look really well! What have you been doing? | -
B | Thanks! I've been walking every evening and cutting down on fizzy drinks. | -
A | How long have you been doing that? | -
B | About two months. I've lost four kilos. | -
A | That's great. I keep trying, but I always give up after a week. | -
B | Start with small steps, and use a habit tracker. It really helps. | -
""",
talk=[("What's a habit you'd like to break?", "-", "I'd like to break the habit of ___."),
      ("What have you been doing to stay healthy lately?", "-", "Lately, I've been ___."),
      ("Are you an early riser or a night owl?", "-", "I'm a ___. I usually ___."),
      ("What advice would you give someone with too much stress?", "-", "I'd tell them to ___.")],
challenge=("Talk for 60 seconds about a habit you've been changing: what it was, what you've been doing, the results so far and your next step.", "-"),
speaking=dict(
    part1=["Do you have a daily routine?", "Do you think you have a healthy lifestyle?",
           "What do you do to relax?", "Have you changed any habits recently?"],
    part2=dict(topic="Describe a good habit you would like to have.",
               points=["what the habit is", "why you don't have it yet", "what you have been doing to start it", "and explain how it would improve your life"]),
    part3=["Why is it so hard to change habits?", "Should schools teach children about healthy habits?",
           "Is modern life more stressful than life in the past?"])),
# ─────────────────────────────────────────────── 4
dict(id="onthemove", icon="🚆", title="On the move", ar="التنقّل",
goals=[("I can compare ways of travelling and commuting.", "-"),
       ("I can make comparisons stronger or weaker: much faster, a bit cheaper.", "-"),
       ("I can talk about people moving to new places.", "-")],
words="""
🚆 | commuter | من يتنقّل يوميًا للعمل | The train is full of commuters. Every commuter wants a seat.
🚗 | rush hour | ساعة الذروة | Avoid driving at rush hour.
🚦 | traffic jam | ازدحام مروري | We were stuck in a traffic jam for an hour.
🛣️ | motorway | طريق سريع | Take the motorway to Dammam.
🛤️ | ring road | الطريق الدائري | The ring road is always busy.
🚧 | roadworks | أعمال الطرق | There are roadworks on King Fahd Road.
🅿️ | car-sharing | مشاركة السيارة | Car-sharing saves money.
🚕 | ride-hailing app | تطبيق توصيل | I use a ride-hailing app every day.
🛴 | e-scooter | سكوتر كهربائي | You can rent an e-scooter downtown.
🚲 | cycle lane | مسار الدراجات | There's a new cycle lane by the sea.
🚶 | pedestrian | مشاة، ماشٍ | This street is for pedestrians only. A pedestrian crossed the road.
🚸 | pavement | رصيف | Walk on the pavement.
🚌 | bus lane | مسار الحافلات | Don't drive in the bus lane.
🚇 | metro line | خط المترو | The blue metro line goes to the airport.
🎫 | season ticket | تذكرة موسمية | A season ticket is cheaper.
💳 | fare | أجرة | The bus fare is four riyals.
🕐 | departure time | وقت المغادرة | What's the departure time?
⏱️ | journey time | مدة الرحلة | The journey time is two hours.
📍 | terminus | المحطة الأخيرة | This bus goes to the terminus.
🔁 | change trains | يبدّل القطار | You need to change trains at the main station.
🚉 | platform | رصيف (المحطة) | The train leaves from platform 3.
🛫 | domestic flight | رحلة داخلية | A domestic flight is quite cheap.
🌍 | long-haul | طويل المسافة | I hate long-haul flights.
🚘 | fuel-efficient | موفّر للوقود | This car is very fuel-efficient.
🔋 | range | مدى (للسيارة الكهربائية) | What's the range of your electric car?
⛽ | fill up | يملأ الخزان | I need to fill up before the trip.
🧭 | navigate | يتنقّل، يجد الطريق | It's easy to navigate with an app.
🗺️ | route | طريق، مسار | Which route is faster?
🔀 | detour | تحويلة | We had to take a detour.
🚨 | congestion | الازدحام | Congestion is a big problem in Riyadh.
🌫️ | emissions | انبعاثات | Cars produce emissions.
🚘 | dependable | يُعتمد عليه | The metro is very dependable.
🐢 | inconvenient | غير مريح، غير مناسب | The bus is inconvenient for me.
👍 | convenient | مريح، مناسب | The metro is more convenient.
⚡ | efficient | فعّال | It's an efficient system.
💸 | affordable | بسعر مناسب | Public transport is affordable.
🧳 | frequent | متكرّر | Buses are frequent in the morning.
🌍 | migration | هجرة | Migration to cities is increasing.
🏙️ | urban | حضري، مدني | Urban areas are crowded.
🌾 | rural | ريفي | Rural life is quieter.
🧑‍🤝‍🧑 | migrant worker | عامل وافد | My neighbour is a migrant worker from Kerala.
🛂 | residency | إقامة | He got his residency last month.
🪪 | work permit | تصريح عمل | You need a work permit.
🏠 | put down roots | يستقر ويتجذّر | They want to put down roots in Jeddah.
🧳 | expat | مغترب | He's an expat from Egypt.
🏡 | hometown | مسقط الرأس | My hometown is Hail.
🌍 | overseas student | طالب أجنبي | She's an overseas student in London.
😢 | homesickness | الحنين إلى الوطن | Homesickness is hard at first.
🗣️ | culture shock | صدمة ثقافية | I had culture shock in London.
🧩 | integrate | يندمج | It takes time to integrate.
🤝 | hospitable | مضياف | Saudis are very hospitable.
📈 | far more | أكثر بكثير | The metro is far more comfortable than the bus.
🔼 | much faster | أسرع بكثير | The train is much faster than the car.
🔽 | a bit cheaper | أرخص قليلًا | The bus is a bit cheaper.
🤏 | slightly | قليلًا | It's slightly longer.
📏 | considerably | بشكل كبير | Prices are considerably higher.
➖ | nowhere near as | ليس قريبًا أبدًا من | The bus is nowhere near as fast as the metro.
🔁 | the more, the better | كلما زاد كان أفضل | Trains? The more, the better.
⚖️ | compared with | مقارنةً بـ | Compared with the car, the metro is cheap.
🔄 | whereas | بينما | I drive, whereas my wife takes the metro.
🧭 | on average | في المتوسط | On average, I spend an hour commuting.
⏰ | punctuality | الالتزام بالمواعيد | Punctuality is important in Japan.
🚂 | high-speed rail | السكك الحديدية فائقة السرعة | High-speed rail links the two cities.
🚢 | cruise | رحلة بحرية | We went on a cruise in the Red Sea.
✈️ | jet-setter | كثير السفر | My boss is a real jet-setter.
🧳 | wanderlust | شغف السفر | I have serious wanderlust.
🛂 | border | حدود | We crossed the border at night.
""",
partners="""
stuck in a traffic jam | عالق في زحام
at rush hour | في ساعة الذروة
take a detour | يسلك تحويلة
far more convenient | أكثر ملاءمة بكثير
much faster than | أسرع بكثير من
culture shock | صدمة ثقافية
settle in a new city | يستقر في مدينة جديدة
on average | في المتوسط
"""
,
grammar=dict(title="Strong and weak comparisons: much faster, a bit cheaper", ar="-",
en="Make a comparison stronger with much, far or a lot (much faster, far more expensive) and weaker with a bit, slightly or a little (a bit cheaper). Use not nearly as / nowhere near as … as for a big difference. Use the + comparative, the + comparative for two things that change together: The earlier you leave, the faster you'll arrive.",
rows=[("Big difference", "much / far / a lot + comparative", "The metro is far more reliable."), ("Small difference", "a bit / slightly + comparative", "The bus is a bit cheaper."),
      ("Not equal", "nowhere near as + adjective + as", "It's nowhere near as fast as the train."), ("Change together", "the + comparative, the + comparative", "The more you practise, the better you get.")],
practice="""
The train is ___ faster than the bus. (big difference) | much
The bus is ___ cheaper, but only by one riyal. | slightly
The earlier we leave, the ___ (quick) we'll arrive. | quicker
The car is nowhere near ___ convenient as the metro. | as
The ___ you drive, the more you pay for fuel. | more
"""),
say="""
The metro is far more convenient than driving at rush hour. | -
The bus is a bit cheaper, but it's much slower. | -
On average, I spend about an hour commuting every day. | -
The earlier you leave, the less traffic there is. | -
I had culture shock when I moved abroad. | -
Compared with ten years ago, the city is much easier to get around. | -
""",
dialog="""
A | How do you get to work these days? | -
B | I take the metro now. It's far more reliable than the bus. | -
A | Isn't it more expensive? | -
B | Slightly, but I bought a season ticket, so it's a bit cheaper per trip. | -
A | I still drive. I'm stuck in traffic jams every morning. | -
B | Try the metro. The less time you spend in traffic, the happier you'll be! | -
""",
talk=[("How do you get to work or school?", "-", "I usually ___. It takes ___."),
      ("Compare two ways of travelling in your city.", "-", "___ is much ___ than ___, but ___."),
      ("Would you like to live abroad? Why?", "-", "I'd like to / I wouldn't like to because ___."),
      ("How could your city reduce traffic?", "-", "The more ___, the less ___.")],
challenge=("Talk for 60 seconds comparing two ways to travel in your city: speed, cost, comfort and the environment. Use much, a bit and nowhere near as.", "-"),
speaking=dict(
    part1=["How do you usually travel around your city?", "Is public transport good where you live?",
           "Do you like long journeys?", "Have you ever lived in another city?"],
    part2=dict(topic="Describe a journey you make often.",
               points=["where you go", "how you travel", "how long it takes", "and explain what you like or dislike about it"]),
    part3=["Why do so many people move from villages to cities?", "How can governments encourage people to use public transport?",
           "Will people travel more or less in the future?"])),

# ─────────────────────────────────────────────── 5
dict(id="people", icon="👥", title="People in our lives", ar="الناس في حياتنا",
goals=[("I can describe relationships and the people who matter to me.", "-"),
       ("I can report what people said, using reported speech.", "-"),
       ("I can talk about generations and family roles.", "-")],
words="""
👥 | relationship | علاقة | We have a good relationship.
🤝 | bond | رابطة | There's a strong bond between them.
👪 | extended family | العائلة الممتدة | We live with our extended family.
🏠 | nuclear family | الأسرة النووية (الوالدان والأبناء) | The nuclear family is more common now.
🧑‍🍼 | upbringing | التنشئة، التربية | I had a strict upbringing.
👨‍👦 | bring up | يربّي | My grandmother helped to bring up my brother and me.
🧓 | generation gap | فجوة الأجيال | There's a big generation gap.
🧒 | sibling | أخ أو أخت | Do you have a sibling?
👨‍👩‍👧 | in-laws | الأصهار، أهل الزوج أو الزوجة | My in-laws live nearby.
👩 | stepmother | زوجة الأب | My stepmother is very kind.
👶 | eldest | الأكبر | I'm the eldest child.
🧒 | youngest | الأصغر | She's the youngest in the family.
👴 | elderly parents | الوالدان المسنّان | He looks after his elderly parents.
🤲 | take care of | يعتني بـ | We take care of each other.
👀 | look up to | يقدّر، يقتدي بـ | I look up to my uncle.
😒 | look down on | يحتقر، يستصغر | Don't look down on people.
🧭 | idol | مثل أعلى | My uncle was my idol.
🧑‍🏫 | adviser | ناصح، مستشار | She was my adviser at work.
🫂 | close-knit | مترابط | We're a close-knit family.
🧊 | distant | بعيد، فاتر (في العلاقة) | We're quite distant now.
🤝 | get on well | يتفاهمون جيدًا | We get on well.
😬 | tension | توتّر | There was tension between them.
🗯️ | quarrel | يتشاجر | They often quarrel about money.
🤐 | not on speaking terms | متخاصمون لا يتكلمون | They're not on speaking terms.
🕊️ | patch things up | يصلح العلاقة | They want to patch things up.
🤗 | reconcile | يتصالح | The brothers want to reconcile.
💞 | affection | مودّة | She shows a lot of affection.
🫶 | devoted | مخلص، متفانٍ | He's a devoted father.
🧑‍🤝‍🧑 | companionship | الرفقة | Older people need companionship.
🙇 | respectful | محترم | Be respectful to older people.
🗣️ | outspoken | صريح (يقول رأيه) | My aunt is very outspoken.
🧠 | wise | حكيم | My grandfather is very wise.
💬 | advice-giver | من يقدّم النصائح | She's the advice-giver in our family.
😂 | sense of humour | حس الدعابة | He has a great sense of humour.
😇 | down-to-earth | متواضع، واقعي | She's rich but down-to-earth.
🙄 | stubborn | عنيد | My brother is so stubborn.
💪 | protective | حامٍ، يحرص على الحماية | He's very protective of his sisters.
😤 | authoritarian | متسلّط | My grandfather was quite authoritarian.
🫶 | nurturing | راعٍ، يحتضن الآخرين | My sister is very nurturing.
🤝 | trustworthy | جدير بالثقة | He's completely trustworthy.
🕵️ | nosy | فضولي | Our neighbour is very nosy.
🎯 | driven | لديه حافز قوي | She's very driven.
😌 | laid-back | هادئ، غير متوتّر | My dad is very laid-back.
🗣️ | claimed | زعم | He claimed he was tired.
💬 | told | أخبر | She told me she would come.
❓ | asked | سأل | He asked me where I lived.
📢 | explained | شرح | She explained that the shop was closed.
🙋 | admitted | اعترف | He admitted that he was wrong.
🤝 | agreed | وافق | They agreed to help.
🙏 | promised | وعد | He promised he would call.
🗯️ | complained | اشتكى | She complained that it was too noisy.
⚠️ | warned | حذّر | My mother warned me it was dangerous.
💭 | mentioned | ذكر | He mentioned that he was moving.
🔁 | reported speech | الكلام المنقول | In reported speech, the tense often goes back.
🧾 | the day before | اليوم السابق | She said she had seen him the day before.
🗓️ | the following day | اليوم التالي | He said he would call the following day.
📍 | there | هناك | She said she had been there.
👨‍👩‍👧‍👦 | family gathering | تجمّع عائلي | We have a family gathering every week.
🏡 | live under one roof | يعيشون تحت سقف واحد | Three generations live under one roof.
👶 | raise | يربّي | It's hard to raise children today.
🧑‍🍼 | childcare | رعاية الأطفال | Childcare is expensive.
👵 | grandparenting | دور الأجداد | Grandparenting is a big part of our culture.
🧑‍🤝‍🧑 | peer | نظير، قرين | Teenagers often listen to a peer more than a parent.
🎒 | teenage years | سنوات المراهقة | My teenage years were difficult.
🕰️ | grow older | يتقدّم في السن | As you grow older, family matters more.
🧡 | grateful to | ممتن لـ | I'm more grateful to my parents now.
""",
partners="""
a close-knit family | عائلة مترابطة
look up to someone | يقتدي بشخص
bring up children | يربّي الأطفال
take care of elderly parents | يعتني بالوالدين المسنّين
the generation gap | فجوة الأجيال
patch things up | يصلح العلاقة
under one roof | تحت سقف واحد
a sense of humour | حس الدعابة
"""
,
grammar=dict(title="Reported speech: He said that…", ar="-",
en="To report what someone said, we often move the tense back: \"I'm tired\" → He said (that) he was tired. \"I will call\" → She said she would call. \"I saw it\" → He said he had seen it. Use tell + person (She told me…) but say without a person (She said…). Change words like here → there and tomorrow → the following day.",
rows=[("Present → past", "am / is → was", "\"I'm busy.\" → He said he was busy."), ("will → would", "will → would", "\"I'll help.\" → She said she would help."),
      ("Past → past perfect", "saw → had seen", "\"I lost it.\" → He said he had lost it."), ("say or tell", "say (that) · tell someone (that)", "She told me she was leaving.")],
practice="""
"I'm tired." → He said he ___ tired. | was
"I'll call you." → She said she ___ call me. | would
"I lost my keys." → He said he ___ lost his keys. | had
She ___ me that she was moving. | told
He ___ that the shop was closed. | said
"""),
say="""
I come from a close-knit family, and I look up to my grandfather. | -
My mother told me that family always comes first. | -
He said he would call me the following day, but he didn't. | -
Three generations of my family live under one roof. | -
There's a generation gap, but we get on well. | -
She admitted that she had been wrong, and they patched things up. | -
""",
dialog="""
A | How's your cousin? I heard you had an argument. | -
B | We did. He said I never had time for him. | -
A | Was he right? | -
B | A little. I told him I had been really busy with work. | -
A | Have you patched things up? | -
B | Yes. He called me yesterday and said he wanted to meet at the weekend. | -
""",
talk=[("Who do you look up to in your family?", "-", "I look up to ___ because ___."),
      ("Is there a generation gap in your family?", "-", "Yes / No. My grandparents think ___, but I ___."),
      ("Report something a friend told you recently.", "-", "My friend told me that ___."),
      ("What makes a family close-knit?", "-", "I think it's ___.")],
challenge=("Talk for 60 seconds about an important person in your life: who they are, your relationship, and one thing they told you that you remember.", "-"),
speaking=dict(
    part1=["Do you come from a big family?", "Who are you closest to in your family?",
           "Do you spend a lot of time with relatives?", "Has your relationship with your parents changed?"],
    part2=dict(topic="Describe an older person you admire.",
               points=["who this person is", "how you know them", "something they told you", "and explain why you admire them"]),
    part3=["How have families changed in your country?", "Should elderly people live with their children?",
           "Why do young and old people sometimes disagree?"])),

# ─────────────────────────────────────────────── 6
dict(id="housing", icon="🏠", title="Home and housing", ar="البيت والسكن",
goals=[("I can describe homes and housing problems.", "-"),
       ("I can say what I have done for me by others: I had my car repaired.", "-"),
       ("I can talk about renting and buying a home.", "-")],
words="""
🏠 | property | عقار | Property prices are rising.
🏢 | apartment block | عمارة سكنية | We live in a big apartment block.
🏘️ | detached house | بيت مستقل | They bought a detached house.
🏡 | semi-detached | بيت توأم (ملتصق ببيت آخر) | We live in a semi-detached house.
🏙️ | studio flat | شقة استوديو | My first home was a studio flat.
🏠 | duplex | شقة دوبلكس | They rent a duplex in Jeddah.
🏗️ | under construction | قيد الإنشاء | The building is under construction.
🧱 | estate agent | وكيل عقاري | Call an estate agent.
🔑 | tenant | مستأجر | The tenant pays rent every month.
🧑‍💼 | property owner | مالك العقار | The property owner lives abroad.
📜 | lease | عقد إيجار | The lease is for one year.
💰 | mortgage | رهن عقاري | They took a mortgage to buy the house.
🏦 | down payment | دفعة أولى | We need a 10% down payment.
📈 | property market | سوق العقار | The property market is strong.
💸 | rent out | يؤجّر | They rent out their villa in summer.
🧾 | utilities | المرافق (كهرباء وماء) | Utilities are included in the rent.
🔌 | furnished | مفروش | Is the flat furnished?
🛋️ | unfurnished | غير مفروش | It's cheaper unfurnished.
📐 | square metres | متر مربع | The flat is 120 square metres.
🌇 | spacious | واسع | The living room is very spacious.
🤏 | cramped | ضيّق | The kitchen is cramped.
☀️ | bright | مشمس، مضيء | The bedroom is bright.
🌑 | gloomy | معتم، كئيب | The hallway is gloomy.
🌬️ | draughty | يدخله الهواء | The old house is draughty.
💧 | damp | رطب (بشكل مزعج) | The bathroom is damp.
🔊 | soundproof | عازل للصوت | The walls aren't soundproof.
🚪 | balcony | شرفة | We have a balcony with a view.
🏞️ | backyard | فناء خلفي | The children play in the backyard.
🏊 | private pool | مسبح خاص | The villa has a private pool.
🅿️ | covered parking | موقف مظلّل | Is there covered parking?
🛗 | maid's room | غرفة الخادمة | The flat has a maid's room.
🧹 | renovate | يجدّد | We want to renovate the kitchen.
🎨 | redecorate | يعيد الديكور | We redecorated the living room. Let's redecorate the bedroom.
🔨 | extension | توسعة | They built an extension.
🪟 | double glazing | زجاج مزدوج | Double glazing keeps the heat out.
🧱 | tiles | بلاط | We chose white tiles.
🪵 | flooring | أرضيات | The flooring is wood.
🪴 | interior design | التصميم الداخلي | She studied interior design.
🛋️ | furniture | أثاث | We need new furniture.
🧰 | DIY | الأعمال اليدوية المنزلية | My father loves DIY.
🧑‍🔧 | contractor | مقاول | The contractor is late again.
🧾 | quote | عرض سعر | Ask for a quote before you choose.
🔧 | have it repaired | يصلحه (عند شخص آخر) | I need to have it repaired.
🧹 | have it cleaned | ينظّفه (عند شخص آخر) | The sofa is dirty. Let's have it cleaned.
🎨 | have it painted | يطليه (عند شخص آخر) | The door is old. We should have it painted.
🔑 | get it fixed | يصلحه (عند شخص آخر) | My phone is broken. I need to get it fixed.
✂️ | get your hair cut | يقص شعره (عند الحلاق) | You should get your hair cut before the wedding.
🏘️ | housing shortage | نقص المساكن | There's a housing shortage in the city.
💸 | unaffordable | تفوق القدرة على الشراء | Flats in the centre are unaffordable.
🧾 | cost of housing | تكلفة السكن | The cost of housing keeps rising.
🏚️ | run-down | متهالك | The building is run-down.
✨ | well-maintained | في حالة جيدة | It's a well-maintained building.
🛡️ | gated community | مجمّع سكني مغلق | They live in a gated community.
🏙️ | city centre | وسط المدينة | I want to live in the city centre.
🌳 | suburbs | الضواحي | Many families move to the suburbs.
🚗 | outskirts | أطراف المدينة | We live on the outskirts of Riyadh.
🏞️ | residential area | منطقة سكنية | It's a quiet residential area.
🔌 | smart home | منزل ذكي | We have a smart home system.
🔐 | security system | نظام أمني | Install a security system.
🌡️ | central air conditioning | تكييف مركزي | The villa has central air conditioning.
🧑‍🤝‍🧑 | share a flat | يتشارك شقة | I share a flat with two friends.
🎁 | housewarming gift | هدية البيت الجديد | We bought them a housewarming gift.
🚚 | removal company | شركة نقل أثاث | We hired a removal company.
📦 | pack up | يحزم | Let's pack up the kitchen first.
🏡 | homeowner | مالك منزل | More young people want to be homeowners. Every homeowner pays this fee.
🔑 | first-time buyer | مشترٍ لأول مرة | It's hard for a first-time buyer.
""",
partners="""
pay the rent | يدفع الإيجار
take out a mortgage | يأخذ رهنًا عقاريًا
a spacious living room | غرفة جلوس واسعة
have the house painted | يطلي البيت (عند عمّال)
get the car fixed | يصلح السيارة (عند فنّي)
move to the suburbs | ينتقل إلى الضواحي
share a flat | يتشارك شقة
a housing shortage | نقص المساكن
"""
,
grammar=dict(title="have / get something done", ar="-",
en="Use have or get + object + past participle when someone else does a job for you: I had my car repaired. (A mechanic repaired it.) We're getting the kitchen painted next week. Get is a little more informal. Compare: I painted the house (I did it) and I had the house painted (someone did it for me).",
rows=[("Present", "have / get + object + past participle", "I get my hair cut every month."), ("Past", "had + object + past participle", "We had the house painted."),
      ("Future", "am getting / going to have + object + p.p.", "I'm having my car serviced tomorrow."), ("Question", "Where do you have … done?", "Where do you get your thobes made?")],
practice="""
I ___ my car repaired yesterday. | had
We're getting the kitchen ___ (paint) next week. | painted
Where do you get your hair ___ (cut)? | cut
She ___ her laptop fixed last week. | got / had
I need to have my eyes ___ (test). | tested
"""),
say="""
We rent a spacious flat on the outskirts of the city. | -
We had the whole house painted last month. | -
I need to get my air conditioning fixed before summer. | -
Property prices in the city centre are far too high. | -
We're moving in next week, so we've hired a removal company. | -
It's hard for first-time buyers to get a mortgage. | -
""",
dialog="""
A | How's the new flat? | -
B | It's great. It's much more spacious than the old one. | -
A | Did you do any work on it? | -
B | We had the kitchen renovated and the walls painted. | -
A | Did you do it yourselves? | -
B | No way! We got a contractor. We had three quotes and chose the cheapest. | -
""",
talk=[("Describe your home.", "-", "I live in a ___. It's ___ and ___."),
      ("What have you had done to your home recently?", "-", "We had the ___ ___."),
      ("Is it better to rent or to buy a home?", "-", "I think it's better to ___ because ___."),
      ("Where would you like to live in the future?", "-", "I'd like to live in ___.")],
challenge=("Talk for 60 seconds about your dream home: where it is, what it's like, and what you would have done to make it perfect.", "-"),
speaking=dict(
    part1=["Do you live in a house or a flat?", "What's your favourite room in your home?",
           "Would you like to change anything in your home?", "Do you plan to move in the future?"],
    part2=dict(topic="Describe a home you would like to live in.",
               points=["where it would be", "what it would look like", "who would live there with you", "and explain why you would like to live there"]),
    part3=["Why are homes so expensive in big cities?", "Is it better for young people to rent or to buy?",
           "How will homes change in the future?"])),
# ─────────────────────────────────────────────── 7
dict(id="online", icon="🌐", title="Life online", ar="الحياة على الإنترنت",
goals=[("I can talk about social media, online safety and digital habits.", "-"),
       ("I can report questions and requests: She asked me if… He told me to…", "-"),
       ("I can discuss the good and bad sides of life online.", "-")],
words="""
📱 | social media platform | منصة تواصل اجتماعي | Which social media platform do you use most?
👤 | profile | الملف الشخصي | Update your profile picture.
📸 | profile picture | صورة الملف الشخصي | I changed my profile picture.
🧑‍💻 | content creator | صانع محتوى | She's a full-time content creator.
🎬 | vlog | مدونة فيديو | He posts a vlog every week.
🎙️ | podcast host | مقدّم بودكاست | The podcast host interviewed a doctor.
📈 | trending | رائج | This song is trending.
#️⃣ | hashtag | وسم | Use a hashtag to find posts.
💬 | comment section | قسم التعليقات | Don't read the comment section.
👍 | impressions | مرات الظهور | The post had thousands of impressions.
🔔 | subscribe | يشترك | Subscribe to my channel.
📺 | channel | قناة | My son has a YouTube channel.
🤳 | go live | يبث مباشرة | She's going to go live at nine.
🤖 | algorithm | خوارزمية | The algorithm shows you similar videos.
🧩 | news feed | آخر المنشورات | My news feed is full of food videos.
🔄 | scroll | يمرّر (الشاشة) | I scroll for hours at night.
😵 | doomscrolling | التمرير القهري للأخبار السيئة | Doomscrolling is bad for your mood.
🎯 | targeted ads | إعلانات موجّهة | I see targeted ads everywhere.
🍪 | cookies | ملفات تعريف الارتباط | Accept the cookies?
🕵️ | personal data | البيانات الشخصية | Protect your personal data.
🔐 | two-factor authentication | التحقق بخطوتين | Turn on two-factor authentication.
🔑 | strong password | كلمة مرور قوية | Use a strong password.
🦠 | malware | برامج ضارة | The link contained malware.
🎣 | suspicious link | رابط مشبوه | Don't click on a suspicious link.
🧾 | online fraud | الاحتيال الإلكتروني | Online fraud is increasing.
🕶️ | anonymous | مجهول الهوية | Some users are anonymous.
😠 | troll | متصيّد (شخص يستفز الآخرين) | Ignore the troll.
😢 | cyberbullying | التنمّر الإلكتروني | Cyberbullying is a serious problem.
🚫 | unfollow | يلغي المتابعة | I unfollow accounts that make me angry.
🚩 | flag | يبلّغ عن (محتوى) | Flag the post to the platform.
⚖️ | misinformation | المعلومات المضلّلة | Misinformation spreads quickly.
🔎 | fact-check | يتحقّق من الحقائق | Always fact-check before you share.
📰 | clickbait | عناوين مضلّلة لجذب النقرات | That headline is clickbait.
😮 | screenshot | لقطة شاشة | I took a screenshot of the message.
🗂️ | digital footprint | البصمة الرقمية | Think about your digital footprint.
🧠 | online reputation | السمعة على الإنترنت | Your online reputation matters.
🧑‍🏫 | e-learning | التعليم الإلكتروني | E-learning grew fast in 2020.
🛒 | e-commerce | التجارة الإلكترونية | E-commerce is a huge business.
💳 | online payment | الدفع الإلكتروني | Online payment is quick and easy.
📦 | subscription service | خدمة اشتراك | Netflix is a subscription service.
🎮 | online gaming | الألعاب الإلكترونية | Online gaming is popular with teenagers.
👾 | gamer | لاعب ألعاب إلكترونية | My brother is a serious gamer.
🧑‍🤝‍🧑 | online community | مجتمع إلكتروني | I joined an online community for runners.
💬 | forum | منتدى | I asked the question on a forum.
📧 | inbox | صندوق الوارد | My inbox is full.
🗑️ | spam | رسائل مزعجة | That email went to spam.
🔕 | mute | يكتم | I mute group chats at night.
📵 | unplug | يبتعد عن الأجهزة | I unplug every Friday.
🕰️ | screen addiction | إدمان الشاشات | Screen addiction is common in teenagers.
😴 | blue light | الضوء الأزرق | Blue light makes it hard to sleep.
👀 | eye strain | إجهاد العين | Too much screen time causes eye strain.
🧒 | parental controls | الرقابة الأبوية | Use parental controls on your child's tablet.
🔞 | age-appropriate | مناسب للعمر | Is this game age-appropriate?
🌐 | go online | يدخل على الإنترنت | Most people go online every day.
📶 | connectivity | الاتصال بالشبكة | Connectivity is poor in the desert.
💻 | digital skills | مهارات رقمية | Digital skills are essential.
🤝 | stay connected | يبقى على تواصل | Social media helps us stay connected.
😔 | isolated | معزول | Some people feel isolated online.
🫶 | positive impact | تأثير إيجابي | Social media can have a positive impact.
😟 | negative impact | تأثير سلبي | It can also have a negative impact.
🗣️ | asked if | سأل إن كان | She asked if I had an account.
❓ | wanted to know | أراد أن يعرف | He wanted to know where I lived.
📢 | told me to | طلب مني أن | My father told me to switch off my phone.
🙏 | asked me to | طلب مني أن (بأدب) | She asked me to send the link.
🛑 | told me not to | طلب مني ألا | He told me not to click on it.
🤔 | wondered | تساءل | I wondered what she meant.
📜 | terms and conditions | الشروط والأحكام | Nobody reads the terms and conditions.
✅ | consent | الموافقة | They need your consent to use your data.
""",
partners="""
go viral | ينتشر بسرعة
post a comment | ينشر تعليقًا
block an account | يحظر حسابًا
report a post | يبلّغ عن منشور
a strong password | كلمة مرور قوية
your digital footprint | بصمتك الرقمية
stay connected | يبقى على تواصل
fact-check the news | يتحقّق من صحة الأخبار
"""
,
grammar=dict(title="Reported questions and commands", ar="-",
en="Report yes/no questions with asked + if/whether, and wh- questions with asked + question word. Use normal word order and move the tense back: \"Do you have an account?\" → She asked if I had an account. \"Where do you live?\" → He asked where I lived. Report commands and requests with told / asked + person + (not) to + verb: She told me to log out.",
rows=[("Yes/no question", "asked if / whether + subject + verb", "He asked if I was online."), ("Wh- question", "asked + wh- + subject + verb", "She asked what my username was."),
      ("Command", "told + person + to + verb", "He told me to change my password."), ("Negative", "told + person + not to + verb", "She told me not to share it.")],
practice="""
"Are you online?" → He asked ___ I was online. | if
"Where do you live?" → She asked where I ___. | lived
"Log out." → He told me ___ log out. | to
"Don't click it." → She told me ___ to click it. | not
"What's your username?" → He asked what my username ___. | was
"""),
say="""
My father told me not to share my password with anyone. | -
She asked me if I had seen the video. It had gone viral. | -
Always fact-check before you share something online. | -
Think about your digital footprint before you post. | -
I mute group chats at night and unplug every Friday. | -
Social media helps us stay connected, but it can make us feel isolated. | -
""",
dialog="""
A | I got a strange message. It asked me to click a link to update my bank details. | -
B | Don't! It's probably a scam. What did it say exactly? | -
A | It said my account had been blocked and told me to log in. | -
B | Banks never ask you to do that. Report it and delete it. | -
A | Should I change my password too? | -
B | Yes, and turn on two-factor authentication. My brother told me to do it last year. | -
""",
talk=[("How much time do you spend on social media?", "-", "I spend about ___. I mostly ___."),
      ("Report a question someone asked you this week.", "-", "My ___ asked me if / what ___."),
      ("How do you stay safe online?", "-", "I always ___ and I never ___."),
      ("Is social media good or bad for young people?", "-", "On the one hand ___. On the other hand ___.")],
challenge=("Talk for 60 seconds about life online: how you use it, a problem you or someone had, and the advice you were given.", "-"),
speaking=dict(
    part1=["Which social media apps do you use?", "How often do you post online?",
           "Do you follow any famous people online?", "Have you ever taken a break from social media?"],
    part2=dict(topic="Describe a website or app that you use a lot.",
               points=["what it is", "how you found it", "what you use it for", "and explain why you find it useful"]),
    part3=["How has social media changed friendships?", "Should there be age limits for social media?",
           "Who is responsible for stopping misinformation online?"])),

# ─────────────────────────────────────────────── 8
dict(id="sport", icon="🏆", title="Sport and competition", ar="الرياضة والمنافسة",
goals=[("I can talk about sport, competition and winning and losing.", "-"),
       ("I can make guesses about the present: must be, might be, can't be.", "-"),
       ("I can give my opinion about sport and its role in society.", "-")],
words="""
🏆 | competition | منافسة، مسابقة | There's a lot of competition for places.
🥇 | compete | يتنافس | Twenty teams compete every year.
🏅 | competitor | منافس | She beat every competitor.
🧑‍🤝‍🧑 | opponent | خصم | Our opponents were very strong. Respect your opponent.
⚔️ | rival | غريم، منافس | Al-Nassr is Al-Hilal's biggest rival.
🔥 | rivalry | تنافس شديد | The rivalry between the two clubs is famous.
🎯 | beat | يهزم | We beat them 3–0.
😞 | knock out | يُقصي | They want to knock out the champions.
🤝 | tie | تعادل | The game ended in a tie.
📊 | final score | النتيجة النهائية | What was the final score?
⏱️ | extra time | الوقت الإضافي | The match went to extra time.
🥅 | penalty shoot-out | ركلات الترجيح | They won in a penalty shoot-out.
🏟️ | home game | مباراة على أرضه | We have a home game on Friday.
✈️ | away game | مباراة خارج أرضه | The away game is in Jeddah.
🧑‍⚖️ | foul | خطأ (في اللعب) | The referee gave a foul.
🟨 | yellow card | بطاقة صفراء | He got a yellow card.
🟥 | sent off | طُرد | The defender was sent off. A player can be sent off for that.
🏃 | substitute | لاعب بديل | The substitute scored the winning goal.
🧑‍🏫 | head coach | المدرّب الرئيسي | The head coach changed the team.
🏋️ | train hard | يتدرّب بجد | You have to train hard every day.
💪 | stamina | قوة التحمّل | Running builds stamina.
⚡ | speed | سرعة | He has amazing speed.
🧠 | tactics | خطط اللعب | The tactics were wrong.
🎯 | strategy | استراتيجية | We need a new strategy.
🧘 | concentration | تركيز | Chess needs concentration.
🏆 | title | لقب، بطولة | They won the title.
🌍 | World Cup | كأس العالم | Saudi Arabia will host the World Cup in 2034.
🏅 | Olympics | الألعاب الأولمبية | She dreams of the Olympics.
🎽 | professional | محترف | He's a professional footballer.
🙋 | amateur | هاوٍ | I play at amateur level.
💰 | transfer fee | رسوم الانتقال | The transfer fee was huge.
✍️ | sign a contract | يوقّع عقدًا | He's going to sign a contract with a Saudi club.
🧑‍⚕️ | physio | أخصائي العلاج الطبيعي | The physio treated his knee.
🩹 | hamstring | عضلة الفخذ الخلفية | He hurt his hamstring.
🦵 | pull a muscle | يشدّ عضلة | Stretch, or you'll pull a muscle.
⏳ | comeback | عودة | The team made an amazing comeback.
😤 | underdog | الطرف الأضعف | Everyone supports the underdog.
👑 | favourite | المرشّح للفوز | They were the favourites. Who's the favourite to win?
🎲 | unpredictable | لا يمكن التنبؤ به | Football is so unpredictable.
🧑‍🤝‍🧑 | team spirit | روح الفريق | They won because of team spirit.
🤝 | sportsmanship | الروح الرياضية | Shaking hands shows sportsmanship.
😡 | match-fixing | التلاعب بالنتائج | Match-fixing is a crime.
💊 | doping | تعاطي المنشطات | Doping is banned in all sports.
🚫 | ban | يمنع، يحظر | He was banned for two years. They may ban him for life.
🏟️ | spectator | متفرّج | There were 60,000 spectators. Every spectator stood up.
📣 | chant | يهتف | The fans chanted his name. Fans chant in every match.
🎫 | season pass | تذكرة الموسم | I bought a season pass.
📺 | highlights | أبرز اللقطات | I only watch the highlights.
🎙️ | commentator | معلّق رياضي | The commentator was very excited.
🧑‍💼 | sponsor | راعٍ | The team has a new sponsor.
💸 | sponsorship | رعاية | Sponsorship brings a lot of money.
🏃‍♀️ | women's sport | الرياضة النسائية | Women's sport is growing in Saudi Arabia.
🏸 | grassroots | على مستوى القاعدة الشعبية | Grassroots football needs more support.
🏃 | athletics | ألعاب القوى | I did athletics at school.
🏊 | aquatics centre | مركز الرياضات المائية | The new aquatics centre is huge.
🥋 | martial arts | فنون القتال | Martial arts teach discipline.
🏎️ | motorsport | رياضة السيارات | Formula 1 is the top motorsport.
🏌️ | golf course | ملعب غولف | There's a new golf course in Riyadh.
🎯 | must be | لا بد أنه | He must be tired after the race.
🤔 | might be | ربما يكون | She might be injured.
🙅 | can't be | لا يمكن أن يكون | That can't be the final score!
🧐 | could be | قد يكون | It could be a foul.
🔎 | judging by | بناءً على | Judging by the score, they played well.
😮 | no wonder | لا عجب | No wonder they lost. They didn't train.
🌍 | national pride | الفخر الوطني | Sport creates national pride.
🤝 | bring people together | يجمع الناس | Sport can bring people together.
""",
partners="""
win the title | يفوز باللقب
beat the champions | يهزم الأبطال
a penalty shoot-out | ركلات الترجيح
get sent off | يُطرد
make a comeback | يعود بقوة
support the underdog | يشجّع الطرف الأضعف
team spirit | روح الفريق
bring people together | يجمع الناس
"""
,
grammar=dict(title="Guessing about now: must be, might be, can't be", ar="-",
en="Use modal verbs to guess about the present from what you can see or know. must = I'm almost sure it's true: He must be tired. might / could / may = it's possible: She might be injured. can't = I'm almost sure it isn't true: That can't be the score. Use be + -ing for actions now: They must be training.",
rows=[("Almost sure: yes", "must + verb", "They must be really happy."), ("Possible", "might / could / may + verb", "He could be on the bench."),
      ("Almost sure: no", "can't + verb", "It can't be true!"), ("Action now", "must / might + be + -ing", "She must be training.")],
practice="""
He's been running for hours. He ___ be tired. | must
I'm not sure where he is. He ___ be at the gym. | might
They lost 7–0? That ___ be true! | can't
The stadium is full. Everyone ___ be watching the final. | must
She isn't playing today. She ___ be injured. | could / might / may
"""),
say="""
Saudi Arabia will host the World Cup in 2034. | -
They were the underdogs, but they made an amazing comeback. | -
He must be exhausted after extra time. | -
That can't be a foul. He didn't even touch him! | -
Sport brings people together and creates national pride. | -
Players who cheat should be banned. | -
""",
dialog="""
A | Did you see the match? We won in a penalty shoot-out! | -
B | No way! The fans must be celebrating all over the city. | -
A | They are. And our goalkeeper was amazing. | -
B | He must be the best in the league now. | -
A | Where's Majed? He never misses a match. | -
B | He might be at the stadium. Or he could be stuck in the traffic! | -
""",
talk=[("What sport do you follow? Why?", "-", "I follow ___ because ___."),
      ("Describe a match you'll never forget.", "-", "It was ___ against ___. In the end ___."),
      ("Make three guesses about your favourite athlete now.", "-", "He / She must be ___. He / She might be ___."),
      ("Is professional sport too much about money?", "-", "I think ___ because ___.")],
challenge=("Talk for 60 seconds about a sport you love: the rules, the best team or player, a great match, and what the sport teaches people.", "-"),
speaking=dict(
    part1=["Do you play any sports?", "Did you do sport at school?",
           "Do you prefer watching or playing sport?", "Is sport popular in your country?"],
    part2=dict(topic="Describe a sports event you watched.",
               points=["what the event was", "where you watched it", "who you watched it with", "and explain why you remember it"]),
    part3=["Why are professional athletes paid so much?", "Should more money be spent on women's sport?",
           "Can sport bring different countries together?"])),

# ─────────────────────────────────────────────── 9
dict(id="arts", icon="🎭", title="Arts and entertainment", ar="الفنون والترفيه",
goals=[("I can talk about films, music, books and the arts.", "-"),
       ("I can add extra information with non-defining relative clauses.", "-"),
       ("I can write and give a short review.", "-")],
words="""
🎭 | performance | أداء، عرض | The performance was brilliant.
🎬 | director | مخرج | Who's the director of the film?
🎞️ | cast | طاقم التمثيل | The cast is excellent.
🎭 | starring | من بطولة | It's a film starring a Saudi actor.
🧑‍🎤 | lead role | الدور الرئيسي | She plays the lead role.
📝 | script | سيناريو | The script is very clever.
🎵 | soundtrack | الموسيقى التصويرية | I love the soundtrack.
🎥 | special effects | المؤثرات الخاصة | The special effects were amazing.
🎞️ | sequel | جزء ثانٍ | The sequel is better than the first film.
📺 | episode | حلقة | The last episode was amazing.
📺 | binge-watch | يشاهد حلقات كثيرة متتالية | I love to binge-watch a series at the weekend.
🎭 | genre | نوع (أدبي أو فني) | What's your favourite genre?
😂 | comedy | كوميديا | I love a good comedy.
😱 | thriller | فيلم إثارة | The thriller kept me awake.
🧙 | fantasy | خيال | Fantasy films are popular with children.
🚀 | science fiction | الخيال العلمي | I'm a big fan of science fiction.
🎞️ | animated film | فيلم رسوم متحركة | We watched an animated film.
📚 | novel | رواية | I'm reading a great novel.
✍️ | author | مؤلّف | Who's the author?
📖 | best-seller | الأكثر مبيعًا | It's a best-seller.
📜 | poetry | الشعر | Arabic poetry is very rich.
🖋️ | poet | شاعر | He's a famous poet.
🎨 | painting | لوحة | The painting is in the National Museum.
🖼️ | exhibition | معرض | There's an art exhibition in Diriyah.
🏛️ | gallery | معرض فني | We visited a gallery in AlUla.
🗿 | sculpture | منحوتة | There's a sculpture by the sea.
🎨 | calligraphy | الخط العربي | Arabic calligraphy is a beautiful art.
📷 | photographer's eye | عين المصوّر | She has a photographer's eye.
🎤 | gig | حفلة موسيقية (صغيرة) | We went to a gig in Riyadh.
🎶 | live music | موسيقى حية | There's live music on Thursdays.
🎻 | orchestra | أوركسترا | The orchestra played Saudi music.
🎙️ | singer-songwriter | مغنٍّ وكاتب أغانٍ | She's a talented singer-songwriter.
🎭 | theatre | مسرح | We went to the theatre last night.
🎟️ | sold out | نفدت التذاكر | The show is sold out.
🪑 | audience | الجمهور | The audience loved it.
👏 | applause | تصفيق | There was loud applause at the end.
🌟 | premiere | عرض أول | The premiere is at the Red Sea Film Festival.
🎞️ | film festival | مهرجان سينمائي | The film festival is in Jeddah.
⭐ | review | مراجعة، تقييم | I wrote a review of the film.
🧑‍⚖️ | critic | ناقد | The critic loved it.
🌟 | masterpiece | تحفة فنية | It's a masterpiece.
😐 | overrated | مبالغ في تقديره | I think the film is overrated.
💎 | underrated | لم يُقدَّر حقّ قدره | It's an underrated book.
🤩 | gripping | مشوّق | The story is gripping.
😴 | dull | ممل | The second half was dull.
😢 | moving | مؤثّر | The ending was very moving.
😂 | witty | ظريف وذكي | The dialogue is very witty.
🌀 | far-fetched | بعيد عن الواقع | The plot was far-fetched.
🎯 | predictable | متوقّع | The ending was predictable.
🔀 | plot twist | تحوّل مفاجئ في الحبكة | What a plot twist!
🧠 | thought-provoking | يدعو إلى التفكير | It's a thought-provoking documentary.
🎨 | creative | مبدع | She's very creative.
🎨 | creativity | الإبداع | Art encourages creativity.
🎭 | talent | موهبة | He has a real talent for music.
🎤 | talented | موهوب | She's a talented actress.
🏛️ | cultural heritage | التراث الثقافي | We must protect our cultural heritage.
🎶 | traditional music | الموسيقى التقليدية | I love traditional music.
🎉 | entertainment | الترفيه | Riyadh Season offers great entertainment.
🎡 | entertainment industry | صناعة الترفيه | The entertainment industry is growing.
🎮 | must-see | يجب مشاهدته | It's a must-see.
🍿 | worth watching | يستحق المشاهدة | It's worth watching.
📖 | worth reading | يستحق القراءة | The book is worth reading.
🧾 | set in | تدور أحداثه في | The novel is set in Jeddah.
🎬 | based on | مبني على | The film is based on a true story.
📽️ | screen adaptation | اقتباس سينمائي | The screen adaptation of the novel won a prize.
👤 | renowned | ذائع الصيت | My uncle is a renowned poet.
""",
partners="""
a film starring | فيلم من بطولة
based on a true story | مبني على قصة حقيقية
set in the future | تدور أحداثه في المستقبل
get great reviews | يحصل على تقييمات ممتازة
a plot twist | تحوّل مفاجئ في الحبكة
worth watching | يستحق المشاهدة
binge-watch a series | يشاهد مسلسلًا دفعة واحدة
I'd highly recommend it | أوصي به بشدة
"""
,
grammar=dict(title="Non-defining relative clauses", ar="-",
en="A non-defining relative clause adds extra information that we could leave out. Put it between commas and use who for people, which for things and where for places. Don't use that: The film, which was made in AlUla, won a prize. My cousin, who is an actor, lives in Jeddah. Compare: The film that I saw yesterday was great (defining: no commas).",
rows=[("People", ", who …,", "Abdo, who is a famous singer, was there."), ("Things", ", which …,", "The novel, which I read twice, is set in Jeddah."),
      ("Places", ", where …,", "Diriyah, where the exhibition is, is beautiful."), ("No commas", "defining: who / which / that", "The book that you gave me is great.")],
practice="""
The film, ___ was shot in AlUla, won three prizes. | which
My sister, ___ is a painter, has an exhibition. | who
Jeddah, ___ the festival takes place, is busy in December. | where
The novel, ___ I read last year, is now a film. | which
Mr Ali, ___ teaches music, plays the oud. | who
"""),
say="""
The film, which is based on a true story, is set in Jeddah. | -
My uncle, who is a poet, has written five books. | -
It's a gripping thriller with an amazing plot twist. | -
The concert was sold out, so we watched it online. | -
I'd highly recommend it. It's definitely worth watching. | -
Some critics say it's a masterpiece, but I think it's overrated. | -
""",
dialog="""
A | Have you seen the new Saudi film? Everyone's talking about it. | -
B | Yes! It's set in AlUla, which looks amazing on screen. | -
A | Is it worth watching? | -
B | Definitely. The lead actor, who is only twenty, is brilliant. | -
A | What's it about? | -
B | It's based on a true story. I won't tell you the ending, but there's a great plot twist! | -
""",
talk=[("What kind of films or series do you like?", "-", "I like ___ because ___."),
      ("Review a film or book you enjoyed.", "-", "It's set in ___. The main character, who ___, ___. I'd recommend it because ___."),
      ("Is there an artist or singer you admire?", "-", "I admire ___, who ___."),
      ("How important are the arts in a country?", "-", "I think the arts are ___ because ___.")],
challenge=("Give a 60-second review of a film, series or book: what it is, where it's set, the main characters, what you liked and who you'd recommend it to.", "-"),
speaking=dict(
    part1=["Do you prefer films or series?", "How often do you go to the cinema?",
           "What kind of music do you listen to?", "Did you learn any art or music at school?"],
    part2=dict(topic="Describe a film or series you really enjoyed.",
               points=["what it was", "what it was about", "when and where you watched it", "and explain why you enjoyed it"]),
    part3=["Why is the entertainment industry growing so fast?", "Should governments spend money on the arts?",
           "Will people still go to the cinema in the future?"])),
# ─────────────────────────────────────────────── 10
dict(id="job", icon="💼", title="Getting a job", ar="الحصول على وظيفة",
goals=[("I can talk about job searches, applications and interviews.", "-"),
       ("I can talk about past regrets with the third conditional and wish.", "-"),
       ("I can describe my strengths and experience.", "-")],
words="""
💼 | job hunting | البحث عن عمل | Job hunting can take months.
🔎 | job seeker | باحث عن عمل | The fair helps every job seeker.
📋 | vacancy | وظيفة شاغرة | There's a vacancy in the sales team.
📰 | job listing | إعلان وظيفة | I saw the job listing online.
🧾 | job description | الوصف الوظيفي | Read the job description carefully.
🎯 | requirements | المتطلبات | What are the requirements?
🎓 | graduate scheme | برنامج الخريجين | She joined a graduate scheme at a bank.
🧑‍🎓 | internship | تدريب عملي | I did an internship at Aramco.
🧑‍💼 | intern | متدرّب | Our new intern starts on Sunday.
📄 | cover letter | خطاب التقديم | Write a short cover letter.
📑 | references | جهات مرجعية (للتوصية) | Can you provide two references?
🧑‍💼 | recruiter | مسؤول التوظيف | A recruiter called me yesterday.
🏢 | recruitment agency | وكالة توظيف | I registered with a recruitment agency.
🤝 | networking | بناء العلاقات المهنية | Networking is key to finding a job.
🔗 | LinkedIn profile | ملف لينكد إن | Update your LinkedIn profile.
🎤 | job interview | مقابلة عمل | I have a job interview on Sunday.
🧑‍⚖️ | interview panel | لجنة المقابلة | There were three people on the interview panel.
💬 | shortlisted | ضمن القائمة المختصرة | I've been shortlisted for the job.
📞 | follow-up call | مكالمة متابعة | I got a follow-up call from HR.
✅ | job offer | عرض وظيفي | I got a job offer!
❌ | turn down | يرفض (عرضًا) | I decided to turn down the offer.
🖊️ | accept an offer | يقبل عرضًا | I'm happy to accept an offer from them.
📈 | starting salary | الراتب المبدئي | The starting salary is 12,000 riyals.
💰 | benefits package | حزمة المزايا | The benefits package is excellent.
🏥 | medical insurance | التأمين الطبي | Medical insurance is included.
🏖️ | paid holiday | إجازة مدفوعة | I get thirty days of paid holiday.
⏰ | probation period | فترة التجربة | The probation period is three months.
🕘 | working hours | ساعات العمل | The working hours are flexible.
🔄 | flexible | مرن | I need flexible hours.
🏠 | hybrid | هجين (مكتب وبيت) | It's a hybrid job: three days in the office.
📊 | strengths | نقاط القوة | What are your strengths?
⚠️ | weaknesses | نقاط الضعف | Talk about one of your weaknesses.
🧠 | problem-solving | حل المشكلات | Problem-solving is my strength.
🗣️ | communication skills | مهارات التواصل | Good communication skills are essential.
🧑‍🤝‍🧑 | team player | يعمل بروح الفريق | I'm a good team player.
🎯 | self-motivated | لديه دافع ذاتي | We need someone self-motivated.
⏱️ | work under pressure | يعمل تحت الضغط | Can you work under pressure?
🧭 | leadership | القيادة | She showed great leadership.
📚 | qualified | مؤهّل | He's well qualified for the job.
🆕 | entry-level | للمبتدئين | It's an entry-level position.
🧑‍💼 | senior | أقدم، كبير (في المنصب) | He's a senior engineer.
🧑‍💼 | junior | مبتدئ (في المنصب) | She's a junior designer.
🪜 | career ladder | السلّم الوظيفي | He climbed the career ladder fast.
🏢 | position | منصب | She applied for the position of manager.
🏛️ | public sector | القطاع العام | My father works in the public sector.
🏢 | private sector | القطاع الخاص | The private sector is growing.
🇸🇦 | Saudisation | السعودة | Saudisation has created many jobs.
🧑‍💻 | freelance | عمل حر | I work freelance as a designer.
🏪 | self-employed | يعمل لحسابه | My uncle is self-employed.
📉 | redundant | فائض عن الحاجة (مسرّح) | He was made redundant last year.
🔍 | job security | الأمان الوظيفي | Government jobs offer job security.
😊 | job satisfaction | الرضا الوظيفي | Job satisfaction is more important than money.
⚖️ | career prospects | الآفاق المهنية | The career prospects are good.
🎯 | dress smartly | يلبس بأناقة | Dress smartly for the interview.
🤝 | first impression | الانطباع الأول | A first impression is hard to change.
👀 | eye contact | التواصل البصري | Make eye contact with the interviewer.
😰 | nerve-racking | مثير للأعصاب | The interview was nerve-racking.
🙏 | thank-you email | رسالة شكر | Send a thank-you email after the interview.
😔 | I wish I had | ليتني كنت | I wish I had prepared more.
🔙 | if only | لَيت | If only I had applied earlier!
🤔 | would have | كان سـ (في الماضي) | I would have got the job.
🔄 | could have | كان بإمكانه | I could have done better.
⚠️ | should have | كان ينبغي أن | I should have asked more questions.
🧾 | had known | لو كنت عرفت | If I had known, I would have come.
🎓 | had studied | لو كنت درست | If I had studied harder, I would have passed.
🍀 | missed opportunity | فرصة ضائعة | It was a missed opportunity.
""",
partners="""
apply for a position | يتقدّم لمنصب
be shortlisted for | يدخل القائمة المختصرة لـ
turn down a job offer | يرفض عرضًا وظيفيًا
a good team player | يعمل جيدًا ضمن فريق
work under pressure | يعمل تحت الضغط
make a good first impression | يترك انطباعًا أوّل جيدًا
climb the career ladder | يرتقي السلّم الوظيفي
job satisfaction | الرضا الوظيفي
"""
,
grammar=dict(title="Third conditional and wish: past regrets", ar="-",
en="Use the third conditional for an imaginary past: If + had + past participle, would have + past participle. If I had prepared more, I would have got the job. Use I wish / If only + had + past participle to regret the past: I wish I had applied earlier. Use should have for a past mistake: I should have asked.",
rows=[("Imaginary past", "If I had + p.p., I would have + p.p.", "If I'd known, I would have come."), ("Regret", "I wish / If only + had + p.p.", "I wish I had studied engineering."),
      ("Past mistake", "should have / shouldn't have + p.p.", "I shouldn't have been late."), ("Possible past", "could have + p.p.", "I could have got the job.")],
practice="""
If I had prepared more, I ___ have got the job. | would
I wish I ___ applied earlier. | had
If she ___ (know) about the job, she would have applied. | had known
I ___ have asked more questions. It was a mistake. | should
If only I ___ been late for the interview! | hadn't
"""),
say="""
I've been shortlisted for the position, and the interview is on Sunday. | -
If I had prepared more, I would have got the job. | -
I wish I had done an internship when I was at university. | -
I'm a good team player, and I can work under pressure. | -
They offered me the job, but I turned it down. | -
First impressions matter, so dress smartly and make eye contact. | -
""",
dialog="""
A | How did the interview go? | -
B | Not great. I was really nervous, and I forgot my best examples. | -
A | Oh no. Did they ask about your strengths? | -
B | Yes, and I said I was a team player, but I should have given an example. | -
A | Don't worry. You'll do better next time. | -
B | I hope so. If I had practised with a friend, I would have been more confident. | -
""",
talk=[("What job would you like? What are the requirements?", "-", "I'd like to be ___. You need ___."),
      ("What are your strengths and weaknesses?", "-", "My main strength is ___. One weakness is ___."),
      ("Tell me about something you wish you had done differently.", "-", "I wish I had ___. If I had ___, I would have ___."),
      ("What's more important: salary or job satisfaction?", "-", "For me, ___ is more important because ___.")],
challenge=("Imagine a job interview: introduce yourself, describe your experience and strengths, and explain why you want the job, in 60 seconds.", "-"),
speaking=dict(
    part1=["What job do you do, or what job would you like to do?", "How did you find your first job?",
           "Would you like to work for a big company or a small one?", "Do you prefer working alone or in a team?"],
    part2=dict(topic="Describe a job you would like to do in the future.",
               points=["what the job is", "what qualifications you would need", "what you would do every day", "and explain why you would like this job"]),
    part3=["What makes a job interview successful?", "Is it better to have one job for life or to change jobs often?",
           "How will the job market change in the next twenty years?"])),

# ─────────────────────────────────────────────── 11
dict(id="learning", icon="📚", title="Learning and education", ar="التعلّم والتعليم",
goals=[("I can talk about different ways of learning and education systems.", "-"),
       ("I can link ideas with although, despite, however and whereas.", "-"),
       ("I can give a balanced opinion with two sides.", "-")],
words="""
📚 | education system | النظام التعليمي | The education system has changed a lot.
🏫 | state school | مدرسة حكومية | I went to a state school.
🏫 | private school | مدرسة خاصة | A private school can be expensive.
🌍 | international school | مدرسة عالمية | My children go to an international school.
🧑‍🏫 | curriculum | المنهج | The curriculum now includes coding.
📏 | syllabus | الخطة الدراسية لمادة | The syllabus covers ten topics.
🧑‍🎓 | undergraduate | طالب جامعي (بكالوريوس) | She's an undergraduate at KAU.
🎓 | postgraduate | دراسات عليا | He's doing a postgraduate course.
🏛️ | campus | الحرم الجامعي | The campus is huge.
🧑‍🏫 | professor | أستاذ جامعي | Our professor is from Canada.
🧑‍🏫 | lecture | محاضرة | The lecture starts at eight.
🧑‍🤝‍🧑 | seminar | حلقة نقاش | We discuss the topic in the seminar.
👥 | tutorial | درس في مجموعة صغيرة | We have a tutorial every Monday.
📝 | coursework | الأعمال الفصلية | Coursework is 40% of the grade.
📑 | dissertation | أطروحة، رسالة | I'm writing my dissertation.
🔬 | thesis | رسالة علمية | His thesis is about solar energy.
📚 | academic | أكاديمي | Academic writing is hard.
🎓 | tuition fees | الرسوم الدراسية | Tuition fees are rising.
🏅 | merit | الجدارة | The scholarship is based on merit.
🧪 | practical | عملي | The course is very practical.
📖 | theoretical | نظري | The first year is mostly theoretical.
🧠 | learn by heart | يحفظ عن ظهر قلب | We had to learn by heart long poems.
🗂️ | rote learning | الحفظ الصمّ | Rote learning isn't enough.
🧠 | critical thinking | التفكير النقدي | Critical thinking is important.
💡 | imagination | الخيال | Schools should encourage imagination.
🧩 | problem-based learning | التعلّم القائم على حل المشكلات | We use problem-based learning.
🎮 | hands-on | تطبيقي، بالممارسة | I prefer hands-on learning.
👁️ | visual learner | متعلّم بصري | I'm a visual learner. I need pictures.
🎧 | learning style | أسلوب التعلّم | What's your learning style?
🧑‍🏫 | self-study | الدراسة الذاتية | I learned Spanish through self-study.
💻 | distance learning | التعليم عن بُعد | Distance learning is flexible.
🧑‍💻 | online degree | شهادة عبر الإنترنت | You can get an online degree.
🏫 | face-to-face | وجهًا لوجه | I prefer face-to-face classes.
🧑‍🏫 | class size | عدد الطلاب في الفصل | Class size matters for young children.
🎯 | attention | انتباه | Children need individual attention.
🧑‍🎓 | gifted | موهوب | The school has a programme for gifted children.
🧩 | special needs | احتياجات خاصة | She teaches children with special needs.
📉 | drop out | يترك الدراسة | He dropped out of university. Don't drop out!
📈 | academic performance | الأداء الأكاديمي | Sleep affects academic performance.
😰 | exam pressure | ضغط الاختبارات | Exam pressure is very high.
📝 | continuous assessment | التقييم المستمر | I prefer continuous assessment to exams.
🏆 | top marks | أعلى الدرجات | She got top marks in physics.
🧾 | transcript | كشف الدرجات | Send your transcript with the application.
🌍 | study abroad programme | برنامج الدراسة في الخارج | I joined a study abroad programme.
🗣️ | bilingual | ثنائي اللغة | Our school is bilingual.
🧑‍🏫 | language acquisition | اكتساب اللغة | Children are good at language acquisition.
🔤 | literacy rate | معدّل القراءة والكتابة | The literacy rate is over 95%.
🎓 | lifelong learner | متعلّم مدى الحياة | My grandfather is a lifelong learner.
🧠 | knowledge | معرفة | Knowledge is power.
🧰 | vocational | مهني | He did a vocational course in plumbing.
🧑‍🔧 | apprenticeship | تدريب مهني | He's doing an apprenticeship.
🏫 | further education | التعليم المستمر | She went into further education at 40.
🏅 | academic achievement | التحصيل الدراسي | Academic achievement isn't everything.
🏫 | extracurricular | لا منهجي | Extracurricular activities build confidence.
🎭 | school trip | رحلة مدرسية | We went on a school trip to the museum.
📱 | educational app | تطبيق تعليمي | My son uses an educational app.
🤖 | AI tutor | معلّم بالذكاء الاصطناعي | An AI tutor can explain things 24 hours a day.
⚖️ | although | مع أن | Although it's hard, I enjoy it.
🔁 | despite | رغم | Despite the cost, it's worth it.
🔄 | in spite of | على الرغم من | In spite of the rain, we went.
➖ | however | ومع ذلك | It's useful. However, it's expensive.
↔️ | nevertheless | مع ذلك | It's hard. Nevertheless, I enjoy it.
🧭 | on the contrary | على العكس | It isn't easy. On the contrary, it's very hard.
🧩 | even though | حتى لو، مع أن | Even though I studied, I failed.
🗣️ | to sum up | خلاصة القول | To sum up, both systems have advantages.
""",
partners="""
drop out of school | يترك المدرسة
critical thinking | التفكير النقدي
rote learning | الحفظ الصمّ
hands-on experience | خبرة عملية
tuition fees | الرسوم الدراسية
distance learning | التعليم عن بُعد
a lifelong learner | متعلّم مدى الحياة
to sum up | خلاصة القول
"""
,
grammar=dict(title="Contrast: although, despite, however, whereas", ar="-",
en="Use although / even though + a clause: Although it was hard, I passed. Use despite / in spite of + a noun or -ing: Despite the cost, it's worth it. Despite studying, I failed. Use however at the start of a new sentence, with a comma: It's useful. However, it's expensive. Use whereas / while to compare two facts: Some students like exams, whereas others prefer coursework.",
rows=[("+ clause", "although / even though", "Although I was tired, I studied."), ("+ noun / -ing", "despite / in spite of", "Despite the noise, I finished."),
      ("New sentence", "However, …", "It's free. However, it's very busy."), ("Two facts", "whereas / while", "I prefer online classes, whereas my brother doesn't.")],
practice="""
___ it was difficult, I passed the exam. | Although
___ the high fees, many people apply. | Despite
Online classes are flexible. ___, they can be lonely. | However
I like exams, ___ my sister prefers coursework. | whereas
In spite ___ studying hard, he failed. | of
"""),
say="""
Although online learning is flexible, I prefer face-to-face classes. | -
Despite the high tuition fees, the university is very popular. | -
Rote learning isn't enough. However, some memorising is useful. | -
I'm a visual learner, whereas my brother learns by listening. | -
Schools should teach critical thinking, not just facts. | -
To sum up, both systems have advantages and disadvantages. | -
""",
dialog="""
A | Are you going to study abroad or stay here for your master's? | -
B | I'm not sure. Studying abroad is a great experience. However, it's expensive. | -
A | Could you get a scholarship? | -
B | Maybe. Although my grades are good, the competition is tough. | -
A | What about an online degree? | -
B | It's cheaper, whereas abroad I'd improve my English much faster. Despite the cost, I think I'll apply. | -
""",
talk=[("What was good and bad about your school?", "-", "Although ___, ___."),
      ("Do you prefer online or face-to-face learning?", "-", "I prefer ___, whereas ___."),
      ("Should university be free?", "-", "Despite ___, I think ___."),
      ("What's the best way to learn a language?", "-", "I think ___. However, ___.")],
challenge=("Give a balanced 60-second answer: Is it better to study at university or to start working early? Use although, however and whereas.", "-"),
speaking=dict(
    part1=["What are you studying, or what did you study?", "What was your favourite subject at school?",
           "Do you prefer studying alone or with others?", "Would you like to study something new?"],
    part2=dict(topic="Describe a teacher who helped you a lot.",
               points=["who the teacher was", "what subject they taught", "how they helped you", "and explain why you remember them"]),
    part3=["What makes a good teacher?", "Should schools focus more on practical skills?",
           "How will technology change education in the future?"])),

# ─────────────────────────────────────────────── 12
dict(id="science", icon="🔬", title="Science and discovery", ar="العلم والاكتشاف",
goals=[("I can talk about science, inventions and discoveries.", "-"),
       ("I can use the passive in different tenses: has been discovered, will be built.", "-"),
       ("I can describe how something works or was made.", "-")],
words="""
🔬 | discovery | اكتشاف | It was an important discovery.
🧪 | experiment | تجربة علمية | They did an experiment in the lab.
🧫 | laboratory | مختبر | She works in a laboratory.
🧑‍🔬 | researcher | باحث | The researchers published their results. A researcher found the answer.
📊 | results | النتائج | The results were surprising.
📑 | publish | ينشر | They will publish the study next month.
📈 | evidence | دليل | There's no evidence for that.
🔎 | theory | نظرية | It's just a theory.
🧠 | hypothesis | فرضية | We tested the hypothesis.
✅ | prove | يُثبت | Can you prove it?
🧮 | measure | يقيس | We measure the temperature every hour.
📏 | data analysis | تحليل البيانات | Data analysis takes weeks.
🧑‍🔬 | scientific method | المنهج العلمي | Follow the scientific method.
💡 | inventor | مخترع | Who's your favourite inventor?
🏭 | innovation | ابتكار | Innovation drives the economy.
🚀 | space exploration | استكشاف الفضاء | Space exploration is expensive.
🛰️ | astronaut | رائد فضاء | Saudi Arabia sent an astronaut to space.
🌌 | universe | الكون | The universe is huge.
🪐 | orbit | مدار | The moon is in orbit around the Earth.
🌍 | gravity | الجاذبية | Gravity keeps us on the ground.
☀️ | solar system | المجموعة الشمسية | There are eight planets in our solar system.
🔭 | telescope | تلسكوب | We looked at the moon through a telescope.
🧬 | DNA | الحمض النووي | DNA carries genetic information.
🧬 | genetic | جيني | It's a genetic disease.
🦠 | bacteria | بكتيريا | Some bacteria are good for you.
💉 | vaccination | التطعيم | Vaccination saves millions of lives.
💊 | antibiotic | مضاد حيوي | Penicillin was the first antibiotic.
🧠 | brain | دماغ | The brain uses a lot of energy.
❤️ | organ | عضو (في الجسم) | The heart is an organ.
🩺 | transplant | زراعة (عضو) | He had a heart transplant.
🤖 | robotics | علم الروبوتات | She studies robotics.
💻 | software | برمجيات | The software is free.
🧑‍💻 | programming | البرمجة | Programming is a useful skill.
🔋 | battery technology | تقنية البطاريات | Battery technology is improving fast.
⚛️ | nuclear energy | الطاقة النووية | Nuclear energy is controversial.
🌬️ | wind turbine | توربين رياح | A wind turbine produces electricity.
💧 | desalination | تحلية المياه | Desalination gives us drinking water.
🌱 | biotechnology | التقنية الحيوية | Biotechnology helps farmers.
🧪 | chemical reaction | تفاعل كيميائي | Fire is a chemical reaction.
🧲 | magnet | مغناطيس | A magnet attracts metal.
⚡ | electric current | تيار كهربائي | An electric current flows through the wire.
🌡️ | boiling point | درجة الغليان | The boiling point of water is 100 degrees.
🧊 | freezing point | درجة التجمّد | The freezing point of water is zero.
🧮 | calculate | يحسب | Can you calculate the distance?
🔁 | process | عملية | It's a slow process.
🧱 | material | مادة | What material is it made of?
🪨 | mineral | معدن (طبيعي) | Gold is a valuable mineral.
🛢️ | oil field | حقل نفط | Ghawar is the biggest oil field in the world.
🏗️ | civil engineering | الهندسة المدنية | He studied civil engineering.
🌉 | construct | يشيّد | They will construct a new tower.
📐 | design | يصمّم | She wants to design a new museum.
🏛️ | architect | مهندس معماري | Zaha Hadid was a famous architect.
🧪 | clinical trial | تجربة سريرية | The vaccine went through a clinical trial.
🏭 | manufacture | يصنّع | The cars are manufactured in Japan. They manufacture parts here.
🤖 | automated | مؤتمت | The factory is fully automated.
🔐 | patent | براءة اختراع | He has a patent for his invention.
🏅 | Nobel Prize | جائزة نوبل | She won the Nobel Prize.
🌍 | ancient civilisation | حضارة قديمة | The Nabataeans were an ancient civilisation.
🏺 | archaeologist | عالم آثار | The archaeologists found old tools. An archaeologist dug for years.
⛏️ | excavation | تنقيب | The excavation took ten years.
🗿 | artefact | قطعة أثرية | The artefact is 2,000 years old.
🔭 | observe | يرصد، يلاحظ | Scientists observe the stars at night.
🧭 | deep sea | أعماق البحار | Little is known about the deep sea.
📡 | signal | إشارة | The satellite sends a signal to Earth.
⏳ | has been discovered | تمّ اكتشافه | A new planet has been discovered.
🏗️ | is being built | يجري بناؤه | A new city is being built in NEOM.
🔮 | will be used | سيُستخدم | Robots will be used in hospitals.
📜 | was invented | اختُرع | The telephone was invented in 1876.
""",
partners="""
do an experiment | يجري تجربة
make a discovery | يحقّق اكتشافًا
publish the results | ينشر النتائج
there's no evidence | لا يوجد دليل
a medical breakthrough | إنجاز طبي
space exploration | استكشاف الفضاء
it is made of | مصنوع من
a slow process | عملية بطيئة
"""
,
grammar=dict(title="The passive in every tense", ar="-",
en="Form the passive with be in the right tense + past participle. Present: is made. Present continuous: is being built. Past: was invented. Present perfect: has been discovered. Future: will be used. Modal: can be seen. Use by + person only when it's important who did it: The bridge was designed by a Saudi engineer.",
rows=[("Present / continuous", "is made · is being built", "A new metro is being built."), ("Past / present perfect", "was invented · has been found", "Water has been found on Mars."),
      ("Future / modal", "will be used · can be seen", "The comet can be seen tonight."), ("Who did it", "… by + person", "Penicillin was discovered by Fleming.")],
practice="""
The telephone ___ invented in 1876. | was
A new planet has ___ discovered. | been
The new stadium is ___ built right now. | being
Robots ___ be used in every hospital in the future. | will
The comet can ___ seen without a telescope. | be
"""),
say="""
A new medical breakthrough has been announced this week. | -
The telephone was invented in 1876 by Alexander Graham Bell. | -
A huge new city is being built in the north-west of Saudi Arabia. | -
In the future, robots will be used in many hospitals. | -
Most of our drinking water comes from desalination. | -
There's no evidence for that theory. It hasn't been proved. | -
""",
dialog="""
A | Did you read about the discovery near AlUla? | -
B | No. What was found? | -
A | An ancient tomb. It has been studied by archaeologists for months. | -
B | Amazing. Will it be opened to the public? | -
A | Yes, a visitor centre is being built there now. | -
B | I'd love to see it. When will it be finished? | -
""",
talk=[("What invention has changed your life the most?", "-", "I think ___ has changed my life because ___."),
      ("Describe how something is made in your country.", "-", "___ is made from ___. First, it's ___."),
      ("Should governments spend more on space exploration?", "-", "Although ___, I think ___."),
      ("What will be invented in the next fifty years?", "-", "I think ___ will be invented.")],
challenge=("Talk for 60 seconds about an important invention or discovery: what it is, when and how it was invented, and how it has changed the world.", "-"),
speaking=dict(
    part1=["Did you like science at school?", "Are you interested in space?",
           "What's the most useful invention in your home?", "Do you read about new discoveries?"],
    part2=dict(topic="Describe an invention that has changed people's lives.",
               points=["what the invention is", "when it was invented", "how it is used", "and explain how it has changed people's lives"]),
    part3=["Why is scientific research important?", "Should all scientific discoveries be shared with the public?",
           "What problems could science solve in the future?"])),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | bank statement | protein, carbohydrates, fat | nutrients in food
1 | floss | resign, relocate, emigrate | big life changes
1 | milestone | helpline, reference number, on hold | calling customer services
1 | setback | meditation, deep breath, power nap | ways to relax
2 | tenant | commuter, pedestrian, jet-setter | people on the move
2 | motorway | sibling, in-laws, stepmother | family members
2 | fare | balcony, backyard, maid's room | parts of a home
2 | detour | told, asked, explained | verbs for reporting what someone said
3 | sequel | opponent, rival, competitor | people you play against
3 | tactics | comedy, thriller, fantasy | film genres
3 | orchestra | malware, online fraud, cyberbullying | dangers online
3 | spectator | author, poet, director | people who create art
4 | telescope | internship, cover letter, references | applying for a job
4 | vacancy | lecture, seminar, tutorial | university classes
4 | curriculum | astronaut, universe, orbit | space
4 | hypothesis | although, despite, however | words for contrast
"""
