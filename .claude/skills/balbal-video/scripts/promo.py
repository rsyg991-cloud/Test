"""Promo «مو لازم تبتعث»: Balbal's offer in the notebook style (white lined paper, pale-blue bubbles, a caption box
under every line, one full-bleed sky scene with the bird). Short scenes, one narrator line each.

Only real features and prices (content/site.json). data-d values are seconds into the scene's narrator line.

Voice: ElevenLabs "Mansour" (5HAezIQAaoSgJypcI0NP), the closest match to the notebook-style reference video,
eleven_v4, not sped up (TEMPO=1.0), so word starts go into T as ElevenLabs gives them. Normal lines are plain;
the high points (جاك بلبل, the prices, the order line) start with the [excited] tag, as the reference rises there."""
import random

from ad import WA_ICON, lay, qr, sbar
from say import CSS
from rules import WCSS

NCSS = """<style>
.scene.light.note { background: repeating-linear-gradient(to bottom, transparent 0 70px, #e3edf6 70px 72px), #fbfdff; }
.scene.light.skyfull { background: #4CC3F5; }
.bub { position: absolute; border-radius: 50%; }
.bub.f { background: #c8ebfb; }
.bub.o { border: 3px solid #d4e6f3; }
.ph { font-family: "TSerif"; font-size: 132px; line-height: 1.12; color: var(--navy); text-align: right; }
.ph .w { display: inline-block; }
.ph .hl { padding: 0 8px; }
.cap { display: inline-block; background: #fff; border: 4px solid var(--navy); border-radius: 18px; padding: 16px 30px; font-size: 48px; font-weight: 900; color: var(--navy); max-width: 940px; line-height: 1.35; }
.ok { display: inline-flex; width: 104px; height: 104px; border-radius: 50%; background: #1f8a4c; color: #fff; align-items: center; justify-content: center; font-size: 64px; font-family: "TSans"; font-weight: 900; vertical-align: middle; }
.opt2 { display: flex; align-items: center; gap: 30px; padding: 34px 44px; background: #fff; border: 3px solid #d9e7f2; border-radius: 34px; box-shadow: 0 20px 50px rgba(10,37,64,.08); }
.opt2 .ic { font-size: 96px; line-height: 1; }
.opt2 .tx { display: flex; flex-direction: column; gap: 4px; }
.opt2 .tx b { font-family: "TSerif"; font-size: 76px; font-weight: 400; color: var(--navy); line-height: 1.1; position: relative; }
.opt2 .tx small { font-size: 44px; color: var(--muted); font-weight: 700; }
.opt2 .x { margin-right: auto; width: 110px; height: 110px; border-radius: 50%; background: #d93a2b; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 66px; font-weight: 900; }
.opt2 .cut { top: 50%; height: 10px; background: #d93a2b; }
.money { font-size: 60px; letter-spacing: 4px; }
.dots { position: relative; display: flex; justify-content: space-between; direction: ltr; padding: 0 10px; }
.dots .rail { position: absolute; left: 50px; right: 50px; top: 38px; height: 6px; background: #cfe2f0; border-radius: 3px; }
.dots .fillr { position: absolute; left: 50px; top: 38px; height: 6px; background: var(--brand); border-radius: 3px; width: 0; }
.dots .d { position: relative; display: flex; flex-direction: column; align-items: center; gap: 14px; width: 100px; }
.dots .d b { width: 82px; height: 82px; border-radius: 50%; background: var(--brand); color: #fff; font-family: "JBM"; font-size: 36px; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 8px #fbfdff; }
.dots .d small { font-family: "JBM"; font-size: 30px; color: var(--navy); font-weight: 700; white-space: nowrap; }
.dots .d.last b { background: var(--sky); color: var(--navy); }
.brk { display: flex; justify-content: space-between; direction: ltr; font-size: 36px; font-weight: 900; color: var(--muted); padding: 0 6px; }
.wphone { width: 600px; height: 1000px; border-radius: 80px; background: #fff; border: 6px solid var(--navy); position: relative; box-shadow: 0 40px 90px rgba(10,37,64,.16); }
.wphone::before { content: ""; position: absolute; top: 26px; left: 50%; width: 170px; height: 42px; margin-left: -85px; background: var(--navy); border-radius: 22px; z-index: 3; }
.wphone .in { position: absolute; inset: 0; border-radius: 74px; overflow: hidden; padding: 100px 40px 40px; display: flex; flex-direction: column; gap: 22px; background: #fff; }
.wphone .sbar img { width: 56px; height: 56px; }
.wword { font-family: "TSans"; font-weight: 900; font-size: 120px; color: var(--navy); direction: ltr; text-align: center; line-height: 1.1; }
.wmean { font-size: 50px; font-weight: 800; color: var(--brand); text-align: center; }
.wsent { font-size: 42px; font-weight: 700; color: var(--ink); direction: ltr; text-align: left; line-height: 1.4; background: #f1f8fd; border-radius: 26px; padding: 22px 26px; }
.tile { display: flex; flex-direction: column; align-items: center; gap: 14px; padding: 40px 20px 34px; background: #eaf6fd; border: 3px solid #bfe2f6; border-radius: 34px; width: 300px; }
.tile .ic { width: 120px; height: 120px; border-radius: 30px; background: #fff; display: flex; align-items: center; justify-content: center; font-size: 72px; }
.tile b { font-size: 50px; font-weight: 900; color: var(--navy); }
.code { font-family: "JBM"; font-size: 56px; direction: ltr; letter-spacing: 6px; color: var(--navy); background: #fff; border: 4px dashed var(--sky); border-radius: 26px; padding: 22px 40px; display: inline-block; }
.price { width: 440px; padding: 50px 26px 40px; text-align: center; position: relative; background: #fff; border: 3px solid #d9e7f2; border-radius: 40px; box-shadow: 0 24px 60px rgba(10,37,64,.10); }
.price .v { font-family: "TSerif"; font-size: 190px; line-height: .9; color: var(--navy); }
.price .v small { font-family: "TSans"; font-size: 50px; font-weight: 800; color: var(--muted); }
.price .lbl { font-size: 46px; font-weight: 800; color: var(--muted); margin-top: 16px; }
.price.best { background: #eaf6fd; border-color: var(--sky); }
.price .was { font-size: 40px; color: var(--muted); position: relative; display: inline-block; margin-top: 12px; font-weight: 700; }
.price .was i { position: absolute; left: -6px; right: -6px; top: 50%; height: 5px; background: #d93a2b; transform: scaleX(0); transform-origin: right; }
.meal { font-size: 120px; }
</style>"""


def bubbles(seed):
    """Pale-blue circles scattered over the page, kept off the middle band where the content sits."""
    rnd, out = random.Random(seed), []
    for n in range(16):
        s = rnd.choice([26, 34, 44, 58, 76, 96])
        x, y = rnd.randint(-20, 1040), rnd.choice([rnd.randint(20, 230), rnd.randint(1560, 1880), rnd.randint(240, 1550)])
        if 240 < y < 1550 and 160 < x < 900:
            x = rnd.choice([rnd.randint(-20, 120), rnd.randint(930, 1040)])
        cls = "f" if n % 2 else "o"
        out.append(f'<i class="bub {cls}" style="width:{s}px;height:{s}px;left:{x}px;top:{y}px"></i>')
    return f'<div class="lay" style="inset:0" data-osc="6">{"".join(out)}</div>'


def ph(words, c=0, size=132):
    """A headline that appears word by word: [(word, d), ...]; a word wrapped in [..] gets the highlighter."""
    out = []
    for w, d in words:
        if w == "/":
            out.append("<br>")
            continue
        if w.startswith("["):
            w = f'<span class="hl" data-c="{c}" data-d="{d + 0.25}">{w[1:-1]}</span>'
        out.append(f'<span class="w a" data-c="{c}" data-d="{d}" data-fx="up">{w}</span>')
    return f'<div class="ph" style="font-size:{size}px">{" ".join(out)}</div>'


def cap(text, y=1450):
    return lay(y, 0, f'<div class="center"><span class="cap a" data-c="0" data-d="0.05" data-fx="pop">{text}</span></div>', 1080)


def scene(segs, parts, seed, cls="light note", caption=None):
    body = [bubbles(seed)] + parts + ([cap(caption)] if caption else [])
    return dict(cls=cls, segs=segs, html=CSS + WCSS + NCSS + '<div class="cam">\n  ' + "\n  ".join(body) + "\n</div>")


L = dict(
    hook="تبي تتكلم إنجليزي؟ ترا مو لازم تبتعث… ولا تدخل معهد بمبلغ وقدره!",
    home="تقدر تتعلمه من بيتك… وبسعر وجبة!",
    jak="عشان كذا جاك بلبل.",
    books="ثمانية كتب، من الصفر لين الآيلتس.",
    scan="امسح الكيو آر… واسمع كل كلمة، وكل محادثة.",
    code="ومع كل كتاب كود يفتح لك الموقع: بطاقات، وتمارين، وكل التسجيلات.",
    price="المستوى بأربعة وعشرين ريال… والثلاث مستويات بتسعة وأربعين بس!",
    order="اطلبه الحين من الواتساب… الرابط في البايو!",
)

# Word starts inside each narrator line, from the ElevenLabs timings.
T = dict(
    hook=dict(q=[0.0, 0.24, 0.68], no=1.92, travel=2.35, travel_x=3.0, inst=3.6, money=4.3, inst_x=4.9),
    home=dict(w=[0.0, 0.48, 1.04], meal=2.16),
    jak=dict(mark=0.0, name=1.28),
    books=dict(eight=0.0, zero=1.44, ielts=2.72),
    scan=dict(scan=0.0, hear=1.6),
    code=dict(w=[0.0, 0.44, 0.68], code=0.96, site=1.52, cards=3.0, practice=3.76, recs=5.16),
    price=dict(one=0.76, three=2.48, was=4.1),
    order=dict(wa=0.84, bio=1.68),
)
TAP = ' data-sfx="tap"'
LEVELS = ["A0", "A1", "A2", "B1", "B1+", "B2", "C1", "IELTS"]
EXPLORE = ("/books/b2/4.2.mp3", 76.9, 77.75)


def promo():
    t = T
    h = t["hook"]
    s1 = scene([("ar", L["hook"]), ("pause", 0.3)], [
        lay(230, 70, ph([("تبي", h["q"][0]), ("تتكلم", h["q"][1]), ("[إنجليزي؟]", h["q"][2])], size=110), 940),
        lay(500, 70, '<div class="ph a" data-c="0" data-d="%s" data-fx="pop" data-sfx="pop" style="font-size:150px">مو لازم!</div>' % h["no"], 940),
        lay(760, 70, f'''<div class="opt2 a" data-c="0" data-d="{h["travel"]}" data-fx="right" data-sfx="tap"><span class="ic">✈️</span><span class="tx"><b>تبتعث<i class="cut" data-c="0" data-d="{h["travel_x"]}" data-grow="0.4" data-to="104"></i></b><small>وتسافر سنين</small></span><span class="x a" data-c="0" data-d="{h["travel_x"]}" data-fx="pop" data-sfx="wrong">✕</span></div>''', 940),
        lay(1060, 70, f'''<div class="opt2 a" data-c="0" data-d="{h["inst"]}" data-fx="right" data-sfx="tap"><span class="ic">🏫</span><span class="tx"><b>معهد<i class="cut" data-c="0" data-d="{h["inst_x"]}" data-grow="0.4" data-to="104"></i></b><small class="money a" data-c="0" data-d="{h["money"]}" data-fx="pop">💸💸💸</small></span><span class="x a" data-c="0" data-d="{h["inst_x"]}" data-fx="pop" data-sfx="wrong">✕</span></div>''', 940),
    ], 1, caption="مو لازم تبتعث… ولا معهد بمبلغ وقدره!")

    m = t["home"]
    s2 = scene([("ar", L["home"]), ("pause", 0.2)], [
        lay(330, 70, ph([("تقدر", m["w"][0]), ("تتعلمه", m["w"][1]), ("/", 0), ("من", m["w"][2]), ("[بيتك]", m["w"][2] + 0.25), ("🏠", m["w"][2] + 0.45)]), 940),
        lay(760, 0, f'<div class="center a" data-c="0" data-d="{m["meal"]}" data-fx="pop" data-sfx="pop"><span class="meal">🍔</span><div class="ph" style="text-align:center;font-size:96px">وبسعر وجبة!</div></div>', 1080),
    ], 2, caption="تقدر تتعلمه من بيتك… وبسعر وجبة!")

    j = t["jak"]
    s3 = scene([("ar", L["jak"]), ("pause", 0.3)], [
        lay(520, 290, f'<div class="a" data-c="0" data-d="{j["mark"]}" data-fx="zoom" data-sfx="pop"><img src="balbal-mark.svg" alt="" style="width:500px;height:500px"></div>', 500),
        lay(1110, 0, f'<div class="ph center a" data-c="0" data-d="{j["name"]}" data-fx="up" style="text-align:center;font-size:150px">بُلبُل</div>', 1080),
    ], 3, cls="light skyfull", caption="عشان كذا… جاك بُلبُل.")
    s3["html"] = s3["html"].replace('<div class="lay" style="inset:0" data-osc="6">', '<div class="lay" style="inset:0;display:none">', 1)

    b = t["books"]
    dots = "".join(
        f'<span class="d{" last" if i == 7 else ""} a" data-c="0" data-d="{round(b["zero"] + i * 0.14, 2)}" data-fx="pop"{TAP if i in (0, 7) else ""}><b>{i + 1}</b><small>{lv}</small></span>'
        for i, lv in enumerate(LEVELS))
    s4 = scene([("ar", L["books"]), ("pause", 0.4)], [
        lay(300, 70, ph([("[ثمانية]", b["eight"]), ("كتب", b["eight"] + 0.3), ("📚", b["eight"] + 0.5)], size=140), 940),
        lay(760, 40, f'<div class="dots"><span class="rail"></span><span class="fillr" data-c="0" data-d="{b["zero"]}" data-grow="1.2" data-to="88"></span>{dots}</div>', 1000),
        lay(980, 40, f'<div class="brk"><span class="a" data-c="0" data-d="{b["zero"]}" data-fx="up">من الصفر 🌱</span><span class="a" data-c="0" data-d="{b["ielts"]}" data-fx="up">لين الآيلتس 🎓</span></div>', 1000),
    ], 4, caption="ثمانية كتب، من الصفر لين الآيلتس.")

    s = t["scan"]
    code = qr(21, 7)
    segs = [("ar", L["scan"]), ("pause", 0.2), ("book",) + EXPLORE, ("pause", 0.9)]
    s5 = scene(segs, [
        lay(150, 70, ph([("امسح", s["scan"]), ("[الكيو آر]", s["scan"] + 0.3), ("📷", s["scan"] + 0.5)], size=110), 940),
        lay(400, 240, '<div class="wphone a" data-c="0" data-fx="up"><div class="in">' + sbar() + f'''
          <div class="lay" style="top:250px;left:100px;width:400px;height:400px"><div class="qr" style="width:400px;height:400px">{code}</div>
            <div class="frame" style="inset:-30px"><b></b><b></b><b></b><b></b></div>
            <div class="scanline" data-osc="170" style="top:195px"></div></div>
          <div class="lay a" data-c="2" data-d="-0.3" data-fx="blur" data-len="0.4" style="inset:0;background:#fff;padding:120px 40px 40px;display:flex;flex-direction:column;gap:26px">{sbar()}
            <div class="slabel">BOOK 2 · UNIT 4 · WORDS</div>
            <div style="font-size:90px;text-align:center">🧭</div>
            <div class="wword">explore</div><div class="wmean">يستكشف</div>
            <div class="center"><span class="wave" data-c="2" data-dur="0.9" data-amp="50"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span></div>
            <div class="wsent a" data-c="2" data-d="0.6" data-fx="up">We want to <span class="hl en" data-c="2" data-d="0.9">explore</span> the old town on foot.</div>
          </div></div></div>''', 600),
    ], 5, caption="امسح الكيو آر… واسمع كل كلمة 🔊")
    s5["html"] = s5["html"].replace('class="cap a" data-c="0" data-d="0.05"', 'class="cap a" data-c="0" data-d="0.05" style="font-size:44px"')

    c = t["code"]
    s6 = scene([("ar", L["code"]), ("pause", 0.3)], [
        lay(220, 70, ph([("مع", c["w"][0]), ("كل", c["w"][1]), ("كتاب", c["w"][2]), ("[كود]", c["code"]), ("🔑", c["code"] + 0.2)], size=120), 940),
        lay(520, 0, f'<div class="center a" data-c="0" data-d="{c["code"]}" data-fx="pop" data-sfx="pop"><span class="code">B2-••••-••••</span></div>', 1080),
        lay(690, 0, f'<div class="center a" data-c="0" data-d="{c["site"]}" data-fx="up" style="font-size:52px;font-weight:900;color:var(--navy)">يفتح لك الموقع 🔓</div>', 1080),
        lay(860, 50, f'''<div style="display:flex;justify-content:space-between">
          <div class="tile a" data-c="0" data-d="{c["cards"]}" data-fx="pop" data-sfx="tap"><span class="ic">🃏</span><b>بطاقات</b></div>
          <div class="tile a" data-c="0" data-d="{c["practice"]}" data-fx="pop" data-sfx="tap"><span class="ic">✍️</span><b>تمارين</b></div>
          <div class="tile a" data-c="0" data-d="{c["recs"]}" data-fx="pop" data-sfx="tap"><span class="ic">🎧</span><b>التسجيلات</b></div></div>''', 980),
    ], 6, caption="ومع كل كتاب كود يفتح لك الموقع")

    p = t["price"]
    s7 = scene([("ar", L["price"]), ("pause", 0.4)], [
        lay(220, 70, ph([("والأسعار؟", 0.0)], size=120), 940),
        lay(520, 570, f'<div class="price a" data-c="0" data-d="{p["one"]}" data-fx="up" data-sfx="pop"><div class="v">24 <small>ريال</small></div><div class="lbl">المستوى الواحد</div></div>', 440),
        lay(520, 70, f'<div class="price best a" data-c="0" data-d="{p["three"]}" data-fx="up" data-sfx="pop"><span class="ribbon">الأوفر</span><div class="v">49 <small>ريال</small></div><div class="lbl">ثلاث مستويات</div><div class="was">بدل 72 ريال<i data-c="0" data-d="{p["was"]}"></i></div></div>', 440),
    ], 7, caption="المستوى بـ24 ريال… والثلاث بـ49 بس!")

    o = t["order"]
    s8 = scene([("ar", L["order"]), ("pause", 0.2)], [
        lay(220, 0, '<div class="wordmark a" data-c="0" data-fx="up"><img src="balbal-mark.svg" alt="" style="width:120px;height:120px"><span style="font-size:110px;color:var(--navy)">بُلبُل</span></div>', 1080),
        lay(430, 0, '<div class="ph center a" data-c="0" data-d="0.2" data-fx="up" style="text-align:center;font-size:96px">كتب إنجليزي <span class="hl" data-c="0" data-d="0.6">تنطق</span>.</div>', 1080),
        lay(700, 110, f'<div class="wa a" data-c="0" data-d="{o["wa"]}" data-fx="pop" data-sfx="ding"><span data-c="0" data-pulse="1" style="display:flex;align-items:center;gap:24px">{WA_ICON}اطلبه من واتساب</span></div>', 860),
        lay(920, 0, f'<div class="center a" data-c="0" data-d="{o["wa"] + 0.4}" data-fx="up" style="font-family:JBM;font-size:56px;color:var(--navy);direction:ltr">057 531 6741</div>', 1080),
        lay(1040, 0, f'<div class="center a" data-c="0" data-d="{o["bio"]}" data-fx="up" style="font-size:52px;font-weight:900;color:var(--brand)">🔗 الرابط في البايو</div>', 1080),
    ], 8, caption="اطلبه الحين من الواتساب… الرابط في البايو!")

    return dict(tag="Balbal", template="brand.html", sfx=True, scenes=[s1, s2, s3, s4, s5, s6, s7, s8])


PROMO = {"promo1": promo()}
