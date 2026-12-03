"""Checks a recorded word the way a learner meets it: on its own, as the site plays it. A speech
recogniser that hasn't seen the text writes what it hears (faster-whisper's small.en; `pip install
faster-whisper`). Pocket TTS says a word a little differently each time, so audio.py --clear says a
short line again (up to TRIES times) until it is heard right.

British vowels without r (car, ear) are often written as other words by this recogniser, so a
word that never passes keeps its first take: nothing is lost by trying.
"""
import re
import subprocess

import numpy as np

from tts import SR

TRIES = 6
NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight",
       "9": "nine", "10": "ten", "11": "eleven", "12": "twelve", "20": "twenty", "100": "one hundred"}


def canon(text):
    """What counts as the same: case, punctuation, spaces, hyphens, numbers and UK/US spelling aside."""
    words = [NUM.get(w, w) for w in re.sub(r"[^a-z0-9' ]", " ", text.lower().replace("-", " ").replace("’", "'")).split()]
    s = "".join(words)
    for a, b in (("grey", "gray"), ("programme", "program"), ("isation", "ization"), ("ise", "ize"), ("our", "or"),
                 ("tre", "ter"), ("lled", "led"), ("lling", "ling"), ("ogue", "og"), ("'", "")):
        s = s.replace(a, b)
    return s


def short(text):
    """Lines the site plays on their own most often: a word or a word partner."""
    return 1 <= len(text.split()) <= 3 and "___" not in text and not re.fullmatch(r"[A-Z]\.?", text.strip())


class Checker:
    def __init__(self, model="small.en"):
        from faster_whisper import WhisperModel
        self.asr = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=1)

    def heard(self, audio):
        """What the recogniser hears, with the site's 0.3 s before and 0.2 s after."""
        padded = np.concatenate([np.zeros(int(0.3 * SR), np.float32), audio.astype(np.float32), np.zeros(int(0.2 * SR), np.float32)])
        a16 = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "f32le", "-"],
                             input=padded.tobytes(), capture_output=True, check=True).stdout
        segs, _ = self.asr.transcribe(np.frombuffer(a16, dtype=np.float32), language="en", beam_size=5, without_timestamps=True)
        return " ".join(s.text for s in segs).strip()

    def clear(self, audio, text):
        return canon(self.heard(audio)) == canon(text)
