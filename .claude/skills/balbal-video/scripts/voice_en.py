"""English examples in the books' voice (Pocket TTS, vera). Usage: voice_en.py jobs.json ([text, out_wav] pairs)."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf

jobs = [j for j in json.load(open(sys.argv[1])) if not Path(j[1]).exists()]
if jobs:
    from pocket_tts.models.tts_model import TTSModel
    m = TTSModel.load_model(language="english")
    st = m.get_state_for_audio_prompt("vera")
    for text, out in jobs:
        a = m.generate_audio(st, text).detach().cpu().numpy().reshape(-1).astype(np.float32)
        idx = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, idx[0] - 2000): idx[-1] + 2000] if len(idx) else a
        sf.write(out, a, m.sample_rate)
        print("en", Path(out).name, f"{len(a)/m.sample_rate:.1f}s", text, flush=True)
