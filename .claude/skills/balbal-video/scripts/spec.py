"""The grammar reels. Each scene: segments said in order (ar = Arabic narrator, en = the books' English voice,
book = a cut from a book recording) and its HTML. In the HTML, data-c="i" makes an element appear when segment i
of that scene starts (data-d adds seconds); .hl / .strike with data-c animate the same way."""

HOOK_REF = "تبي تقول رحت، وأكلت، وشفت، بالإنجليزي صح؟ خلني أعلّمك الماضي البسيط في أقل من دقيقة."

BOOKS = {
    "b1": dict(n="الأول", title="خطواتك الأولى", level="A1", label="كتاب بلبل 1"),
    "b2": dict(n="الثاني", title="الإنجليزية اليومية", level="A2", label="كتاب بلبل 2"),
    "b3": dict(n="الثالث", title="جاهز للآيلتس", level="B1", label="كتاب بلبل 3"),
}


def pair(a, b, d=0.0, c="1"):
    return f'<div class="card a" data-c="{c}" data-d="{d}" data-fx="right"><div class="pair"><span class="from">{a}</span><span class="arrow">→</span><span class="to">{b}</span></div></div>'


def cta(book):
    b = BOOKS[book]
    return dict(
        segs=[("ar", f"كتاب بلبل {b['n']}، {b['title']}، فيه اثنعش وحدة. كل قاعدة تنشرح بهالبساطة، مع تمارين، ومحادثات تسمعها من جوالك."),
              ("ar", "بأربعة وعشرين ريال بس! الرابط في البايو، أو راسلنا وتوصلك الكتب والكود.")],
        html=f"""
  <img class="cover a" src="cover-{book}.png" data-c="0" data-fx="pop" alt="">
  <div class="h2 center a" data-c="0" data-d="0.4" style="font-size:72px">{b['label']} · {b['title']}</div>
  <div class="facts a" data-c="0" data-d="2.2" data-fx="up"><span>12 وحدة</span><span>شرح بسيط</span><span>تسجيلات بالـ QR 🔊</span></div>
  <div class="price center a" data-c="1" data-fx="pop">24 <small>ريال</small></div>
  <div class="bio a" data-c="1" data-d="1.4" data-fx="pop">🔗 الرابط في البايو<br><span style="font-size:52px;font-weight:700">أو راسلنا وتوصلك الكتب والكود</span></div>""",
        cls="cta")


def book_scene(intro, book, unit, src, start, end, lines):
    bubbles = "".join(
        f'<div class="bub {w} a" data-c="1" data-d="{d}" data-fx="{"left" if w == "A" else "right"}"><span class="who">{w}</span>{t}</div>'
        for w, t, d in lines)
    return dict(
        segs=[("ar", intro), ("book", src, start, end)],
        html=f"""
  <div class="eyebrow a" data-c="0" data-fx="up">BOOK {book[1:]} · UNIT {unit}</div>
  <div class="h2 a" data-c="0" data-fx="up" style="font-size:70px">📖 من {BOOKS[book]['label']}، اسمع:</div>
  <div class="chat">{bubbles}</div>
  <div class="listen a" data-c="1" data-fx="up"><span class="wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>🎧 امسح الـ QR في الكتاب وتسمعها</div>""",
        talk=1)


REELS = {
    # ------------------------------------------------------------------ 1
    "past-simple": dict(tag="Past simple", book="b1", scenes=[
        dict(segs=[("ar", HOOK_REF)], html="""
  <div class="h1 a" data-c="0" data-d="0.3" data-fx="up">رحت 🚗<br>أكلت 🍽️<br>شفت 👀</div>
  <div class="h2 a" data-c="0" data-d="2.6" data-fx="up">كيف تقولها <span class="hl" data-c="0" data-d="3.2">بالإنجليزي</span>؟</div>
  <div class="a" data-c="0" data-d="4.2" data-fx="pop"><span class="pill blue">⏱️ الماضي البسيط في دقيقة</span></div>"""),
        dict(segs=[("ar", "أول قاعدة: أغلب الأفعال تضيف لها حرفين في آخرها، وخلاص!"),
                   ("en", "watch | watched || stay | stayed || play | played"),
                   ("ar", "يعني لو تبي تقول: شفت المباراة، تقول:"),
                   ("en", "I watched the match.")], html=f"""
  <div class="eyebrow a" data-c="0" data-fx="up">RULE 1</div>
  <div class="h2 a" data-c="0" data-fx="up">أغلب الأفعال تضيف لها <span class="mono hl" data-c="0" data-d="1.5">ed</span> ✨</div>
  {pair("watch", "watch<b>ed</b>", 0, "1:0")}
  {pair("stay", "stay<b>ed</b>", 0, "1:2")}
  {pair("play", "play<b>ed</b>", 0, "1:4")}
  <div class="ex a" data-c="3" data-fx="up">I <span class="en hl" data-c="3" data-d="0.3">watched</span> the match. ⚽<small>شفت المباراة.</small></div>"""),
        dict(segs=[("ar", "بس انتبه! فيه أفعال شاذة، تتغيّر كلها، وهذي لازم تحفظها."),
                   ("en", "go | went || eat | ate || have | had || buy | bought"),
                   ("ar", "فلا تقول هذي الجملة أبد:"),
                   ("en", "We goed to the beach."),
                   ("ar", "الصح تقول:"),
                   ("en", "We went to the beach.")], html=f"""
  <div class="eyebrow a" data-c="0" data-fx="up">RULE 2</div>
  <div class="h2 a" data-c="0" data-fx="up">أفعال <span class="hl" data-c="0" data-d="1.2">شاذة</span> تتغيّر كلها 🧠</div>
  <div class="grid">{pair("go", "<b>went</b>", 0, "1:0")}{pair("eat", "<b>ate</b>", 0, "1:2")}{pair("have", "<b>had</b>", 0, "1:4")}{pair("buy", "<b>bought</b>", 0, "1:6")}</div>
  <div class="row bad a" data-c="3" data-fx="up"><span class="mark">❌</span><span class="en">We goed to the beach.<i class="strike" data-c="3" data-d="1.0"></i></span></div>
  <div class="row ok a" data-c="5" data-fx="up"><span class="mark">✅</span><span class="en">We <span class="hl" data-c="5" data-d="0.3">went</span> to the beach.</span></div>"""),
        dict(segs=[("ar", "وإذا بتنفي، حط هذي الكلمة قبل الفعل، ورجّع الفعل لأصله."),
                   ("en", "didn't || I didn't go out."),
                   ("ar", "والسؤال، تبدأه بهذي الكلمة:"),
                   ("en", "Did || Did you go out?")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">RULE 3</div>
  <div class="h2 a" data-c="0" data-fx="up">النفي: <span class="mono hl" data-c="0" data-d="1.0">didn't</span> + الفعل بأصله</div>
  <div class="formula a" data-c="1" data-fx="pop"><span class="en">didn't + go</span>&nbsp; = &nbsp;ما رحت</div>
  <div class="row ok a" data-c="1:1" data-fx="up"><span class="mark">✅</span><span class="en">I didn't <span class="hl" data-c="1:1" data-d="0.4">go</span> out.</span></div>
  <div class="row bad a" data-c="1:1" data-d="0.8" data-fx="up"><span class="mark">❌</span><span class="en">I didn't went out.<i class="strike" data-c="1:1" data-d="1.4"></i></span></div>
  <div class="h2 a" data-c="2" data-fx="up" style="font-size:66px">السؤال يبدأ بـ <span class="mono hl" data-c="2" data-d="0.8">Did</span></div>
  <div class="row a" data-c="3:1" data-fx="pop"><span class="mark">❓</span><span class="en"><span style="color:var(--brand)">Did</span> you go out?</span></div>"""),
        book_scene("وهذي محادثة من كتاب بلبل الأول، ركّز على الأفعال:", "b1", 12, "/books/b1/12.4.mp3", 31.6, 42.9,
                   [("A", "How was your weekend?", 0.3), ("B", "Amazing! We <b>went</b> camping in the desert. 🏕️", 1.9),
                    ("A", "Really? What <b>did</b> you <b>do</b> there?", 5.2), ("B", "We <b>had</b> a barbecue and <b>watched</b> the sunset. 🌅", 7.3)]),
        cta("b1"),
    ]),
    # ------------------------------------------------------------------ 2
    "future": dict(tag="going to · will", book="b3", scenes=[
        dict(segs=[("ar", "تبي تتكلم عن خططك بالإنجليزي؟ فيه ثلاث طرق للمستقبل، وكل وحدة لها وقتها. خلني أوريك!")], html="""
  <div class="h1 a" data-c="0" data-d="0.2" data-fx="up">المستقبل 🚀</div>
  <div class="h2 a" data-c="0" data-d="2.0" data-fx="up"><span class="hl" data-c="0" data-d="2.6">٣ طرق</span>، وكل وحدة لها وقتها</div>
  <div class="facts a" data-c="0" data-d="3.6" data-fx="up"><span class="en">going to</span><span class="en">am / is / are + -ing</span><span class="en">will</span></div>"""),
        dict(segs=[("ar", "الأولى، للخطة اللي قررتها من قبل:"),
                   ("en", "going to || I'm going to apply for a scholarship."),
                   ("ar", "يعني: ناوي أقدّم على بعثة.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">1 · PLAN</div>
  <div class="h2 a" data-c="0" data-fx="up">خطة قررتها من قبل 🗓️</div>
  <div class="formula a" data-c="1" data-fx="pop"><span class="en">am / is / are + going to + verb</span></div>
  <div class="ex a" data-c="1:1" data-fx="up">I'm <span class="en hl" data-c="1:1" data-d="0.4">going to apply</span> for a scholarship. 🎓<small>ناوي أقدّم على بعثة.</small></div>"""),
        dict(segs=[("ar", "الثانية: للموعد المحجوز بوقت محدد، تستخدم المضارع المستمر:"),
                   ("en", "I'm taking the IELTS test on the fifth of May."),
                   ("ar", "يعني الموعد خلاص محجوز.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">2 · ARRANGEMENT</div>
  <div class="h2 a" data-c="0" data-fx="up">موعد محجوز بوقت محدد 📌</div>
  <div class="formula a" data-c="1" data-fx="pop"><span class="en">am / is / are + verb-ing + time</span></div>
  <div class="ex a" data-c="1" data-d="0.5" data-fx="up">I'm <span class="en hl" data-c="1" data-d="0.8">taking</span> the IELTS test on <span class="en hl" data-c="1" data-d="2.0">5 May</span>.<small>عندي اختبار الآيلتس يوم ٥ مايو.</small></div>"""),
        dict(segs=[("ar", "والثالثة: للقرار اللحظي، أو التوقع، تستخدم هذي:"),
                   ("en", "will || Don't worry, I'll help you."),
                   ("ar", "وانتبه، لا تقول هذي الجملة:"),
                   ("en", "I will to help you."),
                   ("ar", "الصح بدون تو:"),
                   ("en", "I'll help you.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">3 · DECISION</div>
  <div class="h2 a" data-c="0" data-fx="up">قرار لحظي أو توقّع ⚡</div>
  <div class="formula a" data-c="1" data-fx="pop"><span class="en">will + verb</span></div>
  <div class="ex a" data-c="1:1" data-fx="up">Don't worry, <span class="en hl" data-c="1:1" data-d="0.7">I'll help</span> you. 🤝<small>لا تشيل هم، بساعدك.</small></div>
  <div class="row bad a" data-c="3" data-fx="up"><span class="mark">❌</span><span class="en">I will to help you.<i class="strike" data-c="3" data-d="1.0"></i></span></div>
  <div class="row ok a" data-c="5" data-fx="up"><span class="mark">✅</span><span class="en">I'll help you.</span></div>"""),
        book_scene("وهذي محادثة من كتاب بلبل الثالث، شف كيف يتكلم عن خططه:", "b3", 12, "/books/b3/12.4.mp3", 36.0, 50.5,
                   [("A", "So, what are your plans after university?", 0.4), ("B", "I'm <b>going to apply</b> for a master's degree in the UK.", 3.9),
                    ("A", "That's ambitious! What do you need?", 7.0), ("B", "An IELTS band score of 6.5. I'm <b>taking</b> the test in March.", 9.6)]),
        cta("b3"),
    ]),
    # ------------------------------------------------------------------ 3
    "present-perfect": dict(tag="Present perfect", book="b2", scenes=[
        dict(segs=[("ar", "هل سبق لك؟ هذا السؤال بالإنجليزي يحتاج زمن اسمه المضارع التام، وهو أسهل مما تتوقع!")], html="""
  <div class="h1 a" data-c="0" data-d="0.2" data-fx="up">هل سبق لك…؟ 🤔</div>
  <div class="h2 a" data-c="0" data-d="1.8" data-fx="up">تحتاج <span class="hl" data-c="0" data-d="2.6">المضارع التام</span></div>
  <div class="a" data-c="0" data-d="3.8" data-fx="pop"><span class="pill blue en">Present perfect</span></div>"""),
        dict(segs=[("ar", "تركيبه بسيط: هذي الكلمة، وبعدها التصريف الثالث للفعل."),
                   ("en", "have | has || I've been to Abha."),
                   ("ar", "يعني: قد رحت أبها، بدون ما تحدد متى.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">THE FORM</div>
  <div class="formula a" data-c="0" data-d="0.6" data-fx="pop"><span class="en">have / has + past participle</span></div>
  <div class="grid">{p1}{p2}</div>
  <div class="ex a" data-c="1:2" data-fx="up"><span class="en hl" data-c="1:2" data-d="0.2">I've been</span> to Abha. ⛰️<small>قد رحت أبها (بدون وقت محدد).</small></div>""".format(
            p1=pair("go", "<b>been</b>", 0.2, 0), p2=pair("meet", "<b>met</b>", 0.8, 0))),
        dict(segs=[("ar", "وتسأل عن التجارب بهالطريقة:"),
                   ("en", "Have you ever volunteered?"),
                   ("ar", "والجواب:"),
                   ("en", "Yes, I have. No, I've never volunteered.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">EVER · NEVER</div>
  <div class="h2 a" data-c="0" data-fx="up">تسأل عن التجارب 🌍</div>
  <div class="row a" data-c="1" data-fx="pop"><span class="mark">❓</span><span class="en">Have you <span class="hl" data-c="1" data-d="0.6">ever</span> volunteered?</span></div>
  <div class="row ok a" data-c="3" data-fx="up"><span class="mark">👍</span><span class="en">Yes, I have.</span></div>
  <div class="row bad a" data-c="3" data-d="1.1" data-fx="up" style="color:var(--ink)"><span class="mark">👎</span><span class="en">No, I've <span class="hl" data-c="3" data-d="1.6">never</span> volunteered.</span></div>"""),
        dict(segs=[("ar", "وانتبه! إذا ذكرت وقت محدد، مثل أمس، ترجع للماضي البسيط."),
                   ("en", "I've been to Abha yesterday."),
                   ("ar", "هذي غلط، والصح تقول:"),
                   ("en", "I went to Abha yesterday.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">WATCH OUT</div>
  <div class="h2 a" data-c="0" data-fx="up">وقت محدد؟ ← <span class="hl" data-c="0" data-d="2.4">الماضي البسيط</span></div>
  <div class="facts a" data-c="0" data-d="1.4" data-fx="up"><span class="en">yesterday</span><span class="en">last week</span><span class="en">in 2020</span></div>
  <div class="row bad a" data-c="1" data-fx="up"><span class="mark">❌</span><span class="en">I've been to Abha yesterday.<i class="strike" data-c="2" data-d="0.2"></i></span></div>
  <div class="row ok a" data-c="3" data-fx="up"><span class="mark">✅</span><span class="en">I <span class="hl" data-c="3" data-d="0.3">went</span> to Abha yesterday.</span></div>"""),
        book_scene("وهذي محادثة من كتاب بلبل الثاني، بين جيران جدد:", "b2", 12, "/books/b2/12.4.mp3", 27.9, 39.9,
                   [("A", "Hi! I'm Nawaf. <b>We've just moved</b> in next door.", 0.3), ("B", "Welcome! I'm Saud. <b>Have</b> you <b>met</b> the other neighbours <b>yet</b>?", 4.3),
                    ("A", "Not yet. <b>We've only met</b> the man in the grocery.", 8.4)]),
        cta("b2"),
    ]),
    # ------------------------------------------------------------------ 4
    "comparatives": dict(tag="Comparatives", book="b2", scenes=[
        dict(segs=[("ar", "أبها أبرد من الرياض. كيف تقولها بالإنجليزي؟ المقارنة أسهل مما تتوقع!")], html="""
  <div class="h1 a" data-c="0" data-d="0.2" data-fx="up">أبها أبرد<br>من الرياض ❄️🔥</div>
  <div class="h2 a" data-c="0" data-d="2.2" data-fx="up">كيف تقولها <span class="hl" data-c="0" data-d="2.8">بالإنجليزي</span>؟</div>
  <div class="a" data-c="0" data-d="3.8" data-fx="pop"><span class="pill blue">⚖️ المقارنة في دقيقة</span></div>"""),
        dict(segs=[("ar", "الصفة القصيرة تضيف لها حرفين في آخرها، وبعدها هذي الكلمة:"),
                   ("en", "cold | colder than || Abha is colder than Riyadh.")], html=f"""
  <div class="eyebrow a" data-c="0" data-fx="up">SHORT</div>
  <div class="h2 a" data-c="0" data-fx="up">صفة قصيرة؟ أضف <span class="mono hl" data-c="0" data-d="1.4">er</span><br>وبعدها <span class="mono hl" data-c="0" data-d="2.6">than</span></div>
  {pair("cold", "cold<b>er</b>", 0, "1:0")}
  {pair("hot", "hot<b>ter</b>", 0.8, 0)}
  {pair("busy", "bus<b>ier</b>", 1.6, 0)}
  <div class="ex a" data-c="1:2" data-fx="up">Abha is <span class="en hl" data-c="1:2" data-d="0.5">colder than</span> Riyadh.<small>أبها أبرد من الرياض.</small></div>"""),
        dict(segs=[("ar", "والصفة الطويلة؟ تحط قبلها هذي الكلمة:"),
                   ("en", "more beautiful || This city is more beautiful than I thought.")], html=f"""
  <div class="eyebrow a" data-c="0" data-fx="up">LONG</div>
  <div class="h2 a" data-c="0" data-fx="up">صفة طويلة؟ <span class="mono hl" data-c="0" data-d="1.4">more</span> قبلها</div>
  {pair("beautiful", "<b>more</b> beautiful", 0)}
  {pair("expensive", "<b>more</b> expensive", 0.6, 1)}
  <div class="ex a" data-c="1:1" data-fx="up">This city is <span class="en hl" data-c="1:1" data-d="0.6">more beautiful</span> than I thought.<small>المدينة أحلى مما توقعت.</small></div>"""),
        dict(segs=[("ar", "وفيه كلمتين شاذة لازم تحفظها:"),
                   ("en", "good | better || bad | worse"),
                   ("ar", "ولا تقول أبد:"),
                   ("en", "The weather is more better today."),
                   ("ar", "الصح تقول:"),
                   ("en", "The weather is better today.")], html=f"""
  <div class="eyebrow a" data-c="0" data-fx="up">IRREGULAR</div>
  <div class="h2 a" data-c="0" data-fx="up">كلمتين <span class="hl" data-c="0" data-d="0.8">شاذة</span> 🧠</div>
  <div class="grid">{pair("good", "<b>better</b>", 0, "1:0")}{pair("bad", "<b>worse</b>", 0, "1:2")}</div>
  <div class="row bad a" data-c="3" data-fx="up"><span class="mark">❌</span><span class="en">The weather is more better today.<i class="strike" data-c="3" data-d="1.4"></i></span></div>
  <div class="row ok a" data-c="5" data-fx="up"><span class="mark">✅</span><span class="en">The weather is <span class="hl" data-c="5" data-d="0.5">better</span> today.</span></div>"""),
        book_scene("وهذي محادثة من كتاب بلبل الثاني عن الطقس:", "b2", 3, "/books/b2/3.4.mp3", 32.5, 43.2,
                   [("A", "What's the weather like in Abha this week?", 0.3), ("B", "It's lovely. It's about 22 degrees and there are some showers.", 2.7),
                    ("A", "That's <b>much cooler than</b> Riyadh! It's 44 here. 🔥", 7.0)]),
        cta("b2"),
    ]),
    # ------------------------------------------------------------------ 5
    "first-conditional": dict(tag="First conditional", book="b3", scenes=[
        dict(segs=[("ar", "إذا تعلمت هذي القاعدة، بتتكلم عن المستقبل بثقة! خلني أعلمك الشرط الأول.")], html="""
  <div class="h1 a" data-c="0" data-d="0.2" data-fx="up">إذا… ← بـ… 🔮</div>
  <div class="h2 a" data-c="0" data-d="2.0" data-fx="up">تكلّم عن المستقبل <span class="hl" data-c="0" data-d="2.8">بثقة</span></div>
  <div class="a" data-c="0" data-d="3.6" data-fx="pop"><span class="pill blue en">First conditional</span></div>"""),
        dict(segs=[("ar", "التركيب: جملة الشرط بالمضارع البسيط، والنتيجة بهذي الكلمة:"),
                   ("en", "will || If we plant trees, the air will be cleaner."),
                   ("ar", "يعني: إذا زرعنا شجر، الهوا بيصير أنظف.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">THE FORM</div>
  <div class="formula a" data-c="0" data-d="0.6" data-fx="pop"><span class="en">If + present, will + verb</span></div>
  <div class="ex a" data-c="1:1" data-fx="up"><span class="en hl" data-c="1:1" data-d="0.3">If we plant</span> trees, the air <span class="en hl" data-c="1:1" data-d="1.6">will be</span> cleaner. 🌳<small>إذا زرعنا شجر، الهوا بيصير أنظف.</small></div>"""),
        dict(segs=[("ar", "وأشهر غلط: إنك تحط المستقبل بعد كلمة الشرط."),
                   ("en", "If it will rain, we'll stay home."),
                   ("ar", "والصح إنك تقول:"),
                   ("en", "If it rains, we'll stay home.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">WATCH OUT</div>
  <div class="h2 a" data-c="0" data-fx="up">لا تحط <span class="mono hl" data-c="0" data-d="1.4">will</span> بعد <span class="mono hl" data-c="0" data-d="2.4">if</span> 🚫</div>
  <div class="row bad a" data-c="1" data-fx="up"><span class="mark">❌</span><span class="en">If it will rain, we'll stay home.<i class="strike" data-c="1" data-d="2.0"></i></span></div>
  <div class="row ok a" data-c="3" data-fx="up"><span class="mark">✅</span><span class="en">If it <span class="hl" data-c="3" data-d="0.5">rains</span>, we'll stay home.</span></div>"""),
        dict(segs=[("ar", "وفيه كلمة حلوة معناها: إلا إذا."),
                   ("en", "unless || It will get worse unless we act.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">BONUS</div>
  <div class="formula a" data-c="0" data-d="0.4" data-fx="pop"><span class="en">unless</span> &nbsp;=&nbsp; إلا إذا</div>
  <div class="ex a" data-c="1:1" data-fx="up">It will get worse <span class="en hl" data-c="1:1" data-d="0.9">unless</span> we act. 🌍<small>بيسوء الوضع إلا إذا تحركنا.</small></div>"""),
        book_scene("وهذي محادثة من كتاب بلبل الثالث، عن حملة تنظيف شاطئ:", "b3", 4, "/books/b3/4.4.mp3", 45.1, 54.2,
                   [("A", "Mostly from single-use bottles and bags. There's a clean-up on Saturday. 🏖️", 0.3),
                    ("B", "Count me in. <b>If more people come, we'll finish</b> faster.", 4.6)]),
        cta("b3"),
    ]),
    # ------------------------------------------------------------------ 6
    "used-to": dict(tag="used to", book="b3", scenes=[
        dict(segs=[("ar", "تبي تحكي عن أيام زمان بالإنجليزي؟ تحتاج كلمتين بس!")], html="""
  <div class="h1 a" data-c="0" data-d="0.2" data-fx="up">أيام زمان 🕰️</div>
  <div class="h2 a" data-c="0" data-d="1.6" data-fx="up">تحتاج <span class="hl" data-c="0" data-d="2.2">كلمتين</span> بس</div>
  <div class="a" data-c="0" data-d="2.8" data-fx="pop"><span class="pill blue en">used to</span></div>"""),
        dict(segs=[("ar", "للعادة اللي كنت تسويها في الماضي، وانتهت الحين، تقول:"),
                   ("en", "used to || My grandmother used to make bread."),
                   ("ar", "يعني: جدتي كانت تسوي خبز.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">PAST HABITS</div>
  <div class="h2 a" data-c="0" data-fx="up">عادة في الماضي، <span class="hl" data-c="0" data-d="2.2">وانتهت</span></div>
  <div class="formula a" data-c="1" data-fx="pop"><span class="en">used to + verb</span></div>
  <div class="ex a" data-c="1:1" data-fx="up">My grandmother <span class="en hl" data-c="1:1" data-d="0.6">used to make</span> bread. 🍞<small>جدتي كانت تسوي خبز.</small></div>"""),
        dict(segs=[("ar", "وفي النفي والسؤال، تنحذف الدال من آخرها:"),
                   ("en", "I didn't use to like spicy food. || Did you use to cook?"),
                   ("ar", "يعني لا تقول:"),
                   ("en", "I didn't used to like it.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">NEGATIVE · QUESTION</div>
  <div class="h2 a" data-c="0" data-fx="up"><span class="mono hl" data-c="0" data-d="1.0">use</span> بدون d</div>
  <div class="row ok a" data-c="1" data-fx="up"><span class="mark">✅</span><span class="en">I didn't <span class="hl" data-c="1" data-d="0.5">use to</span> like spicy food.</span></div>
  <div class="row ok a" data-c="1:1" data-fx="up"><span class="mark">✅</span><span class="en">Did you <span class="hl" data-c="1:1" data-d="0.4">use to</span> cook?</span></div>
  <div class="row bad a" data-c="3" data-fx="up"><span class="mark">❌</span><span class="en">I didn't used to like it.<i class="strike" data-c="3" data-d="1.2"></i></span></div>"""),
        dict(segs=[("ar", "وعشان تقارن بالحين، تقول:"),
                   ("en", "But these days, I love it.")], html="""
  <div class="eyebrow a" data-c="0" data-fx="up">AND NOW?</div>
  <div class="h2 a" data-c="0" data-fx="up">قارن بالحين ⏩</div>
  <div class="formula a" data-c="1" data-fx="pop"><span class="en">these days</span> &nbsp;=&nbsp; هالأيام</div>
  <div class="ex a" data-c="1" data-d="0.4" data-fx="up">But <span class="en hl" data-c="1" data-d="0.6">these days</span>, I love it. 🌶️<small>بس هالأيام أحبه.</small></div>"""),
        book_scene("وهذي محادثة من كتاب بلبل الثالث، عن أكلة الجريش:", "b3", 8, "/books/b3/8.4.mp3", 46.0, 60.7,
                   [("A", "Is it a family recipe?", 0.3), ("B", "Yes. My grandmother <b>used to make</b> it every Friday, and now my mother does. 🍲", 2.1),
                    ("A", "<b>Did</b> you <b>use to help</b> in the kitchen?", 7.6), ("B", "Not really. I <b>used to eat</b>, not cook! But these days I'm learning.", 9.7)]),
        cta("b3"),
    ]),
}


# ---------------------------------------------------------------------- brand video (site + TikTok)
BRAND_CSS = """<style>
.phone { width: 600px; height: 1060px; border-radius: 78px; background: var(--ink); padding: 20px; align-self: center; box-shadow: 0 40px 90px rgba(10,37,64,.28); position: relative; flex: none; }
.phone::before { content: ""; position: absolute; top: 38px; left: 50%; width: 150px; height: 34px; margin-left: -75px; border-radius: 20px; background: #000; z-index: 3; }
.screen { width: 100%; height: 100%; border-radius: 60px; background: var(--surface); overflow: hidden; padding: 100px 34px 40px; display: flex; flex-direction: column; gap: 22px; position: relative; }
.sbar { display: flex; align-items: center; justify-content: space-between; font-weight: 900; font-size: 34px; }
.sbar img { width: 54px; height: 54px; }
.slabel { font-family: "JBM"; font-size: 26px; color: var(--brand); direction: ltr; text-align: right; }
.stitle { font-size: 46px; font-weight: 900; line-height: 1.2; }
.wrow { display: flex; align-items: center; gap: 18px; background: #fff; border: 3px solid var(--line); border-radius: 26px; padding: 18px 22px; font-size: 36px; }
.wrow .w { font-weight: 700; direction: ltr; flex: 1; text-align: left; }
.wrow .m { color: var(--muted); font-size: 30px; }
.wrow .pic { font-size: 40px; }
.wrow.on { border-color: var(--tile); background: var(--soft); box-shadow: 0 0 0 6px rgba(76,195,245,.25); }
.exrow { direction: ltr; text-align: left; font-size: 32px; font-weight: 500; background: #fff; border: 3px solid var(--line); border-radius: 26px; padding: 18px 22px; }
.exrow.on { border-color: var(--tile); background: var(--soft); }
.tap { position: absolute; width: 110px; height: 110px; border-radius: 50%; background: rgba(76,195,245,.45); border: 5px solid var(--tile); pointer-events: none; z-index: 5; }
.codebox { font-family: "JBM"; font-size: 50px; direction: ltr; text-align: center; background: #fff; border: 4px solid var(--tile); border-radius: 24px; padding: 26px 10px; letter-spacing: 2px; min-height: 120px; }
.btn { background: var(--brand); color: #fff; font-weight: 900; font-size: 40px; text-align: center; border-radius: 24px; padding: 24px; }
.toast { background: var(--ok); color: #fff; font-weight: 900; font-size: 40px; text-align: center; border-radius: 24px; padding: 24px; }
.covers { display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; direction: ltr; }
.covers figure { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.covers img { width: 100%; border-radius: 10px; box-shadow: 0 14px 30px rgba(10,37,64,.2); border: 2px solid var(--line); }
.covers figcaption { font-family: "JBM"; font-size: 30px; color: var(--brand); }
.stats { display: flex; gap: 20px; justify-content: center; }
.stat { background: #fff; border: 4px solid var(--line); border-radius: 30px; padding: 22px 26px; text-align: center; flex: 1; }
.stat b { display: block; font-size: 66px; font-weight: 900; color: var(--brand); line-height: 1.1; }
.stat span { font-size: 34px; color: var(--muted); font-weight: 700; }
.qr { width: 340px; height: 340px; align-self: center; display: grid; grid-template-columns: repeat(21, 1fr); grid-template-rows: repeat(21, 1fr); gap: 0; padding: 18px; background: #fff; border-radius: 24px; border: 4px solid var(--line); position: relative; }
.qr i { background: var(--ink); }
.qr i.o { background: transparent; }
.scan { position: absolute; left: 10px; right: 10px; height: 6px; background: var(--tile); box-shadow: 0 0 20px var(--tile); border-radius: 3px; }
.kl { direction: ltr; text-align: left; font-size: 31px; line-height: 1.35; padding: 14px 18px; border-radius: 20px; color: var(--muted); font-weight: 500; }
.kl b { font-family: "JBM"; font-size: 24px; margin-right: 10px; color: var(--brand); }
.kl.on { background: var(--hl); color: var(--ink); font-weight: 700; }
.fcard { background: #fff; border: 4px solid var(--line); border-radius: 36px; height: 420px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; position: relative; }
.fcard .big { font-size: 80px; font-weight: 900; direction: ltr; }
.fcard .back { position: absolute; inset: 0; background: var(--brand); color: #fff; border-radius: 32px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; }
.grade { display: flex; gap: 14px; }
.grade span { flex: 1; text-align: center; font-size: 32px; font-weight: 700; padding: 18px 0; border-radius: 20px; background: #fff; border: 3px solid var(--line); }
.grade span.on { background: var(--ok); color: #fff; border-color: var(--ok); }
.opt { font-size: 38px; font-weight: 700; padding: 24px 28px; border-radius: 24px; background: #fff; border: 3px solid var(--line); }
.opt.on { background: var(--ok); color: #fff; border-color: var(--ok); }
.prices { display: flex; gap: 24px; }
.pcard { flex: 1; background: #fff; border: 4px solid var(--line); border-radius: 36px; padding: 30px 20px; text-align: center; }
.pcard b { display: block; font-size: 110px; font-weight: 900; color: var(--brand); line-height: 1; }
.pcard b small { font-size: 44px; }
.pcard span { font-size: 40px; font-weight: 700; color: var(--muted); }
.pcard.best { border-color: var(--tile); background: var(--soft); }
.wa { background: #1fa855; color: #fff; font-weight: 900; font-size: 60px; border-radius: 40px; padding: 30px; text-align: center; }
.wa small { display: block; font-family: "JBM"; font-size: 46px; direction: ltr; margin-top: 6px; }
.url { font-family: "JBM"; font-size: 44px; color: var(--brand); text-align: center; direction: ltr; }
.logo-big { width: 300px; height: 300px; align-self: center; }
</style>"""


def phone(inner):
    return f'<div class="phone a" data-c="0" data-fx="up"><div class="screen"><div class="sbar"><span>بلبل</span><img src="balbal-mark.svg" alt=""></div>{inner}</div></div>'


def _qr(n=21):
    """A QR-looking pattern: three finder squares and a fixed random fill (decoration only)."""
    import random
    rnd = random.Random(7)
    cells = [[rnd.random() < 0.45 for _ in range(n)] for _ in range(n)]
    for oy, ox in ((0, 0), (0, n - 7), (n - 7, 0)):
        for y in range(7):
            for x in range(7):
                cells[oy + y][ox + x] = y in (0, 6) or x in (0, 6) or (2 <= y <= 4 and 2 <= x <= 4)
        for k in range(8):  # quiet line around each finder
            for y, x in ((oy + 7, ox + k), (oy + k, ox + 7), (oy - 1, ox + k), (oy + k, ox - 1)):
                if 0 <= y < n and 0 <= x < n and not (oy <= y < oy + 7 and ox <= x < ox + 7):
                    cells[y][x] = False
    return "".join("<i></i>" if c else '<i class="o"></i>' for row in cells for c in row)


QR = _qr()

REELS["brand"] = dict(tag="balbalbook.vercel.app", sfx=True, scenes=[
    # 1. hook
    dict(segs=[("ar", "تبي تتعلم إنجليزي من الصفر، وتسمع نطق كل كلمة؟ تعرّف على بُلبُل!")], talk=0, html=BRAND_CSS + """
  <img class="logo-big a" src="balbal-mark.svg" data-c="0" data-d="0.1" data-fx="pop" data-sfx="pop" alt="">
  <div class="h1 center a" data-c="0" data-d="0.6" data-fx="up">كتب إنجليزي <span class="hl" data-c="0" data-d="1.4">تنطق</span>.</div>
  <div class="listen a" data-c="0" data-d="1.8" data-fx="up" style="justify-content:center"><span class="wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>اضغط الكلمة، واسمعها</div>
  <div class="a center" data-c="0" data-d="3.6" data-fx="pop" data-sfx="pop"><span class="pill blue" style="font-size:56px">بلبل · Balbal</span></div>"""),
    # 2. the books
    dict(segs=[("ar", "ثمانية كتب، تأخذك من الصفر إلى المستوى المتقدم والآيلتس، بأكثر من ستة آلاف كلمة، ومحتوى مصمم خصيصاً للمتحدثين بالعربية.")], html="""
  <div class="h2 a" data-c="0" data-fx="up"><span class="hl" data-c="0" data-d="0.4">٨ كتب</span>، طريق واحد</div>
  <div class="covers">""" + "".join(
        f'<figure class="a" data-c="0" data-d="{0.5 + 0.28 * i:.2f}" data-fx="pop"{" data-sfx=\"tap\"" if i % 2 == 0 else ""}><img src="c{i}.png" alt=""><figcaption>{lv}</figcaption></figure>'
        for i, lv in enumerate(["A0", "A1", "A2", "B1", "B1+", "B2", "C1", "IELTS"])) + """</div>
  <div class="stats">
    <div class="stat a" data-c="0" data-d="3.4" data-fx="up"><b>+6,000</b><span>كلمة</span></div>
    <div class="stat a" data-c="0" data-d="3.8" data-fx="up"><b class="en">IELTS</b><span>من الكتاب ٣</span></div>
    <div class="stat a" data-c="0" data-d="4.2" data-fx="up"><b>عربي</b><span>مصمم لك</span></div>
  </div>"""),
    # 3. the code
    dict(segs=[("ar", "ومع كل كتاب، تحصل على رمز يفتح لك محتواه في موقع بلبل.")], html="""
  <div class="h2 a" data-c="0" data-fx="up">كل كتاب معه <span class="hl" data-c="0" data-d="0.9">كود</span> 🔑</div>
  """ + phone("""<div class="slabel">ACTIVATE</div><div class="stitle">فعّل كتابك</div>
    <div class="codebox"><span class="type" data-c="0" data-d="0.6" data-tdur="1.4">B2-K7Q4-M9XP</span></div>
    <div class="btn">فعّل</div>
    <div class="tap a" data-c="0" data-d="2.2" data-fx="tap" data-sfx="tap" style="top:500px;left:220px"></div>
    <div class="toast a" data-c="0" data-d="2.6" data-fx="pop" data-sfx="ding">✓ انفتح كتابك</div>
    <div class="wrow a" data-c="0" data-d="3.0" data-fx="up"><span class="pic">📗</span><span class="m">كتاب ٢ · الإنجليزية اليومية</span></div>""")),
    # 4. hear every word
    dict(segs=[("ar", "اضغط على أي كلمة، واسمع نطقها الصحيح، وشوف استخدامها داخل جملة."),
               ("book", "/books/b2/4.2.mp3", 76.9, 77.75), ("book", "/books/b2/4.2.mp3", 78.35, 80.75)], html="""
  <div class="h2 a" data-c="0" data-fx="up">تسمع <span class="hl" data-c="0" data-d="0.8">كل كلمة</span> 🔊</div>
  """ + phone("""<div class="slabel">BOOK 2 · UNIT 4</div><div class="stitle">Holidays · الإجازات</div>
    <div class="wrow"><span class="pic">🏰</span><span class="w">castle</span><span class="m">قلعة</span></div>
    <div class="wrow"><span class="pic">🧭</span><span class="w">guide</span><span class="m">مرشد سياحي</span></div>
    <div class="wrow" data-c="1" data-dur="0.9"><span class="pic">🧭</span><span class="w">explore</span><span class="m">يستكشف</span></div>
    <div class="exrow a" data-c="2" data-fx="up" data-dur="2.4">We want to <b>explore</b> the old town on foot.</div>
    <div class="wrow"><span class="pic">🗣️</span><span class="w">local</span><span class="m">محلي</span></div>
    <div class="tap a" data-c="1" data-d="-0.25" data-fx="tap" data-sfx="tap" style="top:540px;left:300px"></div>
    <div class="tap a" data-c="2" data-d="-0.25" data-fx="tap" data-sfx="tap" style="top:640px;left:120px"></div>""")),
    # 5. every recording
    dict(segs=[("ar", "وامسح رمز الكيو آر، واستمع للمحادثات كاملة مع النص مكتوب قدامك."),
               ("book", "/books/b2/12.4.mp3", 28.0, 35.95)], talk=1, html="""
  <div class="h2 a" data-c="0" data-fx="up">امسح وتسمع <span class="hl" data-c="0" data-d="1.0">المحادثة</span> 🎧</div>
  """ + phone(f"""<div class="qr a" data-c="0" data-d="0.3" data-fx="pop">{QR}<div class="scan" data-c="0" data-d="0.6" data-dur="2.6"></div></div>
    <div class="slabel a" data-c="1" data-fx="up">12.4 · CONVERSATION</div>
    <div class="kl a" data-c="1" data-fx="up"><span data-c="1" data-dur="3.6" class="kl" style="display:block;margin:-14px -18px"><b>A</b>Hi! I'm Nawaf. We've just moved in next door.</span></div>
    <div class="kl a" data-c="1" data-d="0.2" data-fx="up"><span data-c="1" data-d="4.2" data-dur="3.7" class="kl" style="display:block;margin:-14px -18px"><b>B</b>Welcome! I'm Saud. Have you met the other neighbours yet?</span></div>
    <div class="listen a" data-c="1" data-d="0.4" data-fx="up" style="font-size:34px"><span class="wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>يشتغل الحين</div>""")),
    # 6. flashcards
    dict(segs=[("ar", "وبطاقات ذكية تساعدك تراجع الكلمات في الوقت المناسب، وتثبتها في ذاكرتك.")], html="""
  <div class="h2 a" data-c="0" data-fx="up">بطاقات <span class="hl" data-c="0" data-d="0.8">ما تنسى</span> 🧠</div>
  """ + phone("""<div class="slabel">FLASHCARDS</div><div class="stitle">١٢ كلمة تراجعها اليوم</div>
    <div class="fcard"><span class="pic" style="font-size:90px">🏰</span><span class="big">castle</span>
      <div class="back a" data-c="0" data-d="1.6" data-fx="pop" data-sfx="pop"><span class="big" style="font-size:90px">قلعة</span><span style="font-size:34px;direction:ltr">The castle is on the hill.</span></div></div>
    <div class="grade"><span>صعبة</span><span>تمام</span><span data-c="0" data-d="3.0" data-dur="9">سهلة</span></div>
    <div class="tap a" data-c="0" data-d="1.4" data-fx="tap" data-sfx="tap" style="top:420px;left:220px"></div>
    <div class="tap a" data-c="0" data-d="2.8" data-fx="tap" data-sfx="tap" style="top:770px;left:30px"></div>
    <div class="m a" data-c="0" data-d="3.3" data-fx="up" style="font-size:32px;color:var(--muted);text-align:center">ترجع لك بعد ٤ أيام ⏳</div>""")),
    # 7. practice
    dict(segs=[("ar", "وتمارين تفاعلية على كل وحدة، مع تصحيح فوري لإجاباتك.")], html="""
  <div class="h2 a" data-c="0" data-fx="up">تمارين <span class="hl" data-c="0" data-d="0.8">بإجاباتها</span> ✅</div>
  """ + phone("""<div class="slabel">PRACTICE · 7 / 10</div><div class="stitle">وش معنى <span class="en" style="color:var(--brand)">explore</span>؟</div>
    <div class="opt">يسافر</div>
    <div class="opt" data-c="0" data-d="1.4" data-dur="9">يستكشف ✓</div>
    <div class="opt">يرجع</div>
    <div class="tap a" data-c="0" data-d="1.2" data-fx="tap" data-sfx="ding" style="top:470px;left:220px"></div>
    <div class="toast a" data-c="0" data-d="1.9" data-fx="pop">صح! 🎉</div>""")),
    # 8. CTA
    dict(segs=[("ar", "والأسعار؟ المستوى الواحد بأربعة وعشرين ريال، وثلاثة مستويات بتسعة وأربعين ريال فقط."),
               ("ar", "والأسعار راح تزيد، الحق!"),
               ("ar", "اطلب كتبك الآن عبر واتساب، وابدأ رحلتك مع بلبل!")], cls="cta", html="""
  <img class="logo-big a" src="balbal-mark.svg" data-c="0" data-fx="pop" style="width:220px;height:220px" alt="">
  <div class="prices">
    <div class="pcard a" data-c="0" data-d="0.3" data-fx="pop" data-sfx="pop"><b>24 <small>ريال</small></b><span>المستوى الواحد</span></div>
    <div class="pcard best a" data-c="0" data-d="2.4" data-fx="pop" data-sfx="pop"><b>49 <small>ريال</small></b><span>٣ مستويات</span></div>
  </div>
  <div class="a center" data-c="1" data-fx="pop" data-sfx="pop"><span class="pill" style="font-size:48px;background:var(--bad)">⏳ الأسعار راح تزيد</span></div>
  <div class="wa a" data-c="2" data-fx="pop" data-sfx="ding">💬 اطلب من واتساب<small>057 531 6741</small></div>
  <div class="url a" data-c="2" data-d="1.2" data-fx="up">balbalbook.vercel.app</div>
  <div class="h2 center a" data-c="2" data-d="1.8" data-fx="up" style="font-size:64px">كتب إنجليزي <span class="hl" data-c="2" data-d="2.2">تنطق</span>.</div>"""),
])


from ad import ad  # noqa: E402
REELS["ad"] = ad(REELS["brand"])

from say import SAY  # noqa: E402  (TikTok series: words most of us say wrong)
REELS.update(SAY)
from rules import RULES; REELS.update(RULES)
from promo import PROMO; REELS.update(PROMO)
