---
name: balbal-video
description: Make Balbal's vertical videos (1080x1920 reels, TikTok posts, the brand ad on the homepage) with Arabic voiceover, the books' English voice, motion graphics in the brand's style, sound effects, and checks that every word is said right. Use when asked for a reel, an ad, a promo video, a TikTok or Instagram video, or to change the homepage video.
---

# Balbal videos

Every video is an HTML page animated on a timeline, rendered frame by frame with Playwright, and joined to a mixed
audio track with ffmpeg. The words decide the timing: each element appears on the word that names it.

## Files

- `scripts/spec.py`: the reels. Each scene is a list of **segments** said in order, plus its HTML:
  - `("ar", text)`: the Arabic narrator.
  - `("en", "go | went || eat | ate")`: the books' English voice. `|` is a 0.4 s pause and `||` is 0.8 s, for slow word lists.
  - `("book", "/books/b2/12.4.mp3", start, end)`: a cut from a book recording in `public/`. Find a word's cut in `content/books/<book>.audio.json` (each line has `start`/`end`).
  - `("pause", 2.1)`: silence, e.g. for a countdown.
  - `scripts/say.py`: the TikTok series «كلمات أغلبنا ينطقها غلط 👀» (`say1`, `say2`, …). Each episode: three words from the books, a countdown, the wrong way struck out, then the right way from the book's own recording, with silent letters greyed, and a «كم وحدة جبتها صح؟» comment call. About 30 s. A new episode is one entry in `EPISODES` (three word dicts, documented in `episode()`) and three new narrator lines: the hook, «وهذي؟» and the closing line are reused from the cache.
  - Same file, second format «إيديومز: لا تترجمها حرفيًا 😂» (`idioms1`, …): the literal translation struck out, the real meaning, then the book's example sentence with the idiom highlighted. An episode is one entry in `IDIOM_EPISODES`; find idioms in the recordings with a search of `content/books/*.audio.json`.
  - Third format «لا تقولها كذا! 🚫» (`mistakes1`, …): three sentences Arabic speakers get wrong ("I am agree"), struck on the narrator's reason, then the right sentence in the book's voice, and «كم وحدة كنت تقولها؟». An episode is one entry in `MISTAKE_EPISODES`; the first item also carries the hook timings (`hook_hl`, `hook_card`, `hook_think`) and the last the closing ones (`cta_hl`, `cta_sub`).
  - `scripts/rules.py`: «قاعدة في ٣٠ ثانية ⏱️» (`rule1`, …), one grammar rule an episode on a **white** background (scene class `light white`): a hook (optionally a quiz with a countdown), the rule as formula chips or rows, examples from the book, a challenge with a countdown and the answer in the book's voice, then the rule on one card and a comment call. An episode is one entry in `RULE_EPISODES` (fields documented at the top of the file); `[brackets]` in a sentence mark the highlighted part.
  - `scripts/promo.py`: promos in the notebook style, which got high views: white lined paper, pale-blue bubbles, word-by-word headlines and a caption box under every line, plus one full-bleed sky scene with the bird. `promo1` is «مو لازم تبتعث»: a hook, then the books, the QR, the code, the prices and WhatsApp. Its voice is "Mansour" (`5HAezIQAaoSgJypcI0NP`), not sped up; tag the high points `[excited]`. Keep one short line per scene, and put each line's word starts in `T`.
  - Don't have the Arabic narrator say English sentences («آي كت ماي هير»): Whisper and viewers hear them wrong. End his line before the English and show it on screen, or use a book recording.
  - If Whisper keeps mishearing one word across retakes (it heard «غلط» as «رلط» after «كويو»), splice that word from another take of the same voice instead of paying for more retakes.
  - `REELS["brand"]` holds the owner's ad script. `REELS["ad"]` is built from it by `scripts/ad.py`, the premium ad on the homepage.
- `scripts/build.py`:
  - `jobs [slug…]` lists the voice lines still missing.
  - `make <slug>` mixes the audio and writes the timed HTML.
- `scripts/voice_ar.py`: the free Arabic voice (VoxCPM2, cloned from `assets/voice-ref.wav`). Each line is checked by Whisper and retried up to 6 times.
- `scripts/voice_en.py`: English in the books' voice (Pocket TTS, "vera").
- `scripts/qa_ar.py jobs-ar.json`: Whisper check of finished Arabic takes, from any source.
- `scripts/words.py <slug>`: the start time of every Arabic word, to sync visuals.
- `scripts/render.js <html> stills <dir>`: one still per scene, to check before the long render.
- `scripts/mux.sh <slug>`: the full render plus audio at -14 LUFS, written to `out/balbal-<slug>.mp4`.
- `templates/past-simple.html`: the grammar reels' look.
- `templates/brand.html`: the ad's look:
  - night-sky scenes and 3D books;
  - glass chips and a phone UI;
  - karaoke transcripts, a flip card and a quiz ring;
  - price cards and a WhatsApp button.

  Fonts load from `app/fonts/thmanyah/` in this checkout. Never copy them.

Voices, stills and renders go to `$BALBAL_VIDEO_WORK` (default `/tmp/balbal-video`), never into the repository.

## Setup (once per machine)

```bash
W=${BALBAL_VIDEO_WORK:-/tmp/balbal-video}; mkdir -p $W
python3 -m venv $W/artts && $W/artts/bin/pip install voxcpm==2.0.3 faster-whisper==1.2.1 librosa soundfile pillow numpy
python3 -m venv $W/ptts && $W/ptts/bin/pip install pocket-tts==4.0.1 soundfile numpy
```

These are the versions that worked: torch 2.6 on CPU, Python 3.13. Playwright, Chromium and ffmpeg are already in the cloud
sessions. JetBrains Mono comes from `/usr/share/fonts/truetype/jetbrains-mono/`; without it, numbers fall back to monospace.
`HF_TOKEN=proxy-injected` lets the models download in cloud sessions.

## Making a video

1. **Script.** Agree the text with the owner before recording.
   - Write numbers as words («أربعة وعشرين ريال»), and «الكيو آر» for QR.
   - Avoid «كذا»: the free voice says «كده».
2. **Scenes.** Add the reel to `spec.py`, or to `ad.py` for brand work. In the HTML:
   - `data-c="i"` shows an element when segment *i* of its scene starts; `data-c="i:k"` uses chunk *k* of an English segment.
   - `data-d="1.2"` adds seconds and may be negative.
   - Effects: `data-fx` (up, pop, blur, left, right, zoom, tap), `data-sfx` (tap, pop, ding, tick, wrong; a whoosh plays at every scene change), `data-count`, `data-flip`, `data-draw`, `data-fill`/`data-to`, `data-dur` (toggles `.on`), and `.type` with `data-tdur` (typing).
3. **Voices.** Run `$W/artts/bin/python scripts/build.py jobs <slug>`. It writes `$W/cache/jobs-ar.json` and `jobs-en.json`, then use one of:
   - **ElevenLabs** (the owner's choice for the ad). Use the ElevenLabs connector's `creative_generate_speech`:
     - Voice `KfYUTAF49N2CPU3iKuMi` ("Abdulrahman", energetic Najdi ads), model `eleven_v4`, one or two takes per line.
     - Check credits first with `account_get_usage`. The ad cost about 1,250.
     - The free plan allows only a few generations a minute: send at most six calls, then wait a minute.
     - Download each finished take from its `url`. The download host needs the owner's OK the first time.
     - Convert it into place with `ffmpeg -i take.mp3 -ac 1 -ar 48000 <path from jobs-ar.json>`, then run `qa_ar.py`. For TikTok pace add `-af atempo=1.1` and divide that line's `data-d` values by 1.1.
     - Short lines cost little: episode 1 of the TikTok series was six lines, 160 credits.
   - **Free (VoxCPM2):** `HF_TOKEN=proxy-injected OMP_NUM_THREADS=4 $W/artts/bin/python voice_ar.py $W/cache/jobs-ar.json`. Takes about 30 s a line. `PASS=0.97` makes the check stricter.
   - **English:** `$W/ptts/bin/python voice_en.py $W/cache/jobs-en.json`. Respell words the voice gets wrong in `say()`, e.g. ate→eight.
4. **Sync.** Run `words.py <slug>`, or use the `words` timings ElevenLabs returns. Move each `data-d` so the visual lands on its word.
5. **Check.** Run `build.py make <slug>`, then `node render.js $W/out/<slug>.html stills <dir>`. Look at every still for:
   - overlaps and wrapped lines;
   - bidi mix-ups in mixed Arabic and English lines;
   - anything hidden behind the phone.
6. **Render.** `BALBAL_VIDEO_WORK=$W scripts/mux.sh <slug>`. It takes about 5 minutes for 75 s, so run it in the background. Check the duration and loudness with ffmpeg's `ebur128` filter, then send the file.
7. **Music.** The owner asked for no music. Leave it off unless asked: a reel's `music=True` adds a soft, ducked bed.

## The homepage video

`public/media/balbal-ad.mp4` (720x1280, CRF 27, about 4 MB) and `balbal-ad-poster.jpg`, played by `HeroVideo` in
`components/landing/Motion.tsx`. To replace them:

```bash
ffmpeg -i balbal-ad.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart public/media/balbal-ad.mp4
ffmpeg -ss 4.2 -i balbal-ad.mp4 -frames:v 1 -vf scale=720:1280 -q:v 4 public/media/balbal-ad-poster.jpg
```

Never put the video inside a 3D transform (`rotateX`/`rotateY`/`perspective`): phone browsers draw it mirrored.

## House rules

- Brand: navy `#0A2540`, sky `#4CC3F5`, pale highlighter `#BFE8FB`.
  - Thmanyah Serif Display Black for headlines, Thmanyah Sans for text, JetBrains Mono for numbers and codes.
  - One highlighted word per headline.
- Learning material stays English: words, examples, recordings. Use the books' real words and lines (`content/books/*.book.json`), not invented ones.
- Prices and contacts come from `content/site.json`. Update `ad.py` when they change: 24 SAR a level, 49 for three, the WhatsApp number and the site address.
- Show real features only. Don't promise anything the site or the books don't do.
