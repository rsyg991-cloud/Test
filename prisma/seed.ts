/**
 * Local development: a demo learner who owns three books (A0, Book 1 and Book 3), with a few
 * flashcards, and one unused activation code for every book (printed at the end) to try /activate.
 *   mobile: 0500000000 (or email demo@balbal.app)   password: demo12345
 * Never run this against the production database.
 */
import { PrismaClient } from "@prisma/client";
import bcrypt from "bcryptjs";
import { randomInt } from "node:crypto";
import { BOOK_CONTENT, LIVE_BOOKS } from "../content/books";

const prisma = new PrismaClient();
const ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ";
const code = (slug: string) => {
  const r = Array.from({ length: 8 }, () => ALPHABET[randomInt(ALPHABET.length)]).join("");
  return `${slug.toUpperCase()}-${r.slice(0, 4)}-${r.slice(4)}`;
};

async function main() {
  const email = "demo@balbal.app";
  const phone = "+966500000000";
  await prisma.user.deleteMany({ where: { OR: [{ email }, { phone }] } });
  const user = await prisma.user.create({
    data: { email, phone, name: "Sara", passwordHash: await bcrypt.hash("demo12345", 10), locale: "ar" },
  });
  for (const book of ["a0", "b1", "b3"]) await prisma.bookAccess.create({ data: { userId: user.id, book } });

  // Book 1, Unit 1 in the flashcards, half of them due today.
  const unit = BOOK_CONTENT.b1.units[0];
  const today = new Date();
  await prisma.vocabCard.createMany({
    data: unit.words.map((w, i) => ({
      userId: user.id,
      word: w.en,
      definition: w.ar ?? "",
      example: w.ex ?? "",
      book: "b1",
      unit: unit.id,
      due: i % 2 ? new Date(today.getTime() + 3 * 86_400_000) : today,
    })),
  });

  const codes = LIVE_BOOKS.map((s) => ({ code: code(s), books: [s], batch: "seed" }));
  await prisma.activationCode.createMany({ data: codes });
  console.log("Demo learner: 0500000000 / demo12345 (owns A0, Book 1, Book 3)");
  console.log("Unused codes for trying /activate:");
  for (const c of codes) console.log(`  ${c.books[0]}  ${c.code}`);
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(() => prisma.$disconnect());
