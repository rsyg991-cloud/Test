"use client";

import Link from "next/link";
import { useState } from "react";
import { Icon } from "@/components/icons";
import { ProgressBar } from "@/components/ui";
import type { LevelBand } from "@/lib/learn";
import { useT } from "@/lib/i18n/client";

/** A book the test can recommend: its slug, level and title in the page's language. */
export interface TestBook {
  slug: string;
  level: string;
  title: string;
}

const PASS = 3;

/**
 * The quick level test: four words a level, easiest first. A level counts as known with three
 * right answers out of four; the test stops at the first level that isn't, and recommends that book.
 */
export function LevelTest({ bands, books }: { bands: LevelBand[]; books: TestBook[] }) {
  const { t } = useT();
  const [started, setStarted] = useState(false);
  const [band, setBand] = useState(0);
  const [at, setAt] = useState(0);
  const [right, setRight] = useState(0);
  const [total, setTotal] = useState({ score: 0, asked: 0 });
  const [picked, setPicked] = useState<string | null>(null);
  const [done, setDone] = useState<number | null>(null);

  const restart = () => {
    setStarted(true);
    setBand(0);
    setAt(0);
    setRight(0);
    setTotal({ score: 0, asked: 0 });
    setPicked(null);
    setDone(null);
  };

  if (!started) {
    return (
      <div className="card p-5 sm:p-6">
        <p>{t("learn.test.intro", { n: bands.length })}</p>
        <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>
          {t("learn.test.note")}
        </p>
        <button type="button" className="btn btn-primary mt-5" onClick={restart}>
          {t("learn.test.start")} <Icon name="arrow" size={18} />
        </button>
      </div>
    );
  }

  if (done != null) {
    // done = index of the first level not yet known (bands.length when all are known: start with the last book).
    const rec = books[Math.min(done, books.length - 1)];
    const reached = done === 0 ? null : bands[done - 1].level;
    return (
      <div className="card animate-pop p-6 text-center">
        <div className="eyebrow">{t("learn.test.result")}</div>
        <div className="num mt-2 text-5xl font-bold">{reached ?? "A0"}</div>
        <p className="mt-3 font-semibold">
          {done === 0
            ? t("learn.test.resultZero", { book: rec.title })
            : t("learn.test.resultBody", { score: total.score, total: total.asked, book: `${rec.title} (${rec.level})` })}
        </p>
        <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>
          {t("learn.test.note")}
        </p>
        <div className="mt-5 flex flex-wrap justify-center gap-3">
          <Link href={`/buy?book=${rec.slug}`} className="btn btn-primary">
            {t("learn.test.seeBook")} <Icon name="arrow" size={18} />
          </Link>
          <button type="button" className="btn btn-ghost" onClick={restart}>
            <Icon name="refresh" size={18} /> {t("learn.test.again")}
          </button>
        </div>
      </div>
    );
  }

  const b = bands[band];
  const q = b.words[at];
  const count = bands.reduce((n, x) => n + x.words.length, 0);

  const next = () => {
    const good = picked === q.answer;
    const r = right + (good ? 1 : 0);
    setPicked(null);
    if (at + 1 < b.words.length) {
      setRight(r);
      setAt(at + 1);
      return;
    }
    // End of a level: go on only if it was known.
    if (r >= PASS && band + 1 < bands.length) {
      setBand(band + 1);
      setAt(0);
      setRight(0);
    } else {
      setDone(r >= PASS ? band + 1 : band);
    }
  };

  return (
    <div className="card p-5 sm:p-6">
      <div className="mb-3 flex items-center justify-between text-sm font-semibold" style={{ color: "var(--muted)" }}>
        <span>{t("learn.test.level", { level: b.level })}</span>
        <span>{t("learn.test.question", { n: total.asked + 1, total: count })}</span>
      </div>
      <ProgressBar value={total.asked / count} />
      <h3 className="font-display mt-6 text-center text-4xl" lang="en" dir="ltr">
        {q.en}
      </h3>
      <div className="mt-6 grid gap-2 sm:grid-cols-2">
        {q.options.map((o) => {
          const isRight = o === q.answer;
          const state = picked == null ? null : isRight ? "right" : o === picked ? "wrong" : null;
          return (
            <button
              key={o}
              type="button"
              disabled={picked != null}
              onClick={() => {
                setPicked(o);
                setTotal((x) => ({ score: x.score + (isRight ? 1 : 0), asked: x.asked + 1 }));
              }}
              className="ar rounded-[10px] border-2 p-3 text-center text-lg font-bold transition-colors"
              lang="ar"
              dir="rtl"
              style={{
                borderColor: state === "right" ? "var(--success)" : state === "wrong" ? "var(--danger)" : "var(--line)",
                background:
                  state === "right"
                    ? "color-mix(in srgb, var(--success) 12%, transparent)"
                    : state === "wrong"
                      ? "color-mix(in srgb, var(--danger) 10%, transparent)"
                      : undefined,
              }}
            >
              {o}
            </button>
          );
        })}
      </div>
      {picked != null && (
        <button type="button" className="btn btn-primary mt-5 w-full" onClick={next}>
          {t("common.continue")} <Icon name="arrow" size={18} />
        </button>
      )}
    </div>
  );
}
