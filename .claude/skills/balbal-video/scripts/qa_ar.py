"""Check finished Arabic takes with Whisper: qa_ar.py jobs-ar.json  (the [text, wav] list build.py jobs writes).
For voices made outside voice_ar.py (ElevenLabs): put each take at its cache path, then run this.
A take is fine at similarity >= 0.9 with no word below 0.3 probability; listen to anything lower."""
import difflib, json, subprocess, sys
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
from voice_ar import NUMS, norm

asr = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for text, path in json.load(open(sys.argv[1])):
    if not Path(path).exists():
        print("MISSING", Path(path).name, "|", text); continue
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    words = [w for g in asr.transcribe(a, language="ar", beam_size=5, word_timestamps=True)[0] for w in g.words]
    heard = " ".join(w.word.strip() for w in words)
    for d, ar in NUMS.items():
        heard = heard.replace(d, ar)
    sim = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
    minp = min((w.probability for w in words), default=0)
    print(("OK  " if sim >= 0.9 and minp >= 0.3 else "LOOK") + f" sim {sim:.2f} minp {minp:.2f} {len(a)/16000:.1f}s {Path(path).name} | {heard}", flush=True)
