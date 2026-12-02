"""Shared by build.py (the PDF) and audio.py (the recordings): reads content/a1/*.yaml.

Everything the book prints about a recording and everything the recording says comes from the
unit's `audio:` section here, so the book, the audio files and the audio page can't drift apart.
"""
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content" / "a1"


def load_units(content_dir: pathlib.Path = CONTENT):
    return [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(content_dir.glob("u*.yaml"))]


def _blocks(unit, kind):
    return [b for s in unit["sessions"] for b in s["blocks"] if b.get("type") == kind]


def _spoken(item):
    """What the recording says for a printed item: `say` when the print has a gap (___)."""
    text = item.get("say") or item["en"]
    if "___" in text:
        raise ValueError(f"'{item['en']}' has a gap: give it a `say:` line to record")
    return text


def _letters(group):
    # "A H J K" → "A, H, J, K." so each letter is read as its name.
    return ", ".join(group["letters"].split()) + "."


def track_segments(unit, track):
    """The lines a track says, in order: [{speaker, text, repeat, pause}] (pause in seconds, after the line)."""
    repeat = int(track.get("repeat", 1))
    default_speaker = track.get("speaker", "NARRATOR")
    out = []

    def add(text, speaker=default_speaker, pause=None):
        out.append({"speaker": speaker, "text": text, "repeat": repeat, "pause": pause if pause is not None else track.get("pause")})

    if "lines" in track:
        for speaker, text in track["lines"]:
            add(text, speaker)
        return out
    for source in track["read"]:
        if source in ("vocab", "countries", "chunks"):
            for b in _blocks(unit, source):
                if source != "countries" and b.get("audio") != track["id"]:
                    continue
                for item in b["items"]:
                    add(_spoken(item))
        elif source == "dialogue":
            for b in _blocks(unit, "dialogue"):
                if b.get("audio") == track["id"]:
                    for speaker, text in b["lines"]:
                        add(text, speaker, pause=0.45)
        elif source == "alphabet":
            for b in _blocks(unit, "alphabet"):
                for g in b["groups"]:
                    add(_letters(g))
        elif source == "record":
            for b in _blocks(unit, "record"):
                if b.get("audio") == track["id"]:
                    add(b["model"])
        else:
            raise ValueError(f"track {track['id']}: unknown source {source!r}")
    if not out:
        raise ValueError(f"track {track['id']} says nothing")
    return out


def used_in(unit, track_id):
    """Where the book uses a track: [{session, id, instr}]."""
    found = []
    for s in unit["sessions"]:
        for b in s["blocks"]:
            if b.get("audio") != track_id:
                continue
            found.append({
                "session": s["n"],
                "id": b.get("id") if re.fullmatch(r"\d+\.\d+", str(b.get("id", ""))) else None,
                "label": b.get("instr") or b.get("heading") or "",
                "label_ar": b.get("instr_ar") or "",
            })
    return found


def script_text(unit, track):
    """The script as the book prints it: either the track's note or the lines themselves."""
    if track.get("script_note"):
        return track["script_note"]
    return " ".join(seg["text"] for seg in track_segments(unit, track))


def audio_url(site_url: str, unit, track_id: str) -> str:
    return f"{site_url.rstrip('/')}/a1/{unit['slug']}#{track_id}"
