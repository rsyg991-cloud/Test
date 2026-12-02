import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { AudioPlayer } from "@/components/a1/AudioPlayer";
import { Icon } from "@/components/icons";
import { A1_UNITS } from "@/content/a1";
import { getT } from "@/lib/i18n/server";

type Props = { params: Promise<{ unit: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const data = A1_UNITS[(await params).unit];
  if (!data) return {};
  const { t } = await getT();
  return { title: { absolute: `${t("a1.meta.audioTitle", { n: data.unit.number })} · Balbal` } };
}

/**
 * Every recording of one unit. The book's QR codes open /a1/<unit>#<track id> (scripts/a1/build.py),
 * so each track's card carries its id as the anchor and lights up when it is the target.
 */
export default async function A1UnitAudio({ params }: Props) {
  const data = A1_UNITS[(await params).unit];
  if (!data) notFound();
  const { t, rich, locale } = await getT();
  const { unit, tracks } = data;
  const n = unit.number;

  return (
    <main className="mx-auto max-w-3xl px-4 pb-16 pt-4 sm:px-6">
      <div className="eyebrow mb-3">{t("a1.audio.eyebrow", { n })}</div>
      <h1 className="font-display text-4xl sm:text-5xl">{rich("a1.audio.title", { n })}</h1>
      <p className="mt-2 text-xl font-bold" lang="en" dir="ltr">
        {unit.title} <span className="ar ms-2 font-bold" lang="ar" dir="rtl" style={{ color: "var(--muted)" }}>{unit.titleAr}</span>
      </p>
      <p className="mt-3 text-lg" style={{ color: "var(--muted)" }}>
        {t("a1.audio.intro")}
      </p>

      <ol className="mt-8 space-y-4">
        {tracks.map((tr) => {
          const exercises = tr.usedIn.filter((u) => u.id);
          return (
            <li
              key={tr.id}
              id={tr.id}
              className="card scroll-mt-6 p-4 transition-shadow target:shadow-[0_0_0_3px_var(--listening)] sm:p-5"
            >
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

              {exercises.length > 0 && (
                <div className="mt-4 text-sm">
                  <span className="font-bold">{t("a1.audio.usedIn")}: </span>
                  {exercises.map((u, i) => (
                    <span key={u.id} style={{ color: "var(--muted)" }}>
                      {i > 0 && " · "}
                      {t("a1.audio.where", { session: u.session, id: u.id! })}
                    </span>
                  ))}
                </div>
              )}

              <details className="group mt-3 border-t pt-3" style={{ borderColor: "var(--line)" }}>
                <summary className="flex cursor-pointer list-none items-center gap-2 text-sm font-bold" style={{ color: "var(--brand)" }}>
                  <Icon name="eye" size={16} /> {t("a1.audio.script")}
                  <span className="font-normal" style={{ color: "var(--muted)" }}>
                    · {t("a1.audio.scriptHint")}
                  </span>
                </summary>
                {tr.repeat > 1 && (
                  <p className="mt-3 text-sm" style={{ color: "var(--muted)" }}>
                    {t("a1.audio.repeatNote")}
                  </p>
                )}
                <div lang="en" dir="ltr" className={`mt-3 grid gap-x-3 gap-y-1.5 text-[15px] ${tr.lines.some((l) => l.speaker) ? "grid-cols-[5.5rem_1fr]" : "grid-cols-1"}`}>
                  {tr.lines.map((l, i) =>
                    l.speaker ? (
                      <div key={i} className="contents">
                        <span className="num pt-0.5 text-xs font-bold" style={{ color: "var(--brand)" }}>
                          {l.speaker}
                        </span>
                        <span>{l.text}</span>
                      </div>
                    ) : (
                      <span key={i}>{l.text}</span>
                    ),
                  )}
                </div>
                <a href={tr.src} download className="mt-3 inline-flex items-center gap-1.5 text-sm font-bold underline" style={{ color: "var(--brand)" }}>
                  {t("a1.audio.download")} <span className="num">{tr.id}.mp3</span>
                </a>
              </details>
            </li>
          );
        })}
      </ol>

      <Link href="/a1#get" className="btn btn-marker mt-10 w-full py-3.5 text-base sm:w-auto" lang={locale}>
        {t("a1.audio.getBook")} <Icon name="arrow" size={18} />
      </Link>
    </main>
  );
}
