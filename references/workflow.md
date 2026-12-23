# Workflow

Contents: 0 Set up · 1 Study the reference · 2 Listen and choose takes · 3 Word timing · 4 Presenter footage and cut-out · 5 Voice · 6 Shot plan · 7 Material · 8 Scenes · 9 Sound · 10 Render and check · 11 Deliver · 12 Correction rounds · Time and machine notes

All commands run inside the project folder made in step 0.

## 0. Set up

```bash
bash <skill>/scripts/new_project.sh reel                        # the default fonts
bash <skill>/scripts/new_project.sh reel unbangla               # UN Bangla for everything
bash <skill>/scripts/new_project.sh reel "path/a.ttf" "path/b.ttf"   # the client's own
cd reel
```

The script copies the template, sounds and fonts, compiles `fast.c` for this machine, fetches the matting model (107 MB, GitHub) and names missing Python packages. If GitHub is blocked, get the file another way and put it into `models/`.

Fill `config.py`: raw clips with short names, brand colour, site, the small line above the site, logo and badge paths, `BASE_W` (1620 for 4K sources, 1080 for 1080p).

Fonts: UN Bangla Bold is bundled and used when nothing else is given. If the user has put Shadhinata and Alinur Tatsama into `assets/fonts/lipighor/`, those become the default pair. If the project has its own fonts folder, those fonts win: pass the file paths. Preview a hard line early, for example "ইঞ্জিনিয়ারিং স্ট্রাটেজি ক্লাসের ব্যবহারকারী, ২৬টি AI Project".

Brand: with only a website, open it, take the real logo and read the colour from the logo pixels or the CSS. Check the colour on dark and on white. Set `CAPTION_STOPS=None` for a colour other than the example's orange, preview, then tune the five stops by hand until the top is light, the middle glows and the bottom is the pure brand colour. Render the round badge and other small pieces from `ui/screens.html` with `python3 tools/shot.py ui/screens.html`.

Files on the user's computer: raw 4K takes are often 200-400 MB. Copy them into the workspace once and work there.

## 1. Study the reference

```bash
python3 tools/refs.py cuts  ref.mp4                      # every hard cut and flash
python3 tools/refs.py sheet ref.mp4 work/ref.jpg 2       # two frames per second
python3 tools/refs.py zoom  ref.mp4 work/tr.jpg 4.1 4.9  # every frame of one transition
python3 tools/refs.py levels ref.mp4                     # loudness
```

Look at the sheets and write short notes under these headings, because the user will compare exactly these: caption size, place, colours and gradient direction; how words appear; how the small line sits next to the big one; shot length; how much presenter against B-roll; background treatment; each transition, frame by frame, with the sound that goes with it; recurring elements (corner label, dashes, grids); how it ends. When there are two references, note which one each habit comes from. Take the visual language, not the reference's logo, footage or exact words.

Then compare honestly: put a still of your version next to a still of the reference at the same size. If a stranger could not say they belong together, it is not done.

## 2. Listen and choose takes

```bash
python3 prep/1_listen.py --sound    # speech pieces with text and times; --no-asr for times only
```

Allow about 30 s per sentence and run it in the background. Recognition of Bangla mixed with English is rough: "ইংজিনিয়ের হোতে চান", "চের্জিপিটি". The `sounds like` line (plain sounds, no guessed words) settles doubts. Read both, compare with the user's script if there is one, and write the correct words yourself; the recogniser's spelling never goes on screen. For an English video set `HOT` to the names used. For Bangla leave it empty, because a list of Latin words makes the model answer in Latin letters.

Choose per line: the last clean take is usually the best; prefer lively over perfect. Drop false starts, repeated sentences, "umm", looks away from the camera. Write the pieces into `segments.py` with 0.1-0.2 s of air on both sides, in the order that sells: hook question, turn ("using it is not building it"), offer, what you learn, proof or projects, what you get, objection ("no Python? no problem"), call to action. Keep the speaker's words and meaning; do not splice words into something never said.

A good reel of this kind runs 45-80 s with 25-35 shots.

## 3. Word timing

Fill `TEXT` in `segments.py` with exactly what is spoken. Write words that appear in Latin or digits as `Shown=spoken`: `Python=পাইথন`, `২৬টি=ছাব্বিশটি`. Then:

```bash
python3 tl.py                       # the timeline
python3 prep/2_align.py             # work/words.json, start and end of each word
```

Words marked `?` or long gaps in the last line mean the text differs from what was said, or the name was spelled unlike its sound. Fix the spoken spelling and run again. A name the aligner does not know can score low and still be right; check its neighbours.

Needs `faster-whisper torch torchaudio uroman` (CPU builds are fine). For other languages set `LANGUAGE` and `LCODE` in `config.py` (for example `'en'` and `'eng'`).

## 4. Presenter footage and cut-out

```bash
python3 prep/3_base.py              # cuts and grades, handles phone HDR
nohup python3 prep/4_matte.py > work/matte.log 2>&1 &      # about 1 s per frame on two cores: start it before anything else needs doing
```

Look at `work/matte_check.jpg` (green must be clean around hair, hands and chair) and copy the printed `FACE` line into `config.py` when the presets are off. `TAIL` gives the presenter 1-2 s more life after the last word (slow motion of the last seconds), so the closing screen does not freeze.

If you change `segments.py` later, run 3, 4 and 5 again. Finished segments are only skipped when nothing about them changed.

The grade in `GRADE` is mild on purpose: a little contrast, no colour cast. The strong mood comes later from the re-lit room behind the presenter.

## 5. Voice

```bash
python3 prep/5_voice.py --check
```

`--check` prints what a recogniser hears before and after. One changed letter is noise; a missing syllable means the processing hurts the voice. Leave noise reduction out unless the room is really loud, then use very little and check again.

## 6. Shot plan

Write a table before building: time, spoken words, picture, caption (small line / big line), transition into it. Rules of thumb:

- One idea per shot, 1.0-2.5 s; long lists get one scene with rows that arrive on their words.
- The example ad: 36 shots in 75.7 s, 2.1 s on average, the shortest 0.7 s, the topic list 4.8 s. The presenter is on screen a bit over a third of the time, and always at the hook, the brand name, the turn and the call to action. Up to eight short footage shots in a row worked in between, because each one showed something new.
- Two or three designed moments that are not footage: a flat brand poster with the product name, a light scene (logo grid, square picture with guides), a wall of tiles.
- The big line is the one word a viewer must remember. Everything else is the small line or stays unsaid on screen.
- Mark where footage must be found, and what must be visible in it.

## 7. Material

See `references/broll.md`. Then

```bash
python3 prep/clips.py               # after filling CLIPS
python3 prep/photos.py              # after filling PHOTOS
python3 prep/screen.py ...          # your UI on a real laptop or phone
python3 prep/tiles.py               # wall of tiles
python3 tools/logos.py openai python docker
```

## 8. Scenes

Write `scenes.py` from the recipes in `references/scenes.md`. After each scene:

```bash
python3 preview.py work/p.jpg 6.0 6.4 6.9 7.3            # stills
python3 preview.py work/p.jpg 7.2-7.7                    # every frame of a transition
python3 preview.py work/p.jpg 72.0 74.9 --safe           # safe zone
```

Open the picture each time. Questions to ask of every still: is it clear what this is about, is the biggest thing the most important word, does the caption touch a face, is anything half-finished, does it look like a template?

## 9. Sound

```bash
python3 sound.py                    # work/voice.wav + cues + music -> mix.wav
```

It prints levels. Compare with the targets in `references/transitions-sound.md`.

## 10. Render and check

```bash
python3 render.py "work/v1.mp4" mix.wav
python3 tools/qa.py "work/v1.mp4"
```

About 0.2 s per frame and core: a 75 s reel takes 4-5 minutes on two cores. Run it in the background when it is longer than the shell limit. Then look at `work/qa_ends.jpg` (last clean frame of every shot: every caption complete?) and `work/qa_safe.jpg`, and go through the video once in a contact sheet with `tools/refs.py sheet`.

## 11. Deliver

Name it `<Project name> - Edited v1.mp4`. Send it in chat and copy it into the user's final folder, next to earlier versions. Compare the checksum of the copy. In the reply: what it is, length, anything invented or uncertain, sources of stock material if asked for. Keep it short.

## 12. Correction rounds

See `references/qa-corrections.md`. In short: list every comment, change those things only, new version number, prove the rest is unchanged.

## Time and machine notes

- Two cores and no graphics card are enough. Longest steps: listening (about 30 s per sentence), cut-out (about 1 s per frame, so 30-40 minutes for a 75 s reel) and finding footage.
- Render in parallel parts; `render.py` does this. Do not run the cut-out and a render at the same time.
- Memory: 4K takes are read by ffmpeg only; Python sees 1620x2880 at most.
- Long jobs: run them in the background, look at the log, and continue with footage or scenes meanwhile.
