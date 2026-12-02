# Balbal (بلبل)

Two products live in this repository:

- **The website** (Next.js): everything outside `books/`. Start with `README.md`.
- **The books** (PDF workbooks): `books/`. Read `books/CLAUDE.md` before working on any book.
- **The A1 workbook sample** joins the two: `content/a1/u01.yaml` is printed by `scripts/a1/build.py`
  and served on `/a1` and `/a1/u1`. See `docs/a1-workbook.md`.

Rules for every task:

- Brand and design: tokens in `app/globals.css` and the Brand section of `README.md`. Fonts are
  Thmanyah (headlines: Serif Display Black; text: Sans) and JetBrains Mono, on the site and in the books.
- Interface text lives in `lib/i18n/messages/en.ts` and `ar.ts` (same keys); learning material stays English.
- Do not use the n8n account that is linked in Claude (n8n.ftcksu.com): it is a work account, not Balbal's.
- No passwords, API keys or database URLs in any file.
- Don't merge into the default branch without the owner's approval.
