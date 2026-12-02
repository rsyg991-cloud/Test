/**
 * The A1 workbook on the website. The source is content/a1/u*.yaml; these JSON files are written
 * from it by scripts/a1/audio.py (u1.audio.json: the recordings) and scripts/a1/build.py --publish
 * (book.json: where the printed PDF is). Don't edit the JSON by hand.
 */
import book from "./book.json";
import u1 from "./u1.audio.json";

export interface A1Track {
  id: string;
  title: string;
  titleAr: string;
  src: string;
  duration: number | null;
  usedIn: { session: number; id: string | null; label: string; labelAr: string }[];
  repeat: number;
  lines: { speaker: string | null; text: string }[];
}

export interface A1Unit {
  unit: {
    number: number;
    slug: string;
    title: string;
    titleAr: string;
    theme: string;
    goals: { en: string; ar: string }[];
    sessions: { n: number; title: string; titleAr: string; minutes: number }[];
  };
  tracks: A1Track[];
}

export const A1_UNITS: Record<string, A1Unit> = { [u1.unit.slug]: u1 };

/** The free unit's PDF under public/, once build.py --publish has printed it with the real site address. */
export const A1_SAMPLE_PDF: string | null = book.pdf;
