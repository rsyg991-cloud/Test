"use client";

import { forwardRef, useEffect, useImperativeHandle, useRef, useState } from "react";
import { Icon } from "@/components/icons";
import { useT } from "@/lib/i18n/client";
import { PLAYING_EVENT as PLAYING } from "./clip";

const SPEEDS = [0.75, 1] as const;

export interface AudioPlayerHandle {
  /** Jump to a moment and play from there. */
  playFrom: (seconds: number) => void;
}

const clock = (s: number) => {
  if (!Number.isFinite(s) || s < 0) s = 0;
  const m = Math.floor(s / 60);
  return `${m}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
};

/**
 * One recording: play/pause, a seek bar, the time and a slower speed. Native <audio> underneath.
 * Starting one player pauses the others on the page, and any single-line clip (./clip.ts).
 * `onTime` reports the position, so the script can highlight the line being said.
 */
export const AudioPlayer = forwardRef<AudioPlayerHandle, { src: string; title: string; duration: number | null; onTime?: (s: number) => void }>(function AudioPlayer(
  { src, title, duration, onTime },
  ref,
) {
  const { t } = useT();
  const audio = useRef<HTMLAudioElement>(null);
  const [playing, setPlaying] = useState(false);
  const [time, setTime] = useState(0);
  const [total, setTotal] = useState(duration ?? 0);
  const [speed, setSpeed] = useState<(typeof SPEEDS)[number]>(1);

  useEffect(() => {
    const el = audio.current;
    const others = (e: Event) => {
      if ((e as CustomEvent<string>).detail !== src) el?.pause();
    };
    window.addEventListener(PLAYING, others);
    return () => window.removeEventListener(PLAYING, others);
  }, [src]);

  useEffect(() => {
    if (audio.current) audio.current.playbackRate = speed;
  }, [speed]);

  useImperativeHandle(ref, () => ({
    playFrom: (seconds: number) => {
      const el = audio.current;
      if (!el) return;
      el.currentTime = seconds;
      window.dispatchEvent(new CustomEvent(PLAYING, { detail: src }));
      void el.play();
    },
  }));

  const toggle = () => {
    const el = audio.current;
    if (!el) return;
    if (el.paused) {
      window.dispatchEvent(new CustomEvent(PLAYING, { detail: src }));
      void el.play();
    } else el.pause();
  };

  return (
    <div className="flex flex-wrap items-center gap-3" dir="ltr">
      <audio
        ref={audio}
        src={src}
        preload="metadata"
        onPlay={() => setPlaying(true)}
        onPause={() => setPlaying(false)}
        onEnded={() => setPlaying(false)}
        onTimeUpdate={(e) => {
          setTime(e.currentTarget.currentTime);
          onTime?.(e.currentTarget.currentTime);
        }}
        onLoadedMetadata={(e) => Number.isFinite(e.currentTarget.duration) && setTotal(e.currentTarget.duration)}
      />
      <button
        type="button"
        onClick={toggle}
        aria-label={t(playing ? "audio.pause" : "audio.play", { title })}
        className="grid size-12 shrink-0 place-items-center rounded-full transition-transform active:scale-95"
        style={{ background: "var(--listening)", color: "var(--on-skill)" }}
      >
        <Icon name={playing ? "pause" : "play"} size={22} />
      </button>
      <div className="flex min-w-[10rem] flex-1 items-center gap-3">
        <input
          type="range"
          min={0}
          max={Math.max(total, 0.1)}
          step={0.1}
          value={Math.min(time, total || time)}
          onChange={(e) => {
            const v = Number(e.target.value);
            if (audio.current) audio.current.currentTime = v;
            setTime(v);
          }}
          aria-label={t("audio.seek", { title })}
          aria-valuetext={`${clock(time)} / ${clock(total)}`}
          className="h-2 min-w-0 flex-1 cursor-pointer accent-[var(--listening)]"
        />
        <span className="num shrink-0 text-sm tabular-nums" style={{ color: "var(--muted)" }}>
          {clock(time)} / {clock(total)}
        </span>
      </div>
      <div role="group" aria-label={t("audio.speed")} className="flex shrink-0 overflow-hidden rounded-[6px] border" style={{ borderColor: "var(--line)" }}>
        {SPEEDS.map((s) => (
          <button
            key={s}
            type="button"
            aria-pressed={speed === s}
            onClick={() => setSpeed(s)}
            className="num px-2.5 py-1.5 text-xs font-bold"
            style={speed === s ? { background: "var(--ink)", color: "var(--bg)" } : { color: "var(--muted)" }}
          >
            {s}×
          </button>
        ))}
      </div>
    </div>
  );
});
