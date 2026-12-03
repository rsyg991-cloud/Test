"""Levels existing recordings as new ones are made: every stretch of speech at the same level
(tts.level, so voices taking turns match), then the whole track at the same loudness as every
other (tts.write_mp3). Gains only: no line moves, so the timings in the JSON stay right.

    python loudness.py a0 b1          # public/books/<slug>/*.mp3
"""
import pathlib
import subprocess
import sys

import numpy as np

from tts import SR, level, write_mp3

REPO = pathlib.Path(__file__).resolve().parents[1]


def utterances(audio, frame=0.01, gap=0.25):
    """(start, end) samples of each stretch of speech: pauses shorter than `gap` stay inside."""
    n = int(SR * frame)
    rms = np.sqrt((audio[: len(audio) // n * n].reshape(-1, n) ** 2).mean(1))
    on = np.flatnonzero(rms > 0.004)
    if not len(on):
        return []
    out, start, last = [], on[0], on[0]
    for i in on[1:]:
        if (i - last) * frame > gap:
            out.append((start * n, (last + 1) * n))
            start = i
        last = i
    out.append((start * n, (last + 1) * n))
    return out


def level_track(audio):
    audio = audio.copy()
    for a, b in utterances(audio):
        if (b - a) / SR >= 0.15:
            audio[a:b] = level(audio[a:b])
    return audio


if __name__ == "__main__":
    for slug in sys.argv[1:]:
        for mp3 in sorted((REPO / "public" / "books" / slug).glob("*.mp3")):
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout
            write_mp3(level_track(np.frombuffer(raw, dtype=np.float32)), mp3)
        print(slug, "done", flush=True)
