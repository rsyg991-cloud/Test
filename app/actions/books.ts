"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { hasBook, redeemCode } from "@/lib/access";
import { getCurrentUser } from "@/lib/auth";
import { getUnit, isBookSlug } from "@/lib/books";
import { addDays, startOfUTCDay } from "@/lib/dates";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";
import { review } from "@/lib/srs";

export interface RedeemState {
  error?: string;
}

/** The activation form: the code that came with the book opens it for this account. */
export async function activate(_: RedeemState, form: FormData): Promise<RedeemState> {
  const { t } = await getT();
  const user = await getCurrentUser();
  if (!user) redirect("/login?next=/activate");
  const result = await redeemCode(user.id, String(form.get("code") ?? ""));
  if (!result.ok) return { error: t(result.reason === "used" ? "activate.used" : "activate.invalid") };
  revalidatePath("/library");
  const first = result.books[0];
  redirect(first ? `/books/${first}?activated=1` : "/library");
}

/** Put every word of a unit in the learner's flashcards (words already there are kept as they are). */
export async function addUnitCards(book: string, unitId: string) {
  const user = await getCurrentUser();
  if (!user || !isBookSlug(book) || !(await hasBook(user.id, book))) return { ok: false as const };
  const unit = getUnit(book, unitId);
  if (!unit) return { ok: false as const };
  const made = await prisma.vocabCard.createMany({
    data: unit.words.map((w) => ({
      userId: user.id,
      word: w.en,
      definition: w.ar ?? "",
      example: w.ex ?? "",
      book,
      unit: unit.id,
    })),
    skipDuplicates: true,
  });
  revalidatePath(`/books/${book}/${unit.id}`);
  revalidatePath("/review");
  return { ok: true as const, added: made.count };
}

/** One flashcard answer: 0 forgot, 3 hard, 4 good, 5 easy (lib/srs.ts). */
export async function reviewCard(cardId: string, grade: 0 | 3 | 4 | 5) {
  const user = await getCurrentUser();
  if (!user) return { ok: false as const };
  const card = await prisma.vocabCard.findUnique({ where: { id: cardId } });
  if (!card || card.userId !== user.id) return { ok: false as const };
  const next = review(card, grade);
  await prisma.vocabCard.update({
    where: { id: cardId },
    data: { ...next, due: addDays(startOfUTCDay(new Date()), next.interval) },
  });
  return { ok: true as const, interval: next.interval };
}
