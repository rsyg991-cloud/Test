import type { Metadata } from "next";
import Link from "next/link";
import { BookCard } from "@/components/books/BookCard";
import { Icon } from "@/components/icons";
import { PageHeader } from "@/components/ui";
import { BOOK_CONTENT, LIVE_BOOKS, type BookSlug } from "@/content/books";
import { buyLink } from "@/lib/buy";
import { ownedBooks } from "@/lib/access";
import { requireUser } from "@/lib/auth";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("meta.library") };
}

export default async function LibraryPage() {
  const user = await requireUser("/library");
  const { t, locale } = await getT();
  const owned = await ownedBooks(user.id);
  const cards = await prisma.vocabCard.groupBy({ by: ["book"], where: { userId: user.id, book: { not: null } }, _count: true });
  const inCards = new Map(cards.map((c) => [c.book, c._count]));
  const mine = LIVE_BOOKS.filter((s) => owned.has(s));
  const others = LIVE_BOOKS.filter((s) => !owned.has(s));

  const card = (slug: BookSlug) => {
    const c = BOOK_CONTENT[slug];
    const words = c.units.reduce((n, u) => n + u.words.length, 0);
    const n = inCards.get(slug) ?? 0;
    return (
      <BookCard
        key={slug}
        book={c.book}
        label={c.book.n ? t("book.number", { n: c.book.n, level: c.book.level }) : t("book.a0")}
        title={locale === "ar" ? c.book.titleAr : c.book.title}
        subtitle={locale === "ar" ? c.book.title : c.book.titleAr}
        owned={owned.has(slug)}
        progress={n / words}
        progressLabel={t("library.inCards", { n, total: words })}
        lockedLabel={t("library.locked")}
      />
    );
  };

  return (
    <>
      <PageHeader eyebrow={t("library.eyebrow")} title={t("library.title")} subtitle={mine.length ? t("library.subtitle") : undefined} />
      {mine.length === 0 && (
        <div className="card mb-10 p-6 sm:p-8">
          <h2 className="font-display text-2xl">{t("library.emptyTitle")}</h2>
          <p className="mt-2 max-w-xl" style={{ color: "var(--muted)" }}>
            {t("library.emptyBody")}
          </p>
          <div className="mt-5 flex flex-wrap gap-3">
            <Link href="/activate" className="btn btn-primary">
              {t("library.activate")} <Icon name="arrow" size={18} />
            </Link>
            <a href={buyLink(t("buy.message"))} target="_blank" rel="noopener noreferrer" className="btn btn-ghost">
              <Icon name="chat" size={18} /> {t("activate.buy")}
            </a>
          </div>
        </div>
      )}
      {mine.length > 0 && <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{mine.map(card)}</div>}
      {others.length > 0 && (
        <section className="mt-12">
          <h2 className="mb-1 font-display text-2xl">{t("library.othersTitle")}</h2>
          <p className="mb-4 text-sm" style={{ color: "var(--muted)" }}>
            {t("library.othersBody")}{" "}
            <a href={buyLink(t("buy.message"))} target="_blank" rel="noopener noreferrer" className="font-bold" style={{ color: "var(--brand)" }}>
              {t("activate.buy")}
            </a>
          </p>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{others.map(card)}</div>
        </section>
      )}
    </>
  );
}
