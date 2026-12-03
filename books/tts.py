"""Text-to-speech for the books: British English voices, with fixes for names.

Two engines, both 24 kHz:

- Pocket TTS (Kyutai, default since December 2026): British voices from the VCTK corpus, clearer
  on words said on their own. Setup: Python 3.10+ with `pip install pocket-tts soundfile`, ffmpeg,
  and a Hugging Face account that accepted the terms of huggingface.co/kyutai/pocket-tts (its
  token in HF_TOKEN, or `hf auth login`). Weights CC BY 4.0: the site credits Kyutai and VCTK.
- Kokoro (the first recordings): Python 3.12 with misaki[en], kokoro-onnx, soundfile and spaCy's
  en_core_web_sm, plus kokoro-v1.0.onnx and voices-v1.0.bin from
  https://huggingface.co/fastrtc/kokoro-onnx in one folder (--model DIR).
"""
import json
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


class _Lines:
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


# How Pocket TTS should read names it would say the English way (the page still prints the name).
RESPELL = {
    "Noura": "Noora", "Nouri": "Noori", "Joud": "Jood", "Huda": "Hooda", "Yousef": "Yoosef", "Mansour": "Mansoor",
    "Saeed": "Sa-eed", "Saud": "Sa-ood", "Tabuk": "Tabook", "Mei": "May", "Majid": "Maajid", "Majed": "Maajid",
    "Fahad": "Fa-had", "Khalid": "Khaalid", "Qasim": "Qaasim", "Yasir": "Yaasir", "Turki": "Toorki",
    "Abha": "Ab-ha", "Taif": "Ta-eef", "Eid": "Eed", "Jazan": "Jaazan", "Dalal": "Dalaal",
    "riyal": "ree-yaal", "riyals": "ree-yaals", "Riyadh": "Ree-yaad", "Mubarak": "Mubaarak", "Makkah": "Mekka",
}
RESPELL_RE = re.compile(r"(?<![\w'-])(" + "|".join(sorted(map(re.escape, RESPELL), key=len, reverse=True)) + r")(?![\w-])")


class PocketVoice(_Lines):
    """Pocket TTS. `voice` is one of its built-in voices (anna, vera, charles, paul: British, VCTK)."""

    def __init__(self):
        from pocket_tts.models.tts_model import TTSModel
        self.model = TTSModel.load_model(language="english")
        assert self.model.sample_rate == SR
        self.states = {}

    def _say(self, text, voice):
        if voice not in self.states:
            self.states[voice] = self.model.get_state_for_audio_prompt(voice)
        text = SPELLED.sub(lambda m: ", ".join(m.group(0).split("-")), text)
        text = RESPELL_RE.sub(lambda m: RESPELL[m.group(1)], text.replace("Al-", "Al "))
        audio = self.model.generate_audio(self.states[voice], text).detach().cpu().numpy().reshape(-1).astype(np.float32)
        return level(trim(audio))


LINE_LEVEL = -20.0  # dBFS of speech in every line, whichever voice says it


def level(audio, target=LINE_LEVEL, frame=0.01):
    """One gain for a line so its speech sits at `target` dBFS: Pocket's voices differ by ~2 dB
    (vera quieter than anna and paul), which a learner hears when speakers take turns."""
    n = int(SR * frame)
    fr = audio[: len(audio) // n * n].reshape(-1, n)
    rms = np.sqrt((fr ** 2).mean(1))
    speech = rms[rms > 0.01]
    if len(speech) < 5:
        return audio
    gain = 10 ** ((target - 20 * np.log10(np.sqrt((speech ** 2).mean()))) / 20)
    return audio * float(np.clip(gain, 0.5, 2.0))


def trim(audio, threshold=0.01, keep=0.04):
    """Silence at the ends of a line goes (the tracks put their own pauses in), all but a breath."""
    loud = np.flatnonzero(np.abs(audio) > threshold)
    if not len(loud):
        return audio
    k = int(SR * keep)
    return audio[max(0, loud[0] - k): loud[-1] + k]


class Voice(_Lines):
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


def silence(seconds):
    return np.zeros(int(SR * seconds), dtype=np.float32)


LOUDNESS = dict(I=-19.0, TP=-1.5, LRA=20.0)  # every track equally loud (EBU R128), peaks kept under -1.5 dB


def write_mp3(audio, dest: pathlib.Path, bitrate="64k"):
    """MP3 at the same loudness as every other track: one gain for the whole track (two-pass
    loudnorm, linear), so voices keep their balance and line timings don't move."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    pcm = (audio.clip(-1, 1) * 32767).astype("<i2").tobytes()
    raw = ["-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-"]
    target = ":".join(f"{k}={v}" for k, v in LOUDNESS.items())
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *raw, "-af", f"loudnorm={target}:print_format=json", "-f", "null", "-"],
                         input=pcm, capture_output=True, check=True).stderr.decode()
    m = json.loads(out[out.rindex("{"):])
    measured = f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
    tmp = dest.with_suffix(".tmp.mp3")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *raw, "-af", f"loudnorm={target}:{measured}:linear=true", "-ar", str(SR),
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
