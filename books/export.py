"""
Exports each book's content for the website's companion pages (app/(app)/books).

  python export.py a0 b1 b2 b3 b4 b5 b6 b7    # → content/books/<slug>.book.json

The site never reads the books' Python files: it reads these JSON files, written from the same
content the PDFs are built from, so the words a learner sees online are the words in their book.
Each unit lists its words (picture, English, Arabic meaning, example), word partners, grammar
practice with answers, sentences, the conversation and the ids of its recordings (the QR codes).
Arabic fields that a book leaves out ("-" in Books 4–7) are null.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent
sys.path.insert(0, str(ROOT))

from audio import load  # noqa: E402
from build_level import rows  # noqa: E402


def ar(text):
    text = (text or "").strip()
    return None if text in ("", "-") else text


def word(pic, en, meaning, example="", stress=None):
    # A0 colours use a hex colour as their picture
    out = dict(pic=pic if not pic.startswith("#") else None, color=pic if pic.startswith("#") else None,
               en=en, ar=ar(meaning), ex=example or None)
    if stress:
        out["stress"] = stress
    return out


def a0_word(w):
    """A0 words: (picture, English, Arabic, stress) — the 4th field marks the stressed syllable
    ("YEL·low"), it is not an example sentence."""
    return word(w[0], w[1], w[2], stress=w[3] or None)


def a0_units(mod):
    units = [dict(id="abc", title="The alphabet", titleAr="الحروف", icon="🔤",
                  tracks=["0.1"] + [f"L{mod.LETTERS[i][0]}" for i in range(0, len(mod.LETTERS), 3)],
                  letters=[dict(letter=l[0], sounds=l[1], ar=ar(l[2])) for l in mod.LETTERS],
                  words=[a0_word(w) for l in mod.LETTERS for w in l[3]])]
    units.append(dict(id="numbers", title="Numbers", titleAr="الأرقام", icon="🔢", tracks=["N"],
                      words=[dict(pic=None, color=None, en=n[1], ar=ar(n[2]), ex=None, num=n[0]) for n in mod.NUMBERS]
                      + [dict(pic=None, color=None, en=t[1], ar=None, ex=None, num=t[0]) for t in mod.TENS]))
    for i, t in enumerate(mod.THEMES, 1):
        units.append(dict(
            id=f"t{i}", n=i, title=t["title"], titleAr=t["ar"], icon=next((w[0] for w in t["words"] if not w[0].startswith("#")), "🎨"),
            tracks=[f"T{i}"],
            words=[a0_word(w) for w in t["words"]],
            partners=[dict(en=c[0], ar=ar(c[1])) for c in mod.CHUNKS[t["id"]]],
            say=[dict(en=s[0], ar=ar(s[1])) for s in t["say"]],
            dialog=[dict(speaker=d[0], en=d[1], ar=ar(d[2])) for d in mod.DIALOGS[t["id"]]],
        ))
    units.append(dict(id="first", title="Your first 20 sentences", titleAr="أول 20 جملة", icon="💬", tracks=["S"],
                      words=[], say=[dict(en=s[0], ar=ar(s[1])) for s in mod.STARTER_SENTENCES]))
    return units


def level_units(mod):
    out = []
    for n, u in enumerate(mod.UNITS, 1):
        g = u["grammar"]
        unit = dict(
            id=str(n), n=n, title=u["title"], titleAr=u["ar"], icon=u["icon"],
            tracks=[f"{n}.{k}" for k in (1, 2, 3, 4)] + ([f"{n}.5"] if u.get("speaking") else []),
            goals=[dict(en=e, ar=ar(a)) for e, a in u["goals"]],
            words=[word(*w) for w in rows(u["words"], 4)],
            partners=[dict(en=p[0], ar=ar(p[1])) for p in rows(u["partners"], 2)],
            grammar=dict(title=g["title"], ar=ar(g.get("ar")), en=g.get("en"),
                         rows=[list(r) for r in g["rows"]],
                         practice=[dict(q=p[0], a=p[1]) for p in rows(g["practice"], 2)]),
            say=[dict(en=s[0], ar=ar(s[1])) for s in rows(u["say"], 2)],
            dialog=[dict(speaker=d[0], en=d[1], ar=ar(d[2])) for d in rows(u["dialog"], 3)],
        )
        if u.get("speaking"):
            unit["speaking"] = u["speaking"]
        out.append(unit)
    return out


def main(slugs):
    for slug in slugs:
        mod = load(slug)
        b = mod.BOOK
        data = dict(
            book=dict(slug=slug, n=b.get("n", 0), level=b["level"], stage=b.get("stage"), title=b["title"],
                      titleAr=b["title_ar"], promise=b.get("promise"), promiseAr=b.get("promise_ar")),
            units=a0_units(mod) if slug == "a0" else level_units(mod),
        )
        path = REPO / "content" / "books" / f"{slug}.book.json"
        path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        words = sum(len(u["words"]) for u in data["units"])
        print(f"{path.relative_to(REPO)}: {len(data['units'])} units, {words} words, {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main(sys.argv[1:] or ["a0", "b1", "b2", "b3", "b4", "b5", "b6", "b7"])
