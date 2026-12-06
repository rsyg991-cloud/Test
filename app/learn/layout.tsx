import Link from "next/link";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import { GUIDES } from "@/content/learn/guides";
import { getT } from "@/lib/i18n/server";

/** The free lessons: public pages, open to everyone and to search engines. */
export default async function LearnLayout({ children }: { children: React.ReactNode }) {
  const { t } = await getT();
  return (
    <div className="overflow-x-clip">
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <nav className="flex items-center gap-2 sm:gap-3" aria-label={t("learn.nav")}>
          <Link href="/learn" className="hidden px-2 text-sm font-bold sm:inline" style={{ color: "var(--muted)" }}>
            {t("learn.nav")}
          </Link>
          <Link href="/buy" className="btn btn-primary px-4 py-2 text-sm">
            {t("meta.buy")}
          </Link>
          <LanguageSwitch />
        </nav>
      </header>
      {children}
      <footer className="mt-20 border-t" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
        <div className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
          <h2 className="font-bold">{t("learn.nav")}</h2>
          <ul className="mt-3 grid gap-2 text-sm sm:grid-cols-2 lg:grid-cols-3" lang="ar" dir="rtl">
            {GUIDES.map((g) => (
              <li key={g.slug}>
                <Link href={`/learn/${g.slug}`} className="hover:underline" style={{ color: "var(--muted)" }}>
                  {g.h1}
                </Link>
              </li>
            ))}
          </ul>
          <div className="mt-8 flex flex-wrap items-center justify-between gap-3 text-sm" style={{ color: "var(--muted)" }}>
            <Logo small />
            <span>{t("landing.footer")}</span>
            <Link href="/buy" className="font-bold" style={{ color: "var(--brand)" }}>
              {t("meta.buy")}
            </Link>
          </div>
        </div>
      </footer>
    </div>
  );
}
