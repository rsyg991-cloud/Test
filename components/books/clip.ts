"use client";

/**
 * Plays one line of a recording on its own (a word, an example, a sentence): the track's file from
 * the line's start to its end. One shared <audio> for the whole page, so a new tap stops the last
 * clip, and full-track players pause (they listen for PLAYING_EVENT).
 */
export interface Clip {
  src: string;
  start: number;
  end: number;
}

export const PLAYING_EVENT = "balbal-audio-playing";

// Every line in a track has at least 0.4 s of silence before it and 0.8 s after it (books/audio.py),
// so a clip starts a little early and ends a little late: phones and Bluetooth speakers take a
// moment to start sounding, which would otherwise swallow the first sound of the word.
const LEAD = 0.3;
const TAIL = 0.2;

let el: HTMLAudioElement | null = null;
let stopAt = 0;
let frame = 0;
let current: Clip | null = null;
const listeners = new Set<(c: Clip | null) => void>();

const notify = () => listeners.forEach((f) => f(current));

/** Called with the clip that is playing, or null when it stops. Returns an unsubscribe. */
export function onClipChange(f: (c: Clip | null) => void) {
  listeners.add(f);
  return () => listeners.delete(f);
}

function watch() {
  if (!el) return;
  if (el.currentTime >= stopAt || el.paused) {
    el.pause();
    current = null;
    notify();
    return;
  }
  frame = requestAnimationFrame(watch);
}

export function stopClip() {
  cancelAnimationFrame(frame);
  el?.pause();
  current = null;
  notify();
}

export async function playClip(clip: Clip, rate = 1) {
  if (!el) {
    el = new Audio();
    el.preload = "auto";
  }
  cancelAnimationFrame(frame);
  window.dispatchEvent(new CustomEvent(PLAYING_EVENT, { detail: "clip" }));
  const a = el;
  if (!a.src.endsWith(clip.src)) {
    a.src = clip.src;
    await new Promise<void>((resolve) => {
      const done = () => {
        a.removeEventListener("loadedmetadata", done);
        resolve();
      };
      a.addEventListener("loadedmetadata", done);
      a.load();
    });
  }
  a.playbackRate = rate;
  const from = Math.max(0, clip.start - LEAD);
  if (Math.abs(a.currentTime - from) > 0.01) {
    // Play only once the jump is done, so nothing from the old position sounds first.
    await new Promise<void>((resolve) => {
      const done = () => {
        a.removeEventListener("seeked", done);
        resolve();
      };
      a.addEventListener("seeked", done);
      a.currentTime = from;
      setTimeout(done, 400);
    });
  }
  stopAt = clip.end + TAIL;
  current = clip;
  notify();
  try {
    await a.play();
    frame = requestAnimationFrame(watch);
  } catch {
    current = null;
    notify();
  }
}

// A full-track player starting stops the clip.
if (typeof window !== "undefined") {
  window.addEventListener(PLAYING_EVENT, (e) => {
    if ((e as CustomEvent<string>).detail !== "clip" && current) stopClip();
  });
}
