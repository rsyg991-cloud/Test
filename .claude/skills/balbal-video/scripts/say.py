"""TikTok series «كلمات أغلبنا ينطقها غلط 👀»: a pronunciation challenge, three words an episode, about 25 s.
The viewer sees the word, says it during a countdown, then hears the wrong way (Arabic narrator) and the right way,
cut from the book's own recording. Layout is absolute on 1080x1920 (brand.html, dark scenes); timing as in spec.py.

Add an episode: three WORDS entries (each from a real book recording; find the cut with content/books/*.audio.json),
then SAY["say<n>"] = episode([...]). The narrator lines stay short: the screen carries the detail."""
from ad import FILM, lay

SERIES = "كلمات أغلبنا ينطقها غلط 👀"

CSS = """<style>
.series { display: flex; justify-content: center; align-items: center; gap: 18px; }
.series .chip { font-size: 38px; padding: 14px 30px; }
.series .n { font-family: "JBM"; font-size: 34px; color: var(--navy); background: var(--sky); border-radius: 999px; padding: 10px 22px; direction: ltr; }
.wcard { display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 44px 40px 40px; }
.wcard .pic { font-size: 110px; line-height: 1; }
.wcard .word { font-family: "TSans"; font-weight: 900; font-size: 168px; line-height: 1.05; direction: ltr; letter-spacing: -2px; }
.wcard .mean { font-size: 50px; font-weight: 700; color: var(--fog); }
.sil { position: relative; }
.sil.on { color: rgba(157,180,201,.28); }
.sil.on::after { content: ""; position: absolute; left: -2px; right: -2px; top: 54%; height: 8px; border-radius: 4px; background: var(--warm); }
.say { display: inline-flex; align-items: center; gap: 26px; padding: 26px 40px; border-radius: 34px; font-size: 64px; font-weight: 900; }
.say .mk { font-size: 58px; }
.say.bad { background: rgba(255,138,92,.14); border: 3px solid rgba(255,138,92,.7); color: #ffd2c0; }
.say.bad .t { position: relative; }
.say.good { background: rgba(31,157,90,.2); border: 3px solid #2bd36f; color: #fff; box-shadow: 0 24px 60px rgba(31,157,90,.3); }
.say .rs { font-family: "JBM"; font-size: 58px; direction: ltr; color: #fff; }
.say .rs b { color: var(--sky); }
.say .ar { font-size: 50px; color: #bff3d4; font-weight: 700; }
.cut { position: absolute; right: -8px; top: 52%; height: 8px; border-radius: 4px; background: var(--warm); width: 0; }
.cd { position: relative; width: 380px; height: 380px; }
.cd svg { position: absolute; inset: 0; transform: rotate(-90deg); }
.cd .num { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-family: "TSerif"; font-size: 230px; color: #fff; opacity: 0; }
.cd .num.on { opacity: 1; }
.timer { width: 560px; height: 16px; border-radius: 8px; background: rgba(255,255,255,.12); overflow: hidden; direction: ltr; }
.timer i { display: block; height: 100%; width: 0; background: var(--sky); border-radius: 8px; }
.syl { display: flex; gap: 18px; justify-content: center; direction: ltr; }
.syl span { font-family: "JBM"; font-size: 54px; padding: 16px 30px; border-radius: 22px; background: rgba(76,195,245,.16); border: 2px solid rgba(76,195,245,.5); }
.syl span.st { background: var(--sky); color: var(--navy); }
.src { display: flex; align-items: center; justify-content: center; gap: 20px; font-size: 40px; font-weight: 700; color: var(--fog); }
.src .wave { height: 70px; }
.score { display: flex; gap: 22px; justify-content: center; direction: ltr; }
.score span { width: 150px; height: 150px; border-radius: 40px; display: flex; align-items: center; justify-content: center; font-family: "JBM"; font-size: 84px; background: rgba(255,255,255,.08); border: 3px solid rgba(255,255,255,.2); }
.score span.top { background: var(--sky); color: var(--navy); border-color: var(--sky); }
.recap { display: flex; flex-direction: column; gap: 18px; align-items: center; }
.recap .chip { font-size: 44px; direction: ltr; }
.recap .chip .rs { font-family: "JBM"; color: var(--sky); font-size: 40px; }
</style>"""



def top(i, n=3):
    return lay(110, 0, f'<div class="series"><span class="chip">{SERIES}</span><span class="n">{i}/{n}</span></div>', 1080)


def card(w, pic, mean, at="0", d=0.0):
    return f'<div class="wcard glass a" data-c="{at}" data-d="{d}" data-fx="pop"><span class="pic">{pic}</span><span class="word">{w}</span><span class="mean">{mean}</span></div>'


def bad(text, c, d_in, d_strike):
    return (f'<div class="say bad a" data-c="{c}" data-d="{d_in}" data-fx="right"><span class="mk">❌</span>'
            f'<span class="t">{text}<i class="cut" data-c="{c}" data-d="{d_strike}" data-grow="0.4" data-to="104" data-sfx="wrong"></i></span></div>')


def good(resp, ar, c, d=0.0):
    return (f'<div class="say good a" data-c="{c}" data-d="{d}" data-fx="pop" data-sfx="ding"><span class="mk">✅</span>'
            f'<span class="rs">{resp}</span><span class="ar">{ar}</span></div>')


def src(label, c, dur):
    """The book recording playing: waves move for dur seconds from segment c."""
    wave = f'<span class="wave" data-c="{c}" data-dur="{dur}" data-amp="36">' + "<i></i>" * 6 + "</span>"
    return f'<div class="src a" data-c="{c}" data-fx="up">{wave}<span>🔊 {label}</span></div>'


def sil(ch, c, d=0.0):
    """A silent letter: greyed and struck when segment c starts (plus d seconds)."""
    return f'<span class="sil" data-c="{c}" data-d="{d}" data-dur="99">{ch}</span>'


def episode1():
    wed = "We" + sil("d", 2) + "n" + sil("e", 2) + "sday"
    s1 = f"""{CSS}<div class="cam">
  {top(1)}
  {lay(330, 0, '<div class="h2 a" data-c="0" data-fx="blur" style="font-size:88px">ثلاث كلمات <span class="hl" data-c="0" data-d="1.35">أغلبنا</span><br>ينطقها غلط</div>', 1080)}
  {lay(640, 50, card("Wednesday", "📅", "الأربعاء", "0", 0.9), 980)}
  {lay(1080, 0, '<div class="sub a" data-c="0" data-d="2.75" data-fx="up" style="color:#fff;font-weight:900;font-size:58px">🗣️ قلها بصوت عالي… الحين!</div>', 1080)}
  {lay(1230, 350, '''<div class="cd a" data-c="1" data-fx="pop"><svg viewBox="0 0 380 380"><circle cx="190" cy="190" r="170" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="18"/><circle cx="190" cy="190" r="170" fill="none" stroke="#4cc3f5" stroke-width="18" stroke-linecap="round" data-c="1" data-draw="1069" data-len="2.1"/></svg>
     <span class="num" data-c="1" data-d="0" data-dur="0.7" data-sfx="tick">٣</span><span class="num" data-c="1" data-d="0.7" data-dur="0.7" data-sfx="tick">٢</span><span class="num" data-c="1" data-d="1.4" data-dur="0.7" data-sfx="tick">١</span></div>''')}
</div>{FILM}"""
    # Wednesday: the wrong way, then the book's recording (said twice)
    s2 = f"""{CSS}<div class="cam">
  {top(1)}
  {lay(260, 0, '<div class="eyebrow">WORD 1 · BOOK A0 · UNIT 14</div>', 1080)}
  {lay(340, 140, '<div class="wcard glass" style="width:980px;margin-left:-90px"><span class="pic">📅</span><span class="word">' + wed + '</span><span class="mean">الأربعاء</span></div>', 800)}
  {lay(820, 0, '<div class="center">' + bad("ويد-نِس-داي", "0", 0.0, 1.3) + '</div>', 1080)}
  {lay(1020, 0, '<div class="center">' + good("<b>WENZ</b>-day", "«وِنْزْ-دَي»", "2") + '</div>', 1080)}
  {lay(1230, 0, '<div class="sub a" data-c="2" data-d="0.5" data-fx="up">الـ <span class="en sky" style="font-weight:900">d</span> والـ <span class="en sky" style="font-weight:900">e</span> الأولى ما تنطق 🤫</div>', 1080)}
  {lay(1420, 0, src("من تسجيلات كتاب بلبل A0", "2", 2.3), 1080)}
</div>{FILM}"""
    rec = "recei" + sil("p", 2, 0.45) + "t"
    s3 = f"""{CSS}<div class="cam">
  {top(2)}
  {lay(260, 0, '<div class="eyebrow">WORD 2 · BOOK 1 · UNIT 6</div>', 1080)}
  {lay(340, 140, card(rec, "🧾", "إيصال", "0"), 800)}
  {lay(800, 260, '<div class="timer a" data-c="1" data-fx="up"><i data-c="1" data-grow="1.0"></i></div>', 560)}
  {lay(880, 0, '<div class="sub a" data-c="1" data-fx="up" style="color:#fff;font-weight:900">🗣️ دورك!</div>', 1080)}
  {lay(1020, 0, '<div class="center">' + bad("ري-سيبت", "2", 0.0, 1.45) + '</div>', 1080)}
  {lay(1220, 0, '<div class="center">' + good("ri-<b>SEET</b>", "«رِ-سيت»", "3") + '</div>', 1080)}
  {lay(1430, 0, src("من تسجيلات كتاب بلبل 1", "3", 0.9), 1080)}
</div>{FILM}"""
    com = "comf" + sil("or", 1) + "table"
    s4 = f"""{CSS}<div class="cam">
  {top(3)}
  {lay(260, 0, '<div class="eyebrow">WORD 3 · BOOK 3 · UNIT 7</div>', 1080)}
  {lay(340, 90, card(com, "😌", "مرتاح", "0").replace('class="word"', 'class="word" style="font-size:140px"'), 900)}
  {lay(800, 0, '<div class="center">' + bad("كم-فور-تيبل", "0", 0.65, 1.8) + '</div>', 1080)}
  {lay(1000, 0, '<div class="center">' + good("<b>KUMF</b>-tuh-bl", "«كَمْف-تَ-بُل»", "1") + '</div>', 1080)}
  {lay(1210, 0, '<div class="syl a" data-c="1" data-d="0.4" data-fx="up"><span class="st">KUMF</span><span>tuh</span><span>bl</span></div>', 1080)}
  {lay(1340, 0, '<div class="sub a" data-c="1" data-d="0.6" data-fx="up">٣ مقاطع بس، مو ٤ ✌️</div>', 1080)}
  {lay(1480, 0, src("من تسجيلات كتاب بلبل 3", "1", 1.0), 1080)}
</div>{FILM}"""
    s5 = f"""{CSS}<div class="cam">
  {top(3)}
  {lay(270, 0, '<div class="h2 a" data-c="0" data-fx="blur">كم وحدة <span class="hl" data-c="0" data-d="0.6">جبتها</span> صح؟</div>', 1080)}
  {lay(520, 0, '''<div class="recap">
     <span class="chip a" data-c="0" data-d="0.3" data-fx="right" data-sfx="tap"><span class="en">Wednesday</span><span class="rs">WENZ-day</span></span>
     <span class="chip a" data-c="0" data-d="0.5" data-fx="right" data-sfx="tap"><span class="en">receipt</span><span class="rs">ri-SEET</span></span>
     <span class="chip a" data-c="0" data-d="0.7" data-fx="right" data-sfx="tap"><span class="en">comfortable</span><span class="rs">KUMF-tuh-bl</span></span></div>''', 1080)}
  {lay(960, 0, '<div class="score a" data-c="0" data-d="1.4" data-fx="up"><span>0</span><span>1</span><span>2</span><span class="top">3</span></div>', 1080)}
  {lay(1150, 0, '<div class="sub a" data-c="0" data-d="1.55" data-fx="up" style="color:#fff;font-weight:900;font-size:60px">اكتب الرقم في التعليقات 👇</div>', 1080)}
  {lay(1400, 0, '<div class="wordmark a" data-c="0" data-d="2.4" data-fx="pop" data-sfx="pop"><img src="balbal-mark.svg" alt="" style="width:96px;height:96px"><span style="font-size:80px">بُلبُل</span></div>', 1080)}
  {lay(1570, 0, '<div class="sub a" data-c="0" data-d="2.8" data-fx="up" style="font-family:TSerif;font-size:58px;color:#fff">كل كلمة في كتب بلبل <span class="sky">تنطق</span> 🔊</div>', 1080)}
  {lay(1690, 0, '<div class="sub a" data-c="0" data-d="3.2" data-fx="up" style="font-size:42px">🔗 الرابط في البايو</div>', 1080)}
</div>{FILM}"""
    scenes = [
        dict(cls="dark", html=s1, segs=[("ar", "ثلاث كلمات، أغلبنا ينطقها غلط! قلها بصوت عالي… الحين!"), ("pause", 2.1)]),
        dict(cls="dark", html=s2, segs=[("ar", "ويدنِس داي؟ غلط!"), ("pause", 0.05), ("book", "/books/a0/T14.mp3", 10.35, 12.6)]),
        dict(cls="dark", html=s3, segs=[("ar", "وهذي؟"), ("pause", 1.0), ("ar", "حرف البي… ما ينطق!"),
                                       ("book", "/books/b1/6.1.mp3", 32.05, 32.8)]),
        dict(cls="dark", html=s4, segs=[("ar", "وهذي تطيّح الأغلبية! ثلاث مقاطع بس:"),
                                       ("book", "/books/b3/7.2.mp3", 218.8, 219.7)]),
        dict(cls="dark", html=s5, segs=[("ar", "كم وحدة جبتها صح؟ اكتب الرقم تحت!")]),
    ]
    return dict(tag="Balbal", template="brand.html", sfx=True, scenes=scenes)


SAY = {"say1": episode1()}
