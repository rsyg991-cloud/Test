/**
 * Copies the learners of the old copy of the site (balbaleng.vercel.app: its own Vercel project and
 * database) into this site's database. Run by scripts/vercel-build.mjs on every deploy; does nothing
 * unless the old database is connected to this project with the prefix OLD (Vercel → Storage → the
 * old database → Connect Project, prefix "OLD"), which gives variables such as OLD_POSTGRES_URL.
 *
 * Each old learner keeps their account (same mobile number, email and password), the books they had
 * open, their flashcards and their progress. Someone who has an account here already (same mobile
 * number or email) keeps it: only the books and flashcards from the old site are added to it. Old
 * activation codes come across too, so a code sold but not yet used still works here; a code used
 * on the old site counts as used here as well.
 *
 * Rows already here are left as they are, so deploying again is harmless. Disconnect the old
 * database once the deploy log says the copy is done. Prints counts only, never a name or a number.
 * A failure is reported but never stops the deploy.
 */
import { Prisma, PrismaClient } from "@prisma/client";

const isPostgres = (v) => /^postgres(ql)?:\/\//.test((v || "").trim());
const oldName = Object.keys(process.env)
  .filter((k) => k.startsWith("OLD") && isPostgres(process.env[k]))
  .sort((a, b) => Number(/UNPOOLED|NON_POOLING/.test(b)) - Number(/UNPOOLED|NON_POOLING/.test(a)))[0];
if (!oldName) process.exit(0);
if (process.env[oldName].trim() === (process.env.DATABASE_URL || "").trim() || process.env[oldName].trim() === (process.env.DATABASE_URL_UNPOOLED || "").trim()) {
  console.log(`Old site: ${oldName} is this site's own database, nothing to copy.`);
  process.exit(0);
}

const old = new PrismaClient({ datasourceUrl: process.env[oldName].trim() });
const db = new PrismaClient();

// The columns this site knows, per table: anything else in the old rows is left out.
const fields = Object.fromEntries(
  Prisma.dmmf.datamodel.models.map((m) => [m.name, new Set(m.fields.filter((f) => f.kind === "scalar" || f.kind === "enum").map((f) => f.name))]),
);

// Whole tables from the old database (raw, so an older table layout still reads). A table that
// isn't there gives no rows.
async function rows(table) {
  try {
    const list = await old.$queryRawUnsafe(`SELECT * FROM "${table}"`);
    return list.map((r) => Object.fromEntries(Object.entries(r).filter(([k]) => fields[table].has(k))));
  } catch {
    return [];
  }
}

try {
  const report = [];

  // 1. Learners. Old ids are kept, so the rest of their data can follow them.
  const users = await rows("User");
  const here = await db.user.findMany({ select: { id: true, phone: true, email: true } });
  const byId = new Set(here.map((u) => u.id));
  const byPhone = new Map(here.filter((u) => u.phone).map((u) => [u.phone, u.id]));
  const byEmail = new Map(here.filter((u) => u.email).map((u) => [u.email.toLowerCase(), u.id]));
  const idFor = new Map(); // old user id → user id here
  const fresh = [];
  for (const u of users) {
    const match = byId.has(u.id) ? u.id : (u.phone && byPhone.get(u.phone)) || (u.email && byEmail.get(u.email.toLowerCase()));
    if (match) {
      idFor.set(u.id, match);
    } else {
      idFor.set(u.id, u.id);
      fresh.push(u);
    }
  }
  if (fresh.length) await db.user.createMany({ data: fresh, skipDuplicates: true });
  report.push(`${users.length} learners there, ${fresh.length} new here, ${users.length - fresh.length} already here`);

  const mine = (r) => idFor.has(r.userId);
  const moved = (r) => ({ ...r, userId: idFor.get(r.userId) });

  // 2. Activation codes: new ones come across as they are; a code used there but still free here
  //    is given to the same learner.
  const codes = await rows("ActivationCode");
  const known = new Map((await db.activationCode.findMany({ where: { code: { in: codes.map((c) => c.code) } } })).map((c) => [c.code, c]));
  const newCodes = codes.filter((c) => !known.has(c.code)).map((c) => (c.userId ? (mine(c) ? moved(c) : { ...c, userId: null }) : c));
  if (newCodes.length) await db.activationCode.createMany({ data: newCodes, skipDuplicates: true });
  let claimed = 0;
  for (const c of codes) {
    const k = known.get(c.code);
    if (k && !k.userId && c.userId && mine(c)) {
      const r = await db.activationCode.updateMany({ where: { code: c.code, userId: null }, data: { userId: idFor.get(c.userId), redeemedAt: c.redeemedAt ?? new Date() } });
      claimed += r.count;
    }
  }
  report.push(`codes: ${newCodes.length} new, ${claimed} marked used`);

  // 3. Everything that belongs to a learner. Sessions are left behind: they log in again.
  for (const [table, model] of [
    ["BookAccess", db.bookAccess],
    ["VocabCard", db.vocabCard],
    ["ActivityDay", db.activityDay],
    ["LessonProgress", db.lessonProgress],
    ["Attempt", db.attempt],
    ["BandSnapshot", db.bandSnapshot],
  ]) {
    const list = (await rows(table)).filter(mine).map(moved);
    const { count } = list.length ? await model.createMany({ data: list, skipDuplicates: true }) : { count: 0 };
    report.push(`${table} ${count}/${list.length}`);
  }

  // 4. People who asked for the free A1 unit.
  const leads = await rows("A1Lead");
  const { count: leadCount } = leads.length ? await db.a1Lead.createMany({ data: leads, skipDuplicates: true }) : { count: 0 };
  report.push(`A1 requests ${leadCount}/${leads.length}`);

  console.log(`Old site (${oldName}) copied: ${report.join("; ")}.`);
} catch (e) {
  console.error(`✗ Copying the old site failed (the deploy goes on): ${e instanceof Error ? e.message.split("\n").slice(-3).join(" ") : e}`);
} finally {
  await old.$disconnect();
  await db.$disconnect();
}
