"use server";

import { after } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/db";
import { isCountry } from "@/lib/countries";
import { DEFAULT_COUNTRY, normalizePhone } from "@/lib/phone";
import { getT } from "@/lib/i18n/server";

export interface A1LeadState {
  ok?: boolean;
  name?: string;
  error?: string;
  field?: "name" | "phone" | "email" | "consent";
}

/** "tiktok", "ig_story" … from ?utm_source= or ?src=; anything else is dropped. */
const cleanSource = (v: FormDataEntryValue | null) => {
  const s = typeof v === "string" ? v.trim().toLowerCase() : "";
  return /^[a-z0-9_.-]{1,40}$/.test(s) ? s : null;
};

/**
 * Hands the lead to the n8n "Sample Request" webhook (A1_LEADS_WEBHOOK_URL) after the response is
 * sent, so a slow or broken webhook never blocks the learner. The row in A1Lead is the record either way.
 */
function forward(lead: { name: string; phone: string; email: string | null; consent: boolean; source: string | null; locale: string }) {
  const url = process.env.A1_LEADS_WEBHOOK_URL;
  if (!url) return;
  after(async () => {
    try {
      const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json", ...(process.env.N8N_WEBHOOK_SECRET ? { "X-BandUp-Secret": process.env.N8N_WEBHOOK_SECRET } : {}) },
        body: JSON.stringify({ ...lead, source: lead.source ?? "direct" }),
        signal: AbortSignal.timeout(8000),
      });
      if (!res.ok) console.error(`A1 lead webhook answered ${res.status}`);
    } catch (e) {
      console.error("A1 lead webhook failed:", e instanceof Error ? e.message : e);
    }
  });
}

/** The free-unit form on /a1: name, mobile, optional email and consent to messages. */
export async function requestA1Sample(_: A1LeadState, form: FormData): Promise<A1LeadState> {
  const { t, locale } = await getT();
  // Bots fill the hidden field; they get the same answer as everyone and nothing is saved.
  if (String(form.get("company") ?? "").trim()) return { ok: true };

  const c = form.get("country");
  const country = isCountry(c) ? c : DEFAULT_COUNTRY;
  const parsed = z
    .object({
      name: z.string().trim().min(1, t("errors.nameRequired")).max(60),
      phone: z.string().transform((v, ctx) => {
        const phone = normalizePhone(v, country);
        if (!phone) {
          ctx.addIssue({ code: z.ZodIssueCode.custom, message: t("errors.phoneInvalid") });
          return z.NEVER;
        }
        return phone;
      }),
      email: z.preprocess(
        (v) => (typeof v === "string" && v.trim() === "" ? undefined : v),
        z.string().trim().toLowerCase().email(t("errors.emailInvalid")).max(200).optional(),
      ),
      consent: z.literal("yes", { error: t("a1.form.consentRequired") }),
    })
    .safeParse({
      name: form.get("name") ?? "",
      phone: form.get("phone") ?? "",
      email: form.get("email") ?? undefined,
      consent: form.get("consent"),
    });
  if (!parsed.success) {
    const issue = parsed.error.issues[0];
    return { error: issue?.message ?? t("errors.invalid"), field: issue?.path[0] as A1LeadState["field"] };
  }

  const { name, phone, email } = parsed.data;
  const source = cleanSource(form.get("source"));
  const now = new Date();
  try {
    await prisma.a1Lead.upsert({
      where: { phone },
      create: { phone, name, email: email ?? null, consent: true, consentAt: now, source, locale },
      // Asking again: keep the first source and date, refresh the rest.
      update: { name, ...(email ? { email } : {}), consent: true, consentAt: now, locale },
    });
  } catch (e) {
    console.error("A1 lead not saved:", e instanceof Error ? e.message : e);
    return { error: t("a1.form.saveFailed") };
  }
  forward({ name, phone, email: email ?? null, consent: true, source, locale });
  return { ok: true, name };
}
