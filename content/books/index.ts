/**
 * The books' audio on the website (app/books/[book]). Written by books/audio.py from the books'
 * content files; don't edit the JSON by hand.
 */
import a0 from "./a0.audio.json";
import b1 from "./b1.audio.json";
import b2 from "./b2.audio.json";
import b3 from "./b3.audio.json";
import b4 from "./b4.audio.json";
import b5 from "./b5.audio.json";
import b6 from "./b6.audio.json";
import b7 from "./b7.audio.json";

export interface BookTrack {
  id: string;
  title: string;
  titleAr: string;
  src: string;
  duration: number | null;
  sections: { heading: string; lines: { speaker: string | null; text: string; repeat: number }[] }[];
}

export interface BookAudio {
  book: { slug: string; level: string; title: string; titleAr: string; n: number | null };
  tracks: BookTrack[];
}

export const BOOK_AUDIO: Record<string, BookAudio> = { a0, b1, b2, b3, b4, b5, b6, b7 };
