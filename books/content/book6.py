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
    "promise": "Twelve units for C1: about 950 new words with the Academic Word List, advanced grammar for precise ideas, and IELTS speaking practice in every unit.",
    "promise_ar": "اثنتا عشرة وحدة لمستوى C1: نحو 950 كلمة جديدة مع قائمة الكلمات الأكاديمية، وقواعد متقدمة للتعبير الدقيق، ومحادثة آيلتس بمستوى 7 في كل وحدة.",
    # The IELTS speaking page (templates/level.html): what it asks grows from book to book.
    "ielts": {
        "part1": "Answer fully but naturally: your answer, a reason and a personal detail.",
        "part2": "One minute to prepare. Speak for the full two minutes and end with a clear point.",
        "part3": "Discuss in depth: compare views, hedge where you are unsure and support each point.",
        "checks": [("Fluency and Coherence", "I developed each answer and linked my ideas smoothly."),
                   ("Lexical Resource", "I used precise words and some idiomatic language from this unit."),
                   ("Grammatical Range and Accuracy", "I used a range of complex structures accurately."),
                   ("Pronunciation", "I used stress and intonation to make my meaning clear.")],
        "part2_marks": ["2 full minutes", "all four points", "a clear conclusion", "I corrected myself smoothly"],
    },
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["10+ words from the unit", "an idiom", "the grammar, accurately", "signposting"],
    "outcomes": [
        ("🧠", "Discuss abstract and academic topics with precision", "تناقش المواضيع المجرّدة والأكاديمية بدقة"),
        ("✍️", "Use academic vocabulary when you speak and discuss", "تستخدم المفردات الأكاديمية في الكلام والنقاش"),
        ("🎯", "Answer IELTS Speaking questions naturally and in depth", "تجاوب على أسئلة محادثة الآيلتس بطبيعية وعمق"),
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
The drug ___ to reduce pain, but more research is needed. | appears / seems
People ___ to believe what they already think. | tend
It ___ be argued that the study is biased. | could
There is some ___ that exercise improves memory. | evidence
To some ___, the results support the theory. | extent
These results ___ to suggest a link, but the sample was small. | seem / appear
It ___ appear that the drug has side effects. | would / may / might
The findings are, ___ some extent, encouraging. | to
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
Seldom ___ we see prices fall so fast. | do / have
Only later ___ I realise the risk. | did
Little ___ we know that the market would crash. | did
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
___ (finish) the course, he applied for a job. | Having finished
___ (feel) nervous, I spoke slowly. | Feeling
The poem, ___ (translate) into ten languages, is famous. | translated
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
The hospital is believed ___ have run out of beds. | to
It ___ estimated that one in five adults smokes. | is
The ___ (fail) to act cost lives. | failure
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
The dome is 30 metres high. It's a 30-___-high dome. | metre
Palm trees line the street. It's a ___-lined street. | palm
It's a tower ___ in the 1970s, with a concrete façade. (made) | built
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
🔀 | give and take | الأخذ والعطاء | Every decision involves some give and take.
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
___ you require assistance, press the red button. | Should
___ it not for the seat belt, he would have died. | Were
Supposing you ___ (win) the lottery, what would you do? | won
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
# ─────────────────────────────────────────────── 7
dict(id="history", icon="📜", title="History and memory", ar="التاريخ والذاكرة",
goals=[("I can discuss history, heritage and how societies remember the past.", "-"),
       ("I can place events in time precisely: prior to, in the wake of, throughout, up until.", "-"),
       ("I can evaluate historical sources and interpretations.", "-")],
words="""
📜 | historian | مؤرّخ | A historian studies the past.
📚 | historical | تاريخي | It's a historical novel.
🏛️ | historic | تاريخي (مهم) | It was a historic day.
🗓️ | era | حقبة | It was the end of an era.
⏳ | epoch | عصر | A new epoch began.
🕰️ | century | قرن | The fort dates from the 18th century.
🏺 | antiquity | العصور القديمة | These coins are from antiquity.
🏛️ | civilisation | حضارة | The Nabataeans built a great civilisation.
👑 | dynasty | سلالة حاكمة | The dynasty ruled for centuries.
🏰 | empire | إمبراطورية | The empire stretched across Asia.
👑 | reign | فترة حكم | During his reign, the city grew.
⚔️ | conquest | فتح، غزو | The conquest changed the region.
🛡️ | invasion | غزو | The invasion failed.
🕊️ | independence | الاستقلال | The country gained independence in 1960.
🇸🇦 | unification | التوحيد | The unification of the Kingdom was completed in 1932.
🏳️ | founding | التأسيس | Founding Day celebrates 1727.
🐪 | trade route | طريق تجاري | The incense trade route crossed Arabia.
🏺 | frankincense | اللبان | Frankincense was more valuable than gold.
⛵ | maritime | بحري | The Gulf had a rich maritime culture.
🦪 | pearl diving | الغوص على اللؤلؤ | Pearl diving was the main job in the Gulf.
🐫 | nomadic | بدوي، رحّال | Many tribes were nomadic.
🏕️ | Bedouin | بدوي | Bedouin life was hard but free.
🌴 | settlement | مستوطنة، استقرار | The oasis became a settlement.
📜 | manuscript | مخطوطة | The library has old manuscripts. The manuscript is 600 years old.
🪨 | inscription | نقش | The inscription is in Nabataean script.
🗿 | rock art | الفن الصخري | There's ancient rock art in Hail.
🏺 | archaeology | علم الآثار | Archaeology tells us about daily life.
⛏️ | excavate | ينقّب | They excavated the site for years. They plan to excavate again.
🏺 | relic | أثر، بقايا | This relic is 3,000 years old.
🧾 | primary source | مصدر أوّلي | A diary is a primary source.
📚 | secondary source | مصدر ثانوي | A textbook is a secondary source.
🧾 | archive | أرشيف | The national archive keeps old documents.
📜 | record keeping | حفظ السجلات | Record keeping was very careful.
🗣️ | oral history | التاريخ الشفهي | We recorded my grandfather's oral history.
🧓 | eyewitness | شاهد عيان | An eyewitness account is valuable.
📖 | chronicle | يؤرّخ، سجل تاريخي | The book will chronicle the war.
🗓️ | chronological | زمني، متسلسل | Put the events in chronological order.
⏳ | time period | فترة زمنية | Which time period do you like?
🔙 | retrospective | استعادي | It's a retrospective exhibition.
🧠 | collective memory | الذاكرة الجماعية | The war is part of our collective memory.
🕯️ | commemorate | يحيي ذكرى | We commemorate the founding every year.
🗿 | memorial | نصب تذكاري | There's a memorial in the square.
🏛️ | monument | أثر، نصب | The monument is 2,000 years old.
🎖️ | centenary | الذكرى المئوية | It's the centenary of the school.
🏳️ | legacy | إرث | His legacy lives on.
🧬 | ancestry | النسب | Many people research their ancestry.
🌳 | family tree | شجرة العائلة | My uncle made a family tree.
🧓 | ancestor | سلف | Our ancestors were farmers. Each ancestor had a story.
👶 | descendant | سليل | He's a descendant of the founder.
👨‍👩‍👧 | intergenerational | بين الأجيال | It's an intergenerational project.
🔁 | hand down | يورّث | Grandparents hand down stories.
🧭 | turning point in history | نقطة تحوّل في التاريخ | 1938 was a turning point in history.
🛢️ | discovery of oil | اكتشاف النفط | The discovery of oil changed everything.
🏗️ | modernisation | التحديث | Modernisation happened very fast.
🌍 | colonialism | الاستعمار | Colonialism shaped many borders.
⚖️ | revisionism | التحريفية التاريخية | Historical revisionism is dangerous.
🧠 | hindsight | الحكمة بعد فوات الأوان | Hindsight makes history look simple.
🔍 | perspective | منظور | Every historian has a perspective.
📜 | narrative | رواية، سردية | The official narrative ignored women.
🧑‍🤝‍🧑 | marginalised | مهمّش | History often ignores marginalised people.
🕵️ | myth-making | صناعة الأساطير | National myth-making is common.
🏛️ | nostalgia | الحنين إلى الماضي | There's a lot of nostalgia for the old days.
😌 | nostalgic | حنين، يحنّ للماضي | My grandmother feels nostalgic about the village.
🗓️ | bygone | ماضٍ، غابر | It's a bygone era.
🕰️ | in those days | في تلك الأيام | In those days, there were no cars.
📻 | back then | آنذاك | Back then, life was slower.
👴 | in my grandfather's time | في زمن جدي | In my grandfather's time, people walked.
🔁 | in days gone by | في الأيام الخالية | In days gone by, people walked everywhere.
⏳ | way back | منذ زمن بعيد | Way back in 1900, the town was tiny.
🔁 | as a rule | كقاعدة عامة | As a rule, people slept early.
🧓 | belong to the past | ينتمي إلى الماضي | Some traditions belong to the past.
🏛️ | rewrite history | يعيد كتابة التاريخ | Winners rewrite history.
📚 | learn from history | يتعلّم من التاريخ | We must learn from history.
🔁 | history repeats itself | التاريخ يعيد نفسه | They say history repeats itself.
🗺️ | territory | إقليم | The territory was disputed.
👑 | monarch | عاهل | The monarch built a new palace.
🏰 | fortress | حصن | The fortress protected the town.
🧱 | city wall | سور المدينة | The old city wall still stands.
⚱️ | antique | قطعة عتيقة | This vase is a valuable antique.
🖼️ | exhibit | معروض | The best exhibit is a golden mask.
🎟️ | curator | أمين متحف | The curator chose the objects.
🏛️ | heritage authority | هيئة التراث | The heritage authority protects old sites.
🔍 | genuine | حقيقي، أصلي | Is the letter genuine?
🧾 | forgery | تزوير | The painting was a forgery.
""",
partners="""
learn from history | يتعلّم من التاريخ
pass down from generation to generation | يتوارثه جيل بعد جيل
a turning point in history | نقطة تحوّل في التاريخ
collective memory | الذاكرة الجماعية
in chronological order | بالترتيب الزمني
an eyewitness account | رواية شاهد عيان
the end of an era | نهاية حقبة
rewrite history | يعيد كتابة التاريخ
"""
,
grammar=dict(title="Placing events in time", ar="-",
en="Historians place events precisely. Prior to and following (formal before and after) + noun or -ing: Prior to the discovery of oil, most people lived from trade and farming. In the wake of + event means after it and because of it. Throughout or over the course of + period means all through it. By the end of + time: completed before then. Up until + time: continuing to a point, then stopping.",
rows=[("Before / after", "prior to · following + noun", "Following unification, the country grew fast."), ("After and because of", "in the wake of + event", "In the wake of the war, trade collapsed."),
      ("All through a period", "throughout · over the course of", "Throughout the 1950s, cities grew."), ("Until a point", "up until · by the end of", "By the end of the century, the town had doubled.")],
practice="""
___ to the discovery of oil, pearl diving was the main industry. | Prior
In the ___ of the flood, the village was rebuilt. | wake
___ the 20th century, the city grew rapidly. (all through) | Throughout
By the ___ of the decade, most families had a car. | end
Up ___ 1950, the town had no electricity. | until
___ the course of the century, the population grew tenfold. | Over
___ the war, the town was rebuilt in stone. (after) | Following / After
The fortress was used ___ the Ottoman period. (all through) | throughout
"""),
say="""
Prior to the discovery of oil, pearl diving was the main industry on the coast. | -
Throughout the 20th century, the region changed beyond recognition. | -
The discovery of oil was a turning point in the region's history. | -
History is written by the winners, so we need many perspectives. | -
These traditions have been passed down from generation to generation. | -
In the wake of unification, new roads linked the towns. | -
""",
dialog="""
A | What was life like here before oil? | -
B | Prior to the 1930s, most people lived from trade, farming or pearl diving. | -
A | And then everything changed? | -
B | Not overnight. Over the course of a few decades, towns grew into cities. | -
A | Does your grandfather remember it? | -
B | Yes. Up until the 1960s, his village had no electricity at all. | -
""",
talk=[("What was life like in your country 100 years ago?", "-", "Prior to ___, people ___."),
      ("Describe a big change in your country's history.", "-", "In the wake of ___, ___."),
      ("Why is it important to learn history?", "-", "If we don't learn from history, ___."),
      ("Can we trust history books?", "-", "Every historian has a perspective, so ___.")],
challenge=("Tell the story of your town or country in 60 seconds, in order. Use prior to, in the wake of, throughout and up until.", "-"),
speaking=dict(
    part1=["Did you like history at school?", "Do you enjoy visiting museums?",
           "What period of history interests you most?", "Do older people in your family talk about the past?"],
    part2=dict(topic="Describe a historical place or event that you find interesting.",
               points=["what it is", "when it happened or was built", "how you learned about it", "and explain why it interests you"]),
    part3=["Why should young people learn about history?", "Is it important to keep old traditions?",
           "How will people in the future remember our time?"])),

# ─────────────────────────────────────────────── 8
dict(id="automation", icon="🤖", title="Work and automation", ar="العمل والأتمتة",
goals=[("I can discuss how technology and AI are changing work.", "-"),
       ("I can talk about the future from the past: was going to, was about to, would.", "-"),
       ("I can argue about the benefits and dangers of automation.", "-")],
words="""
🤖 | AI-powered | مدعوم بالذكاء الاصطناعي | It's an AI-powered app.
🧠 | generative AI | الذكاء الاصطناعي التوليدي | Generative AI can write essays.
💬 | chatbot | روبوت محادثة | The bank uses a chatbot.
🧠 | algorithmic | خوارزمي | Algorithmic decisions affect our lives.
🧠 | neural network | شبكة عصبية | A neural network learns from data.
📊 | big data | البيانات الضخمة | Big data helps companies predict demand.
🤖 | industrial robot | روبوت صناعي | The industrial robot works 24 hours a day.
🏭 | assembly line | خط التجميع | Robots work on the assembly line.
⚙️ | mechanise | يُمكنن | Farming was mechanised in the 20th century. They plan to mechanise it further.
🔁 | automate | يؤتمت | Many tasks will be automated. We can automate the reports.
🤖 | automated system | نظام مؤتمت | The automated system sorts the parcels.
🧑‍💻 | human oversight | الإشراف البشري | AI needs human oversight.
🧑‍🤝‍🧑 | human-centred | محوره الإنسان | We need human-centred technology.
📉 | job displacement | إحلال الوظائف | Automation causes job displacement.
📉 | job losses | فقدان الوظائف | The factory announced job losses.
🔁 | redundancy | التسريح من العمل | He took voluntary redundancy.
🆕 | new roles | أدوار جديدة | Technology creates new roles.
🎓 | retrain | يعيد التدريب | Workers need to retrain.
🔁 | reskilling | إعادة التأهيل المهني | Reskilling is essential.
🧑‍🏫 | continuous learning | التعلّم المستمر | Continuous learning is the new normal.
🧠 | originality | الأصالة | Originality is hard to automate.
🤝 | emotional labour | العمل العاطفي | Nursing involves emotional labour.
🧩 | complex problem-solving | حل المشكلات المعقدة | Complex problem-solving is in demand.
🧑‍⚕️ | care work | أعمال الرعاية | Care work is hard to automate.
🧑‍💼 | knowledge worker | عامل معرفة | A knowledge worker uses AI tools every day.
🖥️ | routine task | مهمة روتينية | A routine task is easy to automate.
🔁 | monotonous | رتيب | Monotonous jobs will disappear.
📈 | efficiency gains | مكاسب الكفاءة | AI brings efficiency gains.
💰 | cost-cutting | خفض التكاليف | Automation is often about cost-cutting.
📊 | output | الإنتاج، المخرجات | Output doubled after automation.
⚖️ | labour market | سوق العمل | The labour market is changing fast.
🧑‍🏭 | low-skilled | منخفض المهارة | Low-skilled jobs are at risk.
🧑‍🔬 | high-skilled | عالي المهارة | High-skilled jobs are growing.
📉 | wage stagnation | ركود الأجور | Wage stagnation is a problem.
⚖️ | universal basic income | الدخل الأساسي الشامل | Some suggest a universal basic income.
🧾 | safety net | شبكة أمان | We need a social safety net.
🏢 | workforce planning | تخطيط القوى العاملة | Workforce planning prepares for change.
🤝 | trade union | نقابة عمالية | The trade union opposed the changes.
📜 | collective bargaining | المفاوضة الجماعية | Collective bargaining protects pay.
⏰ | working week | أسبوع العمل | Will the working week get shorter?
🏠 | hybrid working | العمل الهجين | Hybrid working is popular.
🌍 | offshore | خارج البلاد | They moved jobs offshore.
🧑‍💻 | platform work | العمل عبر المنصات | Platform work offers flexibility but little security.
📱 | gig worker | عامل مستقل مؤقت | Gig workers have few rights. A gig worker has no pension.
🔒 | job stability | الاستقرار الوظيفي | Job stability is falling.
😟 | precarious | غير مستقر، هشّ | Many young people have precarious jobs.
🧠 | technological unemployment | البطالة التقنية | Is technological unemployment real?
🔮 | futurist | مستشرف للمستقبل | One futurist predicted flying cars.
📉 | outdated | عفا عليه الزمن | Some skills will become outdated.
🚀 | emerging technology | التقنية الناشئة | Emerging technology creates new jobs.
🧩 | disrupt | يُحدث اضطرابًا | AI will disrupt many industries.
🔄 | augment | يعزّز | AI can augment human work.
🤝 | human-machine collaboration | التعاون بين الإنسان والآلة | Human-machine collaboration is the future.
🧠 | machine learning model | نموذج تعلّم آلي | The machine learning model predicts sales.
🗂️ | training data | بيانات التدريب | The training data was biased.
⚖️ | algorithmic bias | التحيّز الخوارزمي | Algorithmic bias can be unfair.
🔍 | answerable | محاسَب | Who is answerable for AI mistakes?
🔐 | data privacy | خصوصية البيانات | Data privacy is a concern.
📜 | regulation of AI | تنظيم الذكاء الاصطناعي | The regulation of AI is urgent.
⚖️ | morally | أخلاقيًا | Is it morally right to replace workers?
🧠 | superintelligence | الذكاء الفائق | Some fear superintelligence.
🤖 | autonomous | ذاتي التشغيل | Autonomous trucks are being tested.
🚚 | driverless | بلا سائق | Driverless taxis are already here.
🏥 | diagnostic tool | أداة تشخيص | AI is a powerful diagnostic tool.
🏦 | fintech | التقنية المالية | Fintech is booming in Riyadh.
📈 | productivity boom | طفرة إنتاجية | AI may cause a productivity boom.
🧑‍🏫 | upskilling programme | برنامج تطوير المهارات | The upskilling programme is free.
🎓 | STEM | العلوم والتقنية والهندسة والرياضيات | We need more STEM graduates.
🌐 | digital transformation | التحوّل الرقمي | Digital transformation is a national goal.
💼 | future-proof | مقاوم للتقادم | Is your job future-proof?
🔮 | was going to | كان سيـ | I was going to study law, but I chose AI.
⏳ | was about to | كان على وشك | I was about to leave when the robot broke.
🔁 | nobody imagined | لم يتخيّل أحد | Nobody imagined how fast it would happen.
📅 | was to | كان مقرّرًا أن | The factory was to close in 2020.
🗣️ | was supposed to | كان من المفترض أن | The software was supposed to save time.
🔮 | was due to | كان من المقرّر | The new system was due to start in May.
""",
partners="""
job displacement | إحلال الوظائف
a routine task | مهمة روتينية
human oversight | الإشراف البشري
a social safety net | شبكة أمان اجتماعي
algorithmic bias | التحيّز الخوارزمي
future-proof your career | تحصّن مسارك المهني من التقادم
digital transformation | التحوّل الرقمي
augment, not replace | يعزّز ولا يستبدل
"""
,
grammar=dict(title="The future in the past", ar="-",
en="To talk about the future from a point in the past, change the future form into the past. will → would: In 1990, nobody knew that phones would change everything. going to → was going to (a plan that often didn't happen): I was going to study law. about to → was about to (very near): I was about to leave. Formal: was to / was due to (planned): The factory was to close in 2020.",
rows=[("Prediction", "would + verb", "They thought robots would take every job."), ("Plan", "was / were going to + verb", "I was going to retrain, but I got promoted."),
      ("Very near", "was / were about to + verb", "We were about to sign when the deal fell through."), ("Formal plan", "was to / was due to + verb", "The system was due to launch in May.")],
practice="""
In 1995, few people imagined that the internet ___ change everything. | would
I was ___ to study medicine, but I changed my mind. | going
We were ___ to start the meeting when the power went off. | about
The new factory was ___ to open in 2020, but it was delayed. | due
They thought robots ___ replace all factory workers. | would
She said she ___ call me the next day, but she forgot. | would
The plan ___ to cut costs, but it failed. (was supposed) | was
Nobody imagined that robots ___ one day write poetry. | would
"""),
say="""
Twenty years ago, few people imagined that AI would write essays. | -
Routine tasks are the easiest to automate, while care work is the hardest. | -
I was going to study accounting, but I realised it might not be future-proof. | -
AI should augment human work, not replace it, and it needs human oversight. | -
Workers will need to retrain throughout their careers. | -
Algorithmic bias shows that technology isn't neutral. | -
""",
dialog="""
A | My company was going to replace the call centre with a chatbot. | -
B | Was going to? What happened? | -
A | They were about to launch it when customers complained in the trial. | -
B | So the staff kept their jobs? | -
A | Yes, but they're retraining. The chatbot handles routine questions, and people handle the complex ones. | -
B | That's the best model: AI to augment people, not replace them. | -
""",
talk=[("Will AI take your job one day?", "-", "Parts of it might be automated, but ___."),
      ("Describe a plan that didn't happen.", "-", "I was going to ___, but ___."),
      ("What skills will be most valuable in the future?", "-", "Skills such as ___ will be in demand because ___."),
      ("Should governments limit automation?", "-", "It could be argued that ___.")],
challenge=("Talk for 60 seconds about AI and work: what people thought would happen, what is happening now, and how workers can prepare.", "-"),
speaking=dict(
    part1=["Do you use AI tools?", "What job did you want to do when you were a child?",
           "Has technology changed how you work or study?", "Would you trust a robot doctor?"],
    part2=dict(topic="Describe a job that you think will disappear in the future.",
               points=["what the job is", "what people in the job do", "why it might disappear", "and explain how you feel about this change"]),
    part3=["Which jobs are hardest to automate? Why?", "Should companies that use robots pay more tax?",
           "How should schools prepare children for an automated world?"])),
# ─────────────────────────────────────────────── 9
dict(id="conservation", icon="🐆", title="Conservation", ar="الحفاظ على الطبيعة",
goals=[("I can discuss biodiversity, conservation and environmental policy.", "-"),
       ("I can make formal recommendations: It is essential that… We recommend that…", "-"),
       ("I can propose and evaluate solutions to environmental problems.", "-")],
words="""
🐆 | biodiversity | التنوّع البيولوجي | Biodiversity is declining worldwide.
🌿 | ecosystem | النظام البيئي | The coral reef is a fragile ecosystem.
🌍 | ecological | بيئي | It's an ecological disaster.
🐾 | fauna | الحياة الحيوانية | The region's fauna is unique.
🌱 | flora | الحياة النباتية | The flora of Asir is rich.
🐆 | Arabian leopard | النمر العربي | The Arabian leopard is critically endangered.
🦌 | Arabian oryx | المها العربي | The Arabian oryx was saved from extinction.
🦅 | bird of prey | طائر جارح | Falcons are birds of prey. A bird of prey hunts small animals.
🐢 | sea turtle | سلحفاة بحرية | Sea turtles nest on Red Sea beaches. A sea turtle can live for 80 years.
🐋 | marine mammal | ثدييات بحرية | Dolphins are marine mammals. A whale is a marine mammal.
🪸 | coral bleaching | ابيضاض المرجان | Coral bleaching is caused by warm water.
🌿 | mangrove | غابة القرم (المانغروف) | Mangroves protect the coast. Every mangrove absorbs carbon.
⚠️ | critically endangered | مهدّد بالانقراض بشدة | The species is critically endangered.
📉 | vulnerable species | نوع معرّض للخطر | It's a vulnerable species.
☠️ | extinction | الانقراض | Many species face extinction.
🔄 | reintroduce | يعيد إطلاق (نوع إلى بيئته) | They reintroduced the oryx to the wild. They want to reintroduce leopards too.
🐾 | captive breeding | التكاثر في الأسر | Captive breeding saved the oryx.
🌍 | in the wild | في البرية | There are only 200 left in the wild.
🏞️ | nature reserve | محمية طبيعية | It's a nature reserve.
🛡️ | protected area | منطقة محمية | Hunting is banned in protected areas. This protected area is huge.
🧑‍🌾 | ranger | حارس محمية | Rangers protect the animals. A ranger patrols the reserve.
🔫 | poaching | الصيد الجائر غير المشروع | Poaching is a major threat.
🦏 | poacher | صيّاد غير شرعي | The poachers were arrested. A poacher was caught.
🛒 | illegal wildlife trade | التجارة غير المشروعة بالحياة البرية | The illegal wildlife trade is huge.
🏞️ | habitat loss | فقدان الموائل | Habitat loss is the biggest threat.
🪓 | logging | قطع الأشجار | Illegal logging destroys forests.
🌾 | land degradation | تدهور الأراضي | Overgrazing causes land degradation.
🐐 | overgrazing | الرعي الجائر | Overgrazing turns grassland into desert.
🏜️ | sand encroachment | زحف الرمال | Sand encroachment threatens the villages.
🌳 | reforestation | إعادة التشجير | The Green Initiative aims at reforestation.
🌱 | afforestation | التشجير | Afforestation can cool the land.
🌍 | Saudi Green Initiative | مبادرة السعودية الخضراء | The Saudi Green Initiative plans to plant ten billion trees.
🧬 | genetic diversity | التنوّع الجيني | Small populations lose genetic diversity.
🔗 | food chain | السلسلة الغذائية | Insects are vital in the food chain.
🐝 | pollinator | ملقّح | Bees are essential pollinators. Every pollinator matters.
🦟 | invasive species | نوع غازٍ | Invasive species harm local wildlife. An invasive species spreads fast.
🧪 | contamination | التلوّث، التلويث | Water contamination killed the fish.
🛢️ | oil spill | تسرّب نفطي | The oil spill harmed seabirds.
🧴 | microplastics | جزيئات البلاستيك الدقيقة | Microplastics are found in fish.
🌊 | ocean acidification | تحمّض المحيطات | Ocean acidification threatens coral.
🌊 | blue carbon | الكربون الأزرق | Mangroves and seagrass store blue carbon.
🌳 | carbon sink | مصرف الكربون | Forests are a carbon sink.
📊 | carbon offset | تعويض الكربون | Airlines sell carbon offsets. A carbon offset funds new trees.
🏭 | decarbonise | يزيل الكربون | Heavy industry must decarbonise.
🏭 | renewable sources | المصادر المتجدّدة | Half our power comes from renewable sources.
🔋 | energy transition | التحوّل في الطاقة | The energy transition will take decades.
🌍 | environmentalist | ناشط بيئي | Environmentalists oppose the dam. An environmentalist spoke at the meeting.
🧑‍🔬 | conservationist | مختص في الحفاظ على الطبيعة | A conservationist runs the project.
🏛️ | environmental policy | السياسة البيئية | Environmental policy is getting stricter.
📜 | environmental impact assessment | تقييم الأثر البيئي | Every big project needs an environmental impact assessment.
🐺 | keystone species | نوع محوري | The leopard is a keystone species.
🌱 | stewardship | الرعاية والإشراف | We have a duty of stewardship for the land.
🙏 | custodian | حارس، أمين على | Every citizen is a custodian of the land.
🧑‍🤝‍🧑 | indigenous knowledge | المعرفة المحلية الأصيلة | Indigenous knowledge helps conservation.
🐪 | traditional practices | الممارسات التقليدية | Traditional practices protected the land.
💧 | water conservation | ترشيد المياه | Water conservation is vital in deserts.
🚰 | groundwater | المياه الجوفية | Farms are using up groundwater.
🌧️ | rainfall | هطول الأمطار | Rainfall is very low.
🏜️ | arid | قاحل | It's an arid region.
🌵 | drought-resistant | مقاوم للجفاف | Plant drought-resistant trees.
🧑‍🌾 | regenerative farming | الزراعة التجديدية | Regenerative farming restores the soil.
🌱 | rewilding | إعادة التوحيش (إعادة الطبيعة لحالتها) | Rewilding brings back natural habitats.
🏞️ | wildlife corridor | ممرّ للحياة البرية | Wildlife corridors connect habitats. A wildlife corridor lets animals move.
📡 | tracking collar | طوق تتبّع | The leopard wears a tracking collar.
📸 | camera trap | كاميرا مراقبة الحياة البرية | A camera trap photographed the leopard.
📊 | population count | إحصاء أعداد | The population count showed an increase.
📈 | rebound | ينتعش، يرتدّ | The population began to rebound.
🔙 | bring back from the brink | يعيد من حافة الانقراض | They brought the oryx back from the brink. Can we bring back from the brink other species?
🧾 | ecotourism revenue | عائدات السياحة البيئية | Ecotourism revenue funds conservation.
⚖️ | trade-off between | موازنة بين | There's a trade-off between growth and nature.
🛑 | moratorium | وقف مؤقت | They declared a moratorium on hunting.
🎯 | it is essential that | من الضروري أن | It is essential that hunting be banned.
📋 | we recommend that | نوصي بأن | We recommend that the area be protected.
🙏 | it is vital that | من الحيوي أن | It is vital that every country act now.
🗣️ | insist that | يصرّ على أن | Scientists insist that action be taken.
📜 | propose that | يقترح أن | They propose that a new reserve be created.
⚠️ | it is imperative that | من المحتّم أن | It is imperative that we stop poaching.
🧾 | demand that | يطالب بأن | Activists demand that the forest be protected.
🔍 | it is crucial that | من الأهمية بمكان أن | It is crucial that we protect the coral.
""",
partners="""
bring back from the brink | يعيد من حافة الانقراض
habitat loss | فقدان الموائل
critically endangered species | أنواع مهدّدة بشدة
the illegal wildlife trade | التجارة غير المشروعة بالحياة البرية
a carbon sink | مصرف كربون
aim for net zero | يهدف إلى صفر انبعاثات
the energy transition | التحوّل في الطاقة
it is essential that | من الضروري أن
"""
,
grammar=dict(title="The subjunctive in formal recommendations", ar="-",
en="After verbs and phrases of necessity or suggestion (recommend, insist, propose, demand, suggest, It is essential / vital / crucial / imperative that…), formal English uses the base form of the verb for every person, with no -s and no past tense: We recommend that the area be protected. It is essential that every country act now. Negative: that it not be built. In less formal English, should + verb is also correct: We suggest that it should be protected.",
rows=[("Recommend / suggest", "that + subject + base verb", "They recommend that he stay."), ("It is + adjective", "It is essential / vital that + base verb", "It is vital that she be informed."),
      ("Passive", "that + subject + be + p.p.", "We propose that the forest be protected."), ("Negative", "that + subject + not + base verb", "It's crucial that it not be delayed.")],
practice="""
We recommend that the area ___ protected. | be
It is essential that every country ___ (act) now. | act
They insist that the company ___ (stop) logging. | stop
It is vital that the reef not ___ damaged. | be
The report proposes that hunting ___ banned. | be
It is crucial that he ___ (be) told the truth. | be
They demanded that the factory ___ (close). | close
We suggest that every school ___ (plant) trees. | plant
"""),
say="""
The Arabian oryx was brought back from the brink by captive breeding. | -
Habitat loss is the biggest threat to biodiversity. | -
It is essential that poaching be stopped and that rangers be given more support. | -
Mangroves are a carbon sink and protect the coast from storms. | -
We recommend that every major project have an environmental impact assessment. | -
Conservation works best when it includes local and indigenous knowledge. | -
""",
dialog="""
A | Did you know the Arabian leopard is critically endangered? | -
B | Yes. There are fewer than 200 left in the wild. | -
A | What's being done? | -
B | There's a captive breeding programme, and camera traps are used to track them. | -
A | Is it enough? | -
B | Experts insist that their habitat be protected too. It's essential that the mountains stay wild. | -
""",
talk=[("What's the biggest environmental threat in your region?", "-", "It is probably ___, because ___."),
      ("Make three recommendations to protect wildlife.", "-", "We recommend that ___. It is essential that ___."),
      ("Is economic growth more important than nature?", "-", "There's a trade-off between ___."),
      ("Describe a conservation success story.", "-", "The ___ was brought back from the brink by ___.")],
challenge=("Give a 60-second formal proposal to protect an endangered species or place. Use the subjunctive at least twice.", "-"),
speaking=dict(
    part1=["Do you enjoy spending time in nature?", "Have you ever seen wild animals?",
           "Is there a national park near where you live?", "Do you do anything to protect the environment?"],
    part2=dict(topic="Describe a place of natural beauty that should be protected.",
               points=["where it is", "what it looks like", "what threatens it", "and explain why it should be protected"]),
    part3=["Why is biodiversity important for humans?", "Should zoos exist?",
           "Who should pay to protect the environment?"])),

# ─────────────────────────────────────────────── 10
dict(id="creativity", icon="🎨", title="Creativity", ar="الإبداع",
goals=[("I can discuss creativity, inspiration and the creative industries.", "-"),
       ("I can add emphasis with do / did, fronting and what-clauses.", "-"),
       ("I can talk about art, originality and AI-generated work.", "-")],
words="""
🎨 | creative process | العملية الإبداعية | Everyone's creative process is different.
💡 | inspiration | إلهام | Where do you get your inspiration?
🌟 | ideation | توليد الأفكار | Ideation is the first stage of design.
🔭 | visionary | صاحب رؤية | She's a visionary architect.
💡 | inventive | مبتكِر | It's an inventive solution.
🎭 | artistic | فني | She comes from an artistic family.
🖌️ | artistic expression | التعبير الفني | Art is a form of artistic expression.
🎯 | pastiche | محاكاة أسلوبية | The song is a pastiche of old pop music.
🧬 | derivative | مقلَّد، غير أصيل | The film felt derivative.
🔁 | cliché | عبارة مبتذلة | The ending was a cliché.
✨ | trend-setting | رائد في صنع الموضة | It was a trend-setting design.
🧩 | unconventional | غير تقليدي | She has an unconventional style.
🔀 | genre-bending | يمزج الأنواع | It's a genre-bending novel.
🎼 | composition | تأليف (موسيقي)، تكوين | The composition is beautiful.
🎹 | compose | يؤلّف (موسيقى) | He composed the music. She can compose music.
🎬 | screenplay | سيناريو | She wrote the screenplay.
🎥 | cinematography | التصوير السينمائي | The cinematography is stunning.
🖼️ | watercolour | ألوان مائية | She paints in watercolour.
🖌️ | canvas | لوحة قماشية | The canvas is huge.
🗿 | sculptor | نحّات | The sculptor works in stone.
🎨 | installation | عمل تركيبي | The installation fills the whole room.
🖼️ | contemporary art | الفن المعاصر | Contemporary art can be confusing.
🏛️ | art movement | حركة فنية | Cubism was an art movement.
🎭 | performing arts | الفنون الأدائية | The performing arts are growing in Riyadh.
🎶 | musician | موسيقي | He's a talented musician.
🧑‍🎨 | creative industries | الصناعات الإبداعية | The creative industries employ millions.
🎮 | game design | تصميم الألعاب | Game design combines art and code.
🎬 | film industry | صناعة السينما | The Saudi film industry is booming.
📚 | publishing | النشر | Publishing has gone digital.
🎨 | graphic designer | مصمّم جرافيك | She's a freelance graphic designer.
✍️ | copywriter | كاتب إعلانات | The copywriter wrote the slogan.
🎙️ | podcaster | صانع بودكاست | He's a popular podcaster.
🧠 | brainstorming | العصف الذهني | Start with brainstorming.
🧩 | reframe | يعيد صياغة | Try to reframe the problem.
💭 | divergent thinking | التفكير التباعدي | Divergent thinking produces many ideas.
🌀 | creative block | انسداد إبداعي | I've got creative block.
⏳ | incubation | الاختمار (للفكرة) | Ideas need a period of incubation.
💡 | flash of inspiration | ومضة إلهام | It came in a flash of inspiration.
🎯 | muse | مصدر إلهام | Her city is her muse.
🧘 | flow state | حالة التدفّق | Artists talk about the flow state.
🧑‍🎨 | self-expression | التعبير عن الذات | Art is self-expression.
❤️ | passion project | مشروع شغف | The film was a passion project.
🏡 | artist residency | إقامة فنية | She won an artist residency in AlUla.
💰 | patron | راعٍ (للفنون) | A rich patron supported the young painter.
🏛️ | arts funding | تمويل الفنون | Arts funding has increased.
🖼️ | magnum opus | أعظم أعمال الفنان | The novel is his magnum opus.
🏆 | critically acclaimed | مشهود له من النقاد | The film was critically acclaimed.
👀 | provocative | استفزازي، مثير للجدل | The installation is deliberately provocative.
😐 | pretentious | متكلّف، مدّعٍ | Some modern art is pretentious.
🤔 | abstract | تجريدي | I don't understand abstract art.
🎨 | figurative | تصويري | Figurative art shows real things.
🔍 | ambiguity | الغموض، الالتباس | The ambiguity of the ending is deliberate.
🧠 | in the eye of the beholder | الجمال في عين الناظر | Beauty is in the eye of the beholder.
🎯 | intention | قصد، نيّة | What was the artist's intention?
🖼️ | evoke | يستحضر، يثير | Colours can evoke strong feelings.
💬 | convey emotion | ينقل المشاعر | Music can convey emotion.
🎭 | symbolism | الرمزية | The film is full of symbolism.
🔁 | reinterpret | يعيد تفسير | She likes to reinterpret traditional designs.
🏺 | traditional motifs | زخارف تقليدية | The designer uses traditional motifs.
🧵 | Sadu weaving | نسيج السدو | Sadu weaving is a Bedouin art.
🎨 | Al-Qatt Al-Asiri | القط العسيري | Al-Qatt Al-Asiri is a colourful wall art.
🤖 | AI-generated | مولَّد بالذكاء الاصطناعي | Is AI-generated art real art?
⚖️ | authorship | الإسناد إلى المؤلف | Authorship of AI art is unclear.
📜 | copyright infringement | انتهاك حقوق النشر | It was a copyright infringement.
🧠 | human touch | اللمسة البشرية | Art needs a human touch.
🔁 | mimic | يحاكي، يقلّد | AI can mimic any style.
🎨 | craftsmanship | الحِرفية | The craftsmanship is excellent.
🧑‍🏫 | nurture creativity | ينمّي الإبداع | Schools should nurture creativity.
🧒 | stifle | يخنق، يكبت | Strict rules can stifle creativity.
🎯 | constraint | قيد | A time constraint can boost creativity.
🔓 | freedom of expression | حرية التعبير | Artists need freedom of expression.
🧭 | trailblazer | رائد، شقّ الطريق | She was a trailblazer for Saudi women artists.
🌍 | cultural exchange | التبادل الثقافي | Art festivals promote cultural exchange.
🎟️ | biennale | بينالي (معرض كل سنتين) | The Diriyah Biennale attracts artists from everywhere.
🙌 | do believe | يؤمن حقًا (توكيد) | I do believe that everyone is creative.
✅ | did enjoy | استمتع فعلًا (توكيد) | I did enjoy the exhibition.
🎯 | what I love about | ما أحبه في | What I love about her work is the colour.
🔝 | little by little | شيئًا فشيئًا | Little by little, the idea took shape.
⭐ | not once | ولا مرة واحدة | Not once did she give up.
""",
partners="""
a flash of inspiration | ومضة إلهام
creative block | انسداد إبداعي
open to interpretation | قابل للتأويل
critically acclaimed | مشهود له من النقاد
nurture creativity | ينمّي الإبداع
stifle creativity | يخنق الإبداع
a passion project | مشروع شغف
the human touch | اللمسة البشرية
"""
,
grammar=dict(title="Emphasis: do / did, fronting and what-clauses", ar="-",
en="Add do, does or did before the main verb to stress that something is true, especially in contrast: I didn't like the film, but I did enjoy the music. Front a phrase to focus on it: Beautiful it certainly is; original, it isn't. Use What-clauses to highlight: What I love about her work is the colour. These help you sound natural and persuasive in IELTS speaking.",
rows=[("Emphatic do", "do / does / did + base verb", "I do think everyone is creative."), ("Contrast", "…, but I did + verb", "It was long, but it did make me think."),
      ("What-clause", "What + clause + is / was…", "What surprised me was the size."), ("Fronting", "Adjective / phrase first", "Expensive it may be, but it's worth it.")],
practice="""
I didn't like the plot, but I ___ enjoy the music. | did
I ___ believe that everyone can be creative. | do
___ I love about her paintings is the colour. | What
She ___ seem talented, doesn't she? | does
What surprised me ___ the size of the sculpture. | was
It ___ look difficult, but it's actually easy. | does / may
What she did ___ paint the whole wall blue. | was
Beautiful it ___ be, but it's not practical. | may / might
"""),
say="""
I do believe that everyone is creative in some way. | -
What I love about Sadu weaving is its geometric patterns. | -
Strict rules can stifle creativity, but constraints can also help it. | -
I didn't understand the installation, but it did make me think. | -
AI can mimic a style, but it can't replace the human touch. | -
The Diriyah Biennale has made Riyadh a centre of cultural exchange. | -
""",
dialog="""
A | What did you think of the AI art exhibition? | -
B | I wasn't sure about it, but it did make me think. | -
A | Do you think it's real art? | -
B | What worries me is authorship. Who is the artist: the AI or the person who wrote the prompt? | -
A | I do think the human choices matter. | -
B | True. Clever it may be, but it still lacks the human touch for me. | -
""",
talk=[("Do you think you're a creative person?", "-", "I do think ___, although ___."),
      ("Describe a piece of art that moved you.", "-", "What I loved about it was ___."),
      ("Is AI-generated art real art?", "-", "What worries me is ___."),
      ("Do schools kill creativity?", "-", "Strict rules can ___. However, ___.")],
challenge=("Talk for 60 seconds about creativity: where ideas come from, how schools can nurture it and whether AI threatens it. Use emphatic do and a what-clause.", "-"),
speaking=dict(
    part1=["Do you have any creative hobbies?", "Did you enjoy art at school?",
           "Do you like visiting galleries?", "What kind of music inspires you?"],
    part2=dict(topic="Describe a creative person you admire.",
               points=["who this person is", "what they create", "how you know about them", "and explain why you admire them"]),
    part3=["Can creativity be taught?", "Should governments fund the arts?",
           "Will AI make human artists less important?"])),
# ─────────────────────────────────────────────── 11
dict(id="power", icon="🏛️", title="Power and society", ar="السلطة والمجتمع",
goals=[("I can discuss governance, institutions and civic life.", "-"),
       ("I can avoid repetition with ellipsis and substitution: so, not, do so, one.", "-"),
       ("I can argue about rights, responsibilities and public trust.", "-")],
words="""
🏛️ | good governance | الحوكمة الرشيدة | Good governance builds trust.
⚖️ | checks and balances | الضوابط والتوازنات | Checks and balances limit power.
🔍 | integrity | النزاهة | Public officials must show integrity.
🧾 | public trust | الثقة العامة | Corruption destroys public trust.
💸 | cronyism | محاباة المقرّبين | Cronyism weakens institutions.
🕵️ | anti-corruption | مكافحة الفساد | Nazaha is the anti-corruption authority.
🏢 | public institution | مؤسسة عامة | Every public institution must publish its budget.
🏛️ | ministry | وزارة | The ministry issued new rules.
🧑‍💼 | civil servant | موظف حكومي | He's a senior civil servant.
📜 | red tape | الروتين الإداري | Digital services cut red tape.
🧑‍⚖️ | judiciary | السلطة القضائية | The judiciary must be independent.
🏛️ | legislature | السلطة التشريعية | The legislature passed the law.
⚙️ | cabinet | مجلس الوزراء | The cabinet approved the budget.
🗳️ | consultative council | مجلس الشورى | The Consultative Council reviews new laws.
🏙️ | city council | المجلس البلدي | The city council maintains the parks.
📍 | local authority | سلطة محلية | The local authority approved the plan.
🗺️ | decentralisation | اللامركزية | Decentralisation gives regions more power.
👑 | monarchy | نظام ملكي | Saudi Arabia is a monarchy.
🗳️ | pluralism | التعدّدية | Pluralism allows different views.
🧑‍🤝‍🧑 | civil society | المجتمع المدني | Civil society includes charities and clubs.
🤲 | non-profit sector | القطاع غير الربحي | The non-profit sector is growing.
🙋 | civic engagement | المشاركة المدنية | Volunteering is a form of civic engagement.
🏅 | civic duty | واجب وطني | Voting is a civic duty.
🧾 | citizenship | المواطنة | Good citizenship means taking part.
📜 | constitution | دستور | The constitution limits power.
🧑‍⚖️ | rule of law | سيادة القانون | Nobody is above the rule of law.
⚖️ | separation of powers | الفصل بين السلطات | The separation of powers prevents abuse.
🛡️ | civil liberties | الحريات المدنية | Civil liberties must be protected.
🗣️ | media freedom | حرية الإعلام | Media freedom varies from country to country.
📺 | state media | الإعلام الرسمي | State media covered the visit.
📰 | free press | صحافة حرة | A free press holds leaders to account.
📢 | interest group | جماعة مصالح | Every interest group wants influence.
🧑‍🤝‍🧑 | public sentiment | المزاج العام | Public sentiment turned against the plan.
📊 | straw poll | استطلاع سريع غير رسمي | We took a straw poll in class.
🗳️ | plebiscite | استفتاء شعبي | A plebiscite decided the border.
🧑‍💼 | lobbying | الضغط السياسي | Lobbying by big companies is controversial.
💼 | vested interest | مصلحة خاصة | Some groups have a vested interest.
🔄 | reform | إصلاح | Every reform takes time.
🏗️ | reformist | إصلاحي | He was a reformist leader.
📈 | overhaul | إصلاح شامل | The system needs a complete overhaul.
🧭 | national vision | رؤية وطنية | Vision 2030 is a national vision for the future.
📋 | public consultation | استشارة عامة | There was a public consultation on the plan.
🧑‍⚖️ | statutory | قانوني، منصوص عليه نظامًا | It's a statutory requirement.
🏛️ | regulator | جهة تنظيمية | The regulator fined the bank.
🧾 | compliance | الامتثال | Compliance with the rules is checked.
🚔 | policing | العمل الشُّرطي | Community policing builds trust.
🛡️ | national security | الأمن الوطني | It's a matter of national security.
🌐 | sovereignty | السيادة | Every state defends its sovereignty.
🤝 | diplomacy | الدبلوماسية | The crisis was solved by diplomacy.
🕊️ | mediation | الوساطة | Saudi mediation helped end the conflict.
🌍 | geopolitics | الجغرافيا السياسية | Oil shapes geopolitics.
🧑‍🤝‍🧑 | alliance | تحالف | The two countries formed an alliance.
🚫 | embargo | حظر تجاري | They imposed an embargo on arms.
🗺️ | soft power | القوة الناعمة | Sport and culture are forms of soft power.
💪 | hard power | القوة الصلبة | Hard power means military and economic force.
🏛️ | statesman | رجل دولة | He was a respected statesman.
👥 | bottom-up | من القاعدة إلى القمة | It was a bottom-up campaign.
📣 | activism | النشاط الحقوقي | Online activism can be powerful.
✊ | social movement | حركة اجتماعية | The social movement grew quickly.
🧑‍🤝‍🧑 | disenfranchised | محروم من حقوقه | Disenfranchised groups need a voice.
⚖️ | social justice | العدالة الاجتماعية | Social justice is a key value.
📉 | inequality gap | فجوة اللامساواة | The inequality gap is widening.
🏠 | welfare state | دولة الرعاية | Some countries have a strong welfare state.
🤲 | social safety net | شبكة الأمان الاجتماعي | The social safety net helps the poor.
🧾 | taxation | الضرائب | Taxation funds public services.
💰 | public spending | الإنفاق العام | Public spending rose this year.
📊 | fiscal policy | السياسة المالية | Fiscal policy affects growth.
🏛️ | elite | النخبة | Power was held by a small elite.
🧑‍🤝‍🧑 | meritocracy | الجدارة، حكم الكفاءة | A meritocracy rewards ability.
👔 | graft | الكسب غير المشروع | The official was jailed for graft.
🎯 | abuse of power | إساءة استخدام السلطة | It was an abuse of power.
🧭 | moral authority | السلطة الأخلاقية | He lost his moral authority.
👁️ | oversight | الرقابة والإشراف | The council has oversight of the budget.
📢 | ombudsman | أمين المظالم | Citizens can complain to the ombudsman.
🔁 | I think so | أظن ذلك | Will the law change? I think so.
🚫 | I hope not | آمل ألّا | Will taxes rise? I hope not.
✅ | do so | يفعل ذلك | Many people wanted to vote but couldn't do so.
🔁 | if so | إن كان كذلك | Is it legal? If so, why is it banned?
❌ | if not | وإلا، إن لم يكن | Are you a member? If not, you can join.
🔁 | the former | الأول (من اثنين) | Of the two options, I prefer the former.
🔁 | the latter | الأخير (من اثنين) | Ministers and judges both have power, but the latter are independent.
""",
partners="""
hold leaders to account | يحاسب القادة
public trust | الثقة العامة
the rule of law | سيادة القانون
under public scrutiny | تحت رقابة الرأي العام
an abuse of power | إساءة استخدام السلطة
civic engagement | المشاركة المدنية
a grassroots movement | حركة شعبية
soft power | القوة الناعمة
"""
,
grammar=dict(title="Ellipsis and substitution", ar="-",
en="To avoid repeating words, English replaces or leaves them out. Use so / not after think, hope, expect, suppose, I'm afraid: I think so. I hope not. Use do so or do the same for a verb phrase: He promised to resign and did so. Use one / ones for a noun: the new law and the old one. Leave out words after auxiliaries: She can vote, but I can't. Use the former / the latter to refer back to two things.",
rows=[("Clause", "I think so / I hope not", "Will it pass? I expect so."), ("Verb phrase", "do so / did too / can't", "He wanted to speak, but couldn't."),
      ("Noun", "one / ones", "I prefer the old system to the new one."), ("If", "if so / if not", "Is it free? If not, how much is it?")],
practice="""
Will the reforms continue? I think ___. | so
Will taxes go up? I hope ___. | not
She promised to resign, and she did ___. | so
The old law was unfair; the new ___ is better. | one
Is the meeting public? If ___, I'll attend. | so
Are you coming to the vote? I'm afraid ___. | not
I asked him to sign the petition, and he did ___. | so
We need new leaders, not old ___. | ones
"""),
say="""
A free press and an independent judiciary hold leaders to account. | -
Corruption destroys public trust, and cronyism is a form of it. | -
Will the reforms continue? I certainly think so. | -
Sport and culture are forms of soft power. | -
Leaders are always under public scrutiny, and rightly so. | -
Civic engagement starts with small acts, like volunteering. | -
""",
dialog="""
A | Do you think people trust institutions more than before? | -
B | I think so. Digital services made things far more transparent. | -
A | Is corruption still a problem? | -
B | Less so. The anti-corruption authority has been very active. | -
A | And will young people get more involved in civic life? | -
B | I hope so. Many of them already volunteer, and others would like to do so. | -
""",
talk=[("What makes a good leader?", "-", "A good leader is accountable and ___."),
      ("How can citizens take part in public life?", "-", "They can volunteer, ___. If not, ___."),
      ("Is freedom of speech unlimited?", "-", "I don't think so, because ___."),
      ("Which is more effective: soft power or hard power?", "-", "I'd say the former, because ___.")],
challenge=("Talk for 60 seconds about what makes institutions trustworthy. Use at least three substitutions: so, not, do so, one, the former / the latter.", "-"),
speaking=dict(
    part1=["Are you interested in the news?", "Have you ever volunteered?",
           "Do young people in your country follow politics?", "What would you change about your city?"],
    part2=dict(topic="Describe a public figure who made a positive difference.",
               points=["who this person is", "what they did", "how it affected people", "and explain why you respect them"]),
    part3=["Should leaders be judged by their private lives?", "Is the media too powerful?",
           "How can governments win the trust of young people?"])),

# ─────────────────────────────────────────────── 12
dict(id="academic", icon="🎓", title="Academic English", ar="الإنجليزية الأكاديمية",
goals=[("I can understand and use the vocabulary of academic texts and talks.", "-"),
       ("I can concede and counter-argue: admittedly, granted, while it is true that…", "-"),
       ("I can plan an argument the way an IELTS Task 2 essay is planned, and present it aloud.", "-")],
words="""
🎓 | academic register | الأسلوب الأكاديمي | Use an academic register in essays.
📝 | formal tone | نبرة رسمية | Keep a formal tone throughout.
🗣️ | informal language | اللغة غير الرسمية | Avoid informal language like "stuff".
🧾 | thesis statement | الأطروحة الرئيسية | State your thesis statement in the introduction.
🧱 | topic sentence | الجملة المحورية | Each paragraph starts with a topic sentence.
🔗 | cohesion | الترابط | Linking words improve cohesion.
🧩 | coherence | التماسك | The essay lacks coherence.
🔁 | rephrase | يعيد الصياغة | Rephrase the question in your introduction.
📚 | referencing | توثيق المراجع | Careful referencing matters.
📖 | footnote | حاشية | Add a footnote for each source.
🚫 | plagiarise | ينتحل | Never plagiarise another writer's work.
📑 | bibliography | قائمة المراجع | The bibliography lists every book.
🔍 | systematic review | مراجعة منهجية | A systematic review compares many studies.
❓ | research question | سؤال البحث | What is your research question?
🧪 | research design | تصميم البحث | The research design was strong.
📊 | case study | دراسة حالة | It's a case study of one school.
📈 | mixed methods | المنهج المختلط | The study used mixed methods.
🧑‍🤝‍🧑 | participants | المشاركون | The study had 400 participants.
📋 | questionnaire | استبيان | Participants completed a questionnaire.
🔬 | longitudinal study | دراسة طولية | A longitudinal study followed children for 20 years.
📏 | inclusion criteria | معايير الاشتمال | The inclusion criteria were strict.
🗂️ | data set | مجموعة بيانات | The data set is publicly available.
🔗 | correlate with | يرتبط بـ | Income tends to correlate with health.
⚖️ | causal link | علاقة سببية | There is no proven causal link.
📊 | statistically significant | ذو دلالة إحصائية | The difference was statistically significant.
🔢 | confidence interval | فترة الثقة | The confidence interval is narrow.
🔍 | key findings | أبرز النتائج | The key findings were published last year.
🧾 | implication | دلالة، انعكاس | The main implication is clear.
⚠️ | shortcoming | قصور، عيب | One shortcoming is the small sample.
🔭 | further research | مزيد من البحث | Further research is needed.
📝 | research abstract | ملخّص البحث | Read the research abstract first.
🎓 | doctoral thesis | أطروحة الدكتوراه | She's writing her doctoral thesis.
🧑‍🏫 | supervisor | المشرف | My supervisor gave me feedback.
🧑‍🎓 | graduate school | الدراسات العليا | He's applying to graduate school.
🏆 | bursary | منحة مالية | She received a bursary.
💳 | student loan | قرض دراسي | He took out a student loan.
📅 | deadline extension | تمديد الموعد النهائي | I asked for a deadline extension.
🗒️ | lecture notes | ملاحظات المحاضرة | Review your lecture notes weekly.
🎤 | lecture theatre | قاعة المحاضرات | The lecture theatre was full.
✍️ | evaluate | يقيّم | Evaluate the evidence carefully.
🔍 | salient | بارز، جوهري | Summarise the salient points.
🧠 | speculative | تخميني | The conclusion is speculative.
🧾 | argue | يحاجّ، يرى | Some experts argue that schools should change.
📌 | assert | يؤكّد | Many critics assert that the data is wrong.
🗣️ | contend | يدّعي، يجادل | Critics contend that the plan is too expensive.
🔍 | the extent to which | المدى الذي | Discuss the extent to which you agree.
⚖️ | to a certain extent | إلى حدّ ما | I agree to a certain extent.
🙂 | admittedly | من المسلَّم به | Admittedly, the plan is expensive.
✅ | granted | صحيح أن | Granted, it has some problems.
🔁 | while it is true that | مع أنه صحيح أن | While it is true that cars pollute, they are necessary.
⚖️ | that said | ومع ذلك | That said, there are benefits.
↩️ | be that as it may | مهما يكن من أمر | Be that as it may, we must act.
🔄 | refute | يدحض | New studies refute earlier claims.
📌 | notwithstanding | على الرغم من | Notwithstanding the cost, the project went ahead.
🧾 | thereby | وبذلك | Taxes rose, thereby reducing demand.
➕ | additionally | بالإضافة إلى ذلك | Additionally, the policy is unfair.
➕ | corroborate | يؤيّد، يعزّز (دليلًا) | New data can corroborate the theory.
🔁 | hence | ومن ثمّ | Prices rose; hence the protests.
🧾 | thus | وهكذا | Thus, the theory was proven wrong.
🎯 | with regard to | فيما يتعلّق بـ | With regard to cost, the plan is cheap.
🔍 | in terms of | من حيث | In terms of safety, it's excellent.
➡️ | it follows that | يترتّب على ذلك أن | It follows that the policy must change.
📌 | to illustrate | للتوضيح | To illustrate, consider Japan.
🧩 | a case in point | مثال واضح على ذلك | Singapore is a case in point.
🔁 | by contrast | في المقابل | By contrast, rural areas grew slowly.
🎯 | to conclude | خلاصة القول | To conclude, the benefits outweigh the costs.
⚖️ | on balance | بالموازنة بين الأمرين | On balance, I support the idea.
🧾 | it could be argued that | يمكن القول إن | It could be argued that exams are unfair.
🔍 | a growing body of evidence | مجموعة متزايدة من الأدلة | A growing body of evidence supports this.
🌍 | widely acknowledged | معترف به على نطاق واسع | It is widely acknowledged that sleep matters.
📊 | constitute | يشكّل | Women constitute half the workforce.
🧱 | comprise | يتألّف من | The panels comprise five experts each.
🔁 | derive from | يُستمد من | Many English words derive from Arabic.
🎯 | attributable to | يُعزى إلى | The rise is attributable to tourism.
📉 | diminish | يتضاءل | Its importance will diminish.
📈 | enhance | يعزّز | Technology can enhance learning.
🧾 | underpin | يدعم، يشكّل أساس | Evidence must underpin every claim.
🔎 | scrutinise | يدقّق في | Reviewers scrutinise every paper.
🧪 | posit | يفترض، يطرح | Some authors posit that sleep helps memory.
""",
partners="""
a thesis statement | الأطروحة الرئيسية
cite your sources | استشهد بمصادرك
statistically significant | ذو دلالة إحصائية
further research is needed | هناك حاجة لمزيد من البحث
to a certain extent | إلى حدّ ما
a case in point | مثال واضح
on balance | بالموازنة بين الأمرين
a growing body of evidence | مجموعة متزايدة من الأدلة
"""
,
grammar=dict(title="Concession and counter-argument", ar="-",
en="In academic writing, admit the other side, then answer it. Admittedly, … / Granted, … + However, …: Admittedly, the plan is expensive. However, it will save money in the long term. While it is true that… / Although…, …: While it is true that exams cause stress, they motivate students. Notwithstanding + noun: Notwithstanding the cost, it went ahead. Close with That said, … or On balance, … This structure earns marks for coherence in IELTS Task 2.",
rows=[("Admit", "Admittedly, / Granted, + clause", "Granted, the data is limited."), ("Answer", "However, / That said, + clause", "That said, the trend is clear."),
      ("One sentence", "While it is true that…, …", "While it is true that it's costly, it works."), ("Preposition", "Notwithstanding / Despite + noun", "Notwithstanding the risks, they continued.")],
practice="""
___, the policy is expensive. However, it saves lives. | Admittedly
While it is ___ that exams cause stress, they motivate students. | true
___ the cost, the project went ahead. | Notwithstanding / Despite
That ___, there are some benefits. | said
On ___, I support the proposal. | balance
Granted, it is costly. That ___, it is worth it. | said
___ it is true that tests are stressful, they are useful. | While / Although
The plan has flaws. On ___, however, it is the best option. | balance
"""),
say="""
Admittedly, online learning is flexible. However, it lacks human contact. | -
While it is true that tuition fees are high, scholarships are widely available. | -
Correlation is not causation, so we must be careful with the findings. | -
A growing body of evidence suggests that sleep enhances memory. | -
One limitation of the study is its small sample; further research is needed. | -
On balance, the benefits clearly outweigh the drawbacks. | -
""",
dialog="""
A | How's the dissertation going? | -
B | Slowly. My supervisor says my literature review lacks coherence. | -
A | Granted, it's a lot of reading. But have you organised it by theme? | -
B | Not yet. I've been summarising one study after another. | -
A | That said, your findings sound statistically significant. | -
B | They are. To a certain extent, the hard part is done. | -
""",
talk=[("Write a thesis statement for: Should university be free?", "-", "This essay argues that ___."),
      ("Concede and counter-argue: Social media harms teenagers.", "-", "Admittedly, ___. However, ___."),
      ("Describe a study you know about.", "-", "The findings showed ___. One limitation was ___."),
      ("What makes academic writing different from speaking?", "-", "In terms of register, ___.")],
challenge=("Give a 60-second spoken version of an IELTS Task 2 essay: introduction with a thesis, one concession, a counter-argument with an example, and a conclusion beginning \"On balance\".", "-"),
speaking=dict(
    part1=["Are you studying at the moment?", "What subject would you like to study in more depth?",
           "Do you prefer writing or speaking in English?", "How do you take notes?"],
    part2=dict(topic="Describe a piece of research or a study that interested you.",
               points=["what it was about", "where you learned about it", "what it found", "and explain why it interested you"]),
    part3=["Should university education be free?", "Is academic research too far from everyday life?",
           "How will AI change the way students write essays?"])),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | dialect | stock market, shares, dividend | investing
1 | placebo | extravagant, splurge, squander | spending a lot
1 | portfolio | proverb, idiom, loanword | kinds of words and sayings
1 | inheritance | hypothesise, analyse, replicate | doing research
2 | courtyard | outbreak, transmission, herd immunity | how a disease spreads
2 | vaccine hesitancy | dome, minaret, arch | parts of a building
2 | façade | reckless, cautious, prudent | attitudes to risk
2 | lottery | outpatient, inpatient, emergency department | hospital care
3 | chatbot | dynasty, empire, reign | kings and kingdoms
3 | manuscript | Arabian leopard, Arabian oryx, sea turtle | wild animals
3 | mangrove | assembly line, industrial robot, mechanise | factory automation
3 | memorial | poaching, logging, overgrazing | threats to nature
4 | canvas | cabinet, legislature, judiciary | parts of government
4 | bursary | sculptor, copywriter, graphic designer | creative jobs
4 | muse | admittedly, granted, that said | words for admitting the other side
4 | monarchy | footnote, bibliography, referencing | citing sources
"""
