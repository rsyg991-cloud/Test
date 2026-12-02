import "server-only";
import { randomInt } from "node:crypto";
import { prisma } from "@/lib/db";
import { isBookSlug } from "@/lib/books";
import type { BookSlug } from "@/content/books";

/**
 * Activation codes: buying a book gives a code such as "B3-7KQ4-M9XP" that opens the book's pages
 * on the site for one account. 8 random characters from a 31-letter alphabet with no look-alikes
 * (0/O, 1/I/L) give about 850 billion codes per book, so guessing one is not practical.
 */
const ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ";

/** "a0" → "A0", "b3" → "B3": the code's first part names its book. */
export const codePrefix = (slug: BookSlug) => slug.toUpperCase();

export function generateCode(slug: BookSlug): string {
  const r = Array.from({ length: 8 }, () => ALPHABET[randomInt(ALPHABET.length)]).join("");
  return `${codePrefix(slug)}-${r.slice(0, 4)}-${r.slice(4)}`;
}

/** What a learner types → the stored form: upper case, with the dashes in place (spaces and dashes are optional). */
export function normalizeCode(input: string): string | null {
  const raw = input.toUpperCase().replace(/[^A-Z0-9]/g, "");
  if (raw.length !== 10) return null;
  return `${raw.slice(0, 2)}-${raw.slice(2, 6)}-${raw.slice(6)}`;
}

export async function ownedBooks(userId: string): Promise<Set<BookSlug>> {
  const rows = await prisma.bookAccess.findMany({ where: { userId }, select: { book: true } });
  return new Set(rows.map((r) => r.book).filter(isBookSlug));
}

export async function hasBook(userId: string, slug: BookSlug) {
  return !!(await prisma.bookAccess.findUnique({ where: { userId_book: { userId, book: slug } } }));
}

export type RedeemResult =
  | { ok: true; books: BookSlug[]; already: boolean }
  | { ok: false; reason: "invalid" | "used" };

/** Redeem a code for this learner. A code works once; redeeming your own code again is harmless. */
export async function redeemCode(userId: string, input: string): Promise<RedeemResult> {
  const code = normalizeCode(input);
  if (!code) return { ok: false, reason: "invalid" };
  const row = await prisma.activationCode.findUnique({ where: { code } });
  if (!row) return { ok: false, reason: "invalid" };
  const books = row.books.filter(isBookSlug);
  if (row.userId && row.userId !== userId) return { ok: false, reason: "used" };
  const already = row.userId === userId;
  if (!already) {
    // Only one account can take the code, even if two redeem it at the same moment.
    const taken = await prisma.activationCode.updateMany({ where: { code, userId: null }, data: { userId, redeemedAt: new Date() } });
    if (taken.count === 0) return { ok: false, reason: "used" };
  }
  for (const book of books) {
    await prisma.bookAccess.upsert({
      where: { userId_book: { userId, book } },
      create: { userId, book, code },
      update: {},
    });
  }
  return { ok: true, books, already };
}
