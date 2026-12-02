"""Balbal Book 7 · Exam Mastery (Stage 7, C1). Single source for build_level.py.

Same format as book6.py (arabic="none": only word meanings are printed in Arabic; goals, say,
dialog, talk and challenge carry "-", and each grammar box has an English note in `en`).

Topics follow the platform's Stage 7 General English units (content/general/stage7.ts): ethics and
technology, leading and persuading, the long view, stories and meaning, law and justice, migration
and belonging, the good life, education and merit, art and value, climate and responsibility, plus
media and truth and a final unit on the exam itself. Grammar consolidates C1 for IELTS Band 7–8:
modal perfects, persuasive structures, degrees of certainty, narrative devices, reporting verbs,
advanced relative clauses, comparison, wishes and regrets, intensifying collocations, cause and
effect, cleft sentences and paraphrase.
"""

BOOK = {
    "n": 7, "level": "C1", "stage": "Stage 7 · C1", "title": "Exam Mastery",
    "title_ar": "إتقان الاختبار", "arabic": "none", "prev_words": 5314,
    "audio_path": "/books/b7",  # audio page on the site; QR codes open <site>/books/b7#<unit>.<n>
    "cover_pics": ["⚖️", "🎤", "🔭", "📖", "🧑‍⚖️", "🧳", "🌅", "🎓", "🖼️", "🌍", "📰", "🏆"],
    "promise": "Twelve C1 units: about 900 new words (over 6,200 in all), precise grammar and IELTS speaking practice in every unit.",
    "promise_ar": "اثنتا عشرة وحدة بمستوى C1: نحو 900 كلمة جديدة، وقواعد دقيقة، ومحادثة آيلتس بمستوى متقدّم.",
    # The IELTS speaking page (templates/level.html): what it asks grows from book to book.
    "ielts": {
        "part1": "Answer naturally and precisely; extend only where it adds something.",
        "part2": "One minute to prepare. Speak for two minutes with a clear shape: an opening, the details, a reflection.",
        "part3": "Discuss abstract ideas: evaluate, speculate and support every point.",
        "checks": [("Fluency and Coherence", "I spoke at length without effort, and my ideas were easy to follow."),
                   ("Lexical Resource", "I used less common and idiomatic language naturally and precisely."),
                   ("Grammatical Range and Accuracy", "I used complex structures flexibly, with very few errors."),
                   ("Pronunciation", "I was easy to understand throughout, with a natural rhythm.")],
        "part2_marks": ["2 full minutes", "an opening and a reflection", "all four points", "a natural rhythm"],
    },
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["precise words", "natural word partners", "a range of structures", "a clear argument"],
    "outcomes": [
        ("⚖️", "Argue, concede and persuade", "تحاجّ وتتنازل وتُقنع"),
        ("📖", "Discuss complex topics at length", "تناقش المواضيع المركّبة باستفاضة"),
        ("🏆", "Speak with confidence in the IELTS Speaking test", "تتكلم بثقة في اختبار محادثة الآيلتس"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="ethics", icon="⚖️", title="Ethics and technology", ar="الأخلاق والتقنية",
goals=[("I can discuss the ethical questions raised by new technology.", "-"),
       ("I can criticise and regret past actions: should have, ought to have, needn't have.", "-"),
       ("I can weigh moral arguments with precise, careful language.", "-")],
words="""
🤖 | automated decision-making | اتخاذ القرار الآلي | Automated decision-making can affect who gets a loan.
🌫️ | opaque | غامض، غير شفاف | The decision process is completely opaque.
💬 | explainability | قابلية التفسير | Explainability is essential in medical AI.
🔁 | unintended consequences | عواقب غير مقصودة | New laws often have unintended consequences.
🔀 | dual-use | مزدوج الاستخدام | Drones are a dual-use technology.
🛰️ | mass surveillance | المراقبة الجماعية | Mass surveillance threatens privacy.
✍️ | consent form | نموذج الموافقة | Patients sign a consent form before surgery.
🚪 | opt out | يختار عدم المشاركة | Users should be able to opt out easily.
🗃️ | data broker | وسيط بيانات | Data brokers sell personal information. A data broker knows a lot about you.
💰 | monetise | يحقّق الربح من | Apps monetise our attention.
👁️ | attention economy | اقتصاد الانتباه | We live in an attention economy.
🎰 | addictive design | التصميم الإدماني | Endless scrolling is an example of addictive design.
🕳️ | dark patterns | الأنماط المضلِّلة (في التصميم) | Dark patterns trick users into paying.
🎭 | deceptive | مخادع | The advert was deceptive.
👉 | nudge | يدفع بلطف نحو | Apps nudge us to buy more.
🧓 | paternalistic | أبوي، وصائي | The rule seems paternalistic.
⚠️ | moral hazard | الخطر الأخلاقي | Bailouts create moral hazard.
🤔 | ethical dilemma | معضلة أخلاقية | Self-driving cars face an ethical dilemma.
🚋 | trolley problem | معضلة العربة | The trolley problem is a famous thought experiment.
🧮 | utilitarian | نفعي | A utilitarian view focuses on outcomes.
🌍 | the greater good | المصلحة العامة الأكبر | They acted for the greater good.
⛷️ | slippery slope | منحدر زلق | Critics warn of a slippery slope.
🛑 | precautionary principle | مبدأ الحيطة | The precautionary principle says: wait until it's safe.
🧑‍💻 | human in the loop | إبقاء الإنسان في دائرة القرار | Keep a human in the loop for serious decisions.
🔁 | override | يتجاوز، يُلغي | The doctor can override the system.
⚖️ | held liable | يُحمَّل المسؤولية | Who is held liable if a robot causes harm?
👉 | culpable | مُلام، مُدان | Who is culpable for the accident?
😶 | recklessness | التهوّر | The company was accused of recklessness.
🔍 | due diligence | العناية الواجبة | Investors must do their due diligence.
📜 | professional ethics | أخلاقيات المهنة | Doctors follow strict professional ethics.
🧑‍⚖️ | ethics board | لجنة أخلاقيات | The ethics board rejected the study.
🔀 | declare an interest | يُفصح عن مصلحة شخصية | He had to declare an interest.
⚖️ | neutral arbiter | حَكَم محايد | A judge should be a neutral arbiter.
🚫 | discriminatory | تمييزي | The hiring tool was discriminatory.
📚 | skewed data | بيانات منحازة | Skewed data produces biased results.
🎭 | synthetic media | الوسائط المُصطنعة | Synthetic media is hard to detect.
🧾 | provenance | المصدر، الأصل | Check the provenance of the image.
✅ | authenticate | يتحقّق من صحة | Experts can authenticate the video.
✋ | tamper with | يعبث بـ | Never tamper with the evidence.
🔐 | encryption | التشفير | Encryption protects your messages.
🚪 | backdoor | باب خلفي (في النظام) | Governments want a backdoor into apps.
💔 | breach of trust | خيانة للثقة | The leak was a breach of trust.
📉 | erode | يُضعف تدريجيًا | Scandals erode confidence.
🚧 | gatekeeper | حارس البوابة، المتحكّم | Big platforms act as gatekeepers. A gatekeeper decides who gets in.
😊 | techno-optimist | متفائل بالتقنية | She's a techno-optimist.
🤨 | sceptic | متشكّك | I'm a sceptic about AI hype.
🔨 | Luddite | معادٍ للتقنية | I'm not a Luddite, but I worry.
🌀 | unregulated | غير منظَّم | The market is largely unregulated.
🏢 | self-regulation | التنظيم الذاتي | Self-regulation hasn't worked.
📃 | voluntary guidelines | إرشادات طوعية | Voluntary guidelines are not enough.
🔒 | binding | ملزم | The agreement is legally binding.
👮 | enforceable | قابل للتنفيذ | The rules must be enforceable.
🕳️ | workaround | حلّ التفافي | Users quickly found a workaround.
↪️ | circumvent | يلتفّ على | Users circumvent the rules with VPNs.
🐛 | vulnerability | ثغرة أمنية | Hackers found a vulnerability.
🧠 | sentient | واعٍ، حسّاس | Could a machine ever be sentient?
💡 | consciousness | الوعي | Nobody fully understands consciousness.
🧍 | personhood | الشخصية القانونية | Should robots have personhood?
🦾 | complement | يكمّل | AI should complement human skills.
🧬 | gene editing | تعديل الجينات | Gene editing could cure diseases.
👶 | designer babies | الأطفال حسب الطلب | Many fear designer babies.
🔙 | point of no return | نقطة اللاعودة | We may reach a point of no return.
❓ | unanticipated | غير متوقَّع | There were unanticipated problems.
📊 | risk-benefit ratio | نسبة المخاطر إلى الفوائد | Consider the risk-benefit ratio.
⚖️ | balance competing interests | يوازن بين المصالح المتعارضة | Regulators must balance competing interests.
✅ | justifiable | مبرَّر | Is surveillance ever justifiable?
❌ | indefensible | لا يمكن الدفاع عنه | Their behaviour was indefensible.
🌫️ | morally ambiguous | ملتبس أخلاقيًا | The case is morally ambiguous.
◻️ | grey area | منطقة رمادية | This is a legal grey area.
✋ | draw the line | يضع حدًّا | Where do we draw the line?
🚧 | cross a line | يتجاوز الحدّ | Would they cross a line to win?
🙏 | in good faith | بحسن نية | They acted in good faith.
🔙 | with hindsight | بعد فوات الأوان، بالنظر إلى الوراء | With hindsight, it was a mistake.
📢 | on ethical grounds | لأسباب أخلاقية | She refused on ethical grounds.
😔 | should have known | كان يجب أن يعرف | They should have known the risks.
🧾 | should never have | ما كان ينبغي أبدًا أن | They should never have released it.
😌 | there was no need to | لم تكن هناك حاجة إلى | There was no need to panic.
🛟 | could have prevented | كان بإمكانه أن يمنع | Better testing could have prevented the crash.
🤷 | might have been | ربما كان | It might have been an honest mistake.
""",
partners="""
raise ethical questions | يثير أسئلة أخلاقية
sign a consent form | يوقّع نموذج موافقة
for the greater good | من أجل المصلحة العامة
a slippery slope | منحدر زلق
a legal grey area | منطقة رمادية قانونيًا
draw the line | يضع حدًّا
act in good faith | يتصرّف بحسن نية
a breach of trust | خيانة للثقة
"""
,
grammar=dict(title="Modal perfects: criticism, regret and speculation", ar="-",
en="Use modal + have + past participle to talk about the past. Criticism and regret: should have / ought to have (it was the right thing, but it didn't happen): They should have tested it. Unnecessary actions: needn't have (it happened, but it wasn't necessary): We needn't have worried. Missed possibility: could have (it was possible, but it didn't happen). Speculation: might / may / must / can't have: It must have been a bug.",
rows=[("Criticism", "should / ought to have + p.p.", "They ought to have told users."), ("Unnecessary", "needn't have + p.p.", "You needn't have apologised."),
      ("Missed chance", "could have + p.p.", "They could have stopped it."), ("Deduction", "must / can't / might have + p.p.", "It can't have been an accident.")],
practice="""
The company ___ have told users about the risks. (criticism) | should
We needn't ___ worried; the data was safe. | have
Better testing could have ___ (prevent) the crash. | prevented
It ___ have been an accident; it was planned. (impossible) | can't
They ___ to have consulted the public first. | ought
You ___ have warned me! I'd have been more careful. | should / could
She ___ have seen the email; it went to spam. (impossible) | can't / couldn't
They ___ have known about the problem, but we aren't sure. | may / might / could
"""),
say="""
Algorithmic bias can affect who gets a job, a loan or medical care. | -
With hindsight, the company should have been more transparent. | -
Where should we draw the line between safety and privacy? | -
Gene editing raises ethical questions that science alone cannot answer. | -
The firm acted in good faith, but it ought to have tested the system. | -
AI should augment human judgement, not replace it. | -
""",
dialog="""
A | Did you read about the hiring algorithm that rejected women? | -
B | Yes. The training data was biased, so the results were discriminatory. | -
A | Shouldn't someone have noticed? | -
B | They should have. There was no human in the loop. | -
A | Do you think the company was culpable? | -
B | It's a grey area. They may have acted in good faith, but they ought to have checked. | -
""",
talk=[("Should facial recognition be used in public places?", "-", "It's justifiable when ___, but ___."),
      ("Describe a technology that went wrong.", "-", "They should have ___. With hindsight, ___."),
      ("Who is responsible when AI makes a mistake?", "-", "Liability should lie with ___."),
      ("Where would you draw the line on gene editing?", "-", "I'd draw the line at ___.")],
challenge=("Talk for 60 seconds about an ethical problem caused by technology. Say what should have been done, using at least three modal perfects.", "-"),
speaking=dict(
    part1=["How much time do you spend on your phone?", "Do you read the terms and conditions of apps?",
           "Are you worried about your privacy online?", "What technology could you not live without?"],
    part2=dict(topic="Describe a decision that you or someone else regretted.",
               points=["what the decision was", "when it was made", "what happened as a result", "and explain what should have been done instead"]),
    part3=["Should technology companies be more strictly regulated?", "Can machines ever make moral decisions?",
           "Who should decide the limits of scientific research?"])),

# ─────────────────────────────────────────────── 2
dict(id="leading", icon="🎤", title="Leading and persuading", ar="القيادة والإقناع",
goals=[("I can discuss leadership styles, teams and influence.", "-"),
       ("I can persuade with rhetorical questions, groups of three and not only… but also.", "-"),
       ("I can give a short persuasive talk and handle objections.", "-")],
words="""
👤 | leadership style | أسلوب القيادة | Her leadership style is calm and supportive.
🤲 | servant leadership | القيادة الخادمة | Servant leadership puts the team first.
✨ | charisma | الجاذبية الشخصية | He has natural charisma.
✨ | charismatic | ذو جاذبية | She's a charismatic speaker.
👑 | autocratic | استبدادي | An autocratic boss makes every decision.
🔍 | micromanage | يدير بتدخّل في كل التفاصيل | Don't micromanage your team.
🤝 | consensus-building | بناء التوافق | Consensus-building takes time.
👍 | buy-in | التأييد والالتزام | We need buy-in from the staff.
📣 | rally | يحشد | She tried to rally the team after the loss.
⚡ | galvanise | يحفّز بقوة | A great speech can galvanise a crowd.
🚀 | mobilise | يعبّئ، يحشد | They managed to mobilise thousands of volunteers.
↩️ | sway | يؤثّر في، يستميل | Facts rarely sway people.
🤝 | win over | يكسب تأييد | She hopes to win over the sceptics.
💪 | compelling | مقنع، قويّ | It's a compelling argument.
🗣️ | oratory | فنّ الخطابة | His oratory moved the crowd.
❓ | rhetorical question | سؤال بلاغي | Start with a rhetorical question.
😳 | lose face | يفقد ماء وجهه | Leaders hate to lose face.
❤️ | pull at the heartstrings | يلمس المشاعر | Charity adverts pull at the heartstrings.
📢 | call to action | دعوة إلى الفعل | End with a clear call to action.
🛗 | elevator pitch | عرض موجز (في دقيقة) | Prepare a 30-second elevator pitch.
🪝 | hook | خطّاف (افتتاحية جاذبة) | A good hook grabs attention.
📖 | anecdote | حكاية قصيرة | He opened with a funny anecdote.
🎙️ | one-liner | عبارة قصيرة لاذعة | He ended with a clever one-liner.
📋 | talking points | نقاط الحديث | Stick to your talking points.
🖼️ | framing | التأطير | Framing changes how people react.
🌀 | spin | تحوير إعلامي | The report was pure spin.
↔️ | counterpoint | رأي مقابل | Let me offer a counterpoint.
🛡️ | rebuttal | ردّ، تفنيد | Her rebuttal was convincing.
🙋 | objection | اعتراض | Is there any objection?
⏩ | pre-empt | يستبق | Pre-empt objections before they arise.
🗒️ | constructive feedback | ملاحظات بنّاءة | Give constructive feedback, not criticism.
🔁 | feedback loop | حلقة تغذية راجعة | Regular check-ins create a feedback loop.
📊 | appraisal | تقييم الأداء الوظيفي | My appraisal is next week.
📈 | track record | سجلّ الإنجازات | She has an excellent track record.
🎩 | gravitas | الوقار والهيبة | He lacks gravitas.
🧘 | composure | رباطة الجأش | She kept her composure under pressure.
🕊️ | tactful | لبق | Be tactful when you criticise.
🔨 | blunt | صريح بفظاظة | Sorry to be blunt, but it won't work.
🗣️ | candid | صريح | Thank you for your candid answer.
🎯 | sense of purpose | الإحساس بالهدف | A shared sense of purpose motivates people.
🧑‍🤝‍🧑 | team cohesion | تماسك الفريق | Shared goals build team cohesion.
🛡️ | psychological safety | الأمان النفسي | Psychological safety lets people speak up.
🐑 | groupthink | التفكير الجماعي المنقاد | Groupthink led to the bad decision.
😈 | devil's advocate | محامي الشيطان | Let me play devil's advocate.
✋ | dissent | المعارضة، الخلاف | Healthy teams allow dissent.
⛓️ | chain of command | التسلسل القيادي | Follow the chain of command.
🏗️ | hierarchy | التسلسل الهرمي | The company has a strict hierarchy.
➖ | flat structure | هيكل مسطّح | Start-ups often have a flat structure.
⬇️ | top-down | من الأعلى إلى الأسفل | It was a top-down decision.
🪨 | steadfast | ثابت، راسخ | She remained steadfast under pressure.
🎯 | take ownership | يتحمّل المسؤولية الكاملة | Take ownership of your mistakes.
👣 | lead by example | يقود بالقدوة | Good managers lead by example.
⬆️ | step up | يتقدّم لتحمّل المسؤولية | She stepped up when the manager left. Someone needs to step up.
⬇️ | step down | يتنحّى | The CEO decided to step down.
🧾 | succession plan | خطة التعاقب | Every firm needs a succession plan.
🤫 | quiet leader | القائد الهادئ | A quiet leader listens more than they speak.
👂 | active listening | الإصغاء الفعّال | Active listening builds trust.
🧠 | self-awareness | الوعي الذاتي | Self-awareness is the first leadership skill.
🌟 | thought leader | قائد فكري | She's a thought leader in her field.
🎯 | persuasion | الإقناع | Persuasion is a skill you can learn.
🔧 | leverage | يستفيد من، يوظّف | Leverage your network.
🤝 | common ground | أرضية مشتركة | Look for common ground.
⛔ | stalemate | طريق مسدود | The talks ended in stalemate.
🔓 | make inroads | يحقّق تقدّمًا | We hope to make inroads into new markets.
🚄 | momentum | زخم | The campaign is gaining momentum.
🔄 | change management | إدارة التغيير | Change management is a skill.
🧱 | resistance to change | مقاومة التغيير | There's strong resistance to change.
🗳️ | buy into | يقتنع بـ ويتبنّى | The staff didn't buy into the plan.
🎤 | keynote speech | الكلمة الرئيسية | She gave the keynote speech.
🫡 | inspire confidence | يبعث على الثقة | A calm manner can inspire confidence.
💬 | silver-tongued | معسول اللسان | He's a silver-tongued salesman.
🧩 | delegate tasks | يفوّض المهام | Learn to delegate tasks.
🎯 | the question is not whether | السؤال ليس ما إذا | The question is not whether we change, but how.
➕ | not only that | ليس هذا فحسب | It's cheap. Not only that, it's fast.
🔺 | rule of three | قاعدة الثلاثة | Use the rule of three: faster, cheaper, better.
🤔 | imagine a world | تخيّل عالمًا | Imagine a world without plastic.
❓ | what if | ماذا لو | What if we tried something new?
💬 | let me put it this way | دعني أقولها هكذا | Let me put it this way: we can't wait.
🙌 | make no mistake | لا تخطئوا الفهم | Make no mistake, this matters.
""",
partners="""
win over the sceptics | يكسب المتشكّكين
a compelling argument | حجة مقنعة
a call to action | دعوة إلى الفعل
lead by example | يقود بالقدوة
play devil's advocate | يلعب دور محامي الشيطان
find common ground | يجد أرضية مشتركة
gain momentum | يكتسب زخمًا
inspire confidence | يبعث على الثقة
"""
,
grammar=dict(title="Persuasive structures", ar="-",
en="Persuasive speakers use patterns that the listener remembers. Ask a rhetorical question that needs no answer: Can we really afford to wait? Use groups of three: It's faster, cheaper and safer. Add with not only… but also: It's not only cheaper but also fairer. Reframe the debate: The question is not whether we change, but how. Invite the audience to picture something: Imagine a city with no traffic.",
rows=[("Rhetorical question", "Can we really…? / Isn't it time…?", "Isn't it time we acted?"), ("Rule of three", "A, B and C", "It's simple, fair and effective."),
      ("Addition", "not only… but also…", "It saves not only money but also time."), ("Reframing", "The question is not whether… but…", "The question is not if, but when.")],
practice="""
It saves not ___ money but also lives. | only
The question is not ___ we change, but how. | whether
___ it time we listened to young people? | Isn't
___ a world where every child can read. | Imagine
It's not only cheaper ___ also faster. | but
Not only ___ it save money, but it also saves time. | does
Ask yourself: ___ we really wait another year? | Can
___ if every school had a library? (imagine) | What
"""),
say="""
Can we really afford to wait another ten years? | -
The plan is not only cheaper but also fairer. | -
The question is not whether we change, but how quickly. | -
A good leader listens, decides and takes ownership. | -
She won over the sceptics with a compelling argument. | -
Let me play devil's advocate for a moment. | -
""",
dialog="""
A | I have to pitch the new system to management tomorrow. Any advice? | -
B | Start with a hook. Ask a rhetorical question about the problem. | -
A | And then? | -
B | Give three clear benefits, and pre-empt their objections. | -
A | What if they don't buy into it? | -
B | Find common ground first. And finish with a clear call to action. | -
""",
talk=[("Which leadership style do you prefer?", "-", "I prefer leaders who ___ rather than ___."),
      ("Persuade a friend to take up a new hobby.", "-", "Imagine ___. It's not only ___ but also ___."),
      ("Is charisma necessary for a leader?", "-", "The question is not whether ___, but ___."),
      ("How should a manager give negative feedback?", "-", "They should be tactful but ___.")],
challenge=("Give a 60-second persuasive talk: persuade your colleagues to adopt one change. Use a hook, the rule of three, not only… but also and a call to action.", "-"),
speaking=dict(
    part1=["Have you ever been a leader of a group?", "Do you like working in a team?",
           "Who is the best teacher or manager you have had?", "Are you good at persuading people?"],
    part2=dict(topic="Describe a time you persuaded someone to do something.",
               points=["who you persuaded", "what you wanted them to do", "how you persuaded them", "and explain how you felt about the result"]),
    part3=["Are leaders born or made?", "Is it ethical to use emotion to persuade people?",
           "How has social media changed the way leaders communicate?"])),

# ─────────────────────────────────────────────── 3
dict(id="longview", icon="🔭", title="The long view", ar="النظرة البعيدة",
goals=[("I can discuss long-term planning, cities and resources.", "-"),
       ("I can express degrees of certainty: bound to, set to, in all likelihood, may well.", "-"),
       ("I can speculate about the future with nuance.", "-")],
words="""
🔭 | long-term thinking | التفكير بعيد المدى | Long-term thinking is rare in politics.
⏱️ | short-termism | قِصَر النظر | Short-termism is a major obstacle.
👓 | foresight | بُعد النظر | It took foresight to build the dam.
📈 | forecasting model | نموذج تنبّؤ | The forecasting model shows growth.
🗺️ | scenario planning | التخطيط بالسيناريوهات | Scenario planning prepares us for surprises.
🛟 | worst-case scenario | أسوأ الاحتمالات | Plan for the worst-case scenario.
👪 | generational divide | الفجوة بين الأجيال | There's a generational divide on this issue.
👶 | unborn generations | الأجيال التي لم تولد بعد | We are borrowing from unborn generations.
📜 | posterity | الأجيال اللاحقة | The letters were kept for posterity.
👥 | demographic shift | تحوّل ديموغرافي | A demographic shift is under way.
📊 | dependency ratio | نسبة الإعالة | The dependency ratio is rising.
💧 | water stress | الإجهاد المائي | The region faces severe water stress.
🪨 | aquifer | خزّان مياه جوفي | The aquifer is drying up.
🧂 | desalination plant | محطة تحلية | The city depends on a desalination plant.
📉 | depletion | استنزاف | Groundwater depletion is serious.
🔚 | finite resources | الموارد المحدودة | Oil is one of our finite resources.
🏘️ | urban sprawl | الزحف العمراني | Urban sprawl increases car use.
🌆 | megacity | مدينة ضخمة | Lagos is a megacity.
🏗️ | retrofit | يحدّث (مبنى قائمًا) | We can retrofit old buildings.
🗑️ | outmoded | عتيق، بالٍ | The system is outmoded.
🛡️ | built to last | مصمَّم ليدوم | The bridge was built to last.
🔄 | agility | الرشاقة والمرونة | Agility is the key skill.
🦢 | black swan | حدث غير متوقَّع جذري | The pandemic was a black swan event.
⚖️ | tipping point | نقطة التحوّل | We may be near a tipping point.
📈 | exponential | أُسّي، متسارع | Growth was exponential.
🛤️ | trajectory | مسار | The current trajectory is worrying.
📏 | extrapolate | يستقرئ | You can't simply extrapolate from today.
🎯 | calibrated | مُعايَر، دقيق | Give a calibrated estimate.
👍 | within the realm of possibility | في نطاق الممكن | It's within the realm of possibility.
🙄 | pie in the sky | حلم بعيد المنال | The plan is pie in the sky.
🌈 | utopian | مثالي، يوتوبي | It's a utopian vision.
🌑 | dystopian | ديستوبي، كابوسي | The film shows a dystopian future.
🧠 | think tank | مركز أبحاث وسياسات | A think tank published the report.
🔭 | long-range | بعيد المدى | Long-range forecasts are uncertain.
🌅 | horizon | الأفق | On a longer horizon, things change.
⏳ | time frame | إطار زمني | What's the time frame?
💯 | golden jubilee | اليوبيل الذهبي | The city celebrated its golden jubilee.
🐢 | incremental | تدريجي، متزايد | Change is incremental.
⚡ | abrupt | مفاجئ | The change was abrupt.
🚀 | accelerate | يتسارع | Climate change will accelerate.
🐌 | decelerate | يتباطأ | Growth will decelerate.
📊 | level off | يستقرّ (بعد ارتفاع) | Prices will level off next year.
⛰️ | peak | يبلغ الذروة | Oil demand will peak soon.
🛠️ | in the pipeline | قيد الإعداد | New projects are in the pipeline.
🌄 | on the horizon | في الأفق | Big changes are on the horizon.
🔜 | down the line | لاحقًا، في المستقبل | Problems may appear down the line.
⏰ | in the fullness of time | مع مرور الوقت | In the fullness of time, oil will run out.
🎲 | the odds are | الاحتمالات تشير إلى | The odds are that prices will rise.
🎯 | in all likelihood | على الأرجح | In all likelihood, the city will grow.
🔒 | bound to | لا بدّ أن، حتمًا | Prices are bound to rise.
📅 | set to | من المقرّر أن، متجه إلى | The population is set to double.
🤔 | may well | قد … فعلًا | Robots may well replace drivers.
🔍 | conceivably | من الممكن تصوّره | It could conceivably happen by 2040.
🙅 | there's little chance | الاحتمال ضئيل | There's little chance of rain.
💯 | there's every chance | الاحتمال كبير جدًا | There's every chance it will succeed.
🧪 | conjecture | تخمين | Much of this is conjecture.
⚙️ | infrastructure investment | الاستثمار في البنية التحتية | Infrastructure investment pays off slowly.
🚇 | metro network | شبكة المترو | The Riyadh metro network is huge.
🚗 | commuter belt | حزام الضواحي | Many people live in the commuter belt.
🚶 | car-free zone | منطقة خالية من السيارات | The old town is a car-free zone.
🏙️ | density | الكثافة | Higher density makes transport efficient.
🌳 | urban forest | غابة حضرية | Riyadh is planting an urban forest.
🌡️ | heat island | جزيرة حرارية | Cities create a heat island.
💧 | water security | الأمن المائي | Water security is a national priority.
🌾 | self-sufficiency | الاكتفاء الذاتي | Food self-sufficiency is hard in a desert.
🔋 | energy storage | تخزين الطاقة | Energy storage is the next challenge.
📦 | logistics hub | مركز لوجستي | The port is a logistics hub.
🧭 | roadmap | خريطة طريق | The ministry published a roadmap.
🎯 | watershed moment | لحظة فاصلة | It was a watershed moment.
🏁 | baseline | خط الأساس | Use 2020 as a baseline.
🔁 | course correction | تصحيح المسار | We need a course correction.
🏛️ | legacy project | مشروع إرث | NEOM is a legacy project.
🌱 | plant the seeds | يزرع البذور | Today we plant the seeds of the future.
⏳ | stand the test of time | يصمد أمام الزمن | Good design will stand the test of time.
💰 | pay dividends | يؤتي ثماره | Education will pay dividends for decades.
🧾 | what we owe | ما ندين به | What we owe the next generation is clean water.
""",
partners="""
long-term thinking | التفكير بعيد المدى
unborn generations | الأجيال التي لم تولد بعد
a tipping point | نقطة تحوّل
a far-fetched idea | فكرة بعيدة الاحتمال
in all likelihood | على الأرجح
on the horizon | في الأفق
stand the test of time | يصمد أمام الزمن
pay dividends | يؤتي ثماره
"""
,
grammar=dict(title="Degrees of certainty about the future", ar="-",
en="Choose an expression that shows exactly how sure you are. Certain: be bound to, be sure to (Prices are bound to rise). Planned or expected: be set to, be due to (The population is set to double). Probable: in all likelihood, the odds are that, there's every chance that, be likely to, may well. Possible: could conceivably, might. Improbable: there's little chance that, be unlikely to. Careful speculation sounds more convincing than certainty.",
rows=[("Certain", "be bound to + verb", "It's bound to get worse."), ("Expected", "be set to + verb", "Demand is set to peak in 2030."),
      ("Probable", "in all likelihood / may well", "Robots may well replace drivers."), ("Improbable", "there's little chance that…", "There's little chance that it'll stop.")],
practice="""
Prices are ___ to rise; there's no doubt. | bound / sure / certain
The population is ___ to double by 2050. | set
In all ___, the city will keep growing. | likelihood
Robots may ___ replace taxi drivers. | well
There's ___ chance that oil will last forever; it's very unlikely. | little
The new airport is ___ to open in 2030. (planned) | due / set
It ___ well rain tomorrow. (quite possible) | may / might / could
The odds ___ that prices will fall. | are
"""),
say="""
In all likelihood, water will be the biggest challenge of this century. | -
The population is set to double, so we need future-proof infrastructure. | -
Short-termism is a major obstacle to long-term thinking. | -
There's every chance that energy storage will transform the grid. | -
Robots may well replace drivers, but not for another decade. | -
What we owe future generations is a world that still works. | -
""",
dialog="""
A | What do you think cities will look like in fifty years? | -
B | They're bound to be bigger. Most people will live in megacities. | -
A | Will we still drive cars? | -
B | In all likelihood, fewer people will. Mass transit is set to expand. | -
A | And water? | -
B | There's every chance it will be the main challenge. Desalination may well be our only option. | -
""",
talk=[("How will your city change in the next 30 years?", "-", "It's bound to ___. In all likelihood, ___."),
      ("Are governments too short-sighted?", "-", "Short-termism is ___, because ___."),
      ("Make three predictions about water.", "-", "There's every chance ___. There's little chance ___."),
      ("What do we owe future generations?", "-", "What we owe them is ___.")],
challenge=("Speak for 60 seconds about your country in 2070. Use at least four different expressions of certainty, from bound to to there's little chance.", "-"),
speaking=dict(
    part1=["Do you plan far ahead?", "Where would you like to live in the future?",
           "How has your city changed in your lifetime?", "Do you save money for the future?"],
    part2=dict(topic="Describe a long-term goal you have.",
               points=["what the goal is", "when you set it", "what you need to do to achieve it", "and explain why it matters to you"]),
    part3=["Why do people find it hard to think long-term?", "Should governments plan for 100 years ahead?",
           "What will be the biggest challenge for cities in the future?"])),
# ─────────────────────────────────────────────── 4
dict(id="stories", icon="📖", title="Stories and meaning", ar="الحكايات والمعنى",
goals=[("I can discuss stories, literature and translation.", "-"),
       ("I can tell a story with narrative devices: had been doing, was about to, by the time.", "-"),
       ("I can review a book or film, evaluating rather than describing.", "-")],
words="""
📖 | raconteur | حكّاء ماهر | My grandfather was a great raconteur.
📈 | narrative arc | القوس السردي | The narrative arc is satisfying.
😈 | antagonist | الشخصية المضادّة | The antagonist is surprisingly human.
🔮 | foreshadowing | التمهيد، الإنذار المسبق | Clever foreshadowing hints at the ending.
🧗 | cliffhanger | نهاية مشوّقة معلّقة | Each chapter ends with a cliffhanger.
⛰️ | climax | الذروة | The climax comes in the last chapter.
🧩 | subplot | حبكة فرعية | The subplot is more interesting than the main story.
🗂️ | backstory | خلفية الشخصية | We learn the hero's backstory slowly.
🔄 | character arc | تطوّر الشخصية | Her character arc is beautifully written.
🤥 | unreliable narrator | الراوي غير الموثوق | The novel has an unreliable narrator.
👁️ | omniscient narrator | الراوي العليم | An omniscient narrator knows everything.
👓 | narrative voice | صوت الراوي | The narrative voice is ironic.
🖼️ | imagery | الصور الأدبية | The poem is full of desert imagery.
🔁 | simile | تشبيه | "As brave as a lion" is a simile.
🐑 | allegory | قصة رمزية | The novel is an allegory of power.
🕊️ | parable | حكاية وعظية | Teachers used a parable to explain it.
🧙 | folklore | الموروث الشعبي | Saudi folklore is rich in stories.
🗣️ | spoken word | الأدب المُلقى شفهيًا | Spoken word nights are popular in Riyadh.
⚔️ | epic | ملحمة | It's an epic about a great journey.
📜 | verse | الشعر المنظوم، بيت شعر | The story is told in verse.
🎵 | rhyme | قافية | Arabic poetry has strict rhyme.
📜 | Mu'allaqat | المعلّقات | The Mu'allaqat are famous pre-Islamic poems.
🐪 | qasida | القصيدة | A qasida keeps one rhyme throughout.
📘 | novella | رواية قصيرة | A novella is shorter than a novel.
📝 | memoir | سيرة ذاتية (مذكّرات) | She wrote a memoir about her childhood.
✍️ | literary fiction | الأدب الروائي الرفيع | I prefer literary fiction to thrillers.
📕 | page-turner | كتاب مشوّق لا يُترك | It's a real page-turner.
🔄 | faithful translation | ترجمة أمينة | A faithful translation keeps the tone.
❓ | translator's note | ملاحظة المترجم | A translator's note explains the joke.
🚫 | rendering | ترجمة، أداء | Her rendering of the poem is beautiful.
💭 | subtext | المعنى الضمني | The subtext is political.
🌍 | cultural reference | إشارة ثقافية | Every cultural reference needs a note.
👥 | readership | جمهور القرّاء | The book found a wide readership.
🏆 | literary prize | جائزة أدبية | She won a major literary prize.
📋 | longlist | القائمة الطويلة | The book made the longlist.
😮 | riveting | آسر، يشدّ الانتباه | It's a riveting thriller.
😢 | poignant | مؤثّر، مؤلم | The ending is poignant.
👻 | haunting | لا يُنسى، مؤرّق | It's a haunting novel.
🌄 | evocative | مُوحٍ، يستحضر الصور | Her writing is evocative.
🎶 | lyrical | غنائي، شاعري | The prose is lyrical.
🤏 | restrained | متحفّظ، مكبوح | The acting is restrained.
🍭 | sentimental | عاطفي مُفرِط | The film is too sentimental.
🥱 | tedious | مملّ | The middle part is tedious.
🧩 | contrived | مصطنع، متكلَّف | The plot felt contrived.
🤝 | relatable | يمكن التماهي معه | The characters are relatable.
🔔 | resonate with | يلقى صدى لدى | The story will resonate with young readers.
🌍 | universal themes | موضوعات إنسانية عامة | Great novels explore universal themes.
🌱 | coming-of-age | قصة النضوج | It's a coming-of-age story.
🕊️ | redemption | الخلاص، التوبة | It's a story of redemption.
🧍 | the human condition | الوضع الإنساني | Literature explores the human condition.
😌 | catharsis | التطهير العاطفي | Tragedy offers catharsis.
🏝️ | escapism | الهروب من الواقع | Fantasy novels are pure escapism.
🧭 | meaning-making | صناعة المعنى | Stories are a form of meaning-making.
👥 | shared narrative | سردية مشتركة | Nations need a shared narrative.
📌 | moral of the story | العبرة من القصة | The moral of the story is clear.
🚪 | open ending | نهاية مفتوحة | I love an open ending.
🔁 | recurring motif | فكرة متكرّرة | Water is a recurring motif.
🦸 | archetype | نموذج أصلي | The wise old man is an archetype.
🗺️ | hero's journey | رحلة البطل | Many films follow the hero's journey.
🎯 | quest | مَسعى، رحلة بحث | The book describes a quest for truth.
🎭 | dramatise | يحوّل إلى دراما | They plan to dramatise the novel for TV.
🎬 | adaptation | اقتباس (فيلم عن رواية) | The film adaptation was disappointing.
📚 | canon | الأعمال الأدبية المعتمدة | The novel is now part of the canon.
✒️ | prose | النثر | Her prose is simple and clear.
🗨️ | dialogue-driven | قائم على الحوار | The novel is dialogue-driven.
🎙️ | narrate | يروي | A child will narrate the story.
🔍 | read between the lines | يقرأ ما بين السطور | You have to read between the lines.
🧵 | weave | ينسج | She likes to weave three stories together.
🎭 | tragicomic | تراجيدي كوميدي | It's a tragicomic tale.
🔥 | kindle | يُشعل، يوقد | Stories kindle the imagination.
📖 | bookworm | دودة كتب | I was a bookworm as a child.
📚 | bedtime story | حكاية قبل النوم | My grandmother told me a bedtime story every night.
💍 | happily ever after | وعاشوا في سعادة دائمة | They lived happily ever after.
⏱️ | just as | في اللحظة التي | Just as I opened the door, the lights went out.
🔜 | on the verge of | على شفا | She was on the verge of tears.
⏰ | on the point of | على وشك | He was on the point of giving up.
🏁 | the moment | لحظة أن، ما إن | The moment she saw him, she knew.
⚡ | in the nick of time | في اللحظة الأخيرة | They arrived in the nick of time.
🔚 | little did she know | لم تكن تعلم | Little did she know that he was watching.
""",
partners="""
a gripping story | قصة مشوّقة
lost in translation | ضاع في الترجمة
an open ending | نهاية مفتوحة
universal themes | موضوعات إنسانية عامة
resonate with readers | يلقى صدى لدى القرّاء
the moral of the story | العبرة من القصة
read between the lines | يقرأ ما بين السطور
a coming-of-age story | قصة نضوج
"""
,
grammar=dict(title="Narrative devices", ar="-",
en="Good storytellers control time. Past perfect continuous for a long action before a past moment: She had been waiting for years. Was about to / was on the point of + verb for something that nearly happened: I was about to leave when the phone rang. By the time + past simple, past perfect: By the time we arrived, the film had started. Add suspense with All of a sudden… or Little did she know that…",
rows=[("Long earlier action", "had been + -ing", "They had been walking for hours."), ("Nearly happened", "was about to / on the point of", "He was on the point of giving up."),
      ("Earlier than a moment", "By the time + past, had + p.p.", "By the time I woke, she had left."), ("Suspense", "Little did + subject + know…", "Little did we know what was coming.")],
practice="""
She had ___ waiting for hours when he finally arrived. | been
I was ___ to leave when the phone rang. | about / going
___ the time we arrived, the film had started. | By
He was on the ___ of giving up. | point
Little ___ she know that he was watching. | did
She ___ (live) in Paris for years before she moved home. | had lived / had been living
By the time help arrived, the fire ___ (destroy) the house. | had destroyed
All of a ___, the lights went out. | sudden
"""),
say="""
Stories are a way of making sense of the human condition. | -
The humour was lost in translation, but the poetry survived. | -
By the time I reached the last chapter, I had been reading all night. | -
It's a gripping story with a poignant, open ending. | -
I was about to give up on the book when the plot suddenly took off. | -
Little did the hero know that the stranger was his brother. | -
""",
dialog="""
A | What are you reading at the moment? | -
B | A translated novel. It was shortlisted for a big literary prize. | -
A | Is it any good? | -
B | It's gripping, but some of the humour is lost in translation. | -
A | Does it have a happy ending? | -
B | It's an open ending. I had been hoping for more, but it's haunting. | -
""",
talk=[("Tell the story of a memorable day.", "-", "I was about to ___ when ___. By the time ___."),
      ("Review a book or film you know.", "-", "It's gripping, but ___. The ending is ___."),
      ("Why do humans need stories?", "-", "Stories help us ___."),
      ("Can poetry be translated?", "-", "Some things are lost in translation, such as ___.")],
challenge=("Tell a 60-second story with suspense. Use had been + -ing, was about to, by the time and Little did … know.", "-"),
speaking=dict(
    part1=["Do you enjoy reading?", "What stories did you hear as a child?",
           "Do you prefer books or films?", "Do you read poetry?"],
    part2=dict(topic="Describe a story or book that influenced you.",
               points=["what it was", "when you read or heard it", "what happened in it", "and explain how it influenced you"]),
    part3=["Why are some stories popular in every culture?", "Is reading fiction a waste of time?",
           "What is lost when a book is translated?"])),

# ─────────────────────────────────────────────── 5
dict(id="justice", icon="🧑‍⚖️", title="Law and justice", ar="القانون والعدالة",
goals=[("I can discuss courts, crime and punishment.", "-"),
       ("I can talk about rules and rights formally: be required to, be entitled to, be to, shall.", "-"),
       ("I can weigh competing ideas of justice: punishment, deterrence and rehabilitation.", "-")],
words="""
⚖️ | jurisprudence | الفقه القانوني | Islamic jurisprudence has a long history.
📜 | statute | قانون مكتوب | The statute was changed last year.
📚 | precedent | سابقة قضائية | The case set a precedent.
📂 | case law | السوابق القضائية | Lawyers study case law.
🧑‍⚖️ | prosecution | الادّعاء | The prosecution presented new evidence.
👨‍💼 | prosecutor | المدّعي العام | The prosecutor asked for a long sentence.
🧍 | defendant | المدّعى عليه | The defendant denied everything.
🙋 | plaintiff | المدّعي | The plaintiff asked for compensation.
👔 | defence lawyer | محامي الدفاع | His defence lawyer appealed.
🗣️ | testimony | شهادة | Her testimony was crucial.
📝 | eyewitness account | رواية شاهد عيان | The eyewitness account was unreliable.
❓ | cross-examine | يستجوب (شاهد الطرف الآخر) | The lawyer will cross-examine the witness.
🏋️ | burden of proof | عبء الإثبات | The burden of proof is on the prosecution.
🤏 | beyond reasonable doubt | دون أدنى شك معقول | Guilt must be proved beyond reasonable doubt.
😇 | presumption of innocence | قرينة البراءة | Everyone has the presumption of innocence.
✅ | acquit | يبرّئ | The jury may acquit him.
🔨 | convict | يُدين | They could convict her of fraud.
📢 | hung jury | هيئة محلّفين منقسمة | The trial ended with a hung jury.
⛓️ | custodial sentence | عقوبة سجن | He received a custodial sentence.
🧹 | suspended sentence | حكم موقوف التنفيذ | He got a suspended sentence.
🔓 | parole | إفراج مشروط | He was released on parole.
👀 | probation | مراقبة قضائية | He's on probation for two years.
🔁 | repeat offender | مجرم متكرّر | He's a repeat offender.
📈 | recidivism | العَوْد إلى الجريمة | Recidivism rates are high.
🛑 | punitive | عقابي | The approach is too punitive.
🛡️ | deterrence | الردع | Deterrence is one aim of punishment.
⚔️ | retribution | القصاص، العقاب | Some people want retribution.
🤝 | restorative justice | العدالة التصالحية | Restorative justice brings victims and offenders together.
🙏 | plead guilty | يعترف بالذنب | He pleaded guilty. She will plead guilty.
🤝 | plea bargain | صفقة اعتراف | He accepted a plea bargain.
❌ | miscarriage of justice | خطأ قضائي | It was a miscarriage of justice.
🔗 | wrongful conviction | إدانة خاطئة | DNA proved it was a wrongful conviction.
↩️ | overturn | ينقض (حكمًا) | The court may overturn the decision.
👍 | uphold | يؤيّد (حكمًا) | The judges will uphold the ruling.
🏛️ | landmark ruling | حكم تاريخي | It was a landmark ruling.
🗺️ | jurisdiction | الاختصاص القضائي | The case is outside our jurisdiction.
⚖️ | due process | الإجراءات القانونية الواجبة | Everyone deserves due process.
🧑‍⚖️ | fair trial | محاكمة عادلة | Everyone has the right to a fair trial.
🆓 | legal aid | المساعدة القانونية المجانية | She qualified for legal aid.
🤲 | pro bono | دون أجر (للصالح العام) | The lawyer worked pro bono.
😤 | contempt of court | ازدراء المحكمة | He was jailed for contempt of court.
🤥 | perjury | شهادة الزور | Lying in court is perjury.
💼 | embezzlement | الاختلاس | The manager was charged with embezzlement.
🧺 | money laundering | غسل الأموال | Banks must report money laundering.
👔 | white-collar crime | جرائم ذوي الياقات البيضاء | White-collar crime is hard to detect.
🥷 | petty crime | جرائم بسيطة | Petty crime has fallen.
🧒 | juvenile offender | حَدَث جانح | A juvenile offender goes to a special court.
😇 | law-abiding | ملتزم بالقانون | Most citizens are law-abiding.
🦸 | vigilante | من يطبّق القانون بنفسه | The film's hero is a vigilante.
😏 | impunity | الإفلات من العقاب | Corrupt officials acted with impunity.
📜 | the letter of the law | نصّ القانون | He followed the letter of the law.
💡 | the spirit of the law | روح القانون | Judges consider the spirit of the law.
🔎 | forensic evidence | الأدلة الجنائية | Forensic evidence solved the case.
🧬 | DNA evidence | دليل الحمض النووي | DNA evidence freed him.
📹 | CCTV footage | تسجيلات كاميرات المراقبة | CCTV footage showed the thief.
🕵️ | alibi | حُجّة الغياب | He had a strong alibi.
🙅 | motive | دافع | What was the motive?
🔗 | accomplice | شريك في الجريمة | Police arrested his accomplice.
🚔 | in custody | قيد الاحتجاز | The suspect is in custody.
💰 | bail | كفالة | He was released on bail.
🏢 | public prosecution | النيابة العامة | The public prosecution opened an investigation.
⚖️ | Board of Grievances | ديوان المظالم | The Board of Grievances hears cases against the government.
🧾 | lawsuit | دعوى قضائية | She filed a lawsuit against the company.
🤝 | settle out of court | يتسوّى خارج المحكمة | They agreed to settle out of court.
💸 | damages | تعويضات | The court awarded damages.
🚗 | confiscate | يصادر | Police can confiscate the car.
⚖️ | proportionate | متناسب | The punishment must be proportionate.
😠 | harsh | قاسٍ | The sentence was too harsh.
🍬 | lenient | متساهل | The judge was lenient.
📋 | be required to | يكون مطلوبًا منه نظامًا | You may be required to give evidence.
🙅 | plead not guilty | يدفع ببراءته | He will plead not guilty.
⚖️ | be obliged to | يكون ملزمًا بـ | Employers may be obliged to pay damages.
✅ | mandatory | إلزامي | Wearing a seat belt is mandatory.
📜 | obligation | التزام | Parents have a legal obligation to send children to school.
🗣️ | allegation | ادّعاء، اتّهام | He denied the allegation.
❓ | alleged | مزعوم | The alleged crime took place at night.
🆓 | exempt from | مُعفى من | Some students are exempt from the fee.
📖 | shall | يجب (في نصوص الأنظمة والعقود) | The court shall decide within 30 days.
🙋 | be entitled to | يحق له | You may be entitled to compensation.
""",
partners="""
beyond reasonable doubt | دون أدنى شك معقول
a fair trial | محاكمة عادلة
plead guilty | يعترف بالذنب
set a precedent | يُرسي سابقة
a miscarriage of justice | خطأ قضائي
a landmark ruling | حكم تاريخي
act with impunity | يتصرّف دون خوف من العقاب
settle out of court | يتسوّى خارج المحكمة
"""
,
grammar=dict(title="Formal obligation and rights", ar="-",
en="Laws and official texts say must and may formally. Be required to or be obliged to + verb: Witnesses are required to tell the truth. Be to + verb for an official instruction or arrangement: The defendant is to appear in court on Monday. Shall in laws and contracts: The tenant shall pay the rent monthly. Be entitled to for a right: Everyone is entitled to a fair trial. Be prohibited from + -ing for a ban: Visitors are prohibited from taking photos.",
rows=[("Duty", "be required / obliged to + verb", "Jurors are required to stay silent."), ("Instruction", "be to + verb", "You are to report to the police daily."),
      ("Laws and contracts", "shall + verb", "The court shall decide within 30 days."), ("Right / ban", "be entitled to · be prohibited from", "She is entitled to legal aid.")],
practice="""
Witnesses are ___ to tell the truth. (it's their duty) | required / obliged
The defendant ___ to appear in court on Monday. (an official arrangement) | is
Every citizen is ___ to a fair trial. (it's their right) | entitled
Visitors are prohibited ___ taking photos in court. | from
The tenant ___ pay the rent on the first of each month. (contract language) | shall
Drivers are ___ to carry a licence. (a duty) | required / obliged
The suspect ___ to remain in the country until the trial. (an official instruction) | is
Smoking is ___ in all public buildings. (banned) | prohibited / banned / forbidden
"""),
say="""
Everyone is entitled to a fair trial and the presumption of innocence. | -
Witnesses are required to tell the truth under oath. | -
Guilt must be proved beyond reasonable doubt. | -
Critics argue that prison is not an effective deterrent. | -
Restorative justice can reduce reoffending. | -
The defendant is to appear in court again next month. | -
""",
dialog="""
A | Did you follow the fraud trial? | -
B | Yes. The manager was charged with embezzlement. | -
A | Is he in prison now? | -
B | Not yet. He's on bail, but he is obliged to report to the police every week. | -
A | When is the verdict? | -
B | The court is to announce it on Thursday. He's entitled to appeal, of course. | -
""",
talk=[("What is the purpose of prison?", "-", "Some argue it's a deterrent; others ___."),
      ("What should every citizen be required to do?", "-", "Every citizen should be required to ___."),
      ("What rights should young offenders have?", "-", "They should be entitled to ___."),
      ("Is the punishment always proportionate?", "-", "Sometimes it's too harsh, for example ___.")],
challenge=("Explain the rules of a place you know, such as a school, a club or a workplace, in formal language for 60 seconds. Use be required to, be entitled to, be prohibited from and be to.", "-"),
speaking=dict(
    part1=["Have you ever been a witness to anything?", "Do you like crime dramas?",
           "Are the laws in your country strict?", "Have you ever broken a rule at school?"],
    part2=dict(topic="Describe a rule or law that you think is important.",
               points=["what it is", "who it applies to", "what happens if people break it", "and explain why you think it is important"]),
    part3=["What is more important: punishment or rehabilitation?", "Should the punishment always fit the crime?",
           "How can societies reduce crime among young people?"])),

# ─────────────────────────────────────────────── 6
dict(id="migration", icon="🧳", title="Migration and belonging", ar="الهجرة والانتماء",
goals=[("I can discuss migration, identity and belonging.", "-"),
       ("I can generalise precisely with articles: migrants, the migrant, the elderly.", "-"),
       ("I can talk at length about a place and what it means to me.", "-")],
words="""
🌍 | expatriate community | الجالية المغتربة | The expatriate community is large.
🧳 | guest worker | عامل ضيف | Guest workers built the city. A guest worker sends money home.
✈️ | emigrant | مهاجر (من بلده) | An emigrant often sends money home.
🛬 | immigrate | يهاجر إلى | They plan to immigrate to Canada.
🆘 | asylum seeker | طالب لجوء | An asylum seeker waits months for a decision.
🏚️ | displaced person | نازح | Every displaced person needs help.
🏠 | host country | البلد المضيف | They adapted to the host country.
🗺️ | homeland | الوطن الأم | He never forgot his homeland.
📍 | country of origin | بلد المنشأ | What's your country of origin?
👨‍👩‍👧 | second-generation | الجيل الثاني | She's a second-generation immigrant.
🌐 | third culture kid | طفل الثقافة الثالثة | As a third culture kid, I feel at home everywhere.
🔀 | bicultural | ثنائي الثقافة | Bicultural children often speak two languages.
🧬 | hybrid identity | هوية هجينة | Many migrants have a hybrid identity.
🫗 | assimilation | الذوبان، الاندماج الكامل | Assimilation can mean losing your culture.
🎨 | multiculturalism | التعدّدية الثقافية | Multiculturalism is a source of strength.
🍲 | melting pot | بوتقة انصهار | New York is a melting pot.
🧩 | cultural mosaic | فسيفساء ثقافية | Canada is a cultural mosaic.
🏡 | place to call home | مكان تسمّيه وطنًا | Everyone needs a place to call home.
🍂 | rootless | بلا جذور | He felt rootless after moving so often.
🌱 | uprooted | مقتلَع من جذوره | The war uprooted whole families.
💭 | longing | حنين، شوق | She felt a deep longing for home.
🚷 | exile | منفى | The poet lived in exile.
💸 | remittances | التحويلات المالية | Remittances support millions of families.
🧠 | brain gain | استقطاب العقول | The country enjoys a brain gain.
👷 | labour migration | هجرة العمالة | Labour migration shaped the Gulf.
🪪 | residency permit | تصريح إقامة | He renewed his residency permit.
⭐ | premium residency | الإقامة المميّزة | She applied for premium residency.
📜 | naturalisation | التجنيس | Naturalisation takes years.
🛂 | dual nationality | الجنسية المزدوجة | He has dual nationality.
🧾 | visa sponsorship | كفالة التأشيرة | The job includes visa sponsorship.
😠 | xenophobia | كراهية الأجانب | Xenophobia rises in hard times.
🤝 | social cohesion | التماسك الاجتماعي | Sport builds social cohesion.
👪 | kinship | القرابة | Kinship ties are strong in the Gulf.
🗣️ | ancestral language | لغة الأجداد | Many children lose their ancestral language.
🔄 | reverse culture shock | صدمة ثقافية عكسية | I had reverse culture shock when I returned.
🌳 | make a home | يصنع لنفسه بيتًا | It's hard to make a home in a new city.
🏠 | find your feet | يتأقلم ويعتاد | It takes time to find your feet.
🐟 | a fish out of water | كالسمكة خارج الماء | I felt like a fish out of water.
🌉 | between two worlds | بين عالمين | Many migrants live between two worlds.
🧭 | displacement | النزوح، التهجير | Climate change causes displacement.
🚢 | perilous journey | رحلة محفوفة بالمخاطر | They made a perilous journey by sea.
🧱 | border control | مراقبة الحدود | Border control has become stricter.
🛂 | undocumented | غير موثَّق (بلا أوراق) | Many undocumented workers fear the police.
🏕️ | makeshift shelter | مأوى مؤقت | They lived in a makeshift shelter.
🏛️ | aid agency | وكالة إغاثة | An aid agency delivered food.
🤲 | resettle | يعيد التوطين | The UN will resettle the family in Sweden.
📊 | net migration | صافي الهجرة | Net migration rose last year.
🧑‍🔧 | highly skilled | عالي المهارة | The country wants highly skilled workers.
💼 | talent visa | تأشيرة المواهب | She came on a talent visa.
🌏 | multi-ethnic | متعدّد الأعراق | Dubai is a multi-ethnic city.
🏘️ | enclave | حيّ منعزل لجالية | The neighbourhood is an ethnic enclave.
🧕 | customs and traditions | العادات والتقاليد | They kept their customs and traditions.
🍛 | taste of home | طعم الوطن | Kabsa is the taste of home.
📞 | bridge the distance | يتغلّب على البُعد | Video calls bridge the distance.
💬 | mother country | الوطن الأم | They still call it the mother country.
🌍 | global citizen | مواطن عالمي | I see myself as a global citizen.
🧳 | transient | عابر، مؤقت | It's a transient population.
🏜️ | tribal ties | الروابط القبلية | Tribal ties remain strong.
🏡 | ancestral home | بيت الأجداد | We visited our ancestral home.
🧓 | patriarch | كبير العائلة | The patriarch keeps the family together.
🕰️ | wistful | حزين حنينًا | She sounded wistful.
🖼️ | sense of place | الإحساس بالمكان | The novel has a strong sense of place.
🧭 | rootedness | التجذّر | Rootedness gives people stability.
🏳️ | allegiance | الولاء | He swore allegiance to his new country.
🫂 | inclusive society | مجتمع شامل للجميع | We want an inclusive society.
❄️ | alienation | الاغتراب | Many migrants feel alienation.
🧑‍🤝‍🧑 | integrate into | يندمج في | It takes time to integrate into a new society.
🙌 | embrace | يتقبّل، يحتضن | Learn to embrace the local culture.
🧠 | straddle | يجمع بين، يقف على طرفين | Many writers straddle two cultures.
👵 | the elderly | كبار السن | The elderly often miss home.
🧒 | the young | الشباب والصغار | The young adapt quickly.
👋 | newcomer | قادم جديد | Every newcomer needs a friend.
🏘️ | host community | المجتمع المضيف | The host community welcomed them.
📝 | citizenship test | اختبار الجنسية | He passed the citizenship test.
👨‍👩‍👧 | family reunification | لمّ شمل الأسرة | Family reunification can take years.
""",
partners="""
a sense of belonging | الشعور بالانتماء
put down roots | يستقرّ ويؤسّس حياته
feel at home | يشعر بالألفة
a fish out of water | كالسمكة خارج الماء
between two worlds | بين عالمين
a perilous journey | رحلة محفوفة بالمخاطر
a melting pot | بوتقة انصهار
keep in touch | يبقى على تواصل
"""
,
grammar=dict(title="Articles for generalising", ar="-",
en="To talk about a group in general, use a plural noun with no article: Migrants send money home. Use the + adjective for a group of people: the elderly, the young, the poor. In formal writing, the + singular noun can mean a whole class: The migrant worker often lives far from family. Use the with nationalities that end in -sh, -ch or -ese: the British, the Japanese. Use no article with uncountable nouns in general: Migration changes cities (not The migration changes cities).",
rows=[("Plural, no article", "migrants · refugees", "Refugees need safety first."), ("the + adjective", "the elderly · the young · the poor", "The young adapt quickly."),
      ("the + singular (formal)", "the migrant worker", "The migrant worker sends money home."), ("Uncountable, no article", "migration · identity", "Identity is complicated.")],
practice="""
___ elderly often find it hardest to adapt. | The
___ young usually learn a new language fastest. | The
Many countries help ___ poor with housing. | the
In formal writing: ___ migrant worker often lives far from family. | The
___ Japanese have a word for this feeling of longing. | The
Society should care for ___ sick. | the
___ Dutch are famous for cycling. | The
The young and ___ old can learn from each other. | the
"""),
say="""
Migrants bring new skills, foods and ideas to a city. | -
The young usually adapt faster than the elderly. | -
Many second-generation migrants live between two worlds. | -
It took me two years to feel at home and put down roots. | -
A sense of belonging matters more than a passport. | -
The poet, whose family lived in exile, wrote about longing. | -
""",
dialog="""
A | Where do you feel you belong? | -
B | It's complicated. I'm a third culture kid. | -
A | Meaning? | -
B | I grew up in three countries, and none of them feels completely like home. | -
A | Is it harder for the older generation? | -
B | Much harder. The young adapt quickly; the elderly often miss home all their lives. | -
""",
talk=[("Describe a place that means a lot to you.", "-", "It's the place where ___."),
      ("Should migrants keep their own culture?", "-", "Integration doesn't mean assimilation; ___."),
      ("Who finds it hardest to move to a new country?", "-", "The elderly ___, while the young ___."),
      ("How has migration changed your country?", "-", "Migrants have brought ___.")],
challenge=("Speak for 60 seconds about migration in your country. Generalise carefully: plural nouns, the + adjective (the young, the elderly) and no article with uncountable nouns.", "-"),
speaking=dict(
    part1=["Where is your hometown?", "Have you ever lived in another country?",
           "Do you keep in touch with relatives abroad?", "What food reminds you of home?"],
    part2=dict(topic="Describe a place where you feel you belong.",
               points=["where it is", "how often you go there", "what you do there", "and explain why you feel you belong there"]),
    part3=["Why do people leave their home countries?", "What are the benefits of a multicultural society?",
           "Is it possible to belong to two countries?"])),
# ─────────────────────────────────────────────── 7
dict(id="goodlife", icon="🌅", title="The good life", ar="الحياة الطيبة",
goals=[("I can discuss happiness, meaning and how to live well.", "-"),
       ("I can compare precisely: the more… the more, nowhere near as, far, by far.", "-"),
       ("I can distinguish between closely related ideas.", "-")],
words="""
🌱 | flourishing | الازدهار الإنساني | Aristotle wrote about human flourishing.
🍰 | hedonism | مذهب اللذّة | Hedonism focuses on pleasure.
😊 | life satisfaction | الرضا عن الحياة | Life satisfaction rises with age.
🧭 | purpose in life | الهدف في الحياة | A purpose in life protects health.
🔝 | self-actualisation | تحقيق الذات | Maslow placed self-actualisation at the top.
😇 | virtue | فضيلة | Patience is a virtue.
⚖️ | moderation | الاعتدال | Everything in moderation.
🎯 | the golden mean | الوسط الذهبي | Courage is the golden mean between fear and recklessness.
🍫 | indulgence | الانغماس في الملذّات | Chocolate is my only indulgence.
⏳ | self-restraint | ضبط النفس | Self-restraint is a virtue.
⚡ | instant gratification | الإشباع الفوري | Social media offers instant gratification.
🏃 | hedonic treadmill | دوّامة اللذّة | Buying more puts us on a hedonic treadmill.
🏡 | keep up with the Joneses | يجاري الآخرين في المظاهر | Don't try to keep up with the Joneses.
⌚ | flashy | مبهرج | He drives a flashy car.
💎 | flaunt | يتباهى بـ | Some people flaunt their wealth online.
🧺 | pare down | يقلّص إلى الأساسيات | Pare down your possessions.
🌿 | simple living | العيش البسيط | Simple living reduces stress.
🪙 | careful with money | حريص في الإنفاق | My grandparents were careful with money.
💰 | well-heeled | ميسور الحال | It's a well-heeled neighbourhood.
🌾 | abundance | الوفرة | We live in an age of abundance.
📉 | scarcity mindset | عقلية الندرة | A scarcity mindset makes people anxious.
🍵 | savour | يتذوّق، يستمتع ببطء | Savour the moment.
☮️ | inner peace | السلام الداخلي | Prayer gives me inner peace.
🌊 | serenity | الصفاء والسكينة | The desert has a special serenity.
⚖️ | equanimity | رباطة الجأش، الاتزان | She accepted the news with equanimity.
🌧️ | adversity | الشدائد | Adversity builds character.
😔 | hardship | المشقّة | They lived through great hardship.
🤲 | solace | السلوى، العزاء | She found solace in her faith.
🕌 | spirituality | الروحانية | Spirituality is part of a good life.
❤️ | benevolence | الإحسان، الخيرية | Benevolence is a core value.
🤝 | social ties | الروابط الاجتماعية | Strong social ties predict happiness.
🧘 | solitude | العزلة الهادئة | Some solitude is healthy.
🛋️ | leisure | وقت الفراغ، الترفيه | Leisure is not the same as laziness.
🤔 | contemplation | التأمّل | Contemplation needs quiet.
🔍 | introspection | التأمّل الذاتي | Too much introspection can be unhealthy.
🪞 | authenticity | الأصالة، الصدق مع النفس | Authenticity means being true to yourself.
✅ | live up to | يرقى إلى | He tried to live up to his father's name.
😌 | tranquillity | الطمأنينة | The garden offers tranquillity.
🏅 | a life well lived | حياة عِيشت بإحسان | His was a life well lived.
❓ | the meaning of life | معنى الحياة | Philosophers debate the meaning of life.
🏃 | pursuit of happiness | السعي وراء السعادة | The pursuit of happiness can make us unhappy.
⏰ | quality time | وقت نوعي | Spend quality time with your family.
🎁 | zest for life | حبّ الحياة والإقبال عليها | She has a real zest for life.
🍃 | the simple pleasures | المُتع البسيطة | I enjoy the simple pleasures of life.
🏆 | material success | النجاح المادي | Material success isn't everything.
🙏 | counting your blessings | تَعداد النِّعَم | Counting your blessings improves mood.
😟 | existential | وجودي | He's having an existential crisis.
🌙 | transcendent | متسامٍ | Some experiences feel transcendent.
🧠 | wellbeing economy | اقتصاد الرفاه | Some countries measure a wellbeing economy.
📊 | gross national happiness | السعادة القومية الإجمالية | Bhutan measures gross national happiness.
🔁 | diminishing returns | تناقص العوائد | Money brings diminishing returns.
💸 | beyond a certain point | بعد حدّ معيّن | Beyond a certain point, money doesn't help.
⚖️ | trade off | يقايض | People trade off time for money.
🎢 | fleeting | عابر، زائل | Pleasure is fleeting.
🌳 | lasting | دائم | Meaning brings lasting happiness.
💫 | elusive | بعيد المنال | Happiness can be elusive.
🧩 | intertwined | متشابك | Health and happiness are intertwined.
🔀 | distinguish between | يميّز بين | We must distinguish between pleasure and meaning.
🔗 | overlap | يتداخل | Happiness and meaning overlap.
🎯 | at odds with | متعارض مع | His lifestyle is at odds with his values.
🫶 | selflessness | نكران الذات | Selflessness is admired everywhere.
🍽️ | gluttony | الشراهة | Gluttony is one of the old vices.
🐢 | slow living | العيش ببطء | Slow living is a reaction to stress.
🏞️ | being in nature | التواجد في الطبيعة | Being in nature lowers stress.
🧑‍🤝‍🧑 | neighbourliness | حُسن الجوار | Neighbourliness is disappearing in big cities.
🌍 | pay it forward | يردّ المعروف لغيره | Help others and pay it forward.
🎨 | pastime | هواية، تسلية | Fishing is his favourite pastime.
😴 | rest and recuperation | الراحة والاستجمام | You need rest and recuperation.
🧾 | the more | كلّما زاد | The more you give, the more you receive.
📏 | nothing like as | ليس قريبًا أبدًا من | Money is nothing like as important as health.
📈 | a great deal | كثيرًا جدًا | Life is a great deal better now.
🏆 | by far | بفارق كبير | It's by far the best decision I've made.
🟰 | every bit as | بالقدر نفسه تمامًا | Rest is every bit as important as work.
📉 | not nearly as | ليس بالقدر نفسه إطلاقًا | It's not nearly as hard as you think.
✌️ | twice as | ضعف | She's twice as happy since she moved.
🔼 | infinitely | بكثير جدًا، بلا حدود | Health is infinitely more valuable than money.
➖ | marginally | بشكل طفيف | Richer people are only marginally happier.
""",
partners="""
human flourishing | الازدهار الإنساني
peace of mind | راحة البال
quality time | وقت نوعي
the simple pleasures | المتع البسيطة
diminishing returns | تناقص العوائد
live up to expectations | يرقى إلى التوقعات
find solace in | يجد السلوى في
at odds with | متعارض مع
"""
,
grammar=dict(title="Precise comparison", ar="-",
en="Make comparisons exact. Big difference: far / much / considerably / a great deal + comparative (far more important); by far + superlative (by far the best). Small difference: slightly / marginally / a little (marginally happier). No difference: every bit as… as, just as… as. Large negative: nowhere near as / not nearly as… as. Change together: The more you give, the happier you become.",
rows=[("Big gap", "far / considerably + comparative", "Health is far more valuable."), ("Small gap", "marginally / slightly + comparative", "It's slightly cheaper."),
      ("Equal", "every bit as / just as … as", "Rest is every bit as vital as work."), ("Parallel change", "The + comparative…, the + comparative…", "The older I get, the calmer I feel.")],
practice="""
Money is ___ near as important as health. | nowhere
It's ___ far the best decision I've made. | by
Rest is every ___ as important as work. | bit
The more you give, the ___ you receive. | more
Richer people are only ___ happier. (a small difference) | marginally
The older I get, ___ calmer I feel. | the
She's ___ happier than before. (a lot) | much / far / considerably
It's not ___ as hard as you think. | nearly
"""),
say="""
Beyond a certain point, money brings diminishing returns. | -
The more time I spend in nature, the calmer I feel. | -
Pleasure is fleeting, but meaning is lasting. | -
Friendship is far more important than material success. | -
Rest is every bit as important as hard work. | -
We need to distinguish between pleasure and a sense of purpose. | -
""",
dialog="""
A | Do you think money makes people happy? | -
B | Up to a point. Beyond that, there are diminishing returns. | -
A | So what matters most? | -
B | Social ties, by far. People with close friends are considerably happier. | -
A | And having a purpose? | -
B | That's every bit as important. Pleasure is fleeting; meaning is lasting. | -
""",
talk=[("What does a good life mean to you?", "-", "For me, a good life is ___."),
      ("Compare happiness now and ten years ago.", "-", "I'm considerably ___ than ___."),
      ("Is minimalism a good idea?", "-", "The less you own, the ___."),
      ("Is pleasure the same as meaning?", "-", "We must distinguish between ___ and ___.")],
challenge=("Talk for 60 seconds about what makes a good life. Use far / by far, nowhere near as, every bit as and the more… the more.", "-"),
speaking=dict(
    part1=["What makes you happy?", "Do you prefer a busy or a quiet life?",
           "How do you relax?", "Do you spend enough time with your family?"],
    part2=dict(topic="Describe a time when you felt truly content.",
               points=["when it was", "where you were", "who you were with", "and explain why you felt so content"]),
    part3=["Are people today happier than in the past?", "Can governments make people happier?",
           "Is it selfish to pursue your own happiness?"])),

# ─────────────────────────────────────────────── 8
dict(id="education", icon="🎓", title="Education and merit", ar="التعليم والجدارة",
goals=[("I can discuss fairness in education, exams and opportunity.", "-"),
       ("I can say what schools make, let and help students do: make, let, allow, enable, force.", "-"),
       ("I can argue about talent, effort and privilege.", "-")],
words="""
🏅 | on merit | على أساس الجدارة | Places are awarded on merit.
📝 | entrance exam | اختبار القبول | She passed the entrance exam.
📊 | standardised testing | الاختبارات المعيارية | Standardised testing is controversial.
🧠 | aptitude test | اختبار القدرات | The aptitude test measures reasoning.
🚪 | admissions | القبول | University admissions are competitive.
🏫 | selective school | مدرسة انتقائية | It's a selective school.
🔀 | mixed-ability | متفاوت المستويات | Mixed-ability classes are harder to teach.
🌟 | gifted and talented | الموهوبون والمتفوّقون | Mawhiba supports gifted and talented students.
👑 | privilege | الامتياز | Privilege isn't always visible.
😟 | disadvantaged | محروم، من فئة أقلّ حظًا | Disadvantaged pupils need more support.
🏟️ | level playing field | تكافؤ الفرص | Exams should create a level playing field.
🟰 | equal opportunity | تكافؤ الفرص | We believe in equal opportunity.
🎯 | quota | حصّة | The university has a quota for rural students.
💼 | tutoring industry | صناعة الدروس الخصوصية | The tutoring industry is booming.
👩‍🏫 | private tutor | مدرّس خصوصي | Many families hire a private tutor.
📚 | cramming | الحفظ المكثّف قبل الاختبار | Cramming doesn't lead to real learning.
🧩 | holistic education | التعليم الشمولي | Holistic education develops the whole person.
🎓 | credential | مؤهّل، شهادة | A degree is just one credential.
📈 | grade inflation | تضخّم الدرجات | Grade inflation makes top grades meaningless.
🧾 | honour code | ميثاق الشرف | Students sign an honour code.
🤫 | contract cheating | الغشّ التعاقدي (شراء الأعمال) | Contract cheating is a growing problem.
✅ | accreditation | الاعتماد الأكاديمي | The programme has international accreditation.
📋 | league table | جدول الترتيب | The school is top of the league table.
🏛️ | prestigious | مرموق | It's a prestigious university.
🎓 | elite university | جامعة نخبوية | She got into an elite university.
👥 | alumni | الخرّيجون | The alumni donate generously.
🧾 | means-tested | حسب الدخل | The grant is means-tested.
🆓 | tuition-free | بلا رسوم دراسية | Public universities are tuition-free.
💳 | student debt | ديون الطلاب | Student debt is a crisis in the US.
🚪 | dropout rate | نسبة التسرّب | The dropout rate has fallen.
📉 | attainment gap | فجوة التحصيل | The attainment gap between rich and poor is wide.
😕 | underachieve | يحقّق أقلّ من قدراته | Bright boys often underachieve.
🏃 | overachiever | متفوّق بإفراط | She's an overachiever.
🌸 | late bloomer | من يتألّق متأخرًا | Einstein was a late bloomer.
💎 | innate ability | قدرة فطرية | Is talent an innate ability?
🧬 | nature versus nurture | الوراثة مقابل البيئة | It's the old nature versus nurture debate.
🌱 | fixed mindset | العقلية الثابتة | A fixed mindset limits learning.
💪 | tenacity | الإصرار | Tenacity matters more than IQ.
🏋️ | stick at it | يثابر عليه | If you stick at it, you'll improve.
🧮 | IQ | معدّل الذكاء | IQ tests measure only some skills.
🧠 | cognitive ability | القدرة المعرفية | Sleep improves cognitive ability.
🚀 | fast-track | مسار سريع | She's on the fast-track programme.
🎯 | setting by ability | التجميع حسب القدرة | Setting by ability is common in maths.
🏠 | home-schooling | التعليم المنزلي | Home-schooling is growing.
🌐 | blended learning | التعلّم المدمج | Blended learning combines online and classroom work.
🎓 | gap year | سنة فاصلة | He took a gap year before university.
🏆 | valedictorian | الأول على الدفعة | She was the valedictorian.
🎖️ | with honours | مع مرتبة الشرف | He graduated with honours.
🧾 | grade point average | المعدّل التراكمي | His grade point average is 3.9.
✉️ | personal statement | خطاب الدافع الشخصي | Write a strong personal statement.
✉️ | letter of recommendation | خطاب توصية | I need a letter of recommendation.
📅 | deferred | مؤجَّل | Her place was deferred for a year.
🧑‍🎓 | first-generation student | طالب من أول جيل جامعي | He's a first-generation student.
🏫 | rural school | مدرسة ريفية | A rural school often lacks resources.
👨‍👩‍👧 | parental involvement | مشاركة الوالدين | Parental involvement improves results.
🔑 | gatekeeping | التحكّم في الوصول | Exams act as gatekeeping.
📚 | curriculum reform | إصلاح المناهج | Curriculum reform takes years.
🧑‍🏫 | pedagogy | علم التربية، أسلوب التدريس | Modern pedagogy focuses on the learner.
🎯 | learning outcomes | نواتج التعلّم | Every course lists its learning outcomes.
📝 | formative assessment | التقويم التكويني | Formative assessment guides learning.
🏁 | summative assessment | التقويم الختامي | The final exam is a summative assessment.
🤝 | peer tutoring | التعليم بالأقران | Peer tutoring helps both students.
🧒 | early years | مرحلة الطفولة المبكرة | The early years shape everything.
🎓 | brain drain | هجرة العقول | Poor countries suffer brain drain.
⏳ | late starter | من بدأ متأخرًا | I was a late starter in English.
🔓 | enable | يمكّن | Grants can enable poor students to study.
⛓️ | compel | يُجبر | The law can compel schools to change.
🚧 | deter | يُثني، يردع | High fees can deter good students.
📝 | teach to the test | يدرّس من أجل الاختبار فقط | Many schools teach to the test.
🥄 | spoon-feed | يلقّن | Don't spoon-feed your students.
🧭 | independent learner | متعلّم مستقل | She's an independent learner.
🕰️ | allow for | يتيح، يترك مجالًا لـ | The timetable should allow for breaks.
""",
partners="""
a level playing field | تكافؤ الفرص
equal opportunity | تكافؤ الفرص
grade inflation | تضخّم الدرجات
the attainment gap | فجوة التحصيل
a late bloomer | من يتألّق متأخرًا
nature versus nurture | الوراثة مقابل البيئة
take a gap year | يأخذ سنة فاصلة
graduate with honours | يتخرّج مع مرتبة الشرف
"""
,
grammar=dict(title="Causative verbs: make, let, allow, enable, force", ar="-",
en="Make and let take an object + base form, with no to: Exams make students memorise facts. Good teachers let students ask questions. Allow, enable, force, encourage and require take an object + to-infinitive: Scholarships enable poor students to attend. League tables force schools to teach to the test. Help works with or without to. In the passive, make takes to: We were made to wear a uniform.",
rows=[("No to", "make / let + object + verb", "Exams make us memorise."), ("With to", "allow / enable / force + object + to", "Grants enable students to study."),
      ("Help", "help + object + (to) verb", "Tutors help pupils (to) catch up."), ("Passive", "be made to · be allowed to", "We were made to stand up.")],
practice="""
Exams make students ___ facts. (memorise) | memorise
Good teachers let students ___ questions. (ask) | ask
Scholarships enable poor students ___ attend university. | to
We were made ___ wear a uniform at school. | to
The new rules force schools ___ publish their results. | to
My parents didn't let me ___ (go) out on school nights. | go
The scheme allows students ___ study part-time. | to
We were not allowed ___ use calculators. | to
"""),
say="""
Exams often make students memorise rather than think. | -
Scholarships enable talented students to study abroad. | -
Exams are meant to create a level playing field, but they don't always. | -
Grit and perseverance matter more than innate ability. | -
Good teachers let students make mistakes. | -
League tables force schools to teach to the test. | -
""",
dialog="""
A | How did your exams go? | -
B | Not great. Our school made us memorise everything. | -
A | Did your teachers let you ask questions? | -
B | Hardly. The exam system forces them to rush through the syllabus. | -
A | My university is different. It allows students to choose their own projects. | -
B | Lucky you. That enables you to learn what you actually care about. | -
""",
talk=[("What did your school make you do?", "-", "My school made us ___."),
      ("Are exams a fair way to choose students?", "-", "They create a level playing field, but ___."),
      ("What should schools let students do?", "-", "Schools should let students ___ and allow them to ___."),
      ("Talent or hard work: which matters more?", "-", "I'd say grit, because ___.")],
challenge=("Talk for 60 seconds about your school: what it made you do, what it let you do, and what a good school should enable students to do.", "-"),
speaking=dict(
    part1=["What did you enjoy most at school?", "Did you have a favourite teacher?",
           "Do you prefer exams or coursework?", "Would you like to study again in the future?"],
    part2=dict(topic="Describe something you wish you had learned when you were younger.",
               points=["what it is", "why you didn't learn it", "how it would help you now", "and explain how you feel about it"]),
    part3=["Is it fair to select students by exams?", "Should university education be free for everyone?",
           "Does success depend more on talent or on hard work?"])),

# ─────────────────────────────────────────────── 9
dict(id="art", icon="🖼️", title="Art and value", ar="الفن والقيمة",
goals=[("I can discuss the art market, museums and cultural value.", "-"),
       ("I can use strong collocations: utterly, highly, deeply, bitterly, widely.", "-"),
       ("I can argue about what makes art valuable.", "-")],
words="""
💰 | art market | سوق الفن | The art market is booming.
🔨 | auction house | دار مزادات | The painting was sold by an auction house.
💵 | appraise | يثمّن | An expert will appraise the painting.
🏷️ | valuation | تقييم مالي | The valuation was ten million.
💎 | priceless | لا يُقدَّر بثمن | The manuscript is priceless.
🗑️ | worthless | بلا قيمة | The copy is worthless.
🧑‍💼 | collector | جامع (تُحف) | He's a serious collector.
🗃️ | curate | يُنسّق (معرضًا) | She will curate the exhibition.
🔙 | solo show | معرض فردي | She had her first solo show.
🏛️ | museum piece | قطعة متحفية | My old phone is a museum piece.
🛒 | acquisition | اقتناء | The painting is the museum's latest acquisition.
🤲 | philanthropist | محسن، فاعل خير | A philanthropist funded the museum.
💼 | endowment | وقف، هِبة | The museum has a large endowment.
🛠️ | painstaking | دقيق ومُضنٍ | The work was painstaking.
🧑‍🔬 | conservator | مرمِّم | A conservator cleaned the painting.
🖌️ | copyist | ناسخ لوحات | The copyist worked in the Louvre.
🕵️ | forger | مزوِّر | The forger fooled experts for years.
👁️ | aesthetic value | القيمة الجمالية | Its aesthetic value is undeniable.
💡 | intrinsic value | القيمة الجوهرية | Does art have intrinsic value?
📈 | market value | القيمة السوقية | Its market value has doubled.
💼 | investment piece | قطعة استثمارية | Rich buyers see art as an investment piece.
📦 | commodity | سلعة | Art has become a commodity.
🏭 | commodify | يحوّل إلى سلعة | Social media can commodify creativity.
🏭 | factory-made | مصنوع في مصنع | Factory-made rugs are cheaper.
🧵 | handcrafted | مصنوع يدويًا | The rug is handcrafted.
🧑‍🎨 | artisan | حِرفي | A local artisan made the pottery.
🪡 | bespoke | مصنوع حسب الطلب | He wears bespoke suits.
🔢 | limited edition | إصدار محدود | It's a limited edition print.
🎨 | street art | فن الشارع | Street art is now in galleries.
🖍️ | graffiti | الكتابة على الجدران | Graffiti can be art or vandalism.
🧱 | mural | جدارية | A huge mural covers the wall.
🏙️ | public art | الفن العام | Public art makes cities beautiful.
👑 | patronage | الرعاية | Art has always depended on patronage.
🤝 | cultural diplomacy | الدبلوماسية الثقافية | Exhibitions are a form of cultural diplomacy.
🎩 | elitist | نخبوي | Opera is seen as elitist.
🧠 | highbrow | راقٍ، للنخبة | It's a highbrow magazine.
📺 | lowbrow | شعبي، سطحي | Reality TV is lowbrow.
🙄 | philistine | جاهل بالفن | Don't be a philistine!
🍷 | connoisseur | خبير ذوّاق | He's a connoisseur of Islamic art.
🦩 | kitsch | فن رخيص مبتذل | The souvenir shop is full of kitsch.
🏺 | antiquities | الآثار | Smuggling antiquities is a crime.
🏛️ | repatriation | إعادة (الآثار) إلى موطنها | Many call for the repatriation of artefacts.
🗿 | archaeological find | اكتشاف أثري | The archaeological find is 3,000 years old.
🗺️ | archaeological site | موقع أثري | Hegra is an archaeological site.
🏜️ | AlUla | العُلا | AlUla is an open-air museum.
📜 | calligrapher | خطّاط | The calligrapher spent months on one page.
🔷 | arabesque | الأرابيسك | Arabesque decorates the walls.
🖼️ | miniature painting | المنمنمات | Persian miniature painting is detailed.
🏺 | ceramics | الخزف | She studies Islamic ceramics.
🎟️ | blockbuster exhibition | معرض جماهيري ضخم | The blockbuster exhibition drew a million visitors.
🎫 | footfall | عدد الزوار | Footfall has doubled since the museum opened.
📸 | selfie spot | مكان للسيلفي | The installation is a popular selfie spot.
💬 | art criticism | النقد الفني | Art criticism is a profession.
✍️ | art critic | ناقد فني | The art critic hated it.
⭐ | rave review | مراجعة حماسية | The show got rave reviews. It received a rave review.
👎 | scathing | لاذع | The review was scathing.
🔥 | hyped | مُبالغ في الترويج له | The show was hyped.
💡 | unsung | مجهول القدر | She's an unsung hero of Saudi art.
🎯 | seminal | مؤسِّس، بالغ التأثير | It's a seminal work.
🧠 | intellectually demanding | يتطلّب جهدًا ذهنيًا | Conceptual art is intellectually demanding.
💸 | eye-watering | باهظ جدًا | It sold for an eye-watering sum.
🤑 | record-breaking | محطّم للأرقام القياسية | It was a record-breaking sale.
🔐 | private collection | مجموعة خاصة | It's in a private collection.
🌍 | on loan | معار | The painting is on loan from Paris.
🔄 | touring exhibition | معرض متنقّل | The touring exhibition visits five cities.
🎨 | art for art's sake | الفن من أجل الفن | I believe in art for art's sake.
😠 | utterly | تمامًا، كليًا | The idea is utterly ridiculous.
📈 | highly | بدرجة عالية | It's highly unlikely to sell.
💙 | deeply | بعمق | The film is deeply moving.
😞 | bitterly | بمرارة، بشدّة | I was bitterly disappointed.
📊 | vastly | إلى حدّ بعيد | It's vastly overrated.
🐌 | painfully | بشكل مؤلم | The film is painfully slow.
🌍 | widely regarded | يُعتبر على نطاق واسع | He's widely regarded as a genius.
🙏 | sorely missed | يُفتقد بشدّة | She will be sorely missed.
💯 | fully aware | مدرك تمامًا | I'm fully aware of the risks.
🧐 | strongly disagree | يعارض بشدة | I strongly disagree with the critics.
""",
partners="""
an eye-watering sum | مبلغ باهظ
a rave review | مراجعة حماسية
a scathing review | مراجعة لاذعة
deeply moving | مؤثّر بعمق
bitterly disappointed | خائب الأمل بشدة
widely regarded as | يُعتبر على نطاق واسع
on loan from | معار من
a private collection | مجموعة خاصة
"""
,
grammar=dict(title="Intensifying collocations", ar="-",
en="Strong speakers choose the adverb that naturally goes with an adjective or verb. Learn them as pairs: utterly ridiculous / exhausted (with extreme adjectives), highly unlikely / successful / recommended, deeply moving / offended / committed, bitterly disappointed / cold, vastly overrated / different, painfully slow / shy, widely regarded / used, strongly disagree / believe, fully aware. Avoid very with extreme adjectives: utterly ridiculous, not very ridiculous.",
rows=[("Extreme adjectives", "utterly / absolutely + adj.", "utterly exhausted"), ("Feelings", "deeply / bitterly + adj.", "deeply offended, bitterly disappointed"),
      ("Probability / praise", "highly + adj.", "highly unlikely, highly recommended"), ("Opinion verbs", "strongly / fully + verb", "I strongly believe…")],
practice="""
The film is ___ moving; I cried at the end. | deeply
I was ___ disappointed by the ending. | bitterly
It's ___ unlikely to sell for that price. | highly
He's ___ regarded as the greatest painter of his time. | widely
The idea is ___ ridiculous. (extreme) | utterly / completely / absolutely / totally
I strongly ___ with the critics. | disagree / agree
She will be sorely ___. | missed
I'm fully ___ of the risks. | aware
"""),
say="""
The painting sold for an eye-watering sum at auction. | -
Is art an investment piece or something with intrinsic value? | -
Arabic calligraphy is widely regarded as the highest form of Islamic art. | -
I was bitterly disappointed by the blockbuster exhibition. | -
Some famous artists are vastly overrated. | -
Many museums now face calls for the repatriation of antiquities. | -
""",
dialog="""
A | Did you see the news? A painting sold for 400 million. | -
B | That's utterly ridiculous. Can anything be worth that much? | -
A | It's not about beauty. It's an investment piece. | -
B | Exactly. Art has become a commodity. | -
A | But the exhibition in AlUla was deeply moving. | -
B | True. That's art for everyone, not just collectors. | -
""",
talk=[("What makes a work of art valuable?", "-", "Its value depends on ___."),
      ("Should museums return artefacts to their countries?", "-", "I strongly believe ___."),
      ("Describe an exhibition you visited.", "-", "It was deeply ___ / painfully ___."),
      ("Is street art real art?", "-", "It's widely regarded as ___, but ___.")],
challenge=("Give a 60-second review of a museum, gallery or piece of art. Use at least five intensifying collocations.", "-"),
speaking=dict(
    part1=["Do you like visiting museums?", "Is there any art in your home?",
           "Did you study art at school?", "Do you prefer modern or traditional art?"],
    part2=dict(topic="Describe a work of art or a museum that impressed you.",
               points=["what or where it was", "when you saw it", "what it looked like", "and explain why it impressed you"]),
    part3=["Why do some works of art cost so much?", "Should museums be free?",
           "Should governments spend money on art when there are other needs?"])),
# ─────────────────────────────────────────────── 10
dict(id="climate", icon="🌍", title="Climate and responsibility", ar="المناخ والمسؤولية",
goals=[("I can discuss climate policy and who should pay for climate change.", "-"),
       ("I can explain cause and effect: give rise to, stem from, exacerbate, owing to.", "-"),
       ("I can argue about individual and collective responsibility.", "-")],
words="""
⚖️ | climate justice | العدالة المناخية | Climate justice asks who should pay.
👤 | per capita emissions | الانبعاثات للفرد | Per capita emissions vary widely.
📜 | historical emissions | الانبعاثات التاريخية | Rich countries have higher historical emissions.
💸 | polluter pays | مبدأ "الملوِّث يدفع" | The polluter pays principle is fair.
🏭 | emitter | مُصدِر للانبعاثات | China is the largest emitter.
🐄 | methane | الميثان | Methane traps more heat than CO2.
💰 | fossil fuel subsidy | دعم الوقود الأحفوري | Fossil fuel subsidies encourage waste. A fossil fuel subsidy keeps prices low.
⏬ | phase-out | الإلغاء التدريجي | A phase-out of coal is planned.
🌫️ | carbon capture | احتجاز الكربون | Carbon capture is still expensive.
🏷️ | carbon pricing | تسعير الكربون | Carbon pricing changes behaviour.
💲 | carbon tax | ضريبة الكربون | A carbon tax makes pollution costly.
🔄 | cap and trade | نظام الحدّ الأقصى والتداول | Cap and trade limits total emissions.
📜 | Paris Agreement | اتفاقية باريس | The Paris Agreement aims to limit warming.
🤝 | pledge | تعهّد | Countries made bold pledges. Each pledge must be met.
🌐 | COP summit | قمّة مؤتمر الأطراف | The COP summit ended with an agreement.
💵 | climate finance | التمويل المناخي | Poor countries need climate finance.
💔 | loss and damage | الخسائر والأضرار | A loss and damage fund was created.
🛡️ | emissions cuts | خفض الانبعاثات | Deep emissions cuts are needed.
🔧 | adaptive capacity | القدرة على التكيّف | Poor regions have low adaptive capacity.
🏗️ | climate resilience | الصمود المناخي | Cities must build climate resilience.
🌊 | flash flood | سيل جارف | A flash flood hit Jeddah.
🌪️ | sandstorm | عاصفة رملية | Sandstorms are becoming more frequent. A sandstorm closed the airport.
🌊 | sea-level rise | ارتفاع منسوب البحر | Sea-level rise threatens coastal cities.
🏖️ | coastal erosion | تآكل السواحل | Coastal erosion is speeding up.
🌾 | failed harvest | محصول فاشل | A failed harvest means hunger.
🧳 | climate refugee | لاجئ مناخي | Millions may become climate refugees. A climate refugee has nowhere to go.
🔄 | offsetting | التعويض (الكربوني) | Offsetting is not a real solution.
➖ | net-negative | سالب الانبعاثات | The company aims to be net-negative.
🔗 | decouple | يفصل بين | Can we decouple growth from emissions?
🏗️ | embodied carbon | الكربون المتجسّد | Concrete has high embodied carbon.
🔁 | life cycle | دورة الحياة | Consider the product's whole life cycle.
♻️ | upcycle | يعيد التدوير بقيمة أعلى | She upcycles old furniture. Let's upcycle these jars.
🛒 | consumer choice | خيار المستهلك | Consumer choice alone won't fix it.
👤 | individual responsibility | المسؤولية الفردية | Individual responsibility still matters.
🤝 | collective action | العمل الجماعي | Climate change needs collective action.
🚲 | free rider | المستفيد دون مساهمة | No country wants to be a free rider.
🐑 | tragedy of the commons | مأساة المشاع | The ocean suffers a tragedy of the commons.
😰 | eco-anxiety | القلق البيئي | Many young people feel eco-anxiety.
🌑 | doomism | التشاؤم المناخي المفرط | Doomism stops people from acting.
🔧 | techno-fix | الحلّ التقني | There's no single techno-fix.
🛰️ | geoengineering | الهندسة المناخية | Geoengineering is risky.
☀️ | solar farm | مزرعة طاقة شمسية | A huge solar farm opened in Sudair.
🌬️ | wind farm | مزرعة رياح | The wind farm powers 70,000 homes.
💧 | green hydrogen | الهيدروجين الأخضر | NEOM will produce green hydrogen.
🌳 | Middle East Green Initiative | مبادرة الشرق الأوسط الخضراء | The Middle East Green Initiative plans to plant 50 billion trees.
🌡️ | warming | الاحترار | Warming must stay below 1.5 degrees.
📈 | overshoot | يتجاوز (الحدّ) | We may overshoot the target.
🧭 | pathway | مسار | There's still a pathway to net zero.
⏳ | window of opportunity | فرصة سانحة | The window of opportunity is closing.
🎯 | binding target | هدف مُلزم | The EU set a binding target.
📉 | emissions gap | فجوة الانبعاثات | The emissions gap is still large.
🏭 | heavy industry | الصناعات الثقيلة | Heavy industry is hard to clean up.
✈️ | aviation | الطيران | Aviation emissions are growing.
🚢 | shipping | الشحن البحري | Shipping burns heavy oil.
🌱 | nature-based solutions | الحلول القائمة على الطبيعة | Mangroves are nature-based solutions.
🌍 | Global South | دول الجنوب | The Global South suffers most.
🏦 | development bank | بنك تنمية | A development bank funded the project.
🔥 | give rise to | يؤدّي إلى، يُنشئ | Warming will give rise to new diseases.
🌱 | stem from | ينبع من | Most problems stem from burning fuel.
➡️ | result in | يؤدّي إلى | Drought can result in famine.
💥 | trigger | يُطلق، يُحدث | Heat can trigger wildfires.
🔄 | bring about | يُحدث | Technology can bring about change.
📈 | exacerbate | يفاقم | Heat will exacerbate water shortages.
🩹 | temper | يلطّف | Trees temper the heat.
🛡️ | curb | يكبح | We must curb emissions.
🧾 | owing to | بسبب | Owing to the drought, crops failed.
📌 | on account of | بسبب، نظرًا لـ | The flight was cancelled on account of the sandstorm.
➡️ | accordingly | وبناءً على ذلك | Temperatures rose; accordingly, demand for power grew.
🌊 | domino effect | تأثير الدومينو | Drought has a domino effect on food prices.
💧 | ripple effect | أثر مُتموِّج | The decision had a ripple effect.
🔁 | downward spiral | دوّامة هابطة | Heat and air conditioning create a downward spiral.
✅ | virtuous circle | حلقة إيجابية | Cheaper solar creates a virtuous circle.
🏁 | as a consequence | ونتيجة لذلك | As a consequence, many farmers left.
🔗 | causal chain | سلسلة سببية | The causal chain is complex.
🧱 | underlying cause | السبب الكامن | The underlying cause is overconsumption.
⚡ | catalyst | محفّز | The crisis was a catalyst for change.
🎯 | contributing factor | عامل مساهم | Deforestation is a contributing factor.
""",
partners="""
climate justice | العدالة المناخية
collective action | العمل الجماعي
a binding target | هدف مُلزم
the window of opportunity | الفرصة السانحة
a knock-on effect | أثر غير مباشر متتابع
a vicious circle | حلقة مفرغة
the underlying cause | السبب الكامن
a catalyst for change | محفّز للتغيير
"""
,
grammar=dict(title="Cause and effect", ar="-",
en="Vary the language of cause and effect. Cause → effect: give rise to, result in, lead to, trigger, bring about + noun (Warming gives rise to new diseases). Effect ← cause: stem from, result from, be caused by, be attributable to (Most problems stem from burning fuel). Prepositions: owing to, on account of, due to + noun (Owing to the drought, crops failed). Linkers: consequently, as a consequence, therefore. Making it worse or better: exacerbate, alleviate, mitigate.",
rows=[("Cause → effect", "give rise to / result in + noun", "Drought can result in famine."), ("Effect ← cause", "stem from / result from + noun", "The floods stemmed from heavy rain."),
      ("Preposition", "owing to / on account of + noun", "Owing to the heat, work stopped."), ("Worse / better", "exacerbate / alleviate", "Trees alleviate heat.")],
practice="""
Most of the damage stems ___ burning fossil fuels. | from
Drought can result ___ famine. | in
___ to the sandstorm, the flight was cancelled. | Owing / Due
Warming will give ___ to new diseases. | rise
Heat will ___ water shortages. (make worse) | exacerbate
The floods resulted ___ hundreds of homes being lost. | in
The protest was triggered ___ a rise in fuel prices. | by
On ___ of the heat, work stopped at noon. | account
"""),
say="""
Most climate problems stem from burning fossil fuels. | -
Drought has a knock-on effect on food prices around the world. | -
Climate justice asks who should pay for loss and damage. | -
Individual responsibility matters, but climate change needs collective action. | -
Owing to rising temperatures, sandstorms are becoming more frequent. | -
The window of opportunity to limit warming is closing. | -
""",
dialog="""
A | Should individuals feel guilty about flying? | -
B | Partly. But most emissions stem from heavy industry and power. | -
A | So it's governments' responsibility? | -
B | Mainly. Without collective action, everyone becomes a free rider. | -
A | And poor countries? | -
B | They emit least but suffer most. That's why climate finance matters. | -
""",
talk=[("What are the causes of climate change in your region?", "-", "Most of it stems from ___."),
      ("Who should pay for climate change?", "-", "The polluter pays principle suggests ___."),
      ("Describe a knock-on effect of hotter summers.", "-", "Hotter summers result in ___, which ___."),
      ("Can individuals make a difference?", "-", "Consumer choice matters, but ___.")],
challenge=("Explain the causes and effects of one climate problem in 60 seconds. Use at least five cause-and-effect expressions.", "-"),
speaking=dict(
    part1=["Has the weather changed where you live?", "Do you try to save energy at home?",
           "Do you prefer hot or cold weather?", "How do you usually travel?"],
    part2=dict(topic="Describe an environmental problem in your area.",
               points=["what the problem is", "what causes it", "how it affects people", "and explain what could be done about it"]),
    part3=["Should rich countries pay more to fight climate change?", "Is it too late to stop climate change?",
           "Should flying be more expensive?"])),

# ─────────────────────────────────────────────── 11
dict(id="media", icon="📰", title="Media and truth", ar="الإعلام والحقيقة",
goals=[("I can discuss journalism, misinformation and media literacy.", "-"),
       ("I can talk about facts and doubts with noun clauses: the fact that, whether, what.", "-"),
       ("I can evaluate sources and claims critically.", "-")],
words="""
🎭 | disinformation | التضليل المتعمَّد | Disinformation is spread on purpose.
✅ | check the facts | يتحقّق من الحقائق | Always check the facts before sharing.
🔍 | fact-checker | مدقّق حقائق | A fact-checker found three errors.
🧾 | verification | التحقّق | Verification takes time.
🕶️ | unnamed source | مصدر لم يُذكر اسمه | The story relied on an unnamed source.
🤐 | off the record | غير قابل للنشر | He spoke off the record.
🎙️ | on the record | للنشر رسميًا | Will you say that on the record?
🗞️ | scoop | سبق صحفي | The paper got a big scoop.
⭐ | exclusive | حصري | It's an exclusive interview.
🫧 | algorithmic feed | الموجز الخوارزمي | An algorithmic feed shows you what you like.
🧠 | motivated reasoning | الاستدلال المدفوع بالرغبة | Motivated reasoning makes us believe what we like.
↔️ | polarisation | الاستقطاب | Social media increases polarisation.
🚩 | partisan | حزبي، متحيّز | The coverage was partisan.
⚖️ | impartiality | الحياد | Journalists aim for impartiality.
🟰 | balanced coverage | تغطية متوازنة | We need balanced coverage.
📝 | leader column | المقال الافتتاحي | The leader column criticised the plan.
🗣️ | op-ed | مقال رأي | She wrote an op-ed about schools.
🕵️ | investigative reporter | صحفي استقصائي | An investigative reporter exposed the fraud.
🗽 | press freedom | حرية الصحافة | Press freedom is under threat.
🛡️ | editorial independence | الاستقلالية التحريرية | The channel guarantees editorial independence.
😱 | sensationalism | الإثارة الإعلامية | Sensationalism sells newspapers.
📰 | gutter press | الصحافة الصفراء | The gutter press invented the story.
📰 | quality press | الصحافة الرصينة | The quality press is more serious.
📡 | public broadcaster | هيئة البثّ العامة | The public broadcaster is trusted.
🏢 | legacy media | الإعلام التقليدي | Young people distrust legacy media.
📱 | citizen journalism | صحافة المواطن | Citizen journalism filmed the protest.
👥 | user-generated content | المحتوى الذي ينشئه المستخدمون | Platforms rely on user-generated content.
📈 | hashtag campaign | حملة وسم | The hashtag campaign spread fast.
📢 | amplify | يضخّم | Algorithms amplify outrage.
❌ | myth-busting | تفنيد الخرافات | The programme does myth-busting.
🔙 | retraction | سحب (خبر أو بحث) | The paper published a retraction.
✏️ | correction | تصحيح | The newspaper printed a correction.
⚖️ | gagging order | أمر بحظر النشر | The court issued a gagging order.
🗣️ | defamation | التشهير | Defamation can destroy a career.
🗯️ | slander | القذف (الشفهي) | That's slander!
🎯 | smear campaign | حملة تشويه | It was a smear campaign.
🌗 | half-truth | نصف حقيقة | The advert was full of half-truths. Every half-truth misleads.
🌫️ | post-truth | ما بعد الحقيقة | We live in a post-truth era.
🛸 | cover-up | تستّر | Many believe it was a cover-up.
🤪 | conspiracy theorist | مؤمن بنظرية المؤامرة | My uncle is a conspiracy theorist.
🐑 | gullible | سهل الخداع | Don't be so gullible.
🙏 | credulous | سريع التصديق | Credulous readers believed it.
📚 | news literacy | الوعي الإخباري | Schools should teach news literacy.
🧂 | a pinch of salt | بتحفّظ | Take online reviews with a pinch of salt.
📊 | misleading statistics | إحصاءات مضلِّلة | The article used misleading statistics.
🍒 | cherry-pick | ينتقي ما يناسبه | Don't cherry-pick the data.
🧩 | selectively edited | محرَّر بانتقائية | The video was selectively edited.
🎭 | doctored | مُعدَّل، مزوَّر | The photo was doctored.
🖼️ | reverse image search | البحث العكسي عن الصور | Use a reverse image search.
🔗 | first-hand account | رواية مباشرة | Look for a first-hand account.
🔗 | hearsay | كلام منقول | Hearsay is not evidence.
🏛️ | reputable | ذو سمعة جيدة | Use reputable sources.
🧐 | dubious | مشكوك فيه | The claim is dubious.
⚖️ | cross-check | يتحقّق عبر مصادر متعدّدة | Cross-check the story with two sources.
📜 | media statement | بيان إعلامي | The ministry issued a media statement.
🎤 | spin doctor | خبير تحوير إعلامي | A spin doctor wrote the speech.
🎙️ | press officer | مسؤول إعلامي | A press officer denied the report.
🙅 | decline to comment | يرفض التعليق | Officials often decline to comment.
⏱️ | news cycle | دورة الأخبار | The 24-hour news cycle never stops.
📣 | outrage | غضب عارم | The post caused outrage.
🧲 | click-through rate | نسبة النقر | Outrage raises the click-through rate.
💰 | ad revenue | عائدات الإعلانات | Newspapers lost ad revenue.
🔓 | free-to-read | مجاني للقراءة | The article is free-to-read.
📬 | digital subscription | اشتراك رقمي | A digital subscription costs very little.
🌐 | news aggregator | مُجمِّع أخبار | I read the news on an aggregator. A news aggregator collects stories.
🎯 | niche audience | جمهور متخصص | The podcast has a niche audience.
🧠 | critical consumer | مستهلك ناقد | Be a critical consumer of news.
🗳️ | swing | يغيّر (الرأي)، يرجّح | Fake stories can swing an election.
🏷️ | warning label | علامة تحذيرية | Platforms add a warning label to false posts.
🛑 | content moderation | الإشراف على المحتوى | Content moderation is difficult.
🤖 | bot | حساب آلي | Many accounts were bots. A bot posted thousands of times.
🧪 | astroturfing | الحملات الشعبية المزيّفة | Astroturfing creates fake public support.
📌 | the fact that | حقيقة أن | The fact that it's popular proves nothing.
❓ | whether or not | سواء أكان ذلك أم لا | Whether or not it's true, people share it.
🌫️ | it remains unclear whether | لا يزال غير واضح ما إذا | It remains unclear whether the photo is real.
⚖️ | regardless of whether | بغضّ النظر عمّا إذا | Share facts regardless of whether they are popular.
🤷 | there is no telling | لا يمكن معرفة | There is no telling who started it.
🎯 | it is no coincidence that | ليس من قبيل المصادفة أن | It is no coincidence that the story spread before the vote.
""",
partners="""
take it with a pinch of salt | يأخذه بتحفّظ
taken out of context | أُخذ خارج سياقه
cherry-pick the data | ينتقي البيانات
a reputable source | مصدر موثوق
a smear campaign | حملة تشويه
press freedom | حرية الصحافة
the news cycle | دورة الأخبار
media literacy | التربية الإعلامية
"""
,
grammar=dict(title="Noun clauses: the fact that, whether, what", ar="-",
en="A noun clause does the job of a noun in the sentence. The fact that + clause: The fact that it went viral doesn't make it true. Whether (or not) + clause for doubt: It remains unclear whether the photo is real. What + clause for a thing: What the article claims is misleading. After know, ask, check and wonder, a question word is followed by statement word order: Nobody knows who took the photo. I wonder whether it is true (not whether is it true).",
rows=[("A fact", "the fact that + clause", "The fact that it's popular proves nothing."), ("Doubt", "whether (or not) + clause", "I can't tell whether it's real."),
      ("A thing", "what + clause + verb", "What he said was taken out of context."), ("Hidden question", "know / check + who / where + statement order", "Check who wrote it.")],
practice="""
The ___ that a story goes viral doesn't make it true. | fact
It remains unclear ___ the photo is genuine. | whether
___ the article claims is simply false. | What
Always check ___ wrote the story. (which person) | who
I wonder whether the quote ___ real. (be) | is
Nobody knows ___ the rumour started. (which place) | where
___ or not it is true, it went viral. | Whether
The ___ that he resigned surprised everyone. | fact
"""),
say="""
The fact that a story goes viral doesn't make it true. | -
It remains unclear whether the video was edited. | -
Always check the facts before you share a story. | -
Take anything you read online with a pinch of salt. | -
What the article claims was taken out of context. | -
Nobody knows who started the rumour. | -
""",
dialog="""
A | Did you see that video of the shark in the street? | -
B | It was doctored. A fact-checker exposed it. | -
A | Really? Everyone was sharing it. | -
B | That's the problem. The fact that a video is shocking makes people share it. | -
A | How did they know it was fake? | -
B | They checked where the photo first appeared. It was an old picture from a film. | -
""",
talk=[("Where do you get your news?", "-", "What I usually read is ___."),
      ("Why do people believe conspiracy theories?", "-", "The fact that ___ makes people ___."),
      ("How can you check if a story is true?", "-", "Check who ___ and whether ___."),
      ("Should social media remove false posts?", "-", "It depends on whether ___.")],
challenge=("Talk for 60 seconds about misinformation: why it spreads and how to check a story. Use the fact that, whether and a what-clause.", "-"),
speaking=dict(
    part1=["How do you usually get the news?", "Do you trust what you read online?",
           "Have you ever shared something that wasn't true?", "Do you watch the news on TV?"],
    part2=dict(topic="Describe a piece of news that surprised you.",
               points=["what the news was", "where you saw or heard it", "how people reacted", "and explain why it surprised you"]),
    part3=["Why does fake news spread so quickly?", "Should media literacy be taught in schools?",
           "Will traditional newspapers disappear?"])),

# ─────────────────────────────────────────────── 12
dict(id="exam", icon="🏆", title="Exam mastery", ar="إتقان الاختبار",
goals=[("I understand how IELTS is marked and what each band needs.", "-"),
       ("I can paraphrase with synonyms, word forms and changed structures.", "-"),
       ("I can describe a graph's trends aloud, with the language Task 1 reports use.", "-")],
words="""
🎯 | overall band | الدرجة الكلية | Her overall band was 7.5.
📋 | band descriptor | وصف مستويات الحزم | Each band descriptor lists the criteria.
🗣️ | fluency and coherence | الطلاقة والترابط | Fluency and coherence is a quarter of the speaking mark.
📚 | lexical resource | الحصيلة اللغوية | Lexical resource means range of vocabulary.
🧩 | grammatical range | التنوّع النحوي | Show your grammatical range.
🎯 | task response | الاستجابة للمهمة | Task response checks that you answered the question.
📊 | task achievement | إنجاز المهمة | Task achievement is marked in Task 1.
🃏 | cue card | بطاقة الموضوع | You get a cue card in Part 2.
🔁 | follow-up question | سؤال متابعة | The examiner asked a follow-up question.
💬 | idiomatic | اصطلاحي | Use idiomatic language naturally.
🌟 | less common vocabulary | المفردات غير الشائعة | Band 7 needs less common vocabulary.
😶 | hesitation | التردّد | Too much hesitation lowers your score.
🧱 | filler | كلمة حشو | "Well" is a natural filler.
✏️ | self-correction | التصحيح الذاتي | Self-correction is fine.
🧭 | discourse marker | أداة ربط الخطاب | "However" is a discourse marker.
🪧 | signposting | الإشارات التنظيمية | Signposting helps the listener follow.
⏩ | skim-read | يقرأ قراءة سريعة | Skim-read the text first.
🔎 | locate information | يحدّد موقع المعلومة | Locate information quickly.
💡 | gist | الفكرة العامة | Read for gist first.
🪤 | distractor | خيار مضلِّل | That answer is a distractor.
🗝️ | keyword | كلمة مفتاحية | Underline every keyword.
❓ | not given | غير مذكور | If the text doesn't say, choose "not given".
🏷️ | matching headings | مطابقة العناوين | Matching headings is a hard task.
🕳️ | gap-fill | ملء الفراغات | Check the word limit in a gap-fill.
🔢 | word limit | الحدّ الأقصى للكلمات | Respect the word limit: no more than two words.
🔤 | spelling counts | الإملاء محسوب | Remember: spelling counts.
📄 | answer sheet | ورقة الإجابة | Transfer your answers to the answer sheet.
⏰ | pace yourself | يوزّع وقته بحكمة | Pace yourself in the reading test.
🗓️ | plan your answer | خطّط لإجابتك | Plan your answer for five minutes.
📉 | underlength | أقلّ من الطول المطلوب | An underlength essay loses marks.
🚫 | off-topic | خارج الموضوع | Off-topic answers score low.
🤖 | memorised answer | إجابة محفوظة | Examiners spot a memorised answer.
🧑‍🏫 | examiner | الممتحِن | The examiner was friendly.
👀 | invigilator | المراقب | Raise your hand to call the invigilator.
🏢 | test centre | مركز الاختبار | Arrive at the test centre early.
💻 | computer-delivered | محوسب | I took the computer-delivered test.
📬 | results day | يوم النتائج | Results day is in two weeks.
🔁 | remark | إعادة تصحيح | You can request a remark.
🎓 | academic module | الوحدة الأكاديمية | Universities require the academic module.
🧳 | general training | التدريب العام | Migration needs general training.
📈 | line graph | رسم بياني خطّي | The line graph shows sales.
📊 | bar chart | رسم بالأعمدة | The bar chart compares five countries.
🥧 | pie chart | رسم دائري | The pie chart shows energy sources.
⚙️ | process diagram | مخطّط عملية | The process diagram shows how glass is recycled.
🗺️ | map comparison | مقارنة خرائط | Map comparison shows how a town changed.
📉 | fluctuate | يتذبذب | Prices tend to fluctuate.
⬇️ | plummet | يهوي بشدّة | Sales may plummet.
⬆️ | soar | يرتفع بشدّة | Prices could soar.
⛰️ | peak at | يبلغ ذروته عند | It peaked at 40%. Sales will peak at 2 million.
🧾 | account for | يشكّل (نسبة) | Oil and gas account for half of exports.
🍰 | a fraction of | جزء ضئيل من | Solar is a fraction of the total.
🔝 | the vast majority | الغالبية العظمى | The vast majority prefer trains.
🔻 | a minority | أقلية | Only a minority agreed.
📏 | roughly | تقريبًا | Roughly a third used buses.
🎯 | just over | أكثر بقليل من | Just over half voted yes.
🎯 | just under | أقلّ بقليل من | Just under 20% walked.
➗ | percentage point | نقطة مئوية | It rose by one percentage point.
📊 | respectively | على التوالي | They scored 60 and 70 respectively.
↔️ | as opposed to | على عكس | Trains, as opposed to buses, were full.
🌐 | the overview | الفقرة العامة | Start Task 1 with the overview.
🔄 | steady | ثابت، مطّرد | There was a steady rise.
📈 | sharp | حادّ | There was a sharp fall.
🐢 | gradual | تدريجي | A gradual increase followed.
➡️ | level out | يستقرّ | Prices levelled out. Sales will level out soon.
🔁 | that is to say | أي، بمعنى | That is to say, it doubled.
🔂 | to put it another way | بصياغة أخرى | To put it another way, we failed.
🔤 | word form | صيغة الكلمة | Change the word form: decide → decision.
🔄 | synonym | مرادف | Use a synonym instead of repeating.
🧠 | word partnership | شراكة لفظية | "Make a decision" is a word partnership.
🗣️ | connected speech | الكلام المتّصل | Connected speech sounds natural.
🎵 | word stress | نبر الكلمة | Word stress changes meaning: REcord, reCORD.
🔊 | chunking | التقطيع الصوتي | Chunking makes speech clearer.
🙂 | that's an interesting question | هذا سؤال مثير للاهتمام | That's an interesting question; let me think.
🤔 | I've never really thought about it | لم أفكّر في ذلك حقًا | I've never really thought about it, but…
🧾 | all things considered | بأخذ كل شيء في الاعتبار | All things considered, both views have merit.
🧘 | pre-exam jitters | رهبة ما قبل الاختبار | Breathe slowly to calm pre-exam jitters.
🏆 | target band | الدرجة المستهدفة | My target band is 7.5.
""",
partners="""
a band score of 7 | درجة 7
read for gist | يقرأ للفكرة العامة
scan for details | يبحث عن التفاصيل
respect the word limit | يلتزم بحدّ الكلمات
a sharp rise | ارتفاع حادّ
a steady decline | انخفاض مطّرد
account for half | يشكّل النصف
calm pre-exam jitters | يهدّئ رهبة الاختبار
"""
,
grammar=dict(title="Paraphrasing techniques", ar="-",
en="IELTS rewards you for saying the same idea in your own words, in the Writing introduction and in Speaking. Use a synonym: rise → increase, important → crucial. Change the word form: Prices rose sharply → There was a sharp rise in prices. Change the structure: active ↔ passive, or a clause ↔ a noun phrase: Many people believe that… → It is widely believed that… Change the order of ideas. A useful habit (a tip, not an exam rule): avoid copying long phrases from the question.",
rows=[("Synonym", "rise → increase", "Sales increased."), ("Word form", "verb + adverb → adjective + noun", "rose sharply → a sharp rise"),
      ("Structure", "active → passive", "People believe… → It is believed…"), ("Order", "cause and effect reversed", "Rain caused floods → Floods were caused by rain.")],
practice="""
Prices rose sharply. → There was a ___ rise in prices. | sharp
Many people believe that… → It is widely ___ that… | believed
Sales fell slightly. → There was a ___ fall in sales. | slight
The number of tourists doubled. → The number of tourists ___ by 100%. | increased / rose / grew
Oil makes up half of exports. → Oil ___ for half of exports. | accounts
The price fell dramatically. → There was a ___ fall in the price. | dramatic
Most people prefer trains. → The ___ majority prefer trains. | vast
It is believed that… → People ___ that… | believe
"""),
say="""
The line graph shows that sales rose sharply and then levelled out. | -
Overall, the vast majority of people preferred public transport. | -
Oil accounts for roughly half of all exports. | -
That's an interesting question. I've never really thought about it, but… | -
Read for gist first, then scan for details. | -
To sum up, both views have merit, but I lean towards the first. | -
""",
dialog="""
A | My exam is next month. What's your best advice? | -
B | Learn the band descriptors. Then you know what the examiner wants. | -
A | What about Writing Task 1? | -
B | Give an overview first. Say what the main trend is overall. | -
A | And Speaking? | -
B | Don't use memorised answers. Paraphrase the question, give a reason and an example. | -
""",
talk=[("Paraphrase: Some people think university should be free.", "-", "It is argued by some that ___."),
      ("Describe a trend you know about.", "-", "There has been a sharp / steady ___."),
      ("How do you prepare for exams?", "-", "What works for me is ___."),
      ("What is your target band and why?", "-", "My target band is ___ because ___.")],
challenge=("Describe a graph or chart from your imagination in 60 seconds: overview first, then the main trends, with exact numbers and at least two paraphrases.", "-"),
speaking=dict(
    part1=["Why are you learning English?", "What do you find hardest about English?",
           "How do you feel before exams?", "How will you use English in the future?"],
    part2=dict(topic="Describe a test or exam you did well in.",
               points=["what the test was", "how you prepared for it", "how you felt during it", "and explain why you did well"]),
    part3=["Are exams the best way to measure ability?", "Should English be compulsory in schools?",
           "Will English always be the world's main language?"])),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | aquifer | charismatic, tactful, candid | personal qualities
1 | posterity | autocratic, top-down, chain of command | strict leadership
1 | consent form | accelerate, decelerate, level off | ways a trend changes
1 | roadmap | deceptive, opaque, discriminatory | problems with a technology
2 | bail | simile, allegory, parable | literary devices
2 | novella | prosecutor, defendant, plaintiff | people in a court case
2 | naturalisation | riveting, poignant, haunting | describing a powerful story
2 | epic | emigrant, asylum seeker, displaced person | people who leave their home
3 | valedictorian | serenity, tranquillity, inner peace | calm
3 | cramming | auction house, collector, valuation | the art market
3 | solace | entrance exam, aptitude test, standardised testing | tests
3 | virtue | utterly, deeply, bitterly | strong adverbs
4 | methane | line graph, bar chart, pie chart | charts
4 | hearsay | plummet, soar, fluctuate | how numbers change
4 | carbon tax | gutter press, quality press, public broadcaster | news providers
4 | gist | flash flood, sandstorm, sea-level rise | climate hazards
"""
