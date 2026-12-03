import { describe, expect, it } from "vitest";
import { pdfPath } from "@/lib/book-pdf-path";
import { bookLineAr, nextBook, orderCodePrefix, orderMessages, topUp, waTo, waUrl, type OrderBook } from "@/lib/order-messages";

const ALL: OrderBook[] = [
  { slug: "a0", n: 0, level: "A0", titleAr: "أول كلماتك" },
  ...[1, 2, 3, 4, 5, 6, 7].map((n) => ({ slug: `b${n}`, n, level: `L${n}`, titleAr: `عنوان ${n}` })),
];
const pick = (...slugs: string[]) => ALL.filter((b) => slugs.includes(b.slug));
const SITE = "https://balbalbook.vercel.app";
const base = { name: "", all: ALL, payment: "", code: "", site: SITE };
const byId = (list: ReturnType<typeof orderMessages>) => Object.fromEntries(list.map((m) => [m.id, m]));

describe("order messages", () => {
  it("name the books in Arabic", () => {
    expect(bookLineAr(ALL[4])).toBe("كتاب 4 (L4\u200E) · عنوان 4");
    expect(bookLineAr(ALL[0])).toBe("كتاب المستوى الصفري (A0) · أول كلماتك");
  });

  it("give one book its own code and several books one BB code", () => {
    expect(orderCodePrefix(["b4"])).toBe("B4");
    expect(orderCodePrefix(["b1", "b2"])).toBe("BB");
  });

  it("quote the order with its price, saving and payment details", () => {
    const m = byId(orderMessages({ ...base, name: "سعد العتيبي", picked: pick("b1", "b2", "b3"), payment: "الراجحي\nSA00 0000" }));
    expect(m.quote.text).toContain("هلا سعد");
    expect(m.quote.text).toContain("- كتاب 2 (L2\u200E) · عنوان 2");
    expect(m.quote.text).toContain("المجموع: 49 ريال (وفّرت 23 ريال)");
    expect(m.quote.text).toContain("الراجحي\nSA00 0000");
    expect(m.quote.missing).toBeUndefined();
    expect(m.upsell).toBeUndefined(); // three already
  });

  it("hold back what can't be sent yet", () => {
    const none = byId(orderMessages({ ...base, picked: [] }));
    expect(none.quote.missing).toBe("books");
    expect(none.delivery.missing).toBe("books");
    expect(none.welcome.missing).toBeUndefined();
    expect(none.welcome.text).toContain("هلا والله");
    expect(none.next).toBeUndefined();
    const paid = byId(orderMessages({ ...base, picked: pick("b4") }));
    expect(paid.delivery.missing).toBe("code");
    const done = byId(orderMessages({ ...base, picked: pick("b4"), code: "B4-ABCD-EFGH" }));
    expect(done.delivery.missing).toBeUndefined();
    expect(done.delivery.text).toContain("كود التفعيل: B4-ABCD-EFGH");
    expect(done.delivery.text).toContain(`${SITE}/activate`);
    expect(done.delivery.text).not.toContain("\n\n\n");
  });

  it("suggest the next book and a cheap third", () => {
    expect(nextBook(ALL, pick("b4"))?.slug).toBe("b5");
    expect(nextBook(ALL, pick("b7"))).toBeNull();
    expect(topUp(2, 8)).toEqual({ add: 1, total: 49, extra: 1 });
    expect(topUp(1, 8)).toEqual({ add: 2, total: 49, extra: 25 });
    expect(topUp(3, 8)).toBeNull();
    expect(topUp(7, 8)).toBeNull(); // only one book left to add
    const m = byId(orderMessages({ ...base, picked: pick("b1", "b2") }));
    expect(m.upsell.text).toContain("49 ريال، يعني 1 ريال زيادة");
    expect(m.next.text).toContain("كتاب 3 (L3\u200E)");
  });

  it("send to the number the owner typed", () => {
    expect(waTo("0575316741")).toBe("966575316741");
    expect(waTo("575316741")).toBe("966575316741");
    expect(waTo("+966 57 531 6741")).toBe("966575316741");
    expect(waTo("00971501234567")).toBe("971501234567");
    expect(waTo("")).toBeNull();
    expect(waUrl("هلا", null)).toBe("https://wa.me/?text=%D9%87%D9%84%D8%A7");
    expect(waUrl("هلا", "966575316741").startsWith("https://wa.me/966575316741?text=")).toBe(true);
  });

  it("give download links instead of attachments once every book's PDF is on the site", () => {
    const one = byId(orderMessages({ ...base, picked: pick("b4"), code: "B4-ABCD-EFGH", pdfs: ["b4"] }));
    expect(one.delivery.text).not.toContain("مرفق");
    expect(one.delivery.text).toContain(`${SITE}/download/b4`);
    const two = byId(orderMessages({ ...base, picked: pick("b1", "b2"), code: "BB-ABCD-EFGH", pdfs: ["b1", "b2"] }));
    expect(two.delivery.text).toContain(`- كتاب 2: ${SITE}/download/b2`);
    const partly = byId(orderMessages({ ...base, picked: pick("b1", "b2"), code: "BB-ABCD-EFGH", pdfs: ["b1"] }));
    expect(partly.delivery.text).toContain("مرفق لك الكتب (PDF)");
    expect(partly.delivery.text).not.toContain("/download/");
  });

  it("keep each book's PDF under its own name", () => {
    expect(pdfPath("a0")).toBe("books/Balbal-A0.pdf");
    expect(pdfPath("b4")).toBe("books/Balbal-Book-4.pdf");
  });
});
