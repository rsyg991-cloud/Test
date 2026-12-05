"""Builds the grammar reels from spec.py.
  build.py jobs [slug...]   writes cache/jobs-ar.json and cache/jobs-en.json (what to synthesise)
  build.py make slug        mixes the audio, writes out/<slug>.html + out/<slug>.wav (needs the voices in cache/)
Then: mux.sh <slug> renders the HTML and adds the audio. Everything is written under $BALBAL_VIDEO_WORK."""
import hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from spec import REELS, HOOK_REF

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
REPO = SKILL.parents[2]  # <repo>/.claude/skills/balbal-video
PUBLIC = REPO / "public"
WORK = Path(os.environ.get("BALBAL_VIDEO_WORK", "/tmp/balbal-video"))  # voices and renders live here, never in the repo
CACHE, OUT = WORK / "cache", WORK / "out"
SR = 48000


def template(name):
    """A template with its font links pointed at this checkout (the Thmanyah files stay in app/fonts, never copied)."""
    return (SKILL / "templates" / name).read_text().replace("{{REPO}}", str(REPO))


def assets():
    """Images the templates load from next to the HTML: the mark, and the covers as c0..c7.png / cover-b1.png."""
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(PUBLIC / "brand" / "balbal-mark.svg", OUT / "balbal-mark.svg")
    for i, slug in enumerate(["a0", "b1", "b2", "b3", "b4", "b5", "b6", "b7"]):
        im = Image.open(PUBLIC / "media" / "covers" / f"{slug}.webp").convert("RGB")
        im.save(OUT / f"c{i}.png")
        im.save(OUT / f"cover-{slug}.png")


def key(kind, text):
    return CACHE / f"{kind}-{hashlib.sha1(text.encode()).hexdigest()[:12]}.wav"


def say(text):
    """How the English voice should read a chunk (the screen keeps the real spelling)."""
    if text == "ate":
        return "eight"
    return re.sub(r"\bAbha\b", "Ab-ha", text)


def chunks(text):
    """English text split for a slower pace: "go | went || eat | ate" -> [(gap_before, "go"), (0.4, "went"), (0.8, "eat"), ...]."""
    out, gap = [], 0.0
    for tok in re.split(r"(\|\|?)", text):
        if tok == "|":
            gap = 0.4
        elif tok == "||":
            gap = 0.8
        elif tok.strip():
            out.append((gap, say(tok.strip()))); gap = 0.0
    return out


def jobs(slugs):
    CACHE.mkdir(parents=True, exist_ok=True)
    hook = key("ar", HOOK_REF)
    if not hook.exists():
        shutil.copy(SKILL / "assets" / "voice-ref.wav", hook)
    ar, en = [], []
    for slug in slugs:
        for sc in REELS[slug]["scenes"]:
            for s in sc["segs"]:
                if s[0] == "ar":
                    ar.append([s[1], str(key("ar", s[1]))])
                elif s[0] == "en":
                    en.extend([c, str(key("en", c))] for _, c in chunks(s[1]))
    for name, lst in (("ar", ar), ("en", en)):
        seen, uniq = set(), []
        for t, p in lst:
            if p not in seen:
                seen.add(p); uniq.append([t, p])
        json.dump(uniq, open(CACHE / f"jobs-{name}.json", "w"), ensure_ascii=False, indent=0)
        print(name, len(uniq), "lines,", sum(not Path(p).exists() for _, p in uniq), "to make")


def load(path, start=None, end=None):
    if start is None and not Path(path).exists() and os.environ.get("DRY"):  # preview: silence in place of a missing voice
        return np.full(int(3.5 * SR), 1e-3, np.float32)
    cmd = ["ffmpeg", "-v", "error"]
    if start is not None:
        cmd += ["-ss", str(start), "-to", str(end)]
    cmd += ["-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32).copy()
    if start is not None:  # short fades so a cut never clicks
        n = int(0.03 * SR); a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n)
    return a


def level(a, target_db):
    frames = a[: len(a) // 480 * 480].reshape(-1, 480)
    rms = np.sqrt((frames ** 2).mean(1))
    active = rms[rms > rms.max() * 0.1]
    cur = 20 * np.log10(np.sqrt((active ** 2).mean()) + 1e-9)
    return a * 10 ** ((target_db - cur) / 20)


def _env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(t / attack, 1) * np.exp(-t / decay)


def _whoosh():
    n = int(0.45 * SR)
    noise = np.random.default_rng(1).standard_normal(n).astype(np.float32)
    k = np.exp(-np.linspace(0, 1, 64) ** 2 * 8); k /= k.sum()  # soft low-pass
    a = np.convolve(noise, k, "same") * np.sin(np.linspace(0, np.pi, n)) ** 2
    return (a / np.abs(a).max() * 10 ** (-26 / 20)).astype(np.float32)


def _tone(freqs, dur, decay, db):
    n = int(dur * SR); t = np.arange(n) / SR
    a = sum(np.sin(2 * np.pi * f * t) for f in freqs) * _env(n, 0.004, decay)
    return (a / np.abs(a).max() * 10 ** (db / 20)).astype(np.float32)


SFX = {"whoosh": _whoosh,
       "tap": lambda: _tone([1800], 0.06, 0.015, -24),
       "pop": lambda: _tone([660, 990], 0.18, 0.05, -26),
       "ding": lambda: _tone([1047, 1568], 0.7, 0.18, -22),
       "tick": lambda: _tone([1250, 2500], 0.09, 0.02, -19),
       "wrong": lambda: _tone([196, 208], 0.35, 0.12, -22)}

def music(n, voice):
    """A soft bed: warm four-chord pad with a gentle plucked pulse, ducked under the voice, faded at both ends."""
    t = np.arange(n) / SR
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[53, 57, 60, 64], [48, 55, 60, 64], [45, 52, 55, 60], [43, 50, 55, 59]]  # Fmaj7 C Am7 G
    bar = 4.0
    pad = np.zeros(n, np.float32)
    for ci in range(int(n / SR / bar) + 2):
        notes = chords[ci % 4]
        a, b = int(ci * bar * SR), int(min(n, (ci + 1) * bar * SR + SR))
        if a >= n:
            break
        tt = t[a:b] - ci * bar
        env = np.minimum(tt / 0.8, 1) * np.minimum(np.maximum((bar + 1 - tt) / 1.0, 0), 1)
        for m in notes:
            f = hz(m)
            pad[a:b] += (np.sin(2 * np.pi * f * tt) + np.sin(2 * np.pi * (f + 0.6) * tt) + 0.25 * np.sin(4 * np.pi * f * tt)) * env * 0.12
        for k in range(8):  # plucks on the eighths, arpeggiating the chord an octave up
            st = int((ci * bar + k * 0.5) * SR)
            if st >= n:
                break
            ln = min(int(0.45 * SR), n - st); tp = np.arange(ln) / SR
            f = hz(notes[k % 4] + 12)
            pad[st:st + ln] += np.sin(2 * np.pi * f * tp) * np.exp(-tp / 0.12) * (0.16 if k % 2 == 0 else 0.09)
    pad /= np.abs(pad).max() + 1e-9
    w = int(0.25 * SR)
    env = np.sqrt(np.convolve(voice ** 2, np.ones(w) / w, "same"))
    duck = 1 - 0.55 * np.clip(env / (env.max() * 0.25 + 1e-9), 0, 1)
    fade = np.minimum(np.minimum(t / 1.5, 1), np.clip((t[-1] - t) / 2.5, 0, 1))
    return (pad * duck * fade * 10 ** (-27 / 20)).astype(np.float32)


GAP = {("ar", "pause"): 0.15, ("pause", "ar"): 0.15, ("pause", "book"): 0.0, ("book", "pause"): 0.0, ("ar", "en"): 0.3, ("en", "ar"): 0.4, ("ar", "ar"): 0.3, ("en", "en"): 0.3, ("ar", "book"): 0.45, ("book", "ar"): 0.5}


def make(slug):
    reel = REELS[slug]
    t, prev, pieces, scenes_t = 0.4, None, [], []
    for si, sc in enumerate(reel["scenes"]):
        if si:
            t += 0.55
        starts, subst, durs = [], [], []
        for j, s in enumerate(sc["segs"]):
            kind = s[0]
            if j and prev:
                t += GAP.get((prev, kind), 0.3)
            subs = [0.0]
            if kind == "pause":  # silence, e.g. a countdown: ("pause", seconds)
                a = np.zeros(int(s[1] * SR), np.float32)
            elif kind == "book":
                a = level(load(PUBLIC / s[1].lstrip("/"), s[2], s[3]), -21)
            elif kind == "en":
                parts, subs = [], []
                for gap, c in chunks(s[1]):
                    if parts:
                        parts.append(np.zeros(int(gap * SR), np.float32))
                    subs.append(sum(len(x) for x in parts) / SR)
                    parts.append(level(load(key("en", c)), -21))
                a = np.concatenate(parts)
            else:
                a = level(load(key(kind, s[1])), -20)
            starts.append(round(t, 3))
            durs.append(len(a) / SR)
            subst.append([round(t + x, 3) for x in subs])
            pieces.append((t, a))
            t += len(a) / SR
            prev = kind
        scenes_t.append(dict(starts=starts, subs=subst, durs=durs, end=round(t, 3)))
    T = round(t + 2.6, 2)
    mix = np.zeros(int(T * SR) + SR, dtype=np.float32)
    for st, a in pieces:
        i = int(st * SR); mix[i:i + len(a)] += a
    mix = mix[: int(T * SR)]

    # HTML: absolute times from segment index + delay
    blocks = []
    for si, (sc, tm) in enumerate(zip(reel["scenes"], scenes_t)):
        s_in = 0 if si == 0 else round(tm["starts"][0] - 0.2, 2)
        s_out = T + 5 if si == len(reel["scenes"]) - 1 else round(scenes_t[si + 1]["starts"][0] - 0.2, 2)

        def absolute(m):
            c, k = (m.group(1).split(":") + ["0"])[:2]
            c, d = int(c), 0.0
            dm = re.match(r'\s*data-d="(-?[\d.]+)"', m.group(2))
            if dm:
                d = float(dm.group(1))
            return f'data-in="{round(tm["subs"][c][int(k)] + d + 0.05, 2)}"' + re.sub(r'^\s*data-d="-?[\d.]+"', "", m.group(2))
        html = re.sub(r'data-c="([\d:]+)"((?:\s*data-d="-?[\d.]+")?)', absolute, sc["html"])
        talk = ""
        if sc.get("talk") is not None:
            i = sc["talk"]
            talk = f' data-talk="{tm["starts"][i]}" data-talkend="{round(tm["starts"][i] + tm["durs"][i], 2)}"'
        cls = "scene " + sc.get("cls", "")
        style = ' style="gap:34px"' if sc.get("talk") is not None else (' style="gap:40px"' if sc.get("cls") == "cta" else "")
        blocks.append(f'<div class="{cls.strip()}" data-in="{s_in}" data-out="{s_out}"{talk}{style}>{html}\n</div>')
    assets()
    page = template(reel.get("template") or "past-simple.html")
    page = re.sub(r"<title>.*?</title>", f"<title>{reel['tag']} reel</title>", page)
    page = re.sub(r'<div class="tag">.*?</div>', f'<div class="tag">{reel["tag"]}</div>', page)
    body_start = page.index("<!-- 1.")
    body_end = page.index('<div class="bar">')
    page = page[:body_start] + "\n".join(blocks) + "\n\n" + page[body_end:]
    page = page.replace("const T = 52;", f"const T = {T}; window.T = T;")
    page = page.replace('const waves = [...document.querySelectorAll("#wave i")];', "")
    page = page.replace(
        '  const talking = t > 32.6 && t < 43.4;\n  waves.forEach((w, i) => { w.style.height = talking ? `${16 + 40 * Math.abs(Math.sin(t * 9 + i * 1.3))}px` : "16px"; });',
        '  for (const s of scenes) if (s.dataset.talk) { const on = t > +s.dataset.talk && t < +s.dataset.talkend; s.querySelectorAll(".wave i").forEach((w, i) => { w.style.height = on ? `${16 + 40 * Math.abs(Math.sin(t * 9 + i * 1.3))}px` : "16px"; }); }')
    assert "talking" not in page and "window.T" in page
    (OUT / f"{slug}.html").write_text(page)
    if reel.get("sfx"):  # whoosh on each scene change, plus data-sfx="tap|ding|pop" on elements
        cues = [(float(x), "whoosh") for x in re.findall(r'<div class="scene[^"]*" data-in="([\d.]+)"', page) if float(x) > 0]
        cues += [(float(a), b) for a, b in re.findall(r'data-in="([\d.]+)"[^>]*?data-sfx="(\w+)"', page)]
        for at, kind in cues:
            fx = SFX[kind]()
            i = int(at * SR); mix[i:i + len(fx)] += fx[: len(mix) - i]
    if reel.get("music"):
        mix += music(len(mix), mix)
    sf.write(OUT / f"{slug}.wav", mix, SR)
    print(slug, f"T={T}s", [s["starts"][0] for s in scenes_t])


def seg_len(sc, i):
    s = sc["segs"][i]
    return s[3] - s[2] if s[0] == "book" else 0


if __name__ == "__main__":
    if sys.argv[1] == "jobs":
        jobs(sys.argv[2:] or list(REELS))
    else:
        make(sys.argv[2])
