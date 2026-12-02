"""Kokoro text-to-speech for the books: British English voices and pronunciation, with fixes for names.

Setup: Python 3.12 with misaki[en], kokoro-onnx,
soundfile and spaCy's en_core_web_sm, plus kokoro-v1.0.onnx and voices-v1.0.bin from
https://huggingface.co/fastrtc/kokoro-onnx in one folder (--model DIR), and ffmpeg.
"""
import os
import pathlib
import re
import subprocess
import sys

import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts" / "audio"))
from pronunciations import LEXICON  # noqa: E402  the site's list of names Kokoro gets wrong



def british(ph):
    """The lexicon's US phonemes for British voices: the British goat vowel (O → Q). The r stays:
    the lexicon is mostly Arabic names, and Arabic pronounces it (Omar, Turki, Bakr)."""
    return ph.replace("O", "Q")


LEXICON = {w: british(p) for w, p in LEXICON.items()}
SR = 24000
WORD = re.compile(r"(?<![\w'-])(" + "|".join(sorted(map(re.escape, LEXICON), key=len, reverse=True)) + r")(?![\w-])")
SPELLED = re.compile(r"\b(?:[A-Z]-)+[A-Z]\b")
GAP = re.compile(r"_{2,}")


class Voice:
    def __init__(self, model_dir, speed=0.9):
        from kokoro_onnx import Kokoro
        from misaki import en, espeak
        self.kokoro = Kokoro(os.path.join(model_dir, "kokoro-v1.0.onnx"), os.path.join(model_dir, "voices-v1.0.bin"))
        self.g2p = en.G2P(trf=False, british=True, fallback=espeak.EspeakFallback(british=True))  # British English
        self.speed = speed

    def phonemes(self, text):
        text = SPELLED.sub(lambda m: ", ".join(m.group(0).split("-")), text)
        return self.g2p(WORD.sub(lambda m: f"[{m.group(1)}](/{LEXICON[m.group(1)]}/)", text))[0]

    def _say(self, text, voice):
        audio, sr = self.kokoro.create(self.phonemes(text), voice=voice, speed=self.speed, is_phonemes=True)
        assert sr == SR
        return audio.astype(np.float32)

    def say(self, text, voice):
        """One line. A gap (___) becomes a pause the learner fills; a spelled name is said in parts."""
        pieces = [p.strip(" ,") for p in GAP.split(text)]
        out = []
        for i, piece in enumerate(pieces):
            if i:
                out.append(silence(1.2))
            if not re.search(r"[A-Za-z0-9]", piece):
                continue
            parts = [x for x in re.split(r"(?<=\.)\s+", piece) if x] if SPELLED.search(piece) else [piece]
            for j, part in enumerate(parts):
                if j:
                    out.append(silence(0.5))
                out.append(self._say(part, voice))
        return np.concatenate(out) if out else silence(0.5)


def silence(seconds):
    return np.zeros(int(SR * seconds), dtype=np.float32)


def write_mp3(audio, dest: pathlib.Path, bitrate="40k"):
    dest.parent.mkdir(parents=True, exist_ok=True)
    pcm = (audio.clip(-1, 1) * 32767).astype("<i2").tobytes()
    tmp = dest.with_suffix(".tmp.mp3")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-b:a", bitrate, str(tmp)], input=pcm, check=True)
    os.replace(tmp, dest)


FEMALE = {"sara", "noura", "maria", "lina", "reem", "huda", "layla", "laila", "dana", "maryam", "amira", "nadia",
          "dalal", "dina", "ghada", "rana", "joud", "hind", "fatima", "aisha", "mona", "hessa", "lama", "mei",
          "rina", "nora", "amal", "salma", "yasmin", "hana", "emma", "anna", "lucy", "kate", "jane", "mrs", "ms"}
MALE = {"fahad", "omar", "faisal", "khalid", "ahmed", "saleh", "majid", "karim", "tariq", "yousef", "mansour",
        "saeed", "nawaf", "qasim", "bakr", "yasir", "khalil", "ali", "sami", "hassan", "mohammed", "abdullah",
        "sultan", "turki", "nasser", "kenji", "peter", "john", "tom", "david", "mr", "sir"}
NAME = re.compile(r"(?:I'm|I am|my name's|my name is|This is)\s+(?:Mr\.?\s+|Mrs\.?\s+|Ms\.?\s+)?([A-Z][a-z]+)", re.I)


def dialog_voices(lines, voices):
    """Speaker → voice for a dialogue [(speaker, text)]: a female or male voice by the name each one
    gives ("I'm Sara"), A female and B male when nobody says, and never the same voice twice."""
    gender = {}
    for who, text in lines:
        for m in NAME.finditer(text):
            n = m.group(1).lower()
            if who not in gender and (n in FEMALE or n in MALE):
                gender[who] = "female" if n in FEMALE else "male"
    order = list(dict.fromkeys(w for w, _ in lines))
    defaults = ["female", "male"]
    out, used = {}, {"female": 0, "male": 0}
    for i, who in enumerate(order):
        g = gender.get(who) or defaults[i % 2]
        out[who] = voices[g][used[g] % len(voices[g])]
        used[g] += 1
    return out
