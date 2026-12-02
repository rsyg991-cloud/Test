# Balbal (بلبل)

Two products live in this repository:

- **The books** (PDF workbooks): `books/`. Read `books/CLAUDE.md` before working on any book.
  The books are the product: each is sold with an activation code.
- **The website** (Next.js): everything outside `books/`, the books' companion. A code opens its
  book's pages: words with audio, the recordings, flashcards and practice. Start with `README.md`.
- They meet in `content/books/`: `books/export.py` and `books/audio.py` write each book's JSON there.
  After changing a book, run both (and `books/timings.py` for recordings made before December 2026).

Rules for every task:

- Brand and design: tokens in `app/globals.css` and the Brand section of `README.md`. Fonts are
  Thmanyah (headlines: Serif Display Black; text: Sans) and JetBrains Mono, on the site and in the books.
- Interface text lives in `lib/i18n/messages/en.ts` and `ar.ts` (same keys); learning material stays English.
- Do not use the n8n account that is linked in Claude (n8n.ftcksu.com): it is a work account, not Balbal's.
- No passwords, API keys or database URLs in any file. Never commit activation codes (`codes/`).
- Don't merge into the default branch without the owner's approval.
