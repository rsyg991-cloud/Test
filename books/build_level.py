"""Build any Balbal level book (Books 1–7) from content/bookN.py.

    python build_level.py 1            # → out/balbal-book1-<slug>.pdf

Vocabulary is checked against A0 and every earlier book: a word that was taught before
is reported, and only new words count towards the "words so far" total.
"""
import sys, re, random, pathlib, subprocess, importlib.util
import jinja2, pypdf, markupsafe

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from common import qr_svg, isolate_latin, find_chrome, font_faces, logo_svg, site_url  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def rows(text, n):
    out = []
    for line in text.strip().splitlines():
        if line.strip():
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != n:
                raise SystemExit(f"Expected {n} fields: {line}")
            out.append(parts)
    return out


def a0_words():
    a0 = load(ROOT / "content" / "a0.py", "a0")
    w = set()
    for l in a0.LETTERS:
        w |= {x[1] for x in l[3]}
    for t in a0.THEMES:
        w |= {x[1] for x in t["words"]}
    for p in a0.PAIRS:
        w |= {x[1] for x in p[3]}
    w |= {x[1] for x in a0.NUMBERS} | {x[1] for x in a0.TENS} | {x[0] for x in a0.LITTLE_WORDS}
    return {x.lower() for x in w}


IRREGULAR = {"lose": ["lost"], "win": ["won"], "teach": ["taught"], "make": ["made"], "hurt": ["hurt"]}


def forms(token):
    """A word's common forms: plural / third person, past, -ing (and a few irregular verbs)."""
    out = [token, token + "s", token + "es", token + "ed", token + "d", token + "ing"]
    if token.endswith("y"):
        out += [token[:-1] + "ies", token[:-1] + "ied"]
    if token.endswith("e"):
        out.append(token[:-1] + "ing")
    return out + IRREGULAR.get(token.lower(), [])


def find(word, sentence):
    """The word in the sentence: exactly, or in a common form of one of its words
    ("languages", "starts", "lost", "plays online"), so examples can stay natural."""
    exact = re.search(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", sentence, re.I)
    if exact:
        return exact
    tokens = word.split(" ")
    for i, t in enumerate(tokens):
        alts = "|".join(re.escape(f) for f in sorted(set(forms(t)), key=len, reverse=True))
        pat = r"\s+".join(re.escape(x) if j != i else f"(?:{alts})" for j, x in enumerate(tokens))
        m = re.search(r"(?<![A-Za-z])" + pat + r"(?![A-Za-z])", sentence, re.I)
        if m:
            return m
    return None


def blank_html(sentence, m):
    return (markupsafe.escape(sentence[:m.start()]) + markupsafe.Markup('<span class="blank"></span>')
            + markupsafe.escape(sentence[m.end():]))


def hint(word):
    """first letter, then one dash per letter: 'b _ _ _ _' (spaces and hyphens kept)."""
    out = [word[0]]
    for ch in word[1:]:
        out.append(" / " if ch == " " else ("-" if ch == "-" else "_"))
    return " ".join(out).replace(" /  ", "  ").replace("  / ", "  ")


PAGE_LINES = 30  # lines of word rows that fit on a continuation page (with the counter on the last)


def row_lines(w):
    """How many lines a word row takes: a long example, Arabic meaning or word wraps."""
    return max(1, -(-len(w["ex"]) // 60), -(-len(w["ar"]) // 22), -(-len(w["en"]) // 17))


def split_word_pages(words):
    """Share the words between as few pages as fit, evenly, so no page has only one or two words."""
    total = sum(row_lines(w) for w in words)
    n = max(1, -(-total // PAGE_LINES))
    while True:
        pages, cur, used, target = [], [], 0, total / n
        for w in words:
            h = row_lines(w)
            if cur and (used + h > PAGE_LINES or (used >= target and len(pages) < n - 1)):
                pages.append(cur)
                cur, used = [], 0
            cur.append(w)
            used += h
        pages.append(cur)
        if len(pages) <= n and all(sum(row_lines(w) for w in pg) <= PAGE_LINES for pg in pages):
            return pages
        n += 1


def prepare(book, units, seen_before):
    rng = random.Random(book["n"] * 101)
    seen = set(seen_before)
    repeats = []
    running = book["prev_words"]
    for i, u in enumerate(units, 1):
        u["n"] = i
        u["words"] = [dict(pic=(p if p != "-" else ""), en=e, ar=a, ex=x) for p, e, a, x in rows(u["words"], 4)]
        u["partners"] = rows(u["partners"], 2)
        u["say"] = rows(u["say"], 2)
        u["dialog"] = rows(u["dialog"], 3)
        u["grammar"]["practice"] = rows(u["grammar"]["practice"], 2)
        new = 0
        for w in u["words"]:
            key = w["en"].lower()
            w["new"] = key not in seen
            if w["new"]:
                new += 1
                seen.add(key)
            else:
                repeats.append((u["id"], w["en"]))
            if not find(w["en"], w["ex"]):
                print(f"  note: example does not contain the word: {u['id']} · {w['en']}")
        running += new
        u["new"], u["running"] = new, running
        # Word pages: 18 on the first (it also has the goals), the rest shared evenly between as
        # few pages as fit, so no page is left with one or two words.
        u["word_pages"] = [u["words"][:18]] + split_word_pages(u["words"][18:])
        u["pages"] = len(u["word_pages"]) + 3 + (1 if u.get("speaking") else 0)

        # "Complete each sentence with a word from the box": sentences the learner hasn't just read
        # as the word's own example (the unit's say-it sentences, conversation and grammar examples),
        # so the exercise tests using the word, not remembering the example. Units with fewer such
        # sentences fill up from the examples.
        examples = {w["ex"] for w in u["words"]}
        others = [x[0] for x in u["say"]] + [x[1] for x in u["dialog"]] + [r[2] for r in u["grammar"]["rows"]]
        others = [x for x in dict.fromkeys(others) if x not in examples]
        words = list(u["words"])
        rng.shuffle(words)
        picked, used_sents = [], set()
        for w in words:
            for sent in others:
                if sent not in used_sents and find(w["en"], sent):
                    picked.append((w, sent))
                    used_sents.add(sent)
                    break
            if len(picked) == 8:
                break
        chosen = {id(w) for w, _ in picked}
        fillable = [w for w in u["words"] if id(w) not in chosen and find(w["en"], w["ex"])]
        picked += [(w, w["ex"]) for w in rng.sample(fillable, min(8 - len(picked), len(fillable)))]
        rng.shuffle(picked)
        gap = [w for w, _ in picked]
        u["gap"] = [dict(s=blank_html(sent, find(w["en"], sent)), a=find(w["en"], sent).group(0)) for w, sent in picked]
        u["gap_box"] = sorted({g["a"] for g in u["gap"]}, key=str.lower)
        rest = [w for w in u["words"] if w not in gap]
        u["tr"] = [dict(ar=w["ar"], h=hint(w["en"]), a=w["en"]) for w in rng.sample(rest, min(8, len(rest)))]
    return running, repeats


def odd_sets(text, units, every=3):
    """The review's "Odd one out", written by hand in the content file (ODD), one set per line:
    review | odd word | three words that belong together | what they have in common
    Three words share one clear category and the odd word is plainly outside it, so there is one
    answer. Every word must come from that review's units, and no word appears twice in a review."""
    sets = {}
    for r, odd, three, cat in rows(text, 4):
        sets.setdefault(int(r), []).append(dict(odd=odd, three=[w.strip() for w in three.split(",")], cat=cat))
    problems = []
    for start in range(0, len(units), every):
        n = start // every + 1
        block_words = {w["en"].lower() for u in units[start:start + every] for w in u["words"]}
        got = sets.get(n, [])
        if len(got) != 4:
            problems.append(f"review {n}: {len(got)} odd-one-out sets (need 4)")
        seen = set()
        for s in got:
            if len(s["three"]) != 3:
                problems.append(f"review {n}: '{s['odd']}' needs exactly three words that belong together")
            for w in [s["odd"], *s["three"]]:
                if w.lower() not in block_words:
                    problems.append(f"review {n}: '{w}' is not a word of units {start + 1}-{start + every}")
                if w.lower() in seen:
                    problems.append(f"review {n}: '{w}' appears twice")
                seen.add(w.lower())
    if problems:
        raise SystemExit("Odd one out:\n  " + "\n  ".join(problems))
    return sets


def reviews(units, odd_text, every=3, seed=11):
    rng = random.Random(seed)
    odd_by_review = odd_sets(odd_text, units, every)
    out = {}
    for start in range(0, len(units), every):
        block = units[start:start + every]
        used = {t["a"] for u in block for t in u["tr"]}
        pool = [w for u in block for w in u["words"] if w["en"] not in used]
        tr = [dict(ar=w["ar"], h=hint(w["en"]), a=w["en"]) for w in rng.sample(pool, min(12, len(pool)))]
        odd = []
        for st in odd_by_review[start // every + 1]:
            items = st["three"] + [st["odd"]]
            rng.shuffle(items)
            odd.append(dict(items=items, answer=st["odd"], cat=st["cat"]))
        part = rng.sample([p for u in block for p in u["partners"]], 8)
        left = [p[0] for p in part]
        right = [p[1] for p in part]
        order = list(range(8))
        rng.shuffle(order)
        match = dict(left=left, right=[right[i] for i in order],
                     answer=[chr(97 + order.index(i)) for i in range(8)])
        out[block[-1]["n"]] = dict(n=len(out) + 1, units=block, tr=tr, odd=odd, match=match)
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    mod = load(ROOT / "content" / f"book{n}.py", f"book{n}")
    book, units = mod.BOOK, mod.UNITS
    # QR codes open the book's audio page: <site>/books/b<n>#<unit>.<n> (content/site.json).
    site, placeholder = site_url()
    book["audio_base"] = site + book["audio_path"]
    if placeholder:
        print("  note: no site address in content/site.json, so the QR codes are placeholders (draft)")
    seen = a0_words()
    for k in range(1, n):
        prev = load(ROOT / "content" / f"book{k}.py", f"book{k}")
        seen |= {r[1].lower() for u in prev.UNITS for r in rows(u["words"], 4)}
    total, repeats = prepare(book, units, seen)
    if repeats:
        print(f"  {len(repeats)} words were taught before (not counted as new):", ", ".join(w for _, w in repeats))
    revs = reviews(units, mod.ODD)
    index = sorted({w["en"]: w["ar"] for u in units for w in u["words"]}.items(), key=lambda kv: kv[0].lower())
    new_words = total - book["prev_words"]

    slug = re.sub(r"[^a-z0-9]+", "-", book["title"].lower()).strip("-")
    out_dir = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else ROOT / "out").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(ROOT / "templates"),
                             autoescape=jinja2.select_autoescape(["html"]))
    env.globals.update(qr=qr_svg, font_faces=font_faces(), placeholder_links=placeholder,
                       footer=f"Balbal Book {n} · {book['title']} · {book['level']}")
    # "How to use this book": pages per unit and a pace of about nine new words a day, from the real book.
    pages = sorted({u["pages"] for u in units})
    per_unit = round(sum(len(u["words"]) for u in units) / len(units))
    days = max(7, round(per_unit / 9))
    plan = dict(pages=str(pages[0]) if len(pages) == 1 else f"{pages[0]}–{pages[-1]}", days=days,
                per_day=round(per_unit / days), prev=book["prev_words"], speaking=any(u.get("speaking") for u in units))
    ctx = dict(plan=plan, book=book, units=units, reviews=revs, index=index, total=total, new_words=new_words,
               partners=sum(len(u["partners"]) for u in units),
               logo=logo_svg())
    pdf_path = out_dir / f"balbal-book{n}-{slug}.pdf"
    parts = {}
    for part in ("body", "cover"):
        page = isolate_latin(env.get_template("level.html").render(part=part, **ctx))
        html_path = out_dir / f"balbal-book{n}-{part}.html"
        html_path.write_text(page, encoding="utf-8")
        parts[part] = out_dir / f"_book{n}-{part}.pdf"
        subprocess.run([find_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={parts[part]}", html_path.as_uri()],
                       check=True, capture_output=True, timeout=300)
    body, cover = pypdf.PdfReader(parts["body"]), pypdf.PdfReader(parts["cover"])
    w = pypdf.PdfWriter()
    w.add_page(cover.pages[0])
    for pg in body.pages[1:]:
        w.add_page(pg)
    w.add_metadata({"/Title": f"Balbal Book {n} · {book['title']}", "/Author": "Balbal"})
    with open(pdf_path, "wb") as f:
        w.write(f)
    for f in parts.values():
        f.unlink()
    print(pdf_path, f"pages: {len(w.pages)} · new words: {new_words} · total: {total}")


if __name__ == "__main__":
    main()
