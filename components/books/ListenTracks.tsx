"use client";

import { useEffect, useRef, useState } from "react";
import type { BookTrack } from "@/content/books";
import { useT } from "@/lib/i18n/client";
import { AudioPlayer, type AudioPlayerHandle } from "./AudioPlayer";

/**
 * The unit's recordings, as on the book's QR codes: a player per track and its script. Tapping a
 * line plays from there; the line being said is highlighted. A QR code's "#3.2" opens its track.
 */
export function ListenTracks({ tracks }: { tracks: BookTrack[] }) {
  const { t, locale } = useT();
  const [focus, setFocus] = useState<string | null>(null);
  useEffect(() => {
    const id = decodeURIComponent(window.location.hash.slice(1));
    if (id && tracks.some((t) => t.id === id)) {
      setFocus(id);
      document.getElementById(`track-${id}`)?.scrollIntoView({ block: "start" });
    }
  }, [tracks]);
  return (
    <div className="space-y-5">
      {tracks.map((tr) => (
        <Track key={tr.id} track={tr} title={locale === "ar" ? tr.titleAr : tr.title} focused={focus === tr.id} />
      ))}
      <p className="text-xs" style={{ color: "var(--muted)" }}>
        {t("listen.credit")}
      </p>
    </div>
  );
}

function Track({ track, title, focused }: { track: BookTrack; title: string; focused: boolean }) {
  const { t } = useT();
  const player = useRef<AudioPlayerHandle>(null);
  const [now, setNow] = useState(-1);
  const lines = track.sections.flatMap((s) => s.lines);
  const timed = lines.some((l) => l.start != null);
  // The line being said: the last one that has started.
  let active = -1;
  if (now > 0) lines.forEach((l, i) => l.start != null && l.start <= now && (active = i));
  let k = -1;
  return (
    <section id={`track-${track.id}`} className="card scroll-mt-24 p-4 sm:p-5" style={focused ? { borderColor: "var(--brand)", boxShadow: "var(--shadow)" } : undefined}>
      <div className="mb-3 flex items-baseline gap-3">
        <span className="chip num" style={{ background: "var(--brand-soft)", color: "var(--brand)" }}>
          {track.id}
        </span>
        <h3 className="font-bold">{title}</h3>
      </div>
      <AudioPlayer ref={player} src={track.src} title={title} duration={track.duration} onTime={setNow} />
      <details className="mt-4" open={focused || undefined}>
        <summary className="cursor-pointer text-sm font-bold" style={{ color: "var(--brand)" }}>
          {t("listen.script")}
        </summary>
        <div className="mt-3 space-y-4" lang="en" dir="ltr">
          {track.sections.map((s, si) => (
            <div key={si}>
              <div className="eyebrow mb-1.5">{s.heading}</div>
              <ul className="space-y-0.5">
                {s.lines.map((l) => {
                  k += 1;
                  const i = k;
                  const on = i === active;
                  return (
                    <li key={i}>
                      <button
                        type="button"
                        disabled={!timed || l.start == null}
                        onClick={() => l.start != null && player.current?.playFrom(Math.max(0, l.start - 0.3))}
                        className="w-full rounded-md px-2 py-1 text-start leading-relaxed transition-colors disabled:cursor-default"
                        style={on ? { background: "var(--highlighter)", color: "var(--on-highlighter)" } : undefined}
                      >
                        {l.speaker && <b className="me-1">{l.speaker}:</b>}
                        {l.text}
                        {l.repeat > 1 && (
                          <span className="num ms-2 text-xs" style={{ color: "var(--muted)" }}>
                            ×{l.repeat}
                          </span>
                        )}
                      </button>
                    </li>
                  );
                })}
              </ul>
            </div>
          ))}
        </div>
      </details>
    </section>
  );
}
