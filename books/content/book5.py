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
    "promise": "Twelve units for a confident B2: about 1,200 new words, the grammar of fluent speakers, and IELTS speaking in every unit.",
    "promise_ar": "اثنتا عشرة وحدة لمستوى B2 بثقة: نحو 1,200 كلمة جديدة، وقواعد المتحدثين بطلاقة، ومحادثة آيلتس في كل وحدة.",
    "outcomes": [
        ("🗣️", "Discuss work, media, cities and society in detail", "تناقش العمل والإعلام والمدن والمجتمع بالتفصيل"),
        ("🔍", "Speculate about the past and imagine other results", "تتوقّع ما حدث في الماضي وتتخيّل نتائج مختلفة"),
        ("🎯", "Give organised IELTS answers at Band 6 and above", "تعطي إجابات آيلتس منظّمة بمستوى 6 فما فوق"),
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
       ("I can talk about adapting to change with be used to and get used to.", "-"),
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
🔙 | be used to | معتاد على | You'll be used to the heat soon.
🔁 | get used to | يعتاد على | I can't get used to the traffic.
🧭 | adjust to | يتأقلم مع | It took time to adjust to city life.
⏳ | used to live | كان يعيش (سابقًا) | I used to live in a village.
🧠 | accustomed to | معتاد على | I'm not accustomed to the noise.
🏙️ | hustle and bustle | صخب الحياة | I love the hustle and bustle of the city.
🌃 | concrete jungle | غابة إسمنتية | The city is a concrete jungle.
""",
partners="""
urban sprawl | التمدّد العمراني
affordable housing | سكن ميسور التكلفة
quality of life | جودة الحياة
a sense of community | روح المجتمع
the hustle and bustle | صخب الحياة
get used to the noise | يعتاد على الضجيج
densely populated | مكتظّ بالسكان
preserve the old town | يحافظ على البلدة القديمة
"""
,
grammar=dict(title="used to, be used to, get used to", ar="-",
en="used to + verb is a past habit that is finished: I used to live in a village. be used to + noun / -ing means something is normal for you: I'm used to the heat. I'm used to driving in traffic. get used to + noun / -ing is the process of it becoming normal: It took me a year to get used to living in Riyadh.",
rows=[("Past habit", "used to + verb", "I used to walk to school."), ("Normal for me", "be used to + noun / -ing", "She's used to working late."),
      ("Becoming normal", "get used to + noun / -ing", "You'll soon get used to the noise."), ("Negative", "not used to · can't get used to", "I'm not used to driving on the left.")],
practice="""
I ___ to live in a village, but now I live in Jeddah. | used
I'm used to ___ (drive) in heavy traffic. | driving
It took me months to get used to the ___. (noisy streets) | noise
She isn't used ___ the cold. | to
You'll soon ___ used to it. | get
"""),
say="""
I used to live in a small village, but now I'm used to the hustle and bustle of the city. | -
It took me a year to get used to the traffic. | -
The city is going through a huge transformation. | -
Good urban planning can improve quality of life. | -
We must preserve the historic district for future generations. | -
The city centre is walkable now, and it feels much more liveable. | -
""",
dialog="""
A | How are you finding life in Riyadh? | -
B | I love it, but I'm still not used to the traffic. | -
A | Where did you live before? | -
B | In a small town near Abha. I used to walk everywhere. | -
A | You'll get used to it. And the metro makes a big difference now. | -
B | True. And the city has so many amenities. I just miss the sense of community. | -
""",
talk=[("How has your city changed in the last ten years?", "-", "It used to ___, but now ___."),
      ("What do you find hard to get used to?", "-", "I can't get used to ___."),
      ("Would you prefer to live in a big city or a small town?", "-", "I'd prefer ___ because ___."),
      ("What would make your city more liveable?", "-", "More ___ and better ___.")],
challenge=("Talk for 60 seconds about how your city has changed: what it used to be like, what's different now and what you've had to get used to.", "-"),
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
]
