"use client";

import Link from "next/link";
import { startTransition, useActionState, useEffect, useRef } from "react";
import { requestA1Sample, type A1LeadState } from "@/app/actions/a1";
import { Icon } from "@/components/icons";
import { PhoneField } from "@/components/PhoneField";
import type { CountryOption } from "@/lib/countries";
import { useT } from "@/lib/i18n/client";

/** Name, mobile, optional email and consent; on success, the PDF and the audio. */
export function LeadForm({ countries, source, pdf, audioHref }: { countries: CountryOption[]; source: string; pdf: string | null; audioHref: string }) {
  const { t, rich } = useT();
  const [state, action, pending] = useActionState<A1LeadState, FormData>(requestA1Sample, {});
  const done = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (state.ok) done.current?.focus();
  }, [state.ok]);

  if (state.ok) {
    return (
      <div ref={done} tabIndex={-1} role="status" className="animate-pop outline-none">
        <span className="grid size-12 place-items-center rounded-[10px]" style={{ background: "var(--success)", color: "#fff" }}>
          <Icon name="check" size={26} />
        </span>
        <h3 className="font-display mt-4 text-3xl">{state.name ? t("a1.form.doneTitle", { name: state.name }) : rich("a1.form.title")}</h3>
        <p className="mt-2" style={{ color: "var(--muted)" }}>
          {pdf ? t("a1.form.doneBody") : t("a1.form.pdfSoon")}
        </p>
        <div className="mt-6 flex flex-wrap gap-3">
          {pdf && (
            <a href={pdf} download className="btn btn-primary px-5 py-3">
              <Icon name="book" size={18} /> {t("a1.form.download")}
            </a>
          )}
          <Link href={audioHref} className={`btn px-5 py-3 ${pdf ? "btn-ghost" : "btn-primary"}`}>
            <Icon name="headphones" size={18} /> {t("a1.form.openAudio")}
          </Link>
        </div>
      </div>
    );
  }

  const errorFor = (f: A1LeadState["field"]) => (state.error && state.field === f ? "a1-error" : undefined);
  return (
    <form
      className="relative space-y-4"
      // Submitted by hand rather than with action={…}: React resets an action form after every
      // submit, which would wipe what the person typed when we answer with an error.
      onSubmit={(e) => {
        e.preventDefault();
        const data = new FormData(e.currentTarget);
        startTransition(() => action(data));
      }}
    >
      <input type="hidden" name="source" value={source} />
      {/* Left empty by people; bots fill it in. */}
      <div aria-hidden="true" className="absolute -start-[9999px] h-px w-px overflow-hidden">
        <label htmlFor="a1-company">Company</label>
        <input id="a1-company" name="company" tabIndex={-1} autoComplete="off" />
      </div>
      <div>
        <label htmlFor="a1-name" className="mb-1.5 block text-sm font-bold">
          {t("a1.form.name")}
        </label>
        <input id="a1-name" name="name" required maxLength={60} autoComplete="given-name" className="input" placeholder={t("a1.form.namePlaceholder")} aria-invalid={!!errorFor("name") || undefined} aria-describedby={errorFor("name")} />
      </div>
      <div>
        <label htmlFor="a1-phone" className="mb-1.5 block text-sm font-bold">
          {t("a1.form.phone")}
        </label>
        <PhoneField id="a1-phone" name="phone" countries={countries} autoComplete="tel-national" invalid={!!errorFor("phone")} describedBy={errorFor("phone")} />
      </div>
      <div>
        <label htmlFor="a1-email" className="mb-1.5 block text-sm font-bold">
          {t("a1.form.email")}
        </label>
        <input id="a1-email" name="email" type="email" autoComplete="email" className="input" placeholder="you@example.com" dir="ltr" aria-invalid={!!errorFor("email") || undefined} aria-describedby={errorFor("email")} />
      </div>
      <label htmlFor="a1-consent" className="flex cursor-pointer items-start gap-3 rounded-[10px] border p-3 text-sm leading-relaxed" style={{ borderColor: errorFor("consent") ? "var(--danger)" : "var(--line)", background: "var(--surface)" }}>
        <input id="a1-consent" name="consent" type="checkbox" value="yes" required className="mt-1 size-[18px] shrink-0 accent-[var(--brand)]" aria-describedby={errorFor("consent")} />
        <span>{t("a1.form.consent")}</span>
      </label>
      {state.error && (
        <p id="a1-error" role="alert" className="rounded-md p-3 text-sm font-semibold" style={{ background: "color-mix(in srgb, var(--danger) 10%, transparent)", color: "var(--danger)" }}>
          {state.error}
        </p>
      )}
      <button className="btn btn-primary w-full py-3.5 text-base" disabled={pending}>
        {pending ? t("common.pleaseWait") : t("a1.form.submit")}
      </button>
      <p className="text-center text-xs" style={{ color: "var(--muted)" }}>
        {t("a1.form.privacy")}
      </p>
    </form>
  );
}
