import { describe, expect, it } from "vitest";
import { FREE_TRACKS, isFreeAudio } from "@/content/free-audio";
import { levelTest, sampleUnit } from "@/lib/learn";

describe("level test", () => {
  const bands = levelTest();
  it("has four words per level, each with four different meanings and the answer among them", () => {
    expect(bands.map((b) => b.level)).toEqual(["A0", "A1", "A2", "B1", "B1+", "B2", "C1"]);
    for (const b of bands) {
      expect(b.words).toHaveLength(4);
      for (const w of b.words) {
        expect(new Set(w.options).size).toBe(4);
        expect(w.options).toContain(w.answer);
      }
    }
    if (process.env.SHOW) for (const b of bands) console.log(b.level, b.words.map((w) => `${w.en}=${w.answer} [${w.options.join(" | ")}]`));
  });
});

describe("free audio", () => {
  it("lets only the listed sample recordings through", () => {
    expect(isFreeAudio("/books/a0/T1.mp3")).toBe(true);
    expect(isFreeAudio("/books/b1/1.2.mp3")).toBe(true);
    expect(isFreeAudio("/books/b1/2.1.mp3")).toBe(false);
    expect(isFreeAudio("/books/b5/1.1.mp3")).toBe(false);
    expect(isFreeAudio("/books/a0/T1.mp3/../T3.mp3")).toBe(false);
  });
  it("gives the sample units' words their audio", () => {
    for (const [slug, id] of [["a0", "t1"], ["b1", "1"], ["b2", "4"]] as const) {
      const { rows } = sampleUnit(slug, id);
      expect(rows.filter((r) => r.clip).length).toBeGreaterThan(rows.length * 0.8);
    }
    expect(Object.keys(FREE_TRACKS)).toEqual(["a0", "b1", "b2"]);
  });
});
