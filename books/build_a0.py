"""Build the Balbal A0 picture book from content/a0.py.

Usage: python3 -I build_a0.py <out_dir>
"""
import sys, subprocess, pathlib, random, importlib.util
import jinja2
import pypdf
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import qr_svg, isolate_latin, find_chrome, font_faces, logo_svg, site_url  # noqa: E402  shared helpers

ROOT = pathlib.Path(__file__).resolve().parent
out_dir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "out").resolve()
out_dir.mkdir(parents=True, exist_ok=True)

spec = importlib.util.spec_from_file_location("a0", ROOT / "content" / "a0.py")
a0 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a0)


def build_reviews(themes, every=5, seed=7):
    """A review after every `every` themes: picture quiz, odd one out, speaking."""
    rng = random.Random(seed)
    reviews = []
    for end in range(every, len(themes) + every, every):
        block = themes[max(0, end - every):min(end, len(themes))]
        if not block:
            continue
        pool = [w for t in block if t["id"] != "time" for w in t["words"] if not w[0].startswith("#")]
        quiz = rng.sample(pool, 8)
        odd = []
        for i in range(4):
            a, b = rng.sample(block, 2)
            three = rng.sample(a["words"], 3)
            one = rng.choice(b["words"])
            row = three + [one]
            rng.shuffle(row)
            odd.append({"words": [w[1] for w in row], "answer": one[1], "group": a["title"]})
        talk = rng.sample(pool, 6)
        reviews.append({"after": min(end, len(themes)), "titles": [t["title"] for t in block],
                        "quiz": quiz, "odd": odd, "talk": talk})
    return reviews


def main():
    themes = a0.THEMES
    for t in themes:
        t["dialog"] = a0.DIALOGS[t["id"]]
        t["chunks"] = a0.CHUNKS[t["id"]]
    seen = {w[1] for l in a0.LETTERS for w in l[3]}
    seen |= {p_w[1] for p in a0.PAIRS for p_w in p[3]}
    seen |= {n[1] for n in a0.NUMBERS} | {t_[1] for t_ in a0.TENS}
    for t in themes:
        seen |= {w[1] for w in t["words"]}
        t["running"] = len(seen)
    reviews = {r["after"]: r for r in build_reviews(themes)}

    index = {}
    for l in a0.LETTERS:
        for pic, en, ar, st in l[3]:
            index.setdefault(en, ar)
    for t in themes:
        for pic, en, ar, st in t["words"]:
            index.setdefault(en, ar)
    for n, en, ar in a0.NUMBERS:
        index.setdefault(en, ar)
    for p in a0.PAIRS:
        for pic, en, ar in p[3]:
            index.setdefault(en, ar)
    index_items = sorted(index.items(), key=lambda kv: kv[0].lower())
    total_words = len(index_items) + len(a0.TENS) + len(a0.LITTLE_WORDS)
    total_chunks = sum(len(v) for v in a0.CHUNKS.values())

    env = jinja2.Environment(loader=jinja2.FileSystemLoader(ROOT / "templates"),
                             autoescape=jinja2.select_autoescape(["html"]))
    env.globals["qr"] = qr_svg
    env.globals["font_faces"] = font_faces()
    env.globals["footer"] = "Balbal A0 · First words"
    # QR codes open the book's audio page: <site>/books/a0#<track> (content/site.json).
    site, placeholder = site_url()
    a0.BOOK["audio_base"] = site + a0.BOOK["audio_path"]
    env.globals["placeholder_links"] = placeholder
    if placeholder:
        print("  note: no site address in content/site.json, so the QR codes are placeholders (draft)")
    logo = logo_svg()
    ctx = dict(
        book=a0.BOOK, letters=a0.LETTERS, pairs=a0.PAIRS, numbers=a0.NUMBERS, tens=a0.TENS,
        themes=themes, reviews=reviews, little=a0.LITTLE_WORDS, starters=a0.STARTER_SENTENCES,
        index_items=index_items, total_words=total_words, total_chunks=total_chunks, logo=logo)
    pdf_path = out_dir / "balbal-a0-first-words.pdf"
    parts = {}
    for part in ("body", "cover"):
        page = isolate_latin(env.get_template("a0.html").render(part=part, **ctx))
        html_path = out_dir / f"balbal-a0-{part}.html"
        html_path.write_text(page, encoding="utf-8")
        parts[part] = out_dir / f"_a0-{part}.pdf"
        subprocess.run([find_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={parts[part]}", html_path.as_uri()],
                       check=True, capture_output=True, timeout=300)
    # Chrome scales a page whose margins differ from the rest, so the full-bleed
    # cover is printed on its own and swapped in as page 1.
    body, cover = pypdf.PdfReader(parts["body"]), pypdf.PdfReader(parts["cover"])
    w = pypdf.PdfWriter()
    w.add_page(cover.pages[0])
    for pg in body.pages[1:]:
        w.add_page(pg)
    w.add_metadata({"/Title": "Balbal A0 · First words", "/Author": "Balbal"})
    with open(pdf_path, "wb") as f:
        w.write(f)
    for f in parts.values():
        f.unlink()
    print(pdf_path, "words:", total_words)


if __name__ == "__main__":
    main()
