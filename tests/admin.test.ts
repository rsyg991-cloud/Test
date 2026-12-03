import { describe, expect, it } from "vitest";
import { fillMessage, inAudience, matchesSearch, messageKey, toCsv, waLink, type Subscriber } from "@/lib/admin-shared";

const sara: Subscriber = { id: "1", name: "Sara Al-Harbi", phone: "+966575316741", email: null, books: ["b1", "b2"], joined: "2026-12-01T10:00:00.000Z", lastActive: "2026-12-03" };
const omar: Subscriber = { id: "2", name: "عمر", phone: null, email: "omar@example.com", books: [], joined: "2026-12-02T10:00:00.000Z", lastActive: null };

describe("owner dashboard helpers", () => {
  it("picks the audience", () => {
    expect(inAudience(sara, "all")).toBe(true);
    expect(inAudience(sara, "none")).toBe(false);
    expect(inAudience(omar, "none")).toBe(true);
    expect(inAudience(sara, "has:b2")).toBe(true);
    expect(inAudience(sara, "has:b3")).toBe(false);
    expect(inAudience(sara, "lacks:b3")).toBe(true);
    expect(inAudience(sara, "lacks:b1")).toBe(false);
  });

  it("finds people by name, local or international number, or email", () => {
    expect(matchesSearch(sara, "sara")).toBe(true);
    expect(matchesSearch(sara, "0575")).toBe(true);
    expect(matchesSearch(sara, "+966 57")).toBe(true);
    expect(matchesSearch(omar, "عمر")).toBe(true);
    expect(matchesSearch(omar, "example")).toBe(true);
    expect(matchesSearch(sara, "noura")).toBe(false);
    expect(matchesSearch(sara, "")).toBe(true);
  });

  it("writes each person's message with their first name", () => {
    expect(fillMessage("هلا {name} 🌿\nكيفك يا {name}؟", sara)).toBe("هلا Sara 🌿\nكيفك يا Sara؟");
    expect(fillMessage("Hi {name}", { name: "  " })).toBe("Hi");
  });

  it("opens WhatsApp on the person's number with the message", () => {
    const link = waLink(sara, "هلا {name}")!;
    expect(link.startsWith("https://wa.me/966575316741?text=")).toBe(true);
    expect(decodeURIComponent(link.split("text=")[1])).toBe("هلا Sara");
    expect(waLink(omar, "hi")).toBeNull();
  });

  it("keeps sent ticks per message", () => {
    expect(messageKey("a")).toBe(messageKey("a"));
    expect(messageKey("a")).not.toBe(messageKey("b"));
  });

  it("exports a spreadsheet Excel reads in Arabic", () => {
    const csv = toCsv([sara, { ...omar, name: 'Omar, "the first"' }]);
    expect(csv.startsWith("﻿name,phone,email,books,joined,last active\n")).toBe(true);
    expect(csv).toContain("Sara Al-Harbi,+966575316741,,b1 b2,2026-12-01,2026-12-03");
    expect(csv).toContain('"Omar, ""the first""",,omar@example.com,,2026-12-02,');
  });
});
