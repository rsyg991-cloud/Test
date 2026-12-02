import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { BOOK_AUDIO, BOOK_CONTENT, BOOK_SLUGS, type BookSlug } from "@/content/books";
import { lineKey, unitClips } from "@/lib/books";

/**
 * The books' QR codes open /books/<slug>#<id> (books/templates). These are the ids the templates
 * print, so every code must find a recording on its page.
 */
const LETTER_GROUPS = ["A", "D", "G", "J", "M", "P", "S", "V", "Y"];
const EXPECTED: Record<BookSlug, string[]> = {
  a0: ["0.1", ...LETTER_GROUPS.map((l) => `L${l}`), "N", ...Array.from({ length: 18 }, (_, i) => `T${i + 1}`), "S"],
  b1: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4].map((k) => `${u + 1}.${k}`)).flat(),
  b2: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4].map((k) => `${u + 1}.${k}`)).flat(),
  // From Book 3 on, each unit also has an IELTS speaking page (<unit>.5).
  b3: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4, 5].map((k) => `${u + 1}.${k}`)).flat(),
  b4: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4, 5].map((k) => `${u + 1}.${k}`)).flat(),
  b5: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4, 5].map((k) => `${u + 1}.${k}`)).flat(),
  b6: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4, 5].map((k) => `${u + 1}.${k}`)).flat(),
  b7: Array.from({ length: 12 }, (_, u) => [1, 2, 3, 4, 5].map((k) => `${u + 1}.${k}`)).flat(),
};

describe("book audio", () => {
  it("has a track for every QR code the books print", () => {
    for (const slug of BOOK_SLUGS) expect(BOOK_AUDIO[slug].tracks.map((t) => t.id), slug).toEqual(EXPECTED[slug]);
  });

  it("has every recording on disk, with a duration and a script", () => {
    for (const { tracks } of Object.values(BOOK_AUDIO))
      for (const t of tracks) {
        expect(existsSync(`public${t.src}`), t.src).toBe(true);
        expect(t.duration, t.id).toBeGreaterThan(0);
        expect(t.sections.flatMap((s) => s.lines).length, t.id).toBeGreaterThan(0);
      }
  });

  it("knows where every line starts and ends, so the site can play one word on its own", () => {
    for (const slug of BOOK_SLUGS)
      for (const t of BOOK_AUDIO[slug].tracks)
        for (const l of t.sections.flatMap((s) => s.lines)) {
          expect(l.start, `${slug} ${t.id} ${l.text}`).toBeTypeOf("number");
          expect(l.end! > l.start!, `${slug} ${t.id} ${l.text}`).toBe(true);
          if (t.duration) expect(l.end!, `${slug} ${t.id} ${l.text}`).toBeLessThanOrEqual(t.duration + 0.5);
        }
  });
});

describe("book content on the site", () => {
  it("lists, for each unit, recordings that exist", () => {
    for (const slug of BOOK_SLUGS) {
      const ids = new Set(BOOK_AUDIO[slug].tracks.map((t) => t.id));
      const listed = BOOK_CONTENT[slug].units.flatMap((u) => u.tracks);
      expect(listed.filter((id) => !ids.has(id)), slug).toEqual([]);
      // every recording belongs to exactly one unit
      expect([...listed].sort(), slug).toEqual([...ids].sort());
    }
  });

  it("has a recording of every word in the units (tap a word, hear it)", () => {
    for (const slug of BOOK_SLUGS) {
      if (!BOOK_AUDIO[slug].tracks.every((t) => t.sections.every((s) => s.lines.every((l) => l.start != null)))) continue; // not timed yet
      for (const u of BOOK_CONTENT[slug].units) {
        const clips = unitClips(slug, u);
        const missing = u.words.filter((w) => !clips[lineKey(w.en)]).map((w) => w.en);
        expect(missing, `${slug} unit ${u.id}`).toEqual([]);
      }
    }
  });
});
