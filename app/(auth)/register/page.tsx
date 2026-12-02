import type { Metadata } from "next";
import { countryOptions } from "@/lib/countries";
import { getCurrentUser, safeNext } from "@/lib/auth";
import { getT } from "@/lib/i18n/server";
import { redirect } from "next/navigation";
import { AuthForm } from "../AuthForm";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("meta.register") };
}

export default async function RegisterPage({ searchParams }: { searchParams: Promise<{ next?: string }> }) {
  const { t, locale } = await getT();
  const { next } = await searchParams;
  if (await getCurrentUser()) redirect(safeNext(next));
  return (
    <>
      <h1 className="font-display text-4xl">{t("auth.registerTitle")}</h1>
      <p className="mb-8 mt-2" style={{ color: "var(--muted)" }}>
        {t("auth.registerSubtitle")}
      </p>
      <AuthForm mode="register" countries={countryOptions(locale)} next={next} />
    </>
  );
}
