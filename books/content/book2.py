"""Balbal Book 2 · Everyday English (Stage 2, A1 → A2). Single source for build_level.py.

Same format as book1.py:
Word line:     emoji | english | arabic | example (the example must contain the word)
Partner line:  english | arabic
Say line:      english | arabic
Dialog line:   A or B | english | arabic
Grammar practice: sentence with ___ | answer

Topics follow the platform's Stage 2 General English units (content/general/stage2.ts): health,
work, weather and places, invitations, holidays, repairs and services, school days, sport and
fitness, traditions and neighbours. Grammar moves from A1 to A2: have got, present continuous,
comparatives and superlatives, plans, countable and uncountable nouns, the past simple in full,
could, have to and must, will for offers and promises, and a first look at the present perfect.
"""

BOOK = {
    "n": 2, "level": "A2", "stage": "Stage 2 · A1 → A2", "title": "Everyday English",
    "title_ar": "الإنجليزية اليومية", "arabic": "full", "prev_words": 812,
    "audio_path": "/books/b2",  # audio page on the site; QR codes open <site>/books/b2#<unit>.<n>
    "cover_pics": ["👨‍👩‍👧", "💼", "🌦️", "🏖️", "💌", "🍲", "🎓", "🌙", "🏃", "💊", "🔧", "🏘️"],
    "promise": "Twelve units of everyday English: about 780 new words, the grammar to talk about past, present and future, and a conversation in every unit.",
    "promise_ar": "اثنتا عشرة وحدة من الإنجليزية اليومية: نحو 780 كلمة جديدة، والقواعد التي تحتاجها لتتكلم عن الماضي والحاضر والمستقبل، ومحادثة في كل وحدة.",
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["5+ new words", "2 word partners", "the grammar", "no long stops"],
    "outcomes": [
        ("🗣️", "Describe people, places and what's happening now", "تصف الناس والأماكن وما يحدث الآن"),
        ("📞", "Make plans, accept invitations and sort out problems", "ترتّب مواعيدك وتقبل الدعوات وتحل المشاكل"),
        ("📖", "Tell a story about your past and your experiences", "تحكي قصة عن ماضيك وتجاربك"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="people", icon="👨‍👩‍👧", title="People in my life", ar="الناس في حياتي",
goals=[("I can describe what people look like.", "أستطيع أن أصف شكل الناس."),
       ("I can talk about people's personality.", "أستطيع أن أتكلم عن شخصيات الناس."),
       ("I can talk about my family and relatives.", "أستطيع أن أتكلم عن عائلتي وأقاربي.")],
words="""
👨‍👩‍👦 | relative | قريب (من العائلة) | Every relative comes to our house for Eid.
👦 | son | ابن | Their son is ten years old.
👧 | daughter | ابنة | My daughter loves drawing.
👨 | uncle | عم، خال | My uncle lives in Taif.
👩 | aunt | عمة، خالة | My aunt makes the best kabsa.
🧒 | cousin | ابن العم أو الخال | My cousin Fahad is my best friend.
👴 | grandparents | الجد والجدة | I visit my grandparents every Friday.
👶 | grandson | حفيد | Their grandson is only two.
👧 | granddaughter | حفيدة | She has a new granddaughter.
👬 | twins | توأم | Omar and Ali are twins.
👨‍👩‍👧 | parent | والد أو والدة | Every parent wants the best for their child.
🧑 | teenager | مراهق | My brother is a teenager now.
🧑‍🤝‍🧑 | adult | شخص بالغ | Tickets are 50 riyals for an adult.
👨 | husband | زوج | Her husband is a pilot.
👩 | wife | زوجة | His wife is a teacher.
💑 | engaged | مخطوب | My sister is engaged.
💔 | divorced | مطلّق | His parents are divorced.
🧔 | beard | لحية | My father has a grey beard.
🧔 | moustache | شارب | My uncle has a big moustache.
👱 | blond | أشقر | The baby has blond hair.
🦱 | curly | مجعّد | She has long, curly hair.
💇 | straight | ناعم، مستقيم | He has short, straight hair.
🧑‍🦲 | bald | أصلع | My grandfather is bald.
⚪ | grey | رمادي، أشيب (للشعر) | My grandmother has grey hair.
🧍 | short | قصير | My little brother is short.
🏋️ | strong | قوي | My cousin is very strong.
🪶 | thin | نحيف | He is tall and thin.
⚖️ | overweight | زائد الوزن | The doctor said I'm a bit overweight.
😍 | good-looking | وسيم، حسن المظهر | Her brother is very good-looking.
👀 | look like | يشبه | You look like your mother.
😊 | friendly | ودود | Our new neighbour is very friendly.
😄 | funny | مضحك، ظريف | My uncle is so funny.
🙂 | kind | طيّب | Thank you, you're very kind.
🤲 | caring | حنون، يهتم بالآخرين | My mother is very caring.
😠 | impatient | قليل الصبر | Don't be impatient. The bus is coming.
😳 | shy | خجول | My son is shy with new people.
🗣️ | talkative | كثير الكلام | My sister is very talkative.
🧠 | clever | ذكي | She is a clever student.
🤓 | smart | ذكي | He's smart. He always knows the answer.
😎 | confident | واثق من نفسه | She is confident when she speaks English.
🤗 | generous | كريم | My grandfather is very generous.
😒 | selfish | أناني | Don't be selfish. Share with your brother.
🤝 | honest | صادق، أمين | He is an honest man.
😇 | polite | مؤدّب | The children are very polite.
😤 | rude | قليل الأدب | It's rude to talk on the phone in class.
🎉 | cheerful | مرح | She is always cheerful in the morning.
😐 | serious | جادّ | My boss is very serious.
🧘 | relaxed | هادئ، مسترخٍ | My father is relaxed at the weekend.
😰 | nervous | متوتر | I'm nervous before exams.
🗂️ | organised | منظّم | She is very organised. Her desk is always tidy.
🧩 | personality | شخصية | She has a great personality.
🪞 | appearance | المظهر | Don't judge people by their appearance.
🤝 | get on with | يتفاهم مع | I get on with my sister.
🏠 | look after | يعتني بـ | I look after my little brother.
🧬 | take after | يشبه (في الطبع) | I take after my father. We are both quiet.
👶 | grow up | يكبر، ينشأ | I want my children to grow up near the sea.
🎂 | born | مولود | I was born in 2001.
🧑‍🤝‍🧑 | best friend | أعز صديق | Reem is my best friend.
🫂 | close | مقرّب | We are very close.
👋 | stranger | غريب | Don't open the door to a stranger.
👯 | similar | متشابه | My brother and I are very similar.
🔀 | different | مختلف | My sisters are very different.
🧑 | middle-aged | في منتصف العمر | He is a middle-aged man with glasses.
👵 | elderly | مُسنّ | We help the elderly lady next door.
🤱 | only child | طفل وحيد | I'm an only child. I have no brothers or sisters.
🧓 | in his forties | في الأربعينات من عمره | My uncle is in his forties.
""",
partners="""
have got brown eyes | عنده عيون بنية
look like your father | يشبه أباك
get on well with | يتفاهم جيدًا مع
grow up in a village | يكبر في قرية
look after the children | يعتني بالأطفال
a good sense of humour | حس فكاهة جميل
in her thirties | في الثلاثينات من عمرها
my side of the family | أهلي من جهتي
""",
grammar=dict(title="have got · describing people", ar="نستخدم have got / has got للكلام عن الشكل والعائلة: I've got brown eyes. ونستخدم be مع الصفات: He's tall. ولاحظ الترتيب: الصفة قبل الاسم: long black hair. وفي السؤال: Have you got…? / What does she look like?",
rows=[("I / You / We / They", "have got ('ve got)", "I've got two cousins."), ("He / She / It", "has got ('s got)", "She's got curly hair."),
      ("Negative", "haven't got / hasn't got", "He hasn't got a beard."), ("Question", "What does he look like?", "He's tall and he's got glasses.")],
practice="""
My uncle ___ got a long beard. | has
We ___ got any cousins in Jeddah. | haven't
___ you got any brothers? | Have
What does your sister ___ like? | look
She ___ tall and thin. | is
"""),
say="""
I've got two brothers and a sister. | عندي أخوان وأخت.
My father is tall and he's got a grey beard. | أبي طويل ولديه لحية رمادية.
I look like my mother, but I take after my father. | أشبه أمي في الشكل لكني أشبه أبي في الطبع.
My best friend is funny and very generous. | أعز أصدقائي مضحك وكريم جدًا.
I get on well with all my cousins. | أتفاهم جيدًا مع كل أبناء عمي.
My aunt is in her fifties and she's very kind. | عمتي في الخمسينات من عمرها وهي طيبة جدًا.
""",
dialog="""
A | Who's that in the photo? | من هذا في الصورة؟
B | That's my cousin Fahad. He's my uncle's son. | هذا ابن عمي فهد. هو ابن عمي.
A | He looks like you! | إنه يشبهك!
B | Yes, we've both got curly hair. But he's taller. | نعم، كلانا شعره مجعّد. لكنه أطول.
A | What's he like? | كيف شخصيته؟
B | He's really funny and very generous. Everyone likes him. | مضحك جدًا وكريم. الكل يحبه.
""",
talk=[("What do you look like?", "كيف شكلك؟", "I'm ___ and I've got ___ hair."),
      ("Who do you look like in your family?", "من تشبه في عائلتك؟", "I look like my ___."),
      ("Describe your best friend's personality.", "صف شخصية أعز أصدقائك.", "He's / She's ___ and ___."),
      ("Who do you get on well with?", "مع من تتفاهم جيدًا؟", "I get on well with ___.")],
challenge=("Describe someone in your family for 60 seconds: who they are, what they look like and what they're like.", "صف شخصًا من عائلتك لمدة 60 ثانية: من هو، وكيف شكله، وكيف شخصيته.")),

# ─────────────────────────────────────────────── 2
dict(id="work", icon="💼", title="Work today", ar="العمل اليوم",
goals=[("I can say what I usually do at work and what I'm doing now.", "أستطيع أن أقول ماذا أفعل عادةً في العمل وماذا أفعل الآن."),
       ("I can talk about jobs, hours and pay.", "أستطيع أن أتكلم عن الوظائف والساعات والأجر."),
       ("I can answer simple questions in a job interview.", "أستطيع أن أجيب عن أسئلة بسيطة في مقابلة عمل.")],
words="""
👷 | worker | عامل | He's a hard worker.
🏢 | workplace | مكان العمل | My workplace is near my house.
🧑‍💼 | staff | الموظفون | The staff are very friendly.
🗂️ | department | قسم | She works in the sales department.
📈 | sales | المبيعات | I work in sales.
📣 | marketing | التسويق | He has a job in marketing.
🧾 | accounts | الحسابات | Ask the accounts department about your salary.
👥 | team leader | قائد الفريق | My team leader is very helpful.
📋 | task | مهمة | My first task today is to answer the emails.
📅 | deadline | الموعد النهائي | The deadline is on Thursday.
🗓️ | schedule | جدول | My schedule is very busy this week.
🕘 | shift | وردية | I work the night shift.
⏱️ | overtime | عمل إضافي | I'm doing overtime this week.
🏖️ | day off | يوم إجازة | Friday is my day off.
💵 | wage | أجر | The wage is 25 riyals an hour.
💰 | earn | يكسب | How much does a nurse earn?
🎁 | bonus | مكافأة | We got a bonus at the end of the year.
⬆️ | promotion | ترقية | He got a promotion last month.
📄 | CV | سيرة ذاتية | Send your CV by email.
📝 | apply | يتقدّم (لوظيفة) | I want to apply for this job.
📃 | application | طلب | Fill in the application form.
📰 | advert | إعلان | I saw the job advert online.
🤝 | hire | يوظّف | The bank wants to hire ten new people.
🚪 | quit | يستقيل، يترك | She quit her job last year.
🧑‍🏫 | trainee | متدرّب | I'm a trainee at the bank.
🎓 | training | تدريب | We have training every Monday.
🧑‍🔧 | skill | مهارة | Speaking English is a useful skill.
⭐ | experienced | ذو خبرة | We need an experienced driver.
🆕 | unemployed | عاطل عن العمل | He's unemployed and looking for a job.
🔍 | look for | يبحث عن | I need to look for a new flat.
☎️ | phone call | مكالمة | I have an important phone call at ten.
📧 | reply | يرد | Please reply to my email today.
🖨️ | print | يطبع | Can you print this report?
📑 | report | تقرير | I'm writing a report for my boss.
📊 | project | مشروع | We are working on a new project.
🧮 | count | يعدّ | Please count the boxes before you sign.
📦 | warehouse | مستودع | He works in a warehouse.
🏭 | factory | مصنع | My father works in a factory.
🏗️ | site | موقع (عمل) | The engineers are at the site today.
🦺 | uniform | زي موحّد | Nurses wear a uniform.
🧑‍⚕️ | pharmacist | صيدلي | The pharmacist is explaining the medicine.
🧑‍🍳 | baker | خبّاز | The baker starts work at four in the morning.
💇 | hairdresser | حلّاق، مصفّف شعر | My hairdresser is very good.
🧑‍🌾 | gardener | بستاني | The gardener comes every Saturday.
🛡️ | security guard | حارس أمن | The security guard checks our cards.
🧑‍💻 | IT | تقنية المعلومات | Call IT. My laptop isn't working.
🧑‍🏭 | electrician | كهربائي | The electrician is fixing the lights.
🎨 | artist | فنان | She's an artist. She paints every day.
✍️ | writer | كاتب | My uncle is a writer.
📸 | photographer | مصوّر | The photographer is taking pictures of the wedding.
🧑‍✈️ | flight attendant | مضيف طيران | My sister is a flight attendant.
🧑‍⚖️ | judge | قاضٍ | The judge is very fair.
🏛️ | government | حكومة | He works for the government.
🏢 | private | خاص | I work for a private company.
👔 | formal | رسمي | You need formal clothes for the interview.
😴 | stressful | مُرهِق، مُجهِد | My job is very stressful.
🙂 | rewarding | مُجزٍ | Teaching is hard but rewarding.
🔁 | repetitive | مُكرَّر، رتيب | Factory work can be repetitive.
🤲 | responsible | مسؤول | I'm responsible for the new staff.
💬 | customer service | خدمة العملاء | I work in customer service.
🧗 | career | مسيرة مهنية | She wants a career in medicine.
🕗 | currently | حاليًا | I'm currently working in Dammam.
🚗 | commute | يتنقّل (إلى العمل) | I commute 40 minutes every day.
💻 | work from home | يعمل من البيت | On Tuesdays I work from home.
📞 | on the phone | على الهاتف | Sorry, my manager is on the phone.
☕ | break | استراحة | We have a 30-minute break at one.
""",
partners="""
work the night shift | يعمل الوردية الليلية
apply for a job | يتقدّم لوظيفة
get a promotion | يحصل على ترقية
meet a deadline | ينجز في الموعد النهائي
work from home | يعمل من البيت
take a break | يأخذ استراحة
earn a good salary | يكسب راتبًا جيدًا
on the phone | على الهاتف
"""
,
grammar=dict(title="Present simple or present continuous", ar="نستخدم المضارع البسيط للعادات والأشياء الثابتة: I work in a bank. ونستخدم المضارع المستمر، وصيغته am / is / are + ing، لما يحدث الآن أو هذه الأيام: I'm working from home this week. كلمات تساعدك: usually و every day مع البسيط، و now و at the moment و this week مع المستمر.",
rows=[("Usually", "I work / She works", "I usually start at eight."), ("Now", "I'm working / She's working", "She's talking to a customer now."),
      ("Negative", "isn't / aren't + -ing", "They aren't working today."), ("Question", "What are you doing?", "Are you working this week?")],
practice="""
I usually ___ (start) work at eight. | start
Look! The electrician ___ (fix) the lights now. | is fixing
She ___ (not / work) today. It's her day off. | isn't working
What ___ you doing at the moment? | are
He ___ (earn) 8,000 riyals a month. | earns
"""),
say="""
I work in customer service at a bank. | أعمل في خدمة العملاء في بنك.
I usually start at eight, but this week I'm working the night shift. | عادةً أبدأ الثامنة، لكن هذا الأسبوع أعمل الوردية الليلية.
Sorry, I can't talk now. I'm in a meeting. | آسف، لا أستطيع الكلام الآن. أنا في اجتماع.
I'm looking for a new job with better pay. | أبحث عن وظيفة جديدة براتب أفضل.
The deadline is on Thursday, so we're very busy. | الموعد النهائي يوم الخميس، لذلك نحن مشغولون جدًا.
My job is stressful, but it's rewarding. | وظيفتي مرهقة لكنها مُجزية.
""",
dialog="""
A | So, tell me about your job now. | إذن، حدثني عن عملك الحالي.
B | I'm a team leader in a warehouse. I'm responsible for ten workers. | أنا قائد فريق في مستودع. مسؤول عن عشرة عمال.
A | And why are you applying for this job? | ولماذا تتقدّم لهذه الوظيفة؟
B | I'm looking for more training and a better schedule. | أبحث عن تدريب أكثر وجدول أفضل.
A | Are you working at the moment? | هل تعمل حاليًا؟
B | Yes, but I can start next month. | نعم، لكن يمكنني البدء الشهر القادم.
""",
talk=[("What do you do? Where do you work or study?", "ماذا تعمل؟ أين تعمل أو تدرس؟", "I'm a ___. I work at ___."),
      ("What are you working on this week?", "على ماذا تعمل هذا الأسبوع؟", "This week I'm ___."),
      ("What's good and bad about your job?", "ما الجيد والسيئ في عملك؟", "It's ___, but ___."),
      ("What's your dream job?", "ما وظيفة أحلامك؟", "I want to be a ___ because ___.")],
challenge=("Talk for 60 seconds about your work or study: what you usually do, and what you're doing this week.", "تكلّم لمدة 60 ثانية عن عملك أو دراستك: ماذا تفعل عادةً، وماذا تفعل هذا الأسبوع.")),

# ─────────────────────────────────────────────── 3
dict(id="weather", icon="🌦️", title="Weather and places", ar="الطقس والأماكن",
goals=[("I can talk about the weather in different seasons.", "أستطيع أن أتكلم عن الطقس في الفصول المختلفة."),
       ("I can describe places: cities, nature and the countryside.", "أستطيع أن أصف الأماكن: المدن والطبيعة والريف."),
       ("I can compare two places.", "أستطيع أن أقارن بين مكانين.")],
words="""
🌤️ | weather | الطقس | The weather is lovely today.
📺 | forecast | النشرة الجوية | The forecast says it will rain.
🌡️ | degrees | درجات | It's 45 degrees in Riyadh.
🥵 | humid | رطب | Jeddah is very humid in summer.
🏜️ | dry | جاف | The air is very dry in the desert.
🌫️ | foggy | ضبابي | It's foggy on the mountain road.
🌪️ | dust storm | عاصفة ترابية | There's a dust storm today. Close the windows.
⛈️ | thunder | رعد | I heard thunder last night.
⚡ | lightning | برق | Stay inside when there is lightning.
🌦️ | drizzle | رذاذ المطر | It's only a drizzle. You don't need an umbrella.
💨 | wind | ريح | The wind is very strong today.
😎 | warm | دافئ | It's warm in the evening.
🧊 | freezing | شديد البرودة | It's freezing in the mountains at night.
🌥️ | mild | معتدل | Winter in Jeddah is mild.
🌈 | rainbow | قوس قزح | Look! There's a rainbow.
☀️ | sunshine | أشعة الشمس | We enjoyed the sunshine at the beach.
🌙 | clear | صافٍ | The sky is clear tonight.
🌍 | climate | المناخ | Abha has a cool climate.
🏞️ | nature | الطبيعة | I love being in nature.
🌾 | countryside | الريف | We drove through the countryside.
⛰️ | hill | تل | Our house is on a hill.
🏔️ | valley | وادٍ | There is a green valley near Taif.
🌊 | coast | الساحل | Yanbu is on the coast.
🏝️ | sand | رمل | The children are playing in the sand.
🪨 | rock | صخرة | We sat on a big rock.
🌳 | forest | غابة | There is a small forest near the lake.
🌿 | plant | نبات | Don't forget to water the plant.
🌴 | palm tree | نخلة | There's a tall palm tree in our garden.
🐫 | oasis | واحة | Al-Ahsa is a big oasis.
🏞️ | lake | بحيرة | We swam in the lake.
🌋 | cave | كهف | We visited a cave near the town.
🏙️ | capital | عاصمة | Riyadh is the capital of Saudi Arabia.
🌆 | skyline | أفق المدينة | The city skyline is beautiful at night.
🚦 | traffic | الزحام المروري | The traffic is terrible in the morning.
🏘️ | area | منطقة | It's a quiet area.
🧍‍♂️ | population | عدد السكان | The city has a big population.
🗺️ | region | منطقة، إقليم | Asir is a green region.
🧭 | located | يقع | The hotel is located near the sea.
🌇 | view | منظر | There's a great view from the top.
😍 | lovely | جميل، رائع | What a lovely place!
🌟 | peaceful | هادئ، مسالم | The village is very peaceful.
🔊 | noisy | مزعج، صاخب | Our street is noisy at night.
🧹 | dirty | متّسخ | The beach was dirty.
💧 | wet | مبلّل | My shoes are wet.
🕰️ | ancient | قديم جدًا | AlUla has ancient tombs.
🆚 | compare | يقارن | Let's compare the two cities.
⬆️ | higher | أعلى | Abha is higher than Riyadh.
🥶 | cooler | أبرد قليلًا | It's cooler in the evening.
🔥 | hotter | أشد حرارة | Riyadh is hotter than Abha in summer.
🧳 | than | مِن (للمقارنة) | Jeddah is bigger than Taif.
🏗️ | busier | أكثر ازدحامًا | The city is busier than the village.
🌍 | outside | في الخارج | It's too hot to sit outside.
🏠 | inside | في الداخل | Let's stay inside. It's raining.
⛱️ | shade | ظل | Sit in the shade. The sun is very strong.
🧴 | sun cream | واقي الشمس | Don't forget your sun cream.
🧥 | coat | معطف | Take a coat. It's cold in Abha.
🥾 | boots | أحذية طويلة | Wear your boots in the snow.
🌬️ | blow | يهبّ | The wind can blow the sand into your eyes.
🌧️ | pour | تمطر بغزارة | It's going to pour this afternoon.
🌞 | shine | تشرق | The sun doesn't shine much in London.
🌡️ | heat | الحرارة | I can't stand the heat in August.
❄️ | melt | يذوب | Eat your ice cream before it starts to melt.
🌍 | environment | البيئة | We must protect the environment.
🍃 | fresh air | هواء نقي | Let's go outside for some fresh air.
🗻 | top | قمة، أعلى | We walked to the top of the hill.
""",
partners="""
heavy rain | مطر غزير
strong wind | ريح قوية
clear sky | سماء صافية
on the coast | على الساحل
in the shade | في الظل
a lovely view | منظر جميل
the weather forecast | النشرة الجوية
much hotter than | أشد حرارة بكثير من
"""
,
grammar=dict(title="Comparatives: bigger, hotter, more beautiful", ar="للمقارنة بين شيئين نضيف er للصفة القصيرة ثم than: cold → colder than. إذا انتهت الصفة بحرف علة وساكن نضاعف الساكن: hot → hotter، وإذا انتهت بـ y تصبح ier: busy → busier. ومع الصفة الطويلة نستخدم more: more beautiful. وهناك شاذ: good → better، bad → worse.",
rows=[("Short", "cold → colder", "Abha is colder than Riyadh."), ("Double letter / -y", "hot → hotter · busy → busier", "Jeddah is busier than Yanbu."),
      ("Long", "more + adjective", "The coast is more humid than the desert."), ("Irregular", "good → better · bad → worse", "The weather is better today.")],
practice="""
Riyadh is ___ (hot) than Abha in summer. | hotter
The mountains are ___ (cool) than the coast. | cooler
This city is ___ (beautiful) than I thought. | more beautiful
The traffic is ___ (bad) today than yesterday. | worse
Is Jeddah ___ (busy) than Taif? | busier
"""),
say="""
It's really hot and humid in Jeddah in summer. | الجو حار ورطب جدًا في جدة في الصيف.
The forecast says there will be a heavy shower. | النشرة تقول إنه ستكون هناك زخّة مطر غزيرة.
Abha is much cooler than Riyadh, and it's greener. | أبها أبرد بكثير من الرياض وأكثر خضرة.
I love the countryside. It's more peaceful than the city. | أحب الريف. إنه أهدأ من المدينة.
There's a lovely view from the top of the hill. | هناك منظر جميل من أعلى التل.
Sit in the shade and don't forget your sun cream. | اجلس في الظل ولا تنسَ واقي الشمس.
""",
dialog="""
A | What's the weather like in Abha this week? | كيف الطقس في أبها هذا الأسبوع؟
B | It's lovely. It's about 22 degrees and there are some showers. | رائع. حوالي 22 درجة وهناك بعض الزخّات.
A | That's much cooler than Riyadh! It's 44 here. | هذا أبرد بكثير من الرياض! عندنا 44.
B | Come and visit. The mountains are greener than ever. | تعال وزرنا. الجبال أكثر خضرة من أي وقت.
A | Is it busier than last year? | هل هي أكثر ازدحامًا من السنة الماضية؟
B | A little, but it's still very peaceful. | قليلًا، لكنها ما زالت هادئة جدًا.
""",
talk=[("What's the weather like today?", "كيف الطقس اليوم؟", "It's ___ and ___."),
      ("What's your favourite season? Why?", "ما فصلك المفضل؟ ولماذا؟", "I like ___ because ___."),
      ("Compare your city with another city.", "قارن مدينتك بمدينة أخرى.", "___ is ___er than ___."),
      ("Describe a beautiful place in nature.", "صف مكانًا جميلًا في الطبيعة.", "There's a ___ and a lovely ___.")],
challenge=("Compare two places you know for 60 seconds: the weather, the people, the size and what you can do there.", "قارن بين مكانين تعرفهما لمدة 60 ثانية: الطقس والناس والحجم وما يمكن فعله هناك.")),
# ─────────────────────────────────────────────── 4
dict(id="holidays", icon="🏖️", title="Holidays", ar="الإجازات",
goals=[("I can talk about holiday places and activities.", "أستطيع أن أتكلم عن أماكن الإجازات وأنشطتها."),
       ("I can say which place is the best, the biggest or the cheapest.", "أستطيع أن أقول أي مكان هو الأفضل أو الأكبر أو الأرخص."),
       ("I can book a room and ask about a hotel.", "أستطيع أن أحجز غرفة وأسأل عن فندق.")],
words="""
🏨 | resort | منتجع | We stayed at a resort by the sea.
🏕️ | campsite | مخيّم | The campsite has hot showers.
🏡 | chalet | شاليه | We rented a chalet for the weekend.
🛏️ | accommodation | مكان الإقامة | Accommodation is expensive in summer.
🗝️ | room service | خدمة الغرف | Let's order room service.
🍳 | breakfast included | الفطور مشمول | Is breakfast included?
🌊 | sea view | إطلالة على البحر | I'd like a room with a sea view.
🏊 | swimming pool | مسبح | The hotel has a big swimming pool.
🧖 | spa | منتجع صحي | My mother loves the spa.
🛎️ | facilities | المرافق | The hotel has great facilities.
⭐ | five-star | خمس نجوم | It's a five-star hotel.
🤿 | snorkelling | الغطس السطحي | We went snorkelling in the Red Sea.
🤿 | diving | الغوص | Diving in Umluj is amazing.
🚤 | boat trip | رحلة بالقارب | We took a boat trip to the island.
🏜️ | desert safari | رحلة سفاري في الصحراء | The desert safari was the best part.
🐪 | camel ride | ركوب الجمل | The children loved the camel ride.
🎢 | theme park | مدينة ملاهٍ | Is there a theme park in the city?
🎡 | attraction | معلم سياحي | What's the most popular attraction?
🏛️ | heritage site | موقع تراثي | AlUla is a famous heritage site.
🗿 | statue | تمثال | There's a big statue in the square.
🏰 | castle | قلعة | We visited an old castle.
🕌 | palace | قصر | The king's palace is beautiful.
🧭 | guide | مرشد سياحي | Our guide spoke English and Arabic.
🗺️ | guided tour | جولة مع مرشد | We took a guided tour of the old town.
📸 | take photos | يلتقط الصور | Don't forget to take photos!
🧳 | unpack | يفرّغ الحقيبة | Let's unpack and go to the beach.
🛏️ | hostel | نُزُل رخيص | Students often stay in a hostel.
🛂 | passport control | الجوازات | The queue at passport control was long.
🛃 | customs | الجمارك | You don't need to stop at customs.
💱 | exchange | يصرف (عملة) | Where can I exchange money?
💶 | currency | عملة | What's the currency in Turkey?
🌍 | foreign | أجنبي | I love trying foreign food.
🗣️ | local | محلي | Try the local food.
🧭 | explore | يستكشف | We want to explore the old town on foot.
😌 | relaxing | مريح | It was a very relaxing holiday.
🤩 | exciting | مثير | The boat trip was exciting.
😫 | exhausting | متعب جدًا | The journey was exhausting.
🌅 | sunrise | شروق الشمس | We got up early to see the sunrise.
🏖️ | sunbathe | يأخذ حمام شمس | My sister likes to sunbathe.
🌴 | tropical | استوائي | Bali is a tropical island.
🧊 | cool off | يبرد، ينتعش | We swam in the pool to cool off.
💵 | budget | ميزانية | Our budget is 5,000 riyals.
🏷️ | package holiday | رحلة شاملة | A package holiday is easier.
🎫 | all-inclusive | شامل كل شيء | The hotel is all-inclusive.
🧾 | deposit | عربون | You need to pay a deposit.
📆 | reservation | حجز | I have a reservation for two nights.
✅ | confirm | يؤكّد | Can you confirm my booking, please?
❌ | cancel | يلغي | I need to cancel my reservation.
🛫 | take off | تقلع (الطائرة) | The plane will take off at six.
🛬 | land | تهبط (الطائرة) | We land in Istanbul at nine.
🧳 | check out | يغادر الفندق | We check out at twelve.
🔑 | key card | بطاقة الغرفة | My key card isn't working.
🚐 | shuttle bus | حافلة نقل | There's a free shuttle bus to the airport.
🗺️ | destination | وجهة | What's the most popular destination?
🌐 | overseas | خارج البلاد | We're going overseas this summer.
🛣️ | road trip | رحلة بالسيارة | We went on a road trip to Abha.
🏆 | best | الأفضل | It was the best holiday of my life.
👎 | worst | الأسوأ | That was the worst hotel ever.
🔝 | most | الأكثر | It's the most beautiful beach in the country.
💲 | cheapest | الأرخص | This is the cheapest hotel in the area.
🏔️ | highest | الأعلى | It's the highest mountain in Saudi Arabia.
📏 | longest | الأطول | It's the longest bridge I've seen.
🌍 | in the world | في العالم | It's one of the biggest malls in the world.
🛌 | jet lag | إرهاق السفر | I've got jet lag.
🧴 | toiletries | أدوات العناية الشخصية | Put your toiletries in a small bag.
🧭 | sight | معلم، مكان يستحق المشاهدة | What's the best sight in the city?
""",
partners="""
book a room | يحجز غرفة
a room with a sea view | غرفة بإطلالة على البحر
take a guided tour | يأخذ جولة مع مرشد
go snorkelling | يذهب للغطس السطحي
exchange money | يصرف النقود
check in early | يسجّل الدخول مبكرًا
the best holiday ever | أفضل إجازة على الإطلاق
on a tight budget | بميزانية محدودة
"""
,
grammar=dict(title="Superlatives: the biggest, the most beautiful", ar="لنقول إن شيئًا هو الأكثر من بين مجموعة نستخدم the + est مع الصفة القصيرة: the cheapest. ونتبع قواعد المقارنة نفسها: big → the biggest، busy → the busiest. ومع الصفة الطويلة: the most beautiful. والشاذ: good → the best، bad → the worst.",
rows=[("Short", "the + adjective + est", "It's the cheapest hotel."), ("Double letter / -y", "the biggest · the busiest", "It's the busiest airport."),
      ("Long", "the most + adjective", "It's the most relaxing place."), ("Irregular", "the best · the worst", "It was the best trip ever.")],
practice="""
It's the ___ (high) mountain in the country. | highest
This is the ___ (cheap) room in the hotel. | cheapest
It was the ___ (good) holiday of my life. | best
AlUla is the ___ (beautiful) place I know. | most beautiful
That was the ___ (bad) flight ever! | worst
"""),
say="""
I'd like to book a room with a sea view for three nights. | أريد حجز غرفة بإطلالة على البحر لثلاث ليالٍ.
Is breakfast included in the price? | هل الفطور مشمول في السعر؟
We took a guided tour of the heritage site. | أخذنا جولة مع مرشد في الموقع التراثي.
It was the most relaxing holiday of my life. | كانت أكثر إجازة مريحة في حياتي.
What's the best attraction in the city? | ما أفضل معلم سياحي في المدينة؟
We're on a tight budget, so we want the cheapest hotel. | ميزانيتنا محدودة، لذلك نريد أرخص فندق.
""",
dialog="""
A | Good evening. I have a reservation for two nights. The name is Saeed. | مساء الخير. عندي حجز لليلتين. الاسم سعيد.
B | Welcome, Mr Saeed. Here's your key card. Your room has a sea view. | أهلًا يا أستاذ سعيد. هذه بطاقة غرفتك. غرفتك بإطلالة على البحر.
A | Great! Is breakfast included? | رائع! هل الفطور مشمول؟
B | Yes, from six to ten. And there's a free shuttle bus to the beach. | نعم، من السادسة إلى العاشرة. وهناك حافلة مجانية إلى الشاطئ.
A | What's the best thing to do here? | ما أفضل شيء يمكن فعله هنا؟
B | The boat trip to the island. It's the most popular tour. | رحلة القارب إلى الجزيرة. إنها الجولة الأكثر شعبية.
""",
talk=[("What was the best holiday of your life?", "ما أفضل إجازة في حياتك؟", "The best holiday was in ___."),
      ("Where do you like to stay on holiday?", "أين تحب أن تقيم في الإجازة؟", "I like to stay in a ___ because ___."),
      ("What's the most beautiful place in your country?", "ما أجمل مكان في بلدك؟", "The most beautiful place is ___."),
      ("What do you do on holiday?", "ماذا تفعل في الإجازة؟", "I usually ___ and ___.")],
challenge=("Talk for 60 seconds about your best holiday: where, where you stayed, what you did and why it was the best.", "تكلّم لمدة 60 ثانية عن أفضل إجازة قضيتها: أين، وأين أقمت، وماذا فعلت، ولماذا كانت الأفضل.")),

# ─────────────────────────────────────────────── 5
dict(id="invitations", icon="💌", title="Invitations and plans", ar="الدعوات والمواعيد",
goals=[("I can invite someone and accept or refuse politely.", "أستطيع أن أدعو شخصًا وأقبل أو أعتذر بأدب."),
       ("I can talk about my plans for the next few days.", "أستطيع أن أتكلم عن خططي للأيام القادمة."),
       ("I can make offers and arrange a time and place.", "أستطيع أن أعرض المساعدة وأرتّب وقتًا ومكانًا.")],
words="""
💌 | invitation | دعوة | Thank you for the invitation.
🎊 | gathering | تجمّع | We have a family gathering on Friday.
🍽️ | dinner party | حفلة عشاء | They're having a dinner party tonight.
🥳 | graduation | حفل تخرّج | My brother's graduation is next week.
🎂 | anniversary | ذكرى سنوية | It's my parents' anniversary today.
🍼 | baby shower | حفل استقبال المولود | Are you going to the baby shower?
🏠 | housewarming | حفلة البيت الجديد | We're having a housewarming party.
🤵 | groom | العريس | The groom looked very happy.
👰 | bride | العروس | The bride wore a white dress.
🏛️ | wedding hall | قاعة أفراح | The wedding hall was full.
🙋 | host | مُضيف | Our host was very kind.
🗓️ | free time | وقت فراغ | Do you have any free time on Thursday?
📆 | available | متاح، متفرّغ | Are you available on Saturday evening?
🔜 | arrange | يرتّب | Let's arrange a time to meet.
🗒️ | plans | خطط | Do you have any plans for the weekend?
🔁 | postpone | يؤجّل | Can we postpone the meeting until Monday?
🙏 | accept | يقبل | I'm happy to accept your invitation.
🙅 | refuse | يرفض | It's rude to refuse a cup of coffee.
😔 | I'm afraid | للأسف | I'm afraid I can't come.
🤞 | I'd love to | يسعدني ذلك | I'd love to come!
❓ | How about | ما رأيك في | How about dinner on Friday?
💡 | Why don't we | لماذا لا | Why don't we meet at the mall?
👍 | sounds good | فكرة جيدة | Seven o'clock sounds good.
⏰ | suit | يناسب | Does Thursday suit you?
👌 | fine | مناسب، لا بأس | Friday is fine for me.
📍 | meet up | يلتقي | Let's meet up after work.
🚗 | pick up | يأخذ (بالسيارة) | I can pick up the cake on my way.
🏠 | drop off | يوصل | Please drop off the children at school.
🍰 | bring | يُحضر | Can I bring anything?
🫖 | serve | يقدّم (طعامًا) | We serve Arabic coffee and dates.
🎁 | present | هدية | I bought a present for the baby.
🎈 | decorate | يزيّن | Let's decorate the house with lights.
🎵 | celebration | احتفال | It was a wonderful celebration.
📝 | guest list | قائمة الضيوف | Is my name on the guest list?
✉️ | RSVP | يرجى الرد | Please RSVP by Thursday.
⏳ | in time | في الوقت المناسب | We arrived in time for dinner.
⌛ | on the way | في الطريق | I'm on the way. See you in ten minutes.
🚦 | stuck | عالق | I'm stuck in traffic.
😓 | running late | متأخر | Sorry, I'm running late.
📲 | text | يرسل رسالة | Text me when you arrive.
📞 | call back | يعاود الاتصال | I'm busy. I'll call back in an hour.
🧑‍🤝‍🧑 | join | ينضم | Would you like to join us?
🛋️ | come over | يأتي (إلى البيت) | Come over for coffee tomorrow.
🍽️ | eat out | يأكل خارج البيت | Let's eat out tonight.
🎬 | see a film | يشاهد فيلمًا | Do you want to see a film on Thursday?
🏟️ | concert | حفلة موسيقية | We're going to a concert in Riyadh.
🎭 | show | عرض | The show starts at nine.
🎟️ | festival | مهرجان | There's a food festival this weekend.
🎆 | fireworks | ألعاب نارية | We watched the fireworks at the beach.
😀 | look forward to | يتطلّع إلى | I look forward to seeing you.
😄 | can't wait | لا أطيق الانتظار | I can't wait to see you!
🙌 | offer | يعرض | Thanks for the offer!
🤲 | help out | يساعد | I'll help out in the kitchen.
🧹 | set up | يجهّز | Can you help me set up the tables?
🧼 | tidy up | يرتّب | Let's tidy up after the party.
👋 | say goodbye | يودّع | It's time to say goodbye.
🌙 | stay up late | يسهر | On Thursdays we stay up late.
😴 | early night | نوم مبكر | I need an early night.
🗓️ | next Thursday | الخميس القادم | The party is next Thursday.
📅 | the day after tomorrow | بعد غد | I'm free the day after tomorrow.
⏰ | tonight | الليلة | What are you doing tonight?
🌅 | this evening | هذا المساء | I'm visiting my aunt this evening.
🔮 | probably | غالبًا | I'll probably stay at home.
❓ | definitely | بالتأكيد | I'll definitely be there.
🤷 | not sure | غير متأكد | I'm not sure. I'll ask my wife.
🗣️ | promise | يَعِد | I promise I'll come.
""",
partners="""
have plans for the weekend | عنده خطط لنهاية الأسبوع
come over for coffee | يأتي للقهوة
I'd love to | يسعدني ذلك
I'm afraid I can't | للأسف لا أستطيع
pick you up at eight | آخذك الساعة الثامنة
running late | متأخر
look forward to it | أتطلّع إليه
stay up late | يسهر
"""
,
grammar=dict(title="Plans: present continuous · will for offers", ar="للخطط المرتّبة بوقت ومكان نستخدم المضارع المستمر: I'm meeting Sara on Friday. وللعرض أو القرار في لحظة الكلام نستخدم will: I'll bring the cake. وللدعوة نقول Would you like to…? ونجيب: I'd love to. أو I'm afraid I can't.",
rows=[("Arrangement", "be + -ing + time", "We're having a party on Thursday."), ("Offer / decision", "I'll + verb", "I'll pick you up at eight."),
      ("Invitation", "Would you like to…?", "Would you like to come?"), ("Answer", "I'd love to. / I'm afraid I can't.", "I'm afraid I'm working.")],
practice="""
I ___ (meet) my cousins on Friday. | am meeting
Don't worry, I ___ bring the dates. | will
___ you like to come to dinner? | Would
I'm ___ I can't. I'm working late. | afraid
What ___ you doing tonight? | are
"""),
say="""
Would you like to come over for coffee on Friday? | هل تحب أن تأتي للقهوة يوم الجمعة؟
I'd love to! What time? | يسعدني! في أي وقت؟
I'm afraid I can't. I'm visiting my grandparents. | للأسف لا أستطيع. سأزور جدي وجدتي.
I'll pick you up at eight. Is that OK? | سآخذك الساعة الثامنة. هل هذا مناسب؟
Sorry, I'm running late. I'm stuck in traffic. | آسف، أنا متأخر. أنا عالق في الزحام.
We're having a family gathering the day after tomorrow. | سنقيم تجمّعًا عائليًا بعد غد.
""",
dialog="""
A | Hi Hessa! Are you free on Thursday evening? | مرحبًا حصة! هل أنتِ متفرّغة مساء الخميس؟
B | I think so. Why? | أظن ذلك. لماذا؟
A | We're having a housewarming party. Would you like to come? | سنقيم حفلة للبيت الجديد. هل تحبين أن تأتي؟
B | I'd love to! Can I bring anything? | يسعدني! هل أُحضر شيئًا؟
A | No, thanks. Just bring yourself! | لا، شكرًا. أحضري نفسك فقط!
B | OK, I'll bring some dessert anyway. See you on Thursday! | حسنًا، سأُحضر بعض الحلويات على أي حال. أراكِ يوم الخميس!
""",
talk=[("What are you doing this weekend?", "ماذا ستفعل في نهاية هذا الأسبوع؟", "On Friday I'm ___."),
      ("Invite a friend to something.", "ادعُ صديقًا إلى شيء.", "Would you like to ___ on ___?"),
      ("Say no politely to an invitation.", "اعتذر بأدب عن دعوة.", "I'm afraid I can't. I'm ___."),
      ("Offer to help with a party.", "اعرض المساعدة في حفلة.", "I'll ___.")],
challenge=("Talk for 60 seconds about your plans for next week: who you're meeting, where you're going and what you'll do.", "تكلّم لمدة 60 ثانية عن خططك للأسبوع القادم: من ستقابل، وإلى أين ستذهب، وماذا ستفعل.")),

# ─────────────────────────────────────────────── 6
dict(id="food", icon="🍲", title="Food and cooking", ar="الطعام والطبخ",
goals=[("I can talk about food, ingredients and how much I need.", "أستطيع أن أتكلم عن الطعام والمكوّنات والكمية التي أحتاجها."),
       ("I can follow and give simple cooking instructions.", "أستطيع أن أتبع وأعطي تعليمات طبخ بسيطة."),
       ("I can talk about healthy and unhealthy eating.", "أستطيع أن أتكلم عن الأكل الصحي وغير الصحي.")],
words="""
🧂 | ingredient | مكوّن | What's the main ingredient?
📖 | recipe | وصفة | This is my mother's recipe.
🍚 | flour | طحين | You need two cups of flour.
🧈 | cream | قشطة، كريمة | Add a little cream to the soup.
🧄 | garlic | ثوم | I love garlic in my food.
🌶️ | chilli | فلفل حار | Don't put too much chilli in it.
🌿 | herbs | أعشاب | Add some fresh herbs at the end.
🧂 | spices | بهارات | Kabsa has a lot of spices.
🟡 | cardamom | هيل | We put cardamom in the coffee.
🟤 | cinnamon | قرفة | I like cinnamon in my tea.
🟠 | saffron | زعفران | Saffron is very expensive.
🫒 | olive oil | زيت الزيتون | Use a little olive oil.
🍋 | lime | ليمون أخضر | Squeeze some lime on the fish.
🥬 | lettuce | خس | Wash the lettuce well.
🥦 | broccoli | بروكلي | Children don't always like broccoli.
🍄 | mushroom | فطر | Do you want mushroom soup?
🌽 | corn | ذرة | We ate corn at the beach.
🫛 | peas | بازلاء | Add the peas and carrots.
🍆 | aubergine | باذنجان | I'm cooking aubergine with rice.
🫑 | courgette | كوسة | My mother makes stuffed courgette.
🥩 | steak | شريحة لحم | How do you like your steak?
🍤 | prawns | روبيان | We had prawns for dinner.
🥫 | can | علبة | Open a can of beans.
🫙 | jar | برطمان | There's a jar of honey on the shelf.
📦 | packet | كيس، علبة | Buy a packet of biscuits.
🍪 | biscuit | بسكويت | Would you like a biscuit with your tea?
🧀 | slice | شريحة | Can I have a slice of cake?
🥄 | tablespoon | ملعقة كبيرة | Add a tablespoon of sugar.
🥄 | teaspoon | ملعقة صغيرة | Add a teaspoon of salt.
⚖️ | kilo | كيلو | I need a kilo of tomatoes.
🥛 | litre | لتر | Buy a litre of milk.
🔪 | chop | يقطّع | Chop the onions.
🔥 | fry | يقلي | Fry the chicken for ten minutes.
♨️ | boil | يغلي | Boil the water first.
🔥 | grill | يشوي | Grill the fish on both sides.
🍞 | bake | يخبز | I bake bread every Friday.
🥣 | mix | يخلط | Mix the eggs and the flour.
🧂 | add | يضيف | Add a little salt.
🥄 | stir | يحرّك | Stir the soup slowly.
🔪 | peel | يقشّر | Peel the potatoes.
🧀 | grate | يبشر | Grate some cheese on top.
🍳 | warm up | يسخّن | Warm up the soup for dinner.
🍳 | pan | مقلاة | Put the pan on the stove.
🍲 | pot | قِدر | Cook the rice in a big pot.
🧑‍🍳 | stove | موقد | Don't leave the stove on.
🍽️ | bowl | وعاء | Put the salad in a bowl.
🥣 | dish | طبق | This dish is from Hijaz.
🍛 | main course | الطبق الرئيسي | For the main course, I'd like lamb.
🥗 | starter | مقبّلات | We had soup as a starter.
🌯 | snack | وجبة خفيفة | I eat a snack at four o'clock.
🥤 | soft drink | مشروب غازي | A soft drink has a lot of sugar.
🍟 | fried | مقلي | Fried food isn't healthy.
🥩 | raw | نيء | Don't eat raw chicken.
🍮 | sour | حامض | Lemons are sour.
😝 | bitter | مُرّ | This coffee is bitter.
😋 | tasty | لذيذ | The food was very tasty.
🍳 | homemade | منزلي الصنع | I prefer homemade food.
🥗 | balanced | متوازن | A balanced diet is important.
🍬 | junk food | وجبات سريعة غير صحية | Try not to eat junk food.
🍽️ | portion | حصة، كمية | The portion was too big for me.
🥛 | dairy | منتجات الألبان | Milk, cheese and yoghurt are dairy.
🌾 | gluten-free | خالٍ من الغلوتين | Do you have gluten-free bread?
🐟 | seafood | مأكولات بحرية | Jeddah is famous for seafood.
🍲 | leftovers | بقايا الطعام | We ate the leftovers for lunch.
🧑‍🍳 | taste | يتذوّق | Taste the soup. Is it OK?
🥢 | serving | حصة (طعام) | One serving has 300 calories.
""",
partners="""
a slice of bread | شريحة خبز
a packet of rice | كيس أرز
a kilo of meat | كيلو لحم
add a pinch of salt | أضف رشّة ملح
fry the onions | اقلِ البصل
a balanced diet | نظام غذائي متوازن
cut down on sugar | يقلّل من السكر
homemade food | أكل منزلي
"""
,
grammar=dict(title="Countable and uncountable · how much / how many", ar="الأسماء المعدودة لها جمع: an egg → three eggs. وغير المعدودة ليس لها جمع: rice، milk، bread. نستخدم How many مع المعدود و How much مع غير المعدود. و a few مع المعدود و a little مع غير المعدود. و a lot of مع الاثنين.",
rows=[("Countable", "a few / many / How many…?", "How many eggs do you need?"), ("Uncountable", "a little / much / How much…?", "How much flour do we need?"),
      ("Both", "some / any / a lot of", "There's a lot of rice."), ("Containers", "a packet of / a can of / a slice of", "Buy a packet of rice.")],
practice="""
How ___ eggs do you need? | many
How ___ milk is there? | much
Add a ___ salt. Not too much. | little
I need a ___ tomatoes for the salad. | few
Can I have a ___ of cake? | slice
"""),
say="""
First, chop the onions and fry them in a little oil. | أولًا، قطّع البصل واقلِه في قليل من الزيت.
How much rice do we need for ten people? | كم نحتاج من الأرز لعشرة أشخاص؟
Add a teaspoon of salt and a few spices. | أضف ملعقة صغيرة من الملح وقليلًا من البهارات.
I'm trying to cut down on sugar and junk food. | أحاول أن أقلّل من السكر والوجبات السريعة.
This recipe is from my grandmother. It's very tasty. | هذه الوصفة من جدتي. إنها لذيذة جدًا.
Taste it. Does it need more lime? | تذوّقه. هل يحتاج ليمونًا أكثر؟
""",
dialog="""
A | What are you cooking? It smells great! | ماذا تطبخين؟ رائحته رائعة!
B | Kabsa. It's my mother's recipe. | كبسة. إنها وصفة أمي.
A | What's in it? | ماذا فيها؟
B | Rice, chicken, tomatoes and a lot of spices: cardamom, cinnamon and a little saffron. | أرز ودجاج وطماطم وبهارات كثيرة: هيل وقرفة وقليل من الزعفران.
A | How much rice do you need? | كم تحتاجين من الأرز؟
B | About a kilo for six people. Here, taste it! | حوالي كيلو لستة أشخاص. تفضّل، تذوّقه!
""",
talk=[("What's your favourite dish? What's in it?", "ما طبقك المفضل؟ وما مكوّناته؟", "My favourite dish is ___. It has ___."),
      ("Can you cook? What can you make?", "هل تطبخ؟ ماذا تستطيع أن تطبخ؟", "I can make ___."),
      ("Is your diet healthy?", "هل نظامك الغذائي صحي؟", "I eat a lot of ___, but not much ___."),
      ("Explain how to make tea or coffee.", "اشرح كيف تُعدّ الشاي أو القهوة.", "First, ___. Then ___.")],
challenge=("Explain a recipe you know for 60 seconds: the ingredients, how much you need and the steps.", "اشرح وصفة تعرفها لمدة 60 ثانية: المكوّنات، والكمية التي تحتاجها، والخطوات.")),
# ─────────────────────────────────────────────── 7
dict(id="school", icon="🎓", title="School days", ar="أيام الدراسة",
goals=[("I can talk about my school days in the past.", "أستطيع أن أتكلم عن أيام دراستي في الماضي."),
       ("I can talk about subjects, teachers and rules.", "أستطيع أن أتكلم عن المواد والمعلمين والقوانين."),
       ("I can ask and answer questions about the past.", "أستطيع أن أسأل وأجيب عن أسئلة عن الماضي.")],
words="""
🏫 | primary school | المدرسة الابتدائية | I walked to primary school with my brother.
🏫 | secondary school | المدرسة الثانوية | I finished secondary school in 2015.
🎒 | kindergarten | روضة | My son started kindergarten this year.
🧑‍🏫 | headteacher | مدير المدرسة | The headteacher was very strict.
🧑‍🎓 | pupil | تلميذ | Every pupil gets a free textbook.
🏫 | classroom | فصل دراسي | Our classroom was on the second floor.
🧑‍🔬 | lab | مختبر | We did experiments in the lab.
🛝 | playground | ساحة المدرسة | We played football in the playground.
🍱 | canteen | مقصف | I bought a sandwich from the canteen.
🔔 | bell | جرس | When the bell rang, we ran outside.
🗓️ | timetable | جدول الحصص | Our timetable had seven lessons a day.
📚 | textbook | كتاب مدرسي | Open your textbook at page ten.
📓 | exercise book | دفتر | Write it in your exercise book.
🖍️ | rubber | ممحاة | Can I borrow your rubber?
✏️ | sharpener | مبراة | I need a sharpener for my pencil.
🧮 | calculator | آلة حاسبة | You can't use a calculator in the exam.
🖊️ | marker | قلم سبّورة | The teacher wrote with a red marker.
🧑‍🏫 | whiteboard | سبّورة بيضاء | Copy the words from the whiteboard.
🔬 | physics | الفيزياء | Physics was my hardest subject.
⚗️ | chemistry | الكيمياء | I liked chemistry because of the lab.
🧬 | biology | الأحياء | In biology we learned about the body.
🕌 | Islamic studies | الدراسات الإسلامية | We had Islamic studies every day.
💻 | computer science | علوم الحاسب | My brother studied computer science.
🏃 | PE | التربية البدنية | PE was my favourite lesson.
📖 | literature | الأدب | We read poems in Arabic literature.
✍️ | essay | مقال | I wrote an essay about my city.
📝 | quiz | اختبار قصير | We had a quiz every Sunday.
💯 | mark | درجة | I got a good mark in maths.
🅰️ | grade | تقدير، درجة | What grade did you get?
✅ | pass | ينجح | Did you pass the exam?
❌ | fail | يرسب | Don't worry if you fail the first time.
🔁 | revise | يراجع (للاختبار) | I need to revise for my exam.
📖 | memorise | يحفظ | Try to memorise ten words a day.
📝 | take notes | يدوّن الملاحظات | Take notes during the lecture.
👨‍🏫 | explain | يشرح | Can you explain this word, please?
🙋 | raise your hand | ارفع يدك | Raise your hand before you speak.
🙊 | cheat | يغشّ | Never cheat in an exam.
⏰ | be late for | يتأخر عن | Don't be late for school!
🚌 | school bus | حافلة المدرسة | I took the school bus every morning.
👕 | school uniform | الزي المدرسي | Our school uniform was white.
📜 | certificate | شهادة | I got a certificate for good behaviour.
🏆 | prize | جائزة | She won a prize for her drawing.
📏 | rule | قانون، قاعدة | The first rule is: no phones in class.
😠 | strict | صارم | Our maths teacher was strict but fair.
⚖️ | fair | عادل | The test was fair.
🙋 | punish | يعاقب | The teacher didn't punish us.
😇 | behave | يتصرّف (بأدب) | Please behave in class.
🧑‍🤝‍🧑 | make friends | يكوّن صداقات | It's easy to make friends at school.
😩 | bully | يتنمّر | Nobody should bully other children.
🏖️ | summer holidays | الإجازة الصيفية | The summer holidays were three months long.
🗓️ | term | فصل دراسي | The new term starts in August.
🎉 | graduation day | يوم التخرّج | My parents cried on graduation day.
🧑‍🎓 | scholarship | منحة دراسية | She got a scholarship to study in Canada.
🏛️ | faculty | كلية | He's in the faculty of medicine.
👩‍🏫 | lecturer | محاضر | Our lecturer was from Egypt.
🧑‍💼 | course | دورة، مقرر | I'm doing an English course.
🗂️ | assignment | واجب، تكليف | The assignment is due on Monday.
📅 | attend | يحضر | You must attend every class.
🚫 | absent | غائب | Three students were absent today.
📋 | attendance | الحضور | The teacher checks attendance every morning.
😊 | childhood | الطفولة | I had a happy childhood.
🕰️ | when I was a child | عندما كنت طفلًا | When I was a child, I lived in Hail.
⏳ | ago | منذ | I left school ten years ago.
🔙 | used to | اعتاد أن | I used to walk to school.
📆 | last year | السنة الماضية | I finished my course last year.
🎓 | educated | متعلّم | My grandmother wasn't educated, but she was very wise.
""",
partners="""
pass an exam | ينجح في اختبار
fail a test | يرسب في اختبار
get a good mark | يحصل على درجة جيدة
make friends | يكوّن صداقات
revise for an exam | يراجع لاختبار
a strict teacher | معلم صارم
ten years ago | قبل عشر سنوات
when I was a child | عندما كنت طفلًا
"""
,
grammar=dict(title="Past simple: was / were and regular verbs", ar="في الماضي نستخدم was مع I / he / she / it، و were مع you / we / they. وأغلب الأفعال نضيف لها ed: walk → walked، study → studied. في النفي: didn't + الفعل الأصلي: I didn't like maths. وفي السؤال: Did you…? ولا نضيف ed بعد did.",
rows=[("be", "was / were", "My teacher was strict."), ("Regular verbs", "verb + ed", "I walked to school."),
      ("Negative", "wasn't · didn't + verb", "I didn't like physics."), ("Question", "Was it…? / Did you…?", "Did you pass the exam?")],
practice="""
My first teacher ___ very kind. | was
We ___ (play) football in the playground. | played
I ___ (not / like) chemistry. | didn't like
___ you pass your exams? | Did
The lessons ___ long and boring. | were
"""),
say="""
When I was a child, I walked to primary school. | عندما كنت طفلًا، كنت أمشي إلى المدرسة الابتدائية.
My favourite subject was PE. I loved the playground. | كانت مادتي المفضلة التربية البدنية. أحببت ساحة المدرسة.
Our maths teacher was strict, but she was fair. | كانت معلمة الرياضيات صارمة لكنها عادلة.
I revised all night and I passed the exam. | راجعت طوال الليل ونجحت في الاختبار.
I left school ten years ago, but I remember everything. | تركت المدرسة قبل عشر سنوات لكني أتذكّر كل شيء.
Did you make friends easily at school? | هل كوّنت صداقات بسهولة في المدرسة؟
""",
dialog="""
A | Did you like school when you were a child? | هل أحببت المدرسة عندما كنت طفلًا؟
B | Yes, I did. I loved PE and art. | نعم. أحببت التربية البدنية والفن.
A | What about maths? | وماذا عن الرياضيات؟
B | I didn't like it much. The teacher was very strict. | لم أحبها كثيرًا. كان المعلم صارمًا جدًا.
A | Were you a good student? | هل كنت طالبًا جيدًا؟
B | Not always! But I passed all my exams and I made a lot of friends. | ليس دائمًا! لكني نجحت في كل اختباراتي وكوّنت أصدقاء كثيرين.
""",
talk=[("What was your primary school like?", "كيف كانت مدرستك الابتدائية؟", "It was ___. My class had ___ pupils."),
      ("What was your favourite subject? Why?", "ما مادتك المفضلة؟ ولماذا؟", "My favourite subject was ___ because ___."),
      ("Describe a teacher you remember.", "صف معلمًا تتذكّره.", "He / She was ___ and ___."),
      ("Did you like school? Why or why not?", "هل أحببت المدرسة؟ لماذا؟", "I liked / didn't like it because ___.")],
challenge=("Talk for 60 seconds about your school days: your school, your teachers, your friends and one thing you remember.", "تكلّم لمدة 60 ثانية عن أيام دراستك: مدرستك ومعلميك وأصدقائك وشيء واحد تتذكّره.")),

# ─────────────────────────────────────────────── 8
dict(id="traditions", icon="🌙", title="Traditions and celebrations", ar="العادات والمناسبات",
goals=[("I can talk about traditions and special days.", "أستطيع أن أتكلم عن العادات والأيام المميزة."),
       ("I can tell someone what I did on a special day.", "أستطيع أن أحكي لشخص ماذا فعلت في يوم مميز."),
       ("I can ask questions about the past.", "أستطيع أن أطرح أسئلة عن الماضي.")],
words="""
🏮 | tradition | عادة، تقليد | It's a tradition to visit family on Eid.
🏺 | traditional | تقليدي | We wore traditional clothes.
🌍 | culture | ثقافة | I'm interested in Saudi culture.
🎊 | occasion | مناسبة | Eid is a special occasion.
🇸🇦 | National Day | اليوم الوطني | We celebrate National Day on 23 September.
🏳️ | Founding Day | يوم التأسيس | Founding Day is in February.
🌙 | crescent | هلال | People look for the crescent at the end of Ramadan.
🌅 | iftar | الإفطار (في رمضان) | We have iftar with my grandparents.
🌌 | suhoor | السحور | We wake up for suhoor at three.
🕌 | Eid prayer | صلاة العيد | We went to the Eid prayer early.
🧕 | dress up | يتزيّن، يلبس أحسن الثياب | We always dress up for Eid.
💵 | eidiya | العيدية | The children got their eidiya.
🍬 | sweets | حلويات | Grandma gave us sweets.
☕ | Arabic coffee | القهوة العربية | We serve Arabic coffee to guests.
☕ | dallah | دلّة | My father holds the dallah and serves the coffee.
🌹 | incense | البخور | The house smells of incense.
🧴 | perfume | عطر | He wore his best perfume.
🎶 | folk dance | رقصة شعبية | Men performed the ardah, a folk dance.
🥁 | drum | طبل | He played the drum at the wedding.
🎨 | henna | الحناء | My sisters put henna on their hands.
🧵 | embroidery | تطريز | Her dress has beautiful embroidery.
🐪 | camel race | سباق الهجن | We watched a camel race in Taif.
🦅 | falcon | صقر | My uncle has a falcon.
🏺 | pottery | الفخار | We bought pottery at the market.
⛺ | tent | خيمة | We sat in a big tent in the desert.
🔥 | campfire | نار المخيّم | We sat around the campfire.
🪔 | lantern | فانوس | We hung a lantern by the door.
🎆 | lights | الإضاءة، الأنوار | The city lights were amazing.
🎇 | parade | استعراض | There was a parade on National Day.
🧑‍🤝‍🧑 | crowd | حشد | There was a big crowd in the square.
👨‍👩‍👧‍👦 | the whole family | العائلة كلها | The whole family was there.
🗣️ | greet | يحيّي، يسلّم | We greet our neighbours on Eid.
🤝 | shake hands | يصافح | In Saudi Arabia men often shake hands.
😘 | kiss | يقبّل | We kiss our grandfather's head.
🎁 | exchange gifts | يتبادل الهدايا | We exchange gifts on Eid.
🙏 | blessing | بركة، نعمة | Family is a blessing.
💬 | Eid Mubarak | عيد مبارك | Eid Mubarak to you and your family!
🍽️ | feast | وليمة | We had a big feast at lunch.
🐑 | sacrifice | يضحّي، أضحية | We share the meat from the sacrifice.
🤲 | charity | صدقة، أعمال خيرية | We give money to charity in Ramadan.
🍲 | share | يتقاسم، يشارك | We share food with our neighbours.
🧑‍🍳 | prepare | يحضّر | My mother likes to prepare food for the guests.
🏡 | gather | يجتمع | We gather at my grandmother's house.
💭 | memory | ذكرى | Eid in the village is my favourite memory.
🎞️ | childhood memory | ذكرى من الطفولة | My best childhood memory is Eid in the village.
⭐ | special | خاص، مميز | It was a special day.
🗓️ | yearly | سنوي | It's a yearly festival.
👴 | generation | جيل | We keep the traditions from generation to generation.
🧓 | ancestors | الأجداد | Our ancestors lived in the desert.
🏺 | old-fashioned | قديم الطراز | My grandfather has old-fashioned ideas.
🆕 | modern-day | عصري | Modern-day weddings are very expensive.
🗣️ | custom | عُرف، عادة | It's a custom to take off your shoes.
😊 | proud | فخور | I'm proud of my country.
💝 | grateful | ممتن | I'm grateful for my family.
🎶 | song | أغنية | We sang the national song.
🥇 | took part | شارك | I took part in the National Day show.
🎟️ | event | فعالية | The biggest event is in December.
🎉 | festive | احتفالي | The city has a festive feeling at Eid.
🎉 | fun fair | مدينة ألعاب مؤقتة | We went to the fun fair at night.
👂 | heard | سمع | We heard the drums from far away.
🙌 | wore | لبس | I wore my new thobe.
🗣️ | said | قال | Everyone said Eid Mubarak.
🎁 | gave | أعطى | My uncle gave me 100 riyals.
🍽️ | took | أخذ | We took food to our neighbours.
🧭 | found | وجد | I found my old school photos.
""",
partners="""
celebrate Eid | يحتفل بالعيد
break the fast | يفطر (في رمضان)
dress up for Eid | يتزيّن للعيد
exchange gifts | يتبادل الهدايا
give to charity | يتصدّق
a special occasion | مناسبة خاصة
take part in | يشارك في
happy memories | ذكريات سعيدة
"""
,
grammar=dict(title="Past simple: irregular verbs and questions", ar="بعض الأفعال لا تأخذ ed في الماضي، ولها شكل خاص يجب حفظه: go → went، have → had، give → gave، wear → wore، take → took، say → said. في السؤال والنفي نعود إلى الفعل الأصلي بعد did: Did you go? I didn't go. ولأسئلة المعلومات نضع كلمة السؤال قبل did: Where did you go?",
rows=[("Irregular", "go → went · give → gave", "We went to my grandmother's house."), ("More", "wear → wore · take → took", "I wore my new thobe."),
      ("Wh- question", "Where / What / Who + did…?", "What did you do on Eid?"), ("Short answer", "Yes, I did. / No, I didn't.", "Did you see the parade? Yes, I did.")],
practice="""
We ___ (go) to the Eid prayer early. | went
My uncle ___ (give) me some money. | gave
What ___ you wear on Eid? | did
I ___ (not / see) the parade. | didn't see
Who ___ (make) this delicious food? | made
"""),
say="""
On Eid morning we went to the Eid prayer and then we visited the whole family. | صباح العيد ذهبنا لصلاة العيد ثم زرنا العائلة كلها.
I wore my new thobe and my best perfume. | لبست ثوبي الجديد وأفضل عطر عندي.
My uncle gave all the children eidiya. | أعطى عمي كل الأطفال عيدية.
In Ramadan we always have iftar with my grandparents. | في رمضان نفطر دائمًا مع جدي وجدتي.
It's a tradition to serve Arabic coffee and dates. | من العادات تقديم القهوة العربية والتمر.
What did you do on National Day? | ماذا فعلت في اليوم الوطني؟
""",
dialog="""
A | Eid Mubarak! How was your Eid? | عيد مبارك! كيف كان عيدك؟
B | Eid Mubarak! It was great. We went to my grandmother's house in the village. | عيدك مبارك! كان رائعًا. ذهبنا إلى بيت جدتي في القرية.
A | Lovely! What did you do there? | جميل! ماذا فعلتم هناك؟
B | The whole family came. We had a big feast and the children got eidiya. | جاءت العائلة كلها. أكلنا وليمة كبيرة وأخذ الأطفال العيدية.
A | Did you stay long? | هل بقيتم طويلًا؟
B | Three days. I have so many happy memories from there. | ثلاثة أيام. عندي ذكريات سعيدة كثيرة من هناك.
""",
talk=[("What's your favourite occasion? Why?", "ما مناسبتك المفضلة؟ ولماذا؟", "My favourite occasion is ___ because ___."),
      ("What did you do last Eid?", "ماذا فعلت في العيد الماضي؟", "Last Eid I ___ and ___."),
      ("Describe a tradition in your family.", "صف عادة في عائلتك.", "In my family, we always ___."),
      ("What's your best childhood memory?", "ما أجمل ذكرى من طفولتك؟", "My best memory is when ___.")],
challenge=("Talk for 60 seconds about a special day you remember: where you were, who was there, what you did and how you felt.", "تكلّم لمدة 60 ثانية عن يوم مميز تتذكّره: أين كنت، ومن كان هناك، وماذا فعلت، وبماذا شعرت.")),

# ─────────────────────────────────────────────── 9
dict(id="sport", icon="🏃", title="Sport and fitness", ar="الرياضة واللياقة",
goals=[("I can talk about sports and how well I do them.", "أستطيع أن أتكلم عن الرياضات ومدى إتقاني لها."),
       ("I can say what I could and couldn't do in the past.", "أستطيع أن أقول ما كنت أستطيع وما لم أكن أستطيع فعله في الماضي."),
       ("I can talk about keeping fit.", "أستطيع أن أتكلم عن المحافظة على اللياقة.")],
words="""
🏋️ | weights | الأثقال | I lift weights three times a week.
🏃 | treadmill | جهاز المشي | I run on the treadmill for twenty minutes.
🧘 | yoga | اليوغا | My sister does yoga every morning.
🤸 | stretch | يتمدّد | Stretch before you run.
💪 | muscle | عضلة | Swimming is good for every muscle.
🫀 | warm-up | الإحماء | Never skip the warm-up.
🫁 | breathe | يتنفّس | Breathe slowly and deeply.
💦 | sweat | يتعرّق | I sweat a lot in the gym.
😮‍💨 | out of breath | منقطع الأنفاس | I was out of breath after the stairs.
⏱️ | work out | يتمرّن | I work out after work.
🏅 | athlete | رياضي | He's a famous athlete.
🏆 | champion | بطل | She was the national champion.
🥇 | medal | ميدالية | He won a gold medal.
🏆 | trophy | كأس | Our team won the trophy.
🏁 | race | سباق | I came second in the race.
🏟️ | tournament | بطولة | The tournament starts in March.
📊 | league | دوري | Al-Hilal is top of the league.
🧑‍⚖️ | referee | حكم | The referee gave a red card.
🙋 | supporter | مشجّع | I'm a big Al-Ittihad supporter.
📣 | cheer | يشجّع (بصوت) | Let's cheer for our team!
👟 | trainers | حذاء رياضي | I need new trainers for running.
🩳 | sportswear | ملابس رياضية | Sportswear is on sale.
🏸 | badminton | الريشة الطائرة | We play badminton in the park.
🏓 | table tennis | تنس الطاولة | There's a table tennis table at work.
🎳 | bowling | البولينغ | Let's go bowling on Friday.
🥊 | boxing | الملاكمة | My cousin does boxing.
🥋 | karate | الكاراتيه | My son started karate classes.
🏇 | equestrian | الفروسية | Equestrian sport is popular in Saudi Arabia.
🏹 | archery | الرماية بالقوس | We tried archery at the camp.
🧗 | climbing | تسلّق | Climbing is my new hobby.
🏄 | surfing | ركوب الأمواج | Surfing is hard at first.
⛷️ | skiing | التزلّج | We went skiing in winter.
🚴 | ride | يركب | I ride my bike to the park.
⚽ | kick | يركل | Kick the ball to me!
🏀 | throw | يرمي | Throw the ball!
🧤 | catch | يمسك | Catch!
🦘 | jump | يقفز | How high can you jump?
🏊 | dive | يغوص، يقفز في الماء | He can dive from five metres.
🥅 | defeat | هزيمة | It was a bad defeat for the team.
🤝 | draw | تعادل | The match ended in a draw.
🎯 | training session | حصة تدريب | We have a training session every evening.
🧑‍🏫 | trainer | مدرّب | My trainer is very strict.
📉 | lose weight | يخسر الوزن | I want to lose weight before summer.
📈 | put on weight | يزيد وزنه | I put on weight in Ramadan.
🥗 | in shape | في لياقة جيدة | I'm not in shape right now.
😓 | unfit | قليل اللياقة | I'm so unfit. I can't run for five minutes.
🚶 | steps | خطوات | I walk 10,000 steps a day.
⏱️ | quickly | بسرعة | He finished the race quickly.
🐢 | slowly | ببطء | Walk slowly after you eat.
✅ | well | جيدًا | She plays tennis very well.
😕 | badly | بشكل سيئ | We played badly today.
🔁 | regularly | بانتظام | Exercise regularly.
💯 | hard | بجدّ | He trains hard every day.
🥇 | could | كان يستطيع | I could swim when I was five.
🚫 | couldn't | لم يكن يستطيع | I couldn't ride a bike until I was ten.
🧠 | rules | القوانين (في اللعبة) | Do you know the rules of cricket?
🥅 | goalkeeper | حارس المرمى | Our goalkeeper is amazing.
🏃 | sprint | يركض بأقصى سرعة | I can sprint 100 metres in 14 seconds.
🏁 | finish line | خط النهاية | I crossed the finish line first.
🧃 | energy | طاقة | Bananas give you energy.
🧴 | injury | إصابة | He has a knee injury.
🩹 | injured | مُصاب | She can't play. She's injured.
🧊 | recover | يتعافى | It takes time to recover.
🏆 | competitive | يحب المنافسة | My brother is very competitive.
🤾 | outdoor | في الهواء الطلق | I prefer outdoor sports.
🏠 | indoor | داخلي | Bowling is an indoor sport.
""",
partners="""
lift weights | يرفع الأثقال
work out at the gym | يتمرّن في النادي
win a medal | يفوز بميدالية
lose weight | يخسر الوزن
keep fit | يحافظ على لياقته
out of breath | منقطع الأنفاس
a knee injury | إصابة في الركبة
play really well | يلعب جيدًا جدًا
"""
,
grammar=dict(title="could / couldn't · adverbs: quickly, well", ar="نستخدم could للقدرة في الماضي، و couldn't للنفي: I could swim when I was six. والظرف يصف كيف نفعل الشيء، ويأتي غالبًا بعد الفعل: She runs quickly. نصنعه بإضافة ly إلى الصفة: slow → slowly. والشاذ: good → well، fast → fast، hard → hard.",
rows=[("Past ability", "could / couldn't + verb", "I couldn't swim when I was five."), ("Question", "Could you…?", "Could you ride a bike at six?"),
      ("Adverbs", "adjective + ly", "He walks slowly."), ("Irregular", "good → well · fast → fast", "She plays tennis well.")],
practice="""
When I was six, I ___ swim. | could
I ___ ride a bike until I was ten. | couldn't
He runs very ___ (quick). | quickly
She plays football very ___ (good). | well
Please drive ___ (careful). | carefully
"""),
say="""
I work out at the gym three times a week. | أتمرّن في النادي ثلاث مرات في الأسبوع.
I could swim when I was five, but I couldn't ride a bike. | كنت أستطيع السباحة وأنا في الخامسة، لكني لم أكن أستطيع ركوب الدراجة.
My brother plays football really well. He's very competitive. | أخي يلعب كرة القدم جيدًا جدًا. يحب المنافسة كثيرًا.
I'm trying to keep fit and lose weight. | أحاول أن أحافظ على لياقتي وأخسر الوزن.
I was out of breath after ten minutes on the treadmill. | انقطعت أنفاسي بعد عشر دقائق على جهاز المشي.
He can't play this week. He has a knee injury. | لا يستطيع اللعب هذا الأسبوع. عنده إصابة في الركبة.
""",
dialog="""
A | Did you watch the match last night? | هل شاهدت المباراة البارحة؟
B | Yes! We played really badly in the first half. | نعم! لعبنا بشكل سيئ جدًا في الشوط الأول.
A | But you won in the end, right? | لكنكم فزتم في النهاية، صحيح؟
B | Yes, 2–1. Our goalkeeper played amazingly. | نعم، 2–1. حارس مرمانا لعب بشكل مذهل.
A | Do you play football too? | هل تلعب كرة القدم أنت أيضًا؟
B | I used to. I could run really fast, but now I'm a bit unfit! | كنت ألعب. كنت أستطيع الركض بسرعة كبيرة، لكني الآن قليل اللياقة!
""",
talk=[("What sports do you play or watch?", "ما الرياضات التي تلعبها أو تشاهدها؟", "I play ___ and I watch ___."),
      ("What could you do when you were a child?", "ماذا كنت تستطيع أن تفعل وأنت طفل؟", "I could ___, but I couldn't ___."),
      ("How do you keep fit?", "كيف تحافظ على لياقتك؟", "I ___ regularly."),
      ("Describe a sports event you saw.", "صف حدثًا رياضيًا شاهدته.", "I saw ___. It was ___.")],
challenge=("Talk for 60 seconds about sport in your life: what you play or watch, how well you play and how you keep fit.", "تكلّم لمدة 60 ثانية عن الرياضة في حياتك: ماذا تلعب أو تشاهد، ومدى إتقانك، وكيف تحافظ على لياقتك.")),
# ─────────────────────────────────────────────── 10
dict(id="health", icon="💊", title="Health and the pharmacy", ar="الصحة والصيدلية",
goals=[("I can describe how I feel and explain a health problem.", "أستطيع أن أصف شعوري وأشرح مشكلة صحية."),
       ("I can understand instructions about medicine.", "أستطيع أن أفهم تعليمات الدواء."),
       ("I can say what people have to, don't have to and mustn't do.", "أستطيع أن أقول ما يجب وما لا يلزم وما يُمنع على الناس فعله.")],
words="""
🤧 | sneeze | يعطس | I can't stop sneezing. I sneeze all the time.
🤧 | runny nose | سيلان الأنف | I've got a runny nose.
🤧 | stuffy nose | انسداد الأنف | I've got a stuffy nose.
🌡️ | high temperature | حرارة مرتفعة | My son has a high temperature.
😵 | dizzy | دائخ | I feel dizzy when I stand up.
🤢 | feel sick | يشعر بالغثيان | I feel sick after the boat trip.
🤮 | vomit | يتقيأ | The baby vomited twice. Did he vomit again?
🚽 | diarrhoea | إسهال | Drink a lot of water if you have diarrhoea.
😣 | itchy | يسبب الحكة | My eyes are itchy.
🔴 | rash | طفح جلدي | She has a rash on her arm.
🩸 | bleed | ينزف | My nose started to bleed.
🩹 | cut | جرح | I've got a small cut on my finger.
🔥 | burn | حرق | Put cold water on the burn.
🦴 | broken | مكسور | I think my arm is broken.
🦶 | sprain | يلوي (المفصل) | I sprained my ankle. Did you sprain it too?
🦵 | ankle | كاحل | My ankle hurts.
🫀 | chest | صدر | I've got a pain in my chest.
🫁 | lungs | رئتان | Smoking is bad for your lungs.
🦷 | gums | اللثة | My gums are bleeding.
👂 | earache | ألم الأذن | I've had an earache since Friday.
🤕 | backache | ألم الظهر | I get a backache from sitting all day.
😷 | infection | التهاب، عدوى | You have an ear infection.
🦠 | virus | فيروس | It's a virus. Rest and drink water.
💉 | injection | حقنة | The nurse gave me an injection.
💉 | vaccine | لقاح | Did the children have the flu vaccine?
🩺 | symptoms | أعراض | What are your symptoms?
📋 | examine | يفحص | The doctor will examine your throat.
🧪 | blood test | تحليل دم | You need a blood test.
🩻 | X-ray | أشعة | The X-ray shows a broken bone.
🧴 | ointment | مرهم | Put this ointment on the rash.
💧 | drops | قطرة | Use the eye drops three times a day.
🥄 | syrup | شراب (دواء) | Take a spoon of cough syrup at night.
💊 | painkiller | مسكّن | Take a painkiller for the headache.
💊 | antibiotics | مضادات حيوية | You don't need antibiotics for a cold.
💊 | tablet | قرص | Take one tablet after each meal.
📃 | dose | جرعة | Don't take more than the dose on the box.
⏰ | twice a day | مرتين في اليوم | Take it twice a day.
🍽️ | after meals | بعد الأكل | Take the tablets after meals.
🚫 | side effects | آثار جانبية | Are there any side effects?
😴 | drowsy | نعسان | This medicine can make you drowsy.
🧾 | over the counter | بدون وصفة طبية | You can buy it over the counter.
🧑‍⚕️ | specialist | أخصائي | The doctor sent me to a specialist.
🏥 | ward | جناح (في المستشفى) | My uncle is in the children's ward.
🛏️ | operation | عملية جراحية | He had an operation on his knee.
🧑‍⚕️ | surgeon | جرّاح | The surgeon was very good.
🚑 | first aid | الإسعافات الأولية | Do you know first aid?
🩹 | plaster | لاصق جروح | Put a plaster on the cut.
🧊 | ice pack | كمادة ثلج | Put an ice pack on your ankle.
🛌 | bed rest | راحة في السرير | The doctor said two days of bed rest.
😷 | mask | كمّام | Wear a mask if you have a cough.
🧼 | hygiene | النظافة الشخصية | Good hygiene stops infections.
🖐️ | wash your hands | اغسل يديك | Wash your hands before you eat.
🤒 | get better | يتحسّن | I hope you get better soon.
🩹 | heal | يلتئم | The cut will heal in a week.
😟 | anxious | قلق | I feel anxious before the results.
😴 | insomnia | الأرق | I have insomnia. I can't sleep at night.
⚖️ | weight | وزن | The nurse checked my weight.
🩸 | blood pressure | ضغط الدم | My father has high blood pressure.
🍬 | diabetes | السكري | My grandmother has diabetes.
🚭 | quit smoking | يقلع عن التدخين | My uncle wants to quit smoking.
📋 | health insurance | تأمين صحي | Do you have health insurance?
🏥 | medical | طبي | I need a medical report for work.
✔️ | have to | يجب عليه، مضطر | You have to take it every day.
❎ | don't have to | لا يلزم | You don't have to come back.
⛔ | mustn't | يُمنع، لا يجوز | You mustn't drive after taking this.
❗ | must | يجب | You must finish all the tablets.
""",
partners="""
have a high temperature | عنده حرارة مرتفعة
feel dizzy | يشعر بالدوار
take a painkiller | يأخذ مسكّنًا
twice a day after meals | مرتين في اليوم بعد الأكل
side effects | آثار جانبية
make an appointment | يحجز موعدًا
get better soon | يتحسّن قريبًا
over the counter | بدون وصفة طبية
"""
,
grammar=dict(title="have to · don't have to · must · mustn't", ar="have to و must تعنيان «يجب»: You have to rest. You must finish the tablets. أما don't have to فتعني «لا يلزم» (لك أن تختار): You don't have to come back. و mustn't تعني «ممنوع»: You mustn't drive. وفي الماضي نستخدم had to.",
rows=[("Necessary", "have to / has to · must", "She has to take it twice a day."), ("Not necessary", "don't / doesn't have to", "You don't have to stay in bed."),
      ("Not allowed", "mustn't", "You mustn't eat before the blood test."), ("Past", "had to", "I had to wait two hours.")],
practice="""
You ___ take this medicine after meals. Don't forget. | must
You ___ drive after this tablet. It's dangerous. | mustn't
It's free. You don't ___ to pay. | have
My father ___ to take his tablets every morning. | has
Yesterday I ___ to wait two hours at the clinic. | had
"""),
say="""
I've got a runny nose and a high temperature. | عندي سيلان في الأنف وحرارة مرتفعة.
I feel dizzy when I stand up. | أشعر بالدوار عندما أقف.
Take one tablet twice a day after meals. | خذ قرصًا واحدًا مرتين في اليوم بعد الأكل.
You mustn't drive. This medicine can make you drowsy. | يُمنع أن تقود. هذا الدواء قد يسبب النعاس.
You don't have to see a doctor. You can buy it over the counter. | لا يلزم أن ترى طبيبًا. يمكنك شراؤه بدون وصفة.
I hope you get better soon. | أتمنى أن تتحسّن قريبًا.
""",
dialog="""
A | Good evening. How can I help you? | مساء الخير. كيف أستطيع مساعدتك؟
B | I've got a sore throat and a runny nose. I think it's a cold. | عندي التهاب في الحلق وسيلان في الأنف. أظنه زكامًا.
A | Have you got a high temperature? | هل عندك حرارة مرتفعة؟
B | No, I haven't. But I can't sleep at night. | لا. لكني لا أستطيع النوم في الليل.
A | Take this syrup twice a day. You don't have to see a doctor, but you must rest. | خذ هذا الشراب مرتين في اليوم. لا يلزم أن ترى طبيبًا، لكن يجب أن ترتاح.
B | Thank you. Are there any side effects? | شكرًا. هل له آثار جانبية؟
""",
talk=[("When were you last ill? What was wrong?", "متى كنت مريضًا آخر مرة؟ ماذا كان عندك؟", "Last ___ I had ___."),
      ("What do you do when you have a cold?", "ماذا تفعل عندما تُصاب بالزكام؟", "I ___ and I ___."),
      ("What do you have to do to stay healthy?", "ماذا يجب أن تفعل لتبقى بصحة جيدة؟", "You have to ___."),
      ("Tell a friend what the doctor says.", "أخبر صديقًا بما يقوله الطبيب.", "The doctor says you must ___, and you mustn't ___.")],
challenge=("Talk for 60 seconds about a time you were ill: your symptoms, what the doctor or pharmacist said, and what you had to do.", "تكلّم لمدة 60 ثانية عن مرة كنت فيها مريضًا: الأعراض، وما قاله الطبيب أو الصيدلي، وما كان عليك أن تفعله.")),

# ─────────────────────────────────────────────── 11
dict(id="repairs", icon="🔧", title="Repairs and services", ar="الصيانة والخدمات",
goals=[("I can explain a problem at home or with my car.", "أستطيع أن أشرح مشكلة في البيت أو في سيارتي."),
       ("I can book a service and ask about time and price.", "أستطيع أن أحجز خدمة وأسأل عن الوقت والسعر."),
       ("I can say what was happening when something went wrong.", "أستطيع أن أقول ماذا كان يحدث عندما حدثت مشكلة.")],
words="""
🔧 | repair | يصلح، إصلاح | How much is the repair?
🛠️ | fix | يصلح | Can you fix my washing machine?
🧑‍🔧 | plumber | سبّاك | We need a plumber. The pipe is leaking.
🧑‍🔧 | technician | فنّي | The technician is coming at four.
🔨 | handyman | عامل صيانة | Our handyman can do everything.
🔩 | tool | أداة | Do you have the right tool?
🪛 | screwdriver | مفك براغي | Pass me the screwdriver.
🔨 | hammer | مطرقة | I need a hammer and some nails.
🪜 | ladder | سلّم | Hold the ladder, please.
🚰 | tap | صنبور | The tap in the kitchen is dripping.
🪠 | pipe | أنبوب | There's a hole in the pipe.
💧 | leak | يسرّب، تسريب | Water can leak from old pipes.
🌊 | flood | يغمر بالماء | Turn off the water or the kitchen will flood.
🚽 | blocked | مسدود | The sink is blocked.
⚡ | power cut | انقطاع الكهرباء | There was a power cut last night.
🔌 | socket | مقبس كهرباء | This socket doesn't work.
💡 | bulb | لمبة | The bulb in the hall is broken.
🔋 | battery | بطارية | My phone battery is dead.
🚗 | break down | يتعطّل | My car can break down in this heat.
🛞 | flat tyre | إطار مثقوب | I've got a flat tyre.
🧰 | garage | ورشة سيارات | Take your car to the garage.
🛢️ | oil change | تغيير الزيت | The car needs an oil change.
🧾 | estimate | تقدير السعر | Can you give me an estimate?
💳 | charge | يتقاضى (سعرًا) | They charge 150 riyals an hour.
🧾 | invoice | فاتورة | Please send me the invoice.
🛡️ | warranty | ضمان | Is it still under warranty?
🔄 | replace | يستبدل | We need to replace the battery.
⚙️ | part | قطعة غيار | They're waiting for a new part.
📞 | complain | يشتكي | I want to complain about the service.
📝 | complaint | شكوى | I made a complaint about the noise.
🔙 | refund | استرداد المال | I want a refund.
🔁 | swap | يبدّل | Can I swap it for a bigger size?
📦 | damaged | تالف | The box arrived damaged.
🚚 | delivery | توصيل | Delivery is free.
📍 | track | يتتبّع | You can track your order online.
⏳ | delayed | متأخر | My order is delayed.
🧹 | cleaning service | خدمة تنظيف | We use a cleaning service once a week.
🧺 | laundry | مغسلة ملابس | I take my thobes to the laundry.
👔 | dry cleaner's | محل التنظيف الجاف | My suit is at the dry cleaner's.
✂️ | tailor | خيّاط | The tailor made my new thobe.
👞 | shoe repair | تصليح أحذية | Is there a shoe repair shop near here?
🔑 | locksmith | صانع أقفال | I lost my keys. Call a locksmith!
📱 | screen | شاشة | My phone screen is cracked.
💥 | cracked | مشروخ | The glass is cracked.
🔇 | stopped working | توقف عن العمل | The air conditioner stopped working.
🔊 | strange noise | صوت غريب | The fridge is making a strange noise.
🌡️ | overheat | يسخن أكثر من اللازم | My laptop can overheat in summer.
🦟 | pest control | مكافحة الحشرات | Call pest control. There are cockroaches.
🪟 | appliance | جهاز منزلي | Every appliance in the kitchen is new.
🧯 | dangerous | خطير | Don't touch it. It's dangerous.
🧑‍🔧 | urgent | عاجل | It's urgent. Water is everywhere!
⏰ | as soon as possible | في أقرب وقت ممكن | Please come as soon as possible.
📆 | book a service | يحجز خدمة | I want to book a service for my car.
🕘 | slot | موعد متاح | Is there a slot this afternoon?
📲 | app | تطبيق | I booked the plumber on an app.
🧑‍💼 | landlord | المالك (المؤجّر) | I called the landlord about the leak.
🏢 | maintenance | الصيانة | Call maintenance about the lift.
🤷 | while | بينما | The power went off while I was cooking.
🌀 | was raining | كانت تمطر | It was raining when my car broke down.
🍳 | was cooking | كان يطبخ | I was cooking when the fire alarm went off.
🚿 | was having a shower | كان يستحم | I was having a shower when the water stopped.
🚗 | was driving | كان يقود | I was driving to work when I got a flat tyre.
😮 | suddenly | فجأة | Suddenly, the lights went off.
🙏 | luckily | لحسن الحظ | Luckily, the plumber came quickly.
😞 | unfortunately | للأسف | Unfortunately, they didn't have the part.
""",
partners="""
fix a leak | يصلح تسريبًا
have a flat tyre | عنده إطار مثقوب
make a complaint | يقدّم شكوى
get a refund | يسترد المال
under warranty | تحت الضمان
book a service | يحجز خدمة
stop working | يتوقف عن العمل
as soon as possible | في أقرب وقت ممكن
"""
,
grammar=dict(title="Past continuous: I was cooking when…", ar="نستخدم الماضي المستمر، وصيغته was / were + ing، لحدث كان مستمرًا في الماضي، ونستخدم الماضي البسيط لحدث قصير قطعه: I was cooking when the power went off. و while تأتي غالبًا مع المستمر: The phone rang while I was driving.",
rows=[("I / He / She / It", "was + -ing", "I was driving to work."), ("You / We / They", "were + -ing", "We were having dinner."),
      ("Interrupted", "was + -ing … when + past simple", "I was cooking when the lights went off."), ("Question", "What were you doing?", "What were you doing at nine?")],
practice="""
I ___ (drive) to work when I got a flat tyre. | was driving
We ___ (have) dinner when the lights went off. | were having
What ___ you doing when it happened? | were
The phone rang ___ I was having a shower. | while
It ___ (rain) when the roof started to leak. | was raining
"""),
say="""
My air conditioner stopped working. Can you send a technician? | توقف المكيّف عن العمل. هل يمكنك إرسال فنّي؟
I was cooking when suddenly the lights went off. | كنت أطبخ عندما انطفأت الأنوار فجأة.
The tap in the kitchen is leaking. It's urgent. | صنبور المطبخ يسرّب. الأمر عاجل.
Is it still under warranty? | هل ما زال تحت الضمان؟
Can you give me an estimate before you start? | هل يمكنك أن تعطيني تقديرًا للسعر قبل أن تبدأ؟
Luckily, the plumber came as soon as possible. | لحسن الحظ جاء السبّاك في أقرب وقت ممكن.
""",
dialog="""
A | Hello, maintenance. How can I help? | مرحبًا، الصيانة. كيف أستطيع مساعدتك؟
B | Hi. There's a leak in my bathroom. Water is everywhere! | مرحبًا. هناك تسريب في حمّامي. الماء في كل مكان!
A | When did it start? | متى بدأ؟
B | About an hour ago. I was having a shower when the pipe broke. | قبل ساعة تقريبًا. كنت أستحم عندما انكسر الأنبوب.
A | OK, it's urgent. A plumber can come at five. Is that OK? | حسنًا، الأمر عاجل. يستطيع السبّاك أن يأتي الساعة الخامسة. هل هذا مناسب؟
B | Yes, thank you. How much do you charge? | نعم، شكرًا. كم تتقاضون؟
""",
talk=[("What was the last thing that broke in your home?", "ما آخر شيء تعطّل في بيتك؟", "The ___ stopped working."),
      ("Who fixes things in your home?", "من يصلح الأشياء في بيتك؟", "My ___ fixes ___."),
      ("Tell a short story: what were you doing when…?", "احكِ قصة قصيرة: ماذا كنت تفعل عندما…؟", "I was ___ when ___."),
      ("Did you ever complain about a service?", "هل اشتكيت مرة من خدمة؟", "Yes. The ___ was ___.")],
challenge=("Tell a story for 60 seconds about a day when something went wrong: what you were doing, what happened and how you fixed it.", "احكِ قصة لمدة 60 ثانية عن يوم حدثت فيه مشكلة: ماذا كنت تفعل، وماذا حدث، وكيف حللتها.")),

# ─────────────────────────────────────────────── 12
dict(id="neighbours", icon="🏘️", title="Neighbours and community", ar="الجيران والمجتمع",
goals=[("I can talk about my neighbourhood and the people in it.", "أستطيع أن أتكلم عن حيّي والناس فيه."),
       ("I can ask and talk about experiences: Have you ever…?", "أستطيع أن أسأل وأتكلم عن التجارب: هل سبق لك أن…؟"),
       ("I can offer help and talk about volunteering.", "أستطيع أن أعرض المساعدة وأتكلم عن التطوّع.")],
words="""
🏘️ | community | مجتمع | We have a friendly community.
🏠 | next door | المجاور | The family next door is from Hail.
🏘️ | compound | مجمّع سكني | We live in a compound with a pool.
🚪 | entrance | مدخل | The entrance is on the left.
📟 | intercom | الاتصال الداخلي | Press the intercom and I'll open the door.
🅿️ | car park | موقف سيارات | The car park is under the building.
🛝 | swings | المراجيح | The children love the swings in the park.
🌳 | green space | مساحة خضراء | There isn't enough green space in the city.
🚶 | walkway | ممشى | My mother walks on the walkway every evening.
🏪 | grocery | بقالة | There's a grocery on the corner.
🥖 | local shop | محل في الحي | I buy bread from the local shop.
🧑‍🤝‍🧑 | resident | ساكن | Every resident has a parking space.
🆕 | move in | ينتقل (للسكن) | A new family is going to move in next week.
📦 | move out | ينتقل (من السكن) | Our neighbours want to move out in May.
🫖 | hospitality | الكرم وحسن الضيافة | Saudi hospitality is famous.
🫖 | borrow | يستعير | Can I borrow some sugar?
🔁 | lend | يُعير | I can lend you my ladder.
🔊 | noise | ضجيج | The noise from the party was terrible.
🐕 | bark | ينبح | Their dog doesn't bark much.
🗑️ | rubbish | قمامة | Put the rubbish outside on Tuesdays.
♻️ | recycle | يعيد التدوير | We recycle plastic and paper.
🚯 | litter | يرمي النفايات | Please don't litter in the park.
🅿️ | parking space | مكان لوقوف السيارة | I can't find a parking space.
🚧 | block | يسدّ | Please don't block the gate.
🙋 | volunteer | يتطوّع، متطوّع | I volunteer at the food bank.
🤲 | donate | يتبرّع | We donate clothes every year.
📦 | food bank | بنك الطعام | The food bank needs more help.
🧹 | clean-up | حملة تنظيف | There's a beach clean-up on Saturday.
🧓 | elderly neighbour | جار مُسن | I do the shopping for my elderly neighbour.
🛒 | do the shopping | يتسوّق للبيت | I do the shopping on Thursdays.
💡 | idea | فكرة | That's a great idea!
🗣️ | chat | يدردش | We chat in the lift every morning.
👋 | wave | يلوّح | The children wave at me every morning.
😊 | helpful | متعاون، مفيد | Our neighbours are very helpful.
😠 | annoying | مزعج | The noise is really annoying.
🤫 | keep it down | خفّض صوتك | Can you keep it down, please? The baby is sleeping.
🔐 | safe | آمن | It's a safe area for children.
🚨 | crime | جريمة | There isn't much crime here.
📣 | inform | يُبلغ | Please inform the police.
🕵️ | suspicious | مريب | I saw a suspicious car.
🔑 | spare key | مفتاح احتياطي | Our neighbour has a spare key.
🪴 | water the plants | يسقي النباتات | Can you water the plants while we're away?
🐈 | feed | يُطعم | I feed the cat next door.
📬 | collect | يجمع، يستلم | Can you collect our post?
🧑‍🤝‍🧑 | get to know | يتعرّف على | It takes time to get to know people.
🏡 | feel at home | يشعر بالراحة كأنه في بيته | I feel at home here.
🌍 | ever | من قبل (في السؤال) | Have you ever lived abroad?
1️⃣ | once | مرة واحدة | I've volunteered once.
✅ | already | بالفعل، سابقًا | I've already said hello to them.
⏳ | yet | بعد (في النفي والسؤال) | Have you met them yet?
🕒 | just | للتو | They've just moved in.
👣 | been to | زار، ذهب إلى | I've been to Abha three times.
🍽️ | tried | جرّب | Have you tried their kabsa?
🤝 | known | عرف (التصريف الثالث) | I've known them for ten years.
🌟 | opportunity | فرصة | Volunteering is a great opportunity to meet people.
📅 | so far | حتى الآن | So far, everything is great.
🕰️ | for years | منذ سنوات | We have lived here for years.
🗓️ | since | منذ | I've lived here since 2019.
🏠 | lived | عاش، سكن | I've lived in this street all my life.
🕌 | local mosque | مسجد الحي | We meet at the local mosque.
🎈 | street party | حفلة الحي | We had a street party on National Day.
🧑‍🏫 | community centre | المركز المجتمعي | There are free classes at the community centre.
🗳️ | committee | لجنة | I'm on the building committee.
📢 | announcement | إعلان | There's an announcement in the lift.
🙏 | appreciate | يقدّر | I really appreciate your help.
🫶 | respect | احترام | Show respect to your neighbours.
""",
partners="""
the family next door | العائلة المجاورة
move in next week | ينتقل للسكن الأسبوع القادم
borrow some sugar | يستعير بعض السكر
keep it down | خفّض صوتك
volunteer at the food bank | يتطوّع في بنك الطعام
water the plants | يسقي النباتات
feel at home | يشعر بالراحة كأنه في بيته
Have you ever…? | هل سبق لك أن…؟
"""
,
grammar=dict(title="Present perfect: ever, never, already, yet", ar="نستخدم المضارع التام، وصيغته have / has مع التصريف الثالث للفعل، للكلام عن تجاربنا في الحياة دون ذكر وقت محدد: I've been to Abha. ونسأل: Have you ever…? ونجيب: Yes, I have. / No, I've never… ونستخدم already مع المثبت، و yet مع النفي والسؤال. وإذا ذكرنا وقتًا محددًا (yesterday) نعود إلى الماضي البسيط.",
rows=[("Experience", "have / has + past participle", "I've met all my neighbours."), ("Question", "Have you ever…?", "Have you ever volunteered?"),
      ("never / already", "I've never… · I've already…", "We've already welcomed them."), ("yet", "Have you… yet? · I haven't… yet.", "I haven't met them yet.")],
practice="""
Have you ___ been to a street party? | ever
I've ___ tried their food. Is it good? | never
They've ___ moved in. The boxes are still outside. | just
Have you met the new neighbours ___? | yet
She ___ lived here since 2019. | has
"""),
say="""
The family next door has just moved in. | العائلة المجاورة انتقلت للتو.
Have you ever volunteered at the food bank? | هل سبق لك أن تطوّعت في بنك الطعام؟
I've lived in this street for years, and I feel at home here. | أسكن في هذا الشارع منذ سنوات وأشعر هنا بالراحة كأنني في بيتي.
Can I borrow your ladder? I'll bring it back tomorrow. | هل أستطيع أن أستعير سلّمك؟ سأعيده غدًا.
Could you water the plants while we're away? | هل يمكنك أن تسقي النباتات أثناء غيابنا؟
I really appreciate your help. | أقدّر مساعدتك كثيرًا.
""",
dialog="""
A | Hi! I'm Nawaf. We've just moved in next door. | مرحبًا! أنا نواف. انتقلنا للتو إلى البيت المجاور.
B | Welcome! I'm Saud. Have you met the other neighbours yet? | أهلًا وسهلًا! أنا سعود. هل قابلت باقي الجيران بعد؟
A | Not yet. We've only met the man in the grocery. | ليس بعد. قابلنا فقط الرجل في البقالة.
B | Come to the mosque on Friday. You can meet everyone there. | تعال إلى المسجد يوم الجمعة. يمكنك أن تقابل الجميع هناك.
A | Great idea. Have you lived here long? | فكرة رائعة. هل تسكن هنا منذ مدة طويلة؟
B | For twelve years. It's a safe, friendly area. If you need anything, just knock! | منذ اثنتي عشرة سنة. إنها منطقة آمنة وودودة. إذا احتجت أي شيء، فقط اطرق الباب!
""",
talk=[("Describe your neighbourhood.", "صف حيّك.", "My neighbourhood is ___. There's a ___."),
      ("Do you know your neighbours?", "هل تعرف جيرانك؟", "Yes, I know ___. He / She is ___."),
      ("Have you ever volunteered? What did you do?", "هل سبق لك أن تطوّعت؟ ماذا فعلت؟", "Yes, I have. I ___. / No, I've never ___."),
      ("How long have you lived in your home?", "منذ متى تسكن في بيتك؟", "I've lived there for / since ___.")],
challenge=("Talk for 60 seconds about your neighbourhood: the place, the people, what you've done to help and how long you've lived there.", "تكلّم لمدة 60 ثانية عن حيّك: المكان والناس، وما قدّمته من مساعدة، ومنذ متى تسكن هناك.")),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | forecast | son, daughter, uncle | family members
1 | thunder | friendly, kind, generous | good qualities
1 | warehouse | foggy, humid, freezing | weather
1 | beard | baker, electrician, photographer | jobs
2 | castle | flour, garlic, cinnamon | ingredients
2 | bride | chop, fry, boil | ways to prepare food
2 | lettuce | graduation, anniversary, housewarming | celebrations
2 | recipe | snorkelling, diving, boat trip | holiday activities on the water
3 | henna | physics, chemistry, biology | school subjects
3 | classroom | badminton, karate, archery | sports
3 | drum | rubber, sharpener, calculator | things in a school bag
3 | muscle | heard, wore, gave | past simple verbs
4 | ladder | ankle, chest, lungs | parts of the body
4 | volunteer | plumber, locksmith, tailor | people you pay for a service
4 | intercom | painkiller, antibiotics, syrup | medicines
4 | rash | already, yet, just | words used with the present perfect
"""
