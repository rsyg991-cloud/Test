import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { BOOK_AUDIO } from "@/content/books";

/**
 * The books' QR codes open /books/<slug>#<id> (books/templates). These are the ids the templates
 * print, so every code must find a recording on its page.
 */
const LETTER_GROUPS = ["A", "D", "G", "J", "M", "P", "S", "V", "Y"];
const EXPECTED: Record<string, string[]> = {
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
    for (const [slug, ids] of Object.entries(EXPECTED)) expect(BOOK_AUDIO[slug].tracks.map((t) => t.id), slug).toEqual(ids);
  });

  it("has every recording on disk, with a duration and a script", () => {
    for (const { tracks } of Object.values(BOOK_AUDIO))
      for (const t of tracks) {
        expect(existsSync(`public${t.src}`), t.src).toBe(true);
        expect(t.duration, t.id).toBeGreaterThan(0);
        expect(t.sections.flatMap((s) => s.lines).length, t.id).toBeGreaterThan(0);
      }
  });
});
