"""Arabic narration with VoxCPM2, cloned from the chosen voice (the "young, upbeat" sample), checked by Whisper.
Usage: voice_ar.py jobs.json   (a list of [text, out_wav]; existing outputs are skipped)
Each line is generated with up to TRIES seeds; a take passes when Whisper hears the text (similarity >= PASS) and
its length is sane (no loops); otherwise the closest take is kept and reported."""
import difflib, json, re, sys, time
import numpy as np, soundfile as sf, torch
from pathlib import Path

torch.set_num_threads(4)
HERE = Path(__file__).resolve().parent
REF = str(HERE.parent / "assets" / "voice-ref.wav")
REF_TEXT = "تبي تقول رحت، وأكلت، وشفت، بالإنجليزي صح؟ خلني أعلّمك الماضي البسيط في أقل من دقيقة."
TRIES, PASS, WORD = 6, float(__import__("os").environ.get("PASS", 0.9)), 0.3
NUMS = {"24": "اربعه وعشرين", "12": "اثنعش", "49": "تسعه واربعين", "6000": "سته الاف", "6 آلاف": "سته الاف", "QR": "الكيو ار"}


def norm(s):
    s = re.sub(r"[ً-ْـ]", "", s)  # tashkeel, tatweel
    s = re.sub(r"[إأآا]", "ا", s).replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    return re.sub(r"[^\w]", "", s)


def trim(a, sr, thr=0.01, pad=0.08):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - int(pad * sr)): idx[-1] + int(pad * sr)]


def main():
    jobs = [j for j in json.load(open(sys.argv[1])) if not Path(j[1]).exists()]
    if not jobs:
        return
    from voxcpm import VoxCPM
    from faster_whisper import WhisperModel
    import librosa
    tts = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = tts.tts_model.sample_rate
    asr = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
    for text, out in jobs:
        best = None
        for k in range(TRIES):
            t = time.time()
            torch.manual_seed(100 + 17 * k)
            wav = tts.generate(text=text, prompt_wav_path=REF, prompt_text=REF_TEXT, reference_wav_path=REF, cfg_value=2.0, inference_timesteps=10)
            wav = trim(np.asarray(wav, dtype=np.float32), sr)
            dur = len(wav) / sr
            segs = asr.transcribe(librosa.resample(wav, orig_sr=sr, target_sr=16000), language="ar", beam_size=5, word_timestamps=True)[0]
            words = [w for g in segs for w in g.words]
            heard = " ".join(w.word.strip() for w in words)
            minp = min((w.probability for w in words if not w.word.strip().isdigit()), default=0)
            for d, ar in NUMS.items():
                heard = heard.replace(d, ar)
            sim = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
            per_char = dur / max(1, len(norm(text)))
            ok = sim >= PASS and minp >= WORD and 0.035 < per_char < 0.13
            score = sim + 0.3 * min(minp, WORD) - (0 if 0.035 < per_char < 0.13 else 0.5)
            print(f"  try {k}: sim {sim:.2f} minp {minp:.2f} {dur:.1f}s ({per_char:.3f}s/char) in {time.time()-t:.0f}s | {heard.strip()}", flush=True)
            if best is None or score > best[0]:
                best = (score, wav, sim)
            if ok:
                break
        sf.write(out, best[1], sr)
        print(("OK  " if best[2] >= PASS else "BEST") + f" {best[2]:.2f} {Path(out).name} | {text}", flush=True)


if __name__ == "__main__":
    main()
