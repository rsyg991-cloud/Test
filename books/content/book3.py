"""Balbal Book 3 · Ready for IELTS (Stage 3, A2 → B1). Single source for build_level.py.

Same format as book1.py and book2.py, plus `speaking` for the IELTS speaking page:
Word line:     emoji | english | arabic | example (the example must contain the word)
Partner line:  english | arabic
Say line:      english | arabic   (Arabic is "-" from this book on: arabic="summary" prints only
Dialog line:   A or B | english | arabic   the goals, grammar notes and word meanings in Arabic)
Grammar practice: sentence with ___ | answer

Topics follow the platform's Stage 3 General English units (content/general/stage3.ts):
experiences, rules and advice, news and stories, the environment, money and shopping, travel
problems, friendship, food and culture, volunteering and plans, plus technology and the future.
Grammar moves from A2 to B1: present perfect and past simple, advice and permission, narrative
tenses, the first and second conditionals, the passive, too and enough, relative clauses, used to,
verb + -ing or to, predictions and future forms.
"""

BOOK = {
    "n": 3, "level": "B1", "stage": "Stage 3 · A2 → B1", "title": "Ready for IELTS",
    "title_ar": "جاهز للآيلتس", "arabic": "summary", "prev_words": 1601,
    "audio_path": "/books/b3",  # audio page on the site; QR codes open <site>/books/b3#<unit>.<n>
    "cover_pics": ["🌍", "📜", "📰", "♻️", "💳", "🧳", "🤝", "🍽️", "🙋", "💻", "🔮", "🎯"],
    "promise": "Twelve units that take you from everyday English to your first IELTS answers: about 900 new words, B1 grammar and an IELTS speaking page in every unit.",
    "promise_ar": "اثنتا عشرة وحدة تنقلك من الإنجليزية اليومية إلى أول إجاباتك في الآيلتس: نحو 900 كلمة جديدة، وقواعد المستوى B1، وصفحة محادثة آيلتس في كل وحدة.",
    # The IELTS speaking page (templates/level.html): what it asks grows from book to book.
    "ielts": {
        "part1": "Answer each question in 2–3 sentences. Give a reason or an example.",
        "part2": "You have one minute to prepare. Then speak for one to two minutes.",
        "part3": "Give your opinion and one reason.",
        "checks": [("Fluency and Coherence", "I kept going and linked my ideas with and, but, because."),
                   ("Lexical Resource", "I used 5+ words from this unit."),
                   ("Grammatical Range and Accuracy", "I used this unit's grammar correctly."),
                   ("Pronunciation", "I spoke clearly and not too fast.")],
        "part2_marks": ["1 minute", "1½ minutes", "2 minutes", "all four points"],
    },
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["6+ new words", "2 word partners", "the grammar", "and, but, because"],
    "outcomes": [
        ("🗣️", "Talk about your experiences and tell a story", "تتكلم عن تجاربك وتحكي قصة"),
        ("💬", "Give your opinion with reasons and examples", "تعطي رأيك بأسباب وأمثلة"),
        ("🎯", "Answer IELTS Speaking Parts 1, 2 and 3", "تجاوب على أجزاء محادثة الآيلتس الثلاثة"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="experiences", icon="🌍", title="Experiences", ar="التجارب",
goals=[("I can talk about experiences in my life.", "أستطيع أن أتكلم عن تجارب في حياتي."),
       ("I can say how long something has been true, with for and since.", "أستطيع أن أقول منذ متى يستمر شيء ما باستخدام for و since."),
       ("I can tell the details of one experience in the past simple.", "أستطيع أن أحكي تفاصيل تجربة واحدة بالماضي البسيط.")],
words="""
🏆 | achievement | إنجاز | Learning to drive was a big achievement for me.
🧗 | adventure | مغامرة | Climbing the mountain was a real adventure.
🌟 | unforgettable | لا يُنسى | It was an unforgettable trip.
🎯 | challenge | تحدٍّ | Living alone was a challenge at first.
🙌 | proud of | فخور بـ | I'm proud of my results.
😨 | frightening | مخيف | The storm was frightening.
😮 | surprising | مفاجئ | The news was surprising.
😳 | embarrassing | محرج | It was an embarrassing mistake.
😌 | satisfying | مُرضٍ | Finishing the project was very satisfying.
😓 | disappointing | مخيب للآمال | The match was disappointing.
🤩 | thrilling | مثير جدًا | The ride was thrilling.
🧭 | once in a lifetime | مرة واحدة في العمر | It was a once in a lifetime chance.
🎢 | roller coaster | قطار الملاهي | The roller coaster was too fast for me.
🪂 | skydiving | القفز المظلي | Have you ever tried skydiving?
🎈 | hot-air balloon | منطاد الهواء الساخن | We flew in a hot-air balloon over AlUla.
🏕️ | go camping | يذهب للتخييم | We go camping in the desert every winter.
🌌 | stargazing | مراقبة النجوم | Stargazing in the desert is amazing.
🐠 | coral reef | شعاب مرجانية | The coral reef in the Red Sea is beautiful.
🦈 | shark | سمك القرش | I've seen a shark while diving.
🧳 | backpacking | السفر بحقيبة الظهر | He went backpacking across Asia.
🏃 | marathon | ماراثون | She has run a marathon.
🎤 | perform | يؤدّي (على المسرح) | I'd love to perform on stage one day.
🎙️ | public speaking | التحدث أمام الجمهور | Public speaking makes me nervous.
📺 | appear | يظهر | Will you appear in the photo?
🏅 | award | جائزة | She has won an award for her design.
🤝 | celebrity | شخص مشهور | Have you ever met a celebrity?
✈️ | first-class | الدرجة الأولى | I've never flown first-class.
🌏 | continent | قارة | He has visited every continent.
🗺️ | foreign country | بلد أجنبي | I've lived in a foreign country.
🪪 | driving licence | رخصة القيادة | I've had my driving licence since 2020.
🏠 | move house | ينتقل من بيت لآخر | We want to move house next year.
🏫 | change schools | ينتقل من مدرسة لأخرى | It's hard to change schools.
🧑‍🍳 | cooking class | درس طبخ | I took a cooking class in Bangkok.
🎨 | pottery class | درس فخار | I've done a pottery class.
🎸 | musical instrument | آلة موسيقية | Can you play a musical instrument?
🌐 | volunteer abroad | يتطوّع في الخارج | She wants to volunteer abroad.
🧠 | life lesson | درس من الحياة | It taught me a life lesson.
📈 | improve | يتحسّن، يحسّن | I want to improve my English.
🔁 | up to now | حتى الآن | Up to now, I've visited six countries.
⏳ | recently | مؤخرًا | I've recently started a new job.
🕐 | lately | في الفترة الأخيرة | Have you been busy lately?
📅 | for | لمدة | I've lived here for five years.
🗓️ | ever since | منذ ذلك الحين | I've loved the sea ever since.
🔂 | how long | منذ متى | How long have you worked there?
🧾 | in my life | في حياتي | I've never seen snow in my life.
⭐ | the first time | المرة الأولى | It was the first time I saw the sea.
🤷 | not yet | ليس بعد | Have you finished? Not yet.
🏁 | complete | يُكمل | You need to complete the course.
🎓 | qualification | مؤهل | What qualifications do you have? A qualification in IT is useful.
🧳 | experienced traveller | مسافر متمرّس | My aunt is an experienced traveller.
🌄 | breathtaking | يخطف الأنفاس | The view was breathtaking.
😬 | terrifying | مرعب | The flight was terrifying.
😂 | hilarious | مضحك جدًا | The film was hilarious.
🙄 | awkward | محرج، غير مريح | There was an awkward silence.
🍀 | lucky | محظوظ | I was lucky to get a seat.
😞 | unlucky | سيئ الحظ | We were unlucky with the weather.
🎁 | treat | شيء ممتع، مكافأة | The trip was a treat for my birthday.
💭 | regret | يندم | I don't regret anything.
🧩 | memorable | لا يُنسى، جدير بالتذكر | It was a memorable day.
🗣️ | describe | يصف | Describe your best day.
🤔 | imagine | يتخيّل | I can't imagine my life without my family.
🗻 | reach | يصل إلى | We want to reach the top before sunrise.
🌊 | rough sea | بحر هائج | The boat trip was cancelled because of the rough sea.
🧊 | jump into | يقفز في | Don't jump into the pool!
🧘 | step out of your comfort zone | يخرج من منطقة راحته | It's good to step out of your comfort zone.
🗒️ | bucket list | قائمة أمنيات العمر | Skydiving is on my bucket list.
🕰️ | at last | أخيرًا | At last, we arrived.
🏔️ | expedition | رحلة استكشافية | They went on an expedition to the mountains.
🛶 | kayaking | التجديف بالكاياك | We went kayaking in Farasan.
🐫 | caravan | قافلة | The caravan crossed the desert.
🧭 | get lost | يضيع | We got lost in the old city. It's easy to get lost there.
🙏 | grateful for | ممتن لـ | I'm grateful for this experience.
💡 | realise | يدرك | Did you realise it was dangerous?
🌱 | personal growth | النمو الشخصي | Travel is good for personal growth.
🎬 | in the end | في النهاية | In the end, everything was fine.
""",
partners="""
have a great time | يقضي وقتًا رائعًا
for the first time | لأول مرة
once in a lifetime | مرة واحدة في العمر
learn a lesson | يتعلّم درسًا
step out of your comfort zone | يخرج من منطقة راحته
on my bucket list | في قائمة أمنياتي
so far | حتى الآن
in the end | في النهاية
"""
,
grammar=dict(title="Present perfect or past simple · for and since", ar="نستخدم المضارع التام للتجربة دون وقت محدد: I've been to Japan. ونستخدم الماضي البسيط إذا ذكرنا متى حدث: I went there in 2019. ومع المضارع التام نستخدم for للمدة، و since لنقطة البداية.",
rows=[("Experience", "have / has + past participle", "I've tried skydiving."), ("Finished time", "past simple + when", "I tried it last summer."),
      ("Duration", "for + a period", "I've lived here for six years."), ("Start point", "since + a time", "I've known her since school.")],
practice="""
I've ___ (be) to Egypt twice. | been
I ___ (go) there last year. | went
I've lived in Jeddah ___ ten years. | for
She has worked here ___ 2018. | since
___ you ever run a marathon? | Have
"""),
say="""
I've been to six countries so far, but I've never seen snow. | -
I've lived in Riyadh since 2017. | -
The first time I flew, I was very nervous. | -
It was a once in a lifetime experience. | -
Skydiving is on my bucket list. | -
In the end, I learned an important lesson. | -
""",
dialog="""
A | Have you ever done anything really exciting? | -
B | Yes, I have. I went diving in the Red Sea last summer. | -
A | Wow! What was it like? | -
B | Breathtaking. I saw a coral reef and even a small shark. | -
A | Weren't you scared? | -
B | A little at first. But it was the best experience of my life. | -
""",
talk=[("What's the most exciting thing you've ever done?", "-", "The most exciting thing I've done is ___."),
      ("How long have you lived in your home?", "-", "I've lived there for / since ___."),
      ("What's on your bucket list?", "-", "I'd love to ___ one day."),
      ("Describe the first time you did something new.", "-", "The first time I ___, I felt ___.")],
challenge=("Talk for 60 seconds about an unforgettable experience: what happened, when, how you felt and what you learned.", "-"),
speaking=dict(
    part1=["Do you like trying new things? Why or why not?", "Have you ever visited a place that surprised you?",
           "How long have you lived in your town?", "What new thing would you like to try?"],
    part2=dict(topic="Describe an exciting experience you have had.",
               points=["what it was", "when and where it happened", "who you were with", "and explain why it was exciting"]),
    part3=["Why do some people enjoy dangerous activities?", "Is it important for young people to travel? Why?",
           "How do new experiences help people grow?"])),

# ─────────────────────────────────────────────── 2
dict(id="rules", icon="📜", title="Rules and advice", ar="القوانين والنصائح",
goals=[("I can talk about rules at work, at school and in public places.", "أستطيع أن أتكلم عن القوانين في العمل والمدرسة والأماكن العامة."),
       ("I can give and ask for advice.", "أستطيع أن أعطي النصيحة وأطلبها."),
       ("I can say what is allowed and not allowed.", "أستطيع أن أقول ما هو مسموح وما هو ممنوع.")],
words="""
📜 | law | قانون | It's against the law to drive without a licence.
🚫 | forbidden | محظور | Smoking is forbidden inside the building.
✅ | allowed | مسموح | Are we allowed to use phones?
🙅 | not allowed | غير مسموح | Food is not allowed in the library.
🪪 | permission | إذن | You need permission to leave early.
📝 | permit | تصريح | You need a permit to fish here.
🧾 | penalty | عقوبة، غرامة | The penalty for speeding is high.
🚨 | speeding | السرعة الزائدة | Speeding is dangerous.
📸 | speed camera | كاميرا السرعة | There's a speed camera on this road.
🔴 | red light | الإشارة الحمراء | Never drive through a red light.
🦺 | seat belt | حزام الأمان | Always wear your seat belt.
🪖 | helmet | خوذة | You must wear a helmet on a motorbike.
📵 | switch off | يطفئ | Please switch off your phone.
🚭 | no smoking | ممنوع التدخين | This is a no smoking area.
🧑‍⚖️ | legal | قانوني | Is it legal to park here?
⚖️ | illegal | غير قانوني | It's illegal to use your phone while driving.
🗳️ | obey | يطيع، يلتزم | Everyone must obey the rules.
🙃 | break the rules | يخالف القوانين | Don't break the rules.
📏 | strict rules | قوانين صارمة | The school has strict rules.
👔 | dress code | قواعد اللباس | The dress code at work is formal.
⏰ | punctual | دقيق في المواعيد | Please be punctual.
📵 | silent | صامت | Put your phone on silent.
🧑‍🏫 | advice | نصيحة | Can I give you some advice?
💬 | advise | ينصح | I advise you to see a doctor.
🗣️ | suggest | يقترح | I suggest taking a taxi.
💡 | suggestion | اقتراح | That's a good suggestion.
👍 | recommend | يوصي بـ | I recommend this book.
🤔 | ought to | ينبغي | You ought to rest.
⚠️ | had better | من الأفضل أن | You had better hurry, or you'll miss the bus.
🧭 | tip | نصيحة سريعة | Here's a tip: write new words in a notebook.
🎯 | it's a good idea to | من الجيد أن | It's a good idea to arrive early.
❗ | warning | تحذير | Read the warning on the box.
🛑 | warn | يحذّر | I want to warn you about this road.
🚸 | careful | حذِر | Be careful when you cross the road.
🛟 | safety | السلامة | Safety comes first.
🔒 | secure | آمن، محكم | Keep your password secure.
🔑 | password | كلمة المرور | Don't share your password.
🧯 | fire exit | مخرج الطوارئ | Don't block the fire exit.
🚷 | private property | ملكية خاصة | This is private property. Keep out!
🐕 | on a lead | مربوط بمقود | Keep your dog on a lead.
🌳 | public place | مكان عام | Don't shout in a public place.
🧹 | dump | يرمي (نفايات) | Don't dump rubbish in the desert.
🗑️ | bin | سلة مهملات | Put it in the bin.
🧑‍💼 | employer | صاحب العمل | Your employer must give you a contract.
📃 | contract | عقد | Read the contract before you sign it.
✍️ | signature | توقيع | Put your signature here, please.
📆 | annual leave | إجازة سنوية | I have thirty days of annual leave.
🤒 | sick leave | إجازة مرضية | He's on sick leave.
⌛ | notice | إشعار مسبق | You have to give one month's notice.
👨‍👩‍👧 | parental | أبوي، للوالدين | Do you need parental permission?
👪 | show respect | يُظهر الاحترام | Always show respect to your elders.
🧓 | elders | كبار السن | We always greet our elders first.
😶 | manners | آداب السلوك | Good manners are important.
🙇 | apologise | يعتذر | You should apologise to him.
🤝 | behaviour | سلوك | His behaviour in class was excellent.
🎓 | instructions | تعليمات | Follow the instructions carefully.
📖 | guidelines | إرشادات | Read the guidelines before you start.
✔️ | stick to | يلتزم بـ | Stick to the rules and you'll be fine.
🚦 | road sign | لافتة طريق | The road sign says "No entry".
🚧 | no entry | ممنوع الدخول | That road is no entry.
🧠 | common sense | الحس السليم | Use your common sense.
😇 | sensible | عاقل، حكيم | Be sensible with money.
🙈 | ignore | يتجاهل | Don't ignore the warning.
🤷 | optional | اختياري | The uniform is optional.
❗ | compulsory | إلزامي | English is compulsory at my school.
📏 | limit | حدّ | The speed limit is 120.
🧒 | under 18 | تحت 18 سنة | It's not for people under 18.
🔞 | age limit | حدّ العمر | Is there an age limit?
🧑‍⚖️ | punishment | عقوبة | The punishment was a big fine.
🚔 | arrest | يعتقل | The police can arrest you for that.
🗣️ | complain about | يشتكي من | People complain about the new rules.
🙂 | reasonable | معقول | I think the rule is reasonable.
👎 | unfair | غير عادل | It's unfair to punish everyone.
💭 | in my opinion | في رأيي | In my opinion, the rules are too strict.
""",
partners="""
break the rules | يخالف القوانين
follow the instructions | يتّبع التعليمات
get a fine | يحصل على غرامة
wear a seat belt | يربط حزام الأمان
give someone advice | ينصح شخصًا
it's against the law | مخالف للقانون
take my advice | خذ بنصيحتي
in my opinion | في رأيي
"""
,
grammar=dict(title="Advice and permission: should, ought to, had better, be allowed to", ar="للنصيحة نستخدم should أو ought to: You should rest. وللتحذير القوي had better: You'd better hurry. وللسؤال عن النصيحة: What should I do? وللإذن نستخدم be allowed to، وفي النفي not allowed to للمنع.",
rows=[("Advice", "should / ought to + verb", "You should see a doctor."), ("Strong advice", "had better ('d better)", "You'd better leave now."),
      ("Permission", "be allowed to", "We're allowed to wear jeans on Thursday."), ("Not allowed", "not allowed to · mustn't", "You aren't allowed to park here.")],
practice="""
You look tired. You ___ go to bed early. | should
You ___ better take an umbrella. It's going to rain. | had
Are we ___ to use our phones in the exam? | allowed
You ought ___ apologise. | to
What ___ I do? | should
"""),
say="""
You shouldn't use your phone while you're driving. | -
In my opinion, the new rules are fair. | -
We aren't allowed to eat in the classroom. | -
You'd better leave now, or you'll be late. | -
My advice is to read the contract before you sign it. | -
It's a good idea to arrive ten minutes early. | -
""",
dialog="""
A | I start my new job on Sunday. Any advice? | -
B | Be punctual and follow the dress code. That's really important. | -
A | Are we allowed to work from home? | -
B | Only on Thursdays, and you need permission from your manager. | -
A | What should I do on the first day? | -
B | Ask questions and learn people's names. You'll be fine! | -
""",
talk=[("What rules did you have at school?", "-", "We had to ___. We weren't allowed to ___."),
      ("Which rule in your country do you think is the most important?", "-", "I think ___ because ___."),
      ("Give advice to someone who wants to learn English.", "-", "You should ___. It's a good idea to ___."),
      ("Is there a rule you think is unfair?", "-", "In my opinion, ___ is unfair because ___.")],
challenge=("Talk for 60 seconds about the rules at your work or school: what you must do, what you're not allowed to do and what you think of the rules.", "-"),
speaking=dict(
    part1=["Were there many rules at your school?", "Do you think rules are important? Why?",
           "Who do you ask for advice?", "Do you usually follow advice from others?"],
    part2=dict(topic="Describe a rule that you think is important.",
               points=["what the rule is", "where the rule exists", "what happens if people break it", "and explain why you think it is important"]),
    part3=["Why do some people break rules?", "Should parents be strict with children?",
           "Are there more rules today than in the past? Why?"])),

# ─────────────────────────────────────────────── 3
dict(id="news", icon="📰", title="News and stories", ar="الأخبار والقصص",
goals=[("I can understand and talk about news stories.", "أستطيع أن أفهم الأخبار وأتكلم عنها."),
       ("I can tell a story using the past simple, past continuous and past perfect.", "أستطيع أن أحكي قصة بالماضي البسيط والمستمر والتام."),
       ("I can react to news.", "أستطيع أن أتفاعل مع الأخبار.")],
words="""
📰 | headline | عنوان رئيسي | Did you see the headline today?
🗞️ | article | مقال | I read an interesting article about AI.
📺 | the news | الأخبار | I watch the news every evening.
🎙️ | journalist | صحفي | The journalist asked many questions.
📻 | reporter | مراسل | A reporter spoke to the witnesses.
🧑‍💼 | editor | محرّر | The editor checks every article.
📡 | broadcast | يبث | The match was broadcast live.
🔴 | live coverage | تغطية مباشرة | There was live coverage of the match.
🌐 | news website | موقع إخباري | I read a news website every morning.
📲 | notification | إشعار | I got a notification about the news.
🔥 | breaking news | خبر عاجل | Here is some breaking news.
🗓️ | update | تحديث | Here's the latest update.
🧾 | according to | وفقًا لـ | According to the report, prices are rising.
🕵️ | investigate | يحقّق | The police are going to investigate the crash.
👀 | witness | شاهد | A witness saw the accident.
🚗 | crash | حادث تصادم | There was a crash on the highway.
💥 | accident | حادث | Nobody was hurt in the accident.
🔥 | fire broke out | اندلع حريق | A fire broke out in a factory.
🌊 | heavy flooding | فيضانات شديدة | Heavy flooding closed several roads.
🌍 | earthquake | زلزال | There was an earthquake in Turkey.
🌪️ | disaster | كارثة | The storm was a disaster for the farmers.
🚑 | injure | يصيب | Be careful or you'll injure yourself.
🆘 | rescue | ينقذ | Firefighters came to rescue the family.
🦸 | hero | بطل | The young man was a hero.
🦹 | thief | لص | The thief ran away.
💰 | steal | يسرق | Did someone steal your bike?
🔓 | break into | يقتحم | Somebody broke into the shop. They tried to break into the house next door too.
👮 | chase | يطارد | The police had to chase the thief.
🔍 | search | يبحث، تفتيش | The search went on all night.
❓ | mystery | لغز | It's still a mystery.
🧩 | solve | يحل | Can you solve the mystery?
📁 | case | قضية | The case is closed.
🗣️ | announce | يعلن | The company will announce a new phone.
📢 | statement | تصريح، بيان | The minister made a statement.
🏛️ | minister | وزير | The minister visited the hospital.
🏙️ | mayor | عمدة، رئيس البلدية | The mayor opened the new park.
🏗️ | launch | يطلق | They plan to launch a new project.
📈 | rise | يرتفع | Prices continue to rise.
📉 | fall | ينخفض | The number of accidents continues to fall.
🌡️ | record | رقم قياسي | Temperatures hit a record high.
🏅 | break a record | يحطّم رقمًا قياسيًا | She wants to break a record this year.
🏆 | victory | انتصار | Fans celebrated the victory in the streets.
📖 | story | قصة | Tell me the story again.
✍️ | plot | حبكة | The plot was very clever.
🎭 | character | شخصية (في قصة) | The main character is a young doctor.
🧒 | once upon a time | كان يا ما كان | Once upon a time, there was a poor fisherman.
⏩ | all of a sudden | فجأة | All of a sudden, the lights went out.
🔜 | soon after | بعد ذلك بقليل | Soon after, the police arrived.
⏮️ | earlier | في وقت سابق | Earlier that day, it had rained.
🔚 | eventually | في النهاية | Eventually, they found the boy.
😮 | shocked | مصدوم | I was shocked by the news.
😢 | upset | منزعج، حزين | She was upset when she heard the news.
😃 | delighted | مسرور جدًا | We were delighted with the result.
😲 | amazed | مندهش | I was amazed by the story.
🤯 | unbelievable | لا يُصدَّق | That's unbelievable!
🙏 | thank goodness | الحمد لله | Thank goodness nobody was hurt.
😬 | how awful | يا للفظاعة | How awful! Is he OK?
🎊 | good news | أخبار سارة | I've got some good news.
😞 | bad news | أخبار سيئة | I'm afraid I have bad news.
💬 | rumour | إشاعة | It's just a rumour.
❌ | fake news | أخبار كاذبة | Don't share fake news.
✅ | fact | حقيقة | Is that a fact or an opinion?
🔎 | source | مصدر | What's the source of this story?
🧑‍🤝‍🧑 | the public | عامة الناس | The park is open to the public.
🗳️ | election | انتخابات | Who won the election?
🌍 | international | دولي | It's international news.
🏠 | local news | الأخبار المحلية | I prefer local news.
🎞️ | documentary | فيلم وثائقي | I watched a documentary about whales.
📝 | press conference | مؤتمر صحفي | The coach spoke at a press conference.
🔙 | had happened | كان قد حدث | I didn't know what had happened.
👋 | had left | كان قد غادر | When I arrived, the bus had left.
😴 | was sleeping | كان نائمًا | I was sleeping when the phone rang.
🌧️ | was pouring | كانت تمطر بغزارة | It was pouring when the accident happened.
🎙️ | cover | يغطّي (خبرًا) | Many reporters will cover the story tonight.
📱 | go viral | ينتشر بسرعة | The video went viral. Videos like that often go viral.
""",
partners="""
breaking news | خبر عاجل
break into a house | يقتحم بيتًا
break a record | يحطّم رقمًا قياسيًا
a fire broke out | اندلع حريق
according to the report | وفقًا للتقرير
go viral | ينتشر بسرعة
I was shocked by | صُدمت بـ
thank goodness | الحمد لله
"""
,
grammar=dict(title="Telling a story: past simple, past continuous, past perfect", ar="في القصة نستخدم الماضي البسيط للأحداث الرئيسية بالترتيب، والماضي المستمر للخلفية: It was raining. ونستخدم الماضي التام، وصيغته had مع التصريف الثالث، لحدث وقع قبل حدث آخر في الماضي: When I arrived, the bus had left.",
rows=[("Main events", "past simple", "The thief ran away."), ("Background", "was / were + -ing", "It was raining and people were waiting."),
      ("Earlier event", "had + past participle", "I didn't know he had left."), ("Linking", "suddenly · then · eventually", "Eventually, the police caught him.")],
practice="""
When I got to the station, the train ___ (leave). | had left
It ___ (rain) when the accident happened. | was raining
Suddenly, a man ___ (run) out of the shop. | ran
She was upset because someone ___ (steal) her bag. | had stolen
What ___ you doing when you heard the news? | were
"""),
say="""
Did you hear the breaking news this morning? | -
According to the report, nobody was injured. | -
I was driving to work when I heard about the accident. | -
When the police arrived, the thieves had already left. | -
Thank goodness everyone is safe. | -
Don't share it. It might be fake news. | -
""",
dialog="""
A | Have you seen the news? A fire broke out in the mall last night. | -
B | No! Was anyone hurt? | -
A | Thank goodness, no. Most shops had closed when it started. | -
B | How did it start? | -
A | They're still investigating. A witness said she saw smoke from a restaurant. | -
B | How awful. I was there yesterday afternoon! | -
""",
talk=[("How do you usually get the news?", "-", "I usually read ___ / watch ___."),
      ("Tell me about a news story you remember.", "-", "I remember when ___. It had ___."),
      ("Tell a short story that starts with 'I was walking home when…'", "-", "I was walking home when suddenly ___."),
      ("Do you trust news on social media?", "-", "Not always, because ___.")],
challenge=("Tell a story for 60 seconds, real or invented: set the scene, say what happened, what had happened before, and how it ended.", "-"),
speaking=dict(
    part1=["How often do you read or watch the news?", "Do you prefer local or international news?",
           "Do you enjoy reading stories?", "Did you like stories when you were a child?"],
    part2=dict(topic="Describe a piece of news that you found interesting.",
               points=["what the news was", "when and how you heard it", "who you told about it", "and explain why it interested you"]),
    part3=["Why do people share news on social media?", "How can people recognise fake news?",
           "Is it better to get news from TV or from the internet? Why?"])),
# ─────────────────────────────────────────────── 4
dict(id="environment", icon="♻️", title="The environment", ar="البيئة",
goals=[("I can talk about environmental problems and their causes.", "أستطيع أن أتكلم عن مشكلات البيئة وأسبابها."),
       ("I can talk about what will happen if we do or don't act.", "أستطيع أن أتكلم عما سيحدث إذا تصرّفنا أو لم نتصرّف."),
       ("I can suggest ways to protect the environment.", "أستطيع أن أقترح طرقًا لحماية البيئة.")],
words="""
🌍 | planet | كوكب | We only have one planet.
🌡️ | global warming | الاحترار العالمي | Global warming is a serious problem.
🌦️ | climate change | التغيّر المناخي | Climate change affects every country.
🏭 | pollution | تلوّث | Air pollution is bad for our lungs.
💨 | air quality | جودة الهواء | The air quality is poor today.
🏭 | pollute | يلوّث | Factories pollute the rivers.
🚗 | exhaust fumes | عوادم السيارات | Exhaust fumes make the air dirty.
⛽ | fuel | وقود | Cars use a lot of fuel.
🛢️ | fossil fuels | الوقود الأحفوري | We need to use fewer fossil fuels.
☀️ | solar power | الطاقة الشمسية | Saudi Arabia is building solar power plants.
🌬️ | wind power | طاقة الرياح | Wind power is clean.
🔋 | renewable energy | الطاقة المتجددة | Renewable energy is the future.
⚡ | electricity | الكهرباء | Turn off the lights to save electricity.
💡 | save energy | يوفّر الطاقة | Close the windows to save energy.
🚰 | waste water | يهدر الماء | Don't waste water when you brush your teeth.
🗑️ | waste | نفايات | We produce too much waste.
🧴 | plastic | بلاستيك | Plastic takes hundreds of years to break down.
🛍️ | plastic bag | كيس بلاستيك | Take your own bag, not a plastic bag.
🥤 | single-use | يُستخدم مرة واحدة | Avoid single-use cups.
♻️ | reuse | يعيد الاستخدام | Reuse your water bottle.
🔄 | reduce | يقلّل | We must reduce our waste.
🧺 | recycling bin | سلة إعادة التدوير | Put the cans in the recycling bin.
🍂 | compost | سماد عضوي | We turn food waste into compost.
🏞️ | landfill | مكب النفايات | Most rubbish goes to landfill.
🔥 | bonfire | نار مكشوفة | Don't light a bonfire in the garden.
🌳 | plant trees | يزرع الأشجار | The city wants to plant trees in every street.
🪓 | cut down | يقطع (الأشجار) | They cut down the forest to build houses.
🌲 | deforestation | إزالة الغابات | Deforestation is a big problem in the Amazon.
🏜️ | desertification | التصحّر | Desertification is growing in many regions.
💧 | drought | جفاف | The drought lasted three years.
🌊 | sea level | مستوى سطح البحر | Sea levels are rising. The sea level could rise by one metre.
🧊 | ice cap | الغطاء الجليدي | The ice cap is getting smaller.
🐻‍❄️ | endangered | مهدّد بالانقراض | The Arabian leopard is endangered.
🦖 | extinct | منقرض | Dinosaurs are extinct.
🐾 | wildlife | الحياة البرية | We must protect wildlife.
🦌 | species | نوع (من الكائنات) | Many species are in danger.
🏞️ | habitat | موطن طبيعي | The animals are losing their habitat.
🛡️ | protect | يحمي | We need laws to protect the sea.
🏕️ | national park | محمية طبيعية | There is a new national park in the north.
🌿 | eco-friendly | صديق للبيئة | Buy eco-friendly products.
👣 | carbon footprint | البصمة الكربونية | Flying increases your carbon footprint.
🚲 | public transport | النقل العام | Use public transport when you can.
🚇 | car-free | خالٍ من السيارات | The old town is car-free on Fridays.
🔌 | electric car | سيارة كهربائية | My uncle bought an electric car.
🌱 | sustainable | مستدام | We need a sustainable way of life.
📉 | decrease | يقلّ | The number of birds continues to decrease.
📈 | increase | يزداد | The temperature continues to increase.
⚠️ | threat | تهديد | Pollution is a threat to sea life.
🧯 | damage | ضرر، يضر | Plastic can damage the sea.
💀 | harmful | ضار | These chemicals are harmful.
🧪 | chemicals | مواد كيميائية | Don't pour chemicals down the sink.
🌫️ | smog | ضباب دخاني | There is smog over the city.
🔊 | noise pollution | التلوث الضوضائي | Noise pollution is a problem in big cities.
💡 | light pollution | التلوث الضوئي | Light pollution hides the stars.
🧑‍🔬 | scientist | عالِم | The scientist explained the problem clearly.
📊 | research | بحث | Research shows that the sea is getting warmer.
🗣️ | campaign | حملة | There's a campaign to stop plastic bags.
✊ | take action | يتّخذ إجراءً | We must take action now.
🤝 | make a difference | يُحدث فرقًا | Small changes can make a difference.
🛒 | consumer | مستهلك | Every consumer can choose greener products.
🏷️ | label | ملصق | Read the label before you buy.
🧑‍🤝‍🧑 | future generations | الأجيال القادمة | We must protect the planet for future generations.
🌏 | the environment | البيئة | Cars are bad for the environment.
🌿 | greenhouse gas | غاز دفيئة | Cars produce greenhouse gas.
🐟 | overfishing | الصيد الجائر | Overfishing is a threat to the sea.
🪸 | coral | مرجان | Warm water kills coral.
🔆 | heatwave | موجة حر | The heatwave lasted two weeks.
🌀 | extreme weather | طقس متطرّف | Extreme weather can destroy homes.
🏚️ | destroy | يدمّر | Storms can destroy villages.
😟 | worried about | قلق بشأن | I'm worried about the future.
🤷 | unless | إلا إذا | Nothing will change unless we act.
🔮 | as long as | ما دام، بشرط أن | It will be OK as long as we act now.
🧭 | solution | حل | What's the best solution?
❓ | cause | سبب، يسبّب | Traffic is the main cause of air pollution.
➡️ | effect | تأثير، نتيجة | Global warming has a big effect on farming.
""",
partners="""
protect the environment | يحمي البيئة
reduce waste | يقلّل النفايات
save energy | يوفّر الطاقة
take action | يتّخذ إجراءً
make a difference | يُحدث فرقًا
climate change | التغيّر المناخي
renewable energy | الطاقة المتجددة
for future generations | من أجل الأجيال القادمة
"""
,
grammar=dict(title="First conditional · unless", ar="الشرط الأول لشيء ممكن في المستقبل: If مع المضارع البسيط، ثم will مع الفعل: If we plant trees, the air will be cleaner. لا نستخدم will بعد if. و unless تعني «إلا إذا»: Nothing will change unless we act.",
rows=[("If + present", "If we recycle,", "If we recycle, we'll reduce waste."), ("will + verb", "…we'll / it'll / they'll + verb", "The sea will rise if the ice melts."),
      ("Negative", "If … don't …, … won't …", "If we don't act, it won't get better."), ("unless", "unless = if … not", "It will get worse unless we act.")],
practice="""
If we ___ (use) less plastic, the sea will be cleaner. | use
If it ___ (not / rain), there will be a drought. | doesn't rain
The planet will get hotter ___ we reduce pollution. | unless
If you take the metro, you ___ save money. | will
What ___ happen if the ice melts? | will
"""),
say="""
If we don't take action now, the problem will get worse. | -
Small changes can make a big difference. | -
I always take my own bag. I never use plastic bags. | -
Renewable energy is the future, especially solar power. | -
The temperature will keep rising unless we reduce pollution. | -
We must protect the planet for future generations. | -
""",
dialog="""
A | Did you know that this beach was covered in plastic last week? | -
B | Really? That's terrible. Where does it all come from? | -
A | Mostly from single-use bottles and bags. There's a clean-up on Saturday. | -
B | Count me in. If more people come, we'll finish faster. | -
A | Great. I'll bring gloves and bags. | -
B | And I'll tell my friends. Every little helps! | -
""",
talk=[("What's the biggest environmental problem in your city?", "-", "I think it's ___ because ___."),
      ("What do you do to help the environment?", "-", "I ___ and I try to ___."),
      ("What will happen if we don't change?", "-", "If we don't ___, ___ will ___."),
      ("Should plastic bags be banned? Why?", "-", "Yes / No, because ___.")],
challenge=("Talk for 60 seconds about one environmental problem: what causes it, what will happen if we don't act, and what people can do.", "-"),
speaking=dict(
    part1=["Do you think your city is clean?", "Do you recycle at home?",
           "Do you prefer to walk or drive? Why?", "Has the weather in your country changed?"],
    part2=dict(topic="Describe something you do to help the environment.",
               points=["what you do", "when you started doing it", "how easy or difficult it is", "and explain why you think it is important"]),
    part3=["Who is more responsible for protecting the environment, governments or people?", "Why do some people not care about the environment?",
           "Will people use cars less in the future? Why?"])),

# ─────────────────────────────────────────────── 5
dict(id="money", icon="💳", title="Money and shopping", ar="المال والتسوّق",
goals=[("I can talk about spending, saving and managing money.", "أستطيع أن أتكلم عن الإنفاق والادخار وإدارة المال."),
       ("I can say where things are made and how they are sold, using the passive.", "أستطيع أن أقول أين تُصنع الأشياء وكيف تُباع باستخدام المبني للمجهول."),
       ("I can return something and make a complaint in a shop.", "أستطيع أن أُرجع غرضًا وأقدّم شكوى في متجر.")],
words="""
💳 | credit card | بطاقة ائتمان | Can I pay by credit card?
💳 | debit card | بطاقة خصم مباشر | I usually use my debit card.
🏧 | cash machine | صرّاف آلي | Is there a cash machine near here?
🏦 | bank account | حساب بنكي | I opened a bank account.
💰 | savings | مدخرات | I keep my savings in the bank.
🐷 | save up | يدّخر | I'm saving up for a new car. You should save up too.
💸 | spend | ينفق | How much do you spend on food?
🤑 | waste money | يهدر المال | Don't waste money on things you don't need.
📊 | afford | يستطيع تحمّل التكلفة | I can't afford a new phone.
🧾 | loan | قرض | He took a loan from the bank.
💵 | borrow money | يقترض مالًا | I don't like to borrow money.
🤝 | owe | يدين بـ | I owe you 50 riyals.
📉 | debt | دَين | He's in debt.
📈 | interest | فائدة (بنكية) | What's the interest on the loan?
💹 | invest | يستثمر | My father wants to invest in property.
📆 | instalment | قسط | I pay one instalment every month.
🧮 | monthly | شهري | My monthly rent is 3,000 riyals.
🏠 | bills | الفواتير | I pay the bills at the end of the month.
⚡ | electricity bill | فاتورة الكهرباء | The electricity bill is high in summer.
📲 | transfer | يحوّل | I'll transfer the money tonight.
📱 | contactless | دفع بدون تلامس | You can pay contactless.
🛒 | online shopping | التسوّق عبر الإنترنت | Online shopping is very convenient.
🚚 | free delivery | توصيل مجاني | There's free delivery on orders over 100 riyals.
📦 | parcel | طرد | A parcel arrived for you.
🛍️ | bargain | صفقة رابحة | This jacket was a real bargain.
🏷️ | half price | نصف السعر | Everything is half price today.
🎟️ | voucher | قسيمة | I've got a 100-riyal voucher.
🔖 | coupon code | كود خصم | Enter the coupon code at checkout.
✅ | checkout | صفحة الدفع، الكاشير | Go to the checkout to pay.
🧾 | money back | استرداد المال | They gave me my money back.
🔄 | send back | يعيد إرسال | I want to send back these shoes.
🧾 | proof of purchase | إثبات الشراء | Do you have proof of purchase?
⚠️ | faulty | معيب | The kettle is faulty.
👕 | the wrong size | المقاس الخطأ | They sent the wrong size.
🧵 | made of | مصنوع من | This bag is made of leather.
🌍 | made in | صُنع في | My phone was made in China.
🏭 | produce | يُنتج | Farms in Al-Qassim produce a lot of dates.
🚢 | import | يستورد | We import a lot of rice from India.
📦 | export | يصدّر | Saudi Arabia is a big country that can export oil and dates.
🏷️ | brand | علامة تجارية | What's your favourite brand?
💎 | luxury | فاخر | They sell luxury watches.
💲 | value for money | يستحق سعره | This phone is good value for money.
💸 | overpriced | سعره مبالغ فيه | The food at the airport is overpriced.
🤏 | reasonable price | سعر معقول | The hotel has a reasonable price.
🏬 | department store | متجر متعدد الأقسام | There's a big department store in the mall.
🛒 | trolley | عربة التسوّق | Can you get a trolley?
🧺 | shopping bag | حقيبة تسوّق | Bring your own shopping bag.
🧑‍💼 | sales assistant | مندوب مبيعات | Ask the sales assistant for help.
🕘 | opening hours | ساعات العمل | What are the opening hours?
🧾 | spending | الإنفاق | I check my spending every week.
📝 | shopping list | قائمة التسوّق | I never shop without a shopping list.
🛍️ | impulse buy | شراء عشوائي | The sunglasses were an impulse buy.
💡 | compare prices | يقارن الأسعار | Always compare prices online.
🧐 | second-hand | مستعمل | I bought a second-hand car.
🆕 | brand new | جديد تمامًا | It's brand new.
🔧 | in good condition | بحالة جيدة | The car is in good condition.
🧑‍🤝‍🧑 | haggle | يفاصل في السعر | You can haggle in the old market.
💬 | special offer | عرض خاص | There's a special offer on phones.
🏷️ | price tag | بطاقة السعر | Look at the price tag.
💰 | tax | ضريبة | Is tax included?
🧾 | VAT | ضريبة القيمة المضافة | The price includes 15% VAT.
🪙 | coin | عملة معدنية | I found a coin on the floor.
💵 | note | ورقة نقدية | Do you have a 50-riyal note?
💱 | small change | فكّة | Do you have any small change?
🎁 | gift card | بطاقة هدية | I got a gift card for my birthday.
⭐ | loyalty card | بطاقة ولاء | Do you have a loyalty card?
🛡️ | guarantee | ضمان | It comes with a two-year guarantee.
📦 | package | طرد | Your package was delivered this morning.
🚚 | was delivered | تم توصيله | Your order was delivered yesterday.
🏭 | is made | يُصنع | This cheese is made in France.
🛍️ | are sold | تُباع | These dates are sold all over the world.
🎨 | was designed | صُمّم | The bag was designed by a Saudi artist.
🧑‍💼 | customer review | تقييم العملاء | Read each customer review before you buy.
""",
partners="""
pay by card | يدفع بالبطاقة
save up for | يدّخر من أجل
can't afford | لا يستطيع تحمّل تكلفة
a real bargain | صفقة رابحة حقًا
good value for money | يستحق سعره
get a refund | يسترد المال
be on a budget | ميزانيته محدودة
made in China | صُنع في الصين
"""
,
grammar=dict(title="The passive: is made, was delivered", ar="نستخدم المبني للمجهول عندما يهمّنا الشيء أو الفعل، لا من فعله: This phone is made in Korea. وصيغته be مع التصريف الثالث للفعل: is / are + made في الحاضر، و was / were + made في الماضي. وإذا أردنا ذكر الفاعل نستخدم by.",
rows=[("Present", "is / are + past participle", "Dates are grown in Al-Ahsa."), ("Past", "was / were + past participle", "My order was delivered today."),
      ("Negative", "isn't / wasn't + past participle", "The tax isn't included."), ("Who did it", "… by + person", "It was designed by a Saudi artist.")],
practice="""
This watch ___ made in Switzerland. | is
My package ___ delivered this morning. | was
These bags ___ sold online only. | are
The new mall was opened ___ the mayor. | by
Coffee ___ (grow) in Jazan. | is grown
"""),
say="""
I'm saving up for a new laptop, so I'm on a budget this month. | -
This jacket was a real bargain. It was half price. | -
I'd like to return this kettle. It's faulty. | -
Can I get a refund, or only an exchange? | -
These dates are produced in Al-Qassim and sold all over the world. | -
Always compare prices before you buy. | -
""",
dialog="""
A | Hello. I bought these headphones last week, but they don't work. | -
B | I'm sorry about that. Do you have proof of purchase? | -
A | Yes, here's the receipt. Can I get a refund? | -
B | Let me check. They're under guarantee, so you can have a refund or a new pair. | -
A | A refund, please. I'll buy a different brand. | -
B | No problem. The money will be returned to your card in three days. | -
""",
talk=[("Are you good at saving money?", "-", "Yes / No. I usually ___."),
      ("What's the best bargain you've ever bought?", "-", "The best bargain was ___. It was ___."),
      ("Do you prefer online shopping or going to shops?", "-", "I prefer ___ because ___."),
      ("What is your country famous for producing?", "-", "___ is / are produced in ___.")],
challenge=("Talk for 60 seconds about money in your life: how you spend and save, a good or bad thing you bought, and your advice about money.", "-"),
speaking=dict(
    part1=["Do you like shopping? Why or why not?", "Do you prefer to pay by card or in cash?",
           "Is it easy to save money where you live?", "What was the last thing you bought?"],
    part2=dict(topic="Describe something you bought that you were happy with.",
               points=["what it was", "where and when you bought it", "how much it cost", "and explain why you were happy with it"]),
    part3=["Why do some people spend more money than they have?", "Should children learn about money at school?",
           "How has online shopping changed the way people shop?"])),

# ─────────────────────────────────────────────── 6
dict(id="travelproblems", icon="🧳", title="Travel problems", ar="مشكلات السفر",
goals=[("I can explain a problem when I travel and ask for help.", "أستطيع أن أشرح مشكلة أثناء السفر وأطلب المساعدة."),
       ("I can say what is too much or not enough.", "أستطيع أن أقول ما هو أكثر من اللازم أو غير كافٍ."),
       ("I can compare things with as … as.", "أستطيع أن أقارن الأشياء باستخدام as … as.")],
words="""
⏰ | miss | يفوّته | Hurry, or we'll miss the flight.
🔁 | connecting flight | رحلة ربط | I have a connecting flight in Dubai.
⌛ | layover | توقّف (ترانزيت) | We have a four-hour layover.
⏳ | departure board | لوحة المغادرة | Check the departure board.
❌ | cancelled | ملغى | Our train was cancelled.
🛑 | overbooked | محجوز أكثر من طاقته | The flight was overbooked.
🧳 | lost luggage | الأمتعة المفقودة | I went to the lost luggage desk.
🧳 | baggage allowance | الوزن المسموح للأمتعة | The baggage allowance is 23 kilos.
⚖️ | excess baggage | أمتعة زائدة | You have to pay for excess baggage.
💰 | extra charge | رسوم إضافية | There's an extra charge for heavy bags.
🎫 | upgrade | ترقية (الدرجة) | They gave us a free upgrade.
🪪 | ID | بطاقة الهوية | Show your ID at the gate.
🛂 | expire | تنتهي صلاحيته | My passport is going to expire next month.
📄 | visa on arrival | تأشيرة عند الوصول | You can get a visa on arrival.
🧾 | travel insurance | تأمين السفر | Always buy travel insurance.
🧭 | lose your way | يضل الطريق | It's easy to lose your way in the souq.
🗺️ | directions | الاتجاهات | Can you give me directions?
📍 | sat nav | جهاز الملاحة | The sat nav sent us the wrong way.
📶 | no signal | لا توجد تغطية | There's no signal in the mountains.
🔋 | power bank | شاحن متنقل | Take a power bank.
🔌 | adapter | محوّل كهرباء | I forgot my adapter.
🚖 | rip off | استغلال، سعر مبالغ فيه | That taxi was a rip off.
🧾 | overcharge | يحاسب بأكثر من السعر | The driver tried to overcharge us.
🛏️ | double-booked | محجوز مرتين | Our room was double-booked.
🧹 | filthy | قذر جدًا | The bathroom was filthy.
🔊 | next to the lift | بجانب المصعد | The room was next to the lift.
🥶 | broken air conditioning | مكيّف معطّل | The broken air conditioning was the worst thing.
🐜 | cockroach | صرصور | There was a cockroach in the bathroom.
🧑‍💼 | front desk | مكتب الاستقبال | Call the front desk.
🙋 | demand | يطالب | We decided to demand a new room.
🧾 | compensation | تعويض | The airline offered compensation.
🏨 | meal voucher | قسيمة وجبة | They gave us a meal voucher.
🚌 | coach station | محطة الحافلات | The coach station is in the city centre.
🛳️ | ferry | عبّارة | We took the ferry to the island.
🌊 | seasick | مصاب بدوار البحر | I get seasick on boats.
✈️ | airsick | مصاب بدوار الجو | My son gets airsick.
🚗 | carsick | مصاب بدوار السيارة | I feel carsick in the back seat.
😵 | exhausted | منهك | We were exhausted after the journey.
😤 | frustrated | محبط | I was so frustrated with the delay.
😌 | relieved | مرتاح (بعد قلق) | I was relieved when I found my bag.
🫠 | stressed out | متوتر جدًا | Travelling with children makes me stressed out.
🧑‍🤝‍🧑 | crowds | حشود | There were huge crowds at the airport.
🏜️ | remote | ناءٍ | The village is very remote.
🗣️ | language barrier | حاجز اللغة | The language barrier was a problem.
🔤 | translate | يترجم | Can you translate this for me?
📱 | translation app | تطبيق ترجمة | I used a translation app.
💳 | declined | مرفوضة (البطاقة) | My card was declined.
🏦 | exchange rate | سعر الصرف | What's the exchange rate today?
🧑‍✈️ | boarding | الصعود إلى الطائرة | Boarding starts at nine.
🚪 | gate change | تغيير البوابة | There's a gate change.
🏃 | rush | يستعجل | We had to rush to the gate.
🕰️ | in plenty of time | في وقت كافٍ | Leave in plenty of time.
⏱️ | at the last minute | في آخر لحظة | We booked at the last minute.
🔑 | leave behind | ينسى (شيئًا في مكان) | Don't leave behind your charger!
🧥 | pack light | يحزم أمتعة خفيفة | I always pack light.
🧾 | itinerary | برنامج الرحلة | Here's our itinerary.
📸 | tourist trap | فخ سياحي | That restaurant is a tourist trap.
🧭 | off the beaten track | بعيد عن الأماكن السياحية | We like places off the beaten track.
⚠️ | pickpocket | نشّال | A pickpocket took my wallet.
🎒 | keep an eye on | ينتبه إلى | Keep an eye on your bag.
🚨 | embassy | سفارة | We went to the embassy for help.
🏥 | first aid kit | حقيبة إسعافات أولية | Always take a first aid kit.
🌡️ | too hot | حار جدًا (أكثر من اللازم) | It was too hot to walk.
🧥 | warm enough | دافئ بما يكفي | My coat wasn't warm enough.
⏳ | enough time | وقت كافٍ | We didn't have enough time.
👌 | as good as | جيد مثل | The hotel wasn't as good as the photos.
🔁 | the same as | مثل، نفس | The room wasn't the same as the website.
💸 | too expensive | غالٍ جدًا | The taxi was too expensive.
📏 | big enough | كبير بما يكفي | The room wasn't big enough for four people.
😅 | it could be worse | كان من الممكن أن يكون أسوأ | It could be worse. At least we're safe.
🙏 | look on the bright side | ينظر إلى الجانب المشرق | Look on the bright side. We got a free upgrade!
🗒️ | sort out | يحل، يرتّب | Don't worry, we'll sort out the problem.
""",
partners="""
miss a flight | تفوته رحلة
the flight is delayed | الرحلة متأخرة
lose your luggage | تضيع أمتعتك
get lost | يضيع
make a complaint | يقدّم شكوى
at the last minute | في آخر لحظة
keep an eye on | ينتبه إلى
sort out the problem | يحل المشكلة
"""
,
grammar=dict(title="too, enough, as … as", ar="too قبل الصفة تعني «أكثر من اللازم»: too hot. و enough بعد الصفة تعني «بما يكفي»: big enough، وقبل الاسم: enough time. و as + صفة + as للمساواة: as good as، وفي النفي للفرق: not as good as.",
rows=[("Too much", "too + adjective", "It's too expensive."), ("Enough", "adjective + enough · enough + noun", "It isn't big enough. We don't have enough time."),
      ("Same", "as + adjective + as", "The train is as fast as the plane."), ("Different", "not as + adjective + as", "The hotel wasn't as nice as the photos.")],
practice="""
The room was ___ small for four people. | too
We didn't have ___ time to see everything. | enough
The bed wasn't comfortable ___. | enough
The hotel wasn't as clean ___ the photos. | as
It was ___ hot to walk in the afternoon. | too
"""),
say="""
Our flight was delayed, so we missed our connecting flight. | -
Excuse me, my luggage didn't arrive. Where's the lost luggage desk? | -
The room wasn't as nice as the photos, and it was too noisy. | -
We didn't have enough time to see everything. | -
I'd like to make a complaint. The air conditioning is broken. | -
Look on the bright side: it could be worse! | -
""",
dialog="""
A | Good evening. I'm afraid there's a problem with our room. | -
B | I'm sorry to hear that. What's wrong? | -
A | The air conditioning is broken, and the room is too hot to sleep in. | -
B | I do apologise. Let me see. We have a bigger room on the fifth floor. | -
A | Is it quiet enough? Our last room was next to the lift. | -
B | Yes, it's at the end of the corridor. And breakfast is free tomorrow, as compensation. | -
""",
talk=[("What's the worst travel problem you've had?", "-", "Once, ___. It was ___."),
      ("What do you always pack?", "-", "I always take ___ because ___."),
      ("Describe a hotel or place that wasn't as good as you expected.", "-", "It wasn't as ___ as ___. It was too ___."),
      ("How do you deal with travel stress?", "-", "I try to ___.")],
challenge=("Tell a story for 60 seconds about a trip that went wrong: what the problems were, how you felt and how you sorted them out.", "-"),
speaking=dict(
    part1=["Do you enjoy travelling? Why?", "How do you usually travel long distances?",
           "Have you ever had a problem on a trip?", "Do you plan your trips carefully?"],
    part2=dict(topic="Describe a journey that didn't go as planned.",
               points=["where you were going", "what went wrong", "what you did about it", "and explain how you felt about the journey"]),
    part3=["Why do so many problems happen at airports?", "Is it better to travel alone or in a group?",
           "How has technology made travelling easier?"])),
# ─────────────────────────────────────────────── 7
dict(id="friendship", icon="🤝", title="Friendship", ar="الصداقة",
goals=[("I can describe friends and relationships.", "أستطيع أن أصف الأصدقاء والعلاقات."),
       ("I can give more information about people and things with who, which, that and where.", "أستطيع أن أضيف معلومات عن الناس والأشياء باستخدام who و which و that و where."),
       ("I can talk about what makes a good friend.", "أستطيع أن أتكلم عما يجعل الصديق جيدًا.")],
words="""
🤝 | friendship | صداقة | Our friendship started at school.
👫 | childhood friend | صديق الطفولة | Ali is my childhood friend.
🧑‍🤝‍🧑 | acquaintance | معرفة، شخص تعرفه | He's not a friend, just an acquaintance.
🫂 | close friend | صديق مقرّب | Majed is a close friend.
👋 | old friend | صديق قديم | I met an old friend at the mall.
💬 | keep in touch | يبقى على تواصل | We keep in touch on WhatsApp.
📵 | lose touch | ينقطع التواصل | It's easy to lose touch with old friends.
🔁 | get back in touch | يعيد التواصل | I want to get back in touch with my cousin.
🤝 | get along | يتفاهم | We get along really well.
😤 | fall out | يتخاصم | Did you fall out with your friend?
🕊️ | make up | يتصالح | They had an argument, but they want to make up.
🗯️ | argument | جدال | We had a small argument.
😠 | disagree | يختلف في الرأي | It's OK to disagree.
👍 | agree | يوافق | I agree with you.
🤗 | support | يدعم | Good friends support each other.
👂 | listener | مستمع | She's a good listener.
🔐 | trust | يثق، ثقة | I trust my best friend completely.
🙊 | keep a secret | يحفظ سرًا | Can you keep a secret?
🤥 | lie | يكذب | A good friend doesn't lie.
💔 | let down | يخذل | I don't want to let down my friends.
🙇 | forgive | يسامح | It's hard to forgive some things.
🧭 | rely on | يعتمد على | You can always rely on Majed.
💪 | loyal | وفيّ | He's a loyal friend.
😇 | reliable | يُعتمد عليه | I need a reliable person for this job.
🙃 | jealous | غيور | Don't be jealous of your friends.
🙄 | bossy | متسلّط | My older sister is bossy.
😏 | arrogant | متكبّر | He's clever but arrogant.
🙂 | easy-going | سهل التعامل | My roommate is very easy-going.
🤪 | outgoing | اجتماعي، منفتح | She's outgoing and loves parties.
🤫 | reserved | متحفّظ | He's quiet and reserved.
💭 | thoughtful | مراعٍ لمشاعر الآخرين | It was thoughtful of you to call.
😑 | moody | متقلّب المزاج | He gets moody when he's tired.
🧠 | sensitive | حسّاس | She's very sensitive about her weight.
👂 | understanding | متفهّم | My manager is very understanding.
🧭 | in common | مشترك | We have a lot in common.
🎮 | share interests | يتشارك الاهتمامات | We share interests: football and gaming.
🧑‍🎓 | roommate | زميل السكن | My roommate is from Jordan.
🧑‍💻 | online friend | صديق عبر الإنترنت | I have an online friend in Korea.
🌐 | social life | حياة اجتماعية | I don't have much of a social life.
🎉 | hang out | يقضي وقتًا مع | We hang out at the café on Thursdays.
🗓️ | catch up | يتبادل الأخبار | Let's meet and catch up.
🏠 | invite over | يدعو إلى البيت | I'll invite over some friends.
🎁 | thoughtful gift | هدية تدل على الاهتمام | She gave me a thoughtful gift.
💌 | message | رسالة | I sent him a message.
👀 | have a lot in common | يشتركون في أشياء كثيرة | We have a lot in common.
🫶 | care about | يهتم بـ | Real friends care about you.
🙏 | count on | يعتمد على | You can count on me.
🧑‍🤝‍🧑 | circle of friends | دائرة الأصدقاء | I have a small circle of friends.
⏳ | for ages | منذ زمن طويل | We've been friends for ages.
🫣 | lonely | وحيد | I felt lonely in my first month abroad.
🧍 | alone | بمفرده | I like being alone sometimes.
🧑‍🤝‍🧑 | good company | رفيق ممتع | He's good company.
🥺 | homesick | يحنّ إلى الوطن | I felt homesick at university.
🫱 | reach out | يبادر بالتواصل | Reach out to friends when you need help.
👥 | peer pressure | ضغط الأقران | Teenagers often feel peer pressure.
🤨 | influence | يؤثّر في | Friends can influence your choices.
📣 | gossip | النميمة، القيل والقال | I don't like gossip.
🙈 | spread | ينشر (كلامًا) | Don't spread stories about people.
🧩 | personality clash | تعارض الشخصيات | It was a personality clash.
😊 | value | يقدّر | I value our friendship.
💯 | honesty | الصدق | Honesty is the most important thing.
🤝 | respect each other | يحترم بعضهم بعضًا | Good friends respect each other.
😌 | comfortable | مرتاح | I feel comfortable with her.
🙃 | tense | متوتّر (الجو) | The meeting was tense.
🧑 | the one who | الشخص الذي | He's the one who helped me.
📦 | which | الذي (للأشياء) | This is the book which he gave me.
🔗 | that | الذي (للناس والأشياء) | It's the café that we always go to.
📍 | the place where | المكان الذي | That's the place where we met.
👤 | whose | الذي (للملكية) | She's the friend whose brother is a pilot.
💞 | true friend | صديق حقيقي | A true friend tells you the truth.
🎂 | remember birthdays | يتذكّر أعياد الميلاد | Good friends remember birthdays.
🕰️ | stand by | يقف إلى جانب | My friends stood by me. A good friend will stand by you.
🌱 | grow apart | يتباعدان مع الوقت | We grew apart after university. Friends often grow apart.
""",
partners="""
keep in touch | يبقى على تواصل
lose touch with | ينقطع التواصل مع
fall out with | يتخاصم مع
make up with | يتصالح مع
have a lot in common | يشتركون في أشياء كثيرة
keep a secret | يحفظ سرًا
count on someone | يعتمد على شخص
for ages | منذ زمن طويل
"""
,
grammar=dict(title="Relative clauses: who, which, that, where, whose", ar="نستخدم الجملة الموصولة لنضيف معلومات عن اسم: who للأشخاص، و which للأشياء، و that للاثنين، و where للأماكن، و whose للملكية: She's the friend who helped me. That's the café where we met.",
rows=[("People", "who / that", "He's the friend who always calls."), ("Things", "which / that", "It's a gift which I'll keep forever."),
      ("Places", "where", "That's the park where we played."), ("Possession", "whose", "He's the man whose son is my friend.")],
practice="""
She's the friend ___ helped me move house. | who
This is the café ___ we first met. | where
I lost the watch ___ my father gave me. | which
He's the boy ___ sister is a doctor. | whose
A true friend is someone ___ you can trust. | who
"""),
say="""
Faisal is the friend who I can always count on. | -
We met at the school where my father taught. | -
We have a lot in common, so we get along really well. | -
We lost touch for years, but we're back in touch now. | -
A true friend is someone who tells you the truth. | -
We had an argument, but we made up the next day. | -
""",
dialog="""
A | Who's that in the photo with you? | -
B | That's Yasir, the friend who I told you about. We've been friends for ages. | -
A | Where did you meet? | -
B | At the camp where we spent every summer as children. | -
A | Do you still see him? | -
B | We lost touch for a while, but now we catch up every Thursday. | -
""",
talk=[("Describe your best friend.", "-", "My best friend is someone who ___."),
      ("Where did you meet your closest friends?", "-", "I met them at the ___ where ___."),
      ("What makes a good friend?", "-", "A good friend is someone who ___."),
      ("Have you ever lost touch with a friend?", "-", "Yes. We ___ because ___.")],
challenge=("Talk for 60 seconds about a close friend: who they are, where you met, what you have in common and why the friendship matters.", "-"),
speaking=dict(
    part1=["Do you have a lot of friends?", "How often do you meet your friends?",
           "What do you usually do together?", "Is it easy to make friends where you live?"],
    part2=dict(topic="Describe a friend who is important to you.",
               points=["who this person is", "how and where you met", "what you do together", "and explain why this person is important to you"]),
    part3=["Is it easier to make friends as a child or as an adult?", "Can online friends be as close as real-life friends?",
           "Why do some friendships last for a long time?"])),

# ─────────────────────────────────────────────── 8
dict(id="foodculture", icon="🍽️", title="Food and culture", ar="الطعام والثقافة",
goals=[("I can talk about food traditions in my country.", "أستطيع أن أتكلم عن تقاليد الطعام في بلدي."),
       ("I can talk about past habits with used to.", "أستطيع أن أتكلم عن العادات في الماضي باستخدام used to."),
       ("I can describe a dish and how it is prepared.", "أستطيع أن أصف طبقًا وطريقة تحضيره.")],
words="""
🍽️ | cuisine | المطبخ (أسلوب الطبخ) | Saudi cuisine is rich and varied.
🍲 | traditional dish | طبق تقليدي | Jareesh is a traditional dish from Najd.
🫓 | flatbread | خبز رقيق | We eat flatbread with every meal.
🥙 | street food | طعام الشارع | Street food in Jeddah is delicious.
🍢 | grilled | مشوي | I love grilled chicken.
🥘 | stew | يخنة | My grandmother's stew is the best.
🍚 | rice dish | طبق أرز | Kabsa is a rice dish.
🫕 | slow-cooked | مطهو على نار هادئة | The lamb is slow-cooked for six hours.
🧆 | deep-fried | مقلي في زيت غزير | Falafel is deep-fried.
🌶️ | flavour | نكهة | This dish has a strong flavour.
🧂 | marinate | يتبّل وينقع | Marinate the chicken overnight.
🫙 | pickled | مخلّل | I love pickled vegetables.
🍯 | sweet tooth | حب الحلويات | I have a sweet tooth.
🥧 | pastry | معجنات | Sambousek is a type of pastry.
🍮 | pudding | حلوى | We had rice pudding after dinner.
🍪 | biscuits | بسكويت | Dates-filled biscuits are called maamoul.
🫖 | herbal tea | شاي أعشاب | I drink herbal tea at night.
☕ | coffee culture | ثقافة القهوة | Coffee culture is growing fast in Riyadh.
🥛 | laban | لبن | We drink laban with lunch.
🌴 | date palm | نخلة التمر | Our farm has two hundred date palms. The date palm is a symbol of Saudi Arabia.
🧺 | harvest | حصاد | The date harvest is in summer.
👨‍🌾 | farm | مزرعة | My uncle has a farm in Al-Qassim.
🐪 | camel milk | حليب الإبل | Have you tried camel milk?
🍖 | mutton | لحم الخروف | We cook mutton for big occasions.
🧑‍🍳 | home cooking | الطبخ المنزلي | Nothing beats home cooking.
👩‍🍳 | from scratch | من الصفر (بدون مكوّنات جاهزة) | My mother cooks everything from scratch.
📖 | family recipe | وصفة عائلية | This is an old family recipe.
🧓 | pass down | ينقل (من جيل لجيل) | Recipes are passed down from mother to daughter. Families pass down recipes.
🍽️ | share a meal | يتشارك وجبة | We share a meal every Friday.
🪑 | sit on the floor | يجلس على الأرض | We sit on the floor to eat.
✋ | eat with your hands | يأكل بيده | It's normal to eat with your hands here.
🫱 | right hand | اليد اليمنى | Always eat with your right hand.
🍽️ | table manners | آداب الطعام | Table manners are different in every country.
🙏 | welcoming | مُرحِّب | People here are very welcoming.
🫗 | serve guests | يقدّم للضيوف | We always serve guests coffee first.
🧑‍🤝‍🧑 | communal | جماعي | We eat from a communal plate.
🍛 | second helping | حصة ثانية | Would you like a second helping?
🍲 | food waste | هدر الطعام | Food waste is a big problem.
🥗 | vegan | نباتي صرف | Is this dish vegan?
🍖 | halal | حلال | All the meat is halal.
🥩 | pork | لحم الخنزير | We don't eat pork.
🌍 | fusion food | طعام يمزج مطابخ مختلفة | Fusion food mixes two cuisines.
🍣 | sushi | سوشي | I tried sushi for the first time in Tokyo.
🍝 | pasta | معكرونة | My kids love pasta.
🌮 | taco | تاكو | I had a taco at a Mexican restaurant.
🍜 | noodles | نودلز | I eat noodles when I'm in a hurry.
🧑‍🍳 | head chef | رئيس الطهاة | The head chef came out to say hello.
🍽️ | food critic | ناقد طعام | The food critic loved the restaurant.
⭐ | rating | تقييم | The restaurant has a high rating.
📸 | foodie | مولع بالطعام | My sister is a real foodie.
🥡 | food delivery app | تطبيق توصيل الطعام | I use a food delivery app every week.
🍔 | fast food | الوجبات السريعة | Fast food is cheap but unhealthy.
🧑‍🌾 | organic | عضوي | Organic vegetables are more expensive.
🏷️ | local produce | منتجات محلية | Buy local produce at the market.
🛒 | fresh market | سوق الخضار | We go to the fresh market on Saturday.
🌶️ | not spicy at all | ليس حارًا أبدًا | This curry is not spicy at all.
🔥 | hot and spicy | حار جدًا | I can't eat hot and spicy food.
😋 | mouth-watering | يسيل له اللعاب | The smell was mouth-watering.
🤢 | disgusting | مقرف | It tasted disgusting.
🥴 | bland | بلا طعم | The soup was bland.
😌 | filling | مُشبع | Kabsa is very filling.
🌙 | would often | كان كثيرًا ما | My grandmother would often tell stories.
🚫 | didn't use to | لم يكن معتادًا | I didn't use to like coffee.
❓ | did you use to | هل كنت معتادًا | Did you use to cook with your mother?
🧓 | in the old days | في الأيام الخوالي | In the old days, people ate dates and laban.
⏳ | these days | هذه الأيام | These days, people eat out a lot.
🔁 | habit | عادة | Eating late is a bad habit.
🍽️ | mealtime | وقت الوجبة | Mealtime is family time.
🕰️ | no longer | لم يعد | We no longer cook every day.
🌍 | cultural | ثقافي | Food is an important cultural tradition.
🤲 | generosity | كرم | Saudi generosity is famous.
🍽️ | banquet | مأدبة | There was a banquet for the guests.
🫕 | clay pot | قِدر فخاري | The stew is cooked in a clay pot.
""",
partners="""
a traditional dish | طبق تقليدي
cook from scratch | يطبخ من الصفر
a family recipe | وصفة عائلية
share a meal | يتشارك وجبة
have a sweet tooth | يحب الحلويات
table manners | آداب الطعام
in the old days | في الأيام الخوالي
these days | هذه الأيام
"""
,
grammar=dict(title="used to: past habits", ar="نستخدم used to مع الفعل لعادة أو حالة في الماضي انتهت الآن: We used to eat with our hands. وفي النفي didn't use to، وفي السؤال Did you use to…? بدون d بعد use. وللمقارنة بالحاضر نقول these days أو no longer.",
rows=[("Past habit", "used to + verb", "My grandmother used to make bread."), ("Negative", "didn't use to + verb", "I didn't use to like spicy food."),
      ("Question", "Did you use to…?", "Did you use to cook as a child?"), ("Now", "these days · no longer", "We no longer eat on the floor.")],
practice="""
My grandfather ___ to grow his own vegetables. | used
I didn't ___ to like coffee, but now I love it. | use
___ you use to eat dates every day? | Did
People ___ eat out much in the old days. | didn't use to
These days, we ___ (order) food online a lot. | order
"""),
say="""
In the old days, people used to eat dates and laban for dinner. | -
My grandmother used to cook everything from scratch. | -
I didn't use to like spicy food, but these days I love it. | -
Kabsa is a rice dish which is cooked with lamb or chicken. | -
In my culture, we always offer guests coffee and dates. | -
I've got a real sweet tooth. I can't say no to dessert. | -
""",
dialog="""
A | What's this dish? It smells mouth-watering. | -
B | It's jareesh. It's made from wheat and slow-cooked with chicken. | -
A | Is it a family recipe? | -
B | Yes. My grandmother used to make it every Friday, and now my mother does. | -
A | Did you use to help in the kitchen? | -
B | Not really. I used to eat, not cook! But these days I'm learning. | -
""",
talk=[("Describe a traditional dish from your country.", "-", "___ is made with ___. It's usually eaten ___."),
      ("What did you use to eat as a child?", "-", "I used to eat ___ but I didn't use to eat ___."),
      ("How have eating habits changed in your country?", "-", "People used to ___. These days ___."),
      ("Would you like to try food from other countries?", "-", "I'd like to try ___ because ___.")],
challenge=("Talk for 60 seconds about food in your culture: a traditional dish, how eating habits used to be and how they've changed.", "-"),
speaking=dict(
    part1=["What's your favourite food?", "Do you cook at home?",
           "Did you eat different food when you were a child?", "Do you like trying food from other countries?"],
    part2=dict(topic="Describe a traditional meal from your country.",
               points=["what the meal is", "how it is prepared", "when people usually eat it", "and explain why it is important in your culture"]),
    part3=["Why do people today eat more fast food than in the past?", "Is it important to keep food traditions? Why?",
           "How does food bring people together?"])),

# ─────────────────────────────────────────────── 9
dict(id="volunteering", icon="🙋", title="Volunteering and helping", ar="التطوّع والمساعدة",
goals=[("I can talk about volunteering and helping others.", "أستطيع أن أتكلم عن التطوّع ومساعدة الآخرين."),
       ("I can use verbs with -ing or to correctly.", "أستطيع أن أستخدم الأفعال مع ing أو to بشكل صحيح."),
       ("I can explain why helping others is important.", "أستطيع أن أشرح لماذا مساعدة الآخرين مهمة.")],
words="""
🙋 | volunteering | التطوّع | Volunteering is a great way to help.
🤝 | voluntary | تطوّعي | It's voluntary work, so there's no pay.
🏢 | charity shop | متجر خيري | I buy books at the charity shop.
🏥 | non-profit | غير ربحي | It's a non-profit organisation.
🏛️ | organisation | منظمة | The organisation helps refugees.
🧺 | donation | تبرّع | Thank you for your donation.
💵 | raise money | يجمع تبرعات | We're trying to raise money for the hospital.
🏃 | fundraising | جمع التبرعات | We organised a fundraising run.
📦 | food parcel | سلة غذائية | Each family got a food parcel.
🧓 | care home | دار رعاية المسنين | I visit a care home every week.
🧒 | orphanage | دار أيتام | They donated toys to the orphanage.
🏚️ | homeless | بلا مأوى | We give meals to homeless people.
🧑‍🦽 | disabled | من ذوي الإعاقة | The centre helps disabled children.
🧑‍🦯 | blind | كفيف | He reads to a blind man.
🦻 | deaf | أصمّ | She's learning sign language to talk to deaf children.
🌍 | refugee | لاجئ | The refugee family needed a home.
🏥 | hospital visit | زيارة المستشفى | A hospital visit can make a patient smile.
🧑‍🏫 | tutor | مدرّس خصوصي | I tutor children in maths. I'm a volunteer tutor.
📚 | literacy | محو الأمية | They run a literacy class for adults.
🐾 | animal shelter | مأوى الحيوانات | I help at an animal shelter.
🌳 | community garden | حديقة مجتمعية | We grow vegetables in a community garden.
🦺 | high-vis vest | سترة عاكسة | Wear a high-vis vest on the road.
🧹 | pick up litter | يلتقط النفايات | We pick up litter on the beach.
🏗️ | build | يبني | Volunteers helped to build a school.
🩸 | give blood | يتبرّع بالدم | I give blood twice a year.
🧑‍⚕️ | blood donor | متبرّع بالدم | Become a blood donor.
🫶 | kindness | لطف | A little kindness goes a long way.
🤲 | generously | بكرم | People gave generously.
💗 | compassion | تعاطف | Compassion means caring about others.
🫂 | empathy | التعاطف (فهم مشاعر الآخرين) | Empathy is an important skill.
🧑‍🤝‍🧑 | teamwork | العمل الجماعي | The project needs teamwork.
🗓️ | sign up | يسجّل | I want to sign up as a volunteer.
📝 | register | يسجّل | Register online before Friday.
⏰ | spare time | وقت الفراغ | I volunteer in my spare time.
🎓 | gain experience | يكتسب خبرة | Volunteering helps you gain experience.
💼 | work experience | خبرة عملية | Volunteering gives you work experience.
🧠 | skills | مهارات | You can learn new skills.
🙏 | give back | يردّ الجميل | I want to give back to my community.
🎖️ | worthwhile | يستحق العناء | It's worthwhile work.
😊 | fulfilling | يمنح الرضا | Helping children is fulfilling.
🌟 | role model | قدوة | My father is my role model.
🧑‍🏫 | mentor | مرشد | She is a mentor to young women.
🎯 | good cause | قضية نبيلة | It's for a good cause.
🌐 | awareness | الوعي | The event raised awareness about diabetes.
🧑‍🤝‍🧑 | in need | محتاج | We help families in need.
🍲 | soup kitchen | مطبخ خيري | I work at a soup kitchen in winter.
🏕️ | relief | إغاثة | They sent relief to the flood victims.
🆘 | disaster relief | الإغاثة من الكوارث | They work in disaster relief.
🚑 | Red Crescent | الهلال الأحمر | He volunteers with the Red Crescent.
🧑‍🚒 | rescue team | فريق إنقاذ | The rescue team worked all night.
🌧️ | victim | ضحية | Every victim needed food and shelter.
🏠 | shelter | مأوى | They built a shelter for the families.
🕰️ | commit | يلتزم | Can you commit two hours a week?
✅ | volunteer to | يتطوّع لـ | I volunteered to help in the kitchen. She wants to volunteer to teach English.
🎉 | fancy | يرغب في | Do you fancy helping at the event?
🛑 | avoid | يتجنّب | Avoid wasting food.
🔁 | keep | يستمر في | Keep trying!
💭 | consider | يفكّر في | Consider joining our team!
🤔 | decide | يقرّر | Did you decide to volunteer?
🙏 | aim | يهدف | We aim to help 500 families.
🗣️ | offer to | يعرض أن | He was happy to offer to drive us.
🎯 | intend | ينوي | I intend to volunteer abroad.
🧑‍💼 | manage | يتمكّن من، يدير | Can we manage to raise 10,000 riyals?
😩 | can't stand | لا يطيق | I can't stand seeing food wasted.
👍 | don't mind | لا يمانع | I don't mind working at weekends.
💪 | be good at | بارع في | You need to be good at organising events.
❤️ | be interested in | مهتم بـ | You have to be interested in helping animals.
🤝 | carry on | يواصل | Carry on helping, even when it's hard.
🌍 | make the world a better place | يجعل العالم مكانًا أفضل | Small acts can make the world a better place.
🤲 | selfless | غير أناني | Her work is selfless.
🫶 | thankful | شاكر | The families were very thankful.
🧑‍🤝‍🧑 | society | المجتمع | Volunteers are important for society.
""",
partners="""
raise money for | يجمع تبرعات لـ
sign up as a volunteer | يسجّل متطوّعًا
give back to the community | يردّ الجميل للمجتمع
a good cause | قضية نبيلة
families in need | أسر محتاجة
give blood | يتبرّع بالدم
in my spare time | في وقت فراغي
gain experience | يكتسب خبرة
"""
,
grammar=dict(title="Verb + -ing or verb + to", ar="بعض الأفعال يأتي بعدها الفعل مع ing، مثل enjoy و avoid و keep و don't mind و can't stand و consider. وبعضها يأتي بعده to مع الفعل، مثل decide و hope و promise و plan و manage و want. وبعد حروف الجر نستخدم ing: good at organising، interested in helping.",
rows=[("+ -ing", "enjoy · avoid · keep · don't mind", "I enjoy helping people."), ("+ to", "decide · hope · plan · manage", "We decided to volunteer."),
      ("After a preposition", "good at / interested in + -ing", "I'm interested in teaching."), ("look forward to", "look forward to + -ing", "I look forward to meeting you.")],
practice="""
I enjoy ___ (work) with children. | working
We managed ___ (raise) 5,000 riyals. | to raise
I don't mind ___ (get up) early. | getting up
She decided ___ (join) the Red Crescent. | to join
I'm interested in ___ (help) animals. | helping
"""),
say="""
I volunteer at a food bank in my spare time. | -
I enjoy helping people, and it's very rewarding. | -
We managed to raise 20,000 riyals for the hospital. | -
I'm interested in teaching adults to read. | -
It looks good on your CV, and you gain experience. | -
Small acts of kindness can make the world a better place. | -
""",
dialog="""
A | What do you do at the weekend? | -
B | I volunteer at an animal shelter. I really enjoy working with the dogs. | -
A | That sounds rewarding. How did you start? | -
B | I saw a post online and decided to sign up. | -
A | I'd love to do something like that. Is it hard? | -
B | Not at all. You just need to commit a few hours a week. Come with me on Saturday! | -
""",
talk=[("Have you ever volunteered?", "-", "Yes, I've ___. / No, but I'd like to ___."),
      ("What kind of volunteering would you enjoy?", "-", "I'd enjoy ___ because I'm good at ___."),
      ("Why do people volunteer?", "-", "Some people want to ___. Others enjoy ___."),
      ("Describe a kind thing someone did for you.", "-", "Once, someone ___.")],
challenge=("Talk for 60 seconds about helping others: a time you helped someone or volunteered, what you did and why it mattered.", "-"),
speaking=dict(
    part1=["Have you ever done volunteer work?", "Do people in your country often help their neighbours?",
           "Do you enjoy helping others?", "What kind of charity would you support?"],
    part2=dict(topic="Describe a time when you helped someone.",
               points=["who you helped", "what the problem was", "how you helped", "and explain how you felt afterwards"]),
    part3=["Why do some people volunteer and others don't?", "Should students do volunteer work at school?",
           "Who should help people in need, the government or charities?"])),
# ─────────────────────────────────────────────── 10
dict(id="technology", icon="💻", title="Technology and the internet", ar="التقنية والإنترنت",
goals=[("I can talk about how I use technology and the internet.", "أستطيع أن أتكلم عن طريقة استخدامي للتقنية والإنترنت."),
       ("I can talk about imaginary situations with if + past, would.", "أستطيع أن أتكلم عن مواقف خيالية باستخدام if مع الماضي ثم would."),
       ("I can give advantages and disadvantages.", "أستطيع أن أذكر المزايا والعيوب.")],
words="""
📱 | smartphone | هاتف ذكي | Almost everyone has a smartphone.
📲 | download | يحمّل | Download the app for free.
📤 | upload | يرفع (ملفًا) | Upload your photo here.
🔄 | software update | تحديث البرنامج | Install the software update tonight.
💾 | save | يحفظ | Save the file before you close it.
🗑️ | delete | يحذف | I deleted the message by mistake. Don't delete it!
📂 | folder | مجلد | Put the documents in one folder.
📄 | document | مستند | Send me the document by email.
📎 | attachment | مرفق | Open the attachment.
🔍 | search engine | محرك بحث | Which search engine do you use?
🌐 | browser | متصفّح | My browser is very slow.
🔗 | link | رابط | Click on the link.
🖱️ | click | ينقر | Click here to start.
⌨️ | type | يكتب (على لوحة المفاتيح) | I can type very fast.
🖥️ | screen time | وقت الشاشة | My screen time is six hours a day.
🔋 | charger cable | كابل الشاحن | I forgot my charger cable.
📶 | Wi-Fi | واي فاي | What's the Wi-Fi password?
📡 | connection | اتصال | The connection is very slow.
🛜 | offline | غير متصل | The app works offline.
👤 | account | حساب | Create an account.
🔐 | log in | يسجّل الدخول | Log in with your email.
🚪 | log out | يسجّل الخروج | Always log out on a shared computer.
🔑 | username | اسم المستخدم | Choose a username.
🛡️ | privacy | الخصوصية | Check your privacy settings.
⚙️ | settings | الإعدادات | Go to settings and turn it on.
🕵️ | hacker | مخترق | A hacker stole their data.
🦠 | computer virus | فيروس حاسوب | My laptop has a computer virus.
🧾 | scam | احتيال | That email is a scam.
🎣 | phishing | التصيّد الاحتيالي | Be careful of phishing emails.
💳 | online banking | الخدمات المصرفية عبر الإنترنت | I use online banking every day.
📊 | data | بيانات | They collect a lot of data.
☁️ | the cloud | السحابة | My photos are saved in the cloud.
🤖 | artificial intelligence | الذكاء الاصطناعي | Artificial intelligence is changing the world.
🤖 | robot | روبوت | A robot cleans the floor.
🚗 | self-driving car | سيارة ذاتية القيادة | Would you ride in a self-driving car?
🕶️ | virtual reality | الواقع الافتراضي | We tried virtual reality at the mall.
⌚ | smartwatch | ساعة ذكية | My smartwatch counts my steps.
🎧 | wireless | لاسلكي | I use wireless headphones.
🖨️ | device | جهاز | Which device do you use most?
💻 | gadget | جهاز صغير | This gadget is very useful.
📷 | selfie | صورة ذاتية | Let's take a selfie.
📹 | video call | مكالمة فيديو | I make a video call to my parents every night.
💬 | group chat | محادثة جماعية | Our family has a group chat.
👍 | like | يعجب بـ (منشور) | Please like and share the video.
🔁 | forward | يعيد توجيه (رسالة) | Forward me the email.
🧑‍💻 | caption | تعليق على الصورة | Write a short caption under the photo.
👥 | follower | متابع | Every follower can see your posts.
🌟 | influencer | مؤثّر | She's a famous influencer.
📺 | streaming | البث المباشر عبر الإنترنت | I watch films on a streaming service.
🎮 | gaming | ألعاب الفيديو | Gaming is a big industry.
😵 | addicted | مدمن | He's addicted to his phone.
📵 | digital detox | التخلّص من الإدمان الرقمي | I need a digital detox.
😴 | distraction | مُلهٍ، مصدر تشتّت | Phones are a big distraction.
⏰ | pop-up | نافذة منبثقة | Close the pop-up.
🧠 | attention span | مدى الانتباه | Our attention span is getting shorter.
🧑‍🏫 | online course | دورة عبر الإنترنت | I'm doing an online course.
🏠 | remote work | العمل عن بُعد | Remote work is popular now.
✅ | advantage | ميزة | One advantage is that it's fast.
❌ | disadvantage | عيب | The main disadvantage is the cost.
🆚 | on the one hand | من ناحية | On the one hand, it's useful.
🔄 | on the other hand | من ناحية أخرى | On the other hand, it's expensive.
💡 | invention | اختراع | The phone is an amazing invention.
🧪 | invent | يخترع | Can you invent something new?
🔬 | technology | التقنية | Technology makes life easier.
⚙️ | technical problem | مشكلة تقنية | There's a technical problem.
🔧 | freeze | يتجمّد (الجهاز) | My screen started to freeze.
🔁 | restart | يعيد التشغيل | Try to restart your phone.
📉 | out of date | قديم، غير محدّث | This phone is out of date.
🆕 | up to date | محدّث | Keep your apps up to date.
🧑‍💻 | user-friendly | سهل الاستخدام | The app is very user-friendly.
🧓 | tech-savvy | بارع في التقنية | My grandmother isn't very tech-savvy.
🤷 | if I were you | لو كنت مكانك | If I were you, I'd buy a new laptop.
💭 | would | سوف (في الشرط الخيالي) | I would travel more if I had time.
🌍 | without the internet | بدون الإنترنت | Life would be hard without the internet.
""",
partners="""
download an app | يحمّل تطبيقًا
log in to your account | يسجّل الدخول إلى حسابك
charge your phone | يشحن هاتفك
make a video call | يجري مكالمة فيديو
spend too much screen time | يقضي وقتًا طويلًا أمام الشاشة
keep up to date | يبقى محدّثًا
on the one hand | من ناحية
on the other hand | من ناحية أخرى
"""
,
grammar=dict(title="Second conditional: If I had…, I would…", ar="الشرط الثاني لموقف خيالي أو غير محتمل الآن: If مع الماضي البسيط، ثم would مع الفعل: If I had more time, I would learn to code. ونقول If I were you للنصيحة. لا نستخدم would بعد if.",
rows=[("If + past", "If I had / knew / lived…", "If I lived near work, I'd walk."), ("would + verb", "…I'd / she'd / they'd + verb", "I'd buy a new laptop if I could."),
      ("Advice", "If I were you, I'd…", "If I were you, I'd change your password."), ("Question", "What would you do if…?", "What would you do if you lost your phone?")],
practice="""
If I ___ (have) more money, I'd buy a new phone. | had
What ___ you do without the internet? | would
If I ___ you, I'd turn off notifications. | were
She ___ (learn) to code if she had time. | would learn
If we didn't have phones, we ___ talk more. | would
"""),
say="""
If I didn't have my phone, I'd feel lost. | -
On the one hand, the internet is useful. On the other hand, it's a big distraction. | -
If I were you, I'd change your password today. | -
I spend too much screen time, so I'm trying a digital detox. | -
I make a video call to my family every evening. | -
What would you do if you lost all your data? | -
""",
dialog="""
A | My laptop crashed again, and I lost my report! | -
B | Oh no. Didn't you save it in the cloud? | -
A | No. I didn't know how. | -
B | If I were you, I'd set it up today. Then you'd never lose anything again. | -
A | Can you show me? I'm not very tech-savvy. | -
B | Sure. It's really user-friendly. It'll take five minutes. | -
""",
talk=[("How much time do you spend online every day?", "-", "I spend about ___ online, mostly ___."),
      ("What would you do if there was no internet for a week?", "-", "If there was no internet, I'd ___."),
      ("What are the advantages and disadvantages of smartphones?", "-", "On the one hand, ___. On the other hand, ___."),
      ("What's the most useful invention in your life?", "-", "I think ___ because ___.")],
challenge=("Talk for 60 seconds about technology in your life: what you use, the good and bad sides, and what your life would be like without it.", "-"),
speaking=dict(
    part1=["How often do you use the internet?", "What apps do you use most?",
           "Do you think you spend too much time on your phone?", "Did you use computers at school?"],
    part2=dict(topic="Describe a piece of technology that you find useful.",
               points=["what it is", "when you got it", "how you use it", "and explain why it is useful to you"]),
    part3=["How has technology changed the way people communicate?", "Should children have smartphones? Why?",
           "Will robots do most jobs in the future?"])),

# ─────────────────────────────────────────────── 11
dict(id="future", icon="🔮", title="The future", ar="المستقبل",
goals=[("I can make predictions about the future.", "أستطيع أن أتوقّع المستقبل."),
       ("I can say how sure I am with will, might, may and be likely to.", "أستطيع أن أعبّر عن درجة تأكدي باستخدام will و might و may و be likely to."),
       ("I can talk about how life will change.", "أستطيع أن أتكلم عن كيف ستتغيّر الحياة.")],
words="""
🔮 | prediction | توقّع | My prediction is that cars will fly.
🔭 | predict | يتوقّع | Nobody can predict the future.
📅 | in the future | في المستقبل | In the future, we'll work from home more.
🗓️ | in ten years' time | بعد عشر سنوات | In ten years' time, I'll be a manager.
🕰️ | by 2040 | بحلول عام 2040 | By 2040, most cars will be electric.
🌍 | the next generation | الجيل القادم | The next generation will live longer.
📈 | likely | مرجّح | It's likely to rain tomorrow.
📉 | unlikely | غير مرجّح | It's unlikely that prices will fall.
✅ | certain | متأكد، مؤكّد | I'm certain it will happen.
🤔 | most likely | على الأرجح | Most likely, it will be hot.
🤷 | possibly | ربما | Possibly, but I'm not sure.
💯 | without a doubt | بلا شك | Without a doubt, we'll need more water.
🙅 | no way | مستحيل | No way! Robots won't replace teachers.
🎲 | might | قد | I might move abroad.
❔ | perhaps | ربما | Perhaps it will rain this afternoon.
🔁 | chance | احتمال | There's a good chance we'll win.
🧭 | optimistic | متفائل | I'm optimistic about the future.
😟 | pessimistic | متشائم | My father is pessimistic about prices.
🚀 | space travel | السفر إلى الفضاء | Space travel will become cheaper.
🪐 | Mars | المريخ | People might live on Mars one day.
🛰️ | satellite | قمر صناعي | The satellite sends pictures to Earth.
👽 | alien | كائن فضائي | Do you believe in aliens? Do you think an alien exists?
🧬 | medical research | الأبحاث الطبية | Medical research will cure many diseases.
💉 | cure | يعالج، علاج | Scientists hope to find a cure for cancer.
🧪 | disease | مرض | This disease is very rare now.
🧓 | live longer | يعيش أطول | People will live longer.
🏙️ | smart city | مدينة ذكية | NEOM will be a smart city.
🚁 | flying taxi | تاكسي طائر | Flying taxis may appear soon. Would you take a flying taxi?
🚄 | high-speed train | قطار فائق السرعة | A high-speed train links Makkah and Madinah.
🚇 | underground | تحت الأرض | The new metro line is underground.
🔌 | charging station | محطة شحن | There's a charging station near my house.
🌞 | solar panel | لوح شمسي | Every house will have a solar panel.
💧 | water shortage | نقص المياه | Water shortage is a serious problem.
🌾 | food shortage | نقص الغذاء | Some countries face food shortages. A food shortage can cause high prices.
🧑‍🌾 | vertical farm | مزرعة عمودية | Vertical farms grow food in buildings. A vertical farm uses little water.
🏗️ | develop | يطوّر | The city will develop quickly.
🏗️ | development | تطوير، تنمية | There's a lot of development in Riyadh.
📈 | growth | نمو | The economy shows strong growth.
💼 | job market | سوق العمل | The job market is changing.
🤖 | automation | الأتمتة | Automation will change many jobs.
🔁 | take over | يحلّ محلّ | Machines may take over some jobs.
🆕 | new jobs | وظائف جديدة | Technology will create new jobs.
🎓 | lifelong learning | التعلّم مدى الحياة | Lifelong learning will be important.
👴 | ageing population | شيخوخة السكان | Japan has an ageing population.
🧑‍🤝‍🧑 | population growth | النمو السكاني | Population growth is slowing down.
🌐 | globalisation | العولمة | Globalisation connects the world.
💰 | economy | الاقتصاد | The economy is growing.
💸 | cost of living | تكاليف المعيشة | The cost of living keeps rising.
🏠 | housing | السكن | Housing is getting more expensive.
🌡️ | rising temperatures | ارتفاع درجات الحرارة | Rising temperatures are a big worry.
🌊 | rising sea levels | ارتفاع مستوى البحر | Rising sea levels threaten coastal cities.
🧭 | trend | اتجاه | Online shopping is a big trend.
📊 | statistics | إحصائيات | The statistics show a big change.
📉 | decline | يتراجع | The number of readers continues to decline.
🔎 | expert | خبير | Experts say the climate will get hotter. Ask an expert.
🧠 | picture | يتصوّر | Picture life in 2100.
🌈 | wish | يتمنّى | I wish for a world without war.
🎯 | net zero | صافي انبعاثات صفري | Saudi Arabia aims for net zero by 2060.
📜 | vision | رؤية | Saudi Vision 2030 aims to change the economy.
🏛️ | government plan | خطة حكومية | There's a government plan to build new cities.
✊ | transform | يُحدث تحوّلًا | Technology will transform the world.
⚖️ | equality | المساواة | Equality will improve.
🕊️ | peace | السلام | I hope for peace in the world.
🌍 | worldwide | في أنحاء العالم | The internet is used worldwide.
⏩ | before long | قبل مضي وقت طويل | It will happen before long.
⏳ | sooner or later | عاجلًا أم آجلًا | Sooner or later, oil will run out.
⛽ | run out | ينفد | Oil will run out one day.
🔚 | disappear | يختفي | Some jobs will disappear.
🔄 | personally | شخصيًا | Personally, I think life will be easier.
🤞 | I hope so | أتمنى ذلك | Will it be better? I hope so.
🙅 | I doubt it | أشك في ذلك | Will prices fall? I doubt it.
📌 | likely to | من المرجّح أن | Prices are likely to rise.
🔍 | unlikely to | من غير المرجّح أن | We're unlikely to see flying cars before long.
""",
partners="""
in ten years' time | بعد عشر سنوات
there's a good chance | هناك احتمال كبير
be likely to | من المرجّح أن
run out of | ينفد منه
the cost of living | تكاليف المعيشة
create new jobs | يخلق وظائف جديدة
I doubt it | أشك في ذلك
in the long run | على المدى الطويل
"""
,
grammar=dict(title="Predictions: will, might, may, be likely to", ar="للتوقّع نستخدم will عندما نكون متأكدين، و might أو may عندما لا نكون متأكدين. ونستخدم be likely to للاحتمال الكبير، و be unlikely to للاحتمال الضعيف. وتأتي probably و definitely بعد will وقبل won't: It will probably rain. It probably won't rain.",
rows=[("Sure", "will / won't + verb", "Cars will be electric."), ("Not sure", "might / may + verb", "I might move abroad."),
      ("Probable", "be likely to + verb", "Prices are likely to rise."), ("Adverbs", "will probably · probably won't", "It probably won't snow.")],
practice="""
I'm not sure. I ___ go to the party. | might
Prices are ___ to rise next year. | likely
It will ___ be hot tomorrow. It's summer. | probably
People ___ live on Mars one day. Who knows? | may
Oil will ___ out one day. | run
"""),
say="""
In ten years' time, most cars will probably be electric. | -
I might move abroad, but I'm not sure yet. | -
Robots are likely to replace some jobs, but they'll create new ones too. | -
I'm optimistic about the future. | -
Will prices fall? I doubt it. | -
In the long run, renewable energy will be cheaper. | -
""",
dialog="""
A | What do you think life will be like in 2050? | -
B | I think we'll probably have flying taxis and smart cities. | -
A | Really? I doubt it. They're too expensive. | -
B | Maybe not everywhere, but they're likely to appear in big cities. | -
A | Will people still work in offices? | -
B | Some might, but most people will probably work from home. | -
""",
talk=[("What will your life be like in ten years' time?", "-", "In ten years' time, I'll probably ___."),
      ("Which jobs might disappear in the future?", "-", "___ might disappear because ___."),
      ("Are you optimistic or pessimistic about the future? Why?", "-", "I'm ___ because ___."),
      ("What will your city be like in 2050?", "-", "It's likely to ___.")],
challenge=("Talk for 60 seconds about life in 2050: work, cities, technology and the environment. Say how sure you are about each prediction.", "-"),
speaking=dict(
    part1=["Do you often think about the future?", "Where would you like to live in ten years?",
           "Do you think your city will change a lot?", "Are you an optimistic person?"],
    part2=dict(topic="Describe a change you think will happen in your country in the future.",
               points=["what the change is", "when you think it will happen", "who it will affect", "and explain why you think it will happen"]),
    part3=["How will technology change the way people work?", "Will people be happier in the future than today?",
           "What problems might future generations face?"])),

# ─────────────────────────────────────────────── 12
dict(id="ambitions", icon="🎯", title="Plans and ambitions", ar="الخطط والطموحات",
goals=[("I can talk about my plans, hopes and ambitions.", "أستطيع أن أتكلم عن خططي وآمالي وطموحاتي."),
       ("I can choose the right future form: going to, will, present continuous.", "أستطيع أن أختار صيغة المستقبل المناسبة: going to و will والمضارع المستمر."),
       ("I can explain the steps I need to reach a goal.", "أستطيع أن أشرح الخطوات التي أحتاجها لأصل إلى هدف.")],
words="""
🎯 | ambition | طموح | My ambition is to open a restaurant.
🌟 | ambitious | طموح (صفة) | She's very ambitious.
🧭 | objective | هدف | My main objective is to get a Band 7.
🏁 | target | هدف محدد | I set a target of 30 minutes a day.
🗺️ | set a goal | يضع هدفًا | It's important to set a goal.
✅ | achieve | يحقّق | I want to achieve my dreams.
🏔️ | reach a goal | يصل إلى هدف | It's hard to reach a goal without a plan.
💭 | dream job | وظيفة الأحلام | My dream job is to be a pilot.
🧑‍🎓 | study abroad | يدرس في الخارج | I'm going to study abroad next year.
🎓 | master's degree | درجة الماجستير | She's doing a master's degree.
🎓 | PhD | الدكتوراه | He wants to do a PhD in Canada.
📜 | apply for | يتقدّم لـ | I'm going to apply for a scholarship.
📝 | application form | استمارة التقديم | Fill in the application form.
🏛️ | admission | القبول | I'm waiting for admission to the university.
📨 | offer a place | يمنح مقعدًا | They're going to offer a place to ten students.
❌ | reject | يرفض | They rejected my first application. Don't let them reject you twice!
🧪 | IELTS score | درجة الآيلتس | I need an IELTS score of 6.5.
🏆 | band score | درجة الحزمة | My band score went up from 5.5 to 6.5.
📈 | progress | تقدّم | I'm making good progress.
🪜 | step by step | خطوة بخطوة | Learn step by step.
🧱 | build up | يبني تدريجيًا | Build up your vocabulary every day.
⏳ | closing date | آخر موعد للتقديم | The closing date for applications is in March.
📅 | timeline | جدول زمني | Make a timeline for your goals.
🗂️ | priority | أولوية | My family is my top priority.
🧠 | motivated | متحمّس، لديه دافع | I'm very motivated this year.
🔥 | motivation | الدافع | Where do you get your motivation?
💪 | determined | مصمّم | He's determined to succeed.
🧗 | effort | جهد | It takes a lot of effort.
😓 | give up | يستسلم | Never give up!
🧘 | patience | الصبر | Learning a language needs patience.
🙌 | succeed | ينجح | I'm sure you'll succeed.
🏅 | success | النجاح | Hard work is the key to success.
💔 | failure | الفشل | Failure is part of learning.
🌱 | potential | الإمكانات | You have a lot of potential.
💡 | golden chance | فرصة ذهبية | Don't miss this golden chance.
🚪 | open doors | يفتح الأبواب | English can open doors for you.
💼 | start a business | يبدأ مشروعًا تجاريًا | I want to start a business.
🧑‍💼 | entrepreneur | رائد أعمال | She's a young entrepreneur.
🏪 | small business | مشروع صغير | My family runs a small business.
💰 | investment | استثمار | A good education is an investment.
🏠 | settle down | يستقر | I want to settle down in Riyadh.
💍 | get married | يتزوّج | They plan to get married in June.
👶 | start a family | يكوّن أسرة | We want to start a family.
🏡 | buy a house | يشتري بيتًا | I'm saving to buy a house.
✈️ | see the world | يرى العالم | I want to see the world before I'm thirty.
🧳 | take a gap year | يأخذ سنة فاصلة | I'd like to take a gap year.
🔄 | change career | يغيّر مهنته | At 40, she decided to change career.
🎤 | learn a skill | يتعلّم مهارة | Try to learn a skill every year.
🗣️ | become fluent | يصبح طليقًا | I want to become fluent in English.
📚 | qualify as | يتأهّل كـ | She wants to qualify as a doctor.
🏥 | medical school | كلية الطب | He got into medical school.
🧑‍⚖️ | law school | كلية الحقوق | She's going to law school.
⚙️ | engineering | الهندسة | I want to study engineering.
💻 | software developer | مطوّر برمجيات | I'd like to be a software developer.
🧑‍🏫 | intend to | ينوي | I intend to finish my degree.
🙏 | I'm hoping to | آمل أن | I'm hoping to travel next year.
📆 | I'm planning to | أخطّط لـ | I'm planning to take the IELTS in May.
🤞 | with any luck | إن شاء الله، مع قليل من الحظ | With any luck, I'll pass.
🗓️ | next month | الشهر القادم | I'm starting a new course next month.
⏭️ | in the near future | في المستقبل القريب | I'll move house in the near future.
🔜 | later this year | في وقت لاحق من هذا العام | I'm taking the test later this year.
🏁 | by the end of | بحلول نهاية | By the end of the year, I'll be ready.
🌠 | one day | يومًا ما | One day, I'll visit Japan.
🧭 | long-term | طويل المدى | What are your long-term plans?
⚡ | short-term | قصير المدى | My short-term goal is to pass the test.
🎯 | realistic | واقعي | Set realistic goals.
☁️ | unrealistic | غير واقعي | That plan is unrealistic.
🧠 | make up your mind | يحسم أمره | Please make up your mind!
🤔 | undecided | متردّد | I'm still undecided about my future.
🔀 | alternative | بديل | Do you have an alternative plan?
🅱️ | plan B | خطة بديلة | Always have a plan B.
🙌 | look forward | يتطلّع | I look forward to the future.
🎉 | dream come true | حلم تحقّق | Studying abroad was a dream come true.
""",
partners="""
set a goal | يضع هدفًا
reach your goal | يصل إلى هدفك
apply for a scholarship | يتقدّم لمنحة
make progress | يحرز تقدّمًا
never give up | لا تستسلم أبدًا
start a business | يبدأ مشروعًا تجاريًا
make up your mind | يحسم أمره
a dream come true | حلم تحقّق
"""
,
grammar=dict(title="Future forms: going to, will, present continuous", ar="نستخدم going to للخطة أو النية: I'm going to study abroad. ونستخدم المضارع المستمر للترتيبات المحددة بوقت: I'm taking the test on 5 May. ونستخدم will للقرار في لحظة الكلام وللتوقّع: I'll help you. You'll pass. وللأماني: hope to و plan to و would like to.",
rows=[("Plan / intention", "be going to + verb", "I'm going to apply for a scholarship."), ("Arrangement", "be + -ing + time", "I'm starting a new job on Sunday."),
      ("Decision / prediction", "will + verb", "I'll call them now. You'll be fine."), ("Hopes", "hope to / plan to / would like to", "I'd like to become a pilot.")],
practice="""
I've decided. I'm ___ to study engineering. | going
I ___ (take) the IELTS test next Saturday. It's booked. | am taking
Don't worry, I ___ help you with your application. | will
I'm hoping ___ get a scholarship. | to
I'd ___ to see the world one day. | like
"""),
say="""
My ambition is to study medicine abroad. | -
I'm going to apply for a scholarship next month. | -
I'm taking the IELTS test on the fifth of May. | -
I need a band score of 6.5, so I'm practising every day. | -
With any luck, I'll reach my goal by the end of the year. | -
Never give up. Success takes effort and patience. | -
""",
dialog="""
A | So, what are your plans after university? | -
B | I'm going to apply for a master's degree in the UK. | -
A | That's ambitious! What do you need? | -
B | An IELTS band score of 6.5. I'm taking the test in March. | -
A | And if it doesn't work out? | -
B | I'll try again. I'm determined. But I've got a plan B too: a job in my uncle's company. | -
""",
talk=[("What's your biggest ambition?", "-", "My biggest ambition is to ___."),
      ("What are you going to do next year?", "-", "Next year, I'm going to ___."),
      ("What steps do you need to reach your goal?", "-", "First, I need to ___. Then ___."),
      ("Do you have a plan B?", "-", "Yes. If ___, I'll ___.")],
challenge=("Talk for 60 seconds about your biggest goal: what it is, why it matters, the steps you're going to take, and your plan B.", "-"),
speaking=dict(
    part1=["What are your plans for next year?", "Do you like to plan things carefully?",
           "What did you want to be when you were a child?", "Is it important to have goals? Why?"],
    part2=dict(topic="Describe a goal you would like to achieve in the future.",
               points=["what the goal is", "when you would like to achieve it", "what you need to do to achieve it", "and explain why this goal is important to you"]),
    part3=["Why do some people achieve their goals and others don't?", "Should young people decide their career early?",
           "Is success more about hard work or luck?"])),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | witness | skydiving, kayaking, backpacking | adventure activities
1 | helmet | frightening, embarrassing, thrilling | how an experience makes you feel
1 | shark | journalist, reporter, editor | people who make the news
1 | plot | seat belt, speed camera, red light | road safety
2 | parcel | pollution, smog, exhaust fumes | dirty air
2 | landfill | coin, note, small change | cash
2 | adapter | exhausted, frustrated, relieved | feelings
2 | bargain | solar power, wind power, renewable energy | clean energy
3 | flatbread | loyal, reliable, thoughtful | qualities of a good friend
3 | orphanage | pastry, pudding, biscuits | sweet food
3 | gossip | homeless, refugee, disabled | people volunteers help
3 | mentor | grilled, deep-fried, slow-cooked | ways of cooking
4 | satellite | download, upload, delete | things you do with files
4 | gadget | patience, effort, motivation | what you need to reach a goal
4 | ambition | robot, smartwatch, smartphone | devices
4 | username | might, perhaps, possibly | words for "maybe"
"""
