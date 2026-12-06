import type { Metadata } from "next";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import { BOOK_CONTENT, BOOK_SLUGS } from "@/content/books";
import { PRICES } from "@/lib/buy";
import { getT } from "@/lib/i18n/server";
import { openGraph } from "@/lib/site";
import { BuyForm, type BuyBook } from "./BuyForm";

export async function generateMetadata(): Promise<Metadata> {
  const { t, locale } = await getT();
  return {
    title: t("meta.buy"),
    description: t("buy.subtitle"),
    alternates: { canonical: "/buy" },
    openGraph: openGraph({ locale, url: "/buy", title: t("meta.buy"), description: t("buy.subtitle") }),
  };
}

/** The order page: anyone can pick books here, no account needed. `?book=b3` ticks that book. */
export default async function BuyPage({ searchParams }: { searchParams: Promise<{ book?: string }> }) {
  const { book } = await searchParams;
  const { t, rich, locale, number } = await getT();
  const books: BuyBook[] = BOOK_SLUGS.map((slug) => {
    const { book: info, units } = BOOK_CONTENT[slug];
    return {
      slug,
      label: info.n ? t("book.number", { n: info.n, level: info.level }) : t("book.a0"),
      title: locale === "ar" ? info.titleAr : info.title,
      meta: t("landing.bookMeta", { words: number(units.reduce((n, u) => n + u.words.length, 0)), units: units.length }),
    };
  });
  const initial = book && (BOOK_SLUGS as readonly string[]).includes(book) ? [book] : [];

  return (
    <div className="overflow-x-clip">
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <LanguageSwitch />
      </header>
      <main className="mx-auto max-w-6xl px-4 pb-20 pt-4 sm:px-6">
        <div className="eyebrow mb-2">{t("buy.eyebrow")}</div>
        <h1 className="font-display text-4xl sm:text-5xl">{rich("buy.title")}</h1>
        <p className="mb-8 mt-3 max-w-2xl" style={{ color: "var(--muted)" }}>
          {t("buy.subtitle")}
        </p>
        <p className="mb-6 text-sm font-bold lg:hidden">{t("buy.rule", { three: number(PRICES.threeLevels), one: number(PRICES.level) })}</p>
        <BuyForm books={books} initial={initial} />
      </main>
    </div>
  );
}
