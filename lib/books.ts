import { BOOK_AUDIO, BOOK_CONTENT, LIVE_BOOKS, type BookSlug, type BookTrack, type BookUnit } from "@/content/books";

/** A book whose companion pages are open (see LIVE_BOOKS). */
export const isBookSlug = (s: unknown): s is BookSlug => typeof s === "string" && (LIVE_BOOKS as readonly string[]).includes(s);

/** One line of a recording, playable on its own. */
export interface Clip {
  src: string;
  start: number;
  end: number;
}

export function getBook(slug: BookSlug) {
  return { ...BOOK_CONTENT[slug], audio: BOOK_AUDIO[slug] };
}

export function getUnit(slug: BookSlug, unitId: string): BookUnit | undefined {
  return BOOK_CONTENT[slug].units.find((u) => u.id === unitId);
}

/** The unit whose pages carry this QR code (track id such as "3.2" or "T5"). */
export function unitForTrack(slug: BookSlug, trackId: string): BookUnit | undefined {
  return BOOK_CONTENT[slug].units.find((u) => u.tracks.includes(trackId));
}

export function unitTracks(slug: BookSlug, unit: BookUnit): BookTrack[] {
  const byId = new Map(BOOK_AUDIO[slug].tracks.map((t) => [t.id, t]));
  return unit.tracks.map((id) => byId.get(id)).filter((t): t is BookTrack => !!t);
}

/** Normalised text for matching a word or sentence to the line that says it. */
export const lineKey = (text: string) => text.trim().toLowerCase().replace(/[.!?]+$/, "");

/** Every line said in this unit's recordings, by its text (first time it is said). */
export function unitClips(slug: BookSlug, unit: BookUnit): Record<string, Clip> {
  const out: Record<string, Clip> = {};
  for (const t of unitTracks(slug, unit)) {
    for (const s of t.sections) {
      for (const l of s.lines) {
        const k = lineKey(l.text);
        if (l.start != null && l.end != null && !(k in out)) out[k] = { src: t.src, start: l.start, end: l.end };
      }
    }
  }
  return out;
}

/** Display title in the interface language (book titles are English names with an Arabic title). */
export const bookTitle = (slug: BookSlug, locale: string) => {
  const b = BOOK_CONTENT[slug].book;
  return locale === "ar" ? b.titleAr : b.title;
};

/** "A0" for the first book, then "Book 1" … "Book 7" (English); the label is localised by the caller. */
export const bookNumber = (slug: BookSlug) => BOOK_CONTENT[slug].book.n;
