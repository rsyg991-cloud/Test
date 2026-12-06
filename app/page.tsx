import Image from "next/image";
import Link from "next/link";
import { Icon } from "@/components/icons";
import { LanguageSwitch } from "@/components/LanguageSwitch";
import { CountUp, HeroVideo, RevealRoot } from "@/components/landing/Motion";
import { Logo } from "@/components/ui";
import { BOOK_CONTENT, BOOK_SLUGS, LIVE_BOOKS } from "@/content/books";
import { getCurrentUser } from "@/lib/auth";
import { PRICES, WHATSAPP_DISPLAY, WHATSAPP_INTL, buyLink } from "@/lib/buy";
import type { Metadata } from "next";
import { JsonLd } from "@/components/JsonLd";
import { getT } from "@/lib/i18n/server";
import { SITE_URL, absolute, openGraph } from "@/lib/site";

const STEPS = ["buy", "account", "code"] as const;

/** Learning material for the live demos, straight from Book 2 (words in unit 4, the neighbours conversation). */
const B2 = BOOK_CONTENT.b2;
const allWords = B2.units.flatMap((u) => u.words);
const word = (en: string) => allWords.find((w) => w.en === en) ?? allWords[0];
const HEAR = word("explore");
const FLIP = word("castle");
const QUIZ = [word("guide"), HEAR, word("local")];
const DIALOG = (B2.units.find((u) => u.dialog?.some((l) => l.en.includes("Nawaf")))?.dialog ?? []).slice(0, 3);

export async function generateMetadata(): Promise<Metadata> {
  const { t, locale } = await getT();
  return { alternates: { canonical: "/" }, openGraph: openGraph({ locale, url: "/", title: t("meta.title"), description: t("meta.description") }) };
}

export default async function Home() {
  const user = await getCurrentUser();
  const { t, rich, locale, number } = await getT();
  const start = user ? "/activate" : "/register?next=%2Factivate";
  const buyAny = buyLink(t("buy.message"));
  const totalWords = BOOK_SLUGS.reduce((n, s) => n + BOOK_CONTENT[s].units.reduce((m, u) => m + u.words.length, 0), 0);
  const wordsRounded = Math.floor(totalWords / 500) * 500;

  return (
    <div className="overflow-x-clip">
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "Organization",
              "@id": `${SITE_URL}/#org`,
              name: "Balbal",
              alternateName: "بلبل",
              url: SITE_URL,
              logo: absolute("/icon.svg"),
              contactPoint: { "@type": "ContactPoint", contactType: "sales", telephone: `+${WHATSAPP_INTL}`, availableLanguage: ["ar", "en"] },
            },
            { "@type": "WebSite", "@id": `${SITE_URL}/#site`, name: "بلبل", alternateName: "Balbal", url: SITE_URL, inLanguage: ["ar", "en"], publisher: { "@id": `${SITE_URL}/#org` } },
            {
              "@type": "ItemList",
              name: t("meta.title"),
              itemListElement: BOOK_SLUGS.map((slug, i) => ({
                "@type": "ListItem",
                position: i + 1,
                item: {
                  "@type": "Book",
                  name: `${BOOK_CONTENT[slug].book.titleAr} — ${BOOK_CONTENT[slug].book.title}`,
                  inLanguage: ["en", "ar"],
                  educationalLevel: BOOK_CONTENT[slug].book.level,
                  image: absolute(`/media/covers/${slug}.webp`),
                  url: absolute(`/buy?book=${slug}`),
                  publisher: { "@id": `${SITE_URL}/#org` },
                  offers: { "@type": "Offer", price: PRICES.level, priceCurrency: "SAR", availability: "https://schema.org/InStock", url: absolute(`/buy?book=${slug}`) },
                },
              })),
            },
          ],
        }}
      />
      <RevealRoot />

      {/* ───── Hero: the night-sky scene with the brand video ───── */}
      <section className="scene-dark">
        <div className="aurora" aria-hidden="true">
          <i />
          <i />
          <i />
        </div>
        <div className="sky-grid" aria-hidden="true" />
        <div className="grain" aria-hidden="true" />

        <header className="glass-header">
          <div className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-3.5 sm:px-6">
            <Logo />
            <nav className="flex items-center gap-2 sm:gap-3">
              <Link href="/learn" className="hidden px-2 text-sm font-bold sm:inline">
                {t("learn.nav")}
              </Link>
              <LanguageSwitch />
              {user ? (
                <Link href="/library" className="btn btn-glow px-4">
                  {t("landing.myBooks")} <Icon name="arrow" size={18} />
                </Link>
              ) : (
                <Link href="/login" className="btn btn-ghost px-4">
                  {t("landing.login")}
                </Link>
              )}
            </nav>
          </div>
        </header>

        <div className="mx-auto grid max-w-6xl items-center gap-10 px-4 pb-20 pt-12 sm:px-6 lg:grid-cols-[1.15fr_1fr] lg:pb-28 lg:pt-16">
          <div className="min-w-0">
            <div className="hero-in">
              <span className="badge-pill">
                <span className="live" aria-hidden="true" />
                {t("landing.heroBadge")}
              </span>
            </div>
            <h1 className="hero-in font-display mt-6 text-[3rem] leading-[1.02] sm:text-7xl lg:text-[5.2rem]" style={{ ["--d" as string]: ".1s" }}>
              {rich("landing.headline")}
            </h1>
            <p className="hero-in mt-6 max-w-xl text-lg leading-relaxed sm:text-xl" style={{ color: "var(--muted)", ["--d" as string]: ".2s" }}>
              {t("landing.intro")}
            </p>
            <div className="hero-in mt-9 flex flex-wrap items-center gap-3" style={{ ["--d" as string]: ".3s" }}>
              <Link href={start} className="btn btn-glow px-7 py-4 text-base">
                {t("landing.cta")} <Icon name="arrow" size={18} />
              </Link>
              <Link href="/buy" className="btn btn-ghost px-6 py-4 text-base">
                <Icon name="chat" size={18} /> {t("landing.buy")}
              </Link>
            </div>
            <dl className="hero-in mt-12 grid max-w-lg grid-cols-3 gap-4" style={{ ["--d" as string]: ".45s" }}>
              <div className="stat">
                <dt className="sr-only">{t("landing.statBooks")}</dt>
                <dd className="text-3xl font-bold sm:text-4xl">
                  <CountUp to={BOOK_SLUGS.length} locale={locale} />
                </dd>
                <dd className="mt-1 text-sm" style={{ color: "var(--muted)" }}>{t("landing.statBooks")}</dd>
              </div>
              <div className="stat">
                <dt className="sr-only">{t("landing.statWords")}</dt>
                <dd className="text-3xl font-bold sm:text-4xl">
                  <CountUp to={wordsRounded} prefix="+" locale={locale} />
                </dd>
                <dd className="mt-1 text-sm" style={{ color: "var(--muted)" }}>{t("landing.statWords")}</dd>
              </div>
              <div className="stat">
                <dt className="sr-only">{t("landing.statIelts")}</dt>
                <dd className="num text-3xl font-bold sm:text-4xl" dir="ltr">IELTS</dd>
                <dd className="mt-1 text-sm" style={{ color: "var(--muted)" }}>{t("landing.statIelts")}</dd>
              </div>
            </dl>
          </div>

          <div className="phone-stage">
            <div className="halo" aria-hidden="true" />
            <HeroVideo
              src="/media/balbal-ad.mp4"
              poster="/media/balbal-ad-poster.jpg"
              label={t("landing.videoLabel")}
              soundOn={t("landing.soundOn")}
              soundOff={t("landing.soundOff")}
            />
            <div className="float-chip top-[12%] -start-1 sm:start-2" style={{ ["--d" as string]: "1s" }} aria-hidden="true">
              <Icon name="volume" size={18} />
              <span lang="en" dir="ltr">{HEAR.en}</span>
              <small>{HEAR.ar}</small>
            </div>
            <div className="float-chip bottom-[30%] -end-1 sm:end-0" style={{ ["--d" as string]: "1.3s" }} aria-hidden="true">
              <span className="text-xl">{FLIP.pic}</span>
              <span lang="en" dir="ltr">{FLIP.en}</span>
              <small>{FLIP.ar}</small>
            </div>
            <div className="float-chip bottom-[8%] start-0 sm:start-4" style={{ ["--d" as string]: "1.6s", background: "rgba(15,122,67,.75)" }} aria-hidden="true">
              <Icon name="check" size={18} /> {t("landing.chipCorrect")}
            </div>
          </div>
        </div>
      </section>

      {/* ───── The series, drifting by ───── */}
      <section className="ruled border-b" style={{ borderColor: "var(--line)" }} aria-label={t("landing.shelfTitle").replace(/<\/?hl>/g, "")}>
        <div className="marquee">
          <div className="marquee-track">
            {[0, 1].map((copy) =>
              BOOK_SLUGS.map((slug) => {
                const { book } = BOOK_CONTENT[slug];
                const title = locale === "ar" ? book.titleAr : book.title;
                return (
                  <Image
                    key={`${copy}-${slug}`}
                    src={`/media/covers/${slug}.webp`}
                    alt={copy ? "" : t("landing.coverAlt", { title })}
                    aria-hidden={copy ? true : undefined}
                    width={480}
                    height={679}
                    sizes="150px"
                    className="cover-3d"
                  />
                );
              }),
            )}
          </div>
        </div>
      </section>

      {/* ───── What your book opens: live demos ───── */}
      <section className="mx-auto max-w-6xl px-4 py-24 sm:px-6">
        <div className="reveal max-w-2xl">
          <h2 className="font-display text-4xl sm:text-5xl">{rich("landing.featuresTitle")}</h2>
          <p className="mt-3 text-lg" style={{ color: "var(--muted)" }}>{t("landing.demoBody")}</p>
        </div>

        <div className="mt-12 grid gap-5 md:grid-cols-6">
          {/* Hear every word */}
          <article className="bento reveal md:col-span-3" style={{ ["--d" as string]: "0s" }}>
            <div className="stage">
              <div className="relative w-full max-w-xs rounded-2xl border bg-white p-4" style={{ borderColor: "var(--line)" }} aria-hidden="true">
                <div className="flex items-center gap-3">
                  <span className="grid size-12 place-items-center rounded-xl text-2xl" style={{ background: "var(--surface-2)" }}>{HEAR.pic}</span>
                  <div className="min-w-0 flex-1" dir="ltr" lang="en">
                    <div className="text-xl font-bold">{HEAR.en}</div>
                    <div className="ar text-sm font-semibold" dir="rtl" style={{ color: "var(--muted)" }}>{HEAR.ar}</div>
                  </div>
                  <span className="relative grid size-11 place-items-center rounded-full" style={{ background: "var(--listening)", color: "#fff" }}>
                    <span className="tap-ring" />
                    <Icon name="volume" size={20} />
                  </span>
                </div>
                <div className="mt-3 flex items-center gap-3" dir="ltr">
                  <span className="eq" style={{ color: "var(--brand)" }}>
                    {Array.from({ length: 14 }, (_, i) => <i key={i} />)}
                  </span>
                  <span className="truncate text-sm" lang="en">{HEAR.ex}</span>
                </div>
              </div>
            </div>
            <div className="p-6 pt-2">
              <h3 className="text-xl font-bold">{t("landing.features.hear.title")}</h3>
              <p className="mt-1 leading-relaxed" style={{ color: "var(--muted)" }}>{t("landing.features.hear.body")}</p>
            </div>
          </article>

          {/* Every recording, with the text following the voice */}
          <article className="bento reveal md:col-span-3" style={{ ["--d" as string]: ".1s" }}>
            <div className="stage">
              <div className="w-full max-w-sm space-y-2.5 rounded-2xl border bg-white p-4 text-[0.95rem] font-semibold leading-snug" style={{ borderColor: "var(--line)" }} dir="ltr" lang="en" aria-hidden="true">
                {DIALOG.map((l, i) => (
                  <p key={i} className="flex gap-2">
                    <span className="num mt-0.5 text-xs font-bold" style={{ color: "var(--brand)" }}>{l.speaker}</span>
                    <span className={`kara k${i + 1}`}>{l.en}</span>
                  </p>
                ))}
              </div>
            </div>
            <div className="p-6 pt-2">
              <h3 className="text-xl font-bold">{t("landing.features.listen.title")}</h3>
              <p className="mt-1 leading-relaxed" style={{ color: "var(--muted)" }}>{t("landing.features.listen.body")}</p>
            </div>
          </article>

          {/* Flashcards */}
          <article className="bento reveal md:col-span-2" style={{ ["--d" as string]: "0s" }}>
            <div className="stage">
              <div className="flip" aria-hidden="true">
                <div className="flip-inner">
                  <div className="flip-face">
                    <span className="text-3xl">{FLIP.pic}</span>
                    <span className="text-2xl font-bold" lang="en">{FLIP.en}</span>
                  </div>
                  <div className="flip-face back">
                    <span className="font-display text-3xl">{FLIP.ar}</span>
                    <span className="px-3 text-center text-xs opacity-80" lang="en" dir="ltr">{FLIP.ex}</span>
                  </div>
                </div>
              </div>
            </div>
            <div className="p-6 pt-2">
              <h3 className="text-xl font-bold">{t("landing.features.cards.title")}</h3>
              <p className="mt-1 leading-relaxed" style={{ color: "var(--muted)" }}>{t("landing.features.cards.body")}</p>
            </div>
          </article>

          {/* Practice */}
          <article className="bento reveal md:col-span-4" style={{ ["--d" as string]: ".1s" }}>
            <div className="stage">
              <div className="w-full max-w-sm rounded-2xl border bg-white p-4" style={{ borderColor: "var(--line)" }} aria-hidden="true">
                <div className="mb-3 font-bold">
                  {t("landing.quizQ", { word: HEAR.en })}
                </div>
                <div className="space-y-2">
                  {QUIZ.map((w) => (
                    <div key={w.en} className={`opt-demo ${w === HEAR ? "right" : ""}`}>
                      <span className="ar">{w.ar}</span>
                      {w === HEAR && <span className="ok"><Icon name="check" size={18} /></span>}
                    </div>
                  ))}
                </div>
              </div>
            </div>
            <div className="p-6 pt-2">
              <h3 className="text-xl font-bold">{t("landing.features.practice.title")}</h3>
              <p className="mt-1 leading-relaxed" style={{ color: "var(--muted)" }}>{t("landing.features.practice.body")}</p>
            </div>
          </article>
        </div>
      </section>

      {/* ───── Eight books ───── */}
      <section id="books" className="border-y py-24" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <div className="reveal max-w-2xl">
            <h2 className="font-display text-4xl sm:text-5xl">{rich("landing.booksTitle")}</h2>
            <p className="mt-3 text-lg" style={{ color: "var(--muted)" }}>{t("landing.booksBody")}</p>
          </div>
          <ol className="mt-12 grid grid-cols-2 gap-x-5 gap-y-10 sm:grid-cols-3 lg:grid-cols-4">
            {BOOK_SLUGS.map((slug, i) => {
              const { book, units } = BOOK_CONTENT[slug];
              const words = units.reduce((n, u) => n + u.words.length, 0);
              const title = locale === "ar" ? book.titleAr : book.title;
              return (
                <li key={slug} className="book-card reveal" style={{ ["--d" as string]: `${(i % 4) * 0.08}s` }}>
                  <Link href={`/buy?book=${slug}`} className="block">
                    <Image src={`/media/covers/${slug}.webp`} alt={t("landing.coverAlt", { title })} width={480} height={679} sizes="(min-width: 1024px) 220px, 45vw" className="cover-3d w-full" />
                  </Link>
                  <span className="chip num mt-5" style={{ background: "var(--brand-soft)", color: "var(--brand)" }}>
                    {book.n ? t("book.number", { n: book.n, level: book.level }) : t("book.a0")}
                  </span>
                  <div className="mt-2 font-display text-xl leading-tight">{title}</div>
                  <div className="mt-1 text-sm" style={{ color: "var(--muted)" }}>
                    {t("landing.bookMeta", { words: number(words), units: units.length })}
                  </div>
                  <Link href={`/buy?book=${slug}`} className="mt-2 inline-flex items-center gap-1.5 text-sm font-bold" style={{ color: "var(--brand)" }}>
                    <Icon name="chat" size={16} /> {t("landing.order")}
                  </Link>
                  {!LIVE_BOOKS.includes(slug) && (
                    <div className="mt-1 text-sm font-bold" style={{ color: "var(--brand)" }}>{t("landing.siteSoon")}</div>
                  )}
                </li>
              );
            })}
          </ol>
        </div>
      </section>

      {/* ───── Prices ───── */}
      <section id="prices" className="mx-auto max-w-6xl px-4 py-24 sm:px-6">
        <div className="reveal flex flex-wrap items-end justify-between gap-4">
          <div className="max-w-2xl">
            <h2 className="font-display text-4xl sm:text-5xl">{rich("landing.pricesTitle")}</h2>
            <p className="mt-3 text-lg" style={{ color: "var(--muted)" }}>{t("landing.pricesBody")}</p>
          </div>
          <span className="urgent">⏳ {t("landing.priceUp")}</span>
        </div>
        <div className="mt-12 grid max-w-4xl items-stretch gap-6 sm:grid-cols-2">
          <div className="bento reveal p-8">
            <div className="text-lg font-bold">{t("landing.priceOne")}</div>
            <div className="mt-4 flex items-baseline gap-2">
              <span className="num text-6xl font-bold">{number(PRICES.level)}</span>
              <span className="text-lg font-bold" style={{ color: "var(--muted)" }}>{t("landing.sar")}</span>
            </div>
          </div>
          <div className="price-best reveal" style={{ ["--d" as string]: ".12s" }}>
            <span className="ribbon">{t("landing.priceBest")}</span>
            <div className="h-full p-8">
              <div className="text-lg font-bold">{t("landing.priceThree")}</div>
              <div className="mt-4 flex items-baseline gap-2">
                <span className="num text-6xl font-bold" style={{ color: "#4cc3f5" }}>{number(PRICES.threeLevels)}</span>
                <span className="text-lg font-bold">{t("landing.sar")}</span>
              </div>
              <div className="mt-2 text-sm line-through decoration-2" style={{ color: "#bfe8fb" }}>
                {t("landing.priceThreeNote", { full: number(PRICES.level * 3) })}
              </div>
            </div>
          </div>
        </div>
        <Link href="/buy" className="btn btn-wa reveal mt-10 px-7 py-4 text-base">
          <Icon name="chat" size={18} /> {t("landing.orderNow")}
        </Link>
      </section>

      {/* ───── How it works ───── */}
      <section className="border-t py-24" style={{ borderColor: "var(--line)", background: "var(--surface)" }}>
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <h2 className="reveal font-display text-4xl sm:text-5xl">{rich("landing.howTitle")}</h2>
          <div className="reveal relative mt-14">
            <div className="steps-line absolute inset-x-[16%] top-[1.6rem] hidden sm:block" aria-hidden="true" />
            <ol className="relative grid gap-10 sm:grid-cols-3">
              {STEPS.map((s, i) => (
                <li key={s} className="sm:text-center">
                  <div className="step-dot sm:mx-auto">{i + 1}</div>
                  <h3 className="mt-4 text-xl font-bold">{t(`landing.steps.${s}.title`)}</h3>
                  <p className="mx-auto mt-1 max-w-xs leading-relaxed" style={{ color: "var(--muted)" }}>{t(`landing.steps.${s}.body`)}</p>
                </li>
              ))}
            </ol>
          </div>
        </div>
      </section>

      {/* ───── Closing band ───── */}
      <section className="scene-dark">
        <div className="aurora" aria-hidden="true">
          <i />
          <i />
          <i />
        </div>
        <div className="grain" aria-hidden="true" />
        <div className="reveal mx-auto max-w-4xl px-4 py-24 text-center sm:px-6">
          <h2 className="font-display text-4xl leading-tight sm:text-6xl">{rich("landing.finalTitle")}</h2>
          <p className="mx-auto mt-4 max-w-xl text-lg" style={{ color: "var(--muted)" }}>{t("landing.finalBody")}</p>
          <div className="mt-9 flex flex-wrap items-center justify-center gap-3">
            <a href={buyAny} target="_blank" rel="noopener noreferrer" className="btn btn-wa px-7 py-4 text-base">
              <Icon name="chat" size={18} /> {t("landing.orderNow")}
            </a>
            <Link href={start} className="btn btn-ghost px-6 py-4 text-base">
              {t("landing.cta")} <Icon name="arrow" size={18} />
            </Link>
          </div>
          <div className="num mt-6 text-lg tracking-wider" dir="ltr" style={{ color: "#bfe8fb" }}>{WHATSAPP_DISPLAY}</div>
        </div>
        <footer className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 border-t px-4 py-8 text-sm sm:px-6" style={{ color: "var(--muted)", borderColor: "var(--line)" }}>
          <Logo small />
          <span>{t("landing.footer")}</span>
          <Link href="/learn" className="font-bold" style={{ color: "var(--brand)" }}>
            {t("learn.nav")}
          </Link>
          <a href={buyAny} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1.5 font-bold" style={{ color: "var(--brand)" }}>
            <Icon name="chat" size={16} /> {t("landing.contact")} <span className="num" dir="ltr">{WHATSAPP_DISPLAY}</span>
          </a>
        </footer>
      </section>
    </div>
  );
}
