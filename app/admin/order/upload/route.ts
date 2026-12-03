import { issueSignedToken } from "@vercel/blob";
import { handleUploadPresigned, type HandleUploadPresignedBody } from "@vercel/blob/client";
import { NextResponse } from "next/server";
import { BOOK_SLUGS } from "@/content/books";
import { isAdmin } from "@/lib/admin";
import { pdfPath } from "@/lib/book-pdf-path";

const PATHS = new Set(BOOK_SLUGS.map(pdfPath));

/**
 * Gives the owner's browser a one-off link to upload a book's PDF straight to the private store
 * (files are too big to pass through the site). Only for the dashboard, only for the books' own
 * file names, only PDFs.
 */
export async function POST(request: Request) {
  const body = (await request.json()) as HandleUploadPresignedBody;
  try {
    const result = await handleUploadPresigned({
      body,
      request,
      getSignedToken: async (pathname) => {
        if (!(await isAdmin())) throw new Error("Not signed in to the dashboard.");
        if (!PATHS.has(pathname)) throw new Error("Not a book file.");
        const limits = { allowedContentTypes: ["application/pdf"], maximumSizeInBytes: 100 * 1024 * 1024 };
        const token = await issueSignedToken({ pathname, operations: ["put"], validUntil: Date.now() + 15 * 60_000, ...limits });
        return { token, urlOptions: { ...limits, allowOverwrite: true, addRandomSuffix: false } };
      },
    });
    return NextResponse.json(result);
  } catch (e) {
    return NextResponse.json({ error: e instanceof Error ? e.message : "Upload failed" }, { status: 400 });
  }
}
