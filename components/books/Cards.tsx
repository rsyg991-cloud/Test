"use client";

import Link from "next/link";
import { useState, useTransition } from "react";
import { addUnitCards, reviewCard } from "@/app/actions/books";
import { Icon } from "@/components/icons";
import { useT } from "@/lib/i18n/client";
import type { Clip } from "./clip";
import { PlayButton } from "./WordList";

/** On a unit's page: put its words in the flashcards, then study them. */
export function UnitCards({ book, unit, words, inCards, due }: { book: string; unit: string; words: number; inCards: number; due: number }) {
  const { t, plural } = useT();
  const [count, setCount] = useState(inCards);
  const [pending, start] = useTransition();
  const all = count >= words;
  return (
    <div className="card p-5">
      <h3 className="font-display text-2xl">{t("cards.unitTitle")}</h3>
      <p className="mt-1" style={{ color: "var(--muted)" }}>
        {t("cards.unitBody")}
      </p>
      <p className="mt-3 font-semibold">{t("cards.inCards", { n: count, total: words })}</p>
      <div className="mt-4 flex flex-wrap gap-3">
        {!all && (
          <button
            type="button"
            className="btn btn-primary"
            disabled={pending}
            onClick={() =>
              start(async () => {
                const r = await addUnitCards(book, unit);
                if (r.ok) setCount(words);
              })
            }
          >
            <Icon name="cards" size={18} /> {pending ? t("common.pleaseWait") : plural("cards.add", words - count)}
          </button>
        )}
        {count > 0 && (
          <Link href={`/review?book=${book}&unit=${unit}`} className={all ? "btn btn-primary" : "btn btn-ghost"}>
            {t("cards.studyUnit")} <Icon name="arrow" size={18} />
          </Link>
        )}
      </div>
      {due > 0 && (
        <p className="mt-3 text-sm" style={{ color: "var(--muted)" }}>
          {plural("cards.dueHere", due)}
        </p>
      )}
    </div>
  );
}

export interface ReviewCardData {
  id: string;
  word: string;
  ar: string;
  example: string;
  source: string;
  clip?: Clip;
  exClip?: Clip;
}

const GRADES = [
  { grade: 0 as const, key: "forgot", color: "var(--danger)" },
  { grade: 3 as const, key: "hard", color: "var(--writing)" },
  { grade: 4 as const, key: "good", color: "var(--reading)" },
  { grade: 5 as const, key: "easy", color: "var(--listening)" },
] as const;

/** A review session: see the word, hear it, try to recall the meaning, then rate yourself. */
export function Review({ cards, back }: { cards: ReviewCardData[]; back: string }) {
  const { t, plural } = useT();
  const [queue, setQueue] = useState(cards);
  const [revealed, setRevealed] = useState(false);
  const [reviewed, setReviewed] = useState(0);
  const [pending, start] = useTransition();
  const card = queue[0];

  function grade(g: 0 | 3 | 4 | 5) {
    if (!card) return;
    start(async () => {
      await reviewCard(card.id, g);
      const rest = queue.slice(1);
      // A forgotten card comes back at the end of this session.
      setQueue(g === 0 ? [...rest, card] : rest);
      setReviewed((r) => r + 1);
      setRevealed(false);
    });
  }

  if (!card) {
    return (
      <div className="card animate-pop mx-auto max-w-md p-8 text-center">
        <div className="mx-auto grid size-16 place-items-center rounded-[10px]" style={{ background: "var(--highlighter)", color: "var(--on-highlighter)" }}>
          <Icon name="check" size={30} strokeWidth={3} />
        </div>
        <h2 className="mt-4 font-display text-2xl">{reviewed ? t("cards.cleared") : t("cards.nothing")}</h2>
        <p className="mt-2" style={{ color: "var(--muted)" }}>
          {reviewed ? plural("cards.clearedBody", reviewed) : t("cards.nothingBody")}
        </p>
        <Link href={back} className="btn btn-primary mt-6">
          {t("common.back")}
        </Link>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-lg">
      <div className="mb-3 flex justify-between text-sm font-semibold" style={{ color: "var(--muted)" }}>
        <span>{t("cards.left", { n: queue.length })}</span>
        <span>{t("cards.reviewed", { n: reviewed })}</span>
      </div>
      <div className="card animate-rise p-8 text-center" key={card.id + queue.length}>
        <div className="eyebrow">{card.source}</div>
        <div className="mt-2 flex items-center justify-center gap-3">
          <h2 className="font-display text-4xl" lang="en" dir="ltr">
            {card.word}
          </h2>
          <PlayButton clip={card.clip} label={t("words.listen", { word: card.word })} />
        </div>
        {revealed ? (
          <div className="animate-rise mt-6">
            <p className="ar text-2xl font-bold" lang="ar" dir="rtl">
              {card.ar}
            </p>
            {card.example && (
              <div className="mt-4 flex items-center justify-center gap-2">
                <p className="italic" style={{ color: "var(--muted)" }} lang="en" dir="ltr">
                  {card.example}
                </p>
                <PlayButton clip={card.exClip} label={t("words.listen", { word: card.example })} size={32} />
              </div>
            )}
          </div>
        ) : (
          <p className="mt-6" style={{ color: "var(--muted)" }}>
            {t("cards.recall")}
          </p>
        )}
      </div>
      {revealed ? (
        <div className="mt-5 grid grid-cols-4 gap-2">
          {GRADES.map((g) => (
            <button key={g.grade} type="button" disabled={pending} onClick={() => grade(g.grade)} className="rounded-[10px] border-2 p-3 text-center transition-transform active:scale-95" style={{ borderColor: g.color }}>
              <div className="font-bold" style={{ color: g.color }}>
                {t(`cards.grades.${g.key}`)}
              </div>
            </button>
          ))}
        </div>
      ) : (
        <button type="button" className="btn btn-primary mt-5 w-full py-3.5" onClick={() => setRevealed(true)}>
          <Icon name="eye" size={18} /> {t("cards.show")}
        </button>
      )}
    </div>
  );
}
