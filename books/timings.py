"""
Finds where each line starts and ends in recordings made before audio.py stored timings, so the
site can play one word or one sentence on its own.

  python timings.py a0 b1 b2      # adds start/end to every line in content/books/<slug>.audio.json

Each track is a known script: lines in order, each said `repeat` times, with the pauses audio.py
put between them (0.8 s between repeats, the line's own pause after it, 1.2 s between sections).
The script finds every silence in the mp3 and picks, with dynamic programming, the silences that
best match those pauses; the other silences are pauses inside a sentence. A track whose best match
is still poor keeps no timings (the site then plays the whole track), and is listed at the end.
New recordings don't need this: audio.py writes the timings while it records.
"""
import json
import re
import pathlib
import subprocess
import sys

import numpy as np

REPO = pathlib.Path(__file__).resolve().parent.parent
RATE = 16000
FRAME = 0.01  # seconds
PAD_START, PAD_END = 0.15, 0.12  # seconds added around each detected line
VOICE_TAIL = 0.25  # Kokoro ends each line with about this much silence of its own


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def silences(audio, min_len=0.3):
    """(start, end) of every stretch quieter than -42 dB below the track's peak, at least min_len long."""
    n = int(RATE * FRAME)
    frames = audio[: len(audio) // n * n].reshape(-1, n)
    rms = np.sqrt((frames ** 2).mean(axis=1)) + 1e-9
    db = 20 * np.log10(rms / rms.max())
    quiet = db < -42
    out, start = [], None
    for i, q in enumerate(np.append(quiet, False)):
        if q and start is None:
            start = i
        elif not q and start is not None:
            if (i - start) * FRAME >= min_len:
                out.append((start * FRAME, i * FRAME))
            start = None
    return out, len(frames) * FRAME


def utterances(track):
    """Every utterance in order: (line index, repeat number, expected pause after it or None = automatic).
    `track` is audio.py's own track (its segments carry the pauses)."""
    out = []
    flat = 0
    sections = [dict(lines=segs) for _, segs in track["sections"]]
    for si, sec in enumerate(sections):
        for li, line in enumerate(sec["lines"]):
            for r in range(line["repeat"]):
                last = r == line["repeat"] - 1
                pause = 0.8 if not last else line.get("pause")
                out.append(dict(line=flat, rep=r, pause=pause, gap="___" in line["text"].rstrip(" .?!"), end_gap=line["text"].rstrip(" .?!").endswith("___"), end_of_section=last and li == len(sec["lines"]) - 1))
            flat += 1
    return out


def expected_gap(u, length):
    """The pause audio.py put after utterance u (its length in seconds is measured)."""
    if u["pause"] is not None:
        p = u["pause"]
    else:
        p = max(1.4, 1.1 * length)
    # a ___ at the end of a line is a 1.2 s pause that runs into the pause after it
    return p + (1.2 if u["end_of_section"] else 0) + (1.2 if u["end_gap"] else 0) + VOICE_TAIL


def align(track, sil, total):
    """Choose len(utts)-1 silences as boundaries. Returns [(start, end)] per utterance and the mean cost."""
    utts = utterances(track)
    n = len(utts)
    # speech runs from the end of the leading silence to the start of the trailing one
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    inner = [s for s in sil if s[0] >= lead and s[1] < total - 0.05]
    tail = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    m = len(inner)
    if n == 1:
        return [(lead, tail)], 0.0
    if m < n - 1:
        return None, None

    def internal_cost(s, u):
        d = s[1] - s[0]
        if u["gap"] and 0.9 < d < 2.1:  # a ___ is a 1.2 s pause inside the line
            return 0.0
        return max(0.0, d - 0.55) * 3

    INF = float("inf")
    # dp[k][j]: utterances 0..k placed, boundary k (after utterance k) is silence j
    dp = np.full((n - 1, m), INF)
    back = np.full((n - 1, m), -1, dtype=int)
    for j in range(m):
        start = lead
        length = inner[j][0] - start
        if length <= 0.1:
            continue
        c = sum(internal_cost(inner[i], utts[0]) for i in range(j))
        c += abs((inner[j][1] - inner[j][0]) - expected_gap(utts[0], length))
        dp[0][j] = c
    for k in range(1, n - 1):
        u = utts[k]
        for j in range(k, m):
            best, arg = INF, -1
            acc = 0.0
            for jp in range(j - 1, k - 2, -1):
                if jp < j - 1:
                    acc += internal_cost(inner[jp + 1], u)
                if dp[k - 1][jp] == INF:
                    continue
                length = inner[j][0] - inner[jp][1]
                if length <= 0.1:
                    continue
                c = dp[k - 1][jp] + acc + abs((inner[j][1] - inner[j][0]) - expected_gap(u, length))
                if c < best:
                    best, arg = c, jp
                if acc > 30:
                    break
            dp[k][j], back[k][j] = best, arg
    # the last utterance runs from the last boundary to the tail; silences after it are internal
    best, arg = INF, -1
    for j in range(m):
        if dp[n - 2][j] == INF:
            continue
        c = dp[n - 2][j] + sum(internal_cost(inner[i], utts[-1]) for i in range(j + 1, m))
        if c < best:
            best, arg = c, j
    if arg < 0:
        return None, None
    bounds = [0] * (n - 1)
    j = arg
    for k in range(n - 2, -1, -1):
        bounds[k] = j
        j = back[k][j]
    spans = []
    start = lead
    for k in range(n):
        end = inner[bounds[k]][0] if k < n - 1 else tail
        spans.append((start, end))
        if k < n - 1:
            start = inner[bounds[k]][1]
    return spans, best / n


def main(slugs):
    sys.path.insert(0, str(REPO / "books"))
    import audio as rec
    poor = []
    for slug in slugs:
        path = REPO / "content" / "books" / f"{slug}.audio.json"
        data = json.loads(path.read_text())
        mod = rec.load(slug)
        script = {t["id"]: t for t in (rec.a0_tracks(mod) if slug == "a0" else rec.level_tracks(mod))}
        done = 0
        for t in data["tracks"]:
            mp3 = REPO / "public" / t["src"].lstrip("/")
            lines = [l for s in t["sections"] for l in s["lines"]]
            for l in lines:
                l.pop("start", None)
                l.pop("end", None)
            if not mp3.exists():
                continue
            src = script.get(t["id"])
            if src is None or [x["text"] for _, segs in src["sections"] for x in segs] != [l["text"] for l in lines]:
                poor.append(f"{slug} {t['id']} (script changed)")
                continue
            audio = decode(mp3)
            sil, total = silences(audio)
            spans, cost = align(src, sil, total)
            if spans is None or cost > 0.35:
                poor.append(f"{slug} {t['id']} ({'no fit' if cost is None else f'{cost:.2f}'})")
                continue
            for i, (u, (a, b)) in enumerate(zip(utterances(src), spans)):
                if u["rep"] == 0:
                    # Soft first sounds (f, p, h) sit under the silence threshold: start a little early.
                    prev_end = spans[i - 1][1] if i else 0.0
                    nxt = spans[i + 1][0] if i + 1 < len(spans) else total
                    lines[u["line"]]["start"] = round(max(a - PAD_START, (prev_end + a) / 2), 2)
                    lines[u["line"]]["end"] = round(min(b + PAD_END, (b + nxt) / 2), 2)
            done += 1
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{slug}: timings for {done}/{len(data['tracks'])} tracks", flush=True)
    if poor:
        print("no timings (the whole track plays):", ", ".join(poor))


if __name__ == "__main__":
    main(sys.argv[1:])
