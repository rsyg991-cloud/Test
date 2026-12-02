"use client";

import { useState } from "react";
import type { CountryOption } from "@/lib/countries";
import { useT } from "@/lib/i18n/client";

/**
 * A mobile number with its country. The country picker is a native select (keyboard, screen readers and
 * the phone's own picker all work) laid invisibly over a compact flag + calling code.
 */
export function PhoneField(props: { id: string; name: string; countries: CountryOption[]; autoComplete: string; describedBy?: string; acceptsEmail?: boolean; invalid?: boolean }) {
  const { t } = useT();
  const [code, setCode] = useState(props.countries[0]?.code ?? "SA");
  const current = props.countries.find((c) => c.code === code) ?? props.countries[0];
  const placeholder = code === "SA" ? "05XXXXXXXX" : t("auth.phonePlaceholder");
  return (
    <div className="flex" dir="ltr">
      <div className="input relative flex w-auto shrink-0 items-center gap-1.5 rounded-e-none border-e-0 px-3 focus-within:border-[var(--brand)]">
        <span aria-hidden="true">{current?.flag}</span>
        <span className="num" style={{ color: "var(--muted)" }} aria-hidden="true">
          +{current?.dial}
        </span>
        <span aria-hidden="true" style={{ color: "var(--muted)" }}>
          ▾
        </span>
        <select
          name="country"
          value={code}
          onChange={(e) => setCode(e.target.value)}
          aria-label={t("auth.country")}
          className="absolute inset-0 cursor-pointer opacity-0"
        >
          {props.countries.map((c) => (
            <option key={c.code} value={c.code}>
              {`${c.flag} ${c.name} (+${c.dial})`}
            </option>
          ))}
        </select>
      </div>
      <input
        id={props.id}
        name={props.name}
        type={props.acceptsEmail ? "text" : "tel"}
        inputMode="tel"
        required
        autoComplete={props.autoComplete}
        className="input min-w-0 flex-1 rounded-s-none"
        placeholder={placeholder}
        aria-describedby={props.describedBy}
        aria-invalid={props.invalid || undefined}
      />
    </div>
  );
}
