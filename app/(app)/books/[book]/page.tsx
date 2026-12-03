import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { QrJump } from "@/components/books/QrJump";
import { Icon } from "@/components/icons";
import { ProgressBar } from "@/components/ui";
import { hasBook } from "@/lib/access";
import { requireUser } from "@/lib/auth";
import { pdfsOnSite } from "@/lib/book-pdf";
import { getBook, isBookSlug } from "@/lib/books";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";

type Params = { params: Promise<{ book: string }>; searchParams: Promise<{ activated?: string; pdf?: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { book } = await params;
  if (!isBookSlug(book)) return {};
  const { locale } = await getT();
  const b = getBook(book).book;
  return { title: locale === "ar" ? b.titleAr : b.title };
}

export default async function BookPage({ params, searchParams }: Params) {
  const { book } = await params;
  if (!isBookSlug(book)) notFound();
  const user = await requireUser(`/books/${book}`);
  const { t, plural, locale } = await getT();
  const { book: info, units } = getBook(book);
  const label = info.n ? t("book.number", { n: info.n, level: info.level }) : t("book.a0");
  const title = locale === "ar" ? info.titleAr : info.title;

  if (!(await hasBook(user.id, book))) {
    return (
      <div className="card mx-auto max-w-lg p-8 text-center">
        <div className="mx-auto grid size-14 place-items-center rounded-[10px]" style={{ background: "var(--surface-2)", color: "var(--muted)" }}>
          <Icon name="lock" size={26} />
        </div>
        <div className="eyebrow mt-4">{label}</div>
        <h1 className="mt-1 font-display text-3xl">{title}</h1>
        <p className="mt-3" style={{ color: "var(--muted)" }}>
          {t("book.lockedBody")}
        </p>
        <div className="mt-6 flex flex-wrap justify-center gap-3">
          <Link href="/activate" className="btn btn-primary">
            {t("library.activate")} <Icon name="arrow" size={18} />
          </Link>
          <Link href={`/buy?book=${book}`} className="btn btn-ghost">
            <Icon name="chat" size={18} /> {t("activate.buy")}
          </Link>
        </div>
      </div>
    );
  }

  const { activated, pdf } = await searchParams;
  const hasPdf = !!(await pdfsOnSite())[book];
  const cards = await prisma.vocabCard.groupBy({ by: ["unit"], where: { userId: user.id, book }, _count: true });
  const inCards = new Map(cards.map((c) => [c.unit, c._count]));
  const trackUnits = Object.fromEntries(units.flatMap((u) => u.tracks.map((tr) => [tr, u.id])));

  return (
    <>
      <QrJump book={book} tracks={trackUnits} />
      <Link href="/library" className="mb-4 inline-flex items-center gap-1.5 text-sm font-bold" style={{ color: "var(--muted)" }}>
        <Icon name="back" size={16} /> {t("nav.library")}
      </Link>
      {activated && (
        <p role="status" className="mb-5 rounded-[10px] p-4 font-semibold" style={{ background: "color-mix(in srgb, var(--success) 12%, transparent)", color: "var(--success)" }}>
          {t("book.activated")}
        </p>
      )}
      <div className="mb-8">
        <div className="eyebrow">{label}</div>
        <h1 className="font-display text-4xl sm:text-5xl">{title}</h1>
        <p className={`mt-1 text-lg font-bold ${locale === "ar" ? "" : "ar"}`} lang={locale === "ar" ? "en" : "ar"} dir={locale === "ar" ? "ltr" : "rtl"} style={{ color: "var(--muted)" }}>
          {locale === "ar" ? info.title : info.titleAr}
        </p>
        {hasPdf ? (
          <a href={`/download/${book}`} className="btn btn-primary mt-4">
            <Icon name="book" size={18} /> {t("book.download")}
          </a>
        ) : (
          pdf === "soon" && (
            <p role="status" className="mt-4 text-sm font-bold" style={{ color: "var(--muted)" }}>
              {t("book.pdfSoon")}
            </p>
          )
        )}
        {(locale === "ar" ? info.promiseAr : info.promise) && (
          <p className="mt-3 max-w-2xl" style={{ color: "var(--muted)" }}>
            {locale === "ar" ? info.promiseAr : info.promise}
          </p>
        )}
      </div>
      <ol className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {units.map((u) => {
          const n = inCards.get(u.id) ?? 0;
          return (
            <li key={u.id}>
              <Link href={`/books/${book}/${u.id}`} className="card flex h-full gap-3 p-4 transition-transform hover:-translate-y-0.5">
                <span className="grid size-12 shrink-0 place-items-center rounded-[10px] text-2xl" style={{ background: "var(--surface-2)" }} aria-hidden="true">
                  {u.icon}
                </span>
                <span className="min-w-0 flex-1">
                  {u.n != null && <span className="eyebrow block">{t("book.unit", { n: u.n })}</span>}
                  <span className="block font-bold leading-snug">{locale === "ar" ? u.titleAr : u.title}</span>
                  <span className="block text-sm" style={{ color: "var(--muted)" }}>
                    {[u.words.length ? plural("book.words", u.words.length) : null, plural("book.recordings", u.tracks.length)].filter(Boolean).join(" · ")}
                  </span>
                  {u.words.length > 0 && n > 0 && (
                    <span className="mt-2 block">
                      <ProgressBar value={n / u.words.length} height={5} label={t("library.inCards", { n, total: u.words.length })} />
                    </span>
                  )}
                </span>
              </Link>
            </li>
          );
        })}
      </ol>
    </>
  );
}
