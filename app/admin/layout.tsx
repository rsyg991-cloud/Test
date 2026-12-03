import type { Metadata } from "next";

export const metadata: Metadata = { robots: { index: false, follow: false } };

/** The owner's side of the site: subscribers and WhatsApp messages (lib/admin.ts). */
export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return <div className="min-h-dvh overflow-x-clip">{children}</div>;
}
