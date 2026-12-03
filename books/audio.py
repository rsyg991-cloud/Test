"""
Records the audio behind every QR code in the books, one file per code, with Pocket TTS (books/tts.py).

  python audio.py a0                        # A0 · First words
  python audio.py b1                        # Book 1 (b2 … b7 for the next books)
  python audio.py b1 --only 3.2             # one track
  python audio.py --engine kokoro --model DIR b1   # the first engine (Kokoro), kept for reference
  python audio.py --json-only a0 b1         # page data only, keeping the recordings
  python audio.py --json-only --accept a0   # …and take the recordings on disk as current

Writes public/books/<slug>/<id>.mp3 and content/books/<slug>.audio.json (read by the audio page,
app/books/[book]/page.tsx). What each track says comes from the book's content file, in the order
the page prints it, so the book and the audio can't drift apart. Skips tracks whose text hasn't
changed since the last recording (the JSON keeps a hash of each script); --force records again.
"""
import argparse
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent
sys.path.insert(0, str(ROOT))

# British English throughout, like the books' spelling and the IELTS test (December 2026).
# Pocket TTS voices (VCTK speakers from England). vera narrates: of the four, a speech recogniser
# understood her best on single words (34 of 40; Kokoro's bf_emma: 19).
# Tracks name roles; each engine casts its own voices in them (record()).
ENGINES = {
    "pocket": dict(narrator="vera", examiner="paul", female1="anna", female2="vera", male1="paul", male2="charles"),
    "kokoro": dict(narrator="bf_emma", examiner="bm_george", female1="bf_isabella", female2="bf_alice", male1="bm_lewis", male2="bm_daniel"),
}
NARRATOR = "narrator"
EXAMINER = "examiner"  # IELTS examiner on the speaking pages
VOICES = {"female": ["female1", "female2"], "male": ["male1", "male2"]}


def load(name):
    path = ROOT / "content" / ("a0.py" if name == "a0" else f"book{name[1:]}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# A segment: (voice key, speaker label or None, text, repeat, pause after in seconds or None = automatic).
def seg(text, repeat=1, pause=None, speaker=None, voice=NARRATOR):
    return dict(voice=voice, speaker=speaker, text=text, repeat=repeat, pause=pause)


def dialog(lines):
    from tts import dialog_voices
    voices = dialog_voices([(w, t) for w, t in lines], VOICES)
    return [seg(t, speaker=w, voice=voices[w], pause=0.5) for w, t in lines]


def a0_tracks(mod):
    tracks = []
    letters = mod.LETTERS
    tracks.append(dict(id="0.1", title="The English alphabet", titleAr="الحروف الإنجليزية",
                       sections=[("Say the letters", [seg(f"{l[0]}.", pause=1.0) for l in letters])]))
    for i in range(0, len(letters), 3):
        group = letters[i:i + 3]
        names = [l[0] for l in group]
        title = "Letters " + (", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0])
        sections = [(f"Letter {l[0]}", [seg(f"{l[0]}.", pause=1.0)] + [seg(w[1], repeat=2) for w in l[3]]) for l in group]
        tracks.append(dict(id=f"L{group[0][0]}", title=title, titleAr="الحروف " + "، ".join(names), sections=sections))
    tracks.append(dict(id="N", title="Numbers", titleAr="الأرقام", sections=[
        ("0 to 20", [seg(n[1], pause=1.2) for n in mod.NUMBERS]),
        ("Tens", [seg(t[1], pause=1.2) for t in mod.TENS]),
        ("Say these numbers", [seg(x, pause=1.6) for x in ["seven", "twelve", "fifteen", "eighteen", "twenty", "thirty-four", "fifty", "ninety-nine"]]),
    ]))
    for i, t in enumerate(mod.THEMES, 1):
        tracks.append(dict(id=f"T{i}", title=t["title"], titleAr=t["ar"], sections=[
            ("Words", [seg(w[1], repeat=2) for w in t["words"]]),
            ("Word partners", [seg(c[0], repeat=2) for c in mod.CHUNKS[t["id"]]]),
            (f"{i}.1 Say these sentences", [seg(s[0]) for s in t["say"]]),
            (f"{i}.4 Conversation", dialog([(d[0], d[1]) for d in mod.DIALOGS[t["id"]]])),
        ]))
    tracks.append(dict(id="S", title="Your first 20 sentences", titleAr="أول 20 جملة",
                       sections=[("Say each sentence", [seg(s[0], repeat=2) for s in mod.STARTER_SENTENCES])]))
    return tracks


def level_tracks(mod):
    from build_level import rows
    tracks = []
    for n, u in enumerate(mod.UNITS, 1):
        words = rows(u["words"], 4)
        def key_words(ws):
            out = []
            for _, en, _, ex in ws:
                out.append(seg(en, pause=0.8))
                out.append(seg(ex))
            return out
        tracks.append(dict(id=f"{n}.1", title=f"{u['title']}: key words 1", titleAr=f"{u['ar']}: الكلمات 1",
                           sections=[("Each word, then its example", key_words(words[:18]))]))
        tracks.append(dict(id=f"{n}.2", title=f"{u['title']}: key words 2", titleAr=f"{u['ar']}: الكلمات 2",
                           sections=[("Each word, then its example", key_words(words[18:]))]))
        tracks.append(dict(id=f"{n}.3", title=f"{u['title']}: word partners", titleAr=f"{u['ar']}: كلمات تأتي معًا", sections=[
            ("Word partners", [seg(p[0], repeat=2) for p in rows(u["partners"], 2)]),
            (f"Grammar: {u['grammar']['title']}", [seg(r[2]) for r in u["grammar"]["rows"] if re.search(r"[a-z]", r[2])]),
        ]))
        tracks.append(dict(id=f"{n}.4", title=f"{u['title']}: say it", titleAr=f"{u['ar']}: تكلّم", sections=[
            (f"{n}.6 Say each sentence three times", [seg(s[0]) for s in rows(u["say"], 2)]),
            (f"{n}.7 Conversation", dialog([(d[0], d[1]) for d in rows(u["dialog"], 3)])),
        ]))
        sp = u.get("speaking")
        if sp:  # IELTS speaking page (Book 3 on): the examiner asks, then waits for the answer.
            cue = sp["part2"]
            tracks.append(dict(id=f"{n}.5", title=f"{u['title']}: IELTS speaking", titleAr=f"{u['ar']}: محادثة IELTS", sections=[
                ("Part 1", [seg(q, pause=9, voice=EXAMINER) for q in sp["part1"]]),
                ("Part 2", [seg("Now I'm going to give you a topic. You have one minute to prepare.", voice=EXAMINER, pause=0.8),
                            seg(cue["topic"], voice=EXAMINER, pause=0.8),
                            seg("You should say: " + "; ".join(cue["points"]) + ".", voice=EXAMINER, pause=5),
                            seg("Please start speaking now. You can talk for up to two minutes.", voice=EXAMINER, pause=3)]),
                ("Part 3", [seg(q, pause=14, voice=EXAMINER) for q in sp["part3"]]),
            ]))
    return tracks


def script_hash(track):
    """What the recording says (headings are page text only, so they don't count)."""
    said = [segs for _, segs in track["sections"]]
    return hashlib.sha1(json.dumps(said, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def record(voice, track, cast, checker=None):
    """The track's audio, and where each line starts and ends (its first time, in seconds). With a
    checker (--clear), a word or word partner is said again until a recogniser hears it right."""
    import numpy as np
    from clarity import TRIES, short
    from tts import silence
    chunks = [silence(0.4)]
    pos = len(chunks[0])
    marks = []
    for i, (_, segs) in enumerate(track["sections"]):
        if i:
            chunks.append(silence(1.2))
            pos += len(chunks[-1])
        for s in segs:
            line = voice.say(s["text"], cast[s["voice"]])
            if checker is not None and short(s["text"]):
                for _ in range(TRIES - 1):
                    if checker.clear(line, s["text"]):
                        break
                    retry = voice.say(s["text"], cast[s["voice"]])
                    if checker.clear(retry, s["text"]):
                        line = retry
                        break
            dur = len(line) / 24000
            marks.append((round(pos / 24000, 2), round((pos + len(line)) / 24000, 2)))
            for r in range(s["repeat"]):
                chunks.append(line)
                last = r == s["repeat"] - 1
                chunks.append(silence(0.8 if not last else (s["pause"] if s["pause"] is not None else max(1.4, 1.1 * dur))))
                pos += len(line) + len(chunks[-1])
    return np.concatenate(chunks), marks


def sections(track, marks):
    """The page's script, with each line's start and end when they are known."""
    out, k = [], 0
    for hd, segs in track["sections"]:
        lines = []
        for s in segs:
            line = dict(speaker=s["speaker"], text=s["text"], repeat=s["repeat"])
            if k < len(marks) and marks[k][0] is not None:
                line["start"], line["end"] = marks[k]
            lines.append(line)
            k += 1
        out.append(dict(heading=hd, lines=lines))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("books", nargs="+", help="a0, b1, b2 …")
    ap.add_argument("--engine", choices=list(ENGINES), default="pocket")
    ap.add_argument("--model", help="Kokoro's model folder (--engine kokoro)")
    ap.add_argument("--only", help="one track, or several: 1.1,3.2")
    ap.add_argument("--clear", action="store_true", help="say short lines again until a recogniser hears them right (clarity.py)")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--json-only", action="store_true")
    ap.add_argument("--accept", action="store_true", help="with --json-only: take the recordings on disk as up to date")
    args = ap.parse_args()
    if not args.json_only and args.engine == "kokoro" and not args.model:
        ap.error("--model DIR is required to record with Kokoro (or pass --json-only)")
    voice = checker = None
    for slug in args.books:
        mod = load(slug)
        tracks = a0_tracks(mod) if slug == "a0" else level_tracks(mod)
        json_path = REPO / "content" / "books" / f"{slug}.audio.json"
        old = {t["id"]: t for t in json.loads(json_path.read_text())["tracks"]} if json_path.exists() else {}
        out = []
        for t in tracks:
            src = f"/books/{slug}/{t['id']}.mp3"
            dest = REPO / "public" / src.lstrip("/")
            h = script_hash(t)
            prev = old.get(t["id"], {})
            duration = prev.get("duration")
            todo = not args.json_only and (args.only is None or t["id"] in args.only.split(",")) and (args.force or prev.get("hash") != h or not dest.exists())
            # Line timings (the site plays one line on its own): new ones when recorded, else the old ones
            # while the script is unchanged (books/timings.py fills them for older recordings).
            old_lines = [l for sec in prev.get("sections", []) for l in sec["lines"]]
            marks = [(l.get("start"), l.get("end")) for l in old_lines] if prev.get("hash") == h else []
            if todo:
                if voice is None:
                    from tts import PocketVoice, Voice
                    voice = PocketVoice() if args.engine == "pocket" else Voice(args.model, speed=0.9)
                if args.clear and checker is None:
                    from clarity import Checker
                    checker = Checker()
                audio, marks = record(voice, t, ENGINES[args.engine], checker)
                from tts import write_mp3
                write_mp3(audio, dest)
                duration = round(len(audio) / 24000, 1)
                print(f"{slug} {t['id']}: {duration}s", flush=True)
            elif prev.get("hash") != h and not (args.json_only and args.accept and dest.exists()):
                h = prev.get("hash")  # not recorded again: keep the old hash so the next run records it
            out.append(dict(id=t["id"], title=t["title"], titleAr=t["titleAr"], src=src, duration=duration, hash=h,
                            sections=sections(t, marks)))
        book = mod.BOOK
        data = dict(book=dict(slug=slug, level=book["level"], title=book["title"], titleAr=book["title_ar"],
                              n=book.get("n")), tracks=out)
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(json_path.relative_to(REPO), f"{len(out)} tracks")


if __name__ == "__main__":
    main()
