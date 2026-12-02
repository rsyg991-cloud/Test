import type { Metadata } from "next";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { UnitCards } from "@/components/books/Cards";
import { ListenTracks } from "@/components/books/ListenTracks";
import { GrammarPractice, MeaningQuiz } from "@/components/books/Practice";
import { WordList, type WordRow } from "@/components/books/WordList";
import { Icon } from "@/components/icons";
import { hasBook } from "@/lib/access";
import { requireUser } from "@/lib/auth";
import { getBook, getUnit, isBookSlug, lineKey, unitClips, unitTracks } from "@/lib/books";
import { prisma } from "@/lib/db";
import { getT } from "@/lib/i18n/server";

const TABS = [
  { id: "words", icon: "book" },
  { id: "listen", icon: "headphones" },
  { id: "practice", icon: "bolt" },
  { id: "cards", icon: "cards" },
] as const;
type Tab = (typeof TABS)[number]["id"];

type Params = { params: Promise<{ book: string; unit: string }>; searchParams: Promise<{ tab?: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { book, unit } = await params;
  if (!isBookSlug(book)) return {};
  const u = getUnit(book, unit);
  const { locale } = await getT();
  return u ? { title: locale === "ar" ? u.titleAr : u.title } : {};
}

export default async function UnitPage({ params, searchParams }: Params) {
  const { book, unit: unitId } = await params;
  if (!isBookSlug(book)) notFound();
  const unit = getUnit(book, unitId);
  if (!unit) notFound();
  const user = await requireUser(`/books/${book}/${unitId}`);
  if (!(await hasBook(user.id, book))) redirect(`/books/${book}`);

  const { t, locale } = await getT();
  const { tab: tabParam } = await searchParams;
  const hasWords = unit.words.length > 0;
  const tabs = TABS.filter((x) => hasWords || x.id === "listen" || (x.id === "practice" && !!unit.grammar));
  const tab: Tab = tabs.some((x) => x.id === tabParam) ? (tabParam as Tab) : tabs[0].id;

  const { book: info, units } = getBook(book);
  const at = units.findIndex((u) => u.id === unit.id);
  const prev = units[at - 1];
  const next = units[at + 1];
  const clips = unitClips(book, unit);
  const clip = (text: string | null) => (text ? clips[lineKey(text)] : undefined);
  const label = info.n ? t("book.number", { n: info.n, level: info.level }) : t("book.a0");

  let body: React.ReactNode = null;
  if (tab === "words") {
    const rows: WordRow[] = unit.words.map((w) => ({ ...w, clip: clip(w.en), exClip: clip(w.ex) }));
    body = <WordList words={rows} />;
  } else if (tab === "listen") {
    body = <ListenTracks tracks={unitTracks(book, unit)} />;
  } else if (tab === "practice") {
    const quiz = unit.words.filter((w) => w.ar).map((w) => ({ en: w.en, ar: w.ar as string, clip: clip(w.en) }));
    body = (
      <div className="space-y-5">
        {new Set(quiz.map((q) => q.ar)).size >= 4 && <MeaningQuiz words={quiz} />}
        {unit.grammar && unit.grammar.practice.length > 0 && <GrammarPractice title={unit.grammar.title} items={unit.grammar.practice} />}
      </div>
    );
  } else {
    const [inCards, due] = await Promise.all([
      prisma.vocabCard.count({ where: { userId: user.id, book, unit: unit.id } }),
      prisma.vocabCard.count({ where: { userId: user.id, book, unit: unit.id, due: { lte: new Date() } } }),
    ]);
    body = <UnitCards book={book} unit={unit.id} words={unit.words.length} inCards={inCards} due={due} />;
  }

  return (
    <>
      <Link href={`/books/${book}`} className="mb-4 inline-flex items-center gap-1.5 text-sm font-bold" style={{ color: "var(--muted)" }}>
        <Icon name="back" size={16} /> {label} · {locale === "ar" ? info.titleAr : info.title}
      </Link>
      <div className="mb-6 flex items-center gap-4">
        <span className="grid size-14 shrink-0 place-items-center rounded-[10px] text-3xl" style={{ background: "var(--surface-2)" }} aria-hidden="true">
          {unit.icon}
        </span>
        <div className="min-w-0">
          {unit.n != null && <div className="eyebrow">{t("book.unit", { n: unit.n })}</div>}
          <h1 className="font-display text-3xl sm:text-4xl">{locale === "ar" ? unit.titleAr : unit.title}</h1>
        </div>
      </div>

      <nav className="sticky top-[57px] z-20 -mx-4 mb-6 flex gap-1 overflow-x-auto border-b px-4 lg:top-0" style={{ borderColor: "var(--line)", background: "var(--bg)" }} aria-label={t("unit.sections")}>
        {tabs.map((x) => (
          <Link
            key={x.id}
            href={`/books/${book}/${unit.id}?tab=${x.id}`}
            aria-current={tab === x.id ? "page" : undefined}
            className="flex shrink-0 items-center gap-1.5 border-b-2 px-3 py-3 text-sm font-bold"
            style={{ borderColor: tab === x.id ? "var(--brand)" : "transparent", color: tab === x.id ? "var(--brand)" : "var(--muted)" }}
          >
            <Icon name={x.icon} size={17} /> {t(`unit.tabs.${x.id}`)}
          </Link>
        ))}
      </nav>

      {body}

      <div className="mt-10 flex flex-wrap justify-between gap-3">
        {prev ? (
          <Link href={`/books/${book}/${prev.id}?tab=${tab}`} className="btn btn-ghost">
            <Icon name="back" size={18} /> {locale === "ar" ? prev.titleAr : prev.title}
          </Link>
        ) : (
          <span />
        )}
        {next && (
          <Link href={`/books/${book}/${next.id}?tab=${tab}`} className="btn btn-ghost">
            {locale === "ar" ? next.titleAr : next.title} <Icon name="arrow" size={18} />
          </Link>
        )}
      </div>
    </>
  );
}
