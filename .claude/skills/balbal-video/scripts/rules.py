"""TikTok series «قاعدة في ٣٠ ثانية ⏱️»: one grammar rule an episode, on a white background.

Five scenes: a hook (optionally a quick quiz with a countdown and the answer in the book's voice), the rule in one line,
examples cut from the book's recordings, a challenge with a countdown, and the comment call with the rule on one card.
English is always the book's own recording; find lines in content/books/<book>.audio.json and check cuts with Whisper.

Episode fields (RULE_EPISODES): tag (the chip), book, label, hook, rule, ex, q, cta. Rows are (top, html) pairs placed
with lay(); their data-d values are seconds into the scene's narrator line (takes sped 1.1x: ElevenLabs time / 1.1).
In example and answer sentences, [brackets] mark the part to highlight."""
import re

from ad import FILM, lay
from say import CSS, COUNTDOWN, src

SERIES = "قاعدة في ٣٠ ثانية ⏱️"

WCSS = """<style>
.scene.light.white { background: radial-gradient(120% 80% at 50% 30%, #ffffff 0%, #ffffff 62%, #f1f7fc 100%); }
.white .grain { opacity: .03; }
.white .eyebrow { color: var(--brand); }
.white .h2 { color: var(--ink); }
.white .sub { color: var(--muted); }
.white .src { color: var(--muted); }
.white .cd .num { color: var(--navy); }
.white .series .n { font-family: "TSans"; font-weight: 900; font-size: 34px; }
.white .series .n.en { font-family: "JBM"; font-weight: 400; }
.wbox { background: #fff; border: 3px solid var(--line); border-radius: 44px; box-shadow: 0 26px 60px rgba(10,37,64,.10); }
.xcard { display: flex; flex-direction: column; align-items: center; gap: 12px; padding: 36px 40px 40px; text-align: center; }
.xcard .pic { font-size: 84px; line-height: 1; }
.xcard .s { font-size: 60px; font-weight: 800; direction: ltr; line-height: 1.3; color: var(--ink); }
.xcard .t { font-size: 44px; color: var(--muted); font-weight: 500; }
.xcard .ar { font-size: 52px; font-weight: 900; color: var(--ink); }
.k { color: var(--brand); background-image: linear-gradient(var(--hl), var(--hl)); background-repeat: no-repeat; background-position: 0 92%; background-size: 100% 42%; padding: 0 4px; font-weight: 900; }
.qcard { border: 4px dashed var(--sky); box-shadow: 0 26px 60px rgba(11,94,142,.12); }
.blank { display: inline-block; width: 170px; border-bottom: 7px solid var(--sky); margin: 0 8px; transform: translateY(-10px); }
.acard { background: #ecfbf2; border: 3px solid #2bd36f; box-shadow: 0 24px 50px rgba(31,157,90,.18); }
.acard .s { color: #0f5132; }
.acard .t { color: #1f7a4a; font-weight: 700; }
.acard .k { color: #0f5132; background-image: linear-gradient(#bdf0d2, #bdf0d2); }
.acard.sm { padding: 24px 36px; gap: 6px; }
.acard.sm .s { font-size: 50px; }
.acard.sm .t { font-size: 40px; }
.pill { display: inline-flex; align-items: center; gap: 22px; padding: 24px 42px; border-radius: 34px; font-size: 64px; font-weight: 900; direction: ltr; }
.pill .t { position: relative; }
.pill.bad { background: #fff1eb; border: 3px solid var(--warm); color: #b4441c; }
.pill.good { background: #ecfbf2; border: 3px solid #2bd36f; color: #0f5132; }
.fx { display: flex; justify-content: center; align-items: flex-start; gap: 16px; direction: ltr; }
.tok { display: flex; flex-direction: column; align-items: center; gap: 12px; }
.tok b { font-family: "JBM"; font-weight: 700; font-size: 54px; padding: 20px 28px; border-radius: 24px; background: var(--soft); border: 3px solid var(--sky); color: var(--navy); white-space: nowrap; }
.tok.ar b { font-family: "TSans"; font-weight: 900; }
.tok.hot b { background: var(--sky); }
.tok small { font-family: "TSans"; font-size: 34px; color: var(--muted); font-weight: 700; direction: rtl; }
.plus { font-family: "JBM"; font-size: 56px; color: var(--fog); padding-top: 24px; }
.rrow { display: flex; align-items: center; justify-content: space-between; gap: 24px; padding: 30px 44px; }
.rrow .f { font-family: "JBM"; font-size: 52px; direction: ltr; color: var(--navy); font-weight: 700; white-space: nowrap; }
.rrow .f i { font-style: normal; color: var(--brand); background: var(--hl); border-radius: 10px; padding: 0 6px; }
.rrow .m { font-size: 48px; font-weight: 900; color: var(--ink); }
.rrow.off { opacity: .55; }
.rrow.col { flex-direction: column; gap: 14px; padding: 28px 30px; }
.rrow.col .f { font-size: 48px; }
.qcard .s { font-size: 54px; }
.qcard .blank { width: 130px; }
.vs { font-family: "TSerif"; font-size: 80px; color: var(--warm); text-align: center; }
.summary { padding: 36px 40px; display: flex; flex-direction: column; gap: 22px; align-items: center; }
.summary .h { font-size: 40px; font-weight: 900; color: var(--brand); }
</style>"""

WCOUNTDOWN = COUNTDOWN.replace("rgba(255,255,255,.12)", "rgba(10,37,64,.08)")


def k(text):
    """[brackets] mark the part to highlight."""
    return re.sub(r"\[(.+?)\]", r'<span class="k">\1</span>', text)


def top(tag, en=True):
    return lay(110, 0, f'<div class="series"><span class="chip">{SERIES}</span><span class="n{" en" if en else ""}">{tag}</span></div>', 1080)


def xcard(en, ar, pic, c, d=0.0, cls="", sfx="pop"):
    return (f'<div class="wbox xcard {cls} a" data-c="{c}" data-d="{d}" data-fx="pop" data-sfx="{sfx}">'
            + (f'<span class="pic">{pic}</span>' if pic else "")
            + f'<div class="s">{k(en)}</div><div class="t">{ar}</div></div>')


def pill(text, c, d, kind="bad", strike=None, mk="❌"):
    cut = f'<i class="cut" data-c="{c}" data-d="{strike}" data-grow="0.4" data-to="104" data-sfx="wrong"></i>' if strike is not None else ""
    return f'<div class="center"><div class="pill {kind} a" data-c="{c}" data-d="{d}" data-fx="pop" data-sfx="pop"><span>{mk}</span><span class="t">{text}{cut}</span></div></div>'


def tok(text, c, d, label="", cls=""):
    return f'<span class="tok {cls} a" data-c="{c}" data-d="{d}" data-fx="pop" data-sfx="tap"><b>{text}</b><small>{label}</small></span>'


def formula(*toks):
    return '<div class="fx">' + '<span class="plus">+</span>'.join(toks) + "</div>"


def rrow(f, m, c, d, cls=""):
    return f'<div class="wbox rrow {cls} a" data-c="{c}" data-d="{d}" data-fx="right" data-sfx="tap"><span class="m">{m}</span><span class="f">{f}</span></div>'


def sub(text, c, d, size=54, strong=True):
    style = f"font-size:{size}px;" + ("color:var(--ink);font-weight:900" if strong else "")
    return f'<div class="sub a" data-c="{c}" data-d="{d}" data-fx="up" style="{style}">{text}</div>'


def head(html, size=92):
    return f'<div class="h2 a" data-c="0" data-fx="blur" style="font-size:{size}px">{html}</div>'


def cuts(segs, items, gap=0.35):
    """Append book cuts to segs; return the segment index of each cut and the total length."""
    at, dur = [], 0.0
    for n, (path, a, b) in enumerate(items):
        if n:
            segs.append(("pause", gap)); dur += gap
        at.append(len(segs)); segs.append(("book", path, a, b)); dur += b - a
    return at, round(dur, 2)


def scene(ep, segs, parts):
    body = "\n  ".join([top(ep["tag"], ep.get("tag_en", True))] + parts)
    return dict(cls="light white", segs=segs, html=CSS + WCSS + f'<div class="cam">\n  {body}\n</div>{FILM}')


def quiz(ep, line, card_y, card, answers, cd_y, ans_y, ans_step=230, extra=()):
    """Narrator line, a card with the question, a countdown, then the answer(s) from the book."""
    segs = [("ar", line), ("pause", 2.1)]
    at, dur = cuts(segs, [a["cut"] for a in answers])
    parts = list(extra) + [lay(card_y, 50, card, 980), lay(cd_y, 350, WCOUNTDOWN)]
    for n, (c, a) in enumerate(zip(at, answers)):
        parts.append(lay(ans_y + n * ans_step, 50, xcard(a["en"], a["ar"], "", c, cls="acard" + (" sm" if len(answers) > 1 else ""), sfx="ding"), 980))
    parts.append(lay(ans_y + (len(answers) - 1) * ans_step + (310 if len(answers) == 1 else 220), 0, src("من تسجيلات " + ep["label"], str(at[0]), dur), 1080))
    return segs, parts


def rule_episode(ep):
    h, r, q, c = ep["hook"], ep["rule"], ep["q"], ep["cta"]
    eyebrow = lay(250, 0, f'<div class="eyebrow">{ep["book"]}</div>', 1080)
    # 1. Hook
    if h.get("quiz"):
        segs, parts = quiz(ep, h["line"], h["card_y"], h["card"], h["quiz"], h["cd_y"], h["ans_y"],
                           extra=[lay(300, 0, head(h["head"], h.get("size", 92)), 1080)] + [lay(y, 0, x, 1080) for y, x in h.get("rows", [])])
        hook = scene(ep, segs, parts)
    else:
        hook = scene(ep, [("ar", h["line"]), ("pause", h.get("hold", 0.4))],
                     [lay(330, 0, head(h["head"], h.get("size", 92)), 1080)] + [lay(y, 0, x, 1080) for y, x in h.get("rows", [])])
    # 2. The rule
    rule = scene(ep, [("ar", r["line"]), ("pause", r.get("hold", 0.5))],
                 [eyebrow] + [lay(y, x0, x, w) for y, x0, x, w in r["rows"]])
    # 3. Examples from the book
    segs = []
    at, dur = cuts(segs, [e["cut"] for e in ep["ex"]])
    parts = [eyebrow] + [lay(330 + n * 400, 50, xcard(e["en"], e["ar"], e["pic"], c_), 980) for n, (c_, e) in enumerate(zip(at, ep["ex"]))]
    parts.append(lay(330 + len(ep["ex"]) * 400 + 40, 0, src("من تسجيلات " + ep["label"], "0", dur), 1080))
    ex = scene(ep, segs + [("pause", 0.3)], parts)
    # 4. Challenge
    segs, parts = quiz(ep, q["line"], 330, q["card"], q["answers"], q.get("cd_y", 700), q.get("ans_y", 1110),
                       extra=[lay(250, 0, '<div class="eyebrow">YOUR TURN 🔥</div>', 1080)])
    chal = scene(ep, segs, parts)
    # 5. Comment call with the rule on one card
    cta = scene(ep, [("ar", c["line"])], [
        lay(270, 0, head(c["head"], 84), 1080),
        lay(500, 50, f'<div class="wbox summary a" data-c="0" data-d="0.3" data-fx="pop" data-sfx="pop"><div class="h">📌 القاعدة</div>{c["summary"]}</div>', 980),
        lay(c.get("sub_y", 930), 0, sub(c["sub"], 0, c.get("sub_d", 1.4), 58), 1080),
        lay(c.get("sub_y", 930) + 200, 0, '<div class="wordmark a" data-c="0" data-d="2.2" data-fx="pop" data-sfx="pop"><img src="balbal-mark.svg" alt="" style="width:96px;height:96px"><span style="font-size:80px">بُلبُل</span></div>', 1080),
        lay(c.get("sub_y", 930) + 370, 0, '<div class="sub a" data-c="0" data-d="2.6" data-fx="up" style="font-family:TSerif;font-size:56px;color:var(--ink)">كل جملة في كتب بلبل <span style="color:var(--brand)">تنطق</span> 🔊</div>', 1080),
        lay(c.get("sub_y", 930) + 480, 0, '<div class="sub a" data-c="0" data-d="3.0" data-fx="up" style="font-size:42px">🔗 الرابط في البايو</div>', 1080),
    ])
    return dict(tag="Balbal", template="brand.html", sfx=True, scenes=[hook, rule, ex, chal, cta])


def acard_q(ar, en, pic):
    """The challenge card: the situation in Arabic, then the sentence with a blank (or a question)."""
    return (f'<div class="wbox xcard qcard a" data-c="0" data-fx="pop" data-sfx="pop"><span class="pic">{pic}</span>'
            + (f'<div class="ar">{ar}</div>' if ar else "") + (f'<div class="s">{en}</div>' if en else "") + "</div>")


BLANK = '<span class="blank"></span>'

# The narrator's takes are sped up 1.1x; data-d values below are word starts from ElevenLabs divided by 1.1.
RULE_EPISODES = {
    # 1. have / get something done (Book 4, Unit 6)
    "rule1": dict(
        tag="have it done", book="BOOK 4 · UNIT 6", label="كتاب بلبل 4",
        hook=dict(line="قصّيت شعرك عند الحلاق؟ لا تقول: آي كت ماي هير!",
                  head='قصّيت شعرك<br>عند <span class="hl" data-c="0" data-d="0.9">الحلاق</span>؟ 💈',
                  hold=1.1, rows=[(640, pill("I cut my hair ✂️", "0", 2.5))]),
        rule=dict(line="معناها قصّيته بنفسك! إذا أحد سوّاه لك: هاف أو قِت، بعدها الشي، وبعدها التصريف الثالث.",
                  rows=[(330, 0, pill("I cut my hair ✂️", "0", 0.0, strike=0.8), 1080),
                        (490, 0, sub("= قصّيته بنفسك! 😂", 0, 0.8, 58), 1080),
                        (680, 0, sub("إذا أحد سوّاه لك 💈", 0, 2.1, 54), 1080),
                        (810, 0, formula(tok("have / get", 0, 3.67), tok("الشي", 0, 5.85, "my hair", "ar"), tok("V3", 0, 7.13, "التصريف الثالث", "hot")), 1080)]),
        ex=[dict(cut=("/books/b4/6.3.mp3", 36.72, 38.5), en="I [get my hair cut] every month.", ar="أقصّ شعري (عند الحلاق) كل شهر.", pic="💇‍♂️"),
            dict(cut=("/books/b4/6.3.mp3", 40.45, 41.85), en="We [had the house painted].", ar="صبغنا البيت (جبنا صبّاغ).", pic="🏠🎨")],
        q=dict(line="سيارتك بتروح الصيانة بكرة… كيف تقولها؟",
               card=acard_q("سيارتك بتروح الصيانة بكرة", "", "🚗🔧"),
               answers=[dict(cut=("/books/b4/6.3.mp3", 43.22, 45.2), en="I'm [having my car serviced] tomorrow.", ar="بوديها الصيانة بكرة.")]),
        cta=dict(line="كم مرة قلتها غلط؟ اعترف بالتعليقات!", head='كم مرة <span class="hl" data-c="0" data-d="0.58">قلتها</span> غلط؟ 😅',
                 summary=formula(tok("have / get", 0, 0.5), tok("الشي", 0, 0.6, "", "ar"), tok("V3", 0, 0.7, "", "hot")),
                 sub="اعترف في التعليقات 👇", sub_d=1.64),
    ),
    # 2. for / since (Book 3, Unit 1)
    "rule2": dict(
        tag="for · since", book="BOOK 3 · UNIT 1", label="كتاب بلبل 3",
        hook=dict(line="ساكن بالرياض من ألفين وسبعتعش… تقول فور، ولا سِنس؟ جاوب الحين!", size=110,
                  head='<span class="en">for</span> ولا <span class="hl en" data-c="0" data-d="3.85">since</span>؟ 🤔',
                  card_y=490, card=acard_q("", f"I've lived in Riyadh {BLANK} 2017.", "🏙️"),
                  cd_y=810, ans_y=1210,
                  quiz=[dict(cut=("/books/b3/1.4.mp3", 7.6, 10.15), en="I've lived in Riyadh [since] 2017.", ar="ساكن بالرياض من ٢٠١٧")]),
        rule=dict(line="سِنس مع البداية: سنة، أو يوم، أو ساعة. وفور مع المدة: خمس سنين، أو ساعتين.",
                  rows=[(340, 50, rrow("since + <i>2017 · Monday · 9 am</i>", "مع البداية 🏁", 0, 0.0, "col"), 980),
                        (600, 50, rrow("for + <i>five years · two hours</i>", "مع المدة ⏳", 0, 4.33, "col"), 980),
                        (880, 0, sub("since = من متى؟ &nbsp;·&nbsp; for = كم صار لك؟", 0, 6.04, 46), 1080)]),
        ex=[dict(cut=("/books/b3/1.2.mp3", 121.56, 123.2), en="I've lived here [for five years].", ar="ساكن هنا من خمس سنين.", pic="🏡")],
        q=dict(line="وهذي؟", cd_y=800, ans_y=1210,
               card=acard_q("معي رخصة قيادة من ٢٠٢٠", f"I've had my driving licence {BLANK} 2020.", "🚘"),
               answers=[dict(cut=("/books/b3/1.2.mp3", 59.03, 61.55), en="I've had my driving licence [since] 2020.", ar="معي رخصة من ٢٠٢٠.")]),
        cta=dict(line="من متى ساكن في مدينتك؟ اكتبها بالإنجليزي تحت!", head='من متى ساكن<br>في <span class="hl" data-c="0" data-d="0.9">مدينتك</span>؟ 🏙️',
                 summary='<div class="fx" style="flex-direction:column;align-items:center;gap:14px"><div class="pill good" style="font-size:52px">since + بداية 🏁</div><div class="pill good" style="font-size:52px">for + مدة ⏳</div></div>',
                 sub="اكتبها بالإنجليزي تحت 👇", sub_d=1.82, sub_y=1010),
    ),
    # 3. stop + -ing / stop + to (Book 5, Unit 4)
    "rule3": dict(
        tag="stop + ing / to", book="BOOK 5 · UNIT 4", label="كتاب بلبل 5",
        hook=dict(line="نفس الكلمة… بس معناها ينقلب مية وثمانين درجة!",
                  head='كلمة وحدة<br><span class="hl" data-c="0" data-d="1.96">تقلب</span> المعنى 🔄',
                  rows=[(660, '<div class="fx" style="align-items:center;gap:30px"><span class="tok a" data-c="0" data-d="0.3" data-fx="pop" data-sfx="tap"><b>stop + ing</b></span><span class="vs a" data-c="0" data-d="1.96" data-fx="pop" data-sfx="wrong">≠</span><span class="tok a" data-c="0" data-d="0.65" data-fx="pop" data-sfx="tap"><b>stop + to</b></span></div>')]),
        rule=dict(line="ستوب مع آي إن جي: بطّلت الشي. وستوب مع تو: وقفت عشان تسوّيه.",
                  rows=[(360, 50, rrow("stop + <i>-ing</i>", "بطّلت الشي 🚭", 0, 0.0), 980),
                        (580, 50, rrow("stop + <i>to</i>", "وقفت عشان تسوّيه 🛑", 0, 3.35), 980)]),
        ex=[dict(cut=("/books/b5/4.3.mp3", 44.14, 45.3), en="I [stopped smoking].", ar="تركت الدخان.", pic="🚭"),
            dict(cut=("/books/b5/4.3.mp3", 45.55, 46.68), en="I [stopped to rest].", ar="وقفت عشان أرتاح.", pic="🛑😮‍💨")],
        q=dict(line="ونفس الشي مع ريممبر! وش الفرق؟", cd_y=760, ans_y=1170,
               card=acard_q("وش الفرق؟ 🤔", "I remember meeting her.<br>Remember to call her.", "🧠"),
               answers=[dict(cut=("/books/b5/4.3.mp3", 38.28, 39.6), en="I [remember meeting] her.", ar="أتذكّر إني قابلتها"),
                        dict(cut=("/books/b5/4.3.mp3", 40.05, 41.12), en="[Remember to] call her.", ar="لا تنسى تتصل فيها")]),
        cta=dict(line="اكتب جملة فيها ستوب تحت!", head='جرّبها <span class="hl" data-c="0" data-d="0.3">أنت</span> ✍️',
                 summary=('<div class="wbox rrow" style="width:100%;box-sizing:border-box;box-shadow:none"><span class="m">بطّلت 🚭</span><span class="f">stop + <i>-ing</i></span></div>'
                          '<div class="wbox rrow" style="width:100%;box-sizing:border-box;box-shadow:none"><span class="m">وقفت عشان 🛑</span><span class="f">stop + <i>to</i></span></div>'),
                 sub="اكتب جملة فيها stop 👇", sub_d=0.9, sub_y=1010),
    ),
    # 4. he / she / it + s (Book 1, Unit 9)
    "rule4": dict(
        tag="he · she · it + s", book="BOOK 1 · UNIT 9", label="كتاب بلبل 1",
        hook=dict(line="حرف واحد… يغلط فيه حتى اللي إنجليزيتهم قوية!",
                  head='حرف واحد<br><span class="hl" data-c="0" data-d="1.24">يفضحك</span> 😬',
                  rows=[(640, pill("She work_ in a hospital.", "0", 0.5, mk="🤔")),
                        (860, sub("وش الناقص؟", 0, 1.96, 58))]),
        rule=dict(line="مع هي، وهو، وإت: الفعل ياخذ إس في المضارع البسيط.",
                  rows=[(340, 50, rrow("he · she · it + work<i>s</i>", "الفعل ياخذ s ✅", 0, 0.0, "col"), 980),
                        (600, 50, rrow("I · you · we · they + work", "بدون s", 0, 3.27, "col off"), 980)]),
        ex=[dict(cut=("/books/b1/9.3.mp3", 34.28, 35.68), en="She [works] in a hospital.", ar="تشتغل في مستشفى.", pic="👩‍⚕️"),
            dict(cut=("/books/b1/2.1.mp3", 67.2, 68.2), en="He [goes] to bed late.", ar="ينام متأخر.", pic="🛏️")],
        q=dict(line="كمّلها: عمّي يسكن في الطايف.",
               card=acard_q("عمّي يسكن في الطايف", f"My uncle {BLANK} in Taif. <span style='color:var(--muted);font-size:44px'>(live)</span>", "🏔️"),
               answers=[dict(cut=("/books/b2/1.1.mp3", 16.46, 17.95), en="My uncle [lives] in Taif.", ar="عمّي يسكن في الطايف.")]),
        cta=dict(line="جبتها قبل ما يخلص العداد؟ اكتب تحت!", head='جبتها قبل <span class="hl" data-c="0" data-d="1.2">العدّاد</span>؟ ⏱️',
                 summary='<div class="pill good" style="font-size:56px">he · she · it + s</div>',
                 sub="اكتب «جبتها» تحت 👇", sub_d=2.07, sub_y=900),
    ),
}

RULES = {slug: rule_episode(ep) for slug, ep in RULE_EPISODES.items()}
