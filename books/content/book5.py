"""Balbal Book 5 · Development (Stage 5, B1+ → B2). Single source for build_level.py.

Same format as book4.py (arabic="none": only word meanings are printed in Arabic; goals, say,
dialog, talk and challenge carry "-", and each grammar box has an English note in `en`).

Topics follow the platform's Stage 5 General English units (content/general/stage5.ts): work in
progress, media and trust, cities and change, how we learn, food for thought, tourism, advertising
and consumers, sleep and health, fairness and rules, innovation and design, plus global issues and
the mind. Grammar moves from B1+ to B2: future continuous and perfect, reporting verbs and the
passive of reporting, be / get used to, verbs that change meaning with -ing or to, quantifiers,
past modals of deduction, mixed conditionals, wish and would rather, past obligation, advanced
relative clauses, cleft sentences and linking for IELTS.
"""

BOOK = {
    "n": 5, "level": "B2", "stage": "Stage 5 · B1+ → B2", "title": "Development",
    "title_ar": "التطوّر", "arabic": "none", "prev_words": 3278,
    "audio_path": "/books/b5",  # audio page on the site; QR codes open <site>/books/b5#<unit>.<n>
    "cover_pics": ["💼", "📰", "🏙️", "🧠", "🥗", "🧳", "📣", "😴", "⚖️", "💡", "🌍", "🧩"],
    "promise": "Twelve units for a confident B2: about 1,100 new words, the grammar of fluent speakers, and IELTS speaking practice in every unit.",
    "promise_ar": "اثنتا عشرة وحدة لمستوى B2 بثقة: نحو 1,100 كلمة جديدة، وقواعد المتحدثين بطلاقة، ومحادثة آيلتس في كل وحدة.",
    # The IELTS speaking page (templates/level.html): what it asks grows from book to book.
    "ielts": {
        "part1": "Answer naturally in 2–4 sentences, with a detail or an example.",
        "part2": "One minute to prepare. Then speak for the full two minutes.",
        "part3": "Give a balanced view: one side, the other side, then your opinion.",
        "checks": [("Fluency and Coherence", "I had no long pauses and signposted my ideas: on the other hand, as a result."),
                   ("Lexical Resource", "I used less common words from this unit and two word partners."),
                   ("Grammatical Range and Accuracy", "I mixed simple and complex sentences, with few mistakes."),
                   ("Pronunciation", "My intonation showed what was important.")],
        "part2_marks": ["2 full minutes", "all four points", "a clear ending", "no long pauses"],
    },
    # The 60-second challenge's self-check grows with the level (templates/level.html).
    "challenge_checks": ["8+ new words", "3 word partners", "complex sentences", "a clear ending"],
    "outcomes": [
        ("🗣️", "Discuss work, media, cities and society", "تناقش العمل والإعلام والمدن والمجتمع"),
        ("🔍", "Speculate about the past and the future", "تتوقّع ما حدث وتتخيّل ما سيحدث"),
        ("🎯", "Give organised answers in IELTS Speaking", "تعطي إجابات منظّمة في محادثة الآيلتس"),
    ],
}

UNITS = [
# ─────────────────────────────────────────────── 1
dict(id="work", icon="💼", title="Work in progress", ar="العمل والتطوّر المهني",
goals=[("I can talk about careers, workplaces and professional development.", "-"),
       ("I can describe future situations with the future continuous and future perfect.", "-"),
       ("I can discuss changes in the world of work.", "-")],
words="""
💼 | workforce | القوى العاملة | Women are a growing part of the workforce.
🏢 | workplace culture | ثقافة مكان العمل | The workplace culture is very friendly.
🧑‍💼 | line manager | المدير المباشر | Talk to your line manager first.
👥 | colleague relations | العلاقات بين الزملاء | Good colleague relations make work easier.
🤝 | collaborate | يتعاون | We collaborate with teams in Dubai.
🧑‍🤝‍🧑 | collaboration | تعاون | The project was a great collaboration.
📊 | productivity | الإنتاجية | Productivity rose after the training.
⚡ | productive | منتج | I'm more productive in the morning.
⏱️ | efficiency | الكفاءة | We need to improve efficiency.
🎯 | KPI | مؤشر أداء رئيسي | Every team has a KPI.
📈 | performance review | تقييم الأداء | My performance review is next week.
📝 | feedback | تغذية راجعة، ملاحظات | My manager gave me useful feedback.
🧠 | constructive criticism | النقد البنّاء | I welcome constructive criticism.
🌱 | professional development | التطوير المهني | The company pays for professional development.
🎓 | upskill | يطوّر مهاراته | Workers need to upskill regularly.
🔄 | reskill | يتعلّم مهارات جديدة لعمل مختلف | Many drivers will have to reskill.
📜 | certification | شهادة مهنية | She has a project management certification.
🏅 | credentials | مؤهلات، أوراق اعتماد | Check his credentials.
🧭 | career path | المسار المهني | Choose your career path carefully.
🪜 | promotion prospects | فرص الترقية | The promotion prospects are good.
🧑‍💼 | executive | مسؤول تنفيذي | He's a senior executive.
👔 | board of directors | مجلس الإدارة | The board of directors approved the plan.
🏢 | headquarters | المقر الرئيسي | The headquarters are in Riyadh.
🌍 | branch | فرع | The bank opened a new branch.
🏭 | subsidiary | شركة تابعة | It's a subsidiary of a big group.
🤝 | merger | اندماج | The merger created a huge company.
📉 | downsizing | تقليص الموظفين | Downsizing led to 200 job losses.
🔁 | restructure | يعيد الهيكلة | They plan to restructure the company.
📦 | outsource | يُسند لجهة خارجية | They outsource customer service.
🧾 | payroll | كشف الرواتب | Payroll is handled by HR.
🧑‍💼 | human resources | الموارد البشرية | Speak to human resources about leave.
📋 | policy | سياسة | The company has a strict policy on phones.
⚖️ | equal pay | المساواة في الأجر | Equal pay is a legal right.
🧑‍🦽 | inclusive | شامل، يراعي الجميع | We want an inclusive workplace.
🌈 | diversity | التنوّع | Diversity makes teams stronger.
🏠 | remote working | العمل عن بُعد | Remote working is here to stay.
🧑‍💻 | digital nomad | رحّال رقمي (يعمل أثناء التنقّل) | He's a digital nomad who works from Bali.
🗓️ | four-day week | أسبوع عمل من أربعة أيام | Some companies are trying a four-day week.
⏰ | flexitime | دوام مرن | Flexitime lets me start at ten.
🧘 | wellbeing programme | برنامج رفاهية الموظفين | Our wellbeing programme includes gym membership.
😩 | workload | عبء العمل | My workload is too heavy.
🔥 | burned out | منهك تمامًا | Many nurses feel burned out.
⏳ | overtime pay | أجر العمل الإضافي | Overtime pay is 50% higher.
💸 | pay rise | زيادة الراتب | I asked for a pay rise.
🧮 | commission | عمولة | Salespeople earn commission.
🎁 | perk | ميزة إضافية | Free lunch is a nice perk.
🏖️ | sabbatical | إجازة طويلة للتفرّغ | She took a sabbatical to write a book.
👶 | maternity leave | إجازة الأمومة | She's on maternity leave.
👨‍🍼 | paternity leave | إجازة الأبوة | He took two weeks of paternity leave.
🧑‍🦳 | retirement | التقاعد | He's looking forward to retirement.
💰 | pension | معاش تقاعدي | Do you pay into a pension?
🧑‍⚖️ | employment law | قانون العمل | Employment law protects workers.
📃 | fixed-term contract | عقد محدد المدة | I'm on a fixed-term contract.
🔐 | permanent | دائم | She got a permanent job.
🕐 | temporary | مؤقّت | It's a temporary position.
🧑‍🔧 | skilled worker | عامل ماهر | We need more skilled workers. A skilled worker earns more.
🧑‍🏭 | manual labour | العمل اليدوي | Manual labour is hard on the body.
🖥️ | white-collar | مكتبي (وظيفة) | It's a white-collar job.
🔧 | blue-collar | يدوي (وظيفة) | He comes from a blue-collar family.
🤖 | gig economy | اقتصاد العمل الحر المؤقت | Delivery drivers are part of the gig economy.
📲 | side hustle | عمل جانبي | Her side hustle is selling cakes.
🚀 | start-up | شركة ناشئة | He works for a tech start-up.
💡 | entrepreneurial | ريادي | She has an entrepreneurial spirit.
💰 | venture capital | رأس المال الجريء | The start-up raised venture capital.
📈 | scale up | يتوسّع | They want to scale up next year.
🧑‍🏫 | onboarding | تهيئة الموظفين الجدد | Onboarding takes two weeks.
🧑‍🤝‍🧑 | mentorship | الإرشاد المهني | Mentorship helps young workers.
🗣️ | delegate | يفوّض | A good manager knows how to delegate.
🧩 | multitask | يؤدي عدة مهام في وقت واحد | I can't multitask well.
🎯 | prioritise | يرتّب الأولويات | Prioritise the urgent tasks.
⏰ | meet deadlines | يلتزم بالمواعيد النهائية | You must meet deadlines in this job.
🗂️ | admin | الأعمال الإدارية | I spend hours on admin.
📊 | spreadsheet | جدول بيانات | Put the numbers in a spreadsheet.
🖥️ | presentation | عرض تقديمي | I'm giving a presentation tomorrow.
🧑‍🤝‍🧑 | brainstorm | عصف ذهني | Let's brainstorm some ideas.
🗓️ | agenda | جدول أعمال | What's on the agenda?
📝 | minutes | محضر الاجتماع | Who's taking the minutes?
✅ | action points | نقاط العمل | Let's agree on the action points.
🔁 | catch-up | اجتماع متابعة قصير | Let's have a quick catch-up on Monday.
📩 | circulate | يعمّم | I'll circulate the report.
🌍 | global market | السوق العالمية | We compete in a global market.
🧭 | competitive edge | ميزة تنافسية | Training gives us a competitive edge.
🔮 | will be working | سيكون يعمل | Next year, she will be working in Dubai.
🏁 | will have finished | سيكون قد أنهى | By June, she will have finished the project.
📅 | by the time | بحلول الوقت الذي | By the time you arrive, we'll have started.
⏳ | this time next year | في مثل هذا الوقت من العام القادم | This time next year, I'll be living abroad.
🏆 | by then | بحلول ذلك الوقت | By then, we'll have hired fifty people.
🌱 | career break | انقطاع عن العمل | She took a career break to raise her children.
💼 | portfolio career | مسار مهني متعدد الأعمال | He has a portfolio career: three part-time jobs.
🧠 | soft skills | المهارات الشخصية | Employers value soft skills.
🔧 | hard skills | المهارات التقنية | Coding and design are hard skills.
🧑‍🏫 | transferable skills | مهارات قابلة للنقل | Teaching gives you transferable skills.
🤝 | interpersonal | بين الأشخاص | She has excellent interpersonal skills.
🧘 | resilience | المرونة النفسية | Resilience helps in difficult jobs.
😊 | morale | الروح المعنوية | Staff morale is low.
🧑‍💼 | turnover | معدّل دوران الموظفين | Staff turnover is high in retail.
🎯 | headhunt | يستقطب (موظفًا من شركة أخرى) | A rival company tried to headhunt her.
""",
partners="""
meet a deadline | يلتزم بموعد نهائي
give constructive feedback | يقدّم ملاحظات بنّاءة
ask for a pay rise | يطلب زيادة في الراتب
take a career break | ينقطع عن العمل مؤقتًا
work-life balance | التوازن بين العمل والحياة
staff morale | الروح المعنوية للموظفين
a competitive edge | ميزة تنافسية
climb the career ladder | يرتقي السلّم الوظيفي
"""
,
grammar=dict(title="Future continuous and future perfect", ar="-",
en="Use the future continuous (will be + -ing) for an action in progress at a time in the future: This time next year, I'll be working in Dubai. Use the future perfect (will have + past participle) for an action that will be finished before a time in the future, often with by: By June, I'll have finished my degree. By the time you arrive, we'll have started the meeting.",
rows=[("In progress then", "will be + -ing", "At 9 tomorrow, I'll be giving my presentation."), ("Finished before then", "will have + past participle", "By 2030, we'll have opened ten branches."),
      ("Time phrases", "this time next week · by the end of · by the time", "By the end of the month, I'll have saved enough."), ("Question", "Will you be…? / Will you have…?", "Will you have finished by Friday?")],
practice="""
This time next week, I'll ___ (lie) on a beach. | be lying
By 2030, the company will ___ (open) fifty branches. | have opened
By the time you get here, we ___ (finish) dinner. | will have finished
At ten tomorrow, I ___ (give) my presentation. | will be giving
Will you ___ (finish) the report by Thursday? | have finished
I'll ___ (work) from home all day tomorrow, so call me any time. | be working
By June, they ___ (build) the new office. | will have built
Don't call at nine. I ___ (drive) to work then. | will be driving
"""),
say="""
This time next year, I'll be working for a tech start-up. | -
By the end of the year, I'll have finished my certification. | -
Remote working has changed workplace culture completely. | -
My workload is heavy, but my line manager is very supportive. | -
Employers value soft skills as much as hard skills. | -
A good manager knows how to delegate and prioritise. | -
""",
dialog="""
A | Where do you see yourself in five years? | -
B | I hope I'll be leading a team. By then, I'll have finished my MBA. | -
A | That's ambitious. How will you manage it with a full-time job? | -
B | The company offers flexitime, and they pay for professional development. | -
A | Lucky you. Our staff turnover is so high because there are no perks. | -
B | Maybe you should talk to HR. Better perks would improve morale. | -
""",
talk=[("Where will you be working in five years?", "-", "In five years, I'll probably be ___."),
      ("What will you have achieved by the end of this year?", "-", "By the end of the year, I'll have ___."),
      ("What makes a good workplace?", "-", "A good workplace has ___ and ___."),
      ("Is remote working better than office work?", "-", "In some ways, ___. However, ___.")],
challenge=("Talk for 60 seconds about your career: where you are now, what you'll be doing in five years and what you'll have achieved by then.", "-"),
speaking=dict(
    part1=["Do you work or are you a student?", "What do you like most about your work or studies?",
           "Would you like to work from home?", "What job did you want when you were younger?"],
    part2=dict(topic="Describe a job that you think would be interesting.",
               points=["what the job is", "what skills it needs", "what a typical day would be like", "and explain why you think it would be interesting"]),
    part3=["How has technology changed the workplace?", "Should companies let staff choose their working hours?",
           "What will jobs be like in twenty years' time?"])),

# ─────────────────────────────────────────────── 2
dict(id="media", icon="📰", title="Media and trust", ar="الإعلام والثقة",
goals=[("I can discuss the media, journalism and trust in information.", "-"),
       ("I can report what people say with reporting verbs and It is said that…", "-"),
       ("I can evaluate sources and spot bias.", "-")],
words="""
📰 | mainstream media | وسائل الإعلام التقليدية | Many young people don't trust the mainstream media.
📺 | news outlet | وسيلة إخبارية | Which news outlet do you trust?
📡 | broadcaster | جهة بث | The broadcaster apologised for the mistake.
🗞️ | tabloid | صحيفة شعبية | Tabloids love celebrity gossip. A tabloid exaggerates everything.
📑 | broadsheet | صحيفة رصينة | A broadsheet has longer articles.
✍️ | columnist | كاتب عمود | The columnist wrote about education.
🧾 | editorial | افتتاحية | The editorial criticised the plan.
🎙️ | anchor | مذيع رئيسي | The news anchor reads the headlines.
📸 | photojournalist | مصوّر صحفي | The photojournalist won an award.
🕵️ | investigative journalism | الصحافة الاستقصائية | Investigative journalism takes months.
📰 | coverage | تغطية | The coverage of the event was excellent.
🔥 | sensational | مثير (بشكل مبالغ) | The headline was sensational.
🧲 | attention-grabbing | يلفت الانتباه | Use an attention-grabbing title.
⚖️ | bias | تحيّز | There's clear bias in the article.
⚖️ | biased | متحيّز | The report was biased.
🙂 | even-handed | منصف، متوازن | The report was even-handed.
🙃 | subjective | ذاتي | Reviews are subjective.
🧑‍⚖️ | impartial | محايد | The BBC tries to be impartial.
🎯 | hidden agenda | أجندة خفية | Every channel has a hidden agenda.
🗣️ | propaganda | دعاية (سياسية) | That's just propaganda.
🧠 | manipulate | يتلاعب | Some ads manipulate people.
🔎 | credible | موثوق | Is the source credible?
❓ | credibility | المصداقية | The newspaper lost its credibility.
🧾 | reliable source | مصدر موثوق | Use a reliable source.
📑 | cite | يستشهد بـ | Always cite your sources.
🔍 | double-check | يتحقّق مرتين | Double-check the information before sharing.
🧾 | accurate | دقيق | The report was accurate.
❌ | inaccurate | غير دقيق | Some figures were inaccurate.
🤥 | misleading | مضلّل | The headline is misleading.
🌀 | distort | يحرّف | They distorted the facts. Don't distort my words.
📏 | exaggerate | يبالغ | The papers exaggerate everything.
🙊 | censorship | الرقابة | Censorship limits freedom.
🔒 | freedom of the press | حرية الصحافة | Freedom of the press is important.
🗳️ | public opinion | الرأي العام | The news shapes public opinion.
📊 | opinion poll | استطلاع رأي | The opinion poll showed a change.
📈 | survey | استبيان | A survey of 1,000 people found that…
🧑‍🤝‍🧑 | general public | عامة الناس | The general public has a right to know.
🧑‍💼 | spokesperson | متحدث رسمي | A spokesperson for the ministry said…
📢 | press release | بيان صحفي | The company issued a press release.
🎤 | media briefing | إحاطة إعلامية | The minister gave a media briefing.
🎙️ | interviewee | الشخص الذي تُجرى معه مقابلة | The interviewee refused to answer.
🙅 | no comment | لا تعليق | "No comment," he said.
🧾 | soundbite | عبارة مقتضبة لافتة | He gave a short soundbite to the cameras.
📌 | anonymous source | مصدر مجهول | An anonymous source told the paper.
📄 | whistle-blower | مُبلّغ عن مخالفات | A whistle-blower gave the documents to the paper.
🌍 | breaking story | قصة عاجلة | It's a breaking story.
🔄 | follow-up | متابعة | There was a follow-up story the next day.
📺 | prime time | وقت الذروة | The show is on at prime time.
📱 | news app | تطبيق أخبار | I read the news on a news app.
🤖 | deepfake | تزييف عميق | The video was a deepfake.
🧠 | media literacy | الوعي الإعلامي | Schools should teach media literacy.
🔁 | echo chamber | غرفة الصدى (سماع آراء متشابهة فقط) | Social media can be an echo chamber.
🧲 | filter bubble | فقاعة التصفية | Algorithms create a filter bubble.
🕵️ | conspiracy theory | نظرية مؤامرة | Don't believe every conspiracy theory.
🧑‍🔬 | expert opinion | رأي الخبراء | Look for expert opinion.
📊 | data visualisation | تمثيل البيانات بصريًا | Good data visualisation makes facts clear.
🔎 | out of context | خارج السياق | His words were taken out of context.
🗣️ | headline-grabbing | يتصدّر العناوين | It was a headline-grabbing story.
💬 | viral content | محتوى منتشر | Viral content spreads in hours.
🧑‍💻 | citizen journalist | صحفي مواطن | A citizen journalist filmed the event.
📷 | footage | لقطات (فيديو) | The footage was shown on TV.
🧑‍⚖️ | libel | تشهير (مكتوب) | The paper was sued for libel.
⚖️ | sue | يقاضي | He decided to sue the newspaper.
🔐 | invasion of privacy | انتهاك الخصوصية | It's an invasion of privacy.
📸 | paparazzi | مصوّرو المشاهير | The paparazzi followed her everywhere.
🧑‍🎤 | public figure | شخصية عامة | Every public figure faces criticism.
🗳️ | accountability | المساءلة | The media holds power to accountability.
🔦 | expose | يفضح، يكشف | The report will expose the corruption.
💰 | corruption | الفساد | The journalist investigated corruption.
🧾 | scandal | فضيحة | The scandal ended his career.
🧑‍🤝‍🧑 | target audience | الجمهور المستهدف | The show's target audience is teenagers.
📊 | ratings | نسب المشاهدة | The show's ratings are falling.
💵 | advertising revenue | عائدات الإعلانات | Newspapers depend on advertising revenue.
🔒 | paywall | جدار الدفع | The article is behind a paywall.
📬 | subscriber | مشترك | The paper has a million subscribers. Each subscriber pays monthly.
🌐 | digital edition | النسخة الرقمية | I read the digital edition.
🗞️ | print edition | النسخة المطبوعة | The print edition is disappearing.
🗣️ | claim | يدّعي، ادعاء | Some people claim that prices will fall.
📢 | state | يصرّح | The report will state that crime is falling.
🧾 | allege | يزعم | They allege that he took money.
🤔 | indicate | يشير إلى | The data seems to indicate a change.
✅ | acknowledge | يُقرّ بـ | The company refused to acknowledge the problem.
❌ | deny | ينفي | The company will deny the story.
🙋 | admit | يعترف | He refused to admit his mistake.
🔁 | insist | يصرّ | She continues to insist that she is innocent.
⚠️ | caution | يحذّر | Experts caution that the climate is changing.
🙏 | urge | يحثّ | Doctors urge people to get vaccinated.
💭 | it is said that | يُقال إن | It is said that the city was founded in 1700.
🧠 | is believed to | يُعتقد أنه | He is believed to be in Dubai.
📌 | is thought to | يُظنّ أنه | The painting is thought to be very old.
🔍 | is reported to | يُذكر أنه | The singer is reported to be ill.
📈 | is expected to | من المتوقع أن | The price is expected to rise.
🧾 | according to sources | وفقًا لمصادر | According to sources, the deal is done.
🗞️ | front page | الصفحة الأولى | The story was on the front page.
""",
partners="""
a reliable source | مصدر موثوق
freedom of the press | حرية الصحافة
take something out of context | يأخذ شيئًا خارج سياقه
hold a press conference | يعقد مؤتمرًا صحفيًا
public opinion | الرأي العام
media literacy | الوعي الإعلامي
an echo chamber | غرفة صدى
it is widely believed that | يُعتقد على نطاق واسع أن
"""
,
grammar=dict(title="Reporting verbs and the passive of reporting", ar="-",
en="Reporting verbs are more precise than say: claim, deny, admit, insist, warn, urge, suggest. Some take that (She claimed that…), some take -ing (He denied taking it) and some take object + to (Doctors urged people to rest). In formal English, use the passive: It is said that… / It is believed that… or Subject + is said / believed / thought + to: He is believed to be in Dubai.",
rows=[("+ that", "claim / insist / warn that…", "She insisted that she was right."), ("+ -ing", "deny / admit + -ing", "He admitted making a mistake."),
      ("+ object + to", "urge / warn / advise someone to…", "Experts urged people to stay inside."), ("Passive report", "It is said that… · He is said to…", "The city is thought to be 2,000 years old.")],
practice="""
He ___ (deny) taking the money. | denied
It is ___ that the castle is haunted. | said
The singer is reported ___ be ill. | to
Doctors urged people ___ stay at home. | to
She admitted ___ (make) a mistake. | making
Police ___ (warn) drivers to avoid the area. | warned
The minister is thought ___ have resigned. | to
He insisted ___ (pay) for dinner. | on paying
"""),
say="""
Always check whether a source is credible before you share it. | -
The minister denied making the comments, and claimed he was taken out of context. | -
It is widely believed that social media creates echo chambers. | -
The painting is thought to be over three hundred years old. | -
Experts warn that deepfakes will be harder to spot. | -
Schools should teach media literacy from an early age. | -
""",
dialog="""
A | Did you see that video of the minister? It's everywhere. | -
B | Yes, but it's thought to be a deepfake. A news outlet checked it. | -
A | Really? It looked so real. | -
B | That's the problem. Experts warn that we'll see more of them. | -
A | So how do you know what to trust? | -
B | I check two or three reliable sources, and I'm careful with anything sensational. | -
""",
talk=[("Where do you usually get your news?", "-", "I usually get my news from ___ because ___."),
      ("How can you tell if a story is true?", "-", "I check ___ and I look for ___."),
      ("Report a recent claim using a reporting verb.", "-", "___ claimed / denied / warned that ___."),
      ("Should there be limits on freedom of the press?", "-", "I believe ___. On the other hand ___.")],
challenge=("Talk for 60 seconds about trust in the media: which sources you trust, why, and how people can protect themselves from fake news.", "-"),
speaking=dict(
    part1=["How do you usually get the news?", "Do you read newspapers?",
           "Do you trust what you read online?", "Do you watch the news with your family?"],
    part2=dict(topic="Describe a news story that you followed closely.",
               points=["what the story was about", "where you heard about it", "how it developed", "and explain why you followed it"]),
    part3=["Why do people believe false information?", "Should social media companies be responsible for fake news?",
           "Is traditional journalism still important today?"])),
# ─────────────────────────────────────────────── 3
dict(id="cities", icon="🏙️", title="Cities and change", ar="المدن والتغيير",
goals=[("I can describe how cities are changing and the problems they face.", "-"),
       ("I can describe change: has become, is getting, increasingly, more and more.", "-"),
       ("I can discuss urban planning and quality of life.", "-")],
words="""
🏙️ | urbanisation | التحضّر | Urbanisation is happening fast in Asia.
🌆 | metropolis | حاضرة كبرى | Riyadh is becoming a metropolis.
🏘️ | sprawl | التمدّد العمراني العشوائي | Urban sprawl eats up farmland.
🏗️ | infrastructure | البنية التحتية | The city needs better infrastructure.
🚇 | mass transit | النقل الجماعي | Mass transit reduces traffic.
🛣️ | road network | شبكة الطرق | The road network is huge.
🌉 | flyover | جسر علوي | They built a new flyover.
🚦 | gridlock | شلل مروري | The city centre is in gridlock.
🅿️ | multi-storey car park | موقف سيارات متعدد الطوابق | There's a multi-storey car park near the mall.
🏢 | skyscraper | ناطحة سحاب | Dubai is famous for its skyscrapers. The skyscraper is 800 metres tall.
🏗️ | high-rise | مبنى شاهق | They live in a high-rise flat.
🏚️ | derelict | مهجور ومتهالك | The derelict building will be knocked down.
🔨 | demolish | يهدم | They plan to demolish the old market.
🧱 | redevelop | يعيد تطوير | The council wants to redevelop the area.
🏛️ | regeneration | إعادة إحياء | Regeneration has transformed the old port.
🏘️ | gentrification | الاستطباق (تحوّل الحي لطبقة أغنى) | Gentrification forces poor families out.
🏡 | affordable housing | سكن ميسور التكلفة | The city needs more affordable housing.
🌳 | green belt | حزام أخضر | The green belt stops the city growing.
🏞️ | public space | مكان عام | The square is a lovely public space.
🚶 | pedestrianised | مخصّص للمشاة | The old town is pedestrianised.
🌳 | urban park | حديقة حضرية | King Salman Park will be a huge urban park.
🏢 | mixed-use | متعدد الاستخدامات | It's a mixed-use development with shops and homes.
🏙️ | district | حي، منطقة | The financial district is very modern.
🏬 | commercial | تجاري | It's a commercial area.
🏠 | residential | سكني | This is a residential street.
🏭 | industrial zone | منطقة صناعية | The factory is in the industrial zone.
🗺️ | urban planning | التخطيط العمراني | Good urban planning makes cities liveable.
🧑‍💼 | town planner | مخطّط عمراني | A town planner designs new districts.
🏛️ | municipality | البلدية | Contact the municipality about the road.
🧑‍🤝‍🧑 | inhabitants | السكان | The city has five million inhabitants.
📈 | densely populated | مكتظّ بالسكان | Cairo is densely populated.
🚶 | overcrowded | مزدحم أكثر من اللازم | The buses are overcrowded.
🔊 | noise levels | مستويات الضوضاء | Noise levels are very high.
🌫️ | air pollution | تلوّث الهواء | Air pollution is a problem in many cities.
🌡️ | urban heat island | جزيرة الحرارة الحضرية | Cities form an urban heat island.
🌳 | tree-lined | محاط بالأشجار | It's a tree-lined avenue.
😊 | liveable | صالح للعيش | It's one of the most liveable cities.
📊 | quality of life | جودة الحياة | Quality of life is improving.
💸 | living costs | تكاليف المعيشة | Living costs are high in London.
🧑‍🤝‍🧑 | sense of community | روح المجتمع | Villages have a strong sense of community.
😔 | anonymity | عدم الشهرة، المجهولية | Big cities offer anonymity.
🧍 | isolation | العزلة | Isolation is common in big cities.
🏙️ | vibrant | نابض بالحياة | Jeddah is a vibrant city.
🌃 | nightlife | الحياة الليلية | The city has great nightlife.
🎭 | cultural scene | المشهد الثقافي | Riyadh has a growing cultural scene.
🏛️ | landmark | معلم بارز | The tower is a famous landmark.
🕌 | historic district | الحي التاريخي | Al-Balad is the historic district of Jeddah.
🧱 | preserve | يحافظ على | We must preserve old buildings.
🏚️ | neglect | يُهمل | The old houses were neglected for years. Don't neglect them.
🔄 | modernise | يحدّث | The city wants to modernise its transport.
🏗️ | construction boom | طفرة البناء | There's a construction boom in Riyadh.
🏗️ | megaproject | مشروع عملاق | NEOM is a megaproject.
🌐 | smart technology | التقنية الذكية | Smart technology controls the traffic lights.
📡 | sensor | مستشعر | A sensor measures the air quality.
🚗 | car-dependent | معتمد على السيارات | The city is very car-dependent.
🚶 | walkable | يمكن التنقّل فيه سيرًا | A walkable city is healthier.
🚲 | bike-sharing scheme | نظام مشاركة الدراجات | There's a bike-sharing scheme in the centre.
🧭 | daily commute | التنقّل اليومي | My daily commute takes forty minutes.
🏠 | suburban | في الضواحي | Suburban life is quiet.
🌾 | rural exodus | النزوح من الريف | The rural exodus is emptying villages.
🏚️ | ghost town | مدينة أشباح | The mining town became a ghost town.
🌍 | migrate | يهاجر | Young people migrate to the cities.
🧑‍🌾 | rural life | الحياة الريفية | Rural life is slower.
🌇 | waterfront | الواجهة البحرية | The new waterfront is beautiful.
🎡 | leisure facilities | المرافق الترفيهية | The city has excellent leisure facilities.
🏟️ | venue | مكان (فعالية) | The stadium is a world-class venue.
🧑‍🤝‍🧑 | multicultural | متعدد الثقافات | Dubai is very multicultural.
🗣️ | cosmopolitan | عالمي الطابع | It's a cosmopolitan city.
🔐 | crime rate | معدّل الجريمة | The crime rate is low.
🚔 | law enforcement | تطبيق القانون | Law enforcement is strict.
🔦 | street lighting | إنارة الشوارع | Better street lighting makes people safer.
🗑️ | waste collection | جمع النفايات | Waste collection is twice a week.
🚰 | water supply | إمدادات المياه | The water supply is reliable.
⚡ | power grid | شبكة الكهرباء | The power grid failed in the heatwave.
🏥 | public services | الخدمات العامة | Public services are improving.
🏫 | amenities | المرافق والخدمات | The area has good amenities.
🚌 | accessible | يسهل الوصول إليه | The station is accessible for wheelchairs.
🏗️ | eyesore | منظر قبيح | The old car park is an eyesore.
😍 | picturesque | خلّاب | It's a picturesque village.
🌆 | city lights | أضواء المدينة | The city lights are beautiful at night.
🔄 | transformation | تحوّل | The city has gone through a huge transformation.
📈 | rapid growth | نمو سريع | The rapid growth caused traffic problems.
📈 | increasingly | بشكل متزايد | Life in the city is increasingly busy.
➕ | more and more | أكثر فأكثر | More and more people work from home.
🏙️ | unrecognisable | لا يُعرف من شدة التغيّر | The old area is unrecognisable now.
🗺️ | sprawling | مترامي الأطراف | It's a sprawling city.
🏠 | rent increase | زيادة الإيجار | Another rent increase is coming.
🏙️ | hustle and bustle | صخب الحياة | I love the hustle and bustle of the city.
🌃 | concrete jungle | غابة إسمنتية | The city is a concrete jungle.
""",
partners="""
urban sprawl | التمدّد العمراني
affordable housing | سكن ميسور التكلفة
quality of life | جودة الحياة
a sense of community | روح المجتمع
the hustle and bustle | صخب الحياة
rising rents | الإيجارات المرتفعة
densely populated | مكتظّ بالسكان
preserve the old town | يحافظ على البلدة القديمة
"""
,
grammar=dict(title="Describing change", ar="-",
en="To describe change that is happening now, use the present continuous with get or become + comparative: The city is getting bigger. Traffic is becoming a bigger problem. For change up to now, use the present perfect: The centre has become walkable. Rents have risen sharply. Add more and more or increasingly for a steady trend: Housing is increasingly expensive. More and more people are moving to the suburbs.",
rows=[("Changing now", "is getting / becoming + comparative", "The roads are getting busier."), ("Change up to now", "has become / has grown / has risen", "Riyadh has grown enormously."),
      ("A steady trend", "more and more · increasingly + adjective", "It's increasingly crowded."), ("How much", "sharply · steadily · slightly", "Rents have risen sharply.")],
practice="""
The city ___ getting bigger every year. | is
The old market has ___ a tourist attraction. (become) | become
Housing is ___ expensive. (one word: more and more) | increasingly
More and ___ people are moving to the suburbs. | more
Rents have risen ___ since 2020. (a lot, fast) | sharply / dramatically
Traffic is ___ worse every year. (get) | getting
The population has ___ (double) since 2000. | doubled
The streets are becoming more ___ more crowded. | and
"""),
say="""
The city is getting bigger and busier every year. | -
The old town has become a popular attraction. | -
More and more people are moving to the suburbs. | -
Housing is increasingly expensive in the city centre. | -
We must preserve the historic district for future generations. | -
The city centre has become walkable, and it feels much more liveable. | -
""",
dialog="""
A | How has Riyadh changed since you moved here? | -
B | It has grown enormously. Some areas are unrecognisable. | -
A | Is it getting easier to get around? | -
B | Yes. The metro has made a big difference, although the roads are still getting busier. | -
A | And housing? | -
B | It's increasingly expensive. More and more families are moving to the outskirts. | -
""",
talk=[("How has your city changed in the last ten years?", "-", "It has become ___. It's getting ___."),
      ("What is getting better or worse where you live?", "-", "___ is getting better, but ___ is getting worse."),
      ("Would you prefer to live in a big city or a small town?", "-", "I'd prefer ___ because ___."),
      ("What would make your city more liveable?", "-", "More ___ and better ___.")],
challenge=("Talk for 60 seconds about how your city has changed and is still changing. Use has become, is getting, and increasingly or more and more.", "-"),
speaking=dict(
    part1=["What do you like about your city?", "Has your city changed much recently?",
           "Do you prefer old or modern buildings?", "Is it easy to get around your city?"],
    part2=dict(topic="Describe a city you have visited that impressed you.",
               points=["where it is", "when you went there", "what you saw and did", "and explain why it impressed you"]),
    part3=["Why do so many young people move to cities?", "How can cities become more liveable?",
           "Should old buildings be protected or replaced?"])),

# ─────────────────────────────────────────────── 4
dict(id="learning", icon="🧠", title="How we learn", ar="كيف نتعلّم",
goals=[("I can talk about memory, study methods and learning a language.", "-"),
       ("I can use verbs that change meaning with -ing or to: remember, stop, try.", "-"),
       ("I can explain the best way to learn something.", "-")],
words="""
🧠 | cognitive | معرفي، إدراكي | Sleep improves cognitive performance.
🧩 | photographic memory | ذاكرة فوتوغرافية | She has a photographic memory.
⏳ | short-term memory | الذاكرة قصيرة المدى | Short-term memory is limited.
📚 | long-term memory | الذاكرة طويلة المدى | Repetition moves facts into long-term memory.
🔁 | spaced repetition | التكرار المتباعد | Spaced repetition helps you remember words.
🧾 | recall | يسترجع (من الذاكرة) | Try to recall the words without looking.
🗂️ | retain | يحتفظ بـ (المعلومات) | Children retain information easily.
🧠 | absorb | يستوعب | Children absorb new information quickly.
💡 | grasp | يفهم، يستوعب | It took me a while to grasp the idea.
🧩 | concept | مفهوم | The concept is quite simple.
🔍 | comprehend | يفهم | I couldn't comprehend the text.
🤔 | reflect | يتأمّل | Reflect on what you have learned.
🧭 | metacognition | التفكير في التفكير | Metacognition helps students learn better.
🎯 | focus | يركّز | It's hard to focus with my phone nearby.
😵 | distracted | مشتّت | I get distracted easily.
⏱️ | concentration span | مدى التركيز | My concentration span is short in the evening.
🎧 | background noise | الضوضاء الخلفية | I can't study with background noise.
📝 | note-taking | تدوين الملاحظات | Note-taking is a useful skill.
🗺️ | mind map | خريطة ذهنية | I use a mind map to plan essays.
🃏 | flashcard | بطاقة تعليمية | Write the word on a flashcard.
📖 | skim | يقرأ قراءة سريعة | Skim the text first.
🔎 | scan | يبحث بسرعة عن معلومة | Scan the text for dates.
✍️ | summarise | يلخّص | Summarise the article in three sentences.
🧾 | paraphrase | يعيد الصياغة | Paraphrase the question in your answer.
🗣️ | articulate | يعبّر بوضوح | She can articulate her ideas well.
💬 | fluency | الطلاقة | Fluency comes with practice.
🎯 | accuracy | الدقة | Accuracy matters in writing.
🔤 | vocabulary range | تنوّع المفردات | A wide vocabulary range raises your band.
🗣️ | pronunciation | النطق | Her pronunciation is very clear.
🎶 | intonation | التنغيم | Intonation shows your feelings.
👂 | listening skills | مهارات الاستماع | Listening skills need daily practice.
🌍 | immersion | الانغماس (في بيئة اللغة) | Immersion is the fastest way to learn.
🧑‍🏫 | native speaker | متحدث أصلي | Practise with a native speaker.
🗣️ | mother tongue | اللغة الأم | My mother tongue is Arabic.
🔄 | interference | تداخل (لغوي) | Arabic interference causes some mistakes.
🧑‍🏫 | language exchange | تبادل لغوي | I do a language exchange online.
🎓 | proficiency | الكفاءة، الإتقان | Her English proficiency is excellent.
📈 | plateau | مرحلة ثبات (بلا تقدّم) | I've hit a plateau in my learning.
🧗 | steep learning curve | منحنى تعلّم حاد | The new job has a steep learning curve.
🧠 | trial and error | التجربة والخطأ | I learned by trial and error.
🎮 | gamification | التلعيب (التعلّم عبر اللعب) | Gamification makes apps fun.
🧑‍💻 | self-paced | بالسرعة الذاتية | It's a self-paced course.
🧑‍🏫 | tutoring | التدريس الخصوصي | Private tutoring is expensive.
👥 | peer learning | التعلّم من الأقران | Peer learning works well in groups.
🧠 | growth mindset | عقلية النمو | A growth mindset helps you learn.
💪 | perseverance | المثابرة | Perseverance is the key.
😰 | fear of failure | الخوف من الفشل | Fear of failure stops people trying.
🙋 | make mistakes | يرتكب أخطاء | It's fine to make mistakes.
🔁 | learn from mistakes | يتعلّم من الأخطاء | Smart people learn from mistakes.
😴 | sleep on it | ينام على الأمر (يفكّر لاحقًا) | Sleep on it and decide tomorrow.
🧩 | rote | آلي، بالحفظ | Rote learning doesn't build understanding.
🔬 | evidence-based | قائم على الأدلة | We use evidence-based methods.
🧠 | neuroscience | علم الأعصاب | Neuroscience explains how we learn.
🌱 | neuroplasticity | المرونة العصبية | Neuroplasticity means the brain can change.
👶 | critical period | الفترة الحرجة (للتعلّم) | Is there a critical period for languages?
🧓 | lifelong | مدى الحياة | Learning is a lifelong process.
🎯 | intrinsic motivation | الدافع الداخلي | Intrinsic motivation lasts longer.
🏆 | extrinsic motivation | الدافع الخارجي | Grades are extrinsic motivation.
🧠 | curiosity | الفضول | Curiosity drives learning.
❓ | inquisitive | فضولي، محب للاستطلاع | Children are naturally inquisitive.
🧑‍🏫 | facilitate | يسهّل | Teachers facilitate learning.
📋 | assessment | تقييم | Assessment should help learning.
🏁 | benchmark | معيار، مرجع | IELTS is a global benchmark.
📊 | progress report | تقرير التقدّم | I got my progress report.
🧾 | revision | المراجعة | Start your revision early.
⏰ | cram | يذاكر بكثافة في آخر لحظة | Don't cram the night before.
😓 | exam nerves | توتر الاختبار | I suffer from exam nerves.
🧘 | concentrate | يركّز | I can't concentrate when I'm hungry.
🔁 | practise regularly | يتدرّب بانتظام | Practise regularly, not just before exams.
🗓️ | study schedule | جدول المذاكرة | Make a study schedule.
📚 | reading list | قائمة قراءة | The professor gave us a reading list.
🔤 | collocation | تلازم لفظي | 'Make a decision' is a common collocation.
🧩 | context | سياق | Learn words in context.
🧠 | mnemonic | وسيلة للتذكّر | A mnemonic helps you remember spelling.
🗣️ | repetition | التكرار | Repetition builds memory.
🎯 | deliberate practice | التدريب المقصود | Deliberate practice makes experts.
🧑‍🎓 | well-rounded | متكامل، متعدد المهارات | Schools should produce well-rounded students.
💡 | insight | فهم عميق | The book gave me new insight.
🔍 | analytical | تحليلي | She has an analytical mind.
🎨 | imaginative | واسع الخيال | Children are very imaginative.
🧩 | logical | منطقي | It's a logical answer.
🧠 | intellect | الفكر، العقل | He's a man of great intellect.
🏆 | mastery | الإتقان | Mastery takes years.
🔙 | look back on | يستعيد ذكرى | I look back on my school days with a smile.
🔜 | bear in mind | يضع في اعتباره | Bear in mind that the test is long.
🛑 | give up on | يتخلّى عن | Don't give up on your goals.
⏸️ | pause for thought | يتوقّف للتفكير | Let's pause for thought.
🧪 | experiment with | يجرّب | Experiment with different methods.
💪 | make an effort | يبذل جهدًا | Make an effort to speak every day.
😔 | have second thoughts | يتراجع، يعيد التفكير | Did you have second thoughts about the course?
""",
partners="""
spaced repetition | التكرار المتباعد
take notes | يدوّن ملاحظات
hit a plateau | يصل إلى مرحلة ثبات
a steep learning curve | منحنى تعلّم حاد
learn from your mistakes | يتعلّم من أخطائه
a growth mindset | عقلية النمو
learn words in context | يتعلّم الكلمات في سياقها
cram for an exam | يذاكر بكثافة لاختبار
"""
,
grammar=dict(title="Verbs that change meaning: remember, stop, try, regret", ar="-",
en="Some verbs change meaning with -ing or to. remember doing = remember something in the past; remember to do = not forget a task. stop doing = no longer do; stop to do = stop in order to do. try doing = do it as an experiment; try to do = make an effort. regret doing = be sorry for the past; regret to say = formal bad news.",
rows=[("remember", "remember + -ing / remember + to", "I remember meeting her. Remember to call her."), ("stop", "stop + -ing / stop + to", "I stopped smoking. I stopped to rest."),
      ("try", "try + -ing / try + to", "Try drinking water. I tried to sleep."), ("regret", "regret + -ing / regret + to", "I regret saying that. We regret to inform you…")],
practice="""
Please remember ___ (lock) the door. | to lock
I remember ___ (visit) Abha as a child. | visiting
He stopped ___ (smoke) last year. | smoking
We stopped ___ (buy) petrol on the way. | to buy
If you can't sleep, try ___ (read) a book. | reading
I regret ___ (tell) you that the course is full. (formal news) | to tell
I regret ___ (not study) harder at school. | not studying
I tried ___ (lift) the box, but it was too heavy. | to lift
"""),
say="""
Spaced repetition helps you move words into long-term memory. | -
I remember learning my first English words with flashcards. | -
Remember to learn words in context, not on their own. | -
I've hit a plateau, so I'm trying reading more. | -
It's fine to make mistakes, as long as you learn from them. | -
Deliberate practice is more useful than cramming the night before. | -
""",
dialog="""
A | I've been studying for months, but I feel stuck. | -
B | You've probably hit a plateau. It's normal. | -
A | What should I do? | -
B | Try changing your method. Have you tried listening to podcasts? | -
A | I tried to, but they're too fast. | -
B | Start with slower ones, and remember to repeat what you hear. It really helps fluency. | -
""",
talk=[("What's the best way to learn a language?", "-", "I think the best way is ___ because ___."),
      ("Describe something you remember learning as a child.", "-", "I remember learning ___."),
      ("What study methods work for you?", "-", "I find that ___ helps me ___."),
      ("Do you regret not learning something?", "-", "I regret not ___.")],
challenge=("Talk for 60 seconds about how you learn best: the methods you use, what you've stopped doing, and what you're going to try next.", "-"),
speaking=dict(
    part1=["Do you like learning new things?", "How do you usually study?",
           "Do you have a good memory?", "What would you like to learn next?"],
    part2=dict(topic="Describe a skill you learned that took a long time.",
               points=["what the skill was", "when and how you learned it", "what was difficult about it", "and explain how you felt when you mastered it"]),
    part3=["Do children learn better than adults? Why?", "Is it better to learn in a class or on your own?",
           "How will technology change the way people learn?"])),
# ─────────────────────────────────────────────── 5
dict(id="food", icon="🥗", title="Food for thought", ar="غذاء للفكر",
goals=[("I can discuss diet, food trends and the food industry.", "-"),
       ("I can use quantifiers precisely: few, a few, little, most of, none of.", "-"),
       ("I can talk about food and health in society.", "-")],
words="""
🥗 | diet trend | موضة غذائية | Every year there's a new diet trend.
🥑 | superfood | غذاء خارق | Dates are often called a superfood.
🌱 | plant-based | نباتي المصدر | Plant-based meals are popular.
🥩 | meat consumption | استهلاك اللحوم | Meat consumption is rising.
🍔 | processed food | الطعام المصنّع | Processed food is full of salt.
🥫 | ultra-processed | فائق التصنيع | Ultra-processed snacks are cheap.
🧂 | additive | مادة مضافة | This bread has no additives. Check every additive on the label.
🧪 | preservative | مادة حافظة | Preservatives keep food fresh longer. A preservative stops bacteria.
🍬 | refined sugar | السكر المكرّر | Cut down on refined sugar.
🌾 | whole grain | حبوب كاملة | Whole grain bread is healthier.
🥦 | fibre | الألياف | Vegetables are high in fibre.
🍊 | vitamin C | فيتامين ج | Oranges are rich in vitamin C.
🦴 | calcium | الكالسيوم | Milk is a good source of calcium.
🩸 | protein-rich | غني بالبروتين | Lentils are protein-rich.
🧈 | saturated fat | الدهون المشبعة | Avoid too much saturated fat.
🧂 | sodium | الصوديوم | Processed food is high in sodium.
📊 | nutritional value | القيمة الغذائية | Fast food has little nutritional value.
🏷️ | food label | ملصق غذائي | Always read the food label.
⚖️ | calorie intake | السعرات المتناولة | Watch your calorie intake.
🥤 | sugar tax | ضريبة السكر | The sugar tax made fizzy drinks more expensive.
🍽️ | portion size | حجم الحصة | Portion size matters more than the type of food.
🍕 | binge | يفرط في الأكل | Don't binge on junk food.
⏰ | intermittent fasting | الصيام المتقطّع | Intermittent fasting is a popular trend.
🌙 | fasting | الصيام | Fasting in Ramadan has health benefits.
🥗 | balanced diet | نظام غذائي متوازن | A balanced diet has a bit of everything.
🍎 | wholesome | صحي ومفيد | My mother cooks wholesome meals.
🍟 | greasy | دهني | I don't like greasy food.
🧁 | indulge | ينغمس، يدلّل نفسه | I indulge in dessert at weekends.
🍫 | guilty pleasure | متعة مذنبة | Chocolate is my guilty pleasure.
😋 | craving | رغبة شديدة | I have a craving for something sweet.
🧠 | comfort food | طعام يبعث على الراحة | Soup is my comfort food.
🍽️ | appetite | شهية | I've lost my appetite.
🥄 | nutrient | عنصر غذائي | Spinach is full of nutrients. Every nutrient matters.
🧬 | metabolism | الأيض | Exercise speeds up your metabolism.
🩺 | obesity | السمنة | Obesity is a growing problem.
🍬 | type 2 diabetes | السكري من النوع الثاني | Type 2 diabetes is linked to diet.
❤️ | heart disease | أمراض القلب | Too much salt can lead to heart disease.
🦷 | tooth decay | تسوّس الأسنان | Sugar causes tooth decay.
🤧 | food allergy | حساسية الطعام | She has a nut allergy, a serious food allergy.
🌾 | intolerance | عدم تحمّل | I have a lactose intolerance.
🧑‍🌾 | agriculture | الزراعة | Agriculture uses a lot of water.
🚜 | farming | الفلاحة | Farming is hard work.
🌿 | pesticide | مبيد حشري | Organic farms don't use pesticides. This pesticide is banned.
🧬 | genetically modified | معدّل وراثيًا | Is this corn genetically modified?
🌍 | food security | الأمن الغذائي | Food security is a national priority.
📦 | supply chain | سلسلة الإمداد | The supply chain was disrupted.
🚢 | food imports | واردات الغذاء | Saudi Arabia relies on food imports.
🧑‍🌾 | self-sufficient | مكتفٍ ذاتيًا | The country wants to be more self-sufficient.
🐄 | livestock | الماشية | They raise livestock in the north.
🐟 | fish farm | مزرعة أسماك | There's a fish farm on the Red Sea.
🌱 | hydroponics | الزراعة المائية | Hydroponics uses less water.
🗑️ | landfill waste | نفايات المكبّات | Landfill waste includes tonnes of food.
📅 | best before | يُفضَّل استهلاكه قبل | Check the best before date.
⚠️ | use by | يُستهلك قبل | Don't eat it after the use by date.
❄️ | freezer | مجمّد (جهاز) | Keep the meat in the freezer.
🥫 | canned | معلّب | Canned fish is cheap.
🍱 | ready meal | وجبة جاهزة | A ready meal is quick but not very healthy.
🛵 | food delivery | توصيل الطعام | Food delivery is a huge business.
🍳 | home-cooked | مطبوخ في البيت | Nothing beats a home-cooked meal.
👩‍🍳 | culinary | متعلّق بالطبخ | Saudi Arabia has a rich culinary tradition.
🧑‍🍳 | gourmet | فاخر (طعام) | It's a gourmet restaurant.
⭐ | Michelin star | نجمة ميشلان | The restaurant has a Michelin star.
🍽️ | fine dining | المطاعم الراقية | Fine dining is expensive.
🍔 | fast-food chain | سلسلة مطاعم سريعة | The fast-food chain opened ten branches.
🌍 | globalised | معولم | Our diet has become globalised.
🏷️ | brand loyalty | الولاء للعلامة | Brand loyalty is strong in food.
💸 | price-conscious | يهتم بالأسعار | Price-conscious shoppers buy own brands.
🌿 | sustainable farming | الزراعة المستدامة | Sustainable farming protects the soil.
🐝 | pollination | التلقيح | Bees are vital for pollination.
🧪 | lab-grown meat | لحم مستزرع في المختبر | Would you eat lab-grown meat?
🦗 | edible insects | حشرات صالحة للأكل | Edible insects are high in protein.
🧑‍⚕️ | dietitian | أخصائي تغذية | My dietitian gave me a plan.
📋 | meal plan | خطة وجبات | I follow a weekly meal plan.
🥤 | smoothie | عصير مخلوط | I have a smoothie for breakfast.
🍯 | natural sweetener | محلٍّ طبيعي | Honey is a natural sweetener.
🧂 | in moderation | باعتدال | Eat sweets in moderation.
🙅 | cut out | يستبعد تمامًا | I cut out bread for a month. Should I cut out sugar completely?
🔄 | swap for | يستبدل بـ | You can swap for yoghurt instead of cream.
📈 | on the rise | في ازدياد | Veganism is on the rise.
📉 | in decline | في تراجع | Home cooking is in decline.
🧠 | food for thought | مادة للتفكير | The documentary gave me food for thought.
🍽️ | few | قليل جدًا (للمعدود) | Few people eat enough vegetables.
🍪 | a few | بعض، عدد قليل | I had a few biscuits.
💧 | little | قليل جدًا (لغير المعدود) | There's little evidence for that diet.
🥄 | a handful of | حفنة من | Add a handful of nuts.
📊 | most of | معظم | Most of the food was wasted.
🙅 | none of | لا أحد من، لا شيء من | None of the dishes were spicy.
👥 | both | كلا | Both meals were delicious.
🙃 | neither | لا هذا ولا ذاك | Neither restaurant was open.
🔁 | either | أيّ من الاثنين | You can have either tea or coffee.
📈 | plenty of | الكثير من | Drink plenty of water.
⚖️ | a great deal of | قدر كبير من | It takes a great deal of energy.
""",
partners="""
a balanced diet | نظام غذائي متوازن
in moderation | باعتدال
cut down on sugar | يقلّل من السكر
read the food label | يقرأ الملصق الغذائي
food waste | هدر الطعام
food security | الأمن الغذائي
a craving for sweets | رغبة شديدة في الحلويات
food for thought | مادة للتفكير
"""
,
grammar=dict(title="Quantifiers: few, a few, little, most of, neither", ar="-",
en="a few / a little = some (positive): I have a few friends. few / little = almost none (negative): Few people eat enough fibre. Use few / a few with countable nouns and little / a little with uncountable nouns. most of / some of / none of + the / my / these: Most of the food was wasted. both / neither / either are for two things: Neither restaurant was open.",
rows=[("Some (positive)", "a few + plural · a little + uncountable", "Add a little salt."), ("Almost none", "few + plural · little + uncountable", "There's little evidence for it."),
      ("Part of a group", "most of / some of / none of + the…", "None of the dishes were spicy."), ("Two things", "both · neither · either", "Neither option is healthy.")],
practice="""
___ people eat enough vegetables. It's a problem. | Few
Add ___ little honey to make it sweeter. | a
There's ___ evidence that the diet works. | little
___ of the dishes were spicy. I loved them all. | None
___ restaurant was open, so we cooked at home. | Neither
There are ___ few dates left. Would you like some? | a
Most ___ the students eat lunch at school. | of
We have very ___ time, so let's order quickly. | little
"""),
say="""
Few people eat enough fibre, and most of us eat too much sugar. | -
Processed food is high in sodium and saturated fat. | -
Eat sweets in moderation, and drink plenty of water. | -
Food waste is a huge problem: most of it ends up in landfill. | -
Food security is a priority for countries that rely on imports. | -
The documentary about the food industry gave me food for thought. | -
""",
dialog="""
A | Have you tried intermittent fasting? Everyone's talking about it. | -
B | I tried it for a few weeks, but there's little evidence that it's better than a normal diet. | -
A | Really? My brother lost ten kilos. | -
B | That might be because he ate fewer calories. Most of the benefit comes from that. | -
A | So what's your secret? | -
B | No secret. A balanced diet, a little exercise, and treats in moderation. | -
""",
talk=[("How healthy is your diet?", "-", "I eat a lot of ___, but few / little ___."),
      ("What food trends are popular in your country?", "-", "These days, ___ is on the rise."),
      ("Should governments tax unhealthy food?", "-", "I believe ___ because ___."),
      ("How can we reduce food waste?", "-", "Most of the waste comes from ___. We could ___.")],
challenge=("Talk for 60 seconds about food in modern life: how diets have changed, one problem with the food industry and what people could do about it.", "-"),
speaking=dict(
    part1=["Do you think you have a healthy diet?", "Do you cook at home often?",
           "Do you ever eat fast food?", "Has your diet changed in recent years?"],
    part2=dict(topic="Describe a change you made to your diet.",
               points=["what the change was", "why you made it", "how easy or difficult it was", "and explain how it affected you"]),
    part3=["Why do people eat more processed food today?", "Should schools control what children eat?",
           "How can countries make sure they have enough food in the future?"])),

# ─────────────────────────────────────────────── 6
dict(id="tourism", icon="🧳", title="Tourism", ar="السياحة",
goals=[("I can discuss the benefits and problems of tourism.", "-"),
       ("I can speculate about the past: must have, might have, can't have.", "-"),
       ("I can describe a place and recommend it to visitors.", "-")],
words="""
🧳 | tourism industry | صناعة السياحة | The tourism industry employs millions.
🌍 | tourist destination | وجهة سياحية | AlUla is a top tourist destination.
📈 | tourist numbers | أعداد السياح | Tourist numbers have doubled.
💰 | tourist revenue | عائدات السياحة | Tourist revenue is growing.
🏨 | hospitality sector | قطاع الضيافة | The hospitality sector needs staff.
✈️ | inbound tourism | السياحة الوافدة | Inbound tourism is a national goal.
🧳 | outbound | خارج (السفر للخارج) | Outbound travel peaks in summer.
🎒 | backpacker | رحّالة بحقيبة ظهر | Backpackers like cheap hostels. A backpacker travels light.
🛳️ | cruise ship | سفينة سياحية | A cruise ship stopped in Jeddah.
🧭 | sightseer | زائر المعالم | Every sightseer stopped to take a photo.
🏛️ | world heritage site | موقع تراث عالمي | Hegra is a World Heritage Site.
🗿 | tourist attraction | معلم سياحي | The old town is the main tourist attraction.
🏛️ | historical site | موقع تاريخي | We visited a historical site.
🏞️ | natural wonder | أعجوبة طبيعية | The Edge of the World is a natural wonder.
🏝️ | unspoilt | لم تمسّه يد الإنسان | The coast is still unspoilt.
🏝️ | secluded | منعزل، هادئ | We found a secluded beach.
🌴 | idyllic | مثالي، شاعري | It was an idyllic spot.
🗺️ | off-season | خارج الموسم | It's cheaper in the off-season.
📆 | peak season | ذروة الموسم | Prices double in peak season.
🧑‍🤝‍🧑 | overtourism | السياحة المفرطة | Venice suffers from overtourism.
🚶 | souvenir stall | كشك هدايا تذكارية | The souvenir stall sells local crafts.
💸 | rip-off | استغلال (سعر) | The taxi was a rip-off.
🌱 | ecotourism | السياحة البيئية | Ecotourism protects nature.
🌍 | responsible tourism | السياحة المسؤولة | Responsible tourism respects local people.
🐪 | cultural tourism | السياحة الثقافية | Cultural tourism is growing in AlUla.
🕋 | religious tourism | السياحة الدينية | Religious tourism brings millions to Makkah.
🏥 | medical tourism | السياحة العلاجية | Medical tourism is popular in Thailand.
🏜️ | adventure tourism | سياحة المغامرات | Adventure tourism includes desert safaris.
🧑‍🏫 | tour operator | منظّم رحلات | Book with a licensed tour operator.
🧳 | package deal | عرض شامل | We booked a package deal.
🏨 | boutique hotel | فندق بوتيك | We stayed in a boutique hotel.
🛖 | eco-lodge | نُزُل بيئي | The eco-lodge uses solar power.
🏕️ | glamping | تخييم فاخر | Glamping in the desert is amazing.
🛏️ | holiday rental | سكن إيجار للعطلات | We booked a holiday rental.
⭐ | traveller reviews | تقييمات المسافرين | Read traveller reviews before booking.
🧭 | travel plans | خطط السفر | Our travel plans changed.
🗺️ | day trip | رحلة يومية | We took a day trip to Taif.
🚌 | guided excursion | رحلة مع مرشد | The hotel offers guided excursions. The guided excursion lasts four hours.
🎟️ | entrance fee | رسوم الدخول | The entrance fee is 95 riyals.
📸 | photo opportunity | فرصة للتصوير | It's a great photo opportunity.
🧑‍🤝‍🧑 | locals | السكان المحليون | The locals were very friendly.
🗣️ | local customs | العادات المحلية | Respect local customs.
👗 | modest clothing | ملابس محتشمة | Wear modest clothing in religious sites.
🍽️ | local cuisine | المأكولات المحلية | Try the local cuisine.
🎁 | handicrafts | الحرف اليدوية | They sell local handicrafts.
🏺 | authentic | أصيل | It was an authentic experience.
🎭 | commercialised | تجاري (فقد أصالته) | The festival has become commercialised.
🧑‍💼 | job creation | خلق فرص العمل | Tourism helps job creation.
💵 | foreign currency | العملات الأجنبية | Tourism brings in foreign currency.
🏗️ | tourism infrastructure | البنية التحتية السياحية | The country is building tourism infrastructure.
🌊 | coastline | الخط الساحلي | The Red Sea coastline is beautiful.
🐠 | marine life | الحياة البحرية | The marine life is amazing.
🪸 | fragile | هشّ | Coral reefs are fragile.
🗑️ | leave no trace | لا تترك أثرًا | Leave no trace when you camp.
🚢 | carbon emissions | انبعاثات الكربون | Flights produce carbon emissions.
🧑‍🤝‍🧑 | displace | يهجّر | Big hotels can displace local people.
🏠 | housing prices | أسعار المساكن | Tourism pushes up housing prices.
⚖️ | strike a balance | يحقّق التوازن | We must strike a balance between growth and nature.
🛂 | e-visa | تأشيرة إلكترونية | You can get an e-visa online.
🛫 | stopover | توقّف (ترانزيت) | You can have a free stopover in Riyadh.
🧾 | travel advisory | تحذير سفر | Check the travel advisory first.
🧳 | travel bug | هوس السفر | I caught the travel bug in my twenties.
📸 | Instagrammable | يصلح للتصوير ونشره | The café is very Instagrammable.
🧭 | hidden gem | جوهرة مخفية | This village is a hidden gem.
🏙️ | bustling | صاخب، مفعم بالحركة | It's a bustling market.
🌅 | breathtaking scenery | مناظر خلابة | We enjoyed the breathtaking scenery of the Asir mountains.
🏔️ | rugged | وعر | The mountains are rugged.
🏜️ | vast | شاسع | The desert is vast.
🏛️ | well-preserved | محفوظ جيدًا | The tombs are well-preserved.
🎡 | family-friendly | مناسب للعائلات | It's a family-friendly resort.
🧑‍🦽 | accessibility | إمكانية الوصول | Accessibility has improved at the sites.
🔐 | safety standards | معايير السلامة | Safety standards are high.
🔁 | return visitor | زائر يعود | She's a return visitor. This is her fifth trip.
🏆 | world-class | عالمي المستوى | The museum is world-class.
🔍 | must have | لا بد أنه (في الماضي) | They must have left early.
🤔 | might have | ربما (في الماضي) | She might have missed the bus.
🙅 | can't have | لا يمكن أنه (في الماضي) | He can't have seen it. It was closed.
🧐 | could well have | من المحتمل جدًا أن | It could well have been the wind.
❗ | must have been | لا بد أنه كان | The trip must have been expensive.
❓ | might not have | ربما لم | They might not have got our message.
""",
partners="""
a tourist destination | وجهة سياحية
in peak season | في ذروة الموسم
off the beaten track | بعيدًا عن المسارات السياحية
a hidden gem | جوهرة مخفية
respect local customs | يحترم العادات المحلية
strike a balance | يحقّق التوازن
breathtaking scenery | مناظر خلابة
a World Heritage Site | موقع تراث عالمي
"""
,
grammar=dict(title="Past deduction: must have, might have, can't have", ar="-",
en="Use a modal + have + past participle to guess about the past. must have = I'm almost sure it happened: They must have left early. might have / could have = it's possible: She might have missed the bus. can't have / couldn't have = I'm almost sure it didn't happen: He can't have seen it; it was closed. Use must have been for states: It must have been expensive.",
rows=[("Almost sure: yes", "must have + past participle", "The guide must have forgotten."), ("Possible", "might / could have + past participle", "They could have taken a taxi."),
      ("Almost sure: no", "can't / couldn't have + past participle", "It can't have been him. He's abroad."), ("States", "must have been · might have been", "It must have been amazing.")],
practice="""
The restaurant is empty. Everyone ___ have gone home. | must
I'm not sure why she's late. She ___ have missed the bus. | might
He ___ have seen the castle. It was closed all week. | can't
You walked for six hours? You must ___ been exhausted. | have
They didn't reply. They might not ___ got our message. | have
The guide ___ have known the answer. She's an expert. (I'm sure) | must
We ___ have taken the wrong road. Let's check the map. (possibly) | might / may / could
You ___ have finished the tour already! It takes three hours. (impossible) | can't / couldn't
"""),
say="""
AlUla is a World Heritage Site, and the scenery is breathtaking. | -
Tourism creates jobs, but we have to strike a balance with nature. | -
The ancient city must have been an important trade centre. | -
The guide is late. He might have got stuck in traffic. | -
We found a hidden gem: a secluded beach with no one there. | -
Overtourism can damage fragile places like coral reefs. | -
""",
dialog="""
A | Look at these tombs. They're over two thousand years old. | -
B | Amazing. It must have taken years to carve them. | -
A | And there were no machines. They must have used simple tools. | -
B | Where's the rest of our group? | -
A | They might have gone to the visitor centre. Or they could have taken the other path. | -
B | They can't have gone far. The bus leaves in ten minutes. | -
""",
talk=[("What's a hidden gem in your country?", "-", "___ is a hidden gem because ___."),
      ("Is tourism good for your country?", "-", "On the one hand ___. On the other hand ___."),
      ("Look at an old building. Guess its history.", "-", "It must have been ___. People might have ___."),
      ("How can tourism be more responsible?", "-", "Tourists should ___, and governments could ___.")],
challenge=("Talk for 60 seconds as a tour guide: describe a place in your country, guess what life was like there in the past and say why visitors should go.", "-"),
speaking=dict(
    part1=["Do you like visiting new places?", "What's a popular tourist place in your country?",
           "Do you prefer relaxing or active holidays?", "Have you ever been a tourist in your own city?"],
    part2=dict(topic="Describe a historical place you have visited.",
               points=["where it is", "when you went there", "what you learned about its history", "and explain how you felt about the visit"]),
    part3=["What are the benefits of tourism for local people?", "How can tourism damage the environment?",
           "Should famous places limit the number of visitors?"])),
# ─────────────────────────────────────────────── 7
dict(id="advertising", icon="📣", title="Advertising and consumers", ar="الإعلان والمستهلكون",
goals=[("I can discuss advertising techniques and consumer behaviour.", "-"),
       ("I can connect past and present with mixed conditionals.", "-"),
       ("I can argue for and against consumerism.", "-")],
words="""
📣 | advertising campaign | حملة إعلانية | The advertising campaign was a huge success.
🎯 | target market | السوق المستهدفة | Teenagers are their target market.
🧑‍🤝‍🧑 | consumer behaviour | سلوك المستهلك | Social media changes consumer behaviour.
🛒 | consumerism | النزعة الاستهلاكية | Consumerism is bad for the planet.
💳 | consumer spending | الإنفاق الاستهلاكي | Consumer spending rose last year.
🏷️ | branding | بناء العلامة التجارية | Good branding builds trust.
🔖 | logo | شعار | Everyone knows the logo.
🗣️ | slogan | شعار إعلاني | The slogan is easy to remember.
🎵 | jingle | لحن إعلاني | I can't get the jingle out of my head.
📺 | TV advert | إعلان تلفزيوني | The TV advert was funny.
🖼️ | billboard | لوحة إعلانية | There's a huge billboard on the highway.
📱 | pop-up ad | إعلان منبثق | Pop-up ads are so annoying. I closed the pop-up ad.
🎯 | personalised ads | إعلانات مخصصة | Personalised ads use your data.
🤝 | endorsement | تأييد (من مشهور) | The footballer's endorsement boosted sales.
🌟 | celebrity endorsement | ترويج المشاهير | Celebrity endorsement is expensive.
🧑‍💻 | influencer marketing | التسويق عبر المؤثرين | Influencer marketing is booming.
📦 | sponsored content | محتوى مموّل | Sponsored content must be labelled.
🔎 | product placement | الإعلان الضمني (في الأفلام) | There was a lot of product placement in the film.
📧 | mailing list | قائمة بريدية | I joined their mailing list.
🎁 | free sample | عيّنة مجانية | They gave out free samples. I tried a free sample.
🏷️ | promotional offer | عرض ترويجي | It's a promotional offer for one week.
🛍️ | flash sale | تخفيضات خاطفة | There's a flash sale today.
⏰ | limited time only | لفترة محدودة فقط | The price is for a limited time only.
😨 | fear of missing out | الخوف من تفويت الفرص | Ads play on our fear of missing out.
🧠 | persuade | يُقنع | Ads try to persuade us to buy.
🧲 | persuasive | مقنع | It was a very persuasive ad.
🎭 | manipulative | تلاعبي | Some ads are manipulative.
🤥 | false advertising | الإعلان الكاذب | False advertising is illegal.
⚖️ | consumer rights | حقوق المستهلك | Know your consumer rights.
🧾 | small print | الشروط المكتوبة بخط صغير | Always read the small print.
💳 | buy now, pay later | اشترِ الآن وادفع لاحقًا | Buy now, pay later schemes are popular.
💸 | in debt | مدين | Many young people are in debt.
🛒 | impulse buying | الشراء الاندفاعي | Ads encourage impulse buying.
🛍️ | shopaholic | مدمن تسوّق | My cousin is a shopaholic.
🏷️ | status symbol | رمز للمكانة الاجتماعية | Luxury cars are a status symbol.
💎 | luxury goods | السلع الفاخرة | Luxury goods are expensive.
👜 | designer label | ماركة مصمم | That bag has a designer label.
🔁 | fast fashion | الأزياء السريعة | Fast fashion creates a lot of waste.
🧵 | counterfeit | مقلّد، مزيّف | Don't buy counterfeit goods.
🏷️ | own brand | علامة المتجر الخاصة | Own brand products are cheaper.
💲 | price war | حرب الأسعار | The supermarkets are in a price war.
📈 | market share | الحصة السوقية | They're losing market share.
🏆 | market leader | الرائد في السوق | They're the market leader in phones.
🔁 | brand awareness | الوعي بالعلامة | The campaign raised brand awareness.
❤️ | loyal customers | عملاء أوفياء | The shop has many loyal customers.
📊 | market research | أبحاث السوق | Market research showed what people wanted.
🧑‍🤝‍🧑 | focus group | مجموعة تركيز | They tested the ad on a focus group.
🧾 | survey data | بيانات الاستبيان | The survey data was clear.
🎯 | demographic | فئة سكانية | The ad targets a young demographic.
👵 | older generation | الجيل الأكبر | The older generation prefers TV ads.
🧒 | children's advertising | الإعلانات الموجهة للأطفال | Children's advertising should be limited.
🍬 | junk food advertising | إعلانات الوجبات السريعة | Junk food advertising is banned at some times.
🚫 | regulate | ينظّم (بقانون) | The government should regulate advertising.
📜 | regulation | تنظيم، لائحة | A new regulation protects children.
🧑‍⚖️ | watchdog | جهة رقابية | The consumer watchdog fined the company.
⚠️ | backlash | ردّة فعل غاضبة | The ad caused a public backlash.
🔁 | withdraw | يسحب | They had to withdraw the ad.
📦 | packaging | التغليف | The packaging is beautiful.
♻️ | eco-label | ملصق بيئي | Look for the eco-label.
🌿 | greenwashing | الغسل الأخضر (ادعاء صداقة البيئة) | Some ads are pure greenwashing.
🧑‍🤝‍🧑 | ethical | أخلاقي | I try to buy ethical products.
🏭 | mass-produced | منتَج بكميات كبيرة | Mass-produced clothes are cheap.
🧵 | handmade | مصنوع يدويًا | Handmade goods cost more.
🛒 | minimalism | البساطة (الحد الأدنى من الممتلكات) | Minimalism is about owning less.
🧺 | possessions | الممتلكات | I want fewer possessions.
♻️ | second-hand market | سوق المستعمل | The second-hand market is growing.
🔁 | resell | يعيد البيع | You can resell clothes online.
🧑‍💻 | online marketplace | سوق إلكتروني | I sold my bike on an online marketplace.
⭐ | product review | مراجعة منتج | Read every product review first.
🤖 | fake review | تقييم مزيّف | That five-star rating is a fake review.
🎯 | catchy | جذّاب، يعلق في الذهن | The slogan is very catchy.
😂 | humorous | فكاهي | It was a humorous ad.
😢 | emotional appeal | الاستمالة العاطفية | The ad uses emotional appeal.
🧠 | subliminal | لا شعوري | Is subliminal advertising real?
🎨 | eye-catching | لافت للنظر | The packaging is eye-catching.
🗣️ | word of mouth | التوصية الشفهية | Word of mouth is the best advertising.
🔄 | overnight success | نجاح بين ليلة وضحاها | The ad was an overnight success.
💰 | marketing budget | ميزانية التسويق | They doubled their marketing budget.
📊 | return on investment | العائد على الاستثمار | What's the return on investment?
🏭 | manufacturer | الشركة المصنّعة | Contact the manufacturer.
🛒 | retailer | بائع التجزئة | The retailer offered a refund.
🏪 | wholesaler | تاجر الجملة | A wholesaler sells in bulk.
📦 | in bulk | بالجملة | It's cheaper to buy in bulk.
💳 | loyalty scheme | برنامج الولاء | Join the loyalty scheme for points.
💸 | cashback | استرداد نقدي | I got 5% cashback.
🧾 | subscription model | نموذج الاشتراك | Many apps use a subscription model.
🔁 | latest model | أحدث طراز | They want you to buy the latest model every year.
⏳ | planned obsolescence | التقادم المخطط | Planned obsolescence makes phones old fast.
🧠 | if I hadn't | لو لم أكن | If I hadn't seen the ad, I wouldn't have this phone now.
🤔 | would be | لكان (الآن) | If I had saved, I would be rich now.
""",
partners="""
an advertising campaign | حملة إعلانية
brand loyalty | الولاء للعلامة
impulse buying | الشراء الاندفاعي
read the small print | يقرأ الشروط بالخط الصغير
a status symbol | رمز للمكانة
fast fashion | الأزياء السريعة
word of mouth | التوصية الشفهية
for a limited time only | لفترة محدودة فقط
"""
,
grammar=dict(title="Mixed conditionals", ar="-",
en="Mixed conditionals connect different times. Past condition → present result: If I had saved money (past), I would be rich now (present). Present condition → past result: If I weren't so busy (generally), I would have gone to the sale (yesterday). Use had + past participle for the past part, and would + verb for the present part.",
rows=[("Past → present", "If + had + p.p., would + verb", "If I hadn't bought it, I'd have more money now."), ("Present → past", "If + past simple, would have + p.p.", "If I were careful, I wouldn't have fallen for the ad."),
      ("Negative", "If I hadn't…, I wouldn't…", "If I hadn't seen the ad, I wouldn't own this."), ("Question", "What would you do now if…had…?", "Where would you be now if you hadn't moved?")],
practice="""
If I ___ (save) more money, I would be rich now. | had saved
If I hadn't seen the ad, I ___ own this phone now. | wouldn't
If she ___ so impulsive, she wouldn't have bought it. | weren't
If they had read the small print, they ___ be in debt now. | wouldn't
If I were taller, I would ___ (join) the basketball team last year. | have joined
If I ___ (not buy) that car, I'd have more money now. | hadn't bought
If he were more careful, he ___ (not lose) his wallet yesterday. | wouldn't have lost
If we had booked earlier, we ___ be on the beach now. | would
"""),
say="""
Ads play on our fear of missing out. | -
If I hadn't bought that car, I wouldn't be in debt now. | -
Always read the small print before you sign. | -
Fast fashion is cheap, but it creates a lot of waste. | -
Word of mouth is still the best advertising. | -
Some green ads are pure greenwashing. | -
""",
dialog="""
A | Why did you buy that watch? You already have two! | -
B | There was a flash sale, for a limited time only. | -
A | Classic impulse buying. They got you. | -
B | I know. If I hadn't seen the ad, I'd have more money now. | -
A | And if you weren't so easily persuaded, you wouldn't have clicked on it! | -
B | Fair point. I'm unsubscribing from their mailing list right now. | -
""",
talk=[("What ad do you remember? Why?", "-", "I remember an ad for ___. It was ___."),
      ("Are you an impulse buyer?", "-", "Sometimes. If I hadn't ___, I would ___ now."),
      ("Should advertising to children be banned?", "-", "I think it should be ___ because ___."),
      ("Is consumerism good or bad for society?", "-", "It creates ___, but it also causes ___.")],
challenge=("Talk for 60 seconds about advertising: how ads persuade us, a purchase you regret and how your life would be different now if you hadn't made it.", "-"),
speaking=dict(
    part1=["Do you pay attention to advertisements?", "What kind of ads do you see most?",
           "Have you ever bought something because of an ad?", "Do you like shopping online?"],
    part2=dict(topic="Describe an advertisement that you remember well.",
               points=["what it advertised", "where you saw it", "what happened in it", "and explain why you remember it"]),
    part3=["How does advertising influence young people?", "Should there be more rules about advertising?",
           "Is it possible to live without being affected by advertising?"])),

# ─────────────────────────────────────────────── 8
dict(id="sleep", icon="😴", title="Sleep and health", ar="النوم والصحة",
goals=[("I can talk about sleep, stress and health in detail.", "-"),
       ("I can explain results: so tired that, such a long day that, so much… that.", "-"),
       ("I can give advice on healthy routines.", "-")],
words="""
😴 | sleep deprivation | الحرمان من النوم | Sleep deprivation affects your memory.
🛌 | sleep-deprived | محروم من النوم | New parents are often sleep-deprived.
🌙 | body clock | الساعة البيولوجية | Shift work upsets your body clock.
⏰ | circadian rhythm | الإيقاع اليومي للجسم | Light controls your circadian rhythm.
🛌 | sleep quality | جودة النوم | Screens reduce sleep quality.
🧠 | deep sleep | النوم العميق | Deep sleep helps the body repair.
💭 | REM sleep | نوم حركة العين السريعة | We dream during REM sleep.
🛌 | siesta | قيلولة الظهيرة | Many people have a siesta in summer.
😪 | sluggish | خامل، بطيء | I feel sluggish after lunch.
😵 | groggy | مترنّح، مشوّش (بعد النوم) | I feel groggy in the morning.
🥱 | worn out | منهك | I'm completely worn out.
😴 | fatigue | الإرهاق | Fatigue is a common symptom.
🌃 | sleep disorder | اضطراب النوم | Insomnia is a common sleep disorder.
😮‍💨 | snore | يشخر | My brother can snore very loudly.
🫁 | sleep apnoea | انقطاع النفس أثناء النوم | Sleep apnoea can be dangerous.
💭 | nightmare | كابوس | I had a nightmare last night.
🌙 | sleepwalk | يمشي أثناء النوم | He used to sleepwalk as a child.
🛏️ | toss and turn | يتقلّب في الفراش | I tossed and turned all night. I often toss and turn.
😩 | wide awake | مستيقظ تمامًا | At 2 a.m. I was wide awake.
⏰ | bedtime routine | روتين قبل النوم | A bedtime routine helps children sleep.
📵 | screen curfew | حظر الشاشات (قبل النوم) | We have a screen curfew at ten.
☕ | stimulant | منبّه | Caffeine is a stimulant.
🫖 | decaf | منزوع الكافيين | I drink decaf in the evening.
🧘 | unwind | يسترخي | I read to unwind.
🛁 | wind down | يهدأ تدريجيًا | Wind down an hour before bed.
🌡️ | room temperature | درجة حرارة الغرفة | Keep the room temperature cool.
🌑 | blackout curtains | ستائر معتمة | Blackout curtains help me sleep.
🎧 | white noise | الضوضاء البيضاء | White noise helps babies sleep.
⌚ | sleep tracker | متتبّع النوم | My sleep tracker says I slept six hours.
📊 | sleep cycle | دورة النوم | A sleep cycle lasts about 90 minutes.
🧠 | mental wellbeing | الصحة النفسية | Sleep is vital for mental wellbeing.
😰 | chronic stress | الإجهاد المزمن | Chronic stress harms the heart.
🧬 | cortisol | الكورتيزول (هرمون التوتر) | Stress raises cortisol levels.
🛡️ | immune system | جهاز المناعة | Sleep strengthens the immune system.
🩺 | heart rate | معدّل ضربات القلب | Exercise raises your heart rate.
⚖️ | weight gain | زيادة الوزن | Lack of sleep can cause weight gain.
🧠 | mood swings | تقلّبات المزاج | Tiredness causes mood swings.
😟 | irritable | سريع الانفعال | I'm irritable when I'm tired.
🎯 | alertness | اليقظة | Coffee increases alertness.
🚗 | drowsy driving | القيادة مع النعاس | Drowsy driving causes accidents.
🧑‍⚕️ | sleep specialist | أخصائي النوم | She saw a sleep specialist.
💊 | sleeping pill | حبة منوّمة | A sleeping pill isn't a long-term solution.
🌿 | herbal remedy | علاج عشبي | Chamomile is a herbal remedy.
🧘 | breathing exercise | تمرين تنفّس | Try a breathing exercise before bed.
🧠 | mindfulness | اليقظة الذهنية | Mindfulness reduces stress.
🩺 | preventive care | الرعاية الوقائية | Preventive care saves lives.
🧑‍⚕️ | general practitioner | طبيب عام | See a general practitioner first.
📋 | medical history | التاريخ المرضي | The doctor asked about my medical history.
🧾 | diagnosis | تشخيص | The diagnosis was clear.
💊 | treatment | علاج | The treatment worked well.
🔁 | side effect | أثر جانبي | Drowsiness is a common side effect.
🩹 | recovery | تعافٍ | Recovery takes time.
⚠️ | risk factor | عامل خطر | Smoking is a major risk factor.
🧬 | hereditary | وراثي | The condition is hereditary.
🧓 | life expectancy | متوسط العمر المتوقع | Life expectancy has risen.
💪 | physical fitness | اللياقة البدنية | Physical fitness improves sleep.
🏃 | sedentary lifestyle | نمط حياة خامل | A sedentary lifestyle is unhealthy.
🧘 | relaxation technique | تقنية استرخاء | Learn a relaxation technique.
🌞 | daylight | ضوء النهار | Get daylight in the morning.
🔋 | recharge | يجدّد نشاطه | Weekends help me recharge.
🧠 | mental exhaustion | الإنهاك الذهني | Long hours led to mental exhaustion.
⏰ | shift work | العمل بنظام الورديات | Shift work disrupts sleep.
✈️ | jet-lagged | متأثر بفارق التوقيت | I'm still jet-lagged.
🛌 | lie-in | النوم لوقت متأخر صباحًا | I love a lie-in on Friday.
⏰ | snooze button | زر الغفوة | I always press the snooze button.
🐦 | early bird | من يستيقظ مبكرًا | My father is an early bird.
🦉 | late riser | من يستيقظ متأخرًا | I'm a late riser.
💤 | catch up on sleep | يعوّض النوم | I catch up on sleep at the weekend.
🧠 | well-rested | مرتاح، أخذ كفايته من النوم | I feel well-rested today.
🔄 | restless | قلِق، لا يستقر | I had a restless night.
😌 | soundly | بعمق (النوم) | The baby slept soundly.
🧸 | sleep like a log | ينام كالقتيل | After the hike, I sleep like a log.
👀 | sleep a wink | يغمض جفنه (في النفي) | I couldn't sleep a wink.
😪 | nod off | يغفو | Try not to nod off in class.
🌙 | pull an all-nighter | يسهر الليل كله | Some students pull an all-nighter before exams.
⚡ | wired | مستثار لا يستطيع النوم | Coffee makes me wired.
🏥 | night shift | المناوبة الليلية | Nurses often work the night shift.
""",
partners="""
sleep deprivation | الحرمان من النوم
toss and turn | يتقلّب في الفراش
wind down before bed | يهدأ قبل النوم
catch up on sleep | يعوّض النوم
sleep like a log | ينام نومًا عميقًا
press the snooze button | يضغط زر الغفوة
boost the immune system | يقوّي جهاز المناعة
a sedentary lifestyle | نمط حياة خامل
"""
,
grammar=dict(title="Results: so … that, such … that", ar="-",
en="Use so + adjective or adverb + that to show a result: I was so tired that I fell asleep on the sofa. Use such + (a) + adjective + noun + that: It was such a long day that I went to bed at nine. With amounts, use so much / so many / so little / so few + noun: I had so much coffee that I couldn't sleep. In speech, that is often left out: I was so tired I couldn't think.",
rows=[("Adjective", "so + adjective + that", "I was so tired that I slept for ten hours."), ("Noun", "such (a) + adjective + noun + that", "It was such a noisy night that I barely slept."),
      ("Amount", "so much / so many + noun + that", "I had so much caffeine that I couldn't sleep."), ("Adverb", "so + adverb + that", "She slept so soundly that she missed her alarm.")],
practice="""
I was ___ tired that I fell asleep at my desk. | so
It was ___ a long day that I went to bed at nine. | such
I drank so ___ coffee that I couldn't sleep. | much
There were so ___ mosquitoes that I didn't sleep a wink. | many
She slept ___ soundly that she didn't hear the alarm. | so
The film was ___ boring that I nodded off. | so
It was ___ comfortable bed that I slept for ten hours. | such a
I had so ___ sleep that I could hardly think. (a small amount) | little
"""),
say="""
Sleep deprivation affects your mood, memory and immune system. | -
I was so tired that I fell asleep on the sofa. | -
It was such a noisy night that I hardly slept. | -
I had so much coffee that I tossed and turned until three. | -
Wind down an hour before bed, and keep your phone out of the bedroom. | -
I slept like a log last night, so I feel well-rested today. | -
""",
dialog="""
A | You look exhausted. Didn't you sleep? | -
B | Not a wink. I was so wired that I scrolled on my phone until three. | -
A | You need a screen curfew. I stopped using my phone after ten, and it changed everything. | -
B | It's such a hard habit to break, though. | -
A | Try a breathing exercise instead. And if it goes on, see a sleep specialist. | -
B | You're right. I'm so tired that I'll try anything. | -
""",
talk=[("How well do you usually sleep?", "-", "I usually sleep ___. When I'm stressed, ___."),
      ("What's your bedtime routine?", "-", "Before bed, I ___."),
      ("Describe a night when you couldn't sleep.", "-", "It was such a ___ night that ___."),
      ("Would you rather work early or late? Why?", "-", "I'd rather ___ because ___.")],
challenge=("Talk for 60 seconds about a night when you slept very badly or very well. Use so … that and such … that at least three times.", "-"),
speaking=dict(
    part1=["How many hours do you usually sleep?", "Do you ever have a nap during the day?",
           "Are you a morning person or a night person?", "What do you do when you can't sleep?"],
    part2=dict(topic="Describe a time when you felt very tired.",
               points=["when it was", "why you were so tired", "what you did about it", "and explain how it affected your day"]),
    part3=["Why do so many people not get enough sleep?", "Should companies care about their staff's health?",
           "Is modern technology bad for our health?"])),
# ─────────────────────────────────────────────── 9
dict(id="fairness", icon="⚖️", title="Fairness and rules", ar="العدالة والأنظمة",
goals=[("I can discuss fairness, rules and justice in society.", "-"),
       ("I can talk about past obligation: had to, didn't need to, needn't have.", "-"),
       ("I can argue whether a rule is fair.", "-")],
words="""
⚖️ | fairness | العدالة، الإنصاف | Fairness matters in every team.
⚖️ | justice | العدل، القضاء | Everyone deserves justice.
🙅 | injustice | الظلم | They fought against injustice.
🧑‍⚖️ | equal rights | المساواة في الحقوق | Equal rights are basic human rights.
↔️ | inequality | عدم المساواة | Income inequality is growing.
🧑‍🤝‍🧑 | equal opportunities | تكافؤ الفرص | Everyone should have equal opportunities.
🎯 | merit-based | قائم على الجدارة | Promotion should be merit-based.
🤝 | favouritism | المحاباة | There's a lot of favouritism in that office.
🧑‍🤝‍🧑 | nepotism | المحسوبية | Nepotism is unfair to other applicants.
💸 | bribe | رشوة | He tried to give the officer a bribe.
🧾 | transparency | الشفافية | Transparency builds trust.
🔍 | transparent | شفّاف | The process must be transparent.
📜 | code of conduct | مدوّنة السلوك | Every employee must follow the code of conduct.
📋 | safety rules | قواعد السلامة | Follow the safety rules.
🚫 | prohibit | يحظر | New rules prohibit smoking in restaurants.
✅ | authorise | يأذن رسميًا | Only managers can authorise refunds.
🙋 | entitled to | يحق له | You're entitled to a refund.
🧾 | eligible | مؤهّل، يستحق | Are you eligible for the scholarship?
🚫 | ineligible | غير مؤهّل | He was ineligible because of his age.
📏 | criteria | معايير | What are the criteria for selection?
🔁 | exemption | إعفاء | Students get an exemption from the fee.
⚠️ | sanction | عقوبة رسمية | The sanction was a fine.
💰 | parking ticket | مخالفة وقوف | I got a parking ticket.
🚔 | enforce | يطبّق (القانون) | The police enforce the speed limit.
🧑‍⚖️ | enforcement | التطبيق | Enforcement of the rule is weak.
🗳️ | comply with | يمتثل لـ | All shops must comply with the new rules.
🙅 | violate | يخالف | Don't violate the contract.
🧾 | violation | مخالفة | It's a violation of the rules.
🧑‍⚖️ | court | محكمة | The case went to court.
🧑‍⚖️ | jury | هيئة المحلّفين | The jury reached a decision.
👨‍⚖️ | legal advice | استشارة قانونية | Get legal advice first.
🧾 | verdict | حكم | The verdict was "not guilty".
🙋 | guilty | مذنب | He was found guilty.
😇 | innocent | بريء | She was innocent.
🔒 | sentence | يحكم على، حكم | He was sentenced to two years. The sentence was fair.
📜 | appeal | يستأنف | They decided to appeal.
🧑‍🤝‍🧑 | witness statement | إفادة الشاهد | The witness statement was important.
🔎 | proof | إثبات | There wasn't enough proof.
🗣️ | testify | يدلي بشهادته | She agreed to testify.
⚖️ | legal system | النظام القانوني | Every country has a different legal system.
📜 | legislation | التشريعات | New legislation protects workers.
🏛️ | parliament | البرلمان | Parliament passed the law.
✍️ | pass a law | يقرّ قانونًا | They want to pass a law on plastic.
🔄 | amend | يعدّل | They amended the law last year. They plan to amend it again.
❌ | abolish | يلغي | They plan to abolish the tax.
🧑‍⚖️ | human rights | حقوق الإنسان | Human rights are universal.
🗣️ | freedom of speech | حرية التعبير | Freedom of speech has limits.
🔒 | civil rights | الحقوق المدنية | The civil rights movement changed America.
🧑‍🤝‍🧑 | discrimination | التمييز | Discrimination at work is illegal.
🚫 | discriminate | يميّز ضد | You can't discriminate because of age.
🙅 | prejudice | تحيّز مسبق | Prejudice comes from ignorance.
🧠 | stereotype | صورة نمطية | That's just a stereotype.
🧑‍🦽 | disability | إعاقة | People with a disability need access.
🧑‍🤝‍🧑 | minority | أقلية | Minorities need protection. Every minority has rights.
👥 | majority | أغلبية | The majority voted yes.
🗳️ | vote | يصوّت | Everyone over 18 can vote.
🧾 | referendum | استفتاء | There was a referendum on the change.
🏛️ | democracy | الديمقراطية | Democracy means the people decide.
🧑‍💼 | authority | سلطة | The authority closed the shop.
👮 | the authorities | السلطات | The authorities warned people to stay inside.
🧑‍🏫 | discipline | الانضباط | Schools need discipline.
😠 | corporal punishment | العقاب البدني | Corporal punishment is banned in schools.
🙏 | reward | يكافئ | Reward good behaviour.
🎯 | deterrent | رادع | High fines are a deterrent.
🔁 | reoffend | يعاود ارتكاب الجريمة | Many prisoners reoffend.
🧑‍🏫 | rehabilitation | إعادة التأهيل | Rehabilitation reduces crime.
🏢 | community service | خدمة المجتمع | He did 100 hours of community service.
🔒 | prison | سجن | Prison isn't always the answer.
🧾 | criminal record | سجل جنائي | He has a criminal record.
🧑‍🤝‍🧑 | social contract | العقد الاجتماعي | Rules are part of the social contract.
🤝 | consensus | إجماع | We reached a consensus.
🗣️ | debate | نقاش | There's a debate about the new rule.
🧠 | controversial | مثير للجدل | It's a controversial law.
😠 | outrageous | فاضح، مشين | That decision is outrageous.
👍 | justified | مبرّر | The rule is fully justified.
❌ | unjustified | غير مبرّر | The fine was unjustified.
🙄 | arbitrary | اعتباطي | The rules seem arbitrary.
📏 | uniformly | بشكل موحّد | Rules must be applied uniformly.
🧑‍⚖️ | unbiased | غير متحيّز | Judges must be unbiased.
🗣️ | speak out | يجهر برأيه | She spoke out against the rule. You should speak out too.
✊ | stand up for | يدافع عن | Stand up for what's right.
🔒 | loophole | ثغرة | They used a loophole to pay less tax.
🧾 | tax evasion | التهرّب الضريبي | Tax evasion is a crime.
🎓 | academic integrity | النزاهة الأكاديمية | Academic integrity means no cheating.
📝 | plagiarism | السرقة الأدبية | Plagiarism is taken very seriously.
🙋 | accountable | مسؤول، محاسَب | Leaders must be accountable.
🗂️ | had to | اضطر إلى | We had to wear a uniform.
🤷 | didn't have to | لم يكن مضطرًا | We didn't have to pay.
🙃 | didn't need to | لم يكن بحاجة إلى | I didn't need to bring my passport, so I left it at home.
🤦 | needn't have | لم يكن من الضروري أن (لكنه فعل) | You needn't have brought food. There was plenty.
⚠️ | ought to have | كان ينبغي أن | They ought to have warned us.
🚫 | weren't allowed to | لم يكن مسموحًا لهم | We weren't allowed to use phones at school.
✔️ | were supposed to | كان من المفترض أن | We were supposed to arrive at eight.
""",
partners="""
equal opportunities | تكافؤ الفرص
comply with the rules | يمتثل للقوانين
break the law | يخالف القانون
be entitled to | يحق له
a code of conduct | مدوّنة سلوك
pass a law | يقرّ قانونًا
stand up for your rights | يدافع عن حقوقه
a controversial decision | قرار مثير للجدل
"""
,
grammar=dict(title="Past obligation: had to, didn't need to, needn't have", ar="-",
en="had to = it was necessary: We had to wear a uniform. didn't have to / didn't need to = it wasn't necessary (and we probably didn't do it): We didn't need to pay. needn't have + past participle = we did it, but it wasn't necessary: You needn't have brought food. should have = it was the right thing but it didn't happen. was / were supposed to = it was expected or planned.",
rows=[("Necessary", "had to + verb", "I had to show my ID."), ("Not necessary", "didn't have to / didn't need to", "We didn't need to book."),
      ("Done but unnecessary", "needn't have + past participle", "You needn't have worried."), ("Expected", "was / were supposed to + verb", "He was supposed to call.")],
practice="""
At my school, we ___ to wear a uniform. | had
You ___ have brought a gift. It was very kind, but not necessary. | needn't
The museum was free, so we didn't ___ to pay. | need
They ___ have told us about the new rule. We didn't know. | should
We were ___ to arrive at eight, but we were late. | supposed
We ___ to show our ID at the entrance. It was the rule. | had
Students weren't ___ to use phones in class. | allowed
You ___ have paid. The tickets were free. (unnecessary) | needn't
"""),
say="""
Everyone should have equal opportunities, whatever their background. | -
At my school we had to wear a uniform, and we weren't allowed to use phones. | -
You needn't have paid. The entrance was free. | -
The rule seems arbitrary, and it isn't applied in a consistent way. | -
High fines can be a deterrent, but rehabilitation reduces crime. | -
Leaders must be transparent and accountable. | -
""",
dialog="""
A | Did you hear about the new parking fines? 500 riyals! | -
B | That's outrageous. I got one yesterday, and I was only there for five minutes. | -
A | Didn't you see the sign? | -
B | There wasn't one! They should have put up a sign before they started fining people. | -
A | You could appeal. You're entitled to. | -
B | I will. I had to pay it to avoid more charges, but I'll stand up for my rights. | -
""",
talk=[("What rules did you have to follow as a child?", "-", "I had to ___, but I didn't have to ___."),
      ("Describe a rule you think is unfair.", "-", "I think ___ is unfair because ___."),
      ("Have you ever done something you needn't have done?", "-", "Yes, I ___. I needn't have ___."),
      ("Are punishments or rewards more effective?", "-", "I believe ___ because ___.")],
challenge=("Talk for 60 seconds about fairness: describe a rule from your school or work, what you had to do, and whether it was fair.", "-"),
speaking=dict(
    part1=["Were there many rules at your school?", "Do you always follow rules?",
           "What rule would you like to change?", "Who taught you the difference between right and wrong?"],
    part2=dict(topic="Describe a time when something unfair happened to you or someone you know.",
               points=["what happened", "who was involved", "what you did about it", "and explain why you felt it was unfair"]),
    part3=["Why do some people break rules?", "Is prison the best way to deal with crime?",
           "How can a society make sure everyone is treated fairly?"])),

# ─────────────────────────────────────────────── 10
dict(id="innovation", icon="💡", title="Innovation and design", ar="الابتكار والتصميم",
goals=[("I can describe products, design and the innovation process.", "-"),
       ("I can use advanced relative clauses: whose, whom, in which, and reduced clauses.", "-"),
       ("I can explain how an idea becomes a product.", "-")],
words="""
💡 | innovative | مبتكر | It's an innovative design.
🧠 | ingenious | عبقري، بارع | What an ingenious idea!
🎨 | design thinking | التفكير التصميمي | Design thinking starts with the user.
👤 | user experience | تجربة المستخدم | The app has a great user experience.
🖱️ | user interface | واجهة المستخدم | The user interface is simple.
🧑‍🤝‍🧑 | end user | المستخدم النهائي | Think about the end user.
🎯 | user-centred | يتمحور حول المستخدم | We use a user-centred approach.
📐 | prototype | نموذج أولي | They built a prototype in a week.
🧪 | prototyping | صنع النماذج الأولية | Rapid prototyping saves time.
🔁 | iterate | يكرّر ويحسّن | We iterate until it works.
🔁 | iteration | تكرار (نسخة محسّنة) | This is the fifth iteration.
🧪 | trial run | تجربة أولية | We did a trial run last week.
📝 | specification | مواصفات | Check the specification before you buy.
🧩 | feature | ميزة | The phone has a new feature.
⚙️ | functionality | الوظائف | The app has limited functionality.
🛠️ | functional | عملي، يؤدي وظيفته | The design is simple and functional.
✨ | aesthetic | جمالي | The building has an aesthetic appeal.
🎨 | sleek | أنيق وانسيابي | It has a sleek design.
🪶 | lightweight | خفيف الوزن | The laptop is lightweight.
💪 | durable | متين | The case is very durable.
🧱 | robust | قوي، متين | It's a robust system.
🔋 | energy-efficient | موفّر للطاقة | Buy energy-efficient appliances.
♻️ | recyclable | قابل لإعادة التدوير | The packaging is recyclable.
🧰 | modular | معياري، قابل للتركيب | The furniture is modular.
📏 | ergonomic | مريح للاستخدام | It's an ergonomic chair.
🧑‍🦽 | inclusive design | التصميم الشامل | Inclusive design helps everyone.
🎯 | intuitive | سهل الفهم بديهيًا | The controls are intuitive.
😵 | clunky | ثقيل وغير عملي | The old version was clunky.
🧠 | cutting-edge | متطوّر جدًا | It uses cutting-edge technology.
🚀 | state-of-the-art | أحدث ما توصّل إليه | It's a state-of-the-art lab.
🕰️ | obsolete | متقادم، عفا عليه الزمن | Fax machines are obsolete.
🔄 | disruptive | مزعزع (للسوق) | It's a disruptive technology.
🏭 | mass production | الإنتاج الضخم | Mass production lowers costs.
🖨️ | 3D printing | الطباعة ثلاثية الأبعاد | 3D printing is changing manufacturing.
🧑‍🔬 | research and development | البحث والتطوير | They spend a lot on research and development.
💰 | funding | تمويل | The project got government funding.
🏦 | investor | مستثمر | We're looking for an investor.
💡 | pitch | يعرض (فكرة على مستثمرين) | She pitched her idea to investors. You have two minutes to pitch.
🏆 | innovation award | جائزة الابتكار | They won an innovation award.
🧑‍💼 | founder | مؤسّس | The founder is only 24.
🚀 | product launch | إطلاق منتج | The product launch is next month.
📈 | market demand | الطلب في السوق | There's strong market demand.
🧩 | gap in the market | فجوة في السوق | They found a gap in the market.
🧑‍🤝‍🧑 | target user | المستخدم المستهدف | Who is the target user?
🔍 | pain point | مشكلة يعاني منها العميل | What's the customer's pain point?
💬 | user feedback | آراء المستخدمين | We changed it after user feedback.
🧪 | beta version | النسخة التجريبية | Try the beta version.
🐞 | bug | خلل برمجي | There's a bug in the app.
🔧 | troubleshoot | يحدّد الأعطال ويحلّها | Can you troubleshoot the problem?
🔒 | intellectual property | الملكية الفكرية | Protect your intellectual property.
📜 | copyright | حقوق النشر | The design is protected by copyright.
🔐 | trademark | علامة تجارية مسجّلة | The name is a registered trademark.
🧑‍🎨 | industrial design | التصميم الصناعي | She studied industrial design.
🏛️ | architecture | العمارة | Islamic architecture is beautiful.
🏗️ | blueprint | مخطّط | Look at the blueprint.
📐 | sketch | رسم مبدئي | I made a quick sketch.
🖥️ | computer-aided design | التصميم بمساعدة الحاسوب | Engineers use computer-aided design.
🎨 | colour scheme | مجموعة الألوان | I like the colour scheme.
🔤 | typography | فن الخط والطباعة | The typography is clean.
🖼️ | minimalist | بسيط (أسلوب) | It has a minimalist style.
🏺 | traditional craft | حرفة تقليدية | They mix traditional craft with modern design.
🧵 | textile | منسوجات | Saudi textile design is very colourful.
🌿 | biomimicry | محاكاة الطبيعة في التصميم | Biomimicry copies ideas from nature.
🧠 | lateral thinking | التفكير الجانبي | Lateral thinking solves hard problems.
💡 | eureka moment | لحظة الاكتشاف | I had a eureka moment in the shower.
🔄 | think outside the box | يفكّر خارج الصندوق | We need to think outside the box.
🧩 | trial-and-error | التجربة والخطأ | It was a trial-and-error process.
🚧 | hurdle | عقبة | Every inventor faces a hurdle.
❌ | flop | فشل ذريع | The product was a flop.
🏆 | game changer | نقطة تحوّل كبرى | Smartphones were a game changer.
🌍 | widespread | واسع الانتشار | The technology is now widespread.
🧑‍🤝‍🧑 | early adopter | من أوائل المتبنّين | He's always an early adopter.
📈 | catch on | يلقى رواجًا | Will electric scooters catch on here?
🔮 | futuristic | مستقبلي | The car has a futuristic look.
🤖 | robotic arm | ذراع آلية | A robotic arm builds the cars.
🧠 | machine learning | تعلّم الآلة | Machine learning improves the app.
📱 | wearable | جهاز قابل للارتداء | Wearables track your health. A wearable can save lives.
🏠 | smart device | جهاز ذكي | The speaker is a smart device.
🔗 | Bluetooth | بلوتوث | Connect your phone by Bluetooth.
🌐 | open source | مفتوح المصدر | The software is open source.
🧑‍🤝‍🧑 | crowdfunding | التمويل الجماعي | They raised the money through crowdfunding.
⚖️ | trade-off | مفاضلة | There's a trade-off between price and quality.
💲 | cost-effective | فعّال من حيث التكلفة | It's a cost-effective solution.
🔧 | low-maintenance | قليل الحاجة للصيانة | The garden is low-maintenance.
⏳ | lifespan | العمر الافتراضي | The battery has a long lifespan.
🧑‍🔬 | pioneer | رائد | She was a pioneer in robotics.
🏅 | groundbreaking | رائد، غير مسبوق | It was groundbreaking research.
👤 | award-winning | حائز على جوائز | She's an award-winning designer.
🧑 | whom | الذي (مفعول به رسمي) | The engineer to whom I spoke was helpful.
📍 | in which | الذي فيه | This is the lab in which the robot was built.
🔗 | most of which | معظمها | They made ten prototypes, most of which failed.
🧩 | designed by | من تصميم | The building, designed by a local firm, won an award.
🚶 | using | باستخدام (جملة موصولة مختصرة) | People using the app love it.
""",
partners="""
build a prototype | يبني نموذجًا أوليًا
a gap in the market | فجوة في السوق
user-centred design | تصميم يتمحور حول المستخدم
think outside the box | يفكّر خارج الصندوق
a game changer | نقطة تحوّل كبرى
cutting-edge technology | تقنية متطوّرة جدًا
pitch an idea to investors | يعرض فكرة على مستثمرين
a trade-off between | مفاضلة بين
"""
,
grammar=dict(title="Advanced relative clauses", ar="-",
en="Use whose for possession: the designer whose app won. Use whom (formal) after a preposition: the engineer to whom I spoke. Put a preposition before which in formal English: the lab in which it was built. Use quantity + of which / whom: ten prototypes, most of which failed. Reduce relative clauses with a participle: People who use the app → People using the app. A building which was designed by… → A building designed by…",
rows=[("Possession", "whose + noun", "The team whose idea won got funding."), ("Formal", "preposition + whom / which", "The company for which she works is Saudi."),
      ("Quantity", "some / most / all + of which / whom", "We met twenty investors, three of whom said yes."), ("Reduced", "-ing / past participle", "Products made here are exported.")],
practice="""
She's the inventor ___ device won the award. | whose
This is the lab in ___ the robot was built. | which
We made five prototypes, most ___ which failed. | of
The engineer to ___ I spoke was very helpful. | whom
People ___ (use) the app say it's intuitive. | using
The app, ___ was launched last year, has a million users. | which
The designers, most of ___ are young, work remotely. | whom
This is the reason ___ we changed the design. | why
"""),
say="""
They found a gap in the market and built a prototype in a week. | -
The designer whose app won the competition is only twenty-four. | -
We tested ten versions, most of which failed. | -
Products designed with the user in mind are more successful. | -
There's always a trade-off between price and quality. | -
Smartphones were a game changer. | -
""",
dialog="""
A | How did your start-up begin? | -
B | We noticed a pain point: people whose parents were elderly couldn't monitor their health. | -
A | So you designed a wearable? | -
B | Exactly. We built a prototype, tested it with users and iterated many times. | -
A | Were there any setbacks? | -
B | Plenty! Our first version, designed in a hurry, was clunky. But user feedback helped us fix it. | -
""",
talk=[("Describe a product you think is well designed.", "-", "___ is well designed because ___."),
      ("What's an invention whose impact surprised you?", "-", "___, whose ___, changed ___."),
      ("What problem in your life needs a new product?", "-", "I'd like something that ___."),
      ("Is good design more about beauty or function?", "-", "I think ___ matters more because ___.")],
challenge=("Pitch a new product for 60 seconds: the problem, the users, the design, and why it would be a game changer.", "-"),
speaking=dict(
    part1=["What piece of technology do you use most?", "Do you like modern design?",
           "Have you ever designed or made something?", "Do you prefer new or old things?"],
    part2=dict(topic="Describe a product you think is very well designed.",
               points=["what the product is", "how you use it", "what makes its design good", "and explain how it has improved your life"]),
    part3=["Why do some new products succeed while others fail?", "Should governments invest in innovation?",
           "Is good design more important than low price?"])),
# ─────────────────────────────────────────────── 11
dict(id="global", icon="🌍", title="Global issues", ar="القضايا العالمية",
goals=[("I can discuss global problems such as poverty, conflict and health.", "-"),
       ("I can emphasise ideas with cleft sentences: What we need is… It's … that…", "-"),
       ("I can propose solutions and evaluate them.", "-")],
words="""
🌍 | global issue | قضية عالمية | Climate change is a global issue.
🧑‍🤝‍🧑 | developing country | دولة نامية | Every developing country needs clean water.
🏙️ | developed country | دولة متقدّمة | A developed country produces more waste.
💸 | poverty | الفقر | Millions live in poverty.
📉 | poverty line | خط الفقر | They live below the poverty line.
🍚 | hunger | الجوع | Hunger is still a global problem.
🥣 | malnutrition | سوء التغذية | Malnutrition affects children's growth.
🌾 | famine | مجاعة | The drought caused a famine.
💧 | clean water | المياه النظيفة | Clean water saves lives.
🚽 | sanitation | الصرف الصحي | Poor sanitation spreads disease.
🦠 | epidemic | وباء | There was an epidemic of cholera.
🌐 | pandemic | جائحة | The pandemic changed the world.
💉 | immunisation | التحصين | Immunisation protects children.
🏥 | healthcare system | نظام الرعاية الصحية | The healthcare system needs funding.
⏳ | infant mortality | وفيات الرضّع | Infant mortality has fallen.
🧑‍🎓 | access to education | الوصول إلى التعليم | Girls need access to education.
🔤 | illiteracy | الأمية | Illiteracy is falling worldwide.
⚔️ | conflict | نزاع | The conflict has lasted ten years.
🕊️ | peacekeeping | حفظ السلام | UN peacekeeping troops arrived.
🏠 | displaced | مهجَّر | Millions of people are displaced.
⛺ | refugee camp | مخيّم لاجئين | They live in a refugee camp.
🛂 | asylum | لجوء | He asked for asylum.
🤝 | humanitarian | إنساني | It's a humanitarian crisis.
🆘 | humanitarian aid | المساعدات الإنسانية | Humanitarian aid reached the area.
💰 | foreign aid | المساعدات الخارجية | Foreign aid helps build schools.
🏛️ | United Nations | الأمم المتحدة | The United Nations was founded in 1945.
🧑‍🤝‍🧑 | NGO | منظمة غير حكومية | An NGO runs the clinic.
🌍 | international cooperation | التعاون الدولي | It needs international cooperation.
🤝 | summit | قمة | World leaders met at the summit.
📜 | treaty | معاهدة | They signed a peace treaty.
🗳️ | sanctions | عقوبات (دولية) | The country faces sanctions.
💸 | debt relief | إعفاء الديون | Debt relief helps poor countries.
📈 | economic growth | النمو الاقتصادي | Economic growth creates jobs.
📉 | recession | ركود اقتصادي | The country is in recession.
💹 | inflation | التضخّم | Inflation pushed prices up.
🧑‍💼 | unemployment | البطالة | Unemployment is high among young people.
⚖️ | income gap | فجوة الدخل | The income gap is widening.
🏚️ | slum | حيّ فقير عشوائي | A billion people live in slums. The slum has no water.
🏗️ | sustainable development | التنمية المستدامة | Sustainable development protects the future.
🎯 | development goals | أهداف التنمية | The UN has 17 development goals.
🌡️ | climate crisis | أزمة المناخ | The climate crisis is getting worse.
🌊 | natural disaster | كارثة طبيعية | The earthquake was a natural disaster.
🌪️ | hurricane | إعصار | The hurricane destroyed thousands of homes.
🔥 | wildfire | حريق غابات | A wildfire destroyed the forest.
🏜️ | water scarcity | شُح المياه | Water scarcity affects the region.
🌾 | crop failure | فشل المحاصيل | Drought caused crop failure.
🛡️ | adaptability | القدرة على التكيّف | Communities need adaptability.
🧑‍🤝‍🧑 | vulnerable | معرّض للخطر، ضعيف | The elderly are the most vulnerable.
🧒 | child labour | عمالة الأطفال | Child labour is illegal.
⛓️ | exploitation | الاستغلال | Workers face exploitation.
🧑‍🏭 | sweatshop | مصنع استغلالي | Some clothes are made in sweatshops. A sweatshop pays very little.
⚖️ | fair trade | التجارة العادلة | Fair trade gives farmers a fair price.
🧑‍🌾 | smallholder | مزارع صغير | A smallholder grows food for the family.
🌍 | global trade | التجارة العالمية | Global trade has winners and losers.
🧑‍🤝‍🧑 | interconnected | مترابط | The world is interconnected.
💻 | digital divide | الفجوة الرقمية | The digital divide leaves people behind.
🔌 | access to electricity | الوصول إلى الكهرباء | Access to electricity changes lives.
🧑‍⚕️ | life-saving | منقذ للحياة | It's a life-saving vaccine.
💊 | affordable medicine | دواء بسعر معقول | Affordable medicine is a right.
🧠 | awareness campaign | حملة توعية | An awareness campaign started.
💬 | raise awareness | يرفع الوعي | We want to raise awareness of the problem.
✊ | activist | ناشط | She's a climate activist.
📢 | protest | احتجاج | There was a peaceful protest.
🗳️ | petition | عريضة | Sign the petition.
💪 | empower | يمكّن | Education can empower women.
🧑‍🤝‍🧑 | empowerment | التمكين | Women's empowerment is a priority.
🎓 | microfinance | التمويل الأصغر | Microfinance helps small businesses.
🧾 | bribery | الرشوة | Bribery slows development.
🏛️ | governance | الحوكمة | Good governance reduces poverty.
🔍 | root cause | السبب الجذري | Poverty is a root cause of conflict.
🌀 | vicious circle | حلقة مفرغة | Poverty is a vicious circle.
🔁 | long-term solution | حل طويل المدى | Aid isn't a long-term solution.
🩹 | quick fix | حل سريع (مؤقت) | There's no quick fix.
🎯 | tackle | يعالج، يتصدّى لـ | We must tackle poverty.
🛑 | combat | يكافح | They're working to combat malaria.
⬇️ | alleviate | يخفّف | Aid can alleviate suffering.
🧯 | eradicate | يقضي على | We could eradicate polio.
🌱 | prosperity | الرخاء | Trade brings prosperity.
🕊️ | stability | الاستقرار | Peace brings stability.
🧑‍🤝‍🧑 | solidarity | التضامن | We stand in solidarity with them.
💔 | suffering | المعاناة | The war caused great suffering.
🧑‍🤝‍🧑 | the international community | المجتمع الدولي | The international community must act.
📊 | statistics show | تُظهر الإحصاءات | Statistics show that poverty is falling.
🌍 | across the globe | في أنحاء العالم | Across the globe, hunger is falling.
🎯 | top priority | أولوية قصوى | Education should be a top priority.
💸 | allocate | يخصّص | Governments allocate money to health.
🏦 | World Bank | البنك الدولي | The World Bank funds projects.
🧠 | what we need is | ما نحتاجه هو | What we need is long-term investment.
💡 | the reason why | السبب في | The reason why aid fails is corruption.
🎯 | it is precisely | إنه بالتحديد | It is precisely education that changes lives.
🧭 | all we can do | كل ما يمكننا فعله | All we can do is help locally.
🔍 | the thing is | المشكلة هي | The thing is, aid doesn't always arrive.
""",
partners="""
live below the poverty line | يعيش تحت خط الفقر
a humanitarian crisis | أزمة إنسانية
raise awareness of | يرفع الوعي بـ
tackle the root causes | يعالج الأسباب الجذرية
a vicious circle | حلقة مفرغة
international cooperation | التعاون الدولي
there's no quick fix | لا يوجد حل سريع
the international community | المجتمع الدولي
"""
,
grammar=dict(title="Cleft sentences for emphasis", ar="-",
en="Cleft sentences put the important idea in focus. What + clause + is/was: What we need is investment. It is / was + focus + that / who: It is education that changes lives. It was the drought that caused the famine. The reason why … is … / The thing that … is … / All we can do is… These are very useful in IELTS speaking to show your main point.",
rows=[("What-cleft", "What + subject + verb + is…", "What worries me is the cost."), ("It-cleft", "It is / was + focus + that…", "It was the war that displaced them."),
      ("Reason", "The reason why … is (that)…", "The reason why aid fails is corruption."), ("All", "All + subject + verb + is…", "All we need is more time.")],
practice="""
___ we need is a long-term solution. | What
It ___ education that changes lives. | is
It was the drought ___ caused the famine. | that
The reason ___ people move is to find work. | why
___ we can do is raise awareness. | All
What the world needs ___ cooperation. | is
It was in 2015 ___ the goals were agreed. | that
It is the poorest countries ___ suffer most. | that / which
"""),
say="""
What we need is a long-term solution, not a quick fix. | -
It is education that breaks the vicious circle of poverty. | -
Millions of people live below the poverty line. | -
The reason why aid sometimes fails is corruption. | -
We must tackle the root causes, not just the effects. | -
The international community has to work together. | -
""",
dialog="""
A | Do you think foreign aid really works? | -
B | It helps in emergencies, but what really changes things is development. | -
A | What do you mean? | -
B | It's education and jobs that break the cycle. Aid alone is a quick fix. | -
A | So what should rich countries do? | -
B | What they should do is invest in schools and fair trade, and fight corruption. | -
""",
talk=[("What do you think is the biggest global issue?", "-", "What worries me most is ___."),
      ("How can ordinary people help?", "-", "All we can do is ___, but it makes a difference."),
      ("Why does poverty continue?", "-", "The reason why ___ is ___."),
      ("Should rich countries give more aid?", "-", "It is ___ that really helps, so ___.")],
challenge=("Talk for 60 seconds about one global issue: what causes it, what has been done, and what you think is really needed. Use What… is… and It is… that…", "-"),
speaking=dict(
    part1=["Do you follow international news?", "What global problem worries you most?",
           "Have you ever given to charity?", "Do young people in your country care about global issues?"],
    part2=dict(topic="Describe a global problem that you think is serious.",
               points=["what the problem is", "which countries it affects", "what is being done about it", "and explain why you think it is serious"]),
    part3=["Should rich countries help poor countries? How?", "Can individuals really make a difference to global problems?",
           "Which global problem will be solved first? Why?"])),

# ─────────────────────────────────────────────── 12
dict(id="mind", icon="🧩", title="The mind", ar="العقل والنفس",
goals=[("I can talk about personality, emotions and the mind.", "-"),
       ("I can organise longer answers with linking words: furthermore, consequently, in contrast.", "-"),
       ("I can give a well-structured answer in IELTS Speaking.", "-")],
words="""
🧠 | psychology | علم النفس | She studied psychology at university.
🧑‍⚕️ | psychologist | أخصائي نفسي | A psychologist can help with anxiety.
🧠 | mindset | طريقة التفكير | Change your mindset.
💭 | perception | الإدراك، التصوّر | Our perception of time changes with age.
🧩 | personality trait | سمة شخصية | Patience is a personality trait.
🙂 | introvert | انطوائي | I'm an introvert. I need time alone.
😄 | extrovert | منفتح، اجتماعي | Extroverts love parties. An extrovert gets energy from people.
🔁 | ambivert | بين الانطوائي والمنفتح | Most people are ambiverts. I'm an ambivert.
🧠 | emotional intelligence | الذكاء العاطفي | Emotional intelligence helps leaders.
💗 | self-esteem | تقدير الذات | Praise builds self-esteem.
💪 | self-confidence | الثقة بالنفس | She's full of self-confidence.
🪞 | self-aware | مدرك لذاته | He's very self-aware.
🧘 | self-control | ضبط النفس | Self-control is hard when you're angry.
🎯 | determination | العزيمة | Her determination is amazing.
🧗 | grit | العزيمة والإصرار | Grit pays off.
🌱 | optimism | التفاؤل | Optimism is good for your health.
🌧️ | pessimism | التشاؤم | His pessimism annoys everyone.
😟 | uneasy | غير مرتاح، قلق | I feel uneasy before exams.
😰 | panic attack | نوبة هلع | She had a panic attack.
😔 | depression | الاكتئاب | Depression is a serious illness.
🧠 | mental illness | المرض النفسي | Mental illness is nothing to be ashamed of.
🗣️ | stigma | وصمة | There's still a stigma around therapy.
🛋️ | therapy | العلاج النفسي | Therapy helped me a lot.
🧑‍⚕️ | counsellor | مستشار نفسي | The school has a counsellor.
💬 | counselling | الإرشاد النفسي | Free counselling is available.
🧘 | cope with | يتعامل مع | How do you cope with stress?
🛡️ | coping strategy | استراتيجية للتأقلم | Exercise is a good coping strategy.
😤 | frustration | الإحباط | I felt a lot of frustration.
😡 | resentment | الاستياء | Resentment damages relationships.
😳 | embarrassment | الإحراج | His face went red with embarrassment.
😔 | guilt | الشعور بالذنب | I felt guilt for days.
😮 | shame | الخجل، العار | There's no shame in asking for help.
🥰 | compassionate | رحيم، متعاطف | She's very compassionate.
🙏 | gratitude | الامتنان | Gratitude makes us happier.
😌 | contentment | القناعة، الرضا | Contentment is real happiness.
🎢 | emotional rollercoaster | تقلّبات عاطفية حادّة | The week was an emotional rollercoaster.
🧠 | overthink | يفرط في التفكير | I tend to overthink everything.
💭 | daydream | يحلم أحلام يقظة | I daydream in boring meetings.
🧠 | subconscious | العقل الباطن | Dreams come from the subconscious.
💤 | instinct | غريزة | Trust your instinct.
🎯 | gut feeling | إحساس داخلي | I had a gut feeling something was wrong.
🧩 | rational | عقلاني | Try to be rational.
❤️ | emotional | عاطفي | It was an emotional decision.
🧠 | logical thinking | التفكير المنطقي | Maths develops logical thinking.
🧩 | decision-making | اتخاذ القرار | Stress affects decision-making.
⚖️ | judgement | حكم، تقدير | Use your judgement.
🔀 | impulsive | مندفع | Don't be so impulsive.
🧘 | composed | رابط الجأش | She stayed composed under pressure.
😤 | hot-headed | سريع الغضب | He's a bit hot-headed.
😌 | even-tempered | هادئ الطباع | My father is even-tempered.
🌀 | temperament | المزاج، الطبع | She has a calm temperament.
🧬 | nature or nurture | الطبيعة أم التنشئة | Is personality nature or nurture?
🧒 | childhood experiences | تجارب الطفولة | Childhood experiences shape who we are.
🧬 | genes | الجينات | Some traits come from genes.
🔁 | habit loop | حلقة العادة | Every habit follows a habit loop.
🧠 | inner strength | القوة الداخلية | She has great inner strength.
🎯 | eager | متلهّف، متحمّس | I'm eager to change.
🙃 | procrastination | المماطلة | Procrastination is my worst habit.
🏁 | goal-setting | تحديد الأهداف | Goal-setting gives direction.
🔥 | passion | شغف | Follow your passion.
🌊 | in the zone | في قمة التركيز | When I paint, I'm in the zone.
🌊 | flow | حالة الانسياب (تركيز تام) | Athletes talk about being in flow.
🧘 | present moment | اللحظة الحالية | Focus on the present moment.
🪞 | look inward | يتأمّل في داخله | Sometimes you need to look inward.
🗒️ | journaling | كتابة اليوميات | Journaling helps me think clearly.
😴 | mental fatigue | الإجهاد الذهني | Mental fatigue makes us slower.
🔋 | recharge your batteries | يجدّد طاقته | Take a holiday to recharge your batteries.
🧠 | brain health | صحة الدماغ | Sleep is vital for brain health.
🧓 | cognitive decline | التدهور المعرفي | Reading may slow cognitive decline.
🧩 | brain teaser | لغز ذهني | A brain teaser keeps the mind active.
🧑‍🤝‍🧑 | social connection | التواصل الاجتماعي | Social connection is good for the mind.
😞 | loneliness | الوحدة | Loneliness is a public health issue.
🧠 | peace of mind | راحة البال | Nature gives me peace of mind.
🌳 | time in nature | الوقت في الطبيعة | Time in nature reduces stress.
🔍 | in other words | بعبارة أخرى | In other words, we need balance.
➕ | furthermore | علاوة على ذلك | Furthermore, it saves money.
➕ | moreover | فضلًا عن ذلك | Moreover, it's good for your health.
➕ | in addition | بالإضافة إلى ذلك | In addition, it improves sleep.
➡️ | consequently | وبالتالي | He didn't sleep. Consequently, he failed.
➡️ | as a result | نتيجةً لذلك | As a result, stress levels fell.
➡️ | therefore | لذلك | Therefore, we need more research.
↔️ | in contrast | في المقابل | In contrast, introverts prefer quiet.
↔️ | conversely | على العكس | Conversely, some people love crowds.
🎯 | for instance | على سبيل المثال | For instance, many people fear public speaking.
🎯 | such as | مثل | Activities such as yoga reduce stress.
🧭 | firstly | أولًا | Firstly, let's look at the causes.
🏁 | lastly | أخيرًا | Lastly, I'd like to add one more point.
🧾 | overall | بشكل عام | Overall, I think it's positive.
💬 | as far as I'm concerned | بالنسبة لي | As far as I'm concerned, health comes first.
""",
partners="""
emotional intelligence | الذكاء العاطفي
cope with stress | يتعامل مع التوتر
a gut feeling | إحساس داخلي
nature or nurture | الطبيعة أم التنشئة
recharge your batteries | يجدّد طاقته
step out of your comfort zone | يخرج من منطقة راحته
there's no shame in | لا عيب في
as far as I'm concerned | بالنسبة لي
"""
,
grammar=dict(title="Linking ideas in a longer answer", ar="-",
en="Organise long answers with linking words. Adding: furthermore, moreover, in addition. Result: consequently, as a result, therefore. Contrast: in contrast, however, on the contrary (= the opposite is true). Example: for instance, such as. Order: firstly, finally, overall. Most linkers go at the start of a sentence with a comma: Consequently, he failed. Use such as before a noun: activities such as yoga.",
rows=[("Adding", "Furthermore, / Moreover, / In addition,", "Moreover, it's free."), ("Result", "Consequently, / As a result, / Therefore,", "As a result, he felt calmer."),
      ("Contrast", "In contrast, / However, / On the contrary,", "In contrast, extroverts love crowds."), ("Example", "For instance, / such as + noun", "Hobbies such as painting help.")],
practice="""
Exercise improves mood. ___, it helps you sleep. (adding) | Furthermore / Moreover
He didn't revise. ___, he failed the exam. (result) | Consequently / Therefore
Introverts need quiet. In ___, extroverts need people. | contrast
Activities ___ as yoga reduce stress. | such
It isn't boring. On the ___, it's fascinating. | contrary
___, I'd like to thank my teacher. (a last point) | Lastly / Finally
As ___ as I'm concerned, it's a good idea. | far
She was nervous. ___, she gave a great talk. (contrast) | However / Nevertheless / Still
"""),
say="""
As far as I'm concerned, mental health is as important as physical health. | -
I'm an introvert. In contrast, my brother is a real extrovert. | -
Exercise reduces stress. Furthermore, it improves sleep. | -
There's no shame in asking for help or seeing a counsellor. | -
I tend to overthink. Consequently, I find decisions hard. | -
Overall, I think personality comes from both nature and nurture. | -
""",
dialog="""
A | Do you think personality is fixed? | -
B | Not completely. Our genes matter, but upbringing matters too. In other words, it's nature and nurture. | -
A | Can an introvert become an extrovert? | -
B | Probably not. However, introverts can learn to be confident in social situations. | -
A | How do you cope with stress? | -
B | Firstly, I exercise. Furthermore, I write in a journal. As a result, I sleep much better. | -
""",
talk=[("Are you an introvert or an extrovert?", "-", "I'm ___. For instance, ___."),
      ("How do you cope with stress?", "-", "Firstly, I ___. Furthermore, ___."),
      ("Is personality nature or nurture?", "-", "As far as I'm concerned, ___. In contrast, ___."),
      ("Why is mental health important?", "-", "It affects ___. Consequently, ___.")],
challenge=("Give a structured 60-second answer: How can people look after their mental health? Use firstly, furthermore, for instance, as a result and overall.", "-"),
speaking=dict(
    part1=["Would you say you are a calm person?", "What do you do when you feel stressed?",
           "Do you prefer spending time alone or with others?", "Has your personality changed since you were a child?"],
    part2=dict(topic="Describe a time when you had to stay calm in a difficult situation.",
               points=["what the situation was", "when and where it happened", "what you did to stay calm", "and explain what you learned from it"]),
    part3=["Why do people today seem more stressed than in the past?", "Should schools teach children how to manage their emotions?",
           "Is it better to make decisions with your head or your heart?"])),
]

# Odd one out in the reviews (build_level.py odd_sets): review | odd word | three that belong together | their category
ODD = """
1 | payroll | tabloid, broadsheet, news app | places to read the news
1 | flyover | maternity leave, paternity leave, sabbatical | time off work
1 | spreadsheet | skyscraper, high-rise, multi-storey car park | tall buildings
1 | pension | allege, deny, insist | verbs for reporting what someone said
2 | hydroponics | skim, scan, summarise | reading skills
2 | cruise ship | calcium, fibre, vitamin C | nutrients
2 | mind map | glamping, eco-lodge, boutique hotel | places to stay
2 | souvenir stall | obesity, heart disease, tooth decay | health problems linked to diet
3 | jury | slogan, jingle, logo | parts of a brand
3 | billboard | snore, sleepwalk, nightmare | things that happen while you sleep
3 | siesta | verdict, guilty, innocent | words from a trial
3 | endorsement | groggy, sluggish, worn out | feeling tired
4 | famine | prototype, blueprint, sketch | early versions of a design
4 | introvert | poverty, hunger, illiteracy | problems of developing countries
4 | bug | guilt, shame, embarrassment | uncomfortable feelings
4 | summit | furthermore, moreover, in addition | words for adding a point
"""
