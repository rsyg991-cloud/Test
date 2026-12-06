# Balbal — English books that talk

Balbal sells **eight English workbooks for Arabic speakers**, from zero (A0) to C1 and IELTS. The
books are the product. Every book comes with an **activation code**; the code opens that book's
**companion pages** on this site, which do what paper can't:

- **Hear every word**: tap a word or its example and hear just that line, from the book's own recordings.
- **Every recording**: the tracks behind the QR codes printed in the book (words, word partners,
  sentences, conversations and, from Book 3, IELTS speaking practice), with the script; tap a line
  to play from there, and the line being said is highlighted.
- **Flashcards**: add a unit's words, then review them with spaced repetition (SM-2, `lib/srs.ts`).
- **Practice**: a meaning quiz on each unit's words and the book's grammar exercises, checked straight away.

There is no AI grading, placement test or course of its own any more (removed in December 2026): the
book is the course, the site is its companion.

## The books

| Slug | Book | Level | Words |
|---|---|---|---|
| `a0` | A0 · First words | A0 | 349 |
| `b1` | Book 1 · First steps | A0 → A1 | 481 |
| `b2` | Book 2 · Everyday English | A1 → A2 | 789 |
| `b3` | Book 3 · Ready for IELTS | A2 → B1 | 882 |
| `b4` | Book 4 · Foundation | B1 → B1+ | 795 |
| `b5` | Book 5 · Development | B1+ → B2 | 1,076 |
| `b6` | Book 6 · Advanced | B2 → C1 | 960 |
| `b7` | Book 7 · Exam Mastery | C1 | 924 |

The books themselves (content, PDF builder, recordings) live in **`books/`**: read `books/CLAUDE.md`.
The site reads two JSON files per book from `content/books/`, both written from the books' own content:

- `<slug>.book.json` — units, words, Arabic meanings, examples, word partners, grammar practice (`books/export.py`)
- `<slug>.audio.json` — the recordings and where each line starts and ends (`books/audio.py`, `books/timings.py`)

Only the books in `LIVE_BOOKS` (`content/books/index.ts`) have open pages; the landing page shows the
others as coming soon, and `scripts/codes.ts` makes codes only for live books. A book goes live once its
British recordings are in (December 2026: all eight books).

## How a learner gets in

1. Picks books on `/buy` (no account needed; the price follows `orderPrice` in `lib/buy.ts`) and sends
   the order to the seller on WhatsApp (number and prices in `content/site.json`), then receives each
   book's PDF with its code, e.g. `B3-7KQ4-M9XP`.
2. Creates an account with a mobile number (`/register`, any country; email optional).
3. Enters the code on `/activate`. The book opens on the account for good (`BookAccess`).

A **QR code** in the book opens `/books/<slug>#<track>` (e.g. `/books/b3#3.2`). Signed out, the
visitor logs in first and still lands on that recording (`middleware.ts`, `lib/auth.ts` `safeNext`,
`components/books/QrJump.tsx`). Without the book on their account, they see it locked, with a link to
activate it.

### Activation codes

- One code per book, used once, by one account (`ActivationCode`; a code can list several books, for
  bundles later). 8 random characters from an alphabet without look-alikes after the book prefix:
  about 850 billion codes per book, so they can't be guessed. Typing is forgiving: lower case and
  spaces are fine.
- Make codes for the shop: `npx tsx scripts/codes.ts b3 500 --batch salla-2026-12` with `DATABASE_URL`
  pointing at the production database. It saves them and writes `codes/b3-salla-2026-12.csv`. The
  `codes/` folder is git-ignored: codes are like gift cards, never commit or share them except with the shop.
- When nobody can open the database (its Vercel variables are *sensitive*): put the codes in the
  sensitive variable `BALBAL_IMPORT_CODES`, one per line (`B3-7KQ4-M9XP b3 batch-name`), and redeploy;
  `scripts/import-codes.mjs` adds them during the build. Empty the variable afterwards.
- Each WhatsApp sale can make its own code with the n8n form in `automation/n8n/`.

### The old address

`balbaleng.vercel.app` was an older Vercel project with its own database. Its pages now redirect to
the live site (`next.config.ts`). To bring its learners across (accounts, open books, flashcards,
progress and its codes), connect its database to this project in Vercel → Storage with the prefix
`OLD` and redeploy: `scripts/import-old-site.mjs` copies them during the build and prints counts.
Then disconnect it again.

### The owner's dashboard

`/admin` lists subscribers (name, number, open books), filters them by book and writes a WhatsApp
message to each, with `{name}` for their first name: one tap opens the chat with the message ready.
It also shows how many codes are left per book. It has its own password, `ADMIN_PASSWORD` (a
sensitive Vercel variable, 10+ characters), because sign-up does not verify phone numbers; without
it the dashboard stays shut. Sending to everyone at once needs the WhatsApp Business API (Meta) and
n8n on the internet: not built yet.

`/admin/order` is for one WhatsApp order: tick the customer's books (the price follows) and copy or
send ready Arabic messages, from the welcome and prices, the order with payment details and a
reminder, to the book and its code, how to study, a follow-up, help when a code fails and the next
book (texts in `lib/order-messages.ts`). Once the transfer has arrived, "Make the code" saves a new
code for the ticked books in the database (one book: `B4-…`, several: `BB-…`, batch `admin-<month>`),
so the site accepts it at once. The payment details are typed on that page and kept in the database
(`Setting`), never in the code.

**The books' PDFs** live in a private Vercel Blob store (`balbal-book-pdfs`, connected as
`BLOB_READ_WRITE_TOKEN`), never in this repository, which is public. The owner uploads each book once
under "Book files" on `/admin/order` (the browser sends it straight to the store). A learner who
opened a book gets a "Download the book" button on its page; `/download/<book>` checks the book is
theirs and sends a link that works for ten minutes (`lib/book-pdf.ts`). Once every book of an order
is uploaded, the "Book and code" message gives download links instead of asking for attachments.

## Pages

```
/                       landing page (public)
/login, /register       mobile number + password; ?next= brings the learner back
/activate               enter a book's code
/library                my books, then the other books (locked)
/books/<slug>           a book's units (QR codes land here and jump to their unit)
/books/<slug>/<unit>    ?tab=words | listen | practice | cards
/review                 flashcards due today; ?book=&unit= for one unit
/buy                    pick books and order on WhatsApp (public)
/learn                  free lessons in Arabic, with the books' words and audio (public)
/learn/<slug>           one lesson; the level test is /learn/level-test
/admin                  the owner's dashboard (ADMIN_PASSWORD)
/admin/order            ready Arabic messages and a code for one order; the books' PDFs
/download/<book>        the book's PDF, for learners who opened it
```

## Search engines

- **Address.** Canonical links, the sitemap and Open Graph use `content/site.json` → `canonical`, else `url` (`lib/site.ts`).
  Set `canonical` to `https://www.balbaleng.com` once that domain's DNS points at Vercel.
- **Language.** Crawlers send no Accept-Language, so they get Arabic (`lib/i18n/config.ts`). Everyone keeps the same URLs.
- **What is indexed.** `/`, `/buy` and `/learn/*` (`app/sitemap.ts`, `app/robots.ts`).
  - The learner's pages and login/register are `noindex` (their route-group layouts).
  - `/admin` is `noindex` and disallowed.
- **Free lessons.** The text is in `content/learn/guides.tsx`, built only from the books' material.
  - Their audio plays signed out only for the recordings listed in `content/free-audio.ts`. The middleware lets those through; every other recording still needs an account.
  - When a lesson changes, update `LEARN_UPDATED`.
- **Structured data.** Organization, WebSite and the books with prices on `/`; Article, BreadcrumbList and FAQ on each lesson (`components/JsonLd.tsx`).
- **Search Console.** Set `GOOGLE_SITE_VERIFICATION` on Vercel to add Google's meta tag, or verify the domain by DNS.

## Code

```
app/(app)/              the signed-in pages above, with their layout and navigation
app/actions/books.ts    activate a code, add a unit's words to the flashcards, grade a card
app/actions/auth.ts     register, log in, log out
components/books/       word list, single-line clip player, track player and script, practice, flashcards
content/books/          the books' JSON (generated) and index.ts (types and registry)
lib/books.ts            book and unit lookups, each line's clip
lib/access.ts           activation codes: make, normalise, redeem; which books a learner owns
lib/srs.ts              spaced repetition
scripts/codes.ts        make activation codes for the shop
prisma/                 schema, migrations (additive only: tests/migrations.test.ts), demo seed
```

The database still holds the old course's tables (`LessonProgress`, `Attempt`, `BandSnapshot`,
`ActivityDay`) and the `/a1` free-unit sign-ups (`A1Lead`). Nothing uses them; they are kept because
migrations here never delete data.

## Brand

**Balbal (بلبل)** — the bulbul, the bird that sings: Balbal is about learning to speak. The mark is a singing bulbul leaning forward mid-song: a navy bird with an open beak and two sound waves, its eye and wing cut in sky blue, on a sky tile. The wordmark is "Balbal" (the second "bal" marked by the pale-sky highlighter) beside "بلبل"; on phones the header shows the mark and "Balbal" only. The layout language comes from the exam: answer-sheet bubbles, ruled lines, the highlighter that marks what matters.

- **Colours** ("pure sky and white") are tokens in `app/globals.css`. The site is always light (dark tokens exist behind a `dark` class on `<html>`, unused): a white page with ice-blue cards (`#F2F9FE`), navy text (`#0A2540`), one action colour (ocean `#0B5E8E` in light, sky `#4CC3F5` in dark), the sky logo tile (`--tile` / `--on-tile`), a pale-sky highlighter (`#BFE8FB`), green for correct, red for wrong. Every text colour passes WCAG AA on its surfaces in both themes.
- **Type**: the Thmanyah family for both languages — **Thmanyah Serif Display Black** for headlines (`.font-display`), **Thmanyah Sans** (400/500/700/900) for all other text, Arabic and English — and JetBrains Mono for numbers, codes and track ids (`.num`). The word "Balbal" in the logo stays Archivo Black (outlined paths, no font file). The books use the same fonts.
- **Logo** files are in `public/brand/` (lockup, on-dark, one-colour, mark); the site's `<Logo>` uses the same outlined paths (`components/logo-paths.ts`), and `app/icon.svg`, `app/apple-icon.tsx` and `app/opengraph-image.tsx` are built from the mark.
- One highlighted word per headline (`.hl`), tight corners (6 / 10 / 16 px), borders rather than shadows.
- **The homepage** is the one place with a richer motion style: a dark "night sky" hero (`.scene-dark`, moving aurora, grain), the brand video in a phone frame (`public/media/balbal-ad.mp4`, 720p, muted until the visitor taps the sound button; poster `balbal-ad-poster.jpg`), drifting book covers (`public/media/covers/`, the first page of each PDF as 480px WebP), live mini-demos and scroll reveals (`components/landing/Motion.tsx`). Everything respects `prefers-reduced-motion`.
- **Videos** (reels, TikTok posts, the homepage ad) are made with the project skill in `.claude/skills/balbal-video/`: Arabic voiceover, the books' English voice, the brand's motion templates and a Whisper check of every line.
- "بلبل" in the logo is set in **Thmanyah Serif Display Black**, outlined to SVG paths so the logo looks the same before fonts load.
- **Thmanyah licence**: the font is free for personal and commercial use, including website and app interfaces ([font.thmanyah.com](https://font.thmanyah.com), FAQ). The site loads it with `next/font/local` from `app/fonts/thmanyah/` (only the 5 web weights it uses). Keep these files for this site only: don't modify them or ship them in another product or download.
- The platform was called BandUp before. The session cookie keeps the name `bandup_session` on purpose: renaming it would log everyone out.

## Two languages: Arabic and English

The interface is in **English and Arabic (Saudi / Gulf dialect, right-to-left)**.

- **First visit** follows the browser (`Accept-Language`). The **العربية / English** button switches at any time; the choice is kept in a cookie (`balbal_lang`) and on the account (`User.locale`).
- **Learning material stays English** in both languages — the books' words, examples, sentences and recordings — and reads left-to-right inside Arabic pages (`lang="en" dir="ltr"`). Word meanings are in Arabic, as in the books.
- **How it works:** `lib/i18n/` — `messages/en.ts` is the source of truth; `messages/ar.ts` must have exactly the same keys (the type system and `tests/i18n.test.ts` check keys, placeholders, tags, all six Arabic plural forms and that the Arabic copy is really Arabic). Server components use `await getT()`, client components `useT()`; both give `t(key, vars)`, `plural(key, n)`, `rich(key)` for `<b>`/`<hl>`/`<em>` tags and `formatDate`. Layout uses logical CSS (`ms-`/`pe-`/`start-`/`text-start`), and arrows flip in right-to-left.

## Run it

```bash
npm install
cp .env.example .env        # point DATABASE_URL(_UNPOOLED) at any Postgres
npm run setup               # run migrations and seed a demo learner
npm run dev                 # http://localhost:3000
```

Demo learner: mobile `0500000000` (or `demo@balbal.app`) / `demo12345`, who owns A0, Book 1 and
Book 3. The seed prints one unused code per book to try `/activate`.

Checks:

```bash
npm run typecheck
npm test                    # i18n, phone numbers, migrations, every QR code has its recording and timings
npm run build
BASE_URL=http://localhost:3000 npm run e2e   # browser smoke test: QR link → login → recording, a word's clip, activation
```

**Deploying**: Vercel + Neon, every push deploys automatically — step-by-step in **[docs/deploy.md](docs/deploy.md)**.

*IELTS is a registered trademark of its owners. Balbal is independent and not affiliated with them.*
