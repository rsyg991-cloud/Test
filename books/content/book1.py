"""Balbal Book 1 · First steps (Stage 1, A0 → A1). Single source for build_level.py.

Word line:     emoji | english | arabic | example (the example must contain the word)
Partner line:  english | arabic
Say line:      english | arabic
Dialog line:   A or B | english | arabic
Grammar practice: sentence with ___ | answer
"""

BOOK = {
    "n": 1, "level": "A1", "stage": "Stage 1 · A0 → A1", "title": "First steps",
    "title_ar": "خطواتك الأولى", "arabic": "full", "prev_words": 331,
    "audio_path": "/books/b1",  # audio page on the site; QR codes open <site>/books/b1#<unit>.<n>
    "cover_pics": ["👋", "⏰", "📅", "🏠", "🍽️", "🛍️", "🗺️", "✈️", "💼", "🩺", "⚽", "🎉"],
    "promise": "Twelve units of everyday English: about 480 new words, the grammar you need to speak, and a conversation in every unit.",
    "promise_ar": "اثنتا عشرة وحدة من الإنجليزية اليومية: نحو 480 كلمة جديدة، والقواعد التي تحتاجها لتتكلم، ومحادثة في كل وحدة.",
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["3+ new words", "a word partner", "the grammar", "no long stops"],
    "outcomes": [
        ("🗣️", "Talk about your day, home and work", "تتكلم عن يومك وبيتك وشغلك"),
        ("🧭", "Ask for directions, prices and help", "تسأل عن الطريق والسعر وتطلب مساعدة"),
        ("📆", "Say what you did and what you're going to do", "تقول ما فعلته وما ستفعله"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="hello", icon="👋", title="Hello!", ar="مرحبًا!",
goals=[("I can introduce myself and other people.", "أستطيع أن أعرّف بنفسي وبالآخرين."),
       ("I can say where I'm from and what languages I speak.", "أستطيع أن أقول من أين أنا وما اللغات التي أتكلمها."),
       ("I can ask and answer personal questions.", "أستطيع أن أسأل وأجيب عن أسئلة شخصية.")],
words="""
👋 | hello | مرحبًا | Hello, I'm Noura.
🙋 | hi | أهلًا | Hi, Faisal! How are you?
👋 | goodbye | مع السلامة | Goodbye! See you tomorrow.
🪪 | name | اسم | My name is Omar.
- | first name | الاسم الأول | My first name is Sara.
- | last name | اسم العائلة | My last name is Al-Harbi.
🌍 | country | دولة، بلد | What country are you from?
- | from | مِن | I'm from Riyadh.
🏡 | live | يسكن، يعيش | I live in Jeddah.
- | nationality | جنسية | What's your nationality?
🇸🇦 | Saudi | سعودي | I'm Saudi.
🇪🇬 | Egyptian | مصري | My teacher is Egyptian.
🇯🇴 | Jordanian | أردني | Laila is Jordanian.
🇮🇳 | Indian | هندي | The doctor is Indian.
🇬🇧 | British | بريطاني | Tom is British.
🇺🇸 | American | أمريكي | She's American.
🇯🇵 | Japanese | ياباني | My car is Japanese.
🇪🇸 | Spanish | إسباني | Is he Spanish?
📮 | address | عنوان | What's your address?
🎂 | age | عُمر | Please write your name and age on the form.
💍 | married | متزوج | Are you married?
- | single | أعزب | No, I'm single.
🤝 | nice to meet you | تشرّفت بمعرفتك | Nice to meet you, Sara.
👨 | Mr | السيد | This is Mr Khalid.
👩 | Mrs | السيدة (المتزوجة) | Mrs Smith is my teacher.
👩 | Ms | السيدة | Ms Lee works here.
🏘️ | neighbour | جار | Ahmed is my neighbour.
🧑‍🎓 | classmate | زميل دراسة | Reem is my classmate.
🧑‍💼 | colleague | زميل عمل | This is my colleague, Majed.
🧳 | guest | ضيف | You are our guest.
🗣️ | introduce | يعرّف (بشخص) | Let me introduce my friend.
🤝 | meet | يقابل، يلتقي | Come and meet my family.
🌷 | welcome | أهلًا وسهلًا | Welcome to Riyadh!
🔁 | again | مرة أخرى | Say it again, please.
➕ | also | أيضًا | I also speak French.
🎩 | sir | سيدي | Excuse me, sir.
👒 | madam | سيدتي | Can I help you, madam?
💬 | language | لغة | What languages do you speak?
🇸🇦 | Arabic | العربية | I speak Arabic.
🇬🇧 | English | الإنجليزية | I'm learning English.
🇫🇷 | French | الفرنسية | She speaks French.
""",
partners="""
first name | الاسم الأول
speak English | يتكلم الإنجليزية
nice to meet you | تشرّفت بمعرفتك
live in Jeddah | يسكن في جدة
come from Egypt | من مصر (أصله)
my best friend | أعز أصدقائي
How are you? | كيف حالك؟
See you later. | أراك لاحقًا.
""",
grammar=dict(title="be: am, is, are", ar="فعل «be» يعني «يكون». نستخدم am مع I، و is مع he / she / it، و are مع you / we / they. في الكلام نختصر: I'm، he's، you're.",
rows=[("I", "am (I'm)", "I'm from Abha."), ("He / She / It", "is (he's / she's)", "She's my sister."),
      ("You / We / They", "are (you're / we're)", "We're students."), ("Question", "Are you…? / Is he…?", "Are you Saudi?")],
practice="""
My name ___ Faisal. | is
I ___ from Dammam. | am
They ___ my classmates. | are
___ you married? | Are
She ___ not Egyptian. She's Jordanian. | is
"""),
say="""
Hi, I'm Noura. Nice to meet you. | مرحبًا، أنا نورة. تشرّفت بمعرفتك.
I'm from Riyadh, but I live in Jeddah. | أنا من الرياض لكني أسكن في جدة.
I speak Arabic and a little English. | أتكلم العربية وقليلًا من الإنجليزية.
This is my colleague, Majed. | هذا زميلي في العمل، ماجد.
What's your last name? | ما اسم عائلتك؟
Can you say that again, please? | هل يمكن أن تقولها مرة أخرى من فضلك؟
""",
dialog="""
A | Hello! I'm Sara. What's your name? | مرحبًا! أنا سارة. ما اسمك؟
B | Hi, Sara. I'm Fahad. Nice to meet you. | أهلًا سارة. أنا فهد. تشرّفت بمعرفتك.
A | Nice to meet you too. Where are you from? | وأنا كذلك. من أين أنت؟
B | I'm from Abha, but I live in Riyadh. And you? | أنا من أبها لكني أسكن في الرياض. وأنتِ؟
A | I'm from Jeddah. Do you speak French? | أنا من جدة. هل تتكلم الفرنسية؟
B | No, just Arabic and English. | لا، العربية والإنجليزية فقط.
""",
talk=[("What's your full name?", "ما اسمك الكامل؟", "My name is ___ ___."),
      ("Where are you from? Where do you live?", "من أين أنت؟ وأين تسكن؟", "I'm from ___. I live in ___."),
      ("What languages do you speak?", "ما اللغات التي تتكلمها؟", "I speak ___ and ___."),
      ("Introduce a friend or colleague.", "عرّف بصديق أو زميل.", "This is ___. He's / She's from ___.")],
challenge=("Introduce yourself for 60 seconds: name, city, family, languages, work or study.", "عرّف بنفسك لمدة 60 ثانية: الاسم والمدينة والعائلة واللغات والعمل أو الدراسة.")),

# ─────────────────────────────────────────────── 2
dict(id="day", icon="⏰", title="My day", ar="يومي",
goals=[("I can describe my daily routine.", "أستطيع أن أصف روتيني اليومي."),
       ("I can tell the time.", "أستطيع أن أقول الوقت."),
       ("I can say how often I do things.", "أستطيع أن أقول كم مرة أفعل الأشياء.")],
words="""
⏰ | wake up | يستيقظ | I wake up at six.
🛏️ | get up | ينهض من السرير | I get up at half past six.
👔 | get dressed | يلبس ملابسه | I get dressed after breakfast.
🪥 | brush | يفرّش | I brush my teeth twice a day.
🚿 | shower | استحمام؛ يستحم | I have a shower every morning.
🍳 | breakfast | الفطور | I have breakfast at seven.
🍱 | lunch | الغداء | We have lunch at two.
🍽️ | dinner | العشاء | Dinner is at eight.
🏢 | go to work | يذهب إلى العمل | I go to work by car.
🏫 | go to school | يذهب إلى المدرسة | My children go to school at seven.
🏠 | come home | يعود إلى البيت | I come home at four.
🚪 | leave | يغادر | I leave the house at 7:15.
▶️ | start | يبدأ | Work starts at eight.
🏁 | finish | ينتهي، يُنهي | I finish work at three.
🌅 | early | مبكرًا | I get up early.
🌙 | late | متأخرًا | He goes to bed late.
🔁 | always | دائمًا | I always drink coffee in the morning.
- | usually | عادةً | I usually walk to work.
- | often | غالبًا | We often eat out on Fridays.
- | sometimes | أحيانًا | I sometimes cook dinner.
🚫 | never | أبدًا | I never drink tea at night.
📆 | every day | كل يوم | I study English every day.
🕐 | o'clock | تمامًا (للساعة) | It's three o'clock.
🕡 | half past | والنصف | It's half past six.
🕒 | quarter past | والربع | It's quarter past nine.
🕗 | quarter to | إلا ربع | It's quarter to eight.
⏱️ | minute | دقيقة | I have five minutes.
⌛ | hour | ساعة (مدة) | I work eight hours a day.
☀️ | noon | الظهر | Lunch is at noon.
🌌 | midnight | منتصف الليل | I go to sleep at midnight.
🏃 | busy | مشغول | I'm busy in the morning.
🛋️ | free | فاضي، غير مشغول | Are you free this evening?
🔄 | routine | روتين | My routine is very simple.
🕌 | pray | يصلّي | I pray at the mosque.
😴 | nap | قيلولة | I take a short nap after lunch.
🗓️ | weekend | نهاية الأسبوع | I visit my parents at the weekend.
💼 | weekday | يوم عمل | On weekdays I get up at six.
🔔 | alarm | منبّه | My alarm rings at 5:30.
📚 | homework | واجب منزلي | The children do their homework after lunch.
🛌 | go to bed | يذهب إلى النوم | I go to bed at eleven.
""",
partners="""
wake up early | يستيقظ مبكرًا
have breakfast | يتناول الفطور
take a nap | يأخذ قيلولة
do homework | يحل الواجب
go to bed late | ينام متأخرًا
at the weekend | في نهاية الأسبوع
on weekdays | في أيام العمل
in the morning | في الصباح
""",
grammar=dict(title="Present simple: I / you / we / they", ar="نستخدم المضارع البسيط للعادات والروتين. مع I / you / we / they يبقى الفعل كما هو: I work. وفي النفي نضيف don't، وفي السؤال نبدأ بـ Do. كلمات التكرار (always, usually, never) تأتي قبل الفعل.",
rows=[("Positive", "I / You / We / They + verb", "I work in a bank."), ("Negative", "don't + verb", "We don't work on Fridays."),
      ("Question", "Do you + verb…?", "Do you get up early?"), ("How often", "always / usually / never + verb", "I usually walk to work.")],
practice="""
I ___ up at six every day. | get
We ___ work on Fridays. | don't
___ you have breakfast at home? | Do
I ___ drink coffee at night. It's bad for sleep. | never / don't
What time ___ you go to bed? | do
"""),
say="""
I usually wake up at half past five. | عادةً أستيقظ الساعة الخامسة والنصف.
I have breakfast and then I go to work. | أتناول الفطور ثم أذهب إلى العمل.
I finish work at three o'clock. | أنهي عملي الساعة الثالثة تمامًا.
I always take a nap after lunch. | دائمًا آخذ قيلولة بعد الغداء.
I'm busy on weekdays, but I'm free at the weekend. | أنا مشغول في أيام العمل لكني فاضي في نهاية الأسبوع.
What time do you go to bed? | متى تذهب إلى النوم؟
""",
dialog="""
A | What time do you get up? | متى تنهض من النوم؟
B | At six. I pray, and then I have breakfast. | الساعة السادسة. أصلّي ثم أتناول الفطور.
A | Do you go to work by car? | هل تذهب إلى العمل بالسيارة؟
B | Yes, I usually leave at quarter past seven. | نعم، عادةً أخرج الساعة السابعة والربع.
A | And when do you finish? | ومتى تنتهي؟
B | At three. Then I come home and take a nap. | الساعة الثالثة. ثم أعود إلى البيت وآخذ قيلولة.
""",
talk=[("What time do you wake up?", "متى تستيقظ؟", "I wake up at ___."),
      ("What do you do in the morning?", "ماذا تفعل في الصباح؟", "I ___, and then I ___."),
      ("What do you always / never do?", "ماذا تفعل دائمًا / لا تفعل أبدًا؟", "I always ___. I never ___."),
      ("Are you free at the weekend?", "هل أنت فاضي في نهاية الأسبوع؟", "On weekdays I ___. At the weekend I ___.")],
challenge=("Describe your whole day from morning to night in 60 seconds. Use times.", "صِف يومك كله من الصباح إلى الليل في 60 ثانية. استخدم الأوقات.")),

# ─────────────────────────────────────────────── 3
dict(id="dates", icon="📅", title="Dates and plans", ar="التواريخ والمواعيد",
goals=[("I can say the months and dates.", "أستطيع أن أقول الشهور والتواريخ."),
       ("I can talk about birthdays and holidays.", "أستطيع أن أتكلم عن أعياد الميلاد والإجازات."),
       ("I can make an appointment.", "أستطيع أن أحجز موعدًا.")],
words="""
❄️ | January | يناير | My birthday is in January.
💌 | February | فبراير | February is a short month.
🌱 | March | مارس | The weather is nice in March.
🌧️ | April | أبريل | I travel in April.
🌼 | May | مايو | The exam is in May.
☀️ | June | يونيو | School finishes in June.
🔥 | July | يوليو | July is very hot.
🏖️ | August | أغسطس | We go to Abha in August.
🎒 | September | سبتمبر | School starts in September.
🍂 | October | أكتوبر | My brother was born in October.
🌫️ | November | نوفمبر | It rains in November.
🎄 | December | ديسمبر | December is the last month.
🥇 | first | الأول | Today is the first of May.
🥈 | second | الثاني | My son is in second grade.
🥉 | third | الثالث | We live on the third floor.
4️⃣ | fourth | الرابع | It's my fourth year here.
5️⃣ | fifth | الخامس | Her birthday is on the fifth of June.
🔟 | tenth | العاشر | The meeting is on the tenth.
- | twelfth | الثاني عشر | December is the twelfth month.
- | twenty-first | الحادي والعشرون | The party is on the twenty-first.
🗓️ | week | أسبوع | I work five days a week.
📆 | month | شهر | I pay the rent every month.
🎆 | year | سنة | I'm learning English this year.
📅 | date | تاريخ | What's the date today?
🎂 | birthday | عيد ميلاد | When is your birthday?
🌴 | holiday | إجازة | We have a holiday in summer.
🗒️ | appointment | موعد | I have an appointment at ten.
🌙 | Ramadan | رمضان | We visit family in Ramadan.
🎉 | Eid | العيد | Eid Mubarak! Happy Eid!
⏭️ | next | القادم | See you next week.
⏮️ | last | الماضي | I was in Dubai last month.
🍂 | season | فصل (من السنة) | Winter is my favourite season.
🥳 | party | حفلة | Come to my party on Thursday.
✉️ | invite | يدعو | I invite my friends to dinner.
🎊 | celebrate | يحتفل | We celebrate Eid with family.
📝 | plan | خطة؛ يخطط | What's your plan for the weekend?
🔜 | soon | قريبًا | See you soon!
⌚ | on time | في الوقت المحدد | Please come on time.
🔁 | every year | كل سنة | We go to Makkah every year.
💭 | remember | يتذكّر | I remember her birthday.
""",
partners="""
on the fifth of May | في الخامس من مايو
in January | في يناير
next week | الأسبوع القادم
last month | الشهر الماضي
make an appointment | يحجز موعدًا
have a party | يقيم حفلة
Happy birthday! | عيد ميلاد سعيد!
Eid Mubarak! | عيد مبارك!
""",
grammar=dict(title="in, on, at for time", ar="نستخدم in مع الشهور والفصول والسنوات، و on مع الأيام والتواريخ، و at مع الساعة. ولا نضع حرفًا قبل next و last: next week وليس in next week.",
rows=[("in", "months, seasons, years", "in March · in summer · in 2027"), ("on", "days and dates", "on Monday · on the 5th of May"),
      ("at", "clock times", "at 7:30 · at noon · at midnight"), ("no word", "next / last / this", "next week · last year")],
practice="""
My birthday is ___ April. | in
The meeting is ___ Sunday. | on
Come ___ eight o'clock. | at
I was in Dubai ___ month. | last
We travel ___ summer. | in
"""),
say="""
My birthday is on the twelfth of March. | عيد ميلادي في الثاني عشر من مارس.
Today is Tuesday, the first of October. | اليوم الثلاثاء، الأول من أكتوبر.
I have a doctor's appointment next week. | عندي موعد مع الطبيب الأسبوع القادم.
We celebrate Eid with the whole family. | نحتفل بالعيد مع العائلة كلها.
I'm free on Thursday at seven. | أنا فاضي يوم الخميس الساعة السابعة.
Winter is my favourite season. | الشتاء فصلي المفضل.
""",
dialog="""
A | Hello, I'd like to make an appointment, please. | مرحبًا، أريد أن أحجز موعدًا من فضلك.
B | Sure. Is Monday the fifth OK? | بالتأكيد. هل يناسبك الإثنين الخامس؟
A | Sorry, I'm busy on Monday. What about Tuesday? | آسف، أنا مشغول يوم الإثنين. ماذا عن الثلاثاء؟
B | Tuesday the sixth at half past ten? | الثلاثاء السادس الساعة العاشرة والنصف؟
A | Perfect. Thank you. | ممتاز. شكرًا لك.
B | You're welcome. Please come on time. | العفو. من فضلك احضر في الوقت المحدد.
""",
talk=[("When is your birthday?", "متى عيد ميلادك؟", "My birthday is on the ___ of ___."),
      ("What's your favourite month or season? Why?", "ما شهرك أو فصلك المفضل؟ ولماذا؟", "My favourite ___ is ___ because ___."),
      ("What do you do in Ramadan and Eid?", "ماذا تفعل في رمضان والعيد؟", "In Ramadan I ___. At Eid we ___."),
      ("What's your plan for next week?", "ما خطتك للأسبوع القادم?", "Next week I ___.")],
challenge=("Talk for 60 seconds about your favourite time of the year and what you do then.", "تكلّم لمدة 60 ثانية عن وقتك المفضل في السنة وماذا تفعل فيه.")),

# ─────────────────────────────────────────────── 4
dict(id="home", icon="🏠", title="At home", ar="في البيت",
goals=[("I can describe my home.", "أستطيع أن أصف بيتي."),
       ("I can say where things are.", "أستطيع أن أقول أين توجد الأشياء."),
       ("I can talk about housework.", "أستطيع أن أتكلم عن أعمال البيت.")],
words="""
🛋️ | living room | غرفة المعيشة | We watch TV in the living room.
🛏️ | bedroom | غرفة نوم | Our flat has three bedrooms.
🌳 | garden | حديقة | There's a small garden behind the house.
🏠 | roof | سطح | We sit on the roof in winter.
🪜 | stairs | درج | The stairs are next to the kitchen.
🟫 | floor | أرضية؛ طابق | The keys are on the floor.
🧱 | wall | جدار | There's a photo on the wall.
🪑 | table | طاولة | Put the plates on the table.
🗄️ | cupboard | خزانة | The cups are in the cupboard.
📚 | shelf | رف | My books are on the shelf.
🟥 | carpet | سجادة | We have a red carpet in the living room.
🪟 | curtain | ستارة | Close the curtains, please.
💡 | lamp | مصباح | There's a lamp next to the bed.
🧊 | fridge | ثلاجة | The milk is in the fridge.
🔥 | oven | فرن | The bread is in the oven.
🚰 | sink | مغسلة، حوض | The dishes are in the sink.
🧺 | washing machine | غسالة | The washing machine is in the bathroom.
❄️ | air conditioner | مكيّف | Turn on the air conditioner, please.
🧻 | towel | منشفة | Can I have a clean towel?
🛌 | pillow | مخدة | I need a soft pillow.
🧣 | blanket | بطانية | It's cold. Take a blanket.
🚽 | toilet | دورة مياه | Where's the toilet?
🏢 | flat | شقة | I live in a small flat.
🏡 | villa | فيلا | My uncle lives in a big villa.
🏬 | building | مبنى، عمارة | Our building has ten floors.
⬆️ | upstairs | في الطابق العلوي | The bedrooms are upstairs.
⬇️ | downstairs | في الطابق السفلي | The kitchen is downstairs.
↔️ | next to | بجانب | The sofa is next to the window.
🔙 | behind | خلف | The garden is behind the house.
🔜 | in front of | أمام | The car is in front of the house.
⤵️ | under | تحت | The cat is under the table.
↕️ | between | بين | The lamp is between the bed and the door.
✨ | tidy | مرتّب | My room is always tidy.
🌀 | messy | غير مرتّب | My brother's room is messy.
🍽️ | wash the dishes | يغسل الصحون | I wash the dishes after dinner.
🛏️ | make the bed | يرتّب السرير | I make the bed every morning.
🧹 | vacuum | يكنس بالمكنسة الكهربائية | I vacuum the carpet on Saturday.
👕 | iron | يكوي | I iron my shirts on Sunday night.
💵 | rent | إيجار؛ يستأجر | The rent is 3,000 riyals a month.
🔑 | own | يملك | We own our house.
""",
partners="""
turn on the light | يشغّل النور
turn off the TV | يطفئ التلفاز
do the housework | يقوم بأعمال البيت
on the second floor | في الطابق الثاني
a two-bedroom flat | شقة بغرفتي نوم
make the bed | يرتّب السرير
next to the window | بجانب النافذة
pay the rent | يدفع الإيجار
""",
grammar=dict(title="There is / There are + place", ar="نستخدم There is مع المفرد و There are مع الجمع لنقول إن الشيء موجود. وفي السؤال: Is there…? / Are there…؟ ثم نستخدم حروف المكان: in, on, under, next to, behind, between.",
rows=[("One thing", "There is (There's) a…", "There's a lamp next to the bed."), ("Many things", "There are + plural", "There are two bedrooms upstairs."),
      ("Negative", "There isn't / There aren't", "There isn't a garden."), ("Question", "Is there…? / Are there…?", "Is there a fridge in the kitchen?")],
practice="""
There ___ three bedrooms in our flat. | are
There ___ a TV in the living room. | is
___ there a garden behind the house? | Is
The cat is ___ the table. You can see it on the floor. | under
There ___ any towels in the bathroom. | aren't
"""),
say="""
I live in a flat on the third floor. | أسكن في شقة في الطابق الثالث.
There are three bedrooms and two bathrooms. | فيها ثلاث غرف نوم ودورتا مياه.
My favourite room is the living room. | غرفتي المفضلة هي غرفة المعيشة.
There's a big sofa in front of the TV. | توجد كنبة كبيرة أمام التلفاز.
I make my bed every morning. | أرتّب سريري كل صباح.
My room is usually tidy. | غرفتي عادةً مرتّبة.
""",
dialog="""
A | Do you live in a house or a flat? | هل تسكن في بيت أم شقة؟
B | A flat. It's on the second floor. | في شقة. في الطابق الثاني.
A | How many bedrooms are there? | كم غرفة نوم فيها؟
B | There are three, and there's a big living room. | فيها ثلاث، وفيها غرفة معيشة كبيرة.
A | Is there a garden? | هل توجد حديقة؟
B | No, there isn't, but there's a nice roof. | لا، لكن يوجد سطح جميل.
""",
talk=[("Describe your home.", "صِف بيتك.", "I live in a ___. There are ___ rooms."),
      ("What's in your bedroom?", "ماذا يوجد في غرفة نومك؟", "There's a ___ next to the ___."),
      ("Which housework do you do?", "ما أعمال البيت التي تقوم بها؟", "I ___. I never ___."),
      ("What's your favourite room? Why?", "ما غرفتك المفضلة؟ ولماذا؟", "My favourite room is ___ because ___.")],
challenge=("Give a 60-second tour of your home. Say what is in each room.", "قدّم جولة مدتها 60 ثانية في بيتك. قل ماذا يوجد في كل غرفة.")),

# ─────────────────────────────────────────────── 5
dict(id="eating", icon="🍽️", title="Eating out", ar="الأكل في المطعم",
goals=[("I can order food and drinks.", "أستطيع أن أطلب الأكل والمشروبات."),
       ("I can talk about food I like.", "أستطيع أن أتكلم عن الأكل الذي أحبه."),
       ("I can ask for the bill.", "أستطيع أن أطلب الحساب.")],
words="""
📜 | menu | قائمة الطعام | Can I see the menu, please?
📝 | order | يطلب؛ طلب | Are you ready to order?
🧑‍🍳 | waiter | نادل | The waiter is very friendly.
🧾 | bill | الحساب، الفاتورة | Can we have the bill, please?
🍰 | dessert | حلى | What's for dessert?
🍦 | ice cream | آيس كريم | I'd like chocolate ice cream.
🌴 | dates | تمر | We eat dates with Arabic coffee.
🥄 | spoon | ملعقة | Can I have a spoon, please?
🔪 | knife | سكين | This knife isn't clean.
🍽️ | plate | صحن | Put the rice on a big plate.
☕ | cup | فنجان، كوب | A cup of tea, please.
🥛 | glass | كأس (زجاج) | A glass of water, please.
🍼 | bottle | قارورة | A bottle of water costs two riyals.
🧂 | salt | ملح | Can you pass the salt?
🍬 | sugar | سكر | No sugar, thanks.
🫒 | oil | زيت | Cook the onion in a little oil.
🧈 | butter | زبدة | Bread and butter, please.
🍯 | honey | عسل | I have honey for breakfast.
🥣 | yoghurt | زبادي | I eat yoghurt every day.
🫘 | beans | فول، فاصوليا | We have beans on Friday morning.
🐑 | lamb | لحم ضأن | Kabsa with lamb is my favourite.
🥩 | beef | لحم بقر | I don't eat beef.
🍔 | burger | برجر | Two burgers, please.
🍟 | fries | بطاطس مقلية | Do you want fries with that?
🌶️ | spicy | حار (طعم) | This food is very spicy.
🍭 | sweet | حلو | The tea is too sweet.
🧂 | salty | مالح | The soup is a bit salty.
😋 | delicious | لذيذ | The food is delicious!
🥬 | fresh | طازج | The bread is fresh.
🫃 | full | شبعان | No more, thanks. I'm full.
🤏 | a little | قليل | A little sugar, please.
🧺 | a lot of | كثير من | There's a lot of rice.
🙏 | would like | يودّ، يريد (بأدب) | I would like a coffee, please.
🥡 | takeaway | طلب سفري | Is it for here or takeaway?
🥗 | vegetarian | نباتي | Do you have vegetarian food?
🍛 | kabsa | كبسة | My mother makes great kabsa.
🥖 | bakery | مخبز | There's a bakery near my house.
☕ | cafe | مقهى | Let's meet at the cafe.
🍴 | table for two | طاولة لشخصين | A table for two, please.
🧑‍🍳 | chef | طاهٍ، شيف | The chef is from Lebanon.
""",
partners="""
a cup of coffee | فنجان قهوة
a glass of water | كأس ماء
a bottle of juice | قارورة عصير
order food | يطلب الأكل
eat out | يأكل خارج البيت
pay the bill | يدفع الحساب
too spicy | حار جدًا
for here or takeaway | محلي أو سفري
""",
grammar=dict(title="some / any · would like", ar="نستخدم some في الجملة المثبتة، و any في النفي والسؤال. ولطلب شيء بأدب نقول I'd like (= I would like) بدل I want.",
rows=[("Positive", "some + noun", "I'd like some water."), ("Negative", "not any + noun", "There isn't any sugar."),
      ("Question", "any + noun?", "Do you have any dates?"), ("Polite order", "I'd like / Can I have…?", "Can I have the bill, please?")],
practice="""
I'd like ___ rice, please. | some
We don't have ___ juice today. | any
Do you have ___ vegetarian food? | any
___ I have a glass of water, please? | Can
I ___ like a coffee with no sugar. | would
"""),
say="""
A table for two, please. | طاولة لشخصين من فضلك.
Can I see the menu, please? | هل يمكن أن أرى قائمة الطعام؟
I'd like the chicken with rice. | أريد الدجاج مع الرز.
Not too spicy, please. | ليس حارًا جدًا من فضلك.
The food is delicious. Thank you! | الأكل لذيذ. شكرًا لك!
Can we have the bill, please? | هل يمكن أن نأخذ الحساب من فضلك؟
""",
dialog="""
A | Good evening. Are you ready to order? | مساء الخير. هل أنت جاهز للطلب؟
B | Yes. I'd like the lamb kabsa, please. | نعم. أريد كبسة لحم من فضلك.
A | Anything to drink? | هل تريد شيئًا تشربه؟
B | A bottle of water and some laban, please. | قارورة ماء وبعض اللبن من فضلك.
A | Would you like dessert? | هل تريد حلى؟
B | No, thanks. I'm full. Can I have the bill? | لا، شكرًا. أنا شبعان. ممكن الحساب؟
""",
talk=[("What do you usually eat for breakfast?", "ماذا تأكل عادةً في الفطور؟", "I usually have ___ and ___."),
      ("What's your favourite dish?", "ما طبقك المفضل؟", "My favourite dish is ___. It's ___."),
      ("Do you like spicy food?", "هل تحب الأكل الحار؟", "Yes, I love ___. / No, I don't like ___."),
      ("Order a meal at a restaurant.", "اطلب وجبة في مطعم.", "I'd like ___ and ___, please.")],
challenge=("Talk for 60 seconds about your favourite restaurant: where it is, what you order and why you like it.", "تكلّم لمدة 60 ثانية عن مطعمك المفضل: أين هو، وماذا تطلب، ولماذا تحبه.")),

# ─────────────────────────────────────────────── 6
dict(id="shopping", icon="🛍️", title="Shopping", ar="التسوّق",
goals=[("I can ask about prices and sizes.", "أستطيع أن أسأل عن الأسعار والمقاسات."),
       ("I can pay and ask for a receipt.", "أستطيع أن أدفع وأطلب الإيصال."),
       ("I can return or change something.", "أستطيع أن أرجع شيئًا أو أبدّله.")],
words="""
💵 | money | فلوس، مال | I don't have much money.
💴 | cash | نقدًا، كاش | Can I pay in cash?
💳 | card | بطاقة | I'll pay by card.
🏷️ | price | سعر | What's the price of this bag?
💲 | cost | يكلّف | How much does it cost?
💸 | pay | يدفع | Where do I pay?
🔖 | sale | تخفيضات | There's a big sale this week.
➗ | discount | خصم | Is there a discount?
🧾 | receipt | إيصال | Here's your receipt.
📏 | size | مقاس | What size are you?
👕 | medium | وسط | A medium, please.
🧥 | large | كبير (مقاس) | Do you have this in large?
👗 | try on | يجرّب (ملابس) | Can I try on this jacket?
🚪 | fitting room | غرفة القياس | The fitting room is over there.
🧍 | customer | زبون | The customer is waiting.
🧑‍💼 | cashier | محاسب، كاشير | Pay at the cashier.
🏬 | mall | مجمّع تجاري، مول | Let's go to the mall.
🧺 | market | سوق | I buy fruit at the market.
🪙 | change | الباقي؛ يبدّل | Here's your change.
🇸🇦 | riyal | ريال | It's fifty riyals.
🟢 | open | مفتوح | The shop is open until ten.
🔴 | closed | مغلق | The mall is closed on Friday morning.
↩️ | return | يُرجع | I want to return these shoes.
🎨 | colour | لون | Do you have it in another colour?
👛 | wallet | محفظة | I can't find my wallet.
👟 | pair | زوج | I need a new pair of shoes.
📈 | too big | كبير جدًا | These trousers are too big.
✅ | enough | كافٍ | I don't have enough money.
🔢 | how many | كم (للعدد) | How many do you want?
🤝 | sell | يبيع | Do you sell phone chargers?
🙋 | want | يريد | I want a black one.
❗ | need | يحتاج | I need a bigger size.
👆 | choose | يختار | It's hard to choose.
🌐 | online | عبر الإنترنت | I often shop online.
🚚 | deliver | يوصّل | Can you deliver it to my house?
🧍‍♂️🧍 | queue | طابور | There's a long queue at the cashier.
👖 | trousers | بنطلون | These trousers are cheap.
🥻 | abaya | عباءة | She wants a black abaya.
🧥 | thobe | ثوب | I need a white thobe for Eid.
🔌 | charger | شاحن | My phone charger is broken.
""",
partners="""
pay by card | يدفع بالبطاقة
pay in cash | يدفع نقدًا
try it on | يجرّبه
a pair of shoes | زوج أحذية
on sale | عليه تخفيض
go shopping | يذهب للتسوّق
in a bigger size | بمقاس أكبر
too expensive | غالٍ جدًا
""",
grammar=dict(title="How much / How many · this / these · too", ar="How much للسعر وللأشياء غير المعدودة، و How many للأشياء المعدودة. this للمفرد القريب و these للجمع القريب. too تعني «أكثر من اللازم»: too big = كبير جدًا (ولا يناسب).",
rows=[("Price", "How much is / are…?", "How much is this abaya?"), ("Number", "How many + plural?", "How many shirts do you want?"),
      ("Near", "this (one) / these (plural)", "These shoes are nice."), ("Problem", "too + adjective", "It's too small for me.")],
practice="""
How ___ is this watch? | much
How ___ bags do you need? | many
___ shoes are too small. | These
This jacket is ___ big. I need a medium. | too
How much ___ these trousers? | are
"""),
say="""
Excuse me, how much is this? | لو سمحت، كم سعر هذا؟
Can I try it on, please? | هل يمكن أن أجرّبه؟
It's too small. Do you have a large? | إنه صغير جدًا. هل عندكم مقاس كبير؟
Can I pay by card? | هل يمكن أن أدفع بالبطاقة؟
Is there a discount? | هل يوجد خصم؟
I'd like to return this. Here's the receipt. | أريد أن أرجع هذا. هذا هو الإيصال.
""",
dialog="""
A | Excuse me, how much is this jacket? | لو سمحت، كم سعر هذا الجاكيت؟
B | It's 250 riyals, but it's on sale today: 200. | سعره 250 ريالًا، لكن عليه تخفيض اليوم: 200.
A | Can I try it on? | هل يمكن أن أجرّبه؟
B | Of course. The fitting room is over there. | طبعًا. غرفة القياس هناك.
A | It's a bit too big. Do you have a medium? | إنه كبير قليلًا. هل عندكم مقاس وسط؟
B | Yes, here you are. You can pay at the cashier. | نعم، تفضّل. يمكنك الدفع عند المحاسب.
""",
talk=[("Where do you usually go shopping?", "أين تتسوّق عادةً؟", "I usually go to ___."),
      ("Do you shop online? What do you buy?", "هل تتسوّق عبر الإنترنت؟ ماذا تشتري؟", "I buy ___ online."),
      ("Describe something you bought last month.", "صِف شيئًا اشتريته الشهر الماضي.", "I bought a ___. It cost ___."),
      ("Do you pay in cash or by card?", "هل تدفع نقدًا أم بالبطاقة؟", "I usually pay ___.")],
challenge=("Act it out: you are in a shop. Ask about price, size and colour, then pay. 60 seconds.", "مثّل الموقف: أنت في محل. اسأل عن السعر والمقاس واللون ثم ادفع. 60 ثانية.")),

# ─────────────────────────────────────────────── 7
dict(id="city", icon="🗺️", title="In the city", ar="في المدينة",
goals=[("I can ask for and give directions.", "أستطيع أن أسأل عن الطريق وأدل عليه."),
       ("I can name places in a city.", "أستطيع أن أسمّي الأماكن في المدينة."),
       ("I can describe my neighbourhood.", "أستطيع أن أصف حيّي.")],
words="""
🛣️ | street | شارع | My house is on King Fahd Street.
📐 | corner | زاوية، ناصية | The bank is on the corner.
🚦 | traffic lights | إشارة المرور | Turn left at the traffic lights.
🌉 | bridge | جسر | Go over the bridge.
⛲ | square | ميدان، ساحة | The museum is in the main square.
🚸 | crossing | ممر مشاة | Cross at the crossing.
⬅️ | turn left | انعطف يسارًا | Turn left after the mosque.
➡️ | turn right | انعطف يمينًا | Turn right at the corner.
⬆️ | go straight on | امشِ على طول | Go straight on for two minutes.
🔄 | opposite | مقابل | The pharmacy is opposite the bank.
📍 | near | قريب من | Is there a cafe near here?
🔭 | far | بعيد | Is it far from here?
🗺️ | map | خريطة | Can you show me on the map?
📖 | library | مكتبة عامة | The library is quiet.
📮 | post office | مكتب البريد | Where's the post office?
🚓 | police station | مركز الشرطة | The police station is on this street.
🏋️ | gym | نادٍ رياضي | I go to the gym after work.
🎬 | cinema | سينما | Let's go to the cinema tonight.
⛽ | petrol station | محطة وقود | Is there a petrol station near here?
🅿️ | parking | موقف سيارات | There's free parking behind the mall.
🗼 | tower | برج | Kingdom Tower is very tall.
🏘️ | town | بلدة | I'm from a small town.
🏙️ | centre | وسط (المدينة) | We live in the city centre.
🏡 | neighbourhood | حيّ | My neighbourhood is quiet.
🛖 | village | قرية | My grandfather lives in a village.
🧭 | north | شمال | Tabuk is in the north.
🧭 | south | جنوب | Jazan is in the south.
🧭 | east | شرق | Dammam is in the east.
🧭 | west | غرب | Jeddah is in the west.
👥 | crowded | مزدحم | The market is crowded at night.
🌸 | beautiful | جميل | Abha is a beautiful city.
🏗️ | modern | حديث | Riyadh has many modern buildings.
⭐ | famous | مشهور | This restaurant is famous.
🚶 | visit | يزور | Visit the old town.
😕 | lost | تائه | Excuse me, I'm lost.
🛍️ | shopping centre | مركز تسوّق | There's a shopping centre near my house.
🚶‍♂️ | on foot | مشيًا على الأقدام | I go to the mosque on foot.
🚏 | bus stop | موقف الحافلة | The bus stop is in front of the school.
🏛️ | old town | البلدة القديمة | We walked in the old town.
🚗 | drive | يقود السيارة | I drive to work.
""",
partners="""
on the corner | على الزاوية
at the traffic lights | عند إشارة المرور
a five-minute walk | مشي خمس دقائق
in the city centre | في وسط المدينة
near here | قريب من هنا
on the left / right | على اليسار / اليمين
get lost | يضيع
take the second right | خذ ثاني يمين
""",
grammar=dict(title="Imperatives for directions", ar="عند الدلالة على الطريق نستخدم الفعل في بدايته بدون فاعل: Turn left. Go straight on. وللنفي نضيف Don't في البداية. وللسؤال بأدب نقول: Excuse me, where's…? أو How do I get to…?",
rows=[("Do", "verb + …", "Turn right at the bank."), ("Don't", "Don't + verb", "Don't take the bridge."),
      ("Ask", "Where's the…? / Is there a… near here?", "Is there a pharmacy near here?"), ("Ask the way", "How do I get to…?", "How do I get to the museum?")],
practice="""
___ left at the traffic lights. | Turn
Go ___ on for two minutes. | straight
___ cross here. Use the crossing. | Don't
How do I ___ to the station? | get
The bank is ___ the pharmacy, on the other side of the street. | opposite
"""),
say="""
Excuse me, is there a pharmacy near here? | لو سمحت، هل توجد صيدلية قريبة من هنا؟
Go straight on and turn left at the traffic lights. | امشِ على طول وانعطف يسارًا عند الإشارة.
It's on the corner, opposite the bank. | إنها على الزاوية مقابل البنك.
It's about a ten-minute walk. | المشي إليها حوالي عشر دقائق.
I live in a quiet neighbourhood in the north. | أسكن في حي هادئ في الشمال.
Sorry, I'm lost. Can you show me on the map? | آسف، أنا تائه. هل يمكن أن تريني على الخريطة؟
""",
dialog="""
A | Excuse me. How do I get to the museum? | لو سمحت. كيف أصل إلى المتحف؟
B | Go straight on, then turn right at the traffic lights. | امشِ على طول ثم انعطف يمينًا عند الإشارة.
A | Is it far? | هل هو بعيد؟
B | No, it's about a five-minute walk. | لا، حوالي خمس دقائق مشيًا.
A | Is it near the old town? | هل هو قريب من البلدة القديمة؟
B | Yes, it's opposite the main square. You can't miss it. | نعم، مقابل الميدان الرئيسي. لن تخطئه.
""",
talk=[("Describe your neighbourhood.", "صِف حيّك.", "My neighbourhood is ___. There's a ___ near my house."),
      ("How do you get from your home to the nearest shop?", "كيف تصل من بيتك إلى أقرب محل؟", "Go out of my house, turn ___ and ___."),
      ("What's a famous place in your city?", "ما مكان مشهور في مدينتك؟", "___ is famous. It's in the ___."),
      ("Do you like your city? Why?", "هل تحب مدينتك؟ لماذا؟", "I like it because ___.")],
challenge=("Give directions from your home to a mosque, shop or school. Then describe the area. 60 seconds.", "دلّ على الطريق من بيتك إلى مسجد أو محل أو مدرسة، ثم صِف المنطقة. 60 ثانية.")),

# ─────────────────────────────────────────────── 8
dict(id="travel", icon="✈️", title="Travel", ar="السفر",
goals=[("I can check in at the airport and a hotel.", "أستطيع أن أنهي إجراءات المطار والفندق."),
       ("I can book a ticket or a room.", "أستطيع أن أحجز تذكرة أو غرفة."),
       ("I can talk about places I want to visit.", "أستطيع أن أتكلم عن أماكن أريد زيارتها.")],
words="""
🛂 | passport | جواز السفر | Can I see your passport, please?
🎫 | ticket | تذكرة | I have a ticket to Cairo.
🛫 | flight | رحلة جوية | The flight is two hours long.
🚪 | gate | بوابة | Go to gate twelve.
🧳 | suitcase | حقيبة سفر | My suitcase is very heavy.
🛄 | luggage | أمتعة | How much luggage do you have?
🛬 | arrive | يصل | We arrive at ten in the evening.
🛫 | depart | يغادر (رحلة) | The plane departs at 6:40.
🎟️ | boarding pass | بطاقة صعود الطائرة | Here's your boarding pass.
✅ | check in | يسجّل الدخول (مطار/فندق) | We check in two hours before the flight.
💺 | seat | مقعد | Is this seat free?
🪟 | window seat | مقعد بجانب النافذة | I'd like a window seat.
🚶 | aisle | ممر | An aisle seat, please.
⏳ | delay | تأخير؛ يتأخر | There's a one-hour delay.
🛤️ | journey | رحلة (الطريق) | The journey takes six hours.
🧭 | trip | رحلة (قصيرة) | We had a great trip to AlUla.
📸 | tourist | سائح | There are many tourists in summer.
📄 | visa | تأشيرة | Do I need a visa?
🌐 | abroad | في الخارج | I want to study abroad.
📒 | booking | حجز | I have a booking for two nights.
🛎️ | reception | الاستقبال | Leave your key at reception.
🛏️ | single room | غرفة مفردة | A single room for one night, please.
🛏️🛏️ | double room | غرفة مزدوجة | We'd like a double room.
🛗 | lift | مصعد | The lift is on the left.
🏖️ | beach | شاطئ | Let's go to the beach.
⛰️ | mountain | جبل | We climbed the mountain.
🏜️ | desert | صحراء | We camp in the desert in winter.
🌊 | sea | بحر | The Red Sea is beautiful.
🏝️ | island | جزيرة | Farasan is an island.
🏞️ | river | نهر | There's a river in the city.
📷 | sightseeing | زيارة المعالم | We went sightseeing in Istanbul.
🎁 | souvenir | تذكار | I bought a souvenir for my mother.
🚙 | rent a car | يستأجر سيارة | We rent a car at the airport.
🧑‍✈️ | driver | سائق | The driver is waiting outside.
🔁 | return ticket | تذكرة ذهاب وعودة | A return ticket to Jeddah, please.
➡️ | one-way | ذهاب فقط | Is it one-way or return?
🎒 | pack | يحزم (الأمتعة) | I pack my suitcase the night before.
🌍 | world | العالم | I want to travel around the world.
🗽 | city break | رحلة قصيرة لمدينة | We need a city break.
🧳 | heavy | ثقيل | My bag is too heavy.
""",
partners="""
book a flight | يحجز رحلة
check in online | يسجّل عبر الإنترنت
miss the flight | تفوته الرحلة
a window seat | مقعد بجانب النافذة
go sightseeing | يزور المعالم
stay at a hotel | يقيم في فندق
two nights | ليلتان
Have a good trip! | رحلة سعيدة!
""",
grammar=dict(title="Can I…? / Could you…? (requests)", ar="لطلب شيء بأدب نستخدم Can I…? لنفسك، و Could you…? لتطلب من شخص أن يفعل شيئًا (Could أكثر أدبًا). ونجيب: Sure / Of course أو Sorry, you can't.",
rows=[("For me", "Can I + verb…?", "Can I have a window seat?"), ("For you", "Could you + verb…?", "Could you call a taxi, please?"),
      ("Yes", "Sure. / Of course.", "Of course. Here you are."), ("No", "Sorry, you can't. / I'm afraid…", "Sorry, the hotel is full.")],
practice="""
___ I see your passport, please? | Can
___ you help me with my suitcase? | Could
Can I ___ a double room, please? | have
Could you ___ me a taxi? | call
"Can I sit here?" "Of ___." | course
"""),
say="""
I'd like a return ticket to Jeddah, please. | أريد تذكرة ذهاب وعودة إلى جدة من فضلك.
Can I have a window seat? | هل يمكن أن آخذ مقعدًا بجانب النافذة؟
I have a booking for three nights. | عندي حجز لثلاث ليالٍ.
Could you call a taxi for me, please? | هل يمكن أن تطلب لي سيارة أجرة؟
The flight has a two-hour delay. | الرحلة متأخرة ساعتين.
I want to visit the mountains in the south. | أريد أن أزور الجبال في الجنوب.
""",
dialog="""
A | Good evening. I have a booking. My name is Turki Al-Otaibi. | مساء الخير. عندي حجز. اسمي تركي العتيبي.
B | Yes, a double room for two nights. Can I see your passport? | نعم، غرفة مزدوجة لليلتين. هل يمكن أن أرى جوازك؟
A | Here you are. What time is breakfast? | تفضّل. متى الفطور؟
B | From six to ten. Your room is on the fifth floor. | من السادسة إلى العاشرة. غرفتك في الطابق الخامس.
A | Could you help me with my luggage? | هل يمكن أن تساعدني في الأمتعة؟
B | Of course. The lift is on the left. Enjoy your stay! | طبعًا. المصعد على اليسار. نتمنى لك إقامة طيبة!
""",
talk=[("Where do you like to travel?", "أين تحب أن تسافر؟", "I like to travel to ___ because ___."),
      ("What do you pack for a trip?", "ماذا تحزم لرحلة؟", "I always pack ___ and ___."),
      ("Beach, mountain or desert? Why?", "شاطئ أم جبل أم صحراء؟ لماذا؟", "I prefer the ___ because ___."),
      ("Book a room at a hotel.", "احجز غرفة في فندق.", "I'd like a ___ room for ___ nights.")],
challenge=("Talk for 60 seconds about a place you want to visit: where, how, with whom, and what you want to do there.", "تكلّم لمدة 60 ثانية عن مكان تريد زيارته: أين، وكيف، ومع من، وماذا تريد أن تفعل هناك.")),

# ─────────────────────────────────────────────── 9
dict(id="work", icon="💼", title="Work and study", ar="العمل والدراسة",
goals=[("I can talk about my job or my studies.", "أستطيع أن أتكلم عن عملي أو دراستي."),
       ("I can say what other people do.", "أستطيع أن أقول ماذا يعمل الآخرون."),
       ("I can answer simple interview questions.", "أستطيع أن أجيب عن أسئلة مقابلة بسيطة.")],
words="""
💼 | job | وظيفة | What's your job?
🏢 | company | شركة | I work for a big company.
👔 | manager | مدير | My manager is very kind.
🧑‍💼 | boss | رئيس العمل | My boss is in a meeting.
💰 | salary | راتب | The salary is good.
🧑‍⚕️ | nurse | ممرض، ممرضة | My sister is a nurse.
⚖️ | lawyer | محامٍ | He's a lawyer in Riyadh.
🧮 | accountant | محاسب | She works as an accountant.
🎨 | designer | مصمم | I'm a graphic designer.
🛒 | shop assistant | بائع | He's a shop assistant in a mall.
🛎️ | receptionist | موظف استقبال | Ask the receptionist.
🎓 | university | جامعة | I study at King Saud University.
🏫 | college | كلية | My brother goes to college.
👩‍🏫 | class | فصل؛ حصة | My English class is at four.
📖 | lesson | درس | Today's lesson is about work.
📝 | exam | اختبار نهائي | I have an exam tomorrow.
✏️ | test | اختبار قصير | We have a test every week.
📚 | subject | مادة دراسية | What's your favourite subject?
➗ | maths | رياضيات | Maths is difficult for me.
🔬 | science | علوم | I love science.
🏺 | history | تاريخ | We study the history of Arabia.
🌍 | geography | جغرافيا | Geography is interesting.
🖌️ | art | فن | Art is my favourite subject.
🎓 | degree | شهادة جامعية | I have a degree in business.
👩‍🎓 | graduate | يتخرّج | I graduate next year.
🧠 | learn | يتعلّم | I want to learn English.
👨‍🏫 | teach | يدرّس | She teaches maths.
🔁 | practise | يتدرّب | Practise speaking every day.
💡 | understand | يفهم | I don't understand this word.
🤔 | forget | ينسى | Don't forget your homework.
❌ | mistake | خطأ | Everyone makes mistakes.
✅ | answer | إجابة؛ يجيب | What's the answer?
❓ | ask | يسأل | Can I ask a question?
🤝 | interview | مقابلة | I have a job interview on Monday.
🕓 | part-time | دوام جزئي | I have a part-time job.
🕘 | full-time | دوام كامل | She works full-time.
👴 | retired | متقاعد | My father is retired.
📊 | business | الأعمال، تجارة | I want to start my own business.
🧑‍🔧 | experience | خبرة | Do you have any experience?
🏆 | hard-working | مجتهد | She's very hard-working.
""",
partners="""
work for a company | يعمل لدى شركة
work as a nurse | يعمل ممرضًا
have an interview | عنده مقابلة
pass an exam | ينجح في اختبار
fail a test | يرسب في اختبار
make a mistake | يخطئ
get a job | يحصل على وظيفة
study hard | يدرس بجد
""",
grammar=dict(title="Present simple: he / she / it", ar="مع he / she / it نضيف s للفعل: she works، he teaches. وفي النفي نستخدم doesn't والفعل بدون s، وفي السؤال Does. انتبه: have تصبح has.",
rows=[("Positive", "he / she + verb-s", "She works in a hospital."), ("Negative", "doesn't + verb", "He doesn't work on Saturday."),
      ("Question", "Does he / she + verb…?", "Does your father work?"), ("Special", "have → has · go → goes · study → studies", "She studies law.")],
practice="""
My brother ___ (work) for a big company. | works
She ___ (teach) English at a school. | teaches
He ___ like his job. It's boring. | doesn't
___ your sister study at university? | Does
My father ___ (have) a small business. | has
"""),
say="""
I work as an accountant for a big company. | أعمل محاسبًا في شركة كبيرة.
I study business at university. | أدرس إدارة الأعمال في الجامعة.
My sister is a nurse. She works at night. | أختي ممرضة. تعمل في الليل.
I like my job because the people are nice. | أحب عملي لأن الناس لطيفون.
My favourite subject is history. | مادتي المفضلة التاريخ.
I'm learning English for my job. | أتعلم الإنجليزية من أجل عملي.
""",
dialog="""
A | So, tell me about yourself. | حدّثني عن نفسك.
B | I'm Hessa. I graduated in maths last year. | أنا حصة. تخرّجت في الرياضيات السنة الماضية.
A | Do you have any work experience? | هل عندك خبرة عمل؟
B | Yes. I have a part-time job. I teach children at a centre. | نعم. عندي وظيفة بدوام جزئي. أدرّس الأطفال في مركز.
A | Why do you want this job? | لماذا تريدين هذه الوظيفة؟
B | Because I'm hard-working and I love numbers. | لأني مجتهدة وأحب الأرقام.
""",
talk=[("What do you do? Do you work or study?", "ماذا تعمل؟ هل تعمل أم تدرس؟", "I work as a ___. / I study ___."),
      ("What does someone in your family do?", "ماذا يعمل أحد أفراد عائلتك؟", "My ___ is a ___. He / She ___."),
      ("What's your favourite subject or part of your job?", "ما مادتك المفضلة أو الجزء المفضل في عملك؟", "I like ___ because ___."),
      ("What job do you want in the future?", "ما الوظيفة التي تريدها في المستقبل؟", "I want to be a ___.")],
challenge=("Job interview: answer for 60 seconds. Who are you, what do you do, and why are you good at it?", "مقابلة عمل: أجب لمدة 60 ثانية. من أنت؟ وماذا تعمل؟ ولماذا أنت جيد فيه؟")),

# ─────────────────────────────────────────────── 10
dict(id="health", icon="🩺", title="Health", ar="الصحة",
goals=[("I can say what's wrong with me.", "أستطيع أن أقول ما الذي يؤلمني."),
       ("I can understand simple advice from a doctor.", "أستطيع أن أفهم نصيحة بسيطة من الطبيب."),
       ("I can talk about a healthy life.", "أستطيع أن أتكلم عن الحياة الصحية.")],
words="""
🤕 | headache | صداع | I have a headache.
🦷 | toothache | ألم أسنان | I've got a bad toothache.
🤢 | stomach ache | ألم في البطن | The child has a stomach ache.
🌡️ | fever | حمّى | He has a high fever.
😷 | cough | كحة؛ يكحّ | I have a bad cough.
🤧 | flu | إنفلونزا | She's at home with flu.
🗣️ | sore throat | التهاب الحلق | I have a sore throat.
🔙 | back | ظهر | My back hurts.
💪 | shoulder | كتف | My shoulder hurts.
🦵 | knee | رُكبة | I hurt my knee playing football.
🧣 | neck | رقبة | I have a pain in my neck.
☝️ | finger | إصبع | I cut my finger.
💊 | medicine | دواء | Take this medicine after meals.
💊 | pill | حبّة دواء | Take two pills a day.
📋 | prescription | وصفة طبية | You need a prescription for this.
🦷 | dentist | طبيب أسنان | I go to the dentist twice a year.
🏥 | clinic | عيادة | The clinic opens at eight.
🧑‍🦽 | patient | مريض (في المستشفى) | The patient is in room 12.
😣 | pain | ألم | I have a pain in my back.
🩹 | hurt | يؤلم | My leg hurts.
🛌 | rest | راحة؛ يرتاح | You need to rest.
🥗 | healthy | صحي | I try to eat healthy food.
🍩 | unhealthy | غير صحي | Fast food is unhealthy.
🏃 | exercise | رياضة؛ يمارس الرياضة | I exercise three times a week.
🥦 | diet | نظام غذائي | I'm on a diet.
💪 | fit | لائق بدنيًا | I want to get fit.
🤒 | feel | يشعر | I don't feel well.
👍 | better | أفضل | I feel better today.
👎 | worse | أسوأ | My cough is worse.
☝️ | should | يجب (نصيحة) | You should drink more water.
🚑 | ambulance | إسعاف | Call an ambulance!
🆘 | emergency | طوارئ | Go to the emergency room.
🥜 | allergy | حساسية | I have a nut allergy.
🌡️ | temperature | درجة الحرارة | Let me take your temperature.
🩸 | blood | دم | I need a blood test.
😪 | sleepy | نعسان | This medicine makes you sleepy.
✅ | check-up | فحص دوري | I have a check-up every year.
🧘 | stress | ضغط نفسي | Work gives me a lot of stress.
🚭 | smoke | يدخّن | Don't smoke. It's bad for you.
🍎 | vitamins | فيتامينات | Fruit has a lot of vitamins.
""",
partners="""
have a headache | عنده صداع
take medicine | يأخذ الدواء
see a doctor | يراجع طبيبًا
feel sick | يشعر بالغثيان أو المرض
get better | يتحسّن
go on a diet | يبدأ حمية
do exercise | يمارس الرياضة
a blood test | تحليل دم
""",
grammar=dict(title="have / has + problem · should / shouldn't", ar="لنقول ما يؤلمنا: I have a headache أو My back hurts. وللنصيحة نستخدم should والفعل بدون to: You should rest. والنفي shouldn't.",
rows=[("Problem", "I have a / My … hurts", "I have a cough. My knee hurts."), ("Advice +", "should + verb", "You should drink water."),
      ("Advice −", "shouldn't + verb", "You shouldn't eat sweets."), ("Ask", "What should I do?", "What should I do for a cold?")],
practice="""
I ___ a terrible headache. | have
My back ___. I can't sit for long. | hurts
You ___ go to the dentist. | should
You ___ drink cold water with a sore throat. | shouldn't
My son ___ a high fever. | has
"""),
say="""
I don't feel well. I have a fever and a cough. | لا أشعر أني بخير. عندي حمّى وكحة.
My knee hurts when I walk. | ركبتي تؤلمني عندما أمشي.
You should rest and drink a lot of water. | يجب أن ترتاح وتشرب ماءً كثيرًا.
Take one pill three times a day. | خذ حبة واحدة ثلاث مرات في اليوم.
I have an allergy to nuts. | عندي حساسية من المكسرات.
I exercise three times a week to stay fit. | أمارس الرياضة ثلاث مرات في الأسبوع لأبقى لائقًا.
""",
dialog="""
A | What's the matter? | ما المشكلة؟
B | I have a sore throat and a headache. | عندي التهاب في الحلق وصداع.
A | Do you have a temperature? | هل عندك حرارة؟
B | Yes, a little. I feel worse at night. | نعم، قليلًا. أشعر بسوء أكثر في الليل.
A | It's flu. You should rest and take this medicine. | إنها إنفلونزا. يجب أن ترتاح وتأخذ هذا الدواء.
B | Thank you, doctor. Should I stay at home? | شكرًا يا دكتور. هل يجب أن أبقى في البيت؟
""",
talk=[("What do you do when you have a cold?", "ماذا تفعل عندما يصيبك الزكام؟", "I ___ and I ___."),
      ("Is your lifestyle healthy?", "هل أسلوب حياتك صحي؟", "I eat ___. I exercise ___."),
      ("Give advice to a friend who is always tired.", "انصح صديقًا متعبًا دائمًا.", "You should ___. You shouldn't ___."),
      ("Tell a doctor what's wrong.", "قل للطبيب ما المشكلة.", "I have a ___. My ___ hurts.")],
challenge=("Role-play at the doctor: say what's wrong, when it started and ask for advice. 60 seconds.", "مثّل موقفًا عند الطبيب: قل ما المشكلة ومتى بدأت واطلب النصيحة. 60 ثانية.")),

# ─────────────────────────────────────────────── 11
dict(id="free", icon="⚽", title="Free time and sport", ar="وقت الفراغ والرياضة",
goals=[("I can talk about my hobbies.", "أستطيع أن أتكلم عن هواياتي."),
       ("I can say what I can and can't do.", "أستطيع أن أقول ما أستطيع وما لا أستطيع فعله."),
       ("I can invite someone and answer an invitation.", "أستطيع أن أدعو شخصًا وأرد على دعوة.")],
words="""
🎯 | hobby | هواية | My hobby is photography.
🏐 | volleyball | كرة طائرة | We play volleyball on the beach.
🏃 | jogging | الهرولة | I go jogging in the morning.
🥾 | hiking | المشي في الطبيعة | We go hiking in Abha.
🎣 | fishing | صيد السمك | My uncle loves fishing.
👥 | team | فريق | Which team do you support?
🧑‍🦱 | player | لاعب | He's a great player.
🏟️ | match | مباراة | The match starts at nine.
🏆 | win | يفوز | Our team always wins.
😞 | lose | يخسر | We lost the match.
🔢 | score | النتيجة؛ يسجّل | What's the score?
🥅 | goal | هدف | What a goal!
🧢 | coach | مدرّب | The coach is angry.
🏟️ | stadium | ملعب، استاد | The stadium is full.
📣 | fan | مشجّع | I'm a big fan of Al-Hilal.
♟️ | chess | شطرنج | Can you play chess?
🎲 | board game | لعبة لوحية | We play board games at night.
🧩 | puzzle | أحجية، لغز | I like puzzles.
🎨 | paint | يرسم بالألوان | She paints in her free time.
🎤 | sing | يغنّي | Can you sing?
🎸 | guitar | جيتار | He plays the guitar.
📹 | video | فيديو | I watch videos on my phone.
📺 | series | مسلسل | I'm watching a Korean series.
🎧 | podcast | بودكاست | I listen to podcasts in the car.
📱 | social media | وسائل التواصل | I spend two hours on social media.
🖼️ | post | منشور؛ ينشر | I post photos every day.
➕ | follow | يتابع | I follow a lot of chefs.
🚪 | go out | يخرج (للتنزه) | We go out on Thursday night.
🏠 | stay in | يبقى في البيت | I'm tired. Let's stay in.
😌 | relax | يسترخي | I relax at the weekend.
😃 | enjoy | يستمتع | I enjoy hiking.
🥱 | boring | ممل | This film is boring.
🤩 | interesting | ممتع، مثير للاهتمام | The book is very interesting.
🎢 | fun | ممتع | The trip was fun!
👍 | good at | ماهر في | I'm good at football.
🗓️ | once a week | مرة في الأسبوع | I go to the gym once a week.
🗓️ | twice a week | مرتين في الأسبوع | I play padel twice a week.
🎾 | padel | بادل | Padel is very popular now.
🐎 | horse riding | ركوب الخيل | I want to try horse riding.
🎮 | play online | يلعب عبر الإنترنت | My son plays online every night.
""",
partners="""
play football | يلعب كرة القدم
go jogging | يذهب للهرولة
watch a match | يشاهد مباراة
win a match | يفوز بمباراة
in my free time | في وقت فراغي
spend time with | يقضي وقتًا مع
I'm good at | أنا ماهر في
Do you want to come? | هل تريد أن تأتي؟
""",
grammar=dict(title="can / can't · like + -ing", ar="can للقدرة: I can swim. والنفي can't، والسؤال Can you…? والفعل بعدها بدون to. وبعد like / love / enjoy نضيف ing للفعل: I like reading.",
rows=[("Ability", "can + verb", "I can play chess."), ("No ability", "can't + verb", "I can't sing."),
      ("Question", "Can you + verb…?", "Can you swim?"), ("Likes", "like / love / enjoy + verb-ing", "I enjoy hiking.")],
practice="""
I ___ swim, but I'm not very good. | can
My son ___ ride a bike. He's only two. | can't
I love ___ (watch) football. | watching / to watch
___ you play the guitar? | Can
She enjoys ___ (paint). | painting
"""),
say="""
In my free time I like reading and jogging. | في وقت فراغي أحب القراءة والهرولة.
I play padel twice a week with my friends. | ألعب البادل مرتين في الأسبوع مع أصدقائي.
I'm a big fan of Al-Ittihad. | أنا مشجع كبير للاتحاد.
I can play chess, but I can't sing! | أستطيع لعب الشطرنج لكني لا أستطيع الغناء!
I spend too much time on social media. | أقضي وقتًا طويلًا جدًا على وسائل التواصل.
Do you want to watch the match with us? | هل تريد أن تشاهد المباراة معنا؟
""",
dialog="""
A | What do you do in your free time? | ماذا تفعل في وقت فراغك؟
B | I play football and I go hiking. And you? | ألعب كرة القدم وأذهب للمشي في الطبيعة. وأنت؟
A | I love board games. Can you play chess? | أحب الألعاب اللوحية. هل تعرف لعب الشطرنج؟
B | Yes, but I'm not very good at it. | نعم، لكني لست ماهرًا فيه.
A | Do you want to come to a chess night on Thursday? | هل تريد أن تأتي إلى ليلة شطرنج يوم الخميس؟
B | Sounds fun! What time? | يبدو ممتعًا! في أي ساعة؟
""",
talk=[("What do you do in your free time?", "ماذا تفعل في وقت فراغك؟", "In my free time I like ___ing."),
      ("What can you do well?", "ما الذي تجيده؟", "I can ___. I'm good at ___."),
      ("Which sport do you watch or play?", "ما الرياضة التي تشاهدها أو تلعبها؟", "I play ___ ___ a week."),
      ("Invite a friend to do something.", "ادعُ صديقًا لفعل شيء.", "Do you want to ___ on ___?")],
challenge=("Talk for 60 seconds about your favourite hobby: what it is, when and where you do it, and why you like it.", "تكلّم لمدة 60 ثانية عن هوايتك المفضلة: ما هي، ومتى وأين تمارسها، ولماذا تحبها.")),

# ─────────────────────────────────────────────── 12
dict(id="weekend", icon="🎉", title="Last weekend, next weekend", ar="الويكند الماضي والقادم",
goals=[("I can say what I did.", "أستطيع أن أقول ماذا فعلت."),
       ("I can say what I'm going to do.", "أستطيع أن أقول ماذا سأفعل."),
       ("I can tell a short story in order.", "أستطيع أن أروي قصة قصيرة بالترتيب.")],
words="""
⏮️ | was | كان (مفرد) | The weather was nice.
⏮️ | were | كانوا، كان (جمع) | We were at home.
🚶 | went | ذهب | I went to the beach.
🍽️ | had | تناول؛ كان عنده | I had lunch with my family.
👀 | saw | رأى | I saw a great film.
🍕 | ate | أكل | We ate pizza.
🏠 | came | جاء | My cousins came to visit.
🎁 | got | حصل على | I got a new phone.
🧁 | made | صنع | My sister made a cake.
🛍️ | bought | اشترى | I bought a new thobe.
🤝 | met | قابل | I met my friends at a cafe.
🏛️ | visited | زار | We visited the museum.
📺 | watched | شاهد | I watched the match.
⚽ | played | لعب | We played football.
🏡 | stayed | بقي | I stayed at home.
🍳 | cooked | طبخ | My father cooked dinner.
📞 | called | اتصل | I called my grandmother.
🌙 | last night | الليلة الماضية | I slept late last night.
📅 | this weekend | هذا الويكند | What are you doing this weekend?
🔜 | going to | سوف (خطة) | I'm going to visit my uncle.
🤞 | maybe | ربما | Maybe we'll go to the desert.
🙏 | hope | يأمل | I hope it's sunny.
➡️ | then | ثم | Then we went home.
⏭️ | after that | بعد ذلك | After that, we had dinner.
🏁 | finally | أخيرًا | Finally, we went to bed.
🕗 | later | لاحقًا | I'll call you later.
⏳ | at the moment | في الوقت الحالي | I'm busy at the moment.
🔴 | now | الآن | I'm at home now.
💭 | dream | حلم؛ يحلم | My dream is to visit Japan.
🔮 | future | المستقبل | What are your plans for the future?
👨‍👩‍👧 | together | معًا | We had lunch together.
🎊 | wedding | حفل زفاف | We went to a wedding on Thursday.
🏕️ | camp | يخيّم | We're going to camp in the desert.
🔥 | barbecue | شواء | We had a barbecue on the roof.
🛋️ | lazy | كسول | I had a lazy weekend.
🎢 | amazing | رائع جدًا | The trip was amazing.
😐 | OK | لا بأس، عادي | The film was OK.
🌄 | sunset | الغروب | We watched the sunset.
🚗 | drove | قاد السيارة | We drove to Taif.
🏖️ | spent | قضى | We spent the day at the beach.
""",
partners="""
last weekend | الويكند الماضي
have a great time | يقضي وقتًا رائعًا
go to a wedding | يحضر زواجًا
spend the day | يقضي اليوم
stay up late | يسهر
next weekend | الويكند القادم
I'm going to | سوف (لدي خطة)
How was your weekend? | كيف كان الويكند؟
""",
grammar=dict(title="Past simple · going to", ar="للماضي نضيف ed لأغلب الأفعال: watch → watched. وبعض الأفعال شاذة: go → went، have → had. النفي didn't والفعل بصيغته الأصلية. وللخطط المستقبلية نستخدم am / is / are going to + الفعل.",
rows=[("Regular", "verb + ed", "I watched a film."), ("Irregular", "go → went · eat → ate · buy → bought", "We went to Taif."),
      ("Negative / Question", "didn't + verb · Did you + verb?", "Did you go out? No, I didn't."), ("Plan", "am / is / are going to + verb", "I'm going to visit my uncle.")],
practice="""
Last Friday we ___ (go) to the beach. | went
I ___ (watch) the match with my brother. | watched
I ___ go out. I stayed at home. | didn't
___ you have a good weekend? | Did
Next weekend I'm going ___ visit my grandmother. | to
"""),
say="""
How was your weekend? | كيف كان الويكند؟
It was great. We went to the desert. | كان رائعًا. ذهبنا إلى البر.
On Friday I met my friends, and then we had dinner together. | يوم الجمعة قابلت أصدقائي ثم تعشّينا معًا.
I didn't do much. I stayed at home and relaxed. | لم أفعل الكثير. بقيت في البيت واسترحت.
Next weekend I'm going to visit my cousins in Taif. | الويكند القادم سوف أزور أقاربي في الطائف.
My dream is to travel around the world. | حلمي أن أسافر حول العالم.
""",
dialog="""
A | How was your weekend? | كيف كان الويكند؟
B | Amazing! We went camping in the desert. | رائع! خيّمنا في البر.
A | Really? What did you do there? | صحيح؟ ماذا فعلتم هناك؟
B | We had a barbecue and watched the sunset. And you? | شوينا وشاهدنا الغروب. وأنت؟
A | I stayed in. I was tired. But next weekend I'm going to go hiking. | بقيت في البيت. كنت متعبًا. لكن الويكند القادم سأذهب للمشي في الطبيعة.
B | That sounds fun. Have a great time! | يبدو ممتعًا. استمتع بوقتك!
""",
talk=[("What did you do last weekend?", "ماذا فعلت الويكند الماضي؟", "On Friday I ___. Then I ___."),
      ("What was the best day of last year?", "ما أفضل يوم في السنة الماضية؟", "The best day was when I ___."),
      ("What are you going to do next weekend?", "ماذا ستفعل الويكند القادم؟", "I'm going to ___."),
      ("What's your dream for the future?", "ما حلمك للمستقبل؟", "My dream is to ___.")],
challenge=("Tell the story of your best weekend this year in order: first, then, after that, finally. 60 seconds.", "احكِ قصة أفضل ويكند هذه السنة بالترتيب: first, then, after that, finally. 60 ثانية.")),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | noon | Saudi, Egyptian, Jordanian | nationalities
1 | midnight | January, March, October | months
1 | classmate | breakfast, lunch, dinner | meals
1 | birthday | always, usually, often | how often
2 | dessert | fridge, oven, washing machine | machines in the home
2 | cashier | spoon, knife, plate | things for eating with or from
2 | villa | spicy, sweet, salty | tastes
2 | honey | trousers, abaya, thobe | clothes
3 | passport | north, south, east | directions
3 | library | nurse, lawyer, accountant | jobs
3 | delay | maths, science, history | school subjects
3 | manager | beach, mountain, island | places in nature
4 | chess | headache, toothache, fever | health problems
4 | medicine | volleyball, jogging, hiking | sports
4 | enjoy | went, saw, ate | past simple verbs
4 | podcast | shoulder, neck, finger | parts of the body
"""
