# A1 workbook: landing page, audio pages and the PDF

The A1 workbook ("English from zero", كتاب الإنجليزي من الصفر) is a printed/PDF beginner course.
Its source is **`content/a1/u*.yaml`**, one file per unit. Everything else is generated from it:

| What | Where | Made by |
|---|---|---|
| The PDF | `out/a1/balbal-a1-unit1.pdf` (and `public/a1/` with `--publish`) | `scripts/a1/build.py` |
| The recordings 1.1–1.6 | `public/a1/audio/u1/<id>.mp3` | `scripts/a1/audio.py` |
| Page data (titles, scripts, durations, goals) | `content/a1/u1.audio.json` | `scripts/a1/audio.py` |
| Where the published PDF is | `content/a1/book.json` | `scripts/a1/build.py --publish` |

Don't edit the generated files by hand: edit the YAML and run the scripts again.

## Pages

- **`/a1`** — the landing page, in Arabic and English (the site's language switch). The form asks
  for a name, a mobile number (any country, same checks as sign-up), an optional email and consent to
  messages. Each request is saved in the `A1Lead` table (one row per number; asking again updates it)
  and, if `A1_LEADS_WEBHOOK_URL` is set, posted after the response to the n8n "Sample Request" webhook
  as `{ name, phone, email, consent, source, locale }`. `source` comes from `?utm_source=` or `?src=`.
  After the form: a download button for the PDF once `content/a1/book.json` names one, and a link to
  the audio page.
- **`/a1/u1`** — every recording of Unit 1 with a player (play/pause, seek, 0.75×), where the book uses
  it, and the script behind a "show" button. The book's QR codes open `/a1/u1#1.4` and so on: the card
  with that id is outlined.

## Recording the audio

Same setup as the site's audio (`scripts/audio/generate.py`): Python 3.12 with `misaki[en]`,
`kokoro-onnx`, `soundfile`, `pyyaml` and spaCy's `en_core_web_sm`, plus `kokoro-v1.0.onnx` and
`voices-v1.0.bin` from https://huggingface.co/fastrtc/kokoro-onnx in one folder, and ffmpeg.

```bash
python scripts/a1/audio.py --model DIR              # all tracks
python scripts/a1/audio.py --model DIR --only 1.4   # one track
python scripts/a1/audio.py --json-only              # page data only (after a text change that needs no new audio)
```

What each track says is in the unit's `audio:` section: either `read:` (blocks of the unit: `vocab`,
`countries`, `chunks`, `dialogue`, `alphabet`, `record`) or explicit `lines:`. Printed chunks with a gap
(`Hello, I'm ___.`) need a `say:` line. Voices: narrator `af_heart`, Mr Lee `am_michael`, Noura
`af_bella`, Faisal `am_puck`; speed 0.9. Names Kokoro gets wrong go in `scripts/audio/pronunciations.py`.

## Building the PDF

```bash
npm install                                    # JetBrains Mono comes from @fontsource/jetbrains-mono
pip install pyyaml jinja2 reportlab            # ReportLab draws the QR codes
python3 scripts/a1/build.py                                         # → out/a1/ (draft until content/site.json has the domain)
python3 scripts/a1/build.py --publish                               # also public/a1/ + content/a1/book.json
```

- The QR codes open the address in `content/site.json`, shared with every book (`--site-url` or
  `A1_SITE_URL` override it). Until it is set the PDF is a draft with placeholder codes, and
  `--publish` refuses to run, so a published book never has dead codes.
- Fonts are the site's own files, set up in `books/common.py` and shared with every book: Thmanyah
  Serif Display Black (headlines), Thmanyah Sans 400/500/700/900 (all other text, Arabic and English)
  from `app/fonts/thmanyah/`, JetBrains Mono 500/700 for numbers, and DejaVu only for ♪ ✓ ✗ →.
  Colours, highlighter, radii and the logo follow `app/globals.css` and `public/brand/`.
- Chrome or Chromium prints the PDF (`--chrome PATH` or `$CHROME` if it isn't on the PATH).
- Thmanyah ends up embedded (subset) in the PDF: approved by the owner for the books (December 2026).

## n8n

The lead workflow from the A1 kit checks `consent` **and a valid email**. The form makes email optional,
so a lead with no email gets a 400 from that workflow (it is still saved in `A1Lead`). Before switching
the webhook on, change the workflow's check to consent only, match rows by `phone` instead of `email`,
and send the Day 0 email only when there is an email.
