"""Word start times in each Arabic line of a reel (to place visuals on the word)."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
from spec import REELS
from build import key
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
for si, sc in enumerate(REELS[sys.argv[1]]["scenes"]):
    for j, s in enumerate(sc["segs"]):
        p = key("ar", s[1]) if s[0] == "ar" else None
        if not p or not p.exists():
            continue
        a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)
        ws = [w for g in m.transcribe(a, language="ar", word_timestamps=True)[0] for w in g.words]
        print(f"S{si+1}.{j} {len(a)/16000:.1f}s:", " ".join(f"{w.word.strip()}@{w.start:.1f}" for w in ws), flush=True)
