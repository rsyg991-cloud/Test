"""
Records the A1 workbook audio (one file per track) with Kokoro, the voices the site already uses
(see scripts/audio/generate.py for the setup: Python 3.12, misaki[en], kokoro-onnx, en_core_web_sm,
and the model files from https://huggingface.co/fastrtc/kokoro-onnx).

  python scripts/a1/audio.py --model DIR [--unit u01] [--only 1.4]
  python scripts/a1/audio.py --json-only      # rewrite the JSON (titles, scripts) without recording

Reads the `audio:` section of content/a1/<unit>.yaml and writes
  public/a1/audio/<slug>/<id>.mp3      mono, 24 kHz, 48 kb/s
  content/a1/<slug>.audio.json         titles, scripts, durations and where the book uses each track
                                       (read by the audio page, app/a1/[unit]/page.tsx)
Each line is recorded on its own, with silence after it for the learner to repeat or write.
Needs ffmpeg.
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "audio"))
import a1lib  # noqa: E402
from pronunciations import LEXICON  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--model", help="folder with kokoro-v1.0.onnx and voices-v1.0.bin")
ap.add_argument("--json-only", action="store_true", help="only rewrite content/a1/<slug>.audio.json; keep the recordings and their durations")
ap.add_argument("--unit", default=None, help="only this unit file, e.g. u01")
ap.add_argument("--only", default=None, help="only this track id, e.g. 1.4")
args = ap.parse_args()
if not args.json_only and not args.model:
    ap.error("--model DIR is required to record (or pass --json-only)")

SR = 24000
G2P = None
WORD = re.compile(r"(?<![\w'-])(" + "|".join(sorted(map(re.escape, LEXICON), key=len, reverse=True)) + r")(?![\w-])")
SPELLED = re.compile(r"\b(?:[A-Z]-)+[A-Z]\b")


def phonemes(text):
    global G2P
    if G2P is None:
        from misaki import en, espeak
        G2P = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False))
    # Same rules as scripts/audio/generate.py: spelled names letter by letter, lexicon overrides.
    text = SPELLED.sub(lambda m: ", ".join(m.group(0).split("-")), text)
    return G2P(WORD.sub(lambda m: f"[{m.group(1)}](/{LEXICON[m.group(1)]}/)", text))[0]


def parts(text):
    """A line with a spelled name is said in short parts ("One." "P-E-T-E-R." "Peter."), so the letters stay clear."""
    if not SPELLED.search(text):
        return [text]
    return [p for p in re.split(r"(?<=\.)\s+", text) if p]


if not args.json_only:
    import numpy as np
    from kokoro_onnx import Kokoro

    kokoro = Kokoro(os.path.join(args.model, "kokoro-v1.0.onnx"), os.path.join(args.model, "voices-v1.0.bin"))


def silence(seconds):
    return np.zeros(int(SR * seconds), dtype=np.float32)


def say(text, voice, speed):
    audio, sr = kokoro.create(phonemes(text), voice=voice, speed=speed, is_phonemes=True)
    assert sr == SR
    return audio.astype(np.float32)


def record(unit, track):
    voices = unit["audio"]["voices"]
    speed = float(unit["audio"].get("speed", 1.0))
    chunks = [silence(0.4)]
    for seg in a1lib.track_segments(unit, track):
        voice = voices[seg["speaker"]]
        spoken = []
        for i, p in enumerate(parts(seg["text"])):
            if i:
                spoken.append(silence(0.5))
            spoken.append(say(p, voice, speed))
        line = np.concatenate(spoken)
        dur = len(line) / SR
        for r in range(seg["repeat"]):
            chunks.append(line)
            # Between repeats a short gap; after the last one, time to say it back (or write it down).
            gap = 0.9 if r < seg["repeat"] - 1 else (seg["pause"] if seg["pause"] is not None else max(1.6, 1.1 * dur))
            chunks.append(silence(gap))
    return np.concatenate(chunks)


def write_mp3(audio, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    pcm = (audio.clip(-1, 1) * 32767).astype("<i2").tobytes()
    tmp = dest.with_suffix(".tmp.mp3")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "48k", str(tmp)], input=pcm, check=True)
    os.replace(tmp, dest)


for path in sorted(a1lib.CONTENT.glob("u*.yaml")):
    if args.unit and path.stem != args.unit:
        continue
    unit = a1lib.yaml.safe_load(path.read_text(encoding="utf-8"))
    slug = unit["slug"]
    json_path = a1lib.CONTENT / f"{slug}.audio.json"
    old = {t["id"]: t for t in json.loads(json_path.read_text())["tracks"]} if json_path.exists() else {}
    tracks = []
    for track in unit["audio"]["tracks"]:
        src = f"/a1/audio/{slug}/{track['id']}.mp3"
        if not args.json_only and (args.only is None or args.only == track["id"]):
            audio = record(unit, track)
            write_mp3(audio, a1lib.ROOT / "public" / src.lstrip("/"))
            duration = round(len(audio) / SR, 1)
            print(f"{slug} {track['id']}: {duration}s", flush=True)
        else:
            duration = old.get(track["id"], {}).get("duration")
        segs = a1lib.track_segments(unit, track)
        tracks.append({
            "id": track["id"],
            "title": track["title"],
            "titleAr": track["title_ar"],
            "src": src,
            "duration": duration,
            "usedIn": [{"session": u["session"], "id": u["id"], "label": u["label"], "labelAr": u["label_ar"]} for u in a1lib.used_in(unit, track["id"])],
            "repeat": int(track.get("repeat", 1)),
            "lines": [{"speaker": None if s["speaker"] == "NARRATOR" else s["speaker"], "text": s["text"]} for s in segs],
        })
    data = {
        "unit": {
            "number": unit["number"], "slug": slug, "title": unit["title"], "titleAr": unit["title_ar"], "theme": unit["theme"],
            "goals": [{"en": g["en"], "ar": g["ar"]} for g in unit["goals"]],
            "sessions": [{"n": x["n"], "title": x["title"], "titleAr": x["title_ar"], "minutes": x["minutes"]} for x in unit["sessions"]],
        },
        "tracks": tracks,
    }
    json_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json_path.relative_to(a1lib.ROOT))
