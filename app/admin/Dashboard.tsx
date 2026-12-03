"use client";

import { useEffect, useMemo, useState } from "react";
import { Icon } from "@/components/icons";
import type { BookSlug } from "@/content/books";
import { fillMessage, inAudience, matchesSearch, messageKey, toCsv, waLink, type Audience, type Subscriber } from "@/lib/admin-shared";
import { useT } from "@/lib/i18n/client";

export interface BookOption {
  slug: BookSlug;
  label: string;
  title: string;
  owners: number;
  unused: number;
}

const SITE = "balbalbook.vercel.app";
const SENT_PREFIX = "balbal_admin_sent:";

// Which people already got this message: kept in this browser only (a convenience, not a record).
function loadSent(key: string): Set<string> {
  try {
    return new Set(JSON.parse(localStorage.getItem(SENT_PREFIX + key) ?? "[]"));
  } catch {
    return new Set();
  }
}
function saveSent(key: string, sent: Set<string>) {
  try {
    localStorage.setItem(SENT_PREFIX + key, JSON.stringify([...sent]));
  } catch {
    /* private window: ticks last until the page closes */
  }
}

export function Dashboard({ subscribers, books }: { subscribers: Subscriber[]; books: BookOption[] }) {
  const { t, number, locale } = useT();
  const [audience, setAudience] = useState<Audience>("all");
  const [query, setQuery] = useState("");
  const [message, setMessage] = useState("");
  const [sent, setSent] = useState<Set<string>>(new Set());
  const [copied, setCopied] = useState(false);

  const key = messageKey(message);
  useEffect(() => setSent(loadSent(key)), [key]);

  const list = useMemo(() => subscribers.filter((s) => inAudience(s, audience) && matchesSearch(s, query)), [subscribers, audience, query]);
  const reachable = list.filter((s) => s.phone);
  const done = reachable.filter((s) => sent.has(s.id)).length;
  const nextUp = reachable.find((s) => !sent.has(s.id));
  const ready = message.trim().length > 0;

  const templates = [
    { id: "activate", label: t("admin.tplActivateLabel"), text: t("admin.tplActivate", { site: SITE }) },
    { id: "next", label: t("admin.tplNextLabel"), text: t("admin.tplNext", { site: `${SITE}/buy` }) },
    { id: "news", label: t("admin.tplNewsLabel"), text: t("admin.tplNews") },
  ];
  const bookName = (slug: BookSlug) => books.find((b) => b.slug === slug)?.label ?? slug;

  const mark = (id: string, on = true) => {
    const next = new Set(sent);
    if (on) next.add(id);
    else next.delete(id);
    setSent(next);
    saveSent(key, next);
  };

  const openNext = () => {
    if (!nextUp || !ready) return;
    const link = waLink(nextUp, message);
    if (link) window.open(link, "_blank", "noopener");
    mark(nextUp.id);
  };

  const copyNumbers = async () => {
    const text = reachable.map((s) => s.phone).join("\n");
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      window.prompt(t("admin.copyNumbers"), text);
    }
  };

  const downloadCsv = () => {
    const url = URL.createObjectURL(new Blob([toCsv(list)], { type: "text/csv;charset=utf-8" }));
    const a = Object.assign(document.createElement("a"), { href: url, download: `balbal-subscribers-${new Date().toISOString().slice(0, 10)}.csv` });
    a.click();
    URL.revokeObjectURL(url);
  };

  const date = (iso: string) => new Date(iso).toLocaleDateString(locale === "ar" ? "ar-SA-u-nu-latn-ca-gregory" : "en-GB", { day: "numeric", month: "short", year: "numeric" });

  return (
    <div className="mt-8 lg:grid lg:grid-cols-[22rem_1fr] lg:items-start lg:gap-8">
      {/* The message */}
      <section className="card p-4 sm:p-5 lg:sticky lg:top-6" aria-labelledby="compose">
        <h2 id="compose" className="font-bold">
          {t("admin.compose")}
        </h2>

        <label htmlFor="audience" className="mb-1.5 mt-4 block text-sm font-bold">
          {t("admin.audience")}
        </label>
        <select id="audience" className="input" value={audience} onChange={(e) => setAudience(e.target.value as Audience)}>
          <option value="all">{t("admin.audienceAll")}</option>
          <option value="none">{t("admin.audienceNone")}</option>
          <optgroup label={t("admin.audienceHas")}>
            {books.map((b) => (
              <option key={b.slug} value={`has:${b.slug}`}>
                {b.label} · {b.title}
              </option>
            ))}
          </optgroup>
          <optgroup label={t("admin.audienceLacks")}>
            {books.map((b) => (
              <option key={b.slug} value={`lacks:${b.slug}`}>
                {b.label} · {b.title}
              </option>
            ))}
          </optgroup>
        </select>

        <div className="mb-1.5 mt-4 text-sm font-bold">{t("admin.templates")}</div>
        <div className="flex flex-wrap gap-2">
          {templates.map((tpl) => (
            <button key={tpl.id} type="button" className="btn btn-ghost px-3 py-1.5 text-sm" onClick={() => setMessage(tpl.text)}>
              {tpl.label}
            </button>
          ))}
        </div>

        <label htmlFor="message" className="mb-1.5 mt-4 block text-sm font-bold">
          {t("admin.message")}
        </label>
        <textarea id="message" className="input min-h-44 leading-relaxed" value={message} onChange={(e) => setMessage(e.target.value)} placeholder={t("admin.messagePlaceholder")} />
        <p className="mt-1.5 text-xs" style={{ color: "var(--muted)" }}>
          <code dir="ltr" className="num font-bold">{"{name}"}</code> {t("admin.nameHint")}
        </p>

        {ready && reachable[0] && (
          <div className="mt-4 whitespace-pre-line rounded-[10px] p-3 text-sm" style={{ background: "#e7f8ee", color: "#0b3d24" }}>
            <div className="mb-1 text-xs font-bold opacity-70">{t("admin.preview", { name: reachable[0].name })}</div>
            {fillMessage(message, reachable[0])}
          </div>
        )}

        <div className="mt-4 text-sm font-bold" aria-live="polite">
          {t("admin.progress", { done: number(done), total: number(reachable.length) })}
        </div>
        <button type="button" className="btn btn-primary mt-2 w-full py-3" disabled={!ready || !nextUp} onClick={openNext} style={{ background: "#25D366", borderColor: "#25D366", color: "#fff" }}>
          <Icon name="chat" size={18} /> {nextUp ? t("admin.openNext", { name: nextUp.name }) : t("admin.allSent")}
        </button>
        {!ready && (
          <p className="mt-2 text-center text-xs" style={{ color: "var(--muted)" }}>
            {t("admin.writeFirst")}
          </p>
        )}
        <div className="mt-3 flex gap-2">
          <button type="button" className="btn btn-ghost flex-1 px-3 py-2 text-sm" onClick={copyNumbers} disabled={!reachable.length}>
            {copied ? t("admin.copied") : t("admin.copyNumbers")}
          </button>
          <button type="button" className="btn btn-ghost flex-1 px-3 py-2 text-sm" onClick={downloadCsv} disabled={!list.length}>
            {t("admin.csv")}
          </button>
        </div>
      </section>

      {/* The people */}
      <section className="mt-8 lg:mt-0" aria-labelledby="people">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-3">
          <h2 id="people" className="font-bold">
            {t("admin.people", { n: number(list.length) })}
          </h2>
          <input type="search" className="input max-w-xs py-2 text-sm" value={query} onChange={(e) => setQuery(e.target.value)} placeholder={t("admin.search")} aria-label={t("admin.search")} />
        </div>

        {list.length === 0 ? (
          <p className="card p-6 text-sm" style={{ color: "var(--muted)" }}>
            {subscribers.length ? t("admin.noMatch") : t("admin.empty")}
          </p>
        ) : (
          <ul className="grid gap-2">
            {list.map((s) => {
              const link = ready ? waLink(s, message) : null;
              const isSent = sent.has(s.id);
              return (
                <li key={s.id} className="card flex items-center gap-3 p-3 sm:p-4" style={isSent ? { opacity: 0.6 } : undefined}>
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
                      <span className="font-bold">{s.name}</span>
                      <span className="num text-sm" dir="ltr" style={{ color: "var(--muted)" }}>
                        {s.phone ? s.phone.replace(/^\+966/, "0") : s.email}
                      </span>
                    </div>
                    <div className="mt-1.5 flex flex-wrap items-center gap-1.5 text-xs">
                      {s.books.length ? (
                        s.books.map((b) => (
                          <span key={b} className="chip" style={{ background: "var(--brand-soft)", color: "var(--brand)" }}>
                            {bookName(b)}
                          </span>
                        ))
                      ) : (
                        <span style={{ color: "var(--muted)" }}>{t("admin.noBook")}</span>
                      )}
                      <span style={{ color: "var(--muted)" }}>· {t("admin.joined", { date: date(s.joined) })}</span>
                    </div>
                  </div>
                  {isSent ? (
                    <button type="button" className="btn btn-ghost shrink-0 px-3 py-2 text-sm" onClick={() => mark(s.id, false)} title={t("admin.undo")}>
                      <Icon name="check" size={16} /> {t("admin.sent")}
                    </button>
                  ) : link ? (
                    <a href={link} target="_blank" rel="noopener noreferrer" className="btn shrink-0 px-3 py-2 text-sm" style={{ background: "#25D366", color: "#fff" }} onClick={() => mark(s.id)}>
                      <Icon name="chat" size={16} /> {t("admin.send")}
                    </a>
                  ) : (
                    <span className="shrink-0 text-xs" style={{ color: "var(--muted)" }}>
                      {s.phone ? t("admin.writeFirstShort") : t("admin.noPhone")}
                    </span>
                  )}
                </li>
              );
            })}
          </ul>
        )}

        {/* Books and codes */}
        <h2 className="mb-3 mt-10 font-bold">{t("admin.booksTitle")}</h2>
        <div className="card overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr style={{ color: "var(--muted)" }}>
                <th className="p-3 text-start font-bold">{t("admin.book")}</th>
                <th className="p-3 text-end font-bold">{t("admin.owners")}</th>
                <th className="p-3 text-end font-bold">{t("admin.codesLeft")}</th>
              </tr>
            </thead>
            <tbody>
              {books.map((b) => (
                <tr key={b.slug} className="border-t" style={{ borderColor: "var(--line)" }}>
                  <td className="p-3">
                    <span className="font-bold">{b.label}</span> <span style={{ color: "var(--muted)" }}>· {b.title}</span>
                  </td>
                  <td className="num p-3 text-end">{number(b.owners)}</td>
                  <td className="num p-3 text-end" style={b.unused < 3 ? { color: "var(--danger)", fontWeight: 700 } : undefined}>
                    {number(b.unused)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
