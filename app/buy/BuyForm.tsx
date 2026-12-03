"use client";

import { useState } from "react";
import { Icon } from "@/components/icons";
import { PRICES, buyLink, orderPrice } from "@/lib/buy";
import { useT } from "@/lib/i18n/client";

export interface BuyBook {
  slug: string;
  label: string;
  title: string;
  meta: string;
}

/** Tick the books you want, see the price, then send the order to the seller on WhatsApp. */
export function BuyForm({ books, initial }: { books: BuyBook[]; initial: string[] }) {
  const { t, number } = useT();
  const [picked, setPicked] = useState<string[]>(initial);
  const chosen = books.filter((b) => picked.includes(b.slug)); // in the books' order
  const n = chosen.length;
  const total = orderPrice(n);
  const saved = n * PRICES.level - total;
  const all = n === books.length;
  const toggle = (slug: string) => setPicked((p) => (p.includes(slug) ? p.filter((s) => s !== slug) : [...p, slug]));
  const message = [t("buy.orderIntro"), ...chosen.map((b) => `- ${b.label} · ${b.title}`), t("buy.orderTotal", { total: number(total) })].join("\n");

  return (
    <div className="lg:grid lg:grid-cols-[1fr_20rem] lg:items-start lg:gap-6">
      <div>
        <div className="mb-3 flex items-center justify-between">
          <h2 className="font-bold">{t("buy.pick")}</h2>
          <button type="button" className="text-sm font-bold" style={{ color: "var(--brand)" }} onClick={() => setPicked(all ? [] : books.map((b) => b.slug))}>
            {all ? t("buy.clear") : t("buy.all")}
          </button>
        </div>
        <ul className="grid gap-3 sm:grid-cols-2">
          {books.map((b) => {
            const on = picked.includes(b.slug);
            return (
              <li key={b.slug}>
                <label
                  className="card flex h-full cursor-pointer items-start gap-3 p-4 transition-shadow"
                  style={on ? { borderColor: "var(--brand)", boxShadow: "0 0 0 2px var(--brand)" } : undefined}
                >
                  <input type="checkbox" checked={on} onChange={() => toggle(b.slug)} className="mt-1 size-5 shrink-0" style={{ accentColor: "var(--brand)" }} />
                  <span className="min-w-0">
                    <span className="chip num" style={{ background: "var(--brand-soft)", color: "var(--brand)" }}>
                      {b.label}
                    </span>
                    <span className="mt-2 block font-display text-lg leading-tight">{b.title}</span>
                    <span className="mt-1 block text-sm" style={{ color: "var(--muted)" }}>
                      {b.meta}
                    </span>
                  </span>
                </label>
              </li>
            );
          })}
        </ul>
      </div>

      <div className="card sticky bottom-3 z-10 mt-6 p-4 shadow-lg sm:p-5 lg:top-6 lg:bottom-auto lg:mt-0 lg:shadow-none" style={{ background: "var(--surface)" }}>
        <div className="hidden text-sm font-bold lg:block" style={{ color: "var(--muted)" }}>
          {t("buy.count", { n })}
        </div>
        <div className="flex items-baseline gap-2 lg:mt-2">
          <span className="text-sm font-bold">{t("buy.total")}</span>
          <span className="num text-4xl font-bold">{number(total)}</span>
          <span className="font-bold" style={{ color: "var(--muted)" }}>
            {t("landing.sar")}
          </span>
        </div>
        {saved > 0 && (
          <div className="mt-1 text-sm font-bold" style={{ color: "var(--success)" }}>
            {t("buy.saved", { n: number(saved) })}
          </div>
        )}
        <p className="mt-3 hidden text-sm lg:block" style={{ color: "var(--muted)" }}>
          {t("buy.rule", { three: number(PRICES.threeLevels), one: number(PRICES.level) })}
        </p>
        {n > 0 ? (
          <a href={buyLink(message)} target="_blank" rel="noopener noreferrer" className="btn btn-primary mt-3 w-full lg:mt-5">
            <Icon name="chat" size={18} /> {t("buy.send")}
          </a>
        ) : (
          <>
            <button type="button" disabled className="btn btn-primary mt-3 w-full opacity-50 lg:mt-5">
              <Icon name="chat" size={18} /> {t("buy.send")}
            </button>
            <p className="mt-2 text-center text-sm" style={{ color: "var(--muted)" }}>
              {t("buy.none")}
            </p>
          </>
        )}
      </div>
    </div>
  );
}
