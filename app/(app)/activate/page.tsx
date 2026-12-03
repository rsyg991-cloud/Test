import type { Metadata } from "next";
import { PageHeader } from "@/components/ui";
import { Icon } from "@/components/icons";
import { requireUser } from "@/lib/auth";
import { buyLink } from "@/lib/buy";
import { getT } from "@/lib/i18n/server";
import { ActivateForm } from "./ActivateForm";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("meta.activate") };
}

export default async function ActivatePage() {
  await requireUser("/activate");
  const { t } = await getT();
  return (
    <div className="max-w-md">
      <PageHeader eyebrow={t("activate.eyebrow")} title={t("activate.title")} subtitle={t("activate.subtitle")} />
      <div className="card p-6">
        <ActivateForm />
      </div>
      <ol className="mt-6 space-y-2 text-sm" style={{ color: "var(--muted)" }}>
        <li>1. {t("activate.step1")}</li>
        <li>2. {t("activate.step2")}</li>
        <li>3. {t("activate.step3")}</li>
      </ol>
      <p className="mt-6 text-sm">
        <span style={{ color: "var(--muted)" }}>{t("activate.noCode")}</span>{" "}
        <a href={buyLink(t("buy.message"))} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1.5 font-bold" style={{ color: "var(--brand)" }}>
          <Icon name="chat" size={16} /> {t("activate.buy")}
        </a>
      </p>
    </div>
  );
}
