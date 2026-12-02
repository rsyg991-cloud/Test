import Link from "next/link";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import { getT } from "@/lib/i18n/server";

/** The A1 workbook pages (landing and audio): open to everyone, no account needed. */
export default async function A1Layout({ children }: { children: React.ReactNode }) {
  const { t } = await getT();
  return (
    <div className="overflow-x-hidden">
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo href="/a1" />
        <LanguageSwitch />
      </header>
      {children}
      <footer className="border-t" style={{ borderColor: "var(--line)" }}>
        <div className="mx-auto flex max-w-6xl flex-col gap-3 px-4 py-8 text-sm sm:flex-row sm:items-center sm:justify-between sm:px-6" style={{ color: "var(--muted)" }}>
          <p className="max-w-2xl">{t("a1.cefr")}</p>
          <Link href="/" className="font-bold underline" style={{ color: "var(--brand)" }}>
            {t("a1.home")}
          </Link>
        </div>
      </footer>
    </div>
  );
}
