"use client";

import { uploadPresigned } from "@vercel/blob/client";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { pdfUploaded } from "@/app/actions/order";
import { Icon } from "@/components/icons";
import { pdfPath } from "@/lib/book-pdf-path";
import { useT } from "@/lib/i18n/client";
import type { DeskBook } from "./OrderDesk";

export type PdfStatus = Record<string, { size: number; uploadedAt: string }>;

/** The books' PDFs in the private store: what is there, and a button to upload or replace each. */
export function BookFiles({ books, pdfs, connected }: { books: DeskBook[]; pdfs: PdfStatus; connected: boolean }) {
  const { t, locale } = useT();
  const router = useRouter();
  const [busy, setBusy] = useState<{ slug: string; p: number } | null>(null);
  const [failed, setFailed] = useState<string | null>(null);

  const send = async (slug: string, file: File) => {
    setFailed(null);
    setBusy({ slug, p: 0 });
    try {
      await uploadPresigned(pdfPath(slug), file, {
        access: "private",
        handleUploadUrl: "/admin/order/upload",
        contentType: "application/pdf",
        onUploadProgress: ({ percentage }) => setBusy({ slug, p: Math.round(percentage) }),
      });
      await pdfUploaded();
      router.refresh();
    } catch {
      setFailed(slug);
    } finally {
      setBusy(null);
    }
  };

  const date = (iso: string) => new Date(iso).toLocaleDateString(locale === "ar" ? "ar-SA-u-nu-latn-ca-gregory" : "en-GB", { day: "numeric", month: "short" });

  return (
    <section className="card p-4 sm:p-5">
      <h2 className="font-bold">{t("order.files")}</h2>
      <p className="mt-1 text-xs" style={{ color: "var(--muted)" }}>
        {connected ? t("order.filesHint") : t("order.filesOff")}
      </p>
      {connected && (
        <ul className="mt-3 grid gap-2">
          {books.map((b) => {
            const info = pdfs[b.slug];
            const mine = busy?.slug === b.slug;
            return (
              <li key={b.slug} className="flex items-center gap-2 text-sm">
                <span className="min-w-0 flex-1">
                  <span className="font-bold">{b.label}</span>{" "}
                  <span className="text-xs" style={{ color: failed === b.slug ? "var(--danger)" : info ? "var(--success)" : "var(--muted)" }}>
                    {mine
                      ? t("order.uploading", { p: busy.p })
                      : failed === b.slug
                        ? t("order.uploadError")
                        : info
                          ? t("order.uploaded", { size: (info.size / 1048576).toFixed(1), date: date(info.uploadedAt) })
                          : t("order.notUploaded")}
                  </span>
                </span>
                <label className={`btn btn-ghost shrink-0 cursor-pointer px-3 py-1.5 text-xs ${busy ? "pointer-events-none opacity-50" : ""}`}>
                  {info ? <Icon name="refresh" size={14} /> : null} {info ? t("order.replace") : t("order.upload")}
                  <input
                    type="file"
                    accept="application/pdf,.pdf"
                    className="sr-only"
                    disabled={!!busy}
                    onChange={(e) => {
                      const file = e.target.files?.[0];
                      e.target.value = "";
                      if (file) void send(b.slug, file);
                    }}
                  />
                </label>
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}
