"""Build the Balbal A1 workbook PDF from content/a1/*.yaml, set in the site's own fonts.

  python3 scripts/a1/build.py --site-url https://YOUR-DOMAIN [--out out/a1] [--publish]

Renders scripts/a1/book.html with Jinja2, then prints an A4 PDF with headless Chrome.
- Fonts: Thmanyah Sans + Thmanyah Serif Display from app/fonts/thmanyah/ and JetBrains Mono from
  @fontsource/jetbrains-mono (npm install first), the same files and weights the site uses.
- Audio: every QR code opens <site-url>/a1/<slug>#<track>, the audio page (app/a1/[unit]).
  --site-url falls back to $A1_SITE_URL; without either the build stops, so no book is printed
  with dead QR codes.
- --publish also copies the PDF to public/a1/, where the landing page (/a1) links to it.
Needs Python 3 with PyYAML, Jinja2 and ReportLab (for the QR codes), and Chrome or Chromium.
"""
import argparse
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

import jinja2
import markupsafe
from reportlab.graphics.barcode import qrencoder

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a1lib  # noqa: E402

ROOT = a1lib.ROOT
FONTS = {
    "display": ROOT / "app/fonts/thmanyah/thmanyahserifdisplay-Black.woff2",
    "sans": {w: ROOT / f"app/fonts/thmanyah/thmanyahsans-{n}.woff2" for w, n in ((400, "Regular"), (500, "Medium"), (700, "Bold"), (900, "Black"))},
    "mono": {w: ROOT / f"node_modules/@fontsource/jetbrains-mono/files/jetbrains-mono-latin-{w}-normal.woff2" for w in (500, 700)},
}
PDF_NAME = "balbal-a1-unit1.pdf"


def qr_svg(data: str, size_mm: float = 18) -> str:
    q = qrencoder.QRCode(None, qrencoder.QRErrorCorrectLevel.M)
    q.addData(data)
    q.make()
    n = q.getModuleCount()
    quiet = 2
    dim = n + 2 * quiet
    parts = [f"M{c + quiet} {r + quiet}h1v1h-1z" for r in range(n) for c in range(n) if q.isDark(r, c)]
    return (f'<svg class="qr" viewBox="0 0 {dim} {dim}" width="{size_mm}mm" height="{size_mm}mm" '
            f'shape-rendering="crispEdges" role="img" aria-label="QR code for audio">'
            f'<rect width="{dim}" height="{dim}" fill="#fff"/>'
            f'<path d="{"".join(parts)}" fill="#0A2540"/></svg>')


def blankify(q: str):
    out = html.escape(q).replace("________", "<span class='blank' style='min-width:55mm'></span>")
    return markupsafe.Markup(out.replace("___", "<span class='blank'></span>"))


LATIN = re.compile(r"[A-Za-z0-9'’][A-Za-z0-9'’ ,/\-]*[A-Za-z0-9'’]|[A-Za-z0-9'’]")


def isolate_latin(page: str) -> str:
    """Wrap English runs inside Arabic text so the bidi order stays correct."""
    def fix(m):
        text = LATIN.sub(lambda t: f'<span class="lat" dir="ltr">{t.group(0)}</span>', m.group(2).replace('&#39;', '’'))
        return m.group(1) + text
    return re.sub(r'(<[^>]*lang="ar"[^>]*>)([^<]*)', fix, page)


def answers(unit):
    """Collect the answer key from exercise data, so it can never drift."""
    key = []
    for s in unit["sessions"]:
        for b in s["blocks"]:
            if b.get("type") != "exercise":
                continue
            kind = b.get("kind")
            if kind in ("listen", "speak"):
                continue
            if kind == "match":
                key.append((b["id"], b["answers"]))
            elif kind == "table":
                key.append((b["id"], [" · ".join(r) for r in b["rows"]]))
            else:
                key.append((b["id"], [f'{i}. {it["a"]}' for i, it in enumerate(b["items"], 1)]))
        for b in s["blocks"]:
            if b.get("type") in ("record", "write") and b.get("model"):
                key.append((b["id"], ["Model: " + b["model"]]))
    return sorted(key, key=lambda k: [int(x) for x in k[0].split(".")])


def find_chrome(explicit):
    for c in [explicit, os.environ.get("CHROME"), "google-chrome", "chromium", "chromium-browser", "/opt/pw-browsers/chromium"]:
        if not c:
            continue
        p = shutil.which(c) or (c if os.path.isfile(c) else None)
        if p:
            return p
        # Playwright's folder layout: /opt/pw-browsers/chromium-NNNN/chrome-linux/chrome
        for hit in sorted(pathlib.Path("/opt/pw-browsers").glob("chromium-*/chrome-linux*/chrome")) if c.startswith("/opt/pw-browsers") else []:
            return str(hit)
    sys.exit("Chrome or Chromium not found: pass --chrome PATH or set CHROME.")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--site-url", default=os.environ.get("A1_SITE_URL"), help="the site the QR codes open, e.g. https://balbal.app")
    ap.add_argument("--content", default=str(a1lib.CONTENT))
    ap.add_argument("--out", default=str(ROOT / "out" / "a1"))
    ap.add_argument("--edition", default="Free sample · Unit 1")
    ap.add_argument("--chrome", default=None)
    ap.add_argument("--publish", action="store_true", help=f"also copy the PDF to public/a1/{PDF_NAME}")
    args = ap.parse_args()
    if not args.site_url or not re.match(r"^https?://[^/]+", args.site_url):
        sys.exit("Give the site address for the QR codes: --site-url https://YOUR-DOMAIN (or set A1_SITE_URL).")
    site = args.site_url.rstrip("/")

    missing = [str(p) for p in [FONTS["display"], *FONTS["sans"].values(), *FONTS["mono"].values()] if not p.exists()]
    if missing:
        sys.exit("Missing font files (run npm install for JetBrains Mono):\n  " + "\n  ".join(missing))
    fonts = {
        "display": FONTS["display"].as_uri(),
        "sans": {w: p.as_uri() for w, p in FONTS["sans"].items()},
        "mono": {w: p.as_uri() for w, p in FONTS["mono"].items()},
    }

    units = a1lib.load_units(pathlib.Path(args.content))
    for u in units:  # Fail before printing if a track can't be read out.
        for t in u["audio"]["tracks"]:
            a1lib.track_segments(u, t)

    env = jinja2.Environment(loader=jinja2.FileSystemLoader(HERE), autoescape=jinja2.select_autoescape(["html"]))
    env.globals.update(
        qr=qr_svg,
        blankify=blankify,
        script_text=a1lib.script_text,
        audio_url=lambda u, tid: a1lib.audio_url(site, u, tid),
        # Printed without "https://": shorter to type, and copies cleanly out of the PDF. The QR codes keep the full URL.
        audio_page=lambda u: re.sub(r"^https?://", "", site) + f"/a1/{u['slug']}",
    )
    logo = (ROOT / "public/brand/balbal-logo.svg").read_text(encoding="utf-8")
    mark = (ROOT / "public/brand/balbal-mark.svg").read_text(encoding="utf-8")
    page = env.get_template("book.html").render(
        units=units, answers=answers, logo=logo, mark=mark, fonts=fonts, edition=args.edition,
        audio_home=re.sub(r"^https?://", "", site) + "/a1/" + units[0]["slug"],
    )
    page = isolate_latin(page)

    out_dir = pathlib.Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "balbal-a1.html"
    html_path.write_text(page, encoding="utf-8")
    pdf_path = out_dir / PDF_NAME
    subprocess.run([find_chrome(args.chrome), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
                    "--virtual-time-budget=15000", "--allow-file-access-from-files",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True, timeout=180)
    print(pdf_path)
    if args.publish:
        dest = ROOT / "public" / "a1" / PDF_NAME
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pdf_path, dest)
        (a1lib.CONTENT / "book.json").write_text(json.dumps({"pdf": f"/a1/{PDF_NAME}", "siteUrl": site}, indent=2) + "\n", encoding="utf-8")
        print(dest)


if __name__ == "__main__":
    main()
