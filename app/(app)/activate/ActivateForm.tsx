"use client";

import { useActionState } from "react";
import { activate, type RedeemState } from "@/app/actions/books";
import { Icon } from "@/components/icons";
import { useT } from "@/lib/i18n/client";

export function ActivateForm() {
  const { t } = useT();
  const [state, action, pending] = useActionState<RedeemState, FormData>(activate, {});
  return (
    <form action={action} className="space-y-4">
      <div>
        <label htmlFor="code" className="mb-1.5 block text-sm font-bold">
          {t("activate.label")}
        </label>
        <input
          id="code"
          name="code"
          required
          autoComplete="off"
          autoCapitalize="characters"
          spellCheck={false}
          className="input num text-center text-xl tracking-[0.15em]"
          placeholder="B3-XXXX-XXXX"
          dir="ltr"
          aria-describedby="code-hint"
        />
        <p id="code-hint" className="mt-1.5 text-xs" style={{ color: "var(--muted)" }}>
          {t("activate.hint")}
        </p>
      </div>
      {state.error && (
        <p role="alert" className="rounded-md p-3 text-sm font-semibold" style={{ background: "color-mix(in srgb, var(--danger) 10%, transparent)", color: "var(--danger)" }}>
          {state.error}
        </p>
      )}
      <button className="btn btn-primary w-full py-3" disabled={pending}>
        {pending ? t("common.pleaseWait") : t("activate.submit")} {!pending && <Icon name="arrow" size={18} />}
      </button>
    </form>
  );
}
