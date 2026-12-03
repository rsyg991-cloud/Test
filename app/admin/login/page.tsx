import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import { adminEnabled, isAdmin } from "@/lib/admin";
import { getT } from "@/lib/i18n/server";
import { AdminLoginForm } from "./AdminLoginForm";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("admin.loginTitle") };
}

export default async function AdminLoginPage() {
  if (await isAdmin()) redirect("/admin");
  const { t } = await getT();
  return (
    <>
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <LanguageSwitch />
      </header>
      <main className="mx-auto max-w-sm px-4 pb-20 pt-10">
        <div className="eyebrow mb-2">{t("admin.eyebrow")}</div>
        <h1 className="font-display text-4xl">{t("admin.loginTitle")}</h1>
        <div className="card mt-6 p-6">
          {adminEnabled() ? (
            <AdminLoginForm />
          ) : (
            <p className="text-sm" style={{ color: "var(--muted)" }}>
              {t("admin.disabled")}
            </p>
          )}
        </div>
      </main>
    </>
  );
}
