"use client";

import { useState } from "react";
import { Icon } from "@/components/icons";
import { useT } from "@/lib/i18n/client";
import type { Clip } from "./clip";
import { PlayButton } from "./WordList";

export interface QuizWord {
  en: string;
  ar: string;
  clip?: Clip;
}

const shuffle = <T,>(xs: T[]) => {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};

const ROUND = 10;

/** Hear or read an English word, pick its meaning. Ten words a round, from this unit. */
export function MeaningQuiz({ words }: { words: QuizWord[] }) {
  const { t } = useT();
  const [round, setRound] = useState<{ word: QuizWord; options: string[] }[] | null>(null);
  const [at, setAt] = useState(0);
  const [picked, setPicked] = useState<string | null>(null);
  const [score, setScore] = useState(0);

  const start = () => {
    const pool = shuffle(words).slice(0, ROUND);
    setRound(
      pool.map((w) => {
        const others = shuffle(words.filter((o) => o.ar !== w.ar).map((o) => o.ar));
        return { word: w, options: shuffle([w.ar, ...[...new Set(others)].slice(0, 3)]) };
      }),
    );
    setAt(0);
    setPicked(null);
    setScore(0);
  };

  if (!round) {
    return (
      <div className="card p-5">
        <h3 className="font-display text-2xl">{t("practice.meaningTitle")}</h3>
        <p className="mt-1" style={{ color: "var(--muted)" }}>
          {t("practice.meaningBody")}
        </p>
        <button type="button" className="btn btn-primary mt-4" onClick={start}>
          {t("practice.start")} <Icon name="arrow" size={18} />
        </button>
      </div>
    );
  }

  if (at >= round.length) {
    return (
      <div className="card animate-pop p-6 text-center">
        <div className="num text-5xl font-bold">
          {score}/{round.length}
        </div>
        <p className="mt-2 font-semibold">{score === round.length ? t("practice.perfect") : t("practice.again")}</p>
        <button type="button" className="btn btn-primary mt-5" onClick={start}>
          <Icon name="refresh" size={18} /> {t("practice.newRound")}
        </button>
      </div>
    );
  }

  const q = round[at];
  return (
    <div className="card p-5">
      <div className="mb-4 flex items-center justify-between text-sm font-semibold" style={{ color: "var(--muted)" }}>
        <span>{t("practice.question", { n: at + 1, total: round.length })}</span>
        <span className="num">{score}</span>
      </div>
      <div className="flex items-center justify-center gap-3">
        <h3 className="font-display text-4xl" lang="en" dir="ltr">
          {q.word.en}
        </h3>
        <PlayButton clip={q.word.clip} label={t("words.listen", { word: q.word.en })} />
      </div>
      <div className="mt-6 grid gap-2 sm:grid-cols-2">
        {q.options.map((o) => {
          const right = o === q.word.ar;
          const state = picked == null ? null : right ? "right" : o === picked ? "wrong" : null;
          return (
            <button
              key={o}
              type="button"
              disabled={picked != null}
              onClick={() => {
                setPicked(o);
                if (right) setScore((s) => s + 1);
              }}
              className="ar rounded-[10px] border-2 p-3 text-center text-lg font-bold transition-colors"
              lang="ar"
              dir="rtl"
              style={{
                borderColor: state === "right" ? "var(--success)" : state === "wrong" ? "var(--danger)" : "var(--line)",
                background: state === "right" ? "color-mix(in srgb, var(--success) 12%, transparent)" : state === "wrong" ? "color-mix(in srgb, var(--danger) 10%, transparent)" : undefined,
              }}
            >
              {o}
            </button>
          );
        })}
      </div>
      {picked != null && (
        <button
          type="button"
          className="btn btn-primary mt-5 w-full"
          onClick={() => {
            setAt((a) => a + 1);
            setPicked(null);
          }}
        >
          {t("common.continue")} <Icon name="arrow" size={18} />
        </button>
      )}
    </div>
  );
}

const norm = (s: string) => s.trim().toLowerCase().replace(/[’']/g, "'").replace(/\s+/g, " ");

/** The grammar box's practice from the book: write the missing word, then check. */
export function GrammarPractice({ title, items }: { title: string; items: { q: string; a: string }[] }) {
  const { t } = useT();
  const [answers, setAnswers] = useState<string[]>(() => items.map(() => ""));
  const [checked, setChecked] = useState(false);
  // Some gaps take more than one right answer: the book writes them "got / had".
  const right = items.map((it, i) => it.a.split("/").some((ok) => norm(answers[i]) === norm(ok)));
  return (
    <div className="card p-5">
      <div className="eyebrow">{t("practice.grammar")}</div>
      <h3 className="font-display text-2xl" lang="en" dir="ltr">
        {title}
      </h3>
      <ol className="mt-4 space-y-3" lang="en" dir="ltr">
        {items.map((it, i) => {
          const [before, after] = it.q.split("___");
          return (
            <li key={i} className="flex flex-wrap items-center gap-x-2 gap-y-1 leading-relaxed">
              <span className="num me-1 text-sm" style={{ color: "var(--muted)" }}>
                {i + 1}.
              </span>
              {before}
              <input
                value={answers[i]}
                onChange={(e) => {
                  const v = e.target.value;
                  setAnswers((a) => a.map((x, j) => (j === i ? v : x)));
                  setChecked(false);
                }}
                aria-label={t("practice.gap", { n: i + 1 })}
                autoCapitalize="off"
                autoCorrect="off"
                spellCheck={false}
                className="input w-32 px-2 py-1"
                style={checked ? { borderColor: right[i] ? "var(--success)" : "var(--danger)" } : undefined}
              />
              {after}
              {checked && !right[i] && (
                <span className="text-sm font-bold" style={{ color: "var(--success)" }}>
                  → {it.a}
                </span>
              )}
            </li>
          );
        })}
      </ol>
      <div className="mt-5 flex flex-wrap items-center gap-3">
        <button type="button" className="btn btn-primary" onClick={() => setChecked(true)}>
          <Icon name="check" size={18} /> {t("practice.check")}
        </button>
        {checked && (
          <span className="font-bold">
            {t("practice.result", { n: right.filter(Boolean).length, total: items.length })}
          </span>
        )}
      </div>
    </div>
  );
}
