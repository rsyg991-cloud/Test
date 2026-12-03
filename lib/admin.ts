import "server-only";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { createHash, createHmac, timingSafeEqual } from "node:crypto";

/**
 * The owner's dashboard (/admin) has its own password, ADMIN_PASSWORD (a sensitive variable on
 * Vercel), separate from learners' accounts: sign-up does not verify phone numbers, so being "the
 * owner's number" proves nothing. Without ADMIN_PASSWORD the dashboard stays shut.
 *
 * The cookie holds an expiry and an HMAC of it keyed by the password, so changing the password
 * signs everyone out.
 */
export const ADMIN_COOKIE = "balbal_admin";
const DAYS = 14;

const password = () => (process.env.ADMIN_PASSWORD ?? "").trim();
export const adminEnabled = () => password().length >= 10;

const sign = (exp: number) => createHmac("sha256", `balbal-admin:${password()}`).update(String(exp)).digest("base64url");
const sha = (s: string) => createHash("sha256").update(s).digest();

export function passwordMatches(input: string): boolean {
  if (!adminEnabled()) return false;
  return timingSafeEqual(sha(input.trim()), sha(password()));
}

export async function startAdminSession() {
  const exp = Date.now() + DAYS * 86_400_000;
  (await cookies()).set(ADMIN_COOKIE, `${exp}.${sign(exp)}`, {
    httpOnly: true,
    sameSite: "strict",
    secure: process.env.NODE_ENV === "production",
    path: "/admin",
    expires: new Date(exp),
  });
}

export async function endAdminSession() {
  (await cookies()).delete({ name: ADMIN_COOKIE, path: "/admin" });
}

export async function isAdmin(): Promise<boolean> {
  if (!adminEnabled()) return false;
  const value = (await cookies()).get(ADMIN_COOKIE)?.value ?? "";
  const [expText, mac] = value.split(".");
  const exp = Number(expText);
  if (!exp || !mac || exp < Date.now()) return false;
  const want = Buffer.from(sign(exp));
  const got = Buffer.from(mac);
  return want.length === got.length && timingSafeEqual(want, got);
}

export async function requireAdmin() {
  if (!(await isAdmin())) redirect("/admin/login");
}
