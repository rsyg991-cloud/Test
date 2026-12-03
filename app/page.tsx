import Link from "next/link";
import { Icon } from "@/components/icons";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";
import { BOOK_CONTENT, BOOK_SLUGS, LIVE_BOOKS } from "@/content/books";
import { getCurrentUser } from "@/lib/auth";
import { PRICES, WHATSAPP_DISPLAY, buyLink } from "@/lib/buy";
import { getT } from "@/lib/i18n/server";

const FEATURES = [
  { icon: "volume", key: "hear" },
  { icon: "headphones", key: "listen" },
  { icon: "cards", key: "cards" },
  { icon: "bolt", key: "practice" },
] as const;

const STEPS = ["buy", "account", "code"] as const;

export default async function Home() {
  const user = await getCurrentUser();
  const { t, rich, locale, number } = await getT();
  const start = user ? "/activate" : "/register?next=%2Factivate";
  const sample = BOOK_CONTENT.b3.units[0].words[0];
  const buyAny = buyLink(t("buy.message"));

  return (
    <div className="overflow-x-hidden">
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <nav className="flex items-center gap-2 sm:gap-3">
          <LanguageSwitch />
          {user ? (
            <Link href="/library" className="btn btn-primary px-4">
              {t("landing.myBooks")} <Icon name="arrow" size={18} />
            </Link>
          ) : (
            <Link href="/login" className="btn btn-ghost px-4">
              {t("landing.login")}
            </Link>
          )}
        </nav>
      </header>

      <section className="mx-auto grid max-w-6xl items-center gap-12 px-4 pb-20 pt-8 sm:px-6 lg:grid-cols-[1.2fr_1fr] lg:pt-14">
        <div className="animate-rise min-w-0">
          <div className="eyebrow mb-4">{t("landing.eyebrow")}</div>
          <h1 className="font-display text-[2.6rem] leading-[1.05] sm:text-6xl">
            {rich("landing.headline")}
          </h1>
          <p
            className="mt-5 max-w-xl text-lg leading-relaxed"
            style={{ color: "var(--muted)" }}
          >
            {t("landing.intro")}
          </p>
          <div className="mt-8 flex flex-wrap items-center gap-3">
            <Link
              href={start}
              className="btn btn-primary px-6 py-3.5 text-base"
            >
              {t("landing.cta")} <Icon name="arrow" size={18} />
            </Link>
            <a href={buyAny} target="_blank" rel="noopener noreferrer" className="btn btn-ghost px-5 py-3.5">
              <Icon name="chat" size={18} /> {t("landing.buy")}
            </a>
          </div>
        </div>

        {/* What a word looks like on the site */}
        <div className="relative mx-auto w-full max-w-sm" aria-hidden="true">
          <div
            className="card animate-rise p-5"
            style={{ boxShadow: "var(--shadow)" }}
          >
            <div className="eyebrow">{t("landing.demoLabel")}</div>
            <div className="mt-3 flex items-start gap-3">
              <span
                className="grid size-12 place-items-center rounded-[10px] text-3xl"
                style={{ background: "var(--surface-2)" }}
              >
                {sample.pic}
              </span>
              <div className="min-w-0 flex-1" dir="ltr">
                <div className="text-2xl font-bold">{sample.en}</div>
                <div
                  className="ar font-semibold"
                  dir="rtl"
                  style={{ color: "var(--muted)" }}
                >
                  {sample.ar}
                </div>
                <div className="mt-1 text-sm">{sample.ex}</div>
              </div>
              <span
                className="grid size-11 place-items-center rounded-full"
                style={{
                  background: "var(--listening)",
                  color: "var(--on-skill)",
                }}
              >
                <Icon name="volume" size={20} />
              </span>
            </div>
          </div>
          <div
            className="card animate-rise ms-auto mt-3 w-48 p-4 sm:absolute sm:-bottom-10 sm:-end-3 sm:mt-0"
            style={{ animationDelay: ".15s", boxShadow: "var(--shadow)" }}
          >
            <div className="eyebrow">{t("landing.demoCards")}</div>
            <div className="num mt-1 text-3xl font-bold">12</div>
            <div
              className="text-xs font-semibold"
              style={{ color: "var(--muted)" }}
            >
              {t("landing.demoDue")}
            </div>
          </div>
        </div>
      </section>

      <section
        className="ruled border-y py-20"
        style={{ borderColor: "var(--line)" }}
      >
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <h2 className="font-display text-3xl sm:text-4xl">
            {rich("landing.featuresTitle")}
          </h2>
          <div className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {FEATURES.map((f) => (
              <div key={f.key} className="card p-5">
                <span
                  className="grid size-11 place-items-center rounded-[10px]"
                  style={{
                    background: "var(--brand-soft)",
                    color: "var(--brand)",
                  }}
                >
                  <Icon name={f.icon} size={22} />
                </span>
                <h3 className="mt-4 text-lg font-bold">
                  {t(`landing.features.${f.key}.title`)}
                </h3>
                <p
                  className="mt-1 text-sm leading-relaxed"
                  style={{ color: "var(--muted)" }}
                >
                  {t(`landing.features.${f.key}.body`)}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-6xl px-4 py-20 sm:px-6">
        <h2 className="font-display text-3xl sm:text-4xl">
          {rich("landing.booksTitle")}
        </h2>
        <p className="mt-2 max-w-2xl" style={{ color: "var(--muted)" }}>
          {t("landing.booksBody")}
        </p>
        <ol className="mt-10 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {BOOK_SLUGS.map((slug) => {
            const { book, units } = BOOK_CONTENT[slug];
            const words = units.reduce((n, u) => n + u.words.length, 0);
            return (
              <li key={slug} className="card p-4">
                <span
                  className="chip num"
                  style={{
                    background: "var(--brand-soft)",
                    color: "var(--brand)",
                  }}
                >
                  {book.n
                    ? t("book.number", { n: book.n, level: book.level })
                    : t("book.a0")}
                </span>
                <div className="mt-3 font-display text-xl leading-tight">
                  {locale === "ar" ? book.titleAr : book.title}
                </div>
                <div className="mt-1 text-sm" style={{ color: "var(--muted)" }}>
                  {t("landing.bookMeta", {
                    words: number(words),
                    units: units.length,
                  })}
                </div>
                <a
                  href={buyLink(t("buy.messageBook", { book: `${book.n ? t("book.number", { n: book.n, level: book.level }) : t("book.a0")} · ${locale === "ar" ? book.titleAr : book.title}` }))}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="mt-3 inline-flex items-center gap-1.5 text-sm font-bold"
                  style={{ color: "var(--brand)" }}
                >
                  <Icon name="chat" size={16} /> {t("landing.order")}
                </a>
                {!LIVE_BOOKS.includes(slug) && (
                  <div className="mt-2 text-sm font-bold" style={{ color: "var(--brand)" }}>
                    {t("landing.siteSoon")}
                  </div>
                )}
              </li>
            );
          })}
        </ol>
      </section>

      <section id="prices" className="mx-auto max-w-6xl px-4 pb-20 sm:px-6">
        <h2 className="font-display text-3xl sm:text-4xl">
          {rich("landing.pricesTitle")}
        </h2>
        <p className="mt-2 max-w-2xl" style={{ color: "var(--muted)" }}>
          {t("landing.pricesBody")}
        </p>
        <div className="mt-10 grid max-w-3xl gap-4 sm:grid-cols-2">
          <div className="card p-6">
            <div className="font-bold">{t("landing.priceOne")}</div>
            <div className="mt-2 flex items-baseline gap-2">
              <span className="num text-5xl font-bold">{number(PRICES.level)}</span>
              <span className="font-bold" style={{ color: "var(--muted)" }}>{t("landing.sar")}</span>
            </div>
          </div>
          <div className="card p-6" style={{ background: "#0a2540", borderColor: "#0a2540", color: "#fff" }}>
            <div className="font-bold">{t("landing.priceThree")}</div>
            <div className="mt-2 flex items-baseline gap-2">
              <span className="num text-5xl font-bold" style={{ color: "#4cc3f5" }}>{number(PRICES.threeLevels)}</span>
              <span className="font-bold">{t("landing.sar")}</span>
            </div>
            <div className="mt-1 text-sm" style={{ color: "#bfe8fb" }}>
              {t("landing.priceThreeNote", { full: number(PRICES.level * 3) })}
            </div>
          </div>
        </div>
        <a href={buyAny} target="_blank" rel="noopener noreferrer" className="btn btn-primary mt-8 px-6 py-3.5 text-base">
          <Icon name="chat" size={18} /> {t("landing.orderNow")}
        </a>
      </section>

      <section
        className="border-t py-20"
        style={{ borderColor: "var(--line)", background: "var(--surface)" }}
      >
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <h2 className="font-display text-3xl sm:text-4xl">
            {rich("landing.howTitle")}
          </h2>
          <ol className="mt-10 grid gap-6 sm:grid-cols-3">
            {STEPS.map((s, i) => (
              <li key={s}>
                <div
                  className="num text-4xl font-bold"
                  style={{ color: "var(--tile)" }}
                >
                  {i + 1}
                </div>
                <h3 className="mt-2 text-lg font-bold">
                  {t(`landing.steps.${s}.title`)}
                </h3>
                <p
                  className="mt-1 text-sm leading-relaxed"
                  style={{ color: "var(--muted)" }}
                >
                  {t(`landing.steps.${s}.body`)}
                </p>
              </li>
            ))}
          </ol>
          <Link
            href={start}
            className="btn btn-primary mt-10 px-6 py-3.5 text-base"
          >
            {t("landing.cta")} <Icon name="arrow" size={18} />
          </Link>
        </div>
      </section>

      <footer
        className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 px-4 py-8 text-sm sm:px-6"
        style={{ color: "var(--muted)" }}
      >
        <Logo small />
        <span>{t("landing.footer")}</span>
        <a href={buyAny} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1.5 font-bold" style={{ color: "var(--brand)" }}>
          <Icon name="chat" size={16} /> {t("landing.contact")}{" "}
          <span className="num" dir="ltr">{WHATSAPP_DISPLAY}</span>
        </a>
      </footer>
    </div>
  );
}
