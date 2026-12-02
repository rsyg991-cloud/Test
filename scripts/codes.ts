/**
 * Makes activation codes for a book and saves them in the database.
 *
 *   npx tsx scripts/codes.ts b3 500 --batch salla-2026-12
 *
 * Writes codes/<book>-<batch>.csv (one code per line, with a header) for the shop that sells the
 * book. The codes/ folder is git-ignored: codes are like gift cards, so never commit or share
 * them anywhere but the shop. Needs DATABASE_URL (the production database to sell real codes).
 */
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import { PrismaClient } from "@prisma/client";
import { BOOK_SLUGS, type BookSlug } from "../content/books";

// lib/access.ts is server-only (it imports "server-only"), so the generator is repeated here.
import { randomInt } from "node:crypto";
const ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ";
const generateCode = (slug: BookSlug) => {
  const r = Array.from({ length: 8 }, () => ALPHABET[randomInt(ALPHABET.length)]).join("");
  return `${slug.toUpperCase()}-${r.slice(0, 4)}-${r.slice(4)}`;
};

async function main() {
  const [book, countArg, ...rest] = process.argv.slice(2);
  const batchAt = rest.indexOf("--batch");
  const batch = batchAt >= 0 ? rest[batchAt + 1] : new Date().toISOString().slice(0, 10);
  const count = Number(countArg);
  if (!(BOOK_SLUGS as readonly string[]).includes(book) || !Number.isInteger(count) || count < 1 || count > 10000) {
    console.error(`Usage: npx tsx scripts/codes.ts <${BOOK_SLUGS.join("|")}> <count 1–10000> [--batch name]`);
    process.exit(1);
  }
  if (!batch || !/^[\w.-]+$/.test(batch)) {
    console.error("The batch name may use letters, digits, dot, dash and underscore.");
    process.exit(1);
  }
  const file = `codes/${book}-${batch}.csv`;
  if (existsSync(file)) {
    console.error(`${file} already exists: choose another --batch name.`);
    process.exit(1);
  }
  const prisma = new PrismaClient();
  const codes = new Set<string>();
  // New codes only: one that happens to exist already is replaced before anything is saved.
  while (codes.size < count) {
    while (codes.size < count) codes.add(generateCode(book as BookSlug));
    const taken = await prisma.activationCode.findMany({ where: { code: { in: [...codes] } }, select: { code: true } });
    for (const t of taken) codes.delete(t.code);
  }
  await prisma.activationCode.createMany({ data: [...codes].map((code) => ({ code, books: [book], batch })) });
  await prisma.$disconnect();
  mkdirSync("codes", { recursive: true });
  writeFileSync(file, "code\n" + [...codes].join("\n") + "\n");
  console.log(`${codes.size} codes for ${book} saved to the database and to ${file}`);
}

main().catch((e) => {
  console.error(e instanceof Error ? e.message : e);
  process.exit(1);
});
