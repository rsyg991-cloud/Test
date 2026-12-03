import { describe, expect, it } from "vitest";
import { buyLink, orderPrice } from "@/lib/buy";

describe("ordering on WhatsApp", () => {
  it("prices every three books together, the rest one by one", () => {
    expect([1, 2, 3, 4, 6, 7, 8].map(orderPrice)).toEqual([24, 48, 49, 73, 98, 122, 146]);
    expect(orderPrice(0)).toBe(0);
  });

  it("opens a chat with the seller and the order written out", () => {
    const url = new URL(buyLink("أبغى:\n- كتاب 3"));
    expect(url.origin + url.pathname).toBe("https://wa.me/966575316741");
    expect(url.searchParams.get("text")).toBe("أبغى:\n- كتاب 3");
  });
});
