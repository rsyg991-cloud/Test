/**
 * Adds activation codes from the BALBAL_IMPORT_CODES variable to the database. Run by
 * scripts/vercel-build.mjs on every deploy; does nothing when the variable is empty.
 *
 * For codes made outside the site (e.g. a batch generated for WhatsApp sales) when nobody can open
 * the database directly. Put them in a *sensitive* Vercel variable, one code per line:
 *
 *   BB-7KQ4-M9XP b1,b2,b3 whatsapp-2026-12
 *   A0-5EP7-42SF a0 whatsapp-2026-12
 *
 * then redeploy. Codes already in the database are left as they are (a redeemed code stays
 * redeemed), so deploying again is harmless. Empty the variable once the codes are in. The codes
 * never go in this repository, and this script prints counts only, never a code.
 */
import { PrismaClient } from "@prisma/client";

const BOOKS = new Set(["a0", "b1", "b2", "b3", "b4", "b5", "b6", "b7"]);
const CODE = /^[A-Z0-9]{2}-[A-Z0-9]{4}-[A-Z0-9]{4}$/;
const BATCH = /^[\w.-]{1,64}$/;

const raw = (process.env.BALBAL_IMPORT_CODES || "").trim();
if (!raw) process.exit(0);

const rows = [];
const bad = [];
raw.split(/\r?\n/).forEach((line, i) => {
  const t = line.trim();
  if (!t || t.startsWith("#")) return;
  const [code, books, batch] = t.split(/\s+/);
  const list = (books || "").split(",").filter(Boolean);
  if (!CODE.test(code || "") || !list.length || !list.every((b) => BOOKS.has(b)) || (batch && !BATCH.test(batch))) {
    bad.push(i + 1);
    return;
  }
  rows.push({ code, books: list, batch: batch || null });
});

if (bad.length) {
  console.error(`✗ BALBAL_IMPORT_CODES: lines ${bad.join(", ")} are not "CODE book,book batch". Nothing was imported.`);
  process.exit(1);
}

const prisma = new PrismaClient();
try {
  const { count } = await prisma.activationCode.createMany({ data: rows, skipDuplicates: true });
  console.log(`Activation codes: ${rows.length} in BALBAL_IMPORT_CODES, ${count} new, ${rows.length - count} already there.`);
} finally {
  await prisma.$disconnect();
}
