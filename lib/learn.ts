import { BOOK_CONTENT, type BookSlug, type BookUnit } from "@/content/books";
import type { WordRow } from "@/components/books/WordList";
import { isFreeAudio } from "@/content/free-audio";
import { lineKey, unitClips, type Clip } from "@/lib/books";

/**
 * The free lessons (/learn) show real units from the books. Their audio plays only when the
 * recording is in the free list (content/free-audio.ts): the rest stays behind the book's code.
 */
export function sampleUnit(slug: BookSlug, id: string) {
  const unit = BOOK_CONTENT[slug].units.find((u) => u.id === id) as BookUnit;
  if (!unit) throw new Error(`No unit ${slug}/${id}`);
  const all = unitClips(slug, unit);
  const clip = (text: string | null | undefined): Clip | undefined => {
    const c = text ? all[lineKey(text)] : undefined;
    return c && isFreeAudio(c.src) ? c : undefined;
  };
  const rows: WordRow[] = unit.words.map((w) => ({ ...w, clip: clip(w.en), exClip: clip(w.ex) }));
  return { unit, clip, rows };
}

/** A book's size, for the lessons' call to action. */
export function bookStats(slug: BookSlug) {
  const { book, units } = BOOK_CONTENT[slug];
  const words = units.reduce((n, u) => n + u.words.length, 0);
  return { book, units: units.length, words };
}

/** Every book's grammar titles, in order (the grammar lesson's map). */
export const grammarMap = () =>
  (Object.keys(BOOK_CONTENT) as BookSlug[])
    .map((slug) => ({ ...BOOK_CONTENT[slug].book, topics: BOOK_CONTENT[slug].units.flatMap((u) => (u.grammar ? [u.grammar.title] : [])) }))
    .filter((b) => b.topics.length > 0);

export interface LevelBand {
  level: string;
  slug: BookSlug;
  words: { en: string; options: string[]; answer: string }[];
}

/**
 * The level test: four words from each book, picked evenly through the book (not at random, so the
 * page is the same for everyone and for search engines), each with three wrong meanings from the same book.
 */
export function levelTest(perBand = 4): LevelBand[] {
  const order: BookSlug[] = ["a0", "b1", "b2", "b3", "b4", "b5", "b6"];
  return order.map((slug) => {
    const pool = BOOK_CONTENT[slug].units
      .flatMap((u) => u.words)
      .filter((w) => w.ar && /^[A-Za-z]+$/.test(w.en) && !/[()]/.test(w.ar) && w.ar.length <= 24)
      .filter((w, i, xs) => xs.findIndex((o) => o.ar === w.ar || o.en === w.en) === i);
    const step = Math.floor(pool.length / (perBand + 1));
    const words = Array.from({ length: perBand }, (_, k) => {
      const at = step * (k + 1);
      const w = pool[at];
      const gap = Math.max(7, Math.floor(step / 3));
      const wrong: string[] = [];
      for (let d = 1; wrong.length < 3 && d < pool.length; d++) {
        const ar = pool[(at + d * gap) % pool.length].ar as string;
        if (ar !== w.ar && !wrong.includes(ar)) wrong.push(ar);
      }
      const options = [...wrong];
      options.splice((at + k) % 4, 0, w.ar as string);
      return { en: w.en, options, answer: w.ar as string };
    });
    return { level: BOOK_CONTENT[slug].book.level, slug, words };
  });
}
