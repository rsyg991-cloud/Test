import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { AudioPlayer } from "@/components/a1/AudioPlayer";
import { Icon } from "@/components/icons";
import { BOOK_AUDIO } from "@/content/books";
import { getT } from "@/lib/i18n/server";

type Props = { params: Promise<{ book: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const data = BOOK_AUDIO[(await params).book];
  if (!data) return {};
  const { t } = await getT();
  return { title: { absolute: t("books.metaTitle", { title: data.book.title }) } };
}

/**
 * Every recording of one book. Its QR codes open /books/<slug>#<track id> (books/build_*.py),
 * so each card carries the track id as its anchor and is outlined when it is the target.
 */
export default async function BookAudio({ params }: Props) {
  const data = BOOK_AUDIO[(await params).book];
  if (!data) notFound();
  const { t } = await getT();
  const { book, tracks } = data;

  return (
    <main className="mx-auto max-w-3xl px-4 pb-16 pt-4 sm:px-6">
      <div className="eyebrow mb-3">{t("books.eyebrow", { level: book.level })}</div>
      <h1 className="font-display text-4xl sm:text-5xl" lang="en" dir="ltr">
        <span className="hl">{book.title}</span>
      </h1>
      <p className="ar mt-2 text-xl font-bold" lang="ar" dir="rtl" style={{ color: "var(--muted)" }}>
        {book.titleAr}
      </p>
      <p className="mt-3 text-lg" style={{ color: "var(--muted)" }}>
        {t("books.intro")}
      </p>

      <nav aria-label={t("books.jump")} className="mt-6">
        <div className="mb-2 text-sm font-bold">
          {t("books.jump")} <span className="font-normal" style={{ color: "var(--muted)" }}>· {t("books.trackCount", { n: tracks.length })}</span>
        </div>
        <ul className="flex flex-wrap gap-1.5" dir="ltr">
          {tracks.map((tr) => (
            <li key={tr.id}>
              <a href={`#${tr.id}`} className="num inline-block rounded-[6px] border px-2 py-1 text-xs font-bold" style={{ borderColor: "var(--line)", background: "var(--surface)", color: "var(--ink)" }}>
                {tr.id}
              </a>
            </li>
          ))}
        </ul>
      </nav>

      <ol className="mt-8 space-y-4">
        {tracks.map((tr) => (
          <li key={tr.id} id={tr.id} className="card scroll-mt-6 p-4 transition-shadow target:shadow-[0_0_0_3px_var(--listening)] sm:p-5">
            <div className="flex items-start gap-3">
              <span className="num shrink-0 rounded-[6px] px-2 py-1 text-sm font-bold" style={{ background: "var(--listening)", color: "var(--on-skill)" }}>
                ♪ {tr.id}
              </span>
              <div className="min-w-0">
                <h2 className="text-lg font-bold leading-snug" lang="en" dir="ltr">
                  {tr.title}
                </h2>
                <p className="ar text-sm" lang="ar" dir="rtl" style={{ color: "var(--muted)" }}>
                  {tr.titleAr}
                </p>
              </div>
            </div>

            <div className="mt-4">
              <AudioPlayer src={tr.src} title={t("a1.audio.track", { id: tr.id })} duration={tr.duration} />
            </div>

            <details className="mt-4 border-t pt-3" style={{ borderColor: "var(--line)" }}>
              <summary className="flex cursor-pointer list-none items-center gap-2 text-sm font-bold" style={{ color: "var(--brand)" }}>
                <Icon name="eye" size={16} /> {t("a1.audio.script")}
              </summary>
              <div lang="en" dir="ltr" className="mt-3 space-y-4 text-[15px]">
                {tr.sections.map((s) => (
                  <section key={s.heading}>
                    <h3 className="eyebrow mb-1.5">{s.heading}</h3>
                    <div className={`grid gap-x-3 gap-y-1 ${s.lines.some((l) => l.speaker) ? "grid-cols-[2rem_1fr]" : "grid-cols-1"}`}>
                      {s.lines.map((l, i) =>
                        l.speaker ? (
                          <div key={i} className="contents">
                            <span className="num pt-0.5 text-xs font-bold" style={{ color: "var(--brand)" }}>
                              {l.speaker}
                            </span>
                            <span>{l.text}</span>
                          </div>
                        ) : (
                          <span key={i}>
                            {l.text}
                            {l.repeat > 1 && (
                              <span className="ms-2 text-xs" style={{ color: "var(--muted)" }}>
                                ×{l.repeat}
                              </span>
                            )}
                          </span>
                        ),
                      )}
                    </div>
                  </section>
                ))}
              </div>
              <a href={tr.src} download className="mt-3 inline-flex items-center gap-1.5 text-sm font-bold underline" style={{ color: "var(--brand)" }}>
                {t("a1.audio.download")} <span className="num">{tr.id}.mp3</span>
              </a>
            </details>
          </li>
        ))}
      </ol>
    </main>
  );
}
