"use client";

import { useEffect, useRef, useState } from "react";
import { Icon } from "@/components/icons";

/**
 * Scroll reveal for the landing page: every `.reveal` element fades up once it enters the screen.
 * Elements already on screen are shown at once, so nothing flashes; without JavaScript all stay visible.
 */
export function RevealRoot() {
  useEffect(() => {
    const root = document.documentElement;
    const els = Array.from(document.querySelectorAll<HTMLElement>(".reveal"));
    for (const el of els) if (el.getBoundingClientRect().top < window.innerHeight * 0.92) el.classList.add("in");
    root.classList.add("reveal-on");
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries)
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
      },
      { threshold: 0.12, rootMargin: "0px 0px -6% 0px" },
    );
    for (const el of els) if (!el.classList.contains("in")) io.observe(el);
    return () => {
      io.disconnect();
      root.classList.remove("reveal-on");
    };
  }, []);
  return null;
}

/** A number that counts up from zero the first time it is seen. */
export function CountUp({ to, prefix = "", suffix = "", locale }: { to: number; prefix?: string; suffix?: string; locale: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const fmt = (n: number) => `${prefix}${new Intl.NumberFormat(locale === "ar" ? "ar-SA-u-nu-latn" : "en").format(n)}${suffix}`;
  const [text, setText] = useState(fmt(to));
  useEffect(() => {
    const el = ref.current;
    if (!el || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    setText(fmt(0));
    let raf = 0;
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      io.disconnect();
      const t0 = performance.now();
      const tick = (t: number) => {
        const p = Math.min(1, (t - t0) / 1400);
        setText(fmt(Math.round(to * (1 - Math.pow(1 - p, 3)))));
        if (p < 1) raf = requestAnimationFrame(tick);
      };
      raf = requestAnimationFrame(tick);
    });
    io.observe(el);
    return () => {
      io.disconnect();
      cancelAnimationFrame(raf);
    };
  }, [to]);
  return (
    <span ref={ref} className="num" dir="ltr">
      {text}
    </span>
  );
}

/**
 * The brand video in a phone frame: plays muted and looped while on screen (not with reduced motion);
 * the sound button restarts it from the beginning with sound.
 */
export function HeroVideo({ src, poster, label, soundOn, soundOff }: { src: string; poster: string; label: string; soundOn: string; soundOff: string }) {
  const ref = useRef<HTMLVideoElement>(null);
  const [muted, setMuted] = useState(true);
  const [playing, setPlaying] = useState(false);

  useEffect(() => {
    const v = ref.current;
    if (!v) return;
    v.muted = true;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const io = new IntersectionObserver(([e]) => (e.isIntersecting ? v.play().catch(() => {}) : v.pause()), { threshold: 0.3 });
    io.observe(v);
    return () => io.disconnect();
  }, []);

  const toggle = () => {
    const v = ref.current;
    if (!v) return;
    if (v.muted || v.paused) {
      if (v.muted) v.currentTime = 0;
      v.muted = false;
      v.play().catch(() => {});
      setMuted(false);
    } else {
      v.muted = true;
      setMuted(true);
    }
  };

  return (
    <div className="phone-frame">
      <video
        ref={ref}
        muted
        loop
        playsInline
        preload="metadata"
        poster={poster}
        aria-label={label}
        onPlay={() => setPlaying(true)}
        onPause={() => setPlaying(false)}
      >
        <source src={src} type="video/mp4" />
      </video>
      <button type="button" onClick={toggle} className="sound-btn" aria-pressed={!muted}>
        <span className={`sound-dot ${playing && !muted ? "on" : ""}`} aria-hidden="true">
          <i />
          <i />
          <i />
        </span>
        <Icon name={muted ? "volume" : "pause"} size={18} />
        {muted ? soundOn : soundOff}
      </button>
    </div>
  );
}
