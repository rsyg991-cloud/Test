# Balbal books · بلبل

PDF workbooks that teach English to Arabic speakers, sold online under the Balbal brand.
Goal of every book: a big vocabulary and the confidence to speak from page one.

## Build

Run from `books/`. Once, at the repository root: `npm install` (it brings JetBrains Mono).

```bash
pip install -r requirements.txt     # Python 3.10+
python build_a0.py                  # → out/balbal-a0-first-words.pdf
python build_level.py 1             # → out/balbal-book1-first-steps.pdf (Books 1–7: pass the number)
```

Needs Google Chrome (or Edge). If it is not found, set `CHROME=/path/to/chrome`. `out/` is not
committed: rebuild the PDFs.

**Site address (QR codes):** every book's QR codes open `<site>/books/<slug>#<track>` (A0 is `a0`,
Book 1 is `b1`). The site is set once for all books in `content/site.json` at the repository root.
While it is `null` the books build as drafts with placeholder codes; set the real domain and rebuild.
The page opens for learners who activated the book's code (the code is sold with the book; see the
repository's `README.md`); the site sends them on to the unit that holds the track.

## Audio

One recording per QR code, made with Pocket TTS (Kyutai) in British English (British voices,
like the books' spelling and the IELTS test), played on the book's companion pages (`/books/<slug>`):

```bash
python audio.py a0 b1                      # records what changed; --force records everything
python audio.py b1 --only 3.2              # one track (or several: --only 3.2,4.1)
python audio.py b1 --only 3.2 --clear      # say each word again until a recogniser hears it right
python audio.py --json-only a0 b1          # page data only
python loudness.py a0 b1                   # level recordings made before tts.py did it
```

Recording all eight books takes about an hour and a quarter on four CPU cores: run four `audio.py`
processes at once, each with `OMP_NUM_THREADS=1` and its own books (one thread each is as fast per
line as all four on one process).

`audio.py` reads the same content files as the builders, so a track says what its page prints:
A0 has `0.1` (alphabet), `LA`, `LD` … (three letters each), `N` (numbers), `T1`–`T18` (topic:
words, word partners, sentences, conversation) and `S` (first 20 sentences); level books have
four per unit: `<unit>.1` and `.2` (key words with examples), `.3` (word partners and grammar
examples) and `.4` (say-it sentences and the conversation), plus `.5` from Book 3 on (IELTS speaking). A new book needs no code if it keeps
`book1.py`'s format: run `audio.py` with its slug (`b2` …) and add its JSON to
`content/books/index.ts` (`BOOK_SLUGS`); `tests/books-audio.test.ts` checks every QR code has its recording.
Setup is in `tts.py` (the model is gated on Hugging Face: accept its terms once). A gap (`___`)
becomes a pause; names it would say the English way are respelled in `RESPELL` in `tts.py` (the
page still prints the name). Voices (VCTK speakers from England): `vera` narrates, `paul` is the
IELTS examiner, and dialogue voices (`anna`, `vera`, `paul`, `charles`) follow the names speakers
give. `vera` was chosen by test: a speech recogniser heard 34 of 40 single words exactly (Kokoro's
`bf_emma`: 19, often hearing a sound before the word). The voices are CC BY 4.0: the listen page
credits Kyutai and VCTK (`listen.credit`). `--engine kokoro --model DIR` still records the old way.

Clarity and loudness: every line is levelled to the same speech level (`tts.level`: the voices
differ by about 2 dB) and every track to -19 LUFS (`tts.write_mp3`, one gain per track, so timings
never move). `--clear` (needs `faster-whisper`) checks each word and word partner as the site plays it
with a speech recogniser (`clarity.py`, small.en) and says it again, up to six times, until it is
heard right; Pocket TTS says a word a little differently each time. British words without an r
(car, ear) rarely pass this American-trained recogniser and keep their first take.

`audio.py` also stores where each line starts and ends, so the site can play one word or sentence on
its own. Recordings made before it did that get their timings from `python timings.py <slugs>`, which
matches the silences in each MP3 to the pauses `audio.py` puts between lines.

## The website's copy of a book

The site never reads these Python files. After changing a book, write its data for the site:

```bash
python export.py b3        # → content/books/b3.book.json: units, words, meanings, practice
python audio.py --model DIR b3  # recordings and content/books/b3.audio.json (with line timings)
```

Then add the book's slug to `LIVE_BOOKS` in `content/books/index.ts` to open its pages on the site.
`tests/books-audio.test.ts` checks that every word in a unit can be played on its own.

## How it works

One content file per book → Jinja2 HTML template → headless Chrome → A4 PDF.

| Path | What it is |
|---|---|
| `content/a0.py` | A0 book content: letters, numbers, 18 picture topics, dialogs, word partners |
| `content/book1.py` | Book 1 content: 12 units (words, word partners, grammar, say-it sentences, dialog, talk, 60-second challenge) |
| `content/book2.py` | Book 2 content, same format: 12 units of about 66 words, following the platform's Stage 2 topics |
| `content/book3.py` | Book 3 content: 12 units of about 74 words, Stage 3 topics, `arabic="summary"`, plus `speaking` (IELTS Parts 1–3) |
| `content/book4.py` | Book 4 content: 12 units of about 66 words, Stage 4 topics, `arabic="none"`, English grammar notes (`grammar.en`) |
| `content/book5.py` | Book 5 content: 12 units of about 90 words, Stage 5 topics plus global issues and the mind |
| `content/book6.py` | Book 6 content: 12 units of about 80 words, Stage 6 topics, C1 grammar (hedging, inversion, the subjunctive, ellipsis) and academic English |
| `content/book7.py` | Book 7 content: 12 units of about 80 words, the ten Stage 7 topics plus media and truth and the IELTS exam itself (marking, paraphrase, describing data) |
| `build_level.py` + `templates/level.html` | Shared engine for Books 1–7. Builds the exercises, reviews, word list and answer key from the content, and flags words already taught in A0 or an earlier book |
| `build_a0.py` + `templates/a0.html` | A0 builder. Prints the cover on its own and swaps it in as page 1, because Chrome shrinks a page whose margins differ from the rest |
| `templates/base.css` | Styles shared by every book |
| `common.py` | Shared helpers: fonts (`font_faces`), site address (`site_url`), logo, `qr_svg`, `isolate_latin`, `find_chrome` |
| `audio.py` + `tts.py` | The recordings behind the QR codes (see Audio) |
| `timings.py` | Line timings for recordings made before `audio.py` stored them |
| `export.py` | Each book's content as JSON for the website (`content/books/<slug>.book.json`) |
| `assets/fonts/` | Noto Color Emoji (pictures) and DejaVu (only the symbols Thmanyah lacks), with licences |

The logo comes from the site (`public/brand/`).

## Series plan (8 books, tied to the platform's 7 stages)

| Book | Level | Words (cumulative, approx.) | Status |
|---|---|---|---|
| A0 · First words | A0 | 331 + 72 phrases | Done (62 pages) |
| 1 · First steps | A0 → A1 | 812 (481 new) | Done (77 pages) |
| 2 · Everyday English | A1 → A2 | 1,601 (789 new) | Done (93 pages) |
| 3 · Ready for IELTS | A2 → B1 | 2,483 (882 new) | Done (105 pages) |
| 4 · Foundation | B1 → B1+ | 3,278 (795 new) | Done (103 pages) |
| 5 · Development | B1+ → B2 | 4,354 (1,076 new) | Done (118 pages) |
| 6 · Advanced | B2 → C1 | 5,314 (960 new) | Done (118 pages) |
| 7 · Exam Mastery | C1 | 6,238 (924 new) | Done (116 pages) |

Arabic help: full in A0 and Books 1–2, strategy summaries only in Book 3, none from Book 4.

**Status:** all eight books are written and recorded in British English, re-recorded with Pocket TTS for clearer words (December 2026).
The site is live at https://balbalbook.vercel.app (`content/site.json`) and every book was rebuilt with live QR codes (December 2026). If the address changes (e.g. a custom domain), set it there and rebuild all eight books.
Books 4–7 have `arabic="none"`: only word meanings stay in Arabic, so goals, say, dialog and talk
carry "-" in the Arabic field and each grammar box has an English note in `en`. The review groups
units in threes, so a book with 10 or 11 units fails to build until it has 12. Books 3–7 print an
IELTS speaking page per unit with its own QR code and recording (`<unit>.5`: the examiner asks,
then pauses for the answer).

Writing a book: `build_level.py` prints a note for every example that doesn't contain its word
(the word itself or a common form: plural, -s, -ed, -ing, a few irregular pasts) and lists words
taught in an earlier book or unit: replace those so the new-word count is right. Keep examples to
one natural sentence; don't add a second sentence just to repeat the word. Word pages hold 18 words
on the first page, then share the rest evenly by estimated row height (`split_word_pages`), so no
page is left nearly empty.

Each level book's content file also has:
- `ODD`: the reviews' Odd one out, 16 hand-picked sets (four per review): three words that share
  one plain category and one word outside it. The builder checks every word comes from that
  review's units and none appears twice; the answer key prints the category.
- `BOOK["ielts"]` (Books 3–7): the IELTS speaking page's instructions and its self-check under the
  four official criteria (Fluency and Coherence, Lexical Resource, Grammatical Range and Accuracy,
  Pronunciation), growing with the level.
- `BOOK["challenge_checks"]`: the 60-second challenge's self-check, growing with the level.

Grammar practice: 5 items per unit in Books 1–4, 8 in Books 5–7. When a gap takes more than one
right answer, write them all: `got / had` (the key prints them; the site accepts any). Each grammar
point appears once in the series: check the contents pages before choosing one. The box exercise
blanks the unit's words in its say-it sentences, conversation and grammar examples, not in the
word-page examples.

Promises: covers, outcomes and goals say only what the book contains. Books 3–7 practise IELTS
Speaking; IELTS reading, listening and writing belong to a separate supplementary book (planned). The cover's promise and outcomes flow in one column above the footer: keep the promise
to about two lines and each outcome short, or the column runs out of room. Inside Arabic text, write English phrases without parentheses around them and list
them with «و» rather than long " / " lists, or the reading order breaks.

The website's old curriculum (removed in December 2026; still in git history before then) is where
each book's stage topics came from.

## Rules

- English learning material stays English and left-to-right. Arabic explanations use simple
  Modern Standard Arabic in the books; marketing text uses Saudi/Gulf dialect.
- Wrap English inside Arabic text through `isolate_latin` (already done in the builders), or
  the word order breaks.
- Brand: the site's tokens (`app/globals.css`): paper #FFFFFF, sheet #F2F9FE, ink #0A2540,
  action #0B5E8E, tile #4CC3F5, highlighter #BFE8FB; one highlighted word per headline;
  headlines in Thmanyah Serif Display Black only.
- Fonts: the books use the site's fonts, Thmanyah and JetBrains Mono (the owner's decision,
  December 2026). `common.py` reads them from `app/fonts/thmanyah/` and `node_modules/`; never
  copy the Thmanyah files into `books/` or share them as files. They are embedded in the PDFs.
- No passwords, API keys or database URLs in any file.
- Do not use the n8n account that is linked in Claude (n8n.ftcksu.com). It is a work account,
  not Balbal's.
- Check every build visually: `pdftoppm -r 45 -png out/<file>.pdf out/p`, then look at the pages.
  Check for empty space, overflow and broken Arabic/English order. `pdffonts out/<file>.pdf`
  should list only Thmanyah, JetBrains Mono, DejaVu and Noto Color Emoji.
