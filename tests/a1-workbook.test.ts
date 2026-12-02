import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { A1_SAMPLE_PDF, A1_UNITS } from "@/content/a1";

/** The A1 workbook pages (app/a1) read JSON written from content/a1/*.yaml by scripts/a1/. */
describe("A1 workbook", () => {
  it("has a recording on disk for every track, with a unique id and a duration", () => {
    for (const { unit, tracks } of Object.values(A1_UNITS)) {
      const ids = tracks.map((t) => t.id);
      expect(new Set(ids).size, unit.slug).toBe(ids.length);
      for (const t of tracks) {
        expect(existsSync(`public${t.src}`), t.src).toBe(true);
        expect(t.duration, t.id).toBeGreaterThan(0);
        expect(t.lines.length, t.id).toBeGreaterThan(0);
        // The QR codes open /a1/<slug>#<id>: the id must work as a URL fragment as it is.
        expect(t.id).toMatch(/^\d+\.\d+$/);
      }
    }
  });

  it("covers tracks 1.1 to 1.6 in Unit 1", () => {
    expect(A1_UNITS.u1.tracks.map((t) => t.id)).toEqual(["1.1", "1.2", "1.3", "1.4", "1.5", "1.6"]);
  });

  it("links the landing page only to a PDF that exists", () => {
    if (A1_SAMPLE_PDF) expect(existsSync(`public${A1_SAMPLE_PDF}`)).toBe(true);
  });
});
