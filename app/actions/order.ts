"use server";

import { Prisma } from "@prisma/client";
import { revalidateTag } from "next/cache";
import { randomInt } from "node:crypto";
import { LIVE_BOOKS } from "@/content/books";
import { isAdmin } from "@/lib/admin";
import { prisma } from "@/lib/db";
import { orderCodePrefix } from "@/lib/order-messages";

const ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"; // as lib/access.ts: no 0/O, 1/I/L
const PAYMENT_KEY = "payment"; // app/admin/order/page.tsx reads the same row

/**
 * A new activation code for one order: one book gets its own code (B4-…), several share one
 * (BB-…). Made from the owner's order page after the payment arrived; the batch says the month.
 */
export async function createOrderCode(books: string[]): Promise<{ code?: string; error?: "auth" | "books" }> {
  if (!(await isAdmin())) return { error: "auth" };
  const slugs = LIVE_BOOKS.filter((s) => books.includes(s));
  if (!slugs.length || slugs.length !== new Set(books).size) return { error: "books" };
  const batch = `admin-${new Date().toISOString().slice(0, 7)}`;
  for (let tries = 0; ; tries++) {
    const r = Array.from({ length: 8 }, () => ALPHABET[randomInt(ALPHABET.length)]).join("");
    const code = `${orderCodePrefix(slugs)}-${r.slice(0, 4)}-${r.slice(4)}`;
    try {
      await prisma.activationCode.create({ data: { code, books: [...slugs], batch } });
      return { code };
    } catch (e) {
      // The same code twice is next to impossible; try another.
      if (tries < 4 && e instanceof Prisma.PrismaClientKnownRequestError && e.code === "P2002") continue;
      throw e;
    }
  }
}

/** How customers pay (bank, IBAN, STC Pay…): kept in the database, never in the code. */
export async function savePaymentInfo(value: string): Promise<{ ok: boolean }> {
  if (!(await isAdmin())) return { ok: false };
  const text = value.trim().slice(0, 1000);
  await prisma.setting.upsert({ where: { key: PAYMENT_KEY }, create: { key: PAYMENT_KEY, value: text }, update: { value: text } });
  return { ok: true };
}

/** After an upload: the book pages and this page see the new file at once. */
export async function pdfUploaded(): Promise<void> {
  if (await isAdmin()) revalidateTag("book-pdfs");
}
