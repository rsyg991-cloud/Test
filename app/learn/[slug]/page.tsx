import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Icon } from "@/components/icons";
import { JsonLd } from "@/components/JsonLd";
import { GUIDES, LEARN_UPDATED, guideBySlug } from "@/content/learn/guides";
import { bookStats } from "@/lib/learn";
import { getT } from "@/lib/i18n/server";
import { SITE_URL, absolute, openGraph } from "@/lib/site";

type Params = { params: Promise<{ slug: string }> };

export const dynamicParams = false;
export function generateStaticParams() {
  return GUIDES.map((g) => ({ slug: g.slug }));
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const g = guideBySlug((await params).slug);
  if (!g) return {};
  const url = `/learn/${g.slug}`;
  return {
    title: g.title,
    description: g.description,
    alternates: { canonical: url },
    openGraph: openGraph({ locale: "ar", type: "article", url, title: g.title, description: g.description, modifiedTime: LEARN_UPDATED }),
  };
}

/** One free lesson: an Arabic article built from the books' material, with its audio. */
export default async function LearnGuide({ params }: Params) {
  const g = guideBySlug((await params).slug);
  if (!g) notFound();
  const { t, locale, number, formatDate } = await getT();
  const stats = bookStats(g.book);
  const title = locale === "ar" ? stats.book.titleAr : stats.book.title;
  const url = absolute(`/learn/${g.slug}`);
  const listen = (text: string) => t("learn.listen", { text });

  return (
    <main className="mx-auto max-w-3xl px-4 pb-10 pt-4 sm:px-6">
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "Article",
              headline: g.h1,
              description: g.description,
              inLanguage: "ar",
              url,
              mainEntityOfPage: url,
              dateModified: LEARN_UPDATED,
              image: absolute("/opengraph-image"),
              author: { "@type": "Organization", name: "Balbal", url: SITE_URL },
              publisher: { "@type": "Organization", name: "Balbal", url: SITE_URL, logo: { "@type": "ImageObject", url: absolute("/icon.svg") } },
            },
            {
              "@type": "BreadcrumbList",
              itemListElement: [
                { "@type": "ListItem", position: 1, name: t("learn.home"), item: absolute("/") },
                { "@type": "ListItem", position: 2, name: t("learn.nav"), item: absolute("/learn") },
                { "@type": "ListItem", position: 3, name: g.h1, item: url },
              ],
            },
            {
              "@type": "FAQPage",
              mainEntity: g.faq.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
            },
          ],
        }}
      />
      <nav aria-label="breadcrumb" className="mb-5 flex flex-wrap items-center gap-1.5 text-sm font-semibold" style={{ color: "var(--muted)" }}>
        <Link href="/" className="hover:underline">
          {t("learn.home")}
        </Link>
        <span aria-hidden="true">/</span>
        <Link href="/learn" className="hover:underline">
          {t("learn.nav")}
        </Link>
      </nav>

      <article lang="ar" dir="rtl">
        {locale !== "ar" && (
          <p className="mb-4 text-sm" lang="en" dir="ltr" style={{ color: "var(--muted)" }}>
            {t("learn.onlyArabic")}
          </p>
        )}
        <span className="text-4xl" aria-hidden="true">
          {g.icon}
        </span>
        <h1 className="font-display mt-2 text-4xl leading-tight sm:text-5xl">{g.h1}</h1>
        <p className="mt-4 text-xl leading-relaxed">{g.lead}</p>
        <p className="mt-3 text-sm" style={{ color: "var(--muted)" }}>
          {t("learn.updated", { date: formatDate(new Date(LEARN_UPDATED), { day: "numeric", month: "long", year: "numeric" }) })}
        </p>

        <g.Body listen={listen} locale={locale} />

        <section className="mt-12">
          <h2 className="font-display mb-4 text-3xl">{t("learn.faq")}</h2>
          <div className="space-y-2">
            {g.faq.map((f) => (
              <details key={f.q} className="card p-4">
                <summary className="cursor-pointer text-lg font-bold">{f.q}</summary>
                <p className="mt-2 text-base leading-relaxed">{f.a}</p>
              </details>
            ))}
          </div>
        </section>
      </article>

      <aside className="card mt-12 flex flex-col gap-5 p-5 sm:flex-row sm:items-center">
        <Image src={`/media/covers/${g.book}.webp`} alt={t("landing.coverAlt", { title })} width={120} height={170} className="w-24 shrink-0 self-center rounded-md shadow" />
        <div>
          <h2 className="text-xl font-bold">{t("learn.ctaTitle")}</h2>
          <p className="mt-1" style={{ color: "var(--muted)" }}>
            {t("learn.ctaBody", { title, units: number(stats.units), words: number(stats.words) })}
          </p>
          <div className="mt-4 flex flex-wrap gap-3">
            <Link href={`/buy?book=${g.book}`} className="btn btn-primary">
              {t("learn.ctaBuy")} <Icon name="arrow" size={18} />
            </Link>
            <Link href="/#books" className="btn btn-ghost">
              {t("learn.ctaAll")}
            </Link>
          </div>
        </div>
      </aside>

      <nav className="mt-12" aria-label={t("learn.related")}>
        <h2 className="font-display mb-4 text-3xl">{t("learn.related")}</h2>
        <ul className="grid gap-3 sm:grid-cols-3" lang="ar" dir="rtl">
          {g.related.map((s) => {
            const r = guideBySlug(s);
            return r ? (
              <li key={s}>
                <Link href={`/learn/${s}`} className="card flex h-full items-start gap-3 p-4 hover:-translate-y-0.5">
                  <span className="text-2xl" aria-hidden="true">
                    {r.icon}
                  </span>
                  <span className="font-bold leading-snug">{r.h1}</span>
                </Link>
              </li>
            ) : null;
          })}
        </ul>
      </nav>
    </main>
  );
}
