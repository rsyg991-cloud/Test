import type { Metadata } from "next";
import Link from "next/link";
import { adminLogout } from "@/app/actions/admin";
import { Icon } from "@/components/icons";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import site from "@/content/site.json";
import { BOOK_CONTENT, LIVE_BOOKS } from "@/content/books";
import { requireAdmin } from "@/lib/admin";
import { pdfStoreConnected, pdfsOnSite } from "@/lib/book-pdf";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";
import { OrderDesk, type DeskBook } from "./OrderDesk";

export const dynamic = "force-dynamic";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("order.title") };
}

/** Ready Arabic messages for one WhatsApp order, from the first hello to the follow-up, and its code. */
export default async function OrderPage() {
  await requireAdmin();
  const { t, locale } = await getT();
  const [setting, pdfs] = await Promise.all([
    prisma.setting.findUnique({ where: { key: "payment" } }),
    pdfsOnSite(),
  ]);
  const payment = setting?.value ?? "";

  const books: DeskBook[] = LIVE_BOOKS.map((slug) => {
    const info = BOOK_CONTENT[slug].book;
    return {
      slug,
      n: info.n ?? 0,
      level: info.level,
      titleAr: info.titleAr,
      label: info.n ? t("book.number", { n: info.n, level: info.level }) : t("book.a0"),
      title: locale === "ar" ? info.titleAr : info.title,
    };
  });

  return (
    <>
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <div className="flex items-center gap-2">
          <LanguageSwitch />
          <form action={adminLogout}>
            <button className="btn btn-ghost px-3 py-2 text-sm" aria-label={t("common.logOut")}>
              <Icon name="logout" size={16} />
            </button>
          </form>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-4 pb-20 pt-2 sm:px-6">
        <Link href="/admin" className="eyebrow mb-2 inline-block">
          {t("order.back")}
        </Link>
        <h1 className="font-display text-4xl sm:text-5xl">{t("order.title")}</h1>
        <OrderDesk books={books} payment={payment} site={site.url} pdfs={pdfs} storeConnected={pdfStoreConnected()} />
      </main>
    </>
  );
}
