"use client";

import Link from "next/link";
import { useActionState, useEffect, useState } from "react";
import { login, register, type AuthState } from "@/app/actions/auth";
import { PhoneField } from "@/components/PhoneField";
import type { CountryOption } from "@/lib/countries";
import { useT } from "@/lib/i18n/client";

export function AuthForm({ mode, countries, next }: { mode: "login" | "register"; countries: CountryOption[]; next?: string }) {
  const { t } = useT();
  const [state, action, pending] = useActionState<AuthState, FormData>(mode === "login" ? login : register, {});
  // A QR code opens /books/<book>#<track>; the browser keeps the "#…" through the redirect to this
  // page, but the server never sees it, so it is sent along with the form.
  const [hash, setHash] = useState("");
  useEffect(() => setHash(window.location.hash), []);
  const keep = next ? `?next=${encodeURIComponent(next)}` : "";
  return (
    <form action={action} className="space-y-4">
      {next && <input type="hidden" name="next" value={next} />}
      <input type="hidden" name="hash" value={hash} />
      {mode === "register" && (
        <div>
          <label htmlFor="name" className="mb-1.5 block text-sm font-bold">
            {t("auth.firstName")}
          </label>
          <input id="name" name="name" required autoComplete="given-name" className="input" placeholder={t("auth.namePlaceholder")} />
        </div>
      )}
      {mode === "register" ? (
        <>
          <div>
            <label htmlFor="phone" className="mb-1.5 block text-sm font-bold">
              {t("auth.phone")}
            </label>
            <PhoneField id="phone" name="phone" countries={countries} autoComplete="tel-national" />
          </div>
          <div>
            <label htmlFor="email" className="mb-1.5 block text-sm font-bold">
              {t("auth.emailOptional")}
            </label>
            <input id="email" name="email" type="email" autoComplete="email" className="input" placeholder="you@example.com" dir="ltr" />
          </div>
        </>
      ) : (
        <div>
          <label htmlFor="identifier" className="mb-1.5 block text-sm font-bold">
            {t("auth.phone")}
          </label>
          <PhoneField id="identifier" name="identifier" countries={countries} autoComplete="username" describedBy="identifier-hint" acceptsEmail />
          <p id="identifier-hint" className="mt-1.5 text-xs" style={{ color: "var(--muted)" }}>
            {t("auth.loginEmailHint")}
          </p>
        </div>
      )}
      <div>
        <label htmlFor="password" className="mb-1.5 block text-sm font-bold">
          {t("auth.password")}
        </label>
        <input
          id="password"
          name="password"
          type="password"
          required
          minLength={mode === "register" ? 8 : undefined}
          autoComplete={mode === "register" ? "new-password" : "current-password"}
          className="input"
          placeholder={mode === "register" ? t("auth.passwordHint") : ""}
        />
      </div>
      {state.error && (
        <p role="alert" className="rounded-md p-3 text-sm font-semibold" style={{ background: "color-mix(in srgb, var(--danger) 10%, transparent)", color: "var(--danger)" }}>
          {state.error}
        </p>
      )}
      <button className="btn btn-primary w-full py-3" disabled={pending}>
        {pending ? t("common.pleaseWait") : mode === "login" ? t("auth.login") : t("auth.register")}
      </button>
      <p className="text-center text-sm" style={{ color: "var(--muted)" }}>
        {mode === "login" ? (
          <>
            {t("auth.newHere")}{" "}
            <Link href={`/register${keep}${hash}`} className="font-bold underline" style={{ color: "var(--brand)" }}>
              {t("auth.createAccount")}
            </Link>
          </>
        ) : (
          <>
            {t("auth.haveAccount")}{" "}
            <Link href={`/login${keep}${hash}`} className="font-bold underline" style={{ color: "var(--brand)" }}>
              {t("auth.login")}
            </Link>
          </>
        )}
      </p>
    </form>
  );
}
