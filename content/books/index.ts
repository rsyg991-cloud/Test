/**
 * The books on the website. Each book has two JSON files, both written from the books' own content
 * files in books/ (don't edit them by hand):
 *   <slug>.book.json   units, words, meanings, examples, practice — books/export.py
 *   <slug>.audio.json  the recordings behind the QR codes, with each line's timing — books/audio.py
 */
import a0Audio from "./a0.audio.json";
import a0Book from "./a0.book.json";
import b1Audio from "./b1.audio.json";
import b1Book from "./b1.book.json";
import b2Audio from "./b2.audio.json";
import b2Book from "./b2.book.json";
import b3Audio from "./b3.audio.json";
import b3Book from "./b3.book.json";
import b4Audio from "./b4.audio.json";
import b4Book from "./b4.book.json";
import b5Audio from "./b5.audio.json";
import b5Book from "./b5.book.json";
import b6Audio from "./b6.audio.json";
import b6Book from "./b6.book.json";
import b7Audio from "./b7.audio.json";
import b7Book from "./b7.book.json";

export interface BookWord {
  pic: string | null;
  /** A0 colours: a hex colour instead of a picture. */
  color: string | null;
  en: string;
  /** Arabic meaning. */
  ar: string | null;
  ex: string | null;
  num?: number;
  /** A0: the syllables with the stressed one in capitals, e.g. "YEL·low". */
  stress?: string;
}

export interface Pair {
  en: string;
  ar: string | null;
}

export interface BookUnit {
  /** In the URL: "1" … "12", or for A0 "abc", "numbers", "t1" … "t18", "first". */
  id: string;
  n?: number;
  title: string;
  titleAr: string;
  icon: string;
  /** Recording ids (the QR codes on this unit's pages). */
  tracks: string[];
  goals?: Pair[];
  words: BookWord[];
  letters?: { letter: string; sounds: string; ar: string | null }[];
  partners?: Pair[];
  grammar?: { title: string; ar: string | null; en?: string | null; rows: string[][]; practice: { q: string; a: string }[] };
  say?: Pair[];
  dialog?: (Pair & { speaker: string })[];
  speaking?: { part1: string[]; part2: { topic: string; points: string[] }; part3: string[] };
}

export interface BookContent {
  book: {
    slug: string;
    n: number;
    level: string;
    stage: string | null;
    title: string;
    titleAr: string;
    promise: string | null;
    promiseAr: string | null;
  };
  units: BookUnit[];
}

export interface BookLine {
  speaker: string | null;
  text: string;
  repeat: number;
  /** Seconds into the track where the line (its first time) starts and ends; missing if unknown. */
  start?: number;
  end?: number;
}

export interface BookTrack {
  id: string;
  title: string;
  titleAr: string;
  src: string;
  duration: number | null;
  sections: { heading: string; lines: BookLine[] }[];
}

export interface BookAudio {
  book: { slug: string; level: string; title: string; titleAr: string; n: number | null };
  tracks: BookTrack[];
}

/** In reading order: A0, then Books 1–7. */
export const BOOK_SLUGS = ["a0", "b1", "b2", "b3", "b4", "b5", "b6", "b7"] as const;
export type BookSlug = (typeof BOOK_SLUGS)[number];

/**
 * Books whose companion pages are open: their British recordings and line timings are in.
 * Add a book here once `audio.py` has recorded it (tests/books-audio.test.ts checks these).
 * The others show as "coming soon": no pages, and no activation codes can be made for them.
 */
export const LIVE_BOOKS: readonly BookSlug[] = ["a0", "b1", "b2", "b3", "b4", "b5", "b6", "b7"];

export const BOOK_CONTENT: Record<BookSlug, BookContent> = {
  a0: a0Book as BookContent,
  b1: b1Book as BookContent,
  b2: b2Book as BookContent,
  b3: b3Book as BookContent,
  b4: b4Book as BookContent,
  b5: b5Book as BookContent,
  b6: b6Book as BookContent,
  b7: b7Book as BookContent,
};

export const BOOK_AUDIO: Record<BookSlug, BookAudio> = {
  a0: a0Audio as BookAudio,
  b1: b1Audio as BookAudio,
  b2: b2Audio as BookAudio,
  b3: b3Audio as BookAudio,
  b4: b4Audio as BookAudio,
  b5: b5Audio as BookAudio,
  b6: b6Audio as BookAudio,
  b7: b7Audio as BookAudio,
};
