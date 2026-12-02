"""Balbal Book 6 · Advanced (Stage 6, B2 → C1). Single source for build_level.py.

Same format as book5.py (arabic="none": only word meanings are printed in Arabic; goals, say,
dialog, talk and challenge carry "-", and each grammar box has an English note in `en`).

Topics follow the platform's Stage 6 General English units (content/general/stage6.ts): science
and doubt, money and choices, language and identity, health and society, architecture and space,
risk and decisions, history and memory, work and automation, conservation and creativity, plus
power and society and academic English. Words from the Academic Word List (Coxhead) run through
every unit, for IELTS Writing and Speaking at Band 7. Grammar moves from B2 to C1: hedging,
inversion, participle clauses, advanced passives and nominalisation, complex noun phrases,
conditionals without if, narrative tenses, the future in the past, the subjunctive, emphasis,
ellipsis and substitution, and academic register.
"""

BOOK = {
    "n": 6, "level": "C1", "stage": "Stage 6 · B2 → C1", "title": "Advanced",
    "title_ar": "المستوى المتقدّم", "arabic": "none", "prev_words": 4354,
    "audio_path": "/books/b6",  # audio page on the site; QR codes open <site>/books/b6#<unit>.<n>
    "cover_pics": ["🔬", "💰", "🗣️", "🏥", "🏛️", "🎲", "📜", "🤖", "🐆", "🎨", "⚖️", "🎓"],
    "promise": "Twelve units for C1: about 1,000 new words with the Academic Word List, advanced grammar for precise ideas, and IELTS speaking at Band 7 in every unit.",
    "promise_ar": "اثنتا عشرة وحدة لمستوى C1: نحو 1,000 كلمة جديدة مع قائمة الكلمات الأكاديمية، وقواعد متقدمة للتعبير الدقيق، ومحادثة آيلتس بمستوى 7 في كل وحدة.",
    "outcomes": [
        ("🧠", "Discuss abstract and academic topics with precision", "تناقش المواضيع المجرّدة والأكاديمية بدقة"),
        ("✍️", "Use academic vocabulary for IELTS Writing and Speaking", "تستخدم المفردات الأكاديمية في كتابة ومحادثة الآيلتس"),
        ("🎯", "Sound natural and flexible at Band 7", "تتكلم بطبيعية ومرونة بمستوى 7"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="science", icon="🔬", title="Science and doubt", ar="العلم والشك",
goals=[("I can discuss how science works and why people doubt it.", "-"),
       ("I can hedge my claims: it appears that, tends to, it could be argued.", "-"),
       ("I can evaluate evidence and sources critically.", "-")],
words="""
🔬 | empirical | تجريبي، قائم على الملاحظة | We need empirical evidence.
🧪 | methodology | المنهجية | The methodology was flawed.
📊 | sample size | حجم العيّنة | The sample size was too small.
🎲 | random | عشوائي | Participants were chosen at random.
🧑‍🤝‍🧑 | participant | مشارك | Each participant answered twenty questions.
🧪 | control group | المجموعة الضابطة | The control group received no treatment.
🔁 | replicate | يكرّر (تجربة) | Other scientists failed to replicate the results.
🔁 | replication | تكرار التجربة | Replication is the heart of science.
📈 | correlation | ارتباط | There's a correlation between sleep and grades.
➡️ | causation | السببية | Correlation is not causation.
🧮 | variable | متغيّر | Age was an important variable.
📉 | margin of error | هامش الخطأ | The margin of error is 3%.
✅ | validity | الصلاحية، السلامة المنهجية | The validity of the test was questioned.
🔁 | reliability | الموثوقية | We checked the reliability of the data.
⚖️ | objectivity | الموضوعية | Objectivity is hard to achieve.
🧠 | assumption | افتراض | The study is based on a false assumption.
🧩 | assume | يفترض | Don't assume that the data is correct.
💡 | hypothesise | يفترض (علميًا) | They hypothesise that the drug works.
🔍 | inquiry | تحقيق، استقصاء | The inquiry took two years.
📑 | peer review | مراجعة الأقران | The paper passed peer review.
📚 | academic journal | مجلة علمية محكّمة | It was published in an academic journal.
🧾 | findings | النتائج (البحثية) | The findings were surprising.
📊 | analyse | يحلّل | We analysed the data carefully. Let's analyse it again.
🧮 | analysis | تحليل | The analysis took six months.
🔢 | quantitative | كمّي | It's a quantitative study.
💬 | qualitative | نوعي | Interviews give qualitative data.
🧠 | conclusive | قاطع، حاسم | The evidence isn't conclusive.
❓ | inconclusive | غير حاسم | The results were inconclusive.
🧱 | rigorous | دقيق وصارم | It was a rigorous study.
🙅 | flawed | معيب | The study was flawed.
🎯 | confirmation bias | التحيّز التأكيدي | Confirmation bias affects everyone.
💸 | conflict of interest | تضارب المصالح | The researchers had a conflict of interest.
🏭 | funded by | مموّل من | The study was funded by a sugar company.
🧐 | sceptical | متشكّك | I'm sceptical about that claim.
🤔 | scepticism | التشكيك | Healthy scepticism is part of science.
🙅 | denial | الإنكار | Climate denial is still common.
🕵️ | pseudoscience | العلم الزائف | Astrology is pseudoscience.
🔮 | superstition | خرافة | It's just a superstition.
💊 | placebo | دواء وهمي | Some patients got a placebo.
🧠 | placebo effect | تأثير الدواء الوهمي | The placebo effect is powerful.
🧾 | anecdotal | قائم على حكايات شخصية | That's anecdotal evidence.
📣 | misconception | فكرة خاطئة شائعة | It's a common misconception.
🔁 | debunk | يدحض | It's easy to debunk that myth.
🧾 | myth | خرافة، أسطورة | It's a myth that we use 10% of our brain.
🧠 | overwhelming majority | الغالبية الساحقة | The overwhelming majority of scientists agree.
⚖️ | contest | يطعن في | Few experts contest the findings.
🧩 | paradigm | نموذج فكري | It was a paradigm shift.
🔭 | phenomenon | ظاهرة | It's a natural phenomenon.
🧬 | mechanism | آلية | We don't know the mechanism yet.
📐 | model | نموذج | The climate model predicts warming.
🔮 | projection | إسقاط، توقّع | The projection shows a rise.
📈 | upward trend | اتجاه تصاعدي | There's an upward trend in temperatures.
🧾 | interpret | يفسّر | How do you interpret the data?
🧠 | interpretation | تفسير | There's another interpretation.
🧪 | experimental | تجريبي | The drug is still experimental.
🧫 | in the lab | في المختبر | It worked in the lab, but not in real life.
🔁 | trial | تجربة سريرية | The trial lasted two years.
⚠️ | limitation | قيد، حدّ | Every study has limitations. One limitation is the sample.
🔍 | scrutiny | تدقيق | The claims don't stand up to scrutiny.
🧠 | critical | نقدي | Be critical of what you read.
🧾 | plausible | معقول، محتمل | It's a plausible explanation.
📚 | literature review | مراجعة الأدبيات | Start with a literature review.
🗣️ | citation | استشهاد مرجعي | Every citation must be checked.
🧾 | reference | مرجع | Add a reference for each fact.
🧑‍🔬 | landmark study | دراسة مفصلية | It was a landmark study.
🌐 | open access | وصول مفتوح | The paper is open access.
🏛️ | institution | مؤسسة | Every research institution needs funding.
🧑‍🏫 | expertise | خبرة متخصّصة | She has expertise in genetics.
🧠 | layperson | شخص غير متخصّص | Explain it for a layperson.
🗣️ | jargon | المصطلحات المتخصّصة | Avoid jargon.
🧠 | science communication | التواصل العلمي | Science communication builds trust.
😨 | fearmongering | إثارة المخاوف | That headline is fearmongering.
⚖️ | weigh the evidence | يوازن الأدلة | Weigh the evidence before you decide.
🧩 | draw conclusions | يستخلص استنتاجات | Don't draw conclusions too quickly.
🌀 | uncertainty | عدم اليقين | Science deals with uncertainty.
🔁 | tentative | مبدئي، غير نهائي | The results are tentative.
🤏 | to some extent | إلى حدّ ما | To some extent, it's true.
🧠 | it appears that | يبدو أن | It appears that the drug works.
📈 | tend to | يميل إلى | People tend to trust experts.
💬 | it could be argued | يمكن القول إن | It could be argued that the study is biased.
🔍 | there is some evidence | هناك بعض الأدلة | There is some evidence that coffee helps.
""",
partners="""
draw conclusions | يستخلص استنتاجات
weigh the evidence | يوازن الأدلة
a conflict of interest | تضارب المصالح
correlation is not causation | الارتباط ليس سببية
anecdotal evidence | أدلة قصصية
a scientific consensus | إجماع علمي
stand up to scrutiny | يصمد أمام التدقيق
to some extent | إلى حدّ ما
"""
,
grammar=dict(title="Hedging: sounding careful and academic", ar="-",
en="In academic English, avoid claims that are too strong. Use verbs: appear / seem / tend to (Coffee appears to reduce risk). Use modals: may, might, could (This could explain…). Use adverbs: possibly, arguably, largely. Use phrases: It could be argued that… / There is some evidence that… / To some extent… Compare: Sugar causes obesity (too strong) → Sugar may contribute to obesity (hedged).",
rows=[("Verbs", "appear to · seem to · tend to", "Students tend to sleep less before exams."), ("Modals", "may · might · could", "This may explain the results."),
      ("Phrases", "It could be argued that… · There is evidence that…", "It could be argued that the sample was too small."), ("Adverbs", "arguably · largely · to some extent", "The policy was largely successful.")],
practice="""
The drug ___ to reduce pain, but more research is needed. | appears
People ___ to believe what they already think. | tend
It ___ be argued that the study is biased. | could
There is some ___ that exercise improves memory. | evidence
To some ___, the results support the theory. | extent
"""),
say="""
Correlation is not causation, so we must be careful how we interpret the data. | -
It appears that the treatment works, but the sample size was small. | -
The findings haven't been replicated, so they're tentative. | -
It could be argued that the study had a conflict of interest. | -
There's a strong scientific consensus, although a few experts dispute it. | -
Healthy scepticism is part of science; denial isn't. | -
""",
dialog="""
A | Did you see the article saying coffee makes you live longer? | -
B | I did, but it's only a correlation. It doesn't prove causation. | -
A | So it's not true? | -
B | It may be true to some extent, but people who drink coffee tend to have other healthy habits. | -
A | Then why do newspapers say it so strongly? | -
B | Because "coffee may slightly reduce risk" isn't a great headline! | -
""",
talk=[("Do you trust scientists? Why?", "-", "I tend to trust ___ because ___."),
      ("Describe a health claim you've heard.", "-", "There is some evidence that ___, but ___."),
      ("Why do some people believe in pseudoscience?", "-", "It could be argued that ___."),
      ("How can ordinary people judge scientific claims?", "-", "They should ___ and be careful about ___.")],
challenge=("Talk for 60 seconds about a scientific claim in the news. Use hedging: say what the evidence suggests, its limitations, and how far you believe it.", "-"),
speaking=dict(
    part1=["Were you interested in science at school?", "Do you read about science news?",
           "Do you believe everything you read online?", "Which science would you like to know more about?"],
    part2=dict(topic="Describe a time when you changed your mind because of new information.",
               points=["what you believed before", "what the new information was", "where it came from", "and explain why it changed your mind"]),
    part3=["Why do some people distrust science?", "Should scientists speak more to the public?",
           "How can schools teach young people to think critically?"])),

# ─────────────────────────────────────────────── 2
dict(id="money", icon="💰", title="Money and choices", ar="المال والقرارات",
goals=[("I can discuss personal finance, the economy and financial decisions.", "-"),
       ("I can use inversion for emphasis: Never have I…, Not only…, Rarely…", "-"),
       ("I can argue about spending, saving and inequality.", "-")],
words="""
💰 | personal finance | المالية الشخصية | Schools should teach personal finance.
📊 | financial literacy | الثقافة المالية | Financial literacy prevents debt.
🧾 | budgeting | وضع الميزانية | Budgeting helps you save.
💳 | credit score | التصنيف الائتماني | A good credit score gets you a cheaper loan.
📈 | compound interest | الفائدة المركّبة | Compound interest makes savings grow.
🏦 | savings account | حساب توفير | I opened a savings account.
💹 | stock market | سوق الأسهم | The stock market fell today.
📈 | shares | أسهم | She bought shares in Aramco.
🧾 | dividend | أرباح الأسهم الموزّعة | The company pays a dividend twice a year.
🏦 | portfolio | محفظة استثمارية | Diversify your portfolio.
🧺 | diversify | ينوّع | Diversify your investments.
📉 | volatile | متقلّب | Crypto is very volatile.
🎲 | speculation | المضاربة | Speculation can lead to big losses.
🪙 | cryptocurrency | عملة رقمية | Is cryptocurrency a good investment?
🏠 | real estate | العقارات | Real estate is a safe investment.
💸 | asset | أصل (مالي) | A house is your biggest asset.
💳 | liability | التزام مالي | A car loan is a liability.
📊 | net worth | صافي الثروة | His net worth is a billion dollars.
💵 | disposable income | الدخل المتاح للإنفاق | Disposable income has fallen.
🧾 | expenditure | الإنفاق | Government expenditure rose.
📈 | revenue | الإيرادات | Oil revenue funds the budget.
🧮 | fiscal | مالي (حكومي) | The fiscal year starts in January.
🏛️ | economic policy | السياسة الاقتصادية | Economic policy affects jobs.
🏦 | central bank | البنك المركزي | The central bank raised interest rates.
📈 | interest rate | سعر الفائدة | The interest rate is high.
💹 | inflation rate | معدّل التضخّم | The inflation rate is 2%.
📉 | deflation | الانكماش | Deflation is rare.
🛒 | purchasing power | القوة الشرائية | Inflation reduces purchasing power.
💱 | currency peg | ربط العملة | The riyal has a currency peg to the dollar.
🛢️ | oil-dependent | معتمد على النفط | The economy was oil-dependent.
🔄 | economic diversification | التنويع الاقتصادي | Vision 2030 focuses on economic diversification.
🏭 | private sector growth | نمو القطاع الخاص | Private sector growth creates jobs.
📊 | GDP | الناتج المحلي الإجمالي | GDP grew by 4%.
📉 | downturn | تراجع اقتصادي | There was an economic downturn.
💥 | financial crisis | أزمة مالية | The 2008 financial crisis hit the world.
🎈 | bubble | فقاعة (اقتصادية) | The housing bubble burst.
💸 | bankrupt | مفلس | The company went bankrupt.
🧾 | bankruptcy | الإفلاس | Bankruptcy is a last resort.
💰 | wealth | الثروة | Wealth isn't everything.
⚖️ | wealth gap | فجوة الثروة | The wealth gap is growing.
💸 | redistribution | إعادة التوزيع | Taxes allow redistribution of wealth.
🧾 | income tax | ضريبة الدخل | There's no income tax in Saudi Arabia.
🧾 | sales tax | ضريبة المبيعات | Sales tax is added at the till.
🎁 | subsidy | دعم حكومي | The government removed the fuel subsidy.
🏠 | welfare | الرعاية الاجتماعية | Welfare supports poor families.
🧑‍🦳 | social security | الضمان الاجتماعي | Social security protects the elderly.
💼 | minimum wage | الحد الأدنى للأجور | Should there be a minimum wage?
💸 | living wage | أجر كافٍ للمعيشة | Everyone deserves a living wage.
🧠 | materialistic | مادّي | Society has become materialistic.
🛍️ | conspicuous consumption | الاستهلاك التفاخري | Conspicuous consumption shows off wealth.
🧘 | frugal | مقتصد | My grandparents were very frugal.
💸 | extravagant | مسرف | It was an extravagant wedding.
🙏 | thrifty | مدبّر | A thrifty person saves money.
💳 | splurge | ينفق ببذخ | I splurged on a new phone. I rarely splurge.
💸 | squander | يبدّد | He squandered his inheritance. Don't squander your savings.
🏦 | inheritance | ميراث | She received a large inheritance.
💰 | windfall | مكسب مفاجئ | The bonus was a nice windfall.
🎲 | gamble | يقامر، مقامرة | Investing in start-ups is a gamble.
⚖️ | risk-averse | يتجنّب المخاطرة | I'm very risk-averse with money.
🎯 | long-term investment | استثمار طويل المدى | Property is a long-term investment.
💸 | short-term gain | مكسب قصير المدى | Don't chase short-term gain.
🧠 | delayed gratification | تأجيل الإشباع | Delayed gratification leads to success.
🧾 | opportunity cost | تكلفة الفرصة البديلة | Every choice has an opportunity cost.
🧠 | behavioural economics | الاقتصاد السلوكي | Behavioural economics studies real decisions.
🎯 | incentive | حافز | Tax breaks are an incentive to invest.
🙅 | disincentive | مثبّط | High taxes are a disincentive.
🧑‍💼 | financial adviser | مستشار مالي | Talk to a financial adviser.
🧾 | pension fund | صندوق تقاعد | My pension fund grew this year.
🏠 | mortgage repayments | أقساط الرهن | Mortgage repayments take half my salary.
💳 | credit card debt | دين البطاقة الائتمانية | Credit card debt is expensive.
💸 | debt-free | خالٍ من الديون | It feels great to be debt-free.
🧾 | cost-benefit analysis | تحليل التكلفة والعائد | Do a cost-benefit analysis first.
🧮 | affordability | القدرة على تحمّل التكلفة | Housing affordability is a big issue.
💰 | affluent | ثري، ميسور | It's an affluent neighbourhood.
🏚️ | deprived | محروم، فقير | It's a deprived area.
🧑‍🤝‍🧑 | socio-economic | اجتماعي اقتصادي | Socio-economic background affects education.
💡 | financial independence | الاستقلال المالي | Financial independence takes discipline.
🔁 | never have I | لم يسبق لي أبدًا (بالتقديم) | Never have I seen prices so high.
➕ | not only | ليس فقط (بالتقديم) | Not only did he save money, but he also invested it.
🌙 | rarely | نادرًا (بالتقديم) | Rarely do people read the small print.
⏳ | no sooner | ما إن… حتى | No sooner had I been paid than I spent it all.
🚫 | under no circumstances | تحت أي ظرف | Under no circumstances should you share your PIN.
🧠 | little did I know | لم أكن أعلم أبدًا | Little did I know how expensive it would be.
""",
partners="""
live within your means | يعيش في حدود إمكانياته
a long-term investment | استثمار طويل المدى
diversify your portfolio | ينوّع محفظته
the wealth gap | فجوة الثروة
purchasing power | القوة الشرائية
delayed gratification | تأجيل الإشباع
go bankrupt | يُفلس
an opportunity cost | تكلفة الفرصة البديلة
"""
,
grammar=dict(title="Inversion after negative adverbials", ar="-",
en="For emphasis in formal speech and writing, put a negative or limiting adverbial first and invert the subject and auxiliary, like a question: Never have I seen such high prices. Rarely do people read the small print. Not only did he save, but he also invested. No sooner had I been paid than I spent it. Under no circumstances should you share your PIN. Little did I know…",
rows=[("Never / Rarely / Seldom", "+ auxiliary + subject", "Seldom do we discuss money at home."), ("Not only", "Not only + aux + subject…, but also…", "Not only is it cheap, but it's also good."),
      ("Time", "No sooner had… than · Hardly had… when", "Hardly had I arrived when it started."), ("Never / Little", "Under no circumstances should… · Little did…", "Little did they know it would crash.")],
practice="""
Never ___ I seen such a big discount. | have
Rarely ___ people read the terms and conditions. | do
Not only ___ he save money, but he also invested it. | did
No sooner had I been paid ___ I spent it. | than
Under no circumstances ___ you share your password. | should
"""),
say="""
Not only does compound interest grow your savings, but it also rewards patience. | -
Never have I seen prices rise so quickly. | -
Rarely do people think about the opportunity cost of what they buy. | -
Living within your means is the first step to financial independence. | -
Economic diversification is reducing the country's oil dependence. | -
Under no circumstances should you invest money you can't afford to lose. | -
""",
dialog="""
A | I'm thinking of putting all my savings into crypto. | -
B | Under no circumstances should you do that! It's far too volatile. | -
A | But my cousin doubled his money in a month. | -
B | That's anecdotal. Rarely do people talk about the money they lost. | -
A | So what would you do? | -
B | Diversify. Not only is it safer, but over the long term it usually pays off. | -
""",
talk=[("Are you a saver or a spender?", "-", "I'm a ___. For example, ___."),
      ("Describe a money decision you regret.", "-", "Little did I know that ___."),
      ("Should schools teach financial literacy?", "-", "Not only would it ___, but it would also ___."),
      ("Is the wealth gap a problem in your society?", "-", "To some extent, ___. However, ___.")],
challenge=("Talk for 60 seconds about money and happiness: does more money make people happier? Use at least two inversions for emphasis.", "-"),
speaking=dict(
    part1=["Do you think you are good with money?", "Did your parents teach you about money?",
           "Do you prefer to save or to spend?", "What would you buy if you had extra money?"],
    part2=dict(topic="Describe an important financial decision you made.",
               points=["what the decision was", "what options you had", "what you decided", "and explain whether it was the right decision"]),
    part3=["Should governments control prices?", "Does money make people happy?",
           "How can young people be encouraged to save?"])),
# ─────────────────────────────────────────────── 3
dict(id="language", icon="🗣️", title="Language and identity", ar="اللغة والهوية",
goals=[("I can discuss how language shapes identity, culture and thought.", "-"),
       ("I can use participle clauses: Having lived abroad, … / Spoken by millions, …", "-"),
       ("I can talk about bilingualism and the future of languages.", "-")],
words="""
🗣️ | linguistic | لغوي | Saudi Arabia has great linguistic variety.
🧑‍🏫 | linguist | عالم لغة | A linguist studies how languages change.
🗺️ | dialect | لهجة | Najdi is a dialect of Arabic.
🔤 | accent | لكنة | She has a slight British accent.
🧑‍🤝‍🧑 | self-identity | الهوية الذاتية | Language shapes self-identity.
🏳️ | national identity | الهوية الوطنية | Arabic is central to national identity.
🌍 | cultural identity | الهوية الثقافية | Migrants try to keep their cultural identity.
🧬 | heritage | التراث | Language connects us to our heritage.
👪 | heritage language | لغة الأجداد | Children often lose their heritage language.
🗣️ | bilingual education | التعليم ثنائي اللغة | Bilingual education is popular.
🗣️ | multilingual | متعدد اللغات | Dubai is very multilingual.
🧒 | bilingualism | ثنائية اللغة | Bilingualism has cognitive benefits.
🔁 | code-switching | التبديل اللغوي | Code-switching between Arabic and English is common.
🌐 | lingua franca | لغة مشتركة | English is a global lingua franca.
🏛️ | official language | اللغة الرسمية | Arabic is the official language.
📜 | Modern Standard Arabic | العربية الفصحى المعاصرة | News is read in Modern Standard Arabic.
🗣️ | colloquial | عامّي | Colloquial Arabic varies by region.
✍️ | formal register | السجل اللغوي الرسمي | Use a formal register in essays.
💬 | informal register | السجل اللغوي غير الرسمي | Texts use an informal register.
🔤 | vocabulary | المفردات | His vocabulary is impressive.
📖 | grammar rules | قواعد النحو | Grammar rules aren't always logical.
🔊 | phonetics | علم الأصوات | Phonetics studies speech sounds.
🗣️ | fluent | طليق | She's fluent in four languages.
🧑‍🎓 | second language | لغة ثانية | English is my second language.
👶 | first language | اللغة الأولى | Arabic is my first language.
🧠 | first-language acquisition | اكتساب اللغة الأولى | First-language acquisition is effortless.
🌍 | communication breakdown | انقطاع التواصل | There was a communication breakdown.
⚠️ | endangered language | لغة مهددة بالانقراض | Mehri is an endangered language.
🪦 | language death | موت اللغة | Language death is accelerating.
🔄 | revitalise | يُحيي | They're trying to revitalise the language.
🏛️ | safeguard | يصون | We must safeguard minority languages.
📚 | oral tradition | التراث الشفهي | Poetry was passed on through oral tradition.
🎤 | storytelling | رواية القصص | Storytelling keeps culture alive.
✒️ | Nabati poetry | الشعر النبطي | Nabati poetry is popular in the Gulf.
📖 | literary | أدبي | It's a literary language.
🏺 | proverb | مثل شعبي | My grandmother has a proverb for everything.
💬 | idiom | تعبير اصطلاحي | An idiom is hard to translate.
🔁 | lost in translation | ضاع في الترجمة | The joke was lost in translation.
🧑‍💼 | interpreter | مترجم فوري | The interpreter was excellent.
📄 | translation | ترجمة | The translation lost the meaning.
🤖 | machine translation | الترجمة الآلية | Machine translation is improving.
🔍 | nuance | فارق دقيق | Translation can lose nuance.
😊 | connotation | دلالة ضمنية | The word has a negative connotation.
🧠 | linguistic relativity | النسبية اللغوية | Linguistic relativity says language shapes thought.
🌈 | worldview | نظرة إلى العالم | Language reflects a worldview.
🧩 | untranslatable | غير قابل للترجمة | Some words are untranslatable.
🌍 | globalisation of English | عولمة الإنجليزية | The globalisation of English worries some people.
⚖️ | linguistic imperialism | الهيمنة اللغوية | Is English a form of linguistic imperialism?
🔤 | loanword | كلمة مستعارة | "Coffee" is a loanword from Arabic.
🔁 | borrowing | كلمة مقترضة | "Algebra" is a borrowing from Arabic.
🧬 | etymology | أصل الكلمة | The etymology of "algebra" is Arabic.
📜 | origin | أصل | What's the origin of this word?
🔄 | evolve | يتطوّر | Languages evolve over time.
🧒 | slang | لغة عامية دارجة | Teenagers use a lot of slang.
📱 | textspeak | لغة الرسائل النصية | Textspeak is full of abbreviations.
😀 | emoji | رمز تعبيري | Is an emoji a kind of language?
🧑‍🏫 | prescriptive | معياري (يفرض القواعد) | Prescriptive grammar says what is correct.
📊 | descriptive | وصفي | Descriptive grammar shows how people really speak.
🎓 | near-native | قريب من مستوى المتحدث الأصلي | Her English is near-native.
🏫 | medium of instruction | لغة التدريس | English is the medium of instruction at some universities.
⚖️ | language policy | السياسة اللغوية | Every country has a language policy.
🗣️ | native language | اللغة الأصلية | Children should learn in their native language first.
🧠 | cognitive flexibility | المرونة الذهنية | Bilingualism improves cognitive flexibility.
🧓 | delay dementia | يؤخّر الخرف | Speaking two languages may delay dementia.
🧑‍🤝‍🧑 | sense of belonging | الشعور بالانتماء | Language gives a sense of belonging.
🌍 | diaspora | الجاليات في المهجر | The Arab diaspora is large.
🏠 | assimilate | يندمج، يذوب في | Some migrants assimilate quickly.
🧑‍🤝‍🧑 | integration | الاندماج | Language helps integration.
🙅 | stereotypical | نمطي | It's a stereotypical view.
😳 | self-conscious | خجول، واعٍ بذاته | I'm self-conscious about my accent.
🗣️ | well-spoken | حسن الكلام | She's very well-spoken.
🎙️ | eloquent | بليغ | He gave an eloquent speech.
✍️ | rhetoric | البلاغة، الخطابة | Arabic has a rich tradition of rhetoric.
🧩 | ambiguous | غامض، ملتبس | The sentence is ambiguous.
🔍 | explicit | صريح | Make the rules explicit.
💭 | implicit | ضمني | The meaning was implicit.
🗣️ | convey | ينقل (معنى) | Words can't convey everything.
🧑‍🎓 | having lived | بعد أن عاش | Having lived in London, he speaks English well.
📢 | spoken by | يتحدثها | Spoken by 400 million people, Arabic is a major language.
👀 | seeing | لما رأى | Seeing my confusion, she switched to Arabic.
""",
partners="""
a sense of belonging | الشعور بالانتماء
lose your heritage language | يفقد لغة أجداده
a global lingua franca | لغة مشتركة عالمية
lost in translation | ضاع في الترجمة
code-switch between languages | يبدّل بين اللغتين
preserve endangered languages | يحافظ على اللغات المهددة
a formal register | سجل لغوي رسمي
convey meaning | ينقل المعنى
"""
,
grammar=dict(title="Participle clauses", ar="-",
en="Participle clauses make writing shorter and more advanced. Present participle (-ing) for an action at the same time or a reason: Seeing my confusion, she switched to Arabic. Perfect participle (having + p.p.) for an earlier action: Having lived in London, he speaks fluent English. Past participle for a passive meaning: Spoken by 400 million people, Arabic is a world language. The subject of both clauses must be the same.",
rows=[("Same time / reason", "-ing…, subject + verb", "Not knowing the word, I used a gesture."), ("Earlier action", "Having + p.p…, subject + verb", "Having finished my degree, I moved to Riyadh."),
      ("Passive", "Past participle…, subject + verb", "Written in 1950, the book is still popular."), ("Negative", "Not + -ing / Not having + p.p.", "Not having studied Spanish, I couldn't follow.")],
practice="""
___ (live) abroad for years, she speaks four languages. | Having lived
___ (speak) by millions, English is a lingua franca. | Spoken
___ (not / know) the word, I used my hands. | Not knowing
___ (see) my confusion, the teacher explained again. | Seeing
___ (write) in classical Arabic, the poem is hard to read. | Written
"""),
say="""
Having grown up in two countries, I have a strong sense of belonging to both. | -
Spoken by over 400 million people, Arabic is one of the world's major languages. | -
English has become a global lingua franca, but it's changing in the process. | -
Some meanings are lost in translation, however good the translator. | -
Bilingual children often code-switch without even noticing. | -
When a language dies, a whole worldview disappears with it. | -
""",
dialog="""
A | Do you speak Arabic with your children? | -
B | I try to, but having grown up here, they prefer English. | -
A | That's common. Are you worried they'll lose it? | -
B | A little. Language is part of our identity, so I don't want them to lose touch with their heritage. | -
A | Have you tried Arabic storytelling apps? | -
B | Yes! Seeing them enjoy the stories, I'm more hopeful. | -
""",
talk=[("What role does language play in your identity?", "-", "Having grown up ___, I feel ___."),
      ("Should schools teach in English or Arabic?", "-", "I believe ___, although ___."),
      ("Is it worth saving endangered languages?", "-", "It could be argued that ___."),
      ("Describe an experience of a language barrier.", "-", "Not knowing ___, I ___.")],
challenge=("Talk for 60 seconds about language and identity: the languages you speak, how they shape who you are and whether English threatens other languages. Use two participle clauses.", "-"),
speaking=dict(
    part1=["How many languages do you speak?", "When did you start learning English?",
           "Do people in your country speak different dialects?", "Would you like to learn another language?"],
    part2=dict(topic="Describe a language you would like to learn, other than English.",
               points=["what the language is", "where it is spoken", "how you would learn it", "and explain why you would like to learn it"]),
    part3=["Why do some languages disappear?", "Is it important for children to learn their parents' language?",
           "Will English always be the world's main language?"])),

# ─────────────────────────────────────────────── 4
dict(id="health", icon="🏥", title="Health and society", ar="الصحة والمجتمع",
goals=[("I can discuss public health, healthcare systems and health inequality.", "-"),
       ("I can use advanced passives: is thought to have, there is said to be.", "-"),
       ("I can use nominalisation for an academic style.", "-")],
words="""
🏥 | public health | الصحة العامة | Public health has improved a lot.
🧑‍⚕️ | healthcare provider | مقدّم الرعاية الصحية | Talk to your healthcare provider.
🏛️ | health policy | السياسة الصحية | Health policy affects millions.
💰 | healthcare spending | الإنفاق على الرعاية الصحية | Healthcare spending is rising.
🧾 | health insurance scheme | نظام التأمين الصحي | Everyone joins the health insurance scheme.
🧑‍🤝‍🧑 | universal healthcare | الرعاية الصحية الشاملة | Universal healthcare is a right.
⚖️ | health inequality | عدم المساواة الصحية | Health inequality is linked to income.
📊 | healthy life expectancy | متوسط العمر الصحي المتوقّع | Healthy life expectancy matters more.
📉 | mortality rate | معدّل الوفيات | The mortality rate fell.
📈 | prevalence | انتشار (مرض) | The prevalence of diabetes is high.
🧾 | incidence | معدّل حدوث | The incidence of heart disease is falling.
🦠 | infectious disease | مرض معدٍ | Measles is an infectious disease.
🧬 | chronic disease | مرض مزمن | Diabetes is a chronic disease.
🍬 | lifestyle disease | مرض مرتبط بنمط الحياة | Diabetes is often a lifestyle disease.
🧠 | mental health services | خدمات الصحة النفسية | Mental health services need funding.
🩺 | primary care | الرعاية الأولية | Primary care is the first step.
🏥 | outpatient | مريض خارجي | It's an outpatient clinic.
🛏️ | inpatient | مريض مقيم | He's an inpatient for three days.
🚑 | emergency department | قسم الطوارئ | The emergency department is busy.
⏳ | waiting list | قائمة انتظار | The waiting list is six months long.
🧑‍⚕️ | family doctor | طبيب الأسرة | Your family doctor can refer you.
🔁 | refer | يحيل | The doctor referred me to a specialist. She'll refer you too.
🧑‍⚕️ | consultant | استشاري | The consultant explained the results.
💊 | prescription drugs | الأدوية الموصوفة | Prescription drugs are expensive.
🏭 | pharmaceutical industry | صناعة الأدوية | The pharmaceutical industry is powerful.
🧪 | clinical | سريري | Clinical trials test new drugs.
💉 | vaccine hesitancy | التردّد في أخذ اللقاح | Vaccine hesitancy is a public health risk.
🛡️ | herd immunity | المناعة الجماعية | Herd immunity protects the vulnerable.
🦠 | outbreak | تفشٍّ | There was an outbreak of measles.
🌐 | transmission | انتقال (العدوى) | Masks reduce transmission.
🧼 | sanitiser | معقّم | Use hand sanitiser.
🔍 | screening | الفحص المبكر | Screening saves lives.
🧾 | early detection | الكشف المبكر | Early detection of cancer is vital.
🩺 | diagnose | يشخّص | Doctors diagnosed it early. It's hard to diagnose.
💊 | treatable | قابل للعلاج | The disease is treatable.
☠️ | terminal | عضال، في مراحله الأخيرة | The illness is terminal.
🧓 | palliative care | الرعاية التلطيفية | Palliative care reduces suffering.
🧓 | ageing society | مجتمع يشيخ | Japan is an ageing society.
🧑‍🦽 | disabled access | تسهيلات ذوي الإعاقة | The building has disabled access.
🧠 | holistic | شامل (للإنسان كله) | Take a holistic approach to health.
🏃 | physical inactivity | قلة النشاط البدني | Physical inactivity is a global problem.
🍔 | obesity rate | معدّل السمنة | The obesity rate has doubled.
🚭 | tobacco | التبغ | Tobacco kills millions every year.
🍬 | sugar consumption | استهلاك السكر | Sugar consumption has fallen.
🧾 | health campaign | حملة صحية | The health campaign worked.
📢 | public awareness | الوعي العام | Public awareness of diabetes is growing.
🧑‍🏫 | health education | التثقيف الصحي | Health education starts at school.
🎯 | preventive | وقائي | Preventive medicine saves money.
🧯 | prevention | الوقاية | Prevention is better than cure.
💡 | intervention | تدخّل | Early intervention helps children.
🧾 | nanny state | الدولة الحاضنة (المتدخّلة) | Some call the sugar tax a nanny state policy.
⚖️ | personal responsibility | المسؤولية الشخصية | Health is partly personal responsibility.
🏛️ | government intervention | التدخّل الحكومي | Is government intervention justified?
🧑‍⚕️ | medical ethics | أخلاقيات الطب | Medical ethics guide doctors.
✅ | informed consent | الموافقة المستنيرة | Patients must give informed consent.
🔐 | patient confidentiality | سرّية المريض | Patient confidentiality is protected by law.
🧬 | genetic testing | الفحص الجيني | Genetic testing can predict some diseases.
🤖 | telemedicine | الطب عن بُعد | Telemedicine helps remote areas.
📱 | health app | تطبيق صحي | My health app tracks my sleep.
⌚ | wearable technology | التقنية القابلة للارتداء | Wearable technology monitors heart rate.
🧠 | burnout among staff | إنهاك الطواقم | Burnout among staff is a serious issue.
🧑‍⚕️ | shortage of doctors | نقص الأطباء | There's a shortage of doctors in rural areas.
🏥 | overstretched | مثقل فوق طاقته | Hospitals are overstretched in winter.
💸 | underfunded | يعاني نقص التمويل | Mental health services are underfunded.
🧾 | allocation of resources | تخصيص الموارد | The allocation of resources must be fair.
📈 | advances in | تقدّم في | Advances in medicine save lives.
📉 | reduction | انخفاض | There was a reduction in smoking.
🧠 | recognition | الاعتراف | Recognition of mental illness is growing.
💬 | the introduction of | إدخال، تطبيق | The introduction of the tax cut sugar use.
🏗️ | the expansion of | توسيع | The expansion of clinics helped rural areas.
🎯 | the failure to | الفشل في | The failure to act cost lives.
🧪 | is thought to have | يُعتقد أنه | The virus is thought to have started in bats.
🔍 | there is said to be | يُقال إن هناك | There is said to be a cure.
📊 | is believed to be | يُعتقد أنه | Exercise is believed to be the best medicine.
📈 | is estimated to | يُقدّر أن | Obesity is estimated to cost billions.
""",
partners="""
prevention is better than cure | الوقاية خير من العلاج
universal healthcare | الرعاية الصحية الشاملة
an outbreak of disease | تفشٍّ لمرض
early detection | الكشف المبكر
give informed consent | يعطي موافقة مستنيرة
overstretched hospitals | مستشفيات مثقلة
the allocation of resources | تخصيص الموارد
public health campaign | حملة صحة عامة
"""
,
grammar=dict(title="Advanced passives and nominalisation", ar="-",
en="Use the passive of reporting with perfect infinitives for the past: The virus is thought to have started in bats. Use There is / are said to be… for existence: There are said to be many cases. Nominalisation turns verbs into nouns, which makes writing more academic: The government introduced a tax, and sugar use fell → The introduction of the tax led to a reduction in sugar use.",
rows=[("Past report", "is thought / said to have + p.p.", "The disease is believed to have spread from animals."), ("Existence", "There is / are said to be…", "There are thought to be 1,000 cases."),
      ("Verb → noun", "introduce → the introduction of", "The introduction of screening saved lives."), ("Adjective → noun", "able → ability · aware → awareness", "Awareness of the risks is growing.")],
practice="""
The virus is thought to ___ started in bats. | have
There are said to ___ thousands of cases. | be
The ___ (introduce) of the tax reduced sugar use. | introduction
There has been a big ___ (reduce) in smoking. | reduction
Obesity is ___ to cost billions every year. | estimated
"""),
say="""
Prevention is better than cure, so screening and early detection are vital. | -
The disease is thought to have spread from animals to humans. | -
The introduction of the sugar tax led to a reduction in consumption. | -
Hospitals are overstretched, and mental health services are underfunded. | -
Some argue that a sugar tax is a nanny state policy; others call it common sense. | -
There is said to be a shortage of doctors in rural areas. | -
""",
dialog="""
A | Should governments tax sugary drinks? | -
B | I think so. The introduction of the tax in the UK led to a big reduction in sugar use. | -
A | Isn't that a nanny state approach? Health is personal responsibility. | -
B | Partly, but obesity is estimated to cost the health system billions. That affects everyone. | -
A | So it's about the allocation of resources. | -
B | Exactly. Prevention is cheaper than treatment. | -
""",
talk=[("What's the biggest health problem in your country?", "-", "It is thought to be ___ because ___."),
      ("Should healthcare be free for everyone?", "-", "The introduction of free care would ___."),
      ("Who is responsible for our health: us or the government?", "-", "It could be argued that ___."),
      ("How has technology changed healthcare?", "-", "The expansion of ___ has ___.")],
challenge=("Talk for 60 seconds about a public health problem: its causes, what has been done, and what should be done. Use nominalisation and one reporting passive.", "-"),
speaking=dict(
    part1=["Do you do anything to stay healthy?", "How often do you go to the doctor?",
           "Is healthcare good in your country?", "Do you think people are healthier now than in the past?"],
    part2=dict(topic="Describe a government action that improved people's health.",
               points=["what the action was", "when it happened", "who it helped", "and explain why it was effective"]),
    part3=["Should governments tax unhealthy food?", "Why are lifestyle diseases increasing?",
           "How can rich and poor people get equal healthcare?"])),
# ─────────────────────────────────────────────── 5
dict(id="architecture", icon="🏛️", title="Architecture and space", ar="العمارة والمساحة",
goals=[("I can describe buildings, spaces and architectural styles.", "-"),
       ("I can build complex noun phrases and compound adjectives.", "-"),
       ("I can discuss how design affects how we live.", "-")],
words="""
🏛️ | architectural | معماري | The city has a rich architectural heritage.
🏗️ | architectural style | الطراز المعماري | What architectural style is it?
🕌 | Islamic architecture | العمارة الإسلامية | Islamic architecture uses geometry.
🧱 | Najdi architecture | العمارة النجدية | Najdi architecture uses mud brick.
🏺 | mud brick | الطوب اللبن | The old houses are built of mud brick.
🪵 | timber | خشب البناء | Timber is a sustainable material.
🧱 | concrete | الخرسانة | Concrete produces a lot of carbon.
🪟 | glass façade | واجهة زجاجية | The tower has a glass façade.
🏛️ | façade | واجهة المبنى | The façade is decorated with tiles.
🔷 | geometric pattern | نقش هندسي | The walls have geometric patterns. A geometric pattern covers the dome.
🕌 | dome | قبّة | The mosque has a golden dome.
🗼 | minaret | مئذنة | The minaret is 100 metres tall.
🏛️ | arch | قوس | The entrance has a pointed arch.
🏛️ | column | عمود | The building has marble columns. The column is decorated.
🪟 | mashrabiya | مشربية | The mashrabiya keeps the house cool.
🌬️ | wind tower | برج هوائي (ملقف) | The wind tower is a natural air conditioner.
🏡 | courtyard | فناء داخلي | Traditional houses have a central courtyard.
🌳 | landscaping | تنسيق المواقع | The landscaping is beautiful.
🏙️ | urban design | التصميم الحضري | Good urban design makes cities pleasant.
📐 | floor plan | المخطط الأرضي | Look at the floor plan.
📏 | layout | التخطيط، الترتيب | The layout of the flat is clever.
🛋️ | open-plan | مفتوح (بلا جدران فاصلة) | It has an open-plan kitchen.
☀️ | natural light | الإضاءة الطبيعية | The room gets lots of natural light.
🌬️ | ventilation | التهوية | Good ventilation keeps the air fresh.
🌡️ | insulation | العزل | Good insulation saves energy.
🌍 | passive design | التصميم السلبي (الموفّر للطاقة) | Passive design uses the sun and wind.
🌱 | green building | المبنى الأخضر | It's certified as a green building.
♻️ | eco-friendly materials | مواد صديقة للبيئة | They used eco-friendly materials.
🏗️ | structural | إنشائي | There's a structural problem.
🧑‍🔧 | structural engineer | مهندس إنشائي | A structural engineer checked the building.
🏚️ | dilapidated | متداعٍ | The old fort was dilapidated.
🔨 | restoration | الترميم | The restoration took five years.
🏛️ | restore | يرمّم | They restored the old palace. Can they restore the mosque too?
🏗️ | conservation area | منطقة محمية تراثيًا | Al-Balad is a conservation area.
🏛️ | listed building | مبنى مسجّل كتراث | You can't change a listed building.
🧱 | UNESCO site | موقع مسجّل في اليونسكو | Hegra is a UNESCO site.
🌆 | iconic | أيقوني | The tower is an iconic landmark.
🏙️ | monumental | ضخم، تذكاري | It's a monumental building.
🏗️ | landmark building | مبنى بارز | It's the city's landmark building.
🗼 | observation deck | منصة المراقبة | The view from the observation deck is amazing.
🏗️ | cantilever | ظفر (عنصر بارز) | The roof is a huge cantilever.
🧊 | understated | بسيط هادئ | It's an understated design.
🎨 | ornate | مزخرف | The ceiling is very ornate.
🌀 | avant-garde | طليعي | The design is avant-garde.
🏚️ | brutalist | وحشي (طراز معماري خرساني) | Brutalist buildings use raw concrete.
🏛️ | neoclassical | كلاسيكي جديد | It's a neoclassical museum.
🧱 | vernacular architecture | العمارة المحلية | Vernacular architecture suits the climate.
🌍 | climate-responsive | يستجيب للمناخ | Old houses were climate-responsive.
🏙️ | high-density | عالي الكثافة | High-density housing saves land.
🏘️ | low-rise | منخفض الارتفاع | The area has low-rise buildings.
🏢 | multi-storey | متعدد الطوابق | It's a multi-storey building.
🛗 | ground floor | الطابق الأرضي | The shop is on the ground floor.
🏠 | single-storey | من طابق واحد | It's a single-storey villa.
🛣️ | boulevard | جادّة | The boulevard is lined with palm trees.
🚶 | promenade | ممشى | We walked along the promenade.
🏟️ | plaza | ساحة عامة | The plaza is full of people at night.
🌳 | shaded walkway | ممرّ مظلّل | A shaded walkway makes walking possible in summer.
💧 | water feature | نافورة، عنصر مائي | The garden has a water feature.
🪴 | rooftop garden | حديقة على السطح | We have a rooftop garden.
🧑‍🦽 | universal design | التصميم الشامل | Universal design works for everyone.
🧠 | spatial | مكاني | Architects need good spatial skills.
🔲 | proportion | التناسب | The proportion of the windows is perfect.
⚖️ | symmetry | التناظر | Islamic art loves symmetry.
⚖️ | symmetrical | متناظر | The façade is symmetrical.
🧩 | harmonious | متناغم | The colours are harmonious.
🙄 | unsightly | قبيح المنظر | That car park is unsightly.
🧠 | aesthetics | الجماليات | The aesthetics matter.
🛠️ | practicality | الجانب العملي | Practicality matters in a home.
🎯 | form follows function | الشكل يتبع الوظيفة | The architect believes form follows function.
🏗️ | sustainability credentials | مؤهلات الاستدامة | The tower has strong sustainability credentials.
🏗️ | mixed-use development | مشروع متعدد الاستخدامات | It's a mixed-use development.
🏘️ | social housing | الإسكان الاجتماعي | We need more social housing.
🧑‍🤝‍🧑 | communal space | مساحة مشتركة | The building has a communal space.
🏢 | purpose-built | مبني لغرض محدد | It's a purpose-built university.
🌇 | south-facing | مواجه للجنوب | The garden is south-facing.
🏙️ | sun-drenched | مغمور بالشمس | It's a sun-drenched terrace.
🌳 | palm-lined | تحفّه النخيل | It's a palm-lined road.
🧱 | hand-built | مبني يدويًا | The walls are hand-built.
🕰️ | centuries-old | عمره قرون | It's a centuries-old fort.
🏗️ | prize-winning | فائز بجائزة | It's a prize-winning museum.
🌍 | world-renowned | ذائع الصيت عالميًا | He's a world-renowned architect.
💰 | multi-million-riyal | بملايين الريالات | It's a multi-million-riyal project.
""",
partners="""
form follows function | الشكل يتبع الوظيفة
natural light and ventilation | الإضاءة والتهوية الطبيعية
a centuries-old building | مبنى عمره قرون
an iconic landmark | معلم أيقوني
restore to its former glory | يعيده إلى مجده السابق
vernacular architecture | العمارة المحلية
an open-plan layout | تخطيط مفتوح
a climate-responsive design | تصميم يستجيب للمناخ
"""
,
grammar=dict(title="Complex noun phrases and compound adjectives", ar="-",
en="Academic English packs information into noun phrases. Add detail before the noun with compound adjectives: a centuries-old fort, a south-facing garden, a multi-million-riyal project. Add detail after the noun with prepositional phrases or reduced clauses: a museum with a glass façade, a city designed for walking. Numbers in compound adjectives stay singular: a ten-storey building, not ten-storeys.",
rows=[("Number + noun", "a ten-storey building · a five-year plan", "It's a twenty-storey tower."), ("Noun + -ing / -ed", "south-facing · hand-built · tree-lined", "We walked down a tree-lined avenue."),
      ("After the noun", "noun + preposition phrase / participle", "A house with a central courtyard."), ("Long phrase", "det + adj + adj + noun + post-modifier", "a beautifully restored Najdi house built of mud brick")],
practice="""
It's a ___ (100 / year / old) building. | 100-year-old
The garden faces south. It's a ___ garden. | south-facing
The project costs millions. It's a ___-riyal project. | multi-million
The tower has twenty floors. It's a twenty-___ tower. | storey
It's a house ___ a central courtyard. | with
"""),
say="""
Najdi architecture uses mud brick and is naturally climate-responsive. | -
The museum, designed by a world-renowned architect, opened last year. | -
Traditional houses had a central courtyard and wind towers for ventilation. | -
It's a beautifully restored, centuries-old fort built of local stone. | -
Good urban design includes shaded walkways and plenty of communal space. | -
I believe form should follow function, but beauty matters too. | -
""",
dialog="""
A | Have you been to the restored district in Diriyah? | -
B | Yes! It's stunning: mud-brick houses with courtyards, restored to their former glory. | -
A | I love how cool they stay without air conditioning. | -
B | That's vernacular architecture: thick walls, small windows and narrow, shaded lanes. | -
A | Modern glass towers could learn a lot from it. | -
B | Exactly. Some new buildings use the same climate-responsive ideas now. | -
""",
talk=[("Describe a building you admire.", "-", "It's a ___-storey building with ___."),
      ("Should old buildings be preserved or replaced?", "-", "It could be argued that ___."),
      ("How does design affect how people feel?", "-", "Buildings with ___ make people ___."),
      ("What would your ideal home look like?", "-", "It would be a ___ house with ___.")],
challenge=("Describe a building or place you know in 60 seconds, using at least three compound adjectives and one long noun phrase.", "-"),
speaking=dict(
    part1=["What kind of building do you live in?", "Do you prefer modern or traditional buildings?",
           "Is there a building you like in your city?", "Would you like to design a building?"],
    part2=dict(topic="Describe a building that you find beautiful.",
               points=["where it is", "what it looks like", "what it is used for", "and explain why you find it beautiful"]),
    part3=["Should cities protect old buildings?", "How can architecture help the environment?",
           "Do tall buildings make cities better or worse?"])),

# ─────────────────────────────────────────────── 6
dict(id="risk", icon="🎲", title="Risk and decisions", ar="المخاطرة والقرارات",
goals=[("I can discuss risk, probability and how people make decisions.", "-"),
       ("I can use conditionals without if: Had I known…, Were I to…, Should you…", "-"),
       ("I can weigh up options and justify a decision.", "-")],
words="""
🎲 | risk assessment | تقييم المخاطر | Do a risk assessment before the trip.
📊 | probability | الاحتمالية | The probability is very low.
🎯 | likelihood | الاحتمال، الأرجحية | What's the likelihood of rain?
⚖️ | odds | الاحتمالات | The odds are against us.
🎲 | high-risk | عالي المخاطر | It's a high-risk investment.
🛡️ | low-risk | منخفض المخاطر | It's a low-risk strategy.
⚠️ | hazard | خطر | Ice on the road is a hazard.
☢️ | hazardous | خطِر | They handle hazardous materials.
🛡️ | precaution | احتياط | Take every precaution.
🧯 | safety measure | إجراء سلامة | A new safety measure was introduced.
🔐 | security check | فحص أمني | There's a security check at the entrance.
🧠 | risk-taking | المجازفة | Risk-taking is part of business.
🧗 | risk-taker | مجازف | He's a natural risk-taker.
🙅 | cautious | حذِر | I'm cautious with money.
🛑 | reckless | متهوّر | Reckless driving kills.
⚖️ | prudent | حصيف، حكيم | It would be prudent to wait.
🎯 | calculated risk | مخاطرة محسوبة | It was a calculated risk.
🎲 | leap in the dark | قفزة في المجهول | Starting a business is a leap in the dark.
💥 | knock-on effect | أثر متسلسل | It had a knock-on effect on prices.
⏳ | long-term consequences | العواقب طويلة المدى | Consider the long-term consequences.
🔮 | foresee | يتنبّأ بـ | Nobody could foresee the crisis.
🔍 | unforeseen | غير متوقّع | There were unforeseen problems.
🧩 | contingency plan | خطة طوارئ | Always have a contingency plan.
🅱️ | fallback | خطة بديلة | My fallback is to return to my old job.
🧠 | decision-maker | صانع القرار | Every decision-maker needs good data.
⚖️ | quandary | حيرة، مأزق | I'm in a quandary about the job.
🤔 | deliberate | يتداول، يتأنّى | They deliberated for hours. Don't deliberate too long.
⏱️ | snap decision | قرار متسرّع | Don't make a snap decision.
🧠 | rational choice | الخيار العقلاني | Economists assume rational choice.
❤️ | emotional decision | قرار عاطفي | It was an emotional decision.
🧠 | cognitive bias | التحيّز المعرفي | Cognitive bias affects every decision.
🙈 | overconfidence | الثقة المفرطة | Overconfidence leads to mistakes.
🎯 | gut instinct | الحدس | I trusted my gut instinct.
🤷 | indecisive | متردّد | I'm very indecisive.
✅ | resolute | حازم | A leader must be resolute.
🔀 | sacrifice | تضحية | Every choice involves a sacrifice.
📋 | upside | الجانب الإيجابي | What's the upside?
🧮 | downside | الجانب السلبي | The downside is the cost.
🧭 | course of action | مسار العمل | What's the best course of action?
🚦 | proceed with caution | يتقدّم بحذر | Proceed with caution.
🧯 | mitigate | يخفّف من | We can mitigate the risks.
🧯 | mitigation | التخفيف | Risk mitigation is essential.
📉 | minimise | يقلّل إلى أدنى حد | Minimise the danger.
📈 | maximise | يزيد إلى أقصى حد | Maximise your chances.
🧾 | insurance policy | وثيقة تأمين | Read your insurance policy.
🛡️ | insurance claim | مطالبة تأمينية | I made an insurance claim.
🧑‍⚖️ | liable | مسؤول قانونيًا | The company is liable for the damage.
🧾 | negligence | الإهمال | The company was guilty of negligence.
📜 | disclaimer | إخلاء مسؤولية | Read the disclaimer.
🚑 | casualty | ضحية، مصاب | The only casualty was a broken car.
🧯 | fatal | مميت | It was a fatal accident.
🩹 | non-fatal | غير مميت | Most injuries were non-fatal.
🚗 | road safety | السلامة المرورية | Road safety has improved.
🪖 | protective equipment | معدات الوقاية | Wear protective equipment.
⚠️ | warning sign | علامة تحذير | Don't ignore a warning sign.
🧯 | emergency procedure | إجراءات الطوارئ | Learn the emergency procedure for fires.
🌋 | natural hazard | خطر طبيعي | Floods are a natural hazard.
📡 | early warning system | نظام الإنذار المبكر | An early warning system saves lives.
🧑‍🤝‍🧑 | vulnerable groups | الفئات الضعيفة | Protect vulnerable groups.
🏃 | extreme sports | الرياضات الخطرة | Extreme sports attract risk-takers.
🧗 | adrenaline | الأدرينالين | I love the adrenaline rush.
😨 | phobia | رهاب | She has a phobia of flying.
😰 | risk aversion | النفور من المخاطرة | Risk aversion grows with age.
🧠 | perceived risk | الخطر المُدرَك | Perceived risk is often higher than real risk.
📊 | statistically | إحصائيًا | Statistically, flying is safer than driving.
🎰 | lottery | يانصيب | The odds of winning the lottery are tiny.
🍀 | sheer luck | محض الحظ | It was sheer luck.
🔮 | fate | القدر | Do you believe in fate?
🧭 | free will | الإرادة الحرة | Do we have free will?
⏳ | in retrospect | بأثر رجعي، عند النظر للوراء | In retrospect, it was a mistake.
🙋 | take responsibility | يتحمّل المسؤولية | Take responsibility for your choices.
🔁 | irreversible | لا رجعة فيه | The damage is irreversible.
🔄 | reversible | قابل للتراجع | Luckily, the decision is reversible.
🧠 | had I known | لو كنت عرفت | Had I known, I would have stayed.
❓ | were I to | لو حدث أن | Were I to lose my job, I'd move home.
📞 | should you need | إن احتجت | Should you need help, call me.
🔁 | otherwise | وإلا | Wear a helmet; otherwise, you could be hurt.
🌂 | in case | تحسّبًا | Take an umbrella in case it rains.
✅ | provided that | شريطة أن | You can go, provided that you're careful.
🧩 | on condition that | بشرط أن | You can go on condition that you call me.
🙅 | supposing | لنفترض أن | Supposing you lost, what then?
""",
partners="""
take a calculated risk | يخاطر مخاطرة محسوبة
weigh up the pros and cons | يوازن بين الإيجابيات والسلبيات
a contingency plan | خطة طوارئ
mitigate the risks | يخفّف المخاطر
trust your gut instinct | يثق بحدسه
make a snap decision | يتخذ قرارًا متسرّعًا
the odds are against | الاحتمالات ضد
in retrospect | عند النظر للوراء
"""
,
grammar=dict(title="Conditionals without if", ar="-",
en="In formal English, drop if and invert. Had I known = If I had known (third conditional): Had I known, I would have stayed. Were I to / Were it not for = If I were to / If it weren't for: Were I to lose my job, I'd move home. Should you = If you happen to (first conditional): Should you need help, call me. Other words replace if: provided that, as long as, unless, in case, otherwise.",
rows=[("Past", "Had + subject + p.p., …", "Had we left earlier, we'd have caught it."), ("Unlikely future", "Were + subject + to + verb, …", "Were prices to rise, sales would fall."),
      ("Possible future", "Should + subject + verb, …", "Should you change your mind, let me know."), ("Alternatives", "provided that · as long as · in case · otherwise", "Take water in case you get lost.")],
practice="""
___ I known about the risk, I wouldn't have gone. | Had
___ you need any help, please call me. | Should
___ I to lose my job, I'd start a business. | Were
You can borrow it, ___ that you return it tomorrow. | provided
Take a map ___ case the phone dies. | in
"""),
say="""
Statistically, flying is far safer than driving, but the perceived risk is higher. | -
Had I known the risks, I would never have invested. | -
Should you need any help, don't hesitate to ask. | -
It was a calculated risk, and luckily it paid off. | -
Always have a contingency plan in case things go wrong. | -
In retrospect, I made a snap decision that I now regret. | -
""",
dialog="""
A | I'm thinking of quitting my job to start a café. | -
B | That's a big gamble. Have you weighed up the pros and cons? | -
A | Yes. Had I not saved for three years, I wouldn't even consider it. | -
B | And your fallback? Were the café to fail, what would you do? | -
A | I'd go back to accounting. My old boss said I could return, should I need to. | -
B | Then it's a calculated risk. Go for it, provided that you have a solid business plan. | -
""",
talk=[("Are you a risk-taker or cautious?", "-", "I'm ___. For example, ___."),
      ("Describe a decision you'd make differently now.", "-", "Had I known ___, I would ___."),
      ("Why do people fear the wrong risks?", "-", "Statistically, ___, but people feel ___."),
      ("What would you do if you lost everything?", "-", "Were I to ___, I would ___.")],
challenge=("Talk for 60 seconds about a big risk you took or might take: the options, the odds, your contingency plan and the outcome. Use two conditionals without if.", "-"),
speaking=dict(
    part1=["Do you like taking risks?", "Have you ever done something dangerous?",
           "Do you make decisions quickly or slowly?", "Who helps you make important decisions?"],
    part2=dict(topic="Describe a risk you took that turned out well.",
               points=["what the risk was", "why you decided to take it", "what happened", "and explain how you felt about the outcome"]),
    part3=["Why are young people more willing to take risks?", "Should governments ban dangerous activities?",
           "Is it better to be cautious or adventurous in life?"])),
]
