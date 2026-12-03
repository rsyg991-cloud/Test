"use server";

import { redirect } from "next/navigation";
import { adminEnabled, endAdminSession, passwordMatches, startAdminSession } from "@/lib/admin";
import { getT } from "@/lib/i18n/server";

export interface AdminLoginState {
  error?: string;
}

export async function adminLogin(_: AdminLoginState, form: FormData): Promise<AdminLoginState> {
  const { t } = await getT();
  if (!adminEnabled()) return { error: t("admin.disabled") };
  if (!passwordMatches(String(form.get("password") ?? ""))) {
    await new Promise((r) => setTimeout(r, 1000)); // slows down guessing
    return { error: t("admin.wrongPassword") };
  }
  await startAdminSession();
  redirect("/admin");
}

export async function adminLogout() {
  await endAdminSession();
  redirect("/admin/login");
}
