# Workflow

Contents: 0 Set up · 1 Study the reference · 2 Listen and choose takes · 3 Word timing · 4 Presenter footage and cut-out · 5 Voice · 6 Shot plan · 7 Material · 8 Scenes · 9 Sound · 10 Render and check · 11 Deliver · 12 Correction rounds · Time and machine notes

All commands run inside the project folder made in step 0.

## 0. Set up

```bash
python3 <skill>/scripts/check_fonts.py "<the user's folder>"               # which fonts are there, do they work
bash <skill>/scripts/new_project.sh reel                                  # UN Bangla + Bebas Neue, bundled
bash <skill>/scripts/new_project.sh reel "headline.ttf" "small.ttf"       # the user's Bangla fonts, Bebas Neue for English
bash <skill>/scripts/new_project.sh reel unbangla unbangla "latin.ttf"    # another face for English
cd reel
```

The script copies the template, sounds and fonts, compiles `fast.c` for this machine, fetches the matting model (107 MB, GitHub) and names missing Python packages. If GitHub is blocked, get the file another way and put it into `models/`.

Fill `config.py`: raw clips with short names, brand colour (see below), site, the small line above the site, logo and badge paths, `BASE_W` (1620 for 4K sources, 1080 for 1080p).

**Fonts.** `check_fonts.py` answers with one of three results:

| Result | What to do |
|---|---|
| no fonts (exit code 3) | use UN Bangla + Bebas Neue from the skill, no question needed |
| usable fonts (0) | tell the user what was found, show `font_check/font_check.jpg`, suggest UN Bangla + Bebas Neue for the best result, let the user choose |
| fonts, but none usable (4) | say why in plain words (old Bijoy/ANSI font, conjuncts do not join, letters missing), use the bundled pair |

Why the pair is suggested: UN Bangla is heavy, clean and holds all conjuncts; Bebas Neue is narrow, so long English words stay large; and sizes, line gaps and boxes were set with Bebas Neue capitals. Other faces work, because the engine measures them, but look at more stills. A light Bangla font is for the small lines only. When the user has clearly named the fonts for the job, use them and mention the suggestion only once.

Preview a hard line early, for example "ইঞ্জিনিয়ারিং স্ট্রাটেজি ক্লাসের ব্যবহারকারী, ২৬টি AI Project".

**Brand colour.** `BRAND` in `config.py` is empty on purpose. In this order:

1. The user gave a colour: use it, as `(R,G,B)` or `'#RRGGBB'`.
2. There is a logo or website: open it, take the real logo, `python3 tools/palette.py --logo logo.png` prints its main colours. Use the leading one, not a guess, and tell the user which it is.
3. Nothing: `python3 tools/palette.py colours.jpg` draws a card for each ready-made colour (caption, label, bar, light scene). Show it and ask: "Which colour is your brand? Pick one of these, or send me your own." Own candidates go on the command line: `python3 tools/palette.py colours.jpg '#E98249' 12,120,220`.

`colors.py` works out the rest: the caption gradient (a dark navy is lifted until it glows on black), a darker shade for light scenes, and dark lettering on bright colours such as lime, yellow or gold. Tune `CAPTION_STOPS` by hand only if a still shows the need: light at the top, glowing in the middle, the pure colour at the bottom. `ROOM` tints the room behind the presenter; the cool blue default suits most colours, a dark green suits lime. Look at one presenter shot and one light scene before building on.

Render the round badge and other small pieces from `ui/screens.html` with `python3 tools/shot.py ui/screens.html`.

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
# later, when scenes.py stands (step 8):
nohup python3 prep/6_cutout.py > work/cutout.log 2>&1 &    # the real cut-out, only for frames the scenes show, about 3 s each
```

The first one is a rough mask, enough to place things. The second makes the edge that is delivered: three models vote on body and hands, a hair-detail model works along the outline of the head, and the edge is steadied over time. The engine switches over by itself, frame by frame. **Never deliver with the rough mask**: background removal was commented on three times in the second ad, always for the ear, the beard and the hair.

Look at `work/matte_check.jpg` (green must be clean around hair, hands and chair) and copy the printed `FACE` line into `config.py` when the presets are off. `TAIL` gives the presenter 1-2 s more life after the last word (slow motion of the last seconds), so the closing screen does not freeze.

Check `work/cutout_check.jpg` (all shots on flat brand colour) and `work/cutout_jumps.jpg` (the frames whose outline changes most; normally just hands coming into the picture), then look at two or three heads at full size. The script opens the shadows for the models and compares heads of the same pose, so dark shelves and books rarely stick any more; it needs a few seconds of him moving a little for that and says so if it skips it. If an object behind the head still sticks to it, give its place in `CLUTTER` and run `6_cutout.py --redo`.

If you change `segments.py` later, run 3, 4, 5 and 6 again. Finished segments are only skipped when nothing about them changed; 6 keeps finished pieces even when they move.

The grade in `GRADE` is mild on purpose: a little contrast, no colour cast. The strong mood comes later from the re-lit room behind the presenter.

## 5. Voice

```bash
python3 prep/5_voice.py --check
```

`--check` prints what a recogniser hears before and after. One changed letter is noise; a missing syllable means the processing hurts the voice. Leave noise reduction out unless the room is really loud, then use very little and check again.

## 6. Shot plan

Write a table before building: time, spoken words, picture, caption (small line / big line), transition into it. Rules of thumb:

- One idea per shot, 1.0-2.5 s; long lists get one scene with rows that arrive on their words.
- The first example ad: 36 shots in 75.7 s, 2.1 s on average, the shortest 0.7 s, the topic list 4.8 s. The presenter is on screen a bit over a third of the time, and always at the hook, the brand name, the turn and the call to action. Up to eight short footage shots in a row worked in between, because each one showed something new.
- Two or three designed moments that are not footage: a flat brand poster with the product name, a light scene (logo grid, square picture with guides), a wall of tiles.
- Only what he says: check every name on the shot plan against the transcript, not against the script or the website. One certificate from the script that he skipped had to come out again.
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
python3 preview.py work/p.jpg 72.0 74.9 --safe           # with the safe zone drawn: use it for every scene, not only the last
python3 tools/qa.py --layout                             # measures every word of every scene against the zone and the line gaps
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

About 0.2 s per frame and core: a 75 s reel takes 4-5 minutes on two cores. Run it in the background when it is longer than the shell limit. Then look at `work/qa_ends.jpg` (last clean frame of every shot with the safe zone: every caption complete, everything inside?), and go through the video once in a contact sheet with `tools/refs.py sheet`.

## 11. Deliver

Name it `<Project name> - Edited v1.mp4`. Send it in chat and copy it into the user's final folder, next to earlier versions. Compare the checksum of the copy. In the reply: what it is, length, anything invented or uncertain, sources of stock material if asked for. Keep it short.

## 12. Correction rounds

See `references/qa-corrections.md`. In short: list every comment, change those things only, new version number, prove the rest is unchanged.

## Time and machine notes

- Two cores and no graphics card are enough. Longest steps: listening (about 30 s per sentence), rough mask (about 1 s per frame, 30-40 minutes for a 75 s reel), final cut-out (about 3 s per frame that shows him, 45 minutes for 950 frames) and finding footage.
- Render in parallel parts; `render.py` does this. Do not run the cut-out and a render at the same time.
- Memory: 4K takes are read by ffmpeg only; Python sees 1620x2880 at most. The final cut-out needs about 1.6 GB per worker and picks their number itself. Larger background-removal models (the full BiRefNet family) do not fit into 8 GB.
- Disk: `work/alpha.u8` takes 4.7 MB per finished frame, about 5 GB for a whole reel.
- Long jobs: run them in the background, look at the log, and continue with footage or scenes meanwhile.
