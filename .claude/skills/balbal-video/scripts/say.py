"""TikTok series «كلمات أغلبنا ينطقها غلط 👀»: a pronunciation challenge, three words an episode, about 30 s.
The viewer sees the word, says it during a countdown, then hears the wrong way (Arabic narrator) and the right way,
cut from the book's own recording. Layout is absolute on 1080x1920 (brand.html, dark scenes); timing as in spec.py.

Add an episode: three word entries in EPISODES (each from a real book recording; find the cut in
content/books/<book>.audio.json). The narrator lines stay short: the screen carries the detail."""
import re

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
.idiom .pic { font-size: 90px; }
.idiom .word { font-size: 96px; white-space: nowrap; letter-spacing: -1px; }
.mean-row { display: inline-flex; align-items: center; gap: 22px; padding: 24px 40px; border-radius: 34px; font-size: 58px; font-weight: 900; background: rgba(31,157,90,.2); border: 3px solid #2bd36f; box-shadow: 0 24px 60px rgba(31,157,90,.3); }
.exbox { margin: 0 70px; padding: 30px 40px; text-align: center; }
.exbox .s { font-size: 52px; font-weight: 700; direction: ltr; line-height: 1.35; }
.exbox .hl { padding: 0 2px; }
.exbox .t { font-size: 40px; color: var(--fog); font-weight: 500; margin-top: 10px; }
.chip .m { font-size: 40px; color: var(--sky); }
</style>"""



def top(i, n=3, series=SERIES):
    return lay(110, 0, f'<div class="series"><span class="chip">{series}</span><span class="n">{i}/{n}</span></div>', 1080)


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



def en(x):
    return f'<span class="en sky" style="font-weight:900">{x}</span>'


def plain(text):
    return re.sub(r"</?b>|\[|\]", "", text)


def word_html(text, c, d=0.0):
    """"We[d]n[e]sday": letters in brackets are silent (greyed and struck at segment c, plus d seconds)."""
    return re.sub(r"\[(\w+)\]", lambda m: sil(m.group(1), c, d), text)


HOOK = "ثلاث كلمات، أغلبنا ينطقها غلط! قلها بصوت عالي… الحين!"
THIS = "وهذي؟"
CTA = "كم وحدة جبتها صح؟ اكتب الرقم تحت!"

COUNTDOWN = ('<div class="cd a" data-c="1" data-fx="pop"><svg viewBox="0 0 380 380">'
             '<circle cx="190" cy="190" r="170" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="18"/>'
             '<circle cx="190" cy="190" r="170" fill="none" stroke="#4cc3f5" stroke-width="18" stroke-linecap="round" data-c="1" data-draw="1069" data-len="2.1"/></svg>'
             '<span class="num" data-c="1" data-d="0" data-dur="0.7" data-sfx="tick">٣</span>'
             '<span class="num" data-c="1" data-d="0.7" data-dur="0.7" data-sfx="tick">٢</span>'
             '<span class="num" data-c="1" data-d="1.4" data-dur="0.7" data-sfx="tick">١</span></div>')


def word_scene(i, w):
    """Word i (0..2). Word 1 opens on the wrong way; word 2 asks «وهذي؟», leaves a second to try, then gives the rule;
    word 3 is the punch line. Then the book's recording, cut by cut."""
    if i == 0:
        segs, cl = [("ar", w["line"]), ("pause", 0.05)], 0
    elif i == 1:
        segs, cl = [("ar", THIS), ("pause", 1.0), ("ar", w["line"])], 2
    else:
        segs, cl = [("ar", w["line"])], 0
    cb, dur = len(segs), 0.0
    for k, (path, a, b) in enumerate(w["cuts"]):
        if k:
            segs.append(("pause", 0.25)); dur += 0.25
        segs.append(("book", path, a, b)); dur += b - a
    y = 200 if i == 1 else 0  # word 2 has the "your turn" timer above its answers
    size = ' style="font-size:140px"' if len(plain(w["text"])) > 9 else ""
    silc = cl if w.get("sil_on_line") else cb
    word = word_html(w["text"], silc, w.get("sil_d", 0.0))
    anim = "" if i == 0 else ' a" data-c="0" data-fx="pop'
    parts = [
        top(i + 1),
        lay(260, 0, f'<div class="eyebrow">WORD {i + 1} · {w["book"]}</div>', 1080),
        lay(340, 50, f'<div class="wcard glass{anim}"><span class="pic">{w["pic"]}</span><span class="word"{size}>{word}</span><span class="mean">{w["mean"]}</span></div>', 980),
    ]
    if i == 1:
        parts += [lay(800, 260, '<div class="timer a" data-c="1" data-fx="up"><i data-c="1" data-grow="1.0"></i></div>', 560),
                  lay(880, 0, '<div class="sub a" data-c="1" data-fx="up" style="color:#fff;font-weight:900">🗣️ دورك!</div>', 1080)]
    parts += [
        lay(820 + y, 0, '<div class="center">' + bad(w["wrong"], str(cl), w.get("bad_in", 0.0), w["strike"]) + "</div>", 1080),
        lay(1020 + y, 0, '<div class="center">' + good(w["resp"], w["resp_ar"], str(cb)) + "</div>", 1080),
    ]
    if w.get("syl"):
        parts.append(lay(1210 + y, 0, f'<div class="syl a" data-c="{cb}" data-d="0.4" data-fx="up">'
                     + "".join(f'<span{" class=\"st\"" if k == 0 else ""}>{s}</span>' for k, s in enumerate(w["syl"])) + "</div>", 1080))
        y += 120
    if w.get("note"):
        parts.append(lay(1230 + y, 0, f'<div class="sub a" data-c="{cb}" data-d="0.5" data-fx="up">{w["note"]}</div>', 1080))
    parts.append(lay(min(1420 + y, 1500), 0, src("من تسجيلات " + w["label"], str(cb), round(dur, 2)), 1080))
    return dict(cls="dark", segs=segs, html=CSS + '<div class="cam">\n  ' + "\n  ".join(parts) + "\n</div>" + FILM)


def episode(words):
    """Three words, then the comment call. Each word is a dict:
      text      the word, silent letters in brackets: "i[s]land"
      pic, mean the emoji and the Arabic meaning, as in the book
      book      eyebrow, e.g. "BOOK 1 · UNIT 8"; label: "كتاب بلبل 1"
      cuts      [(src, start, end), ...] from the book recording (content/books/<book>.audio.json), joined with short pauses
      line      the narrator: word 1 says the wrong way («آيسلاند؟ غلط!»), word 2 the rule, word 3 the punch line
      wrong     the wrong way on screen; strike: seconds into the line to strike it (on «غلط»); bad_in: when it appears
      resp, resp_ar   the right way: "<b>EYE</b>-lund", "«آي-لَنْد»"
      note, syl optional line and syllable chips under the answer
      sil_on_line, sil_d   grey the silent letters during the line (at sil_d seconds) instead of with the recording
    The hook, «وهذي؟» and the closing line are the same every episode, so their voices are reused from the cache."""
    first = words[0]
    hook = dict(cls="dark", segs=[("ar", HOOK), ("pause", 2.1)], html=CSS + f"""<div class="cam">
  {top(1)}
  {lay(330, 0, '<div class="h2 a" data-c="0" data-fx="blur" style="font-size:88px">ثلاث كلمات <span class="hl" data-c="0" data-d="1.35">أغلبنا</span><br>ينطقها غلط</div>', 1080)}
  {lay(640, 50, card(plain(first["text"]), first["pic"], first["mean"], "0", 0.9), 980)}
  {lay(1080, 0, '<div class="sub a" data-c="0" data-d="2.75" data-fx="up" style="color:#fff;font-weight:900;font-size:58px">🗣️ قلها بصوت عالي… الحين!</div>', 1080)}
  {lay(1230, 350, COUNTDOWN)}
</div>{FILM}""")
    chips = "".join(f'<span class="chip a" data-c="0" data-d="{0.3 + 0.2 * i:.1f}" data-fx="right" data-sfx="tap"><span class="en">{plain(w["text"])}</span><span class="rs">{plain(w["resp"])}</span></span>'
                    for i, w in enumerate(words))
    cta = dict(cls="dark", segs=[("ar", CTA)], html=CSS + f"""<div class="cam">
  {top(3)}
  {lay(270, 0, '<div class="h2 a" data-c="0" data-fx="blur">كم وحدة <span class="hl" data-c="0" data-d="0.6">جبتها</span> صح؟</div>', 1080)}
  {lay(520, 0, '<div class="recap">' + chips + '</div>', 1080)}
  {lay(960, 0, '<div class="score a" data-c="0" data-d="1.4" data-fx="up"><span>0</span><span>1</span><span>2</span><span class="top">3</span></div>', 1080)}
  {lay(1150, 0, '<div class="sub a" data-c="0" data-d="1.55" data-fx="up" style="color:#fff;font-weight:900;font-size:60px">اكتب الرقم في التعليقات 👇</div>', 1080)}
  {lay(1400, 0, '<div class="wordmark a" data-c="0" data-d="2.4" data-fx="pop" data-sfx="pop"><img src="balbal-mark.svg" alt="" style="width:96px;height:96px"><span style="font-size:80px">بُلبُل</span></div>', 1080)}
  {lay(1570, 0, '<div class="sub a" data-c="0" data-d="2.8" data-fx="up" style="font-family:TSerif;font-size:58px;color:#fff">كل كلمة في كتب بلبل <span class="sky">تنطق</span> 🔊</div>', 1080)}
  {lay(1690, 0, '<div class="sub a" data-c="0" data-d="3.2" data-fx="up" style="font-size:42px">🔗 الرابط في البايو</div>', 1080)}
</div>{FILM}""")
    return dict(tag="Balbal", template="brand.html", sfx=True, scenes=[hook] + [word_scene(i, w) for i, w in enumerate(words)] + [cta])


# The narrator's takes are sped up 1.1x (atempo) for TikTok pace; the timings below (strike, bad_in, sil_d) are for that.
EPISODES = {
    "say1": [
        dict(text="We[d]n[e]sday", pic="📅", mean="الأربعاء", book="BOOK A0 · UNIT 14", label="كتاب بلبل A0",
             cuts=[("/books/a0/T14.mp3", 10.35, 12.6)], line="ويدنِس داي؟ غلط!", wrong="ويد-نِس-داي", strike=1.3,
             resp="<b>WENZ</b>-day", resp_ar="«وِنْزْ-دَي»", note=f"الـ {en('d')} والـ {en('e')} الأولى ما تنطق 🤫"),
        dict(text="recei[p]t", pic="🧾", mean="إيصال", book="BOOK 1 · UNIT 6", label="كتاب بلبل 1",
             cuts=[("/books/b1/6.1.mp3", 32.05, 32.8)], line="حرف البي… ما ينطق!", wrong="ري-سيبت", strike=1.45,
             sil_on_line=True, sil_d=0.45, resp="ri-<b>SEET</b>", resp_ar="«رِ-سيت»"),
        dict(text="comf[or]table", pic="😌", mean="مرتاح", book="BOOK 3 · UNIT 7", label="كتاب بلبل 3",
             cuts=[("/books/b3/7.2.mp3", 218.8, 219.7)], line="وهذي تطيّح الأغلبية! ثلاث مقاطع بس:", wrong="كم-فور-تيبل",
             bad_in=0.65, strike=1.8, resp="<b>KUMF</b>-tuh-bl", resp_ar="«كَمْف-تَ-بُل»", syl=["KUMF", "tuh", "bl"], note="٣ مقاطع بس، مو ٤ ✌️"),
    ],
    # Episode 2: silent letters.
    "say2": [
        dict(text="i[s]land", pic="🏝️", mean="جزيرة", book="BOOK 1 · UNIT 8", label="كتاب بلبل 1",
             cuts=[("/books/b1/8.2.mp3", 44.55, 45.3)], line="آيسلاند؟ غلط!", wrong="آيس-لاند", strike=1.0,
             resp="<b>EYE</b>-lund", resp_ar="«آي-لَنْد»", note=f"الـ {en('s')} ساكتة، ما تنطق أبد 🤫"),
        dict(text="lis[t]en", pic="👂", mean="يستمع", book="BOOK A0 · UNIT 15", label="كتاب بلبل A0",
             cuts=[("/books/a0/T15.mp3", 19.55, 20.25), ("/books/a0/T15.mp3", 20.9, 21.55)], line="حرف التي… ما ينطق!",
             wrong="ليس-تِن", strike=1.25, sil_on_line=True, sil_d=0.36, resp="<b>LIS</b>-n", resp_ar="«لِسِن»"),
        dict(text="wa[l]k", pic="🚶", mean="يمشي", book="BOOK A0 · UNIT 11", label="كتاب بلبل A0",
             cuts=[("/books/a0/T11.mp3", 33.55, 34.05), ("/books/a0/T11.mp3", 34.85, 35.35)], line="وحتى هذي! اللام فيها ما تنطق:",
             wrong="وولْك", bad_in=0.55, strike=1.95, sil_on_line=True, sil_d=1.25, resp="<b>WAWK</b>", resp_ar="«ووك»", note=f"الـ {en('l')} ساكتة، ونفسها في {en('talk')} 😉"),
    ],
}

SAY = {slug: episode(words) for slug, words in EPISODES.items()}


# ---------------------------------------------------------------- idioms: «لا تترجمها حرفيًا 😂»
IDIOMS = "إيديومز: لا تترجمها حرفيًا 😂"
IDIOM_HOOK = "ثلاث إيديومز، لا تترجمها حرفيًا! خمّن معناها… الحين!"


def idiom_card(w, anim=True):
    a = ' a" data-c="0" data-fx="pop' if anim else ""
    return f'<div class="wcard glass idiom{a}"><span class="pic">{w["pic"]}</span><span class="word">{w["en"]}</span></div>'


def idiom_scene(i, w):
    """The literal translation struck out (on «لا»), the real meaning (on «معناها/يعني»), then the book's example."""
    segs, cl = [("ar", w["line"]), ("pause", 0.05)], 0  # the joke itself is the guessing moment, so no «وهذي؟» pause
    cb = len(segs)
    path, a, b = w["cut"]
    segs.append(("book", path, a, b))
    y = 0
    ex = re.sub(re.escape(w["en"]), lambda m: f'<span class="hl" data-c="{cb}" data-d="{w.get("hl_d", 0.4)}">{m.group(0)}</span>', w["ex"], count=1, flags=re.I)
    parts = [top(i + 1, series=IDIOMS),
             lay(260, 0, f'<div class="eyebrow">IDIOM {i + 1} · {w["book"]}</div>', 1080),
             lay(340, 50, idiom_card(w, i > 0), 980)]
    parts += [
        lay(700 + y, 0, '<div class="center">' + bad(w["literal"], str(cl), 0.0, w["strike"]) + "</div>", 1080),
        lay(880 + y, 0, f'<div class="center"><div class="mean-row a" data-c="{cl}" data-d="{w["mean_at"]}" data-fx="pop" data-sfx="ding"><span>✅</span><span>{w["mean"]}</span></div></div>', 1080),
        lay(1070 + y, 0, f'<div class="exbox glass a" data-c="{cb}" data-fx="up"><div class="s">{ex}</div><div class="t">{w["ex_ar"]}</div></div>', 1080),
        lay(1340 + y, 0, src("من تسجيلات " + w["label"], str(cb), round(b - a, 2)), 1080),
    ]
    return dict(cls="dark", segs=segs, html=CSS + '<div class="cam">\n  ' + "\n  ".join(parts) + "\n</div>" + FILM)


def idioms_episode(words):
    """Three idioms from the books. Each: en, pic, book, label, cut (src, start, end) of the book's example sentence,
    ex / ex_ar (the example and its Arabic), line (the narrator: «<literal>؟ لا! معناها: …»), literal (on screen, struck
    at strike seconds), mean (shown at mean_at seconds into the line). The closing voice is reused."""
    first = words[0]
    hook = dict(cls="dark", segs=[("ar", IDIOM_HOOK), ("pause", 2.1)], html=CSS + f"""<div class="cam">
  {top(1, series=IDIOMS)}
  {lay(330, 0, '<div class="h2 a" data-c="0" data-fx="blur" style="font-size:88px">لا تترجمها <span class="hl" data-c="0" data-d="2.15">حرفيًا</span>!<br>وش معناها؟ 🤔</div>', 1080)}
  {lay(640, 50, idiom_card(first).replace('data-fx="pop', 'data-d="0.9" data-fx="pop'), 980)}
  {lay(1000, 0, '<div class="sub a" data-c="0" data-d="3.1" data-fx="up" style="color:#fff;font-weight:900;font-size:58px">🤔 خمّن معناها… الحين!</div>', 1080)}
  {lay(1160, 350, COUNTDOWN)}
</div>{FILM}""")
    chips = "".join(f'<span class="chip a" data-c="0" data-d="{0.3 + 0.2 * i:.1f}" data-fx="right" data-sfx="tap"><span class="en">{w["en"]}</span><span class="m">= {w["short"]}</span></span>'
                    for i, w in enumerate(words))
    cta = dict(cls="dark", segs=[("ar", CTA)], html=CSS + f"""<div class="cam">
  {top(3, series=IDIOMS)}
  {lay(270, 0, '<div class="h2 a" data-c="0" data-fx="blur">كم وحدة <span class="hl" data-c="0" data-d="0.6">جبتها</span> صح؟</div>', 1080)}
  {lay(520, 0, '<div class="recap">' + chips + '</div>', 1080)}
  {lay(960, 0, '<div class="score a" data-c="0" data-d="1.4" data-fx="up"><span>0</span><span>1</span><span>2</span><span class="top">3</span></div>', 1080)}
  {lay(1150, 0, '<div class="sub a" data-c="0" data-d="1.55" data-fx="up" style="color:#fff;font-weight:900;font-size:60px">اكتب الرقم في التعليقات 👇</div>', 1080)}
  {lay(1400, 0, '<div class="wordmark a" data-c="0" data-d="2.4" data-fx="pop" data-sfx="pop"><img src="balbal-mark.svg" alt="" style="width:96px;height:96px"><span style="font-size:80px">بُلبُل</span></div>', 1080)}
  {lay(1570, 0, '<div class="sub a" data-c="0" data-d="2.8" data-fx="up" style="font-family:TSerif;font-size:58px;color:#fff">كل جملة في كتب بلبل <span class="sky">تنطق</span> 🔊</div>', 1080)}
  {lay(1690, 0, '<div class="sub a" data-c="0" data-d="3.2" data-fx="up" style="font-size:42px">🔗 الرابط في البايو</div>', 1080)}
</div>{FILM}""")
    return dict(tag="Balbal", template="brand.html", sfx=True, scenes=[hook] + [idiom_scene(i, w) for i, w in enumerate(words)] + [cta])


IDIOM_EPISODES = {
    "idioms1": [
        dict(en="out of the blue", pic="⏱️", book="BOOK 4 · UNIT 1", label="كتاب بلبل 4", cut=("/books/b4/1.2.mp3", 56.35, 57.9),
             ex="The offer came out of the blue.", ex_ar="جاني العرض فجأة.", line="من الأزرق؟ لا! معناها: فجأة، بدون مقدمات.",
             literal="«من الأزرق» 😂", strike=1.15, mean="فجأة، بدون مقدمات", mean_at=1.9, short="فجأة", hl_d=0.7),
        dict(en="sleep on it", pic="😴", book="BOOK 5 · UNIT 4", label="كتاب بلبل 5", cut=("/books/b5/4.2.mp3", 172.3, 174.2),
             ex="Sleep on it and decide tomorrow.", ex_ar="خذ وقتك، وقرّر بكرة.", line="تنام عليها؟ لا! يعني: خذ وقتك، وقرّر بكرة.",
             literal="«نام عليها» 😴", strike=1.25, mean="خذ وقتك، وقرّر بكرة", mean_at=1.95, short="خذ وقتك", hl_d=0.1),
        dict(en="food for thought", pic="🧠", book="BOOK 5 · UNIT 5", label="كتاب بلبل 5", cut=("/books/b5/5.2.mp3", 350.0, 352.1),
             ex="The documentary gave me food for thought.", ex_ar="الوثائقي خلّاني أفكّر.", line="أكل للتفكير؟ لا! يعني: شي يخليك تفكّر.",
             literal="«أكل للتفكير» 🍔", strike=1.5, mean="شي يخلّيك تفكّر", mean_at=2.2, short="شي يخلّيك تفكّر", hl_d=1.1),
    ],
}
SAY.update({slug: idioms_episode(words) for slug, words in IDIOM_EPISODES.items()})
