import { NextResponse, type NextRequest } from "next/server";
import { hasBook } from "@/lib/access";
import { getCurrentUser } from "@/lib/auth";
import { pdfDownloadUrl, pdfsOnSite } from "@/lib/book-pdf";
import { isBookSlug } from "@/lib/books";

export const dynamic = "force-dynamic";

/** A learner's own book as a PDF: only for a book opened on their account. */
export async function GET(request: NextRequest, { params }: { params: Promise<{ book: string }> }) {
  const { book } = await params;
  if (!isBookSlug(book)) return new NextResponse("Not found", { status: 404 });
  const to = (path: string) => NextResponse.redirect(new URL(path, request.url), { status: 303, headers: { "Cache-Control": "no-store" } });

  const user = await getCurrentUser();
  if (!user) return to(`/login?next=${encodeURIComponent(`/download/${book}`)}`);
  if (!(await hasBook(user.id, book))) return to(`/books/${book}`);
  if (!(await pdfsOnSite())[book]) return to(`/books/${book}?pdf=soon`);

  return NextResponse.redirect(await pdfDownloadUrl(book), { status: 303, headers: { "Cache-Control": "no-store" } });
}
