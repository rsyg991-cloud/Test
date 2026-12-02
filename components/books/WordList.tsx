"use client";

import { useEffect, useState } from "react";
import { Icon } from "@/components/icons";
import { useT } from "@/lib/i18n/client";
import { onClipChange, playClip, type Clip } from "./clip";

export interface WordRow {
  pic: string | null;
  color: string | null;
  en: string;
  ar: string | null;
  ex: string | null;
  num?: number;
  stress?: string;
  clip?: Clip;
  exClip?: Clip;
}

const same = (a: Clip | null, b?: Clip) =>
  !!a && !!b && a.src === b.src && a.start === b.start;

/** Follows the clip that is playing, to show which word is being said. */
export function usePlaying() {
  const [playing, setPlaying] = useState<Clip | null>(null);
  useEffect(() => {
    const off = onClipChange(setPlaying);
    return () => {
      off();
    };
  }, []);
  return playing;
}

/** A round play button for one clip. */
export function PlayButton({
  clip,
  label,
  size = 40,
}: {
  clip?: Clip;
  label: string;
  size?: number;
}) {
  const playing = usePlaying();
  const on = same(playing, clip);
  if (!clip) return null;
  return (
    <button
      type="button"
      onClick={() => void playClip(clip)}
      aria-label={label}
      className="grid shrink-0 place-items-center rounded-full transition-transform active:scale-95"
      style={{
        width: size,
        height: size,
        background: on ? "var(--listening)" : "var(--brand-soft)",
        color: on ? "var(--on-skill)" : "var(--brand)",
      }}
    >
      <Icon name="volume" size={Math.round(size * 0.45)} />
    </button>
  );
}

/** The unit's words: tap a word to hear it, tap its example to hear the sentence. */
export function WordList({ words }: { words: WordRow[] }) {
  const { t } = useT();
  const playing = usePlaying();
  const [showAr, setShowAr] = useState(true);
  return (
    <div>
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <p className="text-sm" style={{ color: "var(--muted)" }}>
          {t("words.tapHint")}
        </p>
        <button
          type="button"
          onClick={() => setShowAr((v) => !v)}
          className="btn btn-ghost px-3 py-1.5 text-sm"
          aria-pressed={!showAr}
        >
          <Icon name="eye" size={16} />{" "}
          {showAr ? t("words.hideMeanings") : t("words.showMeanings")}
        </button>
      </div>
      <ol className="grid gap-2 md:grid-cols-2">
        {words.map((w, i) => (
          <li
            key={`${w.en}-${i}`}
            className="card flex items-start gap-3 p-3"
            style={
              same(playing, w.clip) || same(playing, w.exClip)
                ? { borderColor: "var(--listening)" }
                : undefined
            }
          >
            <span
              className="grid size-11 shrink-0 place-items-center rounded-[10px] text-2xl"
              style={{ background: w.color ?? "var(--surface-2)" }}
              aria-hidden="true"
            >
              {w.pic ??
                (w.num != null ? (
                  <span className="num text-base font-bold">{w.num}</span>
                ) : null)}
            </span>
            <div className="min-w-0 flex-1">
              <div className="inline-flex flex-wrap items-baseline gap-x-2" dir="ltr">
                <button
                  type="button"
                  disabled={!w.clip}
                  onClick={() => w.clip && void playClip(w.clip)}
                  className="text-start text-lg font-bold leading-snug disabled:cursor-default"
                  lang="en"
                  dir="ltr"
                >
                  {w.en}
                </button>
                {w.stress && (
                  <span
                    className="num text-xs"
                    lang="en"
                    style={{ color: "var(--muted)" }}
                    title={t("words.stress")}
                  >
                    {w.stress}
                  </span>
                )}
              </div>
              {showAr && w.ar && (
                <div
                  className="ar text-base font-semibold"
                  lang="ar"
                  dir="rtl"
                  style={{ color: "var(--muted)" }}
                >
                  {w.ar}
                </div>
              )}
              {w.ex && (
                <button
                  type="button"
                  disabled={!w.exClip}
                  onClick={() => w.exClip && void playClip(w.exClip)}
                  className="mt-1 block text-start text-sm leading-relaxed disabled:cursor-default"
                  lang="en"
                  dir="ltr"
                  style={{ color: "var(--ink)" }}
                >
                  {w.ex}
                </button>
              )}
            </div>
            <PlayButton
              clip={w.clip}
              label={t("words.listen", { word: w.en })}
            />
          </li>
        ))}
      </ol>
    </div>
  );
}
