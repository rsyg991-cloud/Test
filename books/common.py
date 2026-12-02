"""Shared by the book builders (build_a0.py, build_level.py): Chrome, QR codes, bidi, fonts, logo.

The books use the site's own fonts (decided by the owner, December 2026): Thmanyah Serif Display
Black for headlines, Thmanyah Sans for all other text in both scripts, JetBrains Mono for numbers.
They are read from the site (app/fonts/thmanyah/, node_modules/@fontsource/jetbrains-mono), never
copied into books/. Run `npm install` at the repository root once for JetBrains Mono.
"""
import os
import pathlib
import re
import shutil

from reportlab.graphics.barcode import qrencoder

ROOT = pathlib.Path(__file__).resolve().parent   # books/
REPO = ROOT.parent                               # the site

_THMANYAH = REPO / "app" / "fonts" / "thmanyah"
_MONO = REPO / "node_modules" / "@fontsource" / "jetbrains-mono" / "files"
FONT_FILES = {
    "Head": {900: _THMANYAH / "thmanyahserifdisplay-Black.woff2"},
    "Body": {400: _THMANYAH / "thmanyahsans-Regular.woff2", 500: _THMANYAH / "thmanyahsans-Medium.woff2",
             700: _THMANYAH / "thmanyahsans-Bold.woff2", 900: _THMANYAH / "thmanyahsans-Black.woff2"},
    "Mono": {500: _MONO / "jetbrains-mono-latin-500-normal.woff2", 700: _MONO / "jetbrains-mono-latin-700-normal.woff2"},
    # Pictures in A0 and the unit icons: Noto Color Emoji (OFL), the one font kept in books/.
    "Pic": {None: ROOT / "assets" / "fonts" / "NotoColorEmoji.ttf"},
}
# "Arab" is the same family as "Body": one family for both scripts, as on the site.
FONT_FILES["Arab"] = FONT_FILES["Body"]


# Symbols Thmanyah and JetBrains Mono don't have (IPA in A0's letter sounds, Greek θ, arrows, ♪, ✓ ✗):
# DejaVu (free licence), used for these characters only, so every machine prints the same glyphs.
SYMBOLS = "U+0250-02FF, U+0370-03FF, U+2190-21FF, U+2600-27BF"
SYMBOL_FILES = {"Head": ROOT / "assets/fonts/DejaVuSans.ttf", "Body": ROOT / "assets/fonts/DejaVuSans.ttf",
                "Arab": ROOT / "assets/fonts/DejaVuSans.ttf", "Mono": ROOT / "assets/fonts/DejaVuSansMono.ttf"}


def font_faces() -> str:
    """@font-face rules for base.css. Stops with a clear message if a font file is missing."""
    paths = [p for faces in FONT_FILES.values() for p in faces.values()] + list(SYMBOL_FILES.values())
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        raise SystemExit("Missing font files (run `npm install` at the repository root):\n  " + "\n  ".join(missing))
    rules = []
    for family, faces in FONT_FILES.items():
        for weight, path in faces.items():
            w = f" font-weight: {weight};" if weight else ""
            rules.append(f'@font-face {{ font-family: "{family}"; src: url("{path.as_uri()}");{w} }}')
    # Chrome matches a face by weight before it looks at unicode-range, so the symbols are declared
    # once per weight the family has; otherwise bold text falls back to a system font.
    for family, path in SYMBOL_FILES.items():
        for weight in FONT_FILES[family]:
            rules.append(f'@font-face {{ font-family: "{family}"; src: url("{path.as_uri()}"); font-weight: {weight}; unicode-range: {SYMBOLS}; }}')
    return "\n".join(rules)


PLACEHOLDER_SITE = "https://balbal.example"


def site_url(explicit: str | None = None) -> tuple[str, bool]:
    """The address the QR codes open: --site-url, else $BALBAL_SITE_URL, else content/site.json.

    Returns (url, is_placeholder). Without a real address the books still build, as drafts whose
    footer says the audio links are placeholders.
    """
    import json
    url = explicit or os.environ.get("BALBAL_SITE_URL") or json.loads((REPO / "content" / "site.json").read_text())["url"]
    if url and not re.match(r"^https?://[^/]+", url):
        raise SystemExit(f"Not a site address: {url!r} (expected e.g. https://balbal.co)")
    return ((url or PLACEHOLDER_SITE).rstrip("/"), not url)


def logo_svg() -> str:
    return (REPO / "public" / "brand" / "balbal-logo.svg").read_text(encoding="utf-8")


def find_chrome():
    """Chrome or Edge on Linux, macOS or Windows; set CHROME to override."""
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"):
        if shutil.which(name):
            return shutil.which(name)
    for path in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                 r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                 r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                 r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                 *map(str, sorted(pathlib.Path("/opt/pw-browsers").glob("chromium-*/chrome-linux*/chrome")))):
        if pathlib.Path(path).exists():
            return path
    raise SystemExit("Chrome not found. Install Google Chrome or set CHROME=/path/to/chrome")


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


LATIN = re.compile(r"[A-Za-z0-9'’][A-Za-z0-9'’ ,/+\-]*[A-Za-z0-9'’]|[A-Za-z0-9'’]")


def isolate_latin(page: str) -> str:
    """Wrap English runs inside Arabic text so the bidi order stays correct."""
    def fix(m):
        text = LATIN.sub(lambda t: f'<span class="lat" dir="ltr">{t.group(0)}</span>', m.group(2).replace('&#39;', '’'))
        return m.group(1) + text
    return re.sub(r'(<[^>]*lang="ar"[^>]*>)([^<]*)', fix, page)
