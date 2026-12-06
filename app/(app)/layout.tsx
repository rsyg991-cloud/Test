import type { Metadata } from "next";
import { logout } from "@/app/actions/auth";
import { Icon } from "@/components/icons";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { BottomNav, SideNav } from "@/components/NavLinks";
import { Logo } from "@/components/ui";
import { requireUser } from "@/lib/auth";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";

/** The learner's side of the site: their books, flashcards and the code activation. */
/** Private and account pages stay out of search results; their links can still be followed. */
export const metadata: Metadata = { robots: { index: false, follow: true } };

export default async function AppLayout({ children }: { children: React.ReactNode }) {
  const user = await requireUser();
  const { t } = await getT();
  const due = await prisma.vocabCard.count({ where: { userId: user.id, book: { not: null }, due: { lte: new Date() } } });

  return (
    <div className="min-h-dvh lg:grid lg:grid-cols-[240px_1fr]">
      <aside className="sticky top-0 hidden h-dvh flex-col gap-8 border-e p-5 lg:flex" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
        <Logo href="/library" />
        <SideNav due={due} />
        <div className="mt-auto space-y-3">
          <div className="rounded-[10px] p-4 text-sm font-bold" style={{ background: "var(--surface-2)" }}>
            {user.name}
          </div>
          <div className="flex items-center justify-between gap-2">
            <form action={logout}>
              <button className="flex items-center gap-2 px-3 text-sm font-semibold" style={{ color: "var(--muted)" }}>
                <Icon name="logout" size={16} /> {t("common.logOut")}
              </button>
            </form>
            <LanguageSwitch />
          </div>
        </div>
      </aside>

      <div className="min-w-0">
        <header
          className="sticky top-0 z-30 flex items-center justify-between border-b px-4 py-3 backdrop-blur lg:hidden"
          style={{ borderColor: "var(--line)", background: "color-mix(in srgb, var(--bg) 85%, transparent)" }}
        >
          <Logo href="/library" small />
          <div className="flex items-center gap-3">
            <LanguageSwitch className="px-2 py-1 text-xs" />
            <form action={logout}>
              <button aria-label={t("common.logOut")} className="grid place-items-center p-1" style={{ color: "var(--muted)" }}>
                <Icon name="logout" size={17} />
              </button>
            </form>
          </div>
        </header>
        <main className="mx-auto w-full max-w-5xl px-4 pb-28 pt-6 sm:px-6 lg:px-10 lg:pb-12 lg:pt-10">{children}</main>
        <BottomNav due={due} />
      </div>
    </div>
  );
}
