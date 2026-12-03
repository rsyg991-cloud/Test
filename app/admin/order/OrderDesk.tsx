"use client";

import { useState } from "react";
import { createOrderCode, savePaymentInfo } from "@/app/actions/order";
import { Icon } from "@/components/icons";
import { PRICES, orderPrice } from "@/lib/buy";
import { useT } from "@/lib/i18n/client";
import { BookFiles, type PdfStatus } from "./BookFiles";
import { orderMessages, waTo, waUrl, type OrderBook, type OrderMessage, type Stage } from "@/lib/order-messages";

export interface DeskBook extends OrderBook {
  label: string; // "Book 4 · B1+" in the dashboard's language
  title: string;
}

const STAGES: Stage[] = ["before", "after", "later"];
const STAGE_KEY = { before: "order.stageBefore", after: "order.stageAfter", later: "order.stageLater" } as const;
const WHATSAPP = { background: "#25D366", borderColor: "#25D366", color: "#fff" };

/** One order: who, which books, the code once paid, and every message to send them. */
export function OrderDesk({ books, payment: savedPayment, site, pdfs, storeConnected }: { books: DeskBook[]; payment: string; site: string; pdfs: PdfStatus; storeConnected: boolean }) {
  const { t, number } = useT();
  const [name, setName] = useState("");
  const [phone, setPhone] = useState("");
  const [picked, setPicked] = useState<string[]>([]);
  const [payment, setPayment] = useState(savedPayment);
  const [paymentState, setPaymentState] = useState<"idle" | "saving" | "saved">("idle");
  const [made, setMade] = useState<{ code: string; books: string } | null>(null);
  const [codeState, setCodeState] = useState<"idle" | "making" | "error">("idle");
  const [copied, setCopied] = useState<string | null>(null);

  const chosen = books.filter((b) => picked.includes(b.slug));
  const key = chosen.map((b) => b.slug).join(" ");
  const code = made && made.books === key ? made.code : ""; // a code belongs to the books it was made for
  const n = chosen.length;
  const total = orderPrice(n);
  const saved = n * PRICES.level - total;
  const all = n === books.length;
  const number_ = waTo(phone);

  const toggle = (slug: string) => setPicked((p) => (p.includes(slug) ? p.filter((s) => s !== slug) : [...p, slug]));
  const messages = orderMessages({ name, picked: chosen, all: books, payment, code, site, pdfs: Object.keys(pdfs) });

  const makeCode = async () => {
    setCodeState("making");
    try {
      const r = await createOrderCode(chosen.map((b) => b.slug));
      if (!r.code) throw new Error(r.error);
      setMade({ code: r.code, books: key });
      setCodeState("idle");
    } catch {
      setCodeState("error");
    }
  };

  const savePayment = async () => {
    setPaymentState("saving");
    const r = await savePaymentInfo(payment).catch(() => ({ ok: false }));
    setPaymentState(r.ok ? "saved" : "idle");
  };

  const copy = async (id: string, text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(id);
      setTimeout(() => setCopied((c) => (c === id ? null : c)), 2000);
    } catch {
      window.prompt(t("order.copy"), text);
    }
  };

  const card = (m: OrderMessage) => (
    <li key={m.id} className="card p-4">
      <div className="mb-2 flex items-center justify-between gap-2">
        <h3 className="font-bold">{t(`order.msg.${m.id}`)}</h3>
        {m.missing && (
          <span className="text-xs" style={{ color: "var(--muted)" }}>
            {m.missing === "books" ? t("order.needBooks") : t("order.needCode")}
          </span>
        )}
      </div>
      <div dir="rtl" lang="ar" className="whitespace-pre-line rounded-[10px] p-3 text-sm leading-relaxed" style={{ background: "#e7f8ee", color: "#0b3d24", opacity: m.missing ? 0.5 : 1 }}>
        {m.text}
      </div>
      <div className="mt-3 flex gap-2">
        <button type="button" className="btn btn-ghost flex-1 px-3 py-2 text-sm" disabled={!!m.missing} onClick={() => copy(m.id, m.text)}>
          {copied === m.id ? <Icon name="check" size={16} /> : null} {copied === m.id ? t("order.copied") : t("order.copy")}
        </button>
        {m.missing ? (
          <button type="button" className="btn flex-1 px-3 py-2 text-sm" disabled style={WHATSAPP}>
            <Icon name="chat" size={16} /> {t("order.whatsapp")}
          </button>
        ) : (
          <a href={waUrl(m.text, number_)} target="_blank" rel="noopener noreferrer" className="btn flex-1 px-3 py-2 text-sm" style={WHATSAPP}>
            <Icon name="chat" size={16} /> {t("order.whatsapp")}
          </a>
        )}
      </div>
    </li>
  );

  return (
    <div className="mt-8 lg:grid lg:grid-cols-[22rem_1fr] lg:items-start lg:gap-8">
      <div className="grid gap-4">
        {/* Steps */}
        <section className="card p-4 sm:p-5">
          <h2 className="font-bold">{t("order.stepsTitle")}</h2>
          <ol className="mt-3 space-y-2 text-sm" style={{ color: "var(--muted)" }}>
            {(["step1", "step2", "step3", "step4", "step5"] as const).map((s, i) => (
              <li key={s} className="flex gap-2">
                <span className="num font-bold" style={{ color: "var(--brand)" }}>
                  {number(i + 1)}.
                </span>
                <span>{t(`order.${s}`)}</span>
              </li>
            ))}
          </ol>
        </section>

        {/* The order */}
        <section className="card p-4 sm:p-5">
          <h2 className="font-bold">{t("order.customer")}</h2>
          <label htmlFor="order-name" className="mb-1.5 mt-3 block text-sm font-bold">
            {t("order.name")}
          </label>
          <input id="order-name" className="input" value={name} onChange={(e) => setName(e.target.value)} autoComplete="off" />
          <label htmlFor="order-phone" className="mb-1.5 mt-3 block text-sm font-bold">
            {t("order.phone")}
          </label>
          <input id="order-phone" className="input num" dir="ltr" inputMode="tel" value={phone} onChange={(e) => setPhone(e.target.value)} placeholder="05XXXXXXXX" autoComplete="off" />
          <p className="mt-1.5 text-xs" style={{ color: "var(--muted)" }}>
            {t("order.phoneHint")}
          </p>

          <div className="mb-2 mt-4 flex items-center justify-between">
            <span className="text-sm font-bold">{t("order.books")}</span>
            <button type="button" className="text-sm font-bold" style={{ color: "var(--brand)" }} onClick={() => setPicked(all ? [] : books.map((b) => b.slug))}>
              {all ? t("order.clear") : t("order.all")}
            </button>
          </div>
          <ul className="grid gap-1.5">
            {books.map((b) => (
              <li key={b.slug}>
                <label className="flex cursor-pointer items-center gap-2.5 rounded-[10px] px-2 py-1.5 text-sm" style={picked.includes(b.slug) ? { background: "var(--brand-soft)" } : undefined}>
                  <input type="checkbox" checked={picked.includes(b.slug)} onChange={() => toggle(b.slug)} className="size-4 shrink-0" style={{ accentColor: "var(--brand)" }} />
                  <span className="font-bold">{b.label}</span>
                  <span className="truncate" style={{ color: "var(--muted)" }}>
                    {b.title}
                  </span>
                </label>
              </li>
            ))}
          </ul>
          <div className="mt-3 text-sm font-bold" aria-live="polite">
            {t("order.total", { total: number(total) })}
            {saved > 0 && (
              <span className="ms-2 font-normal" style={{ color: "var(--muted)" }}>
                · {t("order.saving", { saved: number(saved) })}
              </span>
            )}
          </div>
        </section>

        {/* The code */}
        <section className="card p-4 sm:p-5">
          <h2 className="font-bold">{t("order.code")}</h2>
          <p className="mt-1 text-xs" style={{ color: "var(--muted)" }}>
            {t("order.codeHint")}
          </p>
          {code ? (
            <>
              <div className="num mt-3 rounded-[10px] p-3 text-center text-xl font-bold tracking-wider" dir="ltr" style={{ background: "var(--brand-soft)", color: "var(--brand)" }}>
                {code}
              </div>
              <p className="mt-2 text-xs" style={{ color: "var(--muted)" }}>
                {t("order.codeMade")}
              </p>
            </>
          ) : (
            <button type="button" className="btn btn-primary mt-3 w-full py-2.5" disabled={!n || codeState === "making"} onClick={makeCode}>
              <Icon name="lock" size={16} /> {codeState === "making" ? t("order.making") : t("order.makeCode")}
            </button>
          )}
          {codeState === "error" && (
            <p className="mt-2 text-xs font-bold" style={{ color: "var(--danger)" }}>
              {t("order.codeError")}
            </p>
          )}
        </section>

        <BookFiles books={books} pdfs={pdfs} connected={storeConnected} />

        {/* Payment details */}
        <section className="card p-4 sm:p-5">
          <label htmlFor="order-payment" className="font-bold">
            {t("order.payment")}
          </label>
          <p className="mt-1 text-xs" style={{ color: "var(--muted)" }}>
            {t("order.paymentHint")}
          </p>
          <textarea
            id="order-payment"
            className="input mt-2 min-h-24 leading-relaxed"
            dir="auto"
            value={payment}
            maxLength={1000}
            onChange={(e) => {
              setPayment(e.target.value);
              setPaymentState("idle");
            }}
          />
          {!payment.trim() && (
            <p className="mt-1.5 text-xs font-bold" style={{ color: "var(--danger)" }}>
              {t("order.paymentEmpty")}
            </p>
          )}
          <button type="button" className="btn btn-ghost mt-2 w-full py-2 text-sm" disabled={paymentState !== "idle" || payment === savedPayment} onClick={savePayment}>
            {paymentState === "saved" ? <Icon name="check" size={16} /> : null} {paymentState === "saved" ? t("order.savedOk") : t("order.save")}
          </button>
        </section>
      </div>

      {/* The messages */}
      <section className="mt-8 lg:mt-0" aria-labelledby="order-messages">
        <h2 id="order-messages" className="font-bold">
          {t("order.messages")}
        </h2>
        {STAGES.map((stage) => (
          <div key={stage}>
            <h3 className="eyebrow mb-3 mt-6">{t(STAGE_KEY[stage])}</h3>
            <ul className="grid gap-3 xl:grid-cols-2">{messages.filter((m) => m.stage === stage).map(card)}</ul>
          </div>
        ))}
      </section>
    </div>
  );
}
