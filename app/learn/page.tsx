import type { Metadata } from "next";
import Link from "next/link";
import { Icon } from "@/components/icons";
import { JsonLd } from "@/components/JsonLd";
import { GUIDES } from "@/content/learn/guides";
import { getT } from "@/lib/i18n/server";
import { absolute, openGraph } from "@/lib/site";

export async function generateMetadata(): Promise<Metadata> {
  const { t, locale } = await getT();
  return {
    title: t("learn.hubMetaTitle"),
    description: t("learn.hubDescription"),
    alternates: { canonical: "/learn" },
    openGraph: openGraph({ locale, url: "/learn", title: t("learn.hubMetaTitle"), description: t("learn.hubDescription") }),
  };
}

/** The free lessons' index. */
export default async function LearnHub() {
  const { t, rich } = await getT();
  return (
    <main className="mx-auto max-w-6xl px-4 pb-10 pt-4 sm:px-6">
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "CollectionPage",
          name: t("learn.hubMetaTitle"),
          description: t("learn.hubDescription"),
          url: absolute("/learn"),
          inLanguage: "ar",
          hasPart: GUIDES.map((g) => ({ "@type": "Article", headline: g.h1, url: absolute(`/learn/${g.slug}`) })),
          breadcrumb: {
            "@type": "BreadcrumbList",
            itemListElement: [
              { "@type": "ListItem", position: 1, name: t("learn.home"), item: absolute("/") },
              { "@type": "ListItem", position: 2, name: t("learn.nav"), item: absolute("/learn") },
            ],
          },
        }}
      />
      <div className="eyebrow mb-2">{t("learn.hubEyebrow")}</div>
      <h1 className="font-display text-4xl sm:text-5xl">{rich("learn.hubTitle")}</h1>
      <p className="mt-3 max-w-2xl text-lg" style={{ color: "var(--muted)" }}>
        {t("learn.hubIntro")}
      </p>
      <ul className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-3" lang="ar" dir="rtl">
        {GUIDES.map((g) => (
          <li key={g.slug}>
            <Link href={`/learn/${g.slug}`} className="card flex h-full flex-col p-5 transition-transform hover:-translate-y-0.5">
              <span className="text-3xl" aria-hidden="true">
                {g.icon}
              </span>
              <h2 className="mt-3 text-xl font-bold leading-snug">{g.h1}</h2>
              <p className="mt-2 flex-1 text-base" style={{ color: "var(--muted)" }}>
                {g.description}
              </p>
              <span className="mt-4 inline-flex items-center gap-1.5 text-sm font-bold" style={{ color: "var(--brand)" }}>
                {t("learn.read")} <Icon name="arrow" size={16} />
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </main>
  );
}
