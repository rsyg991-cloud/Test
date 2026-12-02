"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useT } from "@/lib/i18n/client";
import { Icon } from "./icons";

const LINKS = [
  { href: "/library", label: "nav.library", icon: "book", match: ["/library", "/books"] },
  { href: "/review", label: "nav.review", icon: "cards", match: ["/review"] },
  { href: "/activate", label: "nav.activate", icon: "lock", match: ["/activate"] },
] as const;

const isActive = (path: string, match: readonly string[]) => match.some((m) => path === m || path.startsWith(m + "/"));

export function SideNav({ due }: { due: number }) {
  const path = usePathname();
  const { t } = useT();
  return (
    <nav className="flex flex-col gap-1" aria-label={t("nav.main")}>
      {LINKS.map((l) => {
        const active = isActive(path, l.match);
        return (
          <Link
            key={l.href}
            href={l.href}
            aria-current={active ? "page" : undefined}
            className="flex items-center gap-3 rounded-md px-3 py-2.5 font-semibold transition-colors"
            style={{ background: active ? "var(--brand-soft)" : "transparent", color: active ? "var(--brand)" : "var(--muted)" }}
          >
            <Icon name={l.icon} size={20} />
            <span className="flex-1">{t(l.label)}</span>
            {l.href === "/review" && due > 0 && (
              <span className="chip num" style={{ background: "var(--brand)", color: "var(--brand-ink)" }}>
                {due}
              </span>
            )}
          </Link>
        );
      })}
    </nav>
  );
}

export function BottomNav({ due }: { due: number }) {
  const path = usePathname();
  const { t } = useT();
  return (
    <nav
      className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-3 border-t lg:hidden"
      style={{ background: "var(--surface)", borderColor: "var(--line)", paddingBottom: "env(safe-area-inset-bottom)" }}
      aria-label={t("nav.main")}
    >
      {LINKS.map((l) => {
        const active = isActive(path, l.match);
        return (
          <Link
            key={l.href}
            href={l.href}
            aria-current={active ? "page" : undefined}
            className="relative flex flex-col items-center gap-0.5 py-2 text-[11px] font-semibold"
            style={{ color: active ? "var(--brand)" : "var(--muted)" }}
          >
            <Icon name={l.icon} size={21} />
            {t(l.label)}
            {l.href === "/review" && due > 0 && (
              <span className="num absolute top-1 ms-8 rounded-full px-1.5 text-[10px] font-bold" style={{ background: "var(--brand)", color: "var(--brand-ink)" }}>
                {due}
              </span>
            )}
          </Link>
        );
      })}
    </nav>
  );
}
