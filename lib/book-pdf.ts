import "server-only";
import { issueSignedToken, list, presignUrl } from "@vercel/blob";
import { unstable_cache } from "next/cache";
import { BOOK_SLUGS, type BookSlug } from "@/content/books";
import { pdfPath } from "@/lib/book-pdf-path";

/**
 * The books' PDF files, for learners who opened a book with its code. They live in a private
 * Vercel Blob store (balbal-book-pdfs, connected to the project as BLOB_READ_WRITE_TOKEN), never
 * in this repository: the repository is public. The owner uploads them on /admin/order; a learner
 * downloads through /download/<book>, which checks the book is theirs and hands out a link that
 * works for ten minutes.
 */
export const pdfStoreConnected = () => !!process.env.BLOB_READ_WRITE_TOKEN;

export interface PdfInfo {
  size: number;
  uploadedAt: string; // ISO
}

/** Which books have a PDF uploaded. Cached for a few minutes; an upload clears it (tag "book-pdfs"). */
export const uploadedPdfs = unstable_cache(
  async (): Promise<Partial<Record<BookSlug, PdfInfo>>> => {
    if (!pdfStoreConnected()) return {};
    const { blobs } = await list({ prefix: "books/" });
    const out: Partial<Record<BookSlug, PdfInfo>> = {};
    for (const slug of BOOK_SLUGS) {
      const b = blobs.find((x) => x.pathname === pdfPath(slug));
      if (b) out[slug] = { size: b.size, uploadedAt: new Date(b.uploadedAt).toISOString() };
    }
    return out;
  },
  ["book-pdfs"],
  { revalidate: 300, tags: ["book-pdfs"] },
);

/** A link to the book's PDF that stops working after ten minutes. */
export async function pdfDownloadUrl(slug: BookSlug): Promise<string> {
  const pathname = pdfPath(slug);
  const validUntil = Date.now() + 10 * 60_000;
  const token = await issueSignedToken({ pathname, operations: ["get"], validUntil });
  const { presignedUrl } = await presignUrl(token, { operation: "get", pathname, access: "private", validUntil });
  return presignedUrl;
}

/** As uploadedPdfs, but nothing when the store can't be reached (the page still opens). */
export const pdfsOnSite = (): Promise<Partial<Record<BookSlug, PdfInfo>>> => uploadedPdfs().catch(() => ({}));
