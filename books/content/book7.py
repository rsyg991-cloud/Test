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
    "promise": "Twelve units at C1: about 1,000 new words to reach 6,000+, precise grammar for complex ideas, and IELTS speaking at Band 7–8 in every unit.",
    "promise_ar": "اثنتا عشرة وحدة بمستوى C1: نحو 1,000 كلمة جديدة لتتجاوز 6,000 كلمة، وقواعد دقيقة للأفكار المركّبة، ومحادثة آيلتس بمستوى 7 إلى 8 في كل وحدة.",
    "outcomes": [
        ("⚖️", "Argue, concede and persuade on complex issues", "تحاجّ وتتنازل وتُقنع في القضايا المركّبة"),
        ("📖", "Understand long texts, talks and debates at C1", "تفهم النصوص والمحاضرات والمناظرات الطويلة بمستوى C1"),
        ("🏆", "Perform with confidence in the IELTS exam", "تؤدّي اختبار الآيلتس بثقة"),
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
Prices are ___ to rise; there's no doubt. | bound
The population is ___ to double by 2050. | set
In all ___, the city will keep growing. | likelihood
Robots may ___ replace taxi drivers. | well
There's ___ chance that oil will last forever; it's very unlikely. | little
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
I was ___ to leave when the phone rang. | about
___ the time we arrived, the film had started. | By
He was on the ___ of giving up. | point
Little ___ she know that he was watching. | did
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
       ("I can report what people said with precise reporting verbs: accuse, deny, urge, insist.", "-"),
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
🗣️ | accuse someone of | يتّهم شخصًا بـ | Never accuse someone of lying without proof.
🙅 | plead not guilty | يدفع ببراءته | He will plead not guilty.
🙋 | admit to | يعترف بـ | Did she admit to taking the files?
📣 | implore | يناشد، يتوسّل | I implore you to be lenient.
✋ | insist on | يُصرّ على | He continues to insist on his innocence.
🗣️ | allegation | ادّعاء، اتّهام | He denied the allegation.
❓ | alleged | مزعوم | The alleged crime took place at night.
⚠️ | warn against | يحذّر من | Doctors warn against eating too much salt.
🙏 | apologise for | يعتذر عن | He must apologise for his behaviour.
🧾 | blame someone for | يلوم شخصًا على | Don't blame someone for an accident they didn't cause.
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
grammar=dict(title="Reporting verbs and their patterns", ar="-",
en="Reporting verbs say more than say and tell, but each has its own pattern. Verb + -ing: deny, admit (to), suggest (He denied stealing the car). Verb + preposition + -ing: accuse someone of, blame someone for, insist on, apologise for (She accused him of lying). Verb + object + to-infinitive: urge, warn, advise, persuade (They urged the court to act). Verb + that: allege, claim, argue (Police allege that he stole it).",
rows=[("Verb + -ing", "deny / admit (to) + -ing", "He admitted to taking it."), ("Verb + prep. + -ing", "accuse sb of / blame sb for", "They blamed him for losing."),
      ("Verb + object + to", "urge / warn / advise sb to", "She urged him to confess."), ("Verb + that", "allege / claim that…", "He claims that he was at home.")],
practice="""
He denied ___ (steal) the money. | stealing
She accused him ___ lying in court. | of
The lawyer urged the judge ___ be lenient. | to
They blamed the driver ___ the accident. | for
He insisted ___ seeing a lawyer. | on
"""),
say="""
Everyone has the right to a fair trial and the presumption of innocence. | -
The defendant denied stealing the money, but CCTV footage proved otherwise. | -
Guilt must be proved beyond reasonable doubt. | -
Critics argue that prison is not an effective deterrent. | -
Restorative justice can reduce reoffending. | -
The judge urged both sides to settle out of court. | -
""",
dialog="""
A | Did you follow the fraud trial? | -
B | Yes. The manager was accused of embezzlement. | -
A | What did he say? | -
B | He denied taking the money, but his accomplice admitted to everything. | -
A | So what was the verdict? | -
B | Guilty. His lawyer urged the judge to be lenient, but he got a custodial sentence. | -
""",
talk=[("What is the purpose of prison?", "-", "Some argue it's a deterrent; others ___."),
      ("Report a famous trial or case.", "-", "He was accused of ___. He denied ___."),
      ("Should young offenders go to prison?", "-", "I'd urge judges to ___."),
      ("Is the punishment always proportionate?", "-", "Sometimes it's too harsh, for example ___.")],
challenge=("Report a short news story about a court case in 60 seconds. Use at least five different reporting verbs with the correct patterns.", "-"),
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
       ("I can link ideas with advanced relative clauses: whereby, in which, none of whom.", "-"),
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
🔗 | whereby | حيث، بموجبه | It's a system whereby workers need a sponsor.
📍 | to whom | الذي إليه | She's the teacher to whom I owe everything.
👥 | none of whom | لا أحد منهم | I met ten migrants, none of whom wanted to go back.
🧾 | all of which | وكلّها | They faced many problems, all of which they solved.
👤 | most of whom | معظمهم | The workers, most of whom are young, live nearby.
❓ | by which | الذي بواسطته | Naturalisation is the process by which migrants become citizens.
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
grammar=dict(title="Advanced relative clauses", ar="-",
en="Formal English links ideas inside one sentence with relative clauses. Put the preposition before which or whom: the city in which I grew up; the people with whom I work. Use whereby for a system or method: a scheme whereby workers can change jobs. Use quantity + of whom / of which: ten migrants, none of whom wanted to return; many problems, all of which were solved. Use whose for possession: a writer whose parents were refugees.",
rows=[("Preposition + which", "in which / to whom", "the town in which I was born"), ("Method", "whereby", "a system whereby anyone can apply"),
      ("Quantity", "none / most / all of whom / which", "students, most of whom are from Asia"), ("Possession", "whose + noun", "a family whose home was destroyed")],
practice="""
It's a city in ___ everyone is from somewhere else. | which
I met ten migrants, none of ___ wanted to go back. | whom
It's a scheme ___ workers can change employer. | whereby
They faced many problems, all of ___ they solved. | which
She's a writer ___ parents were refugees. | whose
"""),
say="""
Riyadh is a city in which people from every continent live and work. | -
I met many migrant workers, most of whom send remittances home. | -
Many second-generation migrants live between two worlds. | -
It took me two years to feel at home and put down roots. | -
A sense of belonging matters more than a passport. | -
The poet, whose family lived in exile, wrote about longing. | -
""",
dialog="""
A | Where do you feel you belong? | -
B | It's complicated. I'm a third culture kid. | -
A | Meaning? | -
B | I grew up in three countries, none of which feel completely like home. | -
A | Do you ever feel like a fish out of water? | -
B | Sometimes. But I have a hybrid identity, which I've learned to embrace. | -
""",
talk=[("Describe a place that means a lot to you.", "-", "It's the place in which ___."),
      ("Should migrants keep their own culture?", "-", "Integration doesn't mean assimilation; ___."),
      ("What makes people feel they belong?", "-", "A sense of belonging comes from ___."),
      ("How has migration changed your country?", "-", "Many workers, most of whom ___.")],
challenge=("Speak for 60 seconds about a place you consider home. Use in which, whose, whereby and a quantity + of whom / which.", "-"),
speaking=dict(
    part1=["Where is your hometown?", "Have you ever lived in another country?",
           "Do you keep in touch with relatives abroad?", "What food reminds you of home?"],
    part2=dict(topic="Describe a place where you feel you belong.",
               points=["where it is", "how often you go there", "what you do there", "and explain why you feel you belong there"]),
    part3=["Why do people leave their home countries?", "What are the benefits of a multicultural society?",
           "Is it possible to belong to two countries?"])),
]
