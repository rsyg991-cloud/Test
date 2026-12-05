"""The Balbal ad (site hero + TikTok): premium look on motion/brand.html, same narration as REELS["brand"].
Layout is absolute on a 1080x1920 canvas; data-c/data-d timing as in spec.py."""
import random

SPINE = "#0b3a5e"
FILM = '<div class="vig"></div><div class="grain"></div>'


def book(i, w, spin, sheen=None, ph=0.0, shadow=True):
    """A 3D book with cover c{i}.png. spin = "ry0,ry1,rx0,rx1" across the scene."""
    h, d = round(w * 1.415), round(w * 0.12)
    sh = f'<div class="sheen" data-c="{sheen[0]}" data-d="{sheen[1]}"></div>' if sheen else ""
    shade = f'<div class="shadow" style="width:{w * 1.2:.0f}px;height:{w * 0.22:.0f}px;left:{-w * 0.1:.0f}px;top:{h + 30}px"></div>' if shadow else ""
    return (f'<div class="stage3d" style="position:relative;width:{w}px;height:{h}px">{shade}'
            f'<div class="b3" data-spin="{spin}" data-ph="{ph}" style="--w:{w}px;--h:{h}px;--d:{d}px;--c:{SPINE}">'
            f'<div class="b3-back"></div><div class="b3-spine"></div><div class="b3-pages"></div><div class="b3-top"></div>'
            f'<div class="b3-front"><img src="c{i}.png" alt="">{sh}</div></div></div>')


def qr(n=21, seed=7):
    rnd = random.Random(seed)
    cells = [[rnd.random() < 0.45 for _ in range(n)] for _ in range(n)]
    for oy, ox in ((0, 0), (0, n - 7), (n - 7, 0)):
        for y in range(-1, 8):
            for x in range(-1, 8):
                if 0 <= oy + y < n and 0 <= ox + x < n:
                    cells[oy + y][ox + x] = 0 <= y <= 6 and 0 <= x <= 6 and (y in (0, 6) or x in (0, 6) or (2 <= y <= 4 and 2 <= x <= 4))
    return "".join("<i></i>" if c else '<i class="o"></i>' for row in cells for c in row)


def lay(top, left, inner, w=None, extra=""):
    if 'class="chip' in inner:
        extra += "z-index:6;"
    width = f"width:{w}px;" if w else ""
    return f'<div class="lay" style="top:{top}px;left:{left}px;{width}{extra}">{inner}</div>'


def sbar():
    return '<div class="sbar"><span>بلبل</span><img src="balbal-mark.svg" alt=""></div>'


WA_ICON = ('<svg viewBox="0 0 64 64"><path fill="#fff" d="M32 6C17.6 6 6 17 6 30.6c0 5 1.6 9.6 4.3 13.5L7 58l14.4-3.9c3.2 1.4 6.8 2.2 10.6 2.2 '
           '14.4 0 26-11 26-24.6S46.4 6 32 6z"/><path fill="#18a957" d="M24.5 19.5c-.6-1.3-1.2-1.3-1.8-1.3h-1.5c-.5 0-1.4.2-2.1 1-.7.8-2.8 2.7-2.8 6.6s2.9 7.6 3.3 8.2'
           'c.4.5 5.6 8.6 13.7 11.7 6.7 2.6 8.1 2.1 9.5 2 1.5-.1 4.7-1.9 5.4-3.8.7-1.9.7-3.5.5-3.8-.2-.3-.7-.5-1.5-.9s-4.7-2.3-5.4-2.5c-.7-.3-1.3-.4-1.8.4'
           '-.5.8-2.1 2.5-2.5 3-.5.5-.9.6-1.7.2-.8-.4-3.3-1.2-6.3-3.8-2.3-2-3.9-4.5-4.3-5.3-.5-.8 0-1.2.3-1.6.4-.4.8-.9 1.2-1.4.4-.5.5-.8.8-1.4.3-.5.1-1-.1-1.4'
           '-.2-.3-1.7-4.2-2.4-5.8z"/></svg>')

S1 = f"""<div class="cam">
  {lay(250, 0, '<div class="h1 a" data-c="0" data-d="0.1" data-fx="blur">كتب إنجليزي</div><div class="h1 a sky" data-c="0" data-d="0.7" data-fx="blur">تنطق.</div>', 1080)}
  {lay(700, 305, book(2, 470, "-42,-16,12,6", sheen=(0, 1.3)))}
  {lay(740, 24, '<div class="chip a" data-c="0" data-d="1.5" data-fx="pop" data-sfx="pop"><span class="en">explore</span> 🔊</div>')}
  {lay(1040, 760, '<div class="chip a" data-c="0" data-d="2.0" data-fx="pop" data-sfx="pop"><span class="en">castle</span> 🔊</div>')}
  {lay(1300, 24, '<div class="chip a" data-c="0" data-d="2.5" data-fx="pop" data-sfx="pop"><span class="en">neighbour</span> 🔊</div>')}
  {lay(1450, 0, '<div class="center a" data-c="0" data-d="0.4" data-fx="up"><span class="wave" data-amp="70"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span></div>', 1080)}
  {lay(1620, 0, '<div class="wordmark a" data-c="0" data-d="4.8" data-fx="up" data-sfx="whoosh"><img src="balbal-mark.svg" alt=""><span>بُلبُل</span><span class="lat">Balbal</span></div>', 1080)}
</div>{FILM}"""

LEVELS = ["A0", "A1", "A2", "B1", "B1+", "B2", "C1", "IELTS"]
shelf = "".join(
    lay(660 + (k // 4) * 420, 790 - (k % 4) * 245,
        f'<div class="a" data-c="0" data-d="{0.5 + 0.3 * k:.1f}" data-fx="rise" data-len="0.9"{" data-sfx=\"tap\"" if k % 2 == 0 else ""}>'
        + book(k, 180, "-30,-18,8,5", ph=k * 0.7)
        + f'<div class="mono center" style="font-size:30px;color:var(--sky);margin-top:44px">{lv}</div></div>')
    for k, lv in enumerate(LEVELS))
S2 = f"""<div class="cam">
  {lay(220, 0, '<div class="eyebrow a" data-c="0" data-fx="up">8 LEVELS · A0 → C1</div>', 1080)}
  {lay(300, 0, '<div class="h2 a" data-c="0" data-d="0.1" data-fx="blur">ثمانية مستويات،<br>طريق <span class="sky">واحد</span>.</div>', 1080)}
  {shelf}
  {lay(1560, 60, '<div class="glass a center" data-c="0" data-d="5.6" data-fx="up" style="padding:30px 10px;width:300px"><div class="serif" style="font-size:84px;line-height:1"><span data-c="0" data-d="5.7" data-count="6000" data-pre="+">0</span></div><div class="sub" style="font-size:36px">كلمة</div></div>')}
  {lay(1560, 390, '<div class="glass a center" data-c="0" data-d="4.0" data-fx="up" style="padding:30px 10px;width:300px"><div class="serif en" style="font-size:84px;line-height:1">IELTS</div><div class="sub" style="font-size:36px">تحضير للاختبار</div></div>')}
  {lay(1560, 720, '<div class="glass a center" data-c="0" data-d="9.3" data-fx="up" style="padding:30px 10px;width:300px"><div class="serif" style="font-size:84px;line-height:1">عربي</div><div class="sub" style="font-size:36px">مصمم لك</div></div>')}
</div>{FILM}"""

S3 = f"""<div class="cam">
  {lay(200, 0, '<div class="h2 a" data-c="0" data-fx="blur">من الورق…<br>إلى <span class="hl" data-c="0" data-d="0.9">جوالك</span>.</div>', 1080)}
  {lay(880, 50, book(2, 330, "-26,-18,10,6", sheen=(0, 0.4)))}
  {lay(1470, 30, '<div class="card a" data-c="0" data-d="1.6" data-fx="left" style="padding:30px 32px"><div class="k">رمز التفعيل</div><div class="mono" style="font-size:44px">B2-K7Q4-M9XP</div></div>', 440)}
  <svg class="lay" style="top:0;left:0;z-index:3" width="1080" height="1920"><path d="M 440 1500 C 560 1420, 470 1060, 560 880" fill="none" stroke="#4cc3f5" stroke-width="7" stroke-linecap="round" data-c="0" data-d="1.9" data-draw="640" data-len="0.6" style="filter:drop-shadow(0 0 12px #4cc3f5)"/></svg>
  {lay(520, 500, '<div class="phone a" data-c="0" data-d="0.2" data-fx="right" style="--pw:540px;--ph:1000px"><div class="screen">' + sbar() + '''
     <div class="slabel">ACTIVATE</div><div class="stitle">فعّل كتابك</div>
     <div class="codebox"><span class="type" data-c="0" data-d="2.0" data-tdur="0.7">B2-K7Q4-M9XP</span></div>
     <div class="btn">فعّل</div>
     <div class="tap a" data-c="0" data-d="2.8" data-fx="tap" data-sfx="tap" style="top:500px;left:250px"></div>
     <div class="toast a" data-c="0" data-d="2.95" data-fx="pop" data-sfx="ding">✓ انفتح كتابك</div>
     <div class="wrow a" data-c="0" data-d="3.3" data-fx="up"><span class="pic">📗</span><span class="m">كتاب ٢ · الإنجليزية اليومية</span></div>
  </div></div>''')}
</div>{FILM}"""

S4 = f"""<div class="cam">
  {lay(190, 0, '<div class="h2 a" data-c="0" data-fx="blur">اضغطها…<br><span class="sky">واسمعها</span>.</div>', 1080)}
  {lay(470, 0, '<div class="center"><span class="wave" data-c="1" data-dur="3.8" data-amp="60"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span></div>', 1080)}
  {lay(640, 250, '<div class="phone a" data-c="0" data-d="0.2" data-fx="up" style="--pw:580px;--ph:1040px"><div class="screen">' + sbar() + '''
     <div class="slabel">BOOK 2 · UNIT 4</div><div class="stitle">Holidays · الإجازات</div>
     <div class="wrow"><span class="pic">🏰</span><span class="w">castle</span><span class="m">قلعة</span></div>
     <div class="wrow"><span class="pic">🧭</span><span class="w">guide</span><span class="m">مرشد سياحي</span></div>
     <div class="wrow" data-c="1" data-dur="1.1"><span class="pic">🧭</span><span class="w">explore</span><span class="m">يستكشف</span><span class="spk">🔊</span></div>
     <div class="wrow"><span class="pic">🗣️</span><span class="w">local</span><span class="m">محلي</span></div>
     <div class="wrow"><span class="pic">🗿</span><span class="w">statue</span><span class="m">تمثال</span></div>
     <div class="tap a" data-c="1" data-d="-0.3" data-fx="tap" data-sfx="tap" style="top:550px;left:300px"></div>
  </div></div>''')}
  {lay(1480, 50, '<div class="glass a" data-c="2" data-d="-0.2" data-fx="up" style="padding:34px 40px;background:linear-gradient(160deg,rgba(11,94,142,.92),rgba(10,37,64,.92))"><div class="en" style="font-size:50px;font-weight:700;line-height:1.3">We want to <span class="en hl" data-c="2" data-d="0.4">explore</span> the old town on foot.</div><div class="sub" style="font-size:38px;margin-top:12px;text-align:right">نبغى نستكشف البلدة القديمة مشيًا.</div></div>', 980)}
</div>{FILM}"""

QR = qr()
S5 = f"""<div class="cam">
  {lay(180, 0, '<div class="h2 a" data-c="0" data-fx="blur">امسح الرمز…<br><span class="hl" data-c="0" data-d="1.4">واسمع المحادثة</span>.</div>', 1080)}
  {lay(1390, 90, '<div class="a" data-c="0" data-fx="up" style="perspective:1400px"><div class="page" style="transform:rotateX(52deg);transform-origin:50% 100%;width:900px;height:620px"><div class="ttl">12.4 · Conversation</div><div class="ln" style="width:90%"></div><div class="ln" style="width:75%"></div><div class="ln" style="width:82%"></div><div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:20px"><div class="qr" style="width:210px;height:210px">' + QR + '</div><div style="display:flex;flex-direction:column;gap:18px;width:520px"><div class="ln"></div><div class="ln" style="width:80%"></div><div class="ln" style="width:60%"></div></div></div></div></div>', 900)}
  {lay(470, 250, '<div class="phone a" data-c="0" data-d="0.3" data-fx="down" style="--pw:580px;--ph:1040px"><div class="screen" style="background:#0c1a29;padding:0">' + '''
     <div class="lay" style="top:250px;left:70px;width:400px;height:400px"><div class="qr" style="width:400px;height:400px;opacity:.92">''' + QR + '''</div>
       <div class="frame" style="inset:-30px"><b></b><b></b><b></b><b></b></div>
       <div class="scanline" data-osc="170" style="top:195px"></div></div>
     <div class="lay center" style="top:760px;left:0;width:540px;font-size:34px;font-weight:700;color:#cfe6f5">وجّه الكاميرا على الرمز</div>
     <div class="lay a" data-c="1" data-d="-0.35" data-fx="blur" data-len="0.4" style="inset:0;background:var(--surface);padding:106px 30px 30px;display:flex;flex-direction:column;gap:18px;color:var(--ink)">''' + sbar() + '''
       <div class="slabel">BOOK 2 · 12.4 · CONVERSATION</div>
       <div class="kl" data-c="1" data-dur="3.6"><b>A</b>Hi! I'm Nawaf. We've just moved in next door.</div>
       <div class="kl" data-c="1" data-d="4.2" data-dur="3.8"><b>B</b>Welcome! I'm Saud. Have you met the other neighbours yet?</div>
       <div class="kl"><b>A</b>Not yet. We've only met the man in the grocery.</div>
       <div class="center" style="margin-top:auto"><span class="wave" data-c="1" data-dur="7.9" data-amp="46"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span></div>
     </div>
  </div></div>''')}
</div>{FILM}"""

S6 = f"""<div class="cam">
  {lay(190, 0, '<div class="h2 a" data-c="0" data-fx="blur">بطاقات <span class="sky">ذكية</span>.</div>', 1080)}
  {lay(470, 250, '<div class="ghost" style="transform:rotate(7deg) translate(30px,20px)"></div>')}
  {lay(470, 190, '<div class="ghost" style="transform:rotate(-5deg)"></div>')}
  {lay(470, 220, '<div class="stage3d a" data-c="0" data-d="0.2" data-fx="zoom"><div class="fc" data-c="0" data-d="0.9" data-flip="1"><div class="front"><span style="font-size:120px">🏰</span><span class="big en">castle</span><span style="font-size:34px;color:var(--muted);font-weight:700">وش معناها؟</span></div><div class="back"><span class="big">قلعة</span><span class="ex">The castle is on the hill.</span></div></div></div>')}
  {lay(1420, 110, '''<div class="tl a" data-c="0" data-d="1.9" data-fx="up"><div class="rail"></div><div class="fill" data-c="0" data-d="2.2" data-grow="1.6" data-to="88"></div>
     <div class="st"><span class="dot">✓</span>اليوم</div><div class="st a" data-c="0" data-d="2.5" data-fx="pop" data-sfx="tap"><span class="dot">٣</span>بعد ٣ أيام</div>
     <div class="st a" data-c="0" data-d="3.0" data-fx="pop" data-sfx="tap"><span class="dot">٧</span>بعد أسبوع</div><div class="st a" data-c="0" data-d="3.5" data-fx="pop" data-sfx="tap"><span class="dot">٣٠</span>بعد شهر</div></div>''', 860)}
  {lay(1660, 0, '<div class="sub a" data-c="0" data-d="4.0" data-fx="up">ترجع لك الكلمة قبل ما تنساها</div>', 1080)}
</div>{FILM}"""

S7 = f"""<div class="cam">
  {lay(180, 0, '<div class="h2 a" data-c="0" data-fx="blur">تمارين…<br><span class="hl" data-c="0" data-d="0.9">تتصحّح فورًا</span>.</div>', 1080)}
  {lay(560, 420, '<div class="phone a" data-c="0" data-d="0.2" data-fx="right" style="--pw:560px;--ph:1040px"><div class="screen">' + sbar() + '''
     <div class="slabel">PRACTICE · UNIT 4</div><div class="stitle">وش معنى <span class="en" style="color:var(--brand)">explore</span>؟</div>
     <div class="opt"><span>يسافر</span></div>
     <div class="opt" data-c="0" data-d="2.85" data-dur="9"><span>يستكشف</span><span>✓</span></div>
     <div class="opt"><span>يرجع</span></div>
     <div class="opt"><span>يبني</span></div>
     <div class="tap a" data-c="0" data-d="2.7" data-fx="tap" data-sfx="ding" style="top:490px;left:250px"></div>
     <div class="toast a" data-c="0" data-d="3.1" data-fx="pop">صح! 🎉</div>
  </div></div>''')}
  {lay(860, 50, '<div class="ring a" data-c="0" data-d="3.3" data-fx="pop"><svg viewBox="0 0 300 300"><circle cx="150" cy="150" r="128" fill="none" stroke="#d2e7f5" stroke-width="22"/><circle cx="150" cy="150" r="128" fill="none" stroke="#1f9d5a" stroke-width="22" stroke-linecap="round" data-c="0" data-d="3.4" data-fill="804" data-to="0.9"/></svg><div class="n">9/10<small>إجابات صح</small></div></div>')}
</div>{FILM}"""

S8 = f"""<div class="cam">
  {lay(170, 0, '<div class="wordmark a" data-c="0" data-fx="up" style="transform-origin:center"><img src="balbal-mark.svg" alt="" style="width:100px;height:100px"><span style="font-size:84px">بُلبُل</span></div>', 1080)}
  {lay(360, 0, '<div class="h2 a" data-c="0" data-d="0.1" data-fx="blur">والأسعار؟</div>', 1080)}
  {lay(600, 560, '<div class="pcard glass a" data-c="0" data-d="0.9" data-fx="up" data-sfx="pop"><div class="v">24 <small>ريال</small></div><div class="lbl">المستوى الواحد</div></div>')}
  {lay(600, 100, '<div class="pcard glass best a" data-c="0" data-d="3.5" data-fx="up" data-sfx="pop"><span class="ribbon">الأوفر</span><div class="v">49 <small>ريال</small></div><div class="lbl">ثلاثة مستويات</div><div class="was">بدل 72 ريال<i data-c="0" data-d="6.3"></i></div></div>')}
  {lay(1120, 0, '<div class="center a" data-c="1" data-fx="pop" data-sfx="pop"><span class="urgent" data-c="1" data-pulse="1">⏳ الأسعار راح تزيد، الحق!</span></div>', 1080)}
  {lay(1330, 110, '<div class="wa a" data-c="2" data-fx="pop" data-sfx="ding"><span data-c="2" data-pulse="1" style="display:flex;align-items:center;gap:24px">' + WA_ICON + 'اطلب الآن من واتساب</span></div>', 860)}
  {lay(1540, 0, '<div class="num a" data-c="2" data-d="0.5" data-fx="up">057 531 6741</div>', 1080)}
  {lay(1630, 0, '<div class="url a" data-c="2" data-d="0.9" data-fx="up">balbalbook.vercel.app</div>', 1080)}
  {lay(1730, 0, '<div class="center a sub" data-c="2" data-d="2.4" data-fx="up" style="font-family:TSerif;font-size:58px;color:#fff">كتب إنجليزي <span class="sky">تنطق</span>.</div>', 1080)}
</div>{FILM}"""


def ad(brand):
    """Same segments as the brand reel, new art direction."""
    html = [S1, S2, S3, S4, S5, S6, S7, S8]
    cls = ["dark", "dark", "light", "dark", "light", "dark", "light", "dark"]
    scenes = []
    for sc, h, c in zip(brand["scenes"], html, cls):
        d = dict(segs=sc["segs"], html=h, cls=c)
        if sc is brand["scenes"][0]:
            d["talk"] = 0
        scenes.append(d)
    return dict(tag="Balbal", template="brand.html", sfx=True, scenes=scenes)
