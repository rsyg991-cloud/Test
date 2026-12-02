import type { Metadata } from "next";
import { Review, type ReviewCardData } from "@/components/books/Cards";
import { PageHeader } from "@/components/ui";
import { BOOK_CONTENT } from "@/content/books";
import { ownedBooks } from "@/lib/access";
import { requireUser } from "@/lib/auth";
import { getUnit, isBookSlug, lineKey, unitClips } from "@/lib/books";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("meta.review") };
}

const SESSION = 40;

/**
 * Flashcards from the learner's books. Without parameters: every card that is due today.
 * With ?book=&unit=: that unit's cards, due or not (studying a unit right after reading it).
 */
export default async function ReviewPage({ searchParams }: { searchParams: Promise<{ book?: string; unit?: string }> }) {
  const user = await requireUser("/review");
  const { t, locale } = await getT();
  const { book, unit } = await searchParams;
  const owned = await ownedBooks(user.id);
  const oneUnit = isBookSlug(book) && owned.has(book) && unit ? { book, unit } : null;

  const rows = await prisma.vocabCard.findMany({
    where: oneUnit
      ? { userId: user.id, book: oneUnit.book, unit: oneUnit.unit }
      : { userId: user.id, book: { in: [...owned] }, due: { lte: new Date() } },
    orderBy: { due: "asc" },
    take: SESSION,
  });

  const cards: ReviewCardData[] = rows.flatMap((c) => {
    if (!isBookSlug(c.book) || !c.unit) return [];
    const u = getUnit(c.book, c.unit);
    if (!u) return [];
    const clips = unitClips(c.book, u);
    const info = BOOK_CONTENT[c.book].book;
    const bookLabel = info.n ? t("book.number", { n: info.n, level: info.level }) : t("book.a0");
    return [
      {
        id: c.id,
        word: c.word,
        ar: c.definition,
        example: c.example,
        source: `${bookLabel} · ${locale === "ar" ? u.titleAr : u.title}`,
        clip: clips[lineKey(c.word)],
        exClip: c.example ? clips[lineKey(c.example)] : undefined,
      },
    ];
  });

  const back = oneUnit ? `/books/${oneUnit.book}/${oneUnit.unit}?tab=cards` : "/library";
  return (
    <>
      <PageHeader eyebrow={t("cards.eyebrow")} title={oneUnit ? t("cards.unitReviewTitle") : t("cards.title")} subtitle={t("cards.subtitle")} />
      <Review cards={cards} back={back} />
    </>
  );
}
