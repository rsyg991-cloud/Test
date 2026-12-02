import type { Metadata } from "next";
import { BrandMark } from "@/components/Logo";
import { Icon } from "@/components/icons";
import { A1_SAMPLE_PDF, A1_UNITS } from "@/content/a1";
import { countryOptions } from "@/lib/countries";
import { getT } from "@/lib/i18n/server";
import { LeadForm } from "./LeadForm";

export async function generateMetadata(): Promise<Metadata> {
  const { t } = await getT();
  return { title: { absolute: `${t("a1.meta.title")} · Balbal` }, description: t("a1.meta.description") };
}

const CHIPS = ["units", "reviews", "qr", "key", "cards"] as const;
const STEPS = [
  ["daily", "calendar"],
  ["arabic", "book"],
  ["audio", "headphones"],
  ["check", "check"],
] as const;

/** The book's cover, drawn with the site's own tokens (it is the same design as the printed cover). */
function Cover() {
  return (
    <div lang="en" dir="ltr" className="relative mx-auto aspect-[210/297] w-full max-w-[340px] overflow-hidden rounded-[10px] border" style={{ borderColor: "var(--line)", background: "var(--bg)", boxShadow: "var(--shadow)" }}>
      <div className="ruled absolute inset-x-0 top-0 h-[57%]" style={{ background: "var(--surface)" }} />
      <div className="relative flex h-full flex-col p-[9%]">
        <BrandMark size={40} />
        <div className="num mt-[22%] text-sm font-bold" style={{ color: "var(--brand)" }}>
          A1 · Beginner
        </div>
        <div className="font-display mt-2 text-[2.1rem] leading-[1.02]">
          English from <span className="hl">zero</span>.
        </div>
        <div className="ar font-display mt-3 text-right text-2xl" lang="ar" dir="rtl">
          الإنجليزي من الصفر
        </div>
        <p className="mt-[14%] text-[13px] leading-snug" style={{ color: "var(--muted)" }}>
          A complete beginner course in one book: a daily plan, Arabic explanations and audio for every dialogue.
        </p>
        <div className="mt-auto flex flex-wrap gap-1.5 text-[10px] font-bold" style={{ color: "var(--muted)" }}>
          {["13 units", "Audio by QR", "Answer key"].map((c) => (
            <span key={c} className="rounded-[6px] border px-1.5 py-0.5" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
              {c}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
}

export default async function A1Landing({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const { t, rich, locale } = await getT();
  const sp = await searchParams;
  const first = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
  const source = first(sp.utm_source) ?? first(sp.src) ?? "";
  const { unit, tracks } = A1_UNITS.u1;
  const ar = locale === "ar";

  return (
    <main>
      {/* Hero */}
      <section className="mx-auto grid max-w-6xl items-center gap-12 px-4 pb-16 pt-6 sm:px-6 lg:grid-cols-[1.2fr_1fr] lg:pt-12">
        <div className="animate-rise min-w-0">
          <div className="eyebrow mb-4">{t("a1.eyebrow")}</div>
          <h1 className="font-display text-[2.7rem] leading-[1.05] sm:text-6xl">{rich("a1.headline")}</h1>
          {!ar && (
            <p className="ar mt-3 text-xl font-bold" lang="ar" dir="rtl">
              الإنجليزي من الصفر
            </p>
          )}
          <p className="mt-5 max-w-xl text-lg leading-relaxed" style={{ color: "var(--muted)" }}>
            {t("a1.intro")}
          </p>
          <ul className="mt-6 flex flex-wrap gap-2">
            {CHIPS.map((c) => (
              <li key={c} className="chip border" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
                {t(`a1.chips.${c}`)}
              </li>
            ))}
          </ul>
          <div className="mt-8 flex flex-wrap items-center gap-3">
            <a href="#get" className="btn btn-primary px-6 py-3.5 text-base">
              {t("a1.cta")} <Icon name="arrow" size={18} />
            </a>
            <span className="text-sm font-semibold" style={{ color: "var(--muted)" }}>
              {t("a1.ctaNote")}
            </span>
          </div>
        </div>
        <Cover />
      </section>

      {/* How it works */}
      <section className="ruled border-y py-16" style={{ borderColor: "var(--line)" }}>
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <div className="eyebrow mb-2">{t("a1.how.eyebrow")}</div>
          <h2 className="font-display text-3xl sm:text-4xl">{rich("a1.how.title")}</h2>
          <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {STEPS.map(([k, icon], i) => (
              <article key={k} className="card p-5">
                <div className="flex items-center justify-between">
                  <span className="num text-sm font-bold" style={{ color: "var(--brand)" }}>
                    0{i + 1}
                  </span>
                  <Icon name={icon} size={22} style={{ color: "var(--brand)" }} />
                </div>
                <h3 className="mt-3 text-lg font-bold">{t(`a1.how.steps.${k}.title`)}</h3>
                <p className="mt-1.5 text-[15px] leading-relaxed" style={{ color: "var(--muted)" }}>
                  {t(`a1.how.steps.${k}.body`)}
                </p>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* Inside Unit 1 (learning material stays English, with its Arabic beside it) */}
      <section className="mx-auto grid max-w-6xl gap-10 px-4 py-16 sm:px-6 lg:grid-cols-2">
        <div>
          <div className="eyebrow mb-2">{t("a1.unit.eyebrow", { n: unit.number })}</div>
          <h2 className="font-display text-3xl sm:text-4xl" lang="en" dir="ltr">
            <span className="hl">{unit.title}</span>
          </h2>
          <h3 className="mt-6 font-bold">{t("a1.unit.goals")}</h3>
          <ul className="mt-2">
            {unit.goals.map((g) => (
              <li key={g.en} className="grid grid-cols-[1.25rem_1fr] gap-3 border-b py-2.5 last:border-b-0" style={{ borderColor: "var(--line)" }}>
                <span className="mt-1 size-4 rounded-full border-[1.5px]" style={{ borderColor: "var(--ink)" }} aria-hidden="true" />
                <span>
                  <span lang="en" dir="ltr" className="block font-semibold">
                    {g.en}
                  </span>
                  <span lang="ar" dir="rtl" className="ar block text-sm" style={{ color: "var(--muted)" }}>
                    {g.ar}
                  </span>
                </span>
              </li>
            ))}
          </ul>
        </div>
        <div>
          <h3 className="font-bold lg:mt-[4.6rem]">{t("a1.unit.plan")}</h3>
          <ol className="card mt-2 divide-y" style={{ borderColor: "var(--line)" }}>
            {unit.sessions.map((s) => (
              <li key={s.n} className="flex items-center gap-3 px-4 py-3" style={{ borderColor: "var(--line)" }}>
                <span className="num w-6 font-bold" style={{ color: "var(--brand)" }}>
                  {s.n}
                </span>
                <span className="min-w-0 flex-1">
                  <span lang="en" dir="ltr" className="block font-bold">
                    {s.title}
                  </span>
                  <span lang="ar" dir="rtl" className="ar block text-sm" style={{ color: "var(--muted)" }}>
                    {s.titleAr}
                  </span>
                </span>
                <span className="num shrink-0 text-sm" style={{ color: "var(--muted)" }}>
                  {t("a1.unit.minutes", { n: s.minutes })}
                </span>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* The form */}
      <section id="get" className="scroll-mt-6 border-t py-16" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
        <div className="mx-auto grid max-w-6xl gap-10 px-4 sm:px-6 lg:grid-cols-[1fr_1.1fr]">
          <div>
            <div className="eyebrow mb-2">{t("a1.form.eyebrow")}</div>
            <h2 className="font-display text-3xl sm:text-4xl">{rich("a1.form.title")}</h2>
            <p className="mt-3 text-lg" style={{ color: "var(--muted)" }}>
              {t("a1.form.body")}
            </p>
            <ul className="mt-6 space-y-3">
              {[t("a1.form.includes.unit"), t("a1.form.includes.audio", { n: tracks.length }), t("a1.form.includes.key")].map((x) => (
                <li key={x} className="flex items-start gap-3 font-semibold">
                  <span className="mt-0.5 grid size-6 shrink-0 place-items-center rounded-[6px]" style={{ background: "var(--success)", color: "#fff" }}>
                    <Icon name="check" size={15} />
                  </span>
                  {x}
                </li>
              ))}
            </ul>
          </div>
          <div className="rounded-[16px] border p-5 sm:p-7" style={{ borderColor: "var(--line)", background: "var(--bg)" }}>
            <LeadForm countries={countryOptions(locale)} source={source} pdf={A1_SAMPLE_PDF} audioHref={`/a1/${unit.slug}`} />
          </div>
        </div>
      </section>
    </main>
  );
}
