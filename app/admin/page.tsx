import type { Metadata } from "next";
import Link from "next/link";
import { adminLogout } from "@/app/actions/admin";
import { Icon } from "@/components/icons";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import { BOOK_CONTENT, BOOK_SLUGS, type BookSlug } from "@/content/books";
import { requireAdmin } from "@/lib/admin";
import type { Subscriber } from "@/lib/admin-shared";
import { isBookSlug } from "@/lib/books";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";
import { Dashboard, type BookOption } from "./Dashboard";

export const dynamic = "force-dynamic";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: t("admin.title") };
}

export default async function AdminPage() {
  await requireAdmin();
  const { t, locale, number } = await getT();

  const [users, codes] = await Promise.all([
    prisma.user.findMany({
      orderBy: { createdAt: "desc" },
      select: { id: true, name: true, phone: true, email: true, createdAt: true, lastActiveDay: true, books: { select: { book: true } } },
    }),
    prisma.activationCode.findMany({ select: { books: true, userId: true } }),
  ]);

  const subscribers: Subscriber[] = users.map((u) => ({
    id: u.id,
    name: u.name,
    phone: u.phone,
    email: u.email,
    books: BOOK_SLUGS.filter((slug) => u.books.some((b) => b.book === slug)),
    joined: u.createdAt.toISOString(),
    lastActive: u.lastActiveDay,
  }));

  // Codes still to sell, per book (a bundle code counts under each of its books).
  const unused = Object.fromEntries(BOOK_SLUGS.map((s) => [s, 0])) as Record<BookSlug, number>;
  for (const c of codes) if (!c.userId) for (const b of c.books) if (isBookSlug(b)) unused[b] += 1;

  const books: BookOption[] = BOOK_SLUGS.map((slug) => {
    const info = BOOK_CONTENT[slug].book;
    return {
      slug,
      label: info.n ? t("book.number", { n: info.n, level: info.level }) : t("book.a0"),
      title: locale === "ar" ? info.titleAr : info.title,
      owners: subscribers.filter((s) => s.books.includes(slug)).length,
      unused: unused[slug],
    };
  });

  const stats = [
    { label: t("admin.statSubscribers"), value: number(subscribers.length) },
    { label: t("admin.statWithBook"), value: number(subscribers.filter((s) => s.books.length).length) },
    { label: t("admin.statRedeemed"), value: `${number(codes.filter((c) => c.userId).length)}/${number(codes.length)}` },
  ];

  return (
    <>
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <div className="flex items-center gap-2">
          <Link href="/admin/order" className="btn btn-primary px-3 py-2 text-sm">
            <Icon name="chat" size={16} /> {t("order.link")}
          </Link>
          <LanguageSwitch />
          <form action={adminLogout}>
            <button className="btn btn-ghost px-3 py-2 text-sm" aria-label={t("common.logOut")}>
              <Icon name="logout" size={16} />
            </button>
          </form>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-4 pb-20 pt-2 sm:px-6">
        <div className="eyebrow mb-2">{t("admin.eyebrow")}</div>
        <h1 className="font-display text-4xl sm:text-5xl">{t("admin.title")}</h1>
        <dl className="mt-6 grid grid-cols-3 gap-3">
          {stats.map((s) => (
            <div key={s.label} className="card p-4">
              <dt className="text-xs font-bold sm:text-sm" style={{ color: "var(--muted)" }}>
                {s.label}
              </dt>
              <dd className="num mt-1 text-xl font-bold sm:text-3xl">{s.value}</dd>
            </div>
          ))}
        </dl>
        <Dashboard subscribers={subscribers} books={books} />
      </main>
    </>
  );
}
