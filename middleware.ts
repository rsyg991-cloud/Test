import { NextResponse, type NextRequest } from "next/server";
import { isFreeAudio } from "@/content/free-audio";

/**
 * The companion pages need an account. A signed-out visitor (often someone who just scanned a QR
 * code in their book) goes to the login page and comes back after. The browser keeps the QR code's
 * "#track" through this redirect; the login form sends it on (app/(auth)/AuthForm.tsx).
 * This only checks that a session cookie exists; each page still checks the session itself.
 */
const SESSION_COOKIE = "bandup_session"; // lib/auth.ts (lib/auth is server-only, so not imported here)

export function middleware(req: NextRequest) {
  if (req.cookies.get(SESSION_COOKIE)?.value) return NextResponse.next();
  // The free samples on the public learning pages (content/free-audio.ts).
  if (isFreeAudio(req.nextUrl.pathname)) return NextResponse.next();
  const url = req.nextUrl.clone();
  url.pathname = "/login";
  url.search = `?next=${encodeURIComponent(req.nextUrl.pathname + req.nextUrl.search)}`;
  return NextResponse.redirect(url);
}

export const config = { matcher: ["/library", "/activate", "/review", "/books/:path*"] };
