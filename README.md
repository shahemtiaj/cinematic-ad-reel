# Cinematic Ad Reel

A free Claude skill that turns raw talking-head takes into a finished vertical ad (1080x1920 MP4): Bangla and English kinetic captions timed to every spoken word, a clean cut-out of the presenter, real B-roll, transitions, sound design and a call to action, all inside the Reels safe zone.

Everything is painted with code (Python, OpenCV, a little C) and encoded with ffmpeg. No AI video or image generator is used, and no video editor is needed.

<p align="center"><img src="docs/demo.gif" width="728" alt="Three vertical ads playing side by side: lime gradient Bangla and English captions over real footage, with zoom, curve, light and light-leak transitions"></p>

<p align="center"><b><a href="../../releases/latest">Download the skill</a></b> · made by <a href="https://shahemtiaj.com">Shah Emtiaj</a></p>

## See it move

**Text goes behind the head, by itself.** A caption that touches the presenter's hair or face is painted behind him, and the check tells you when a word can no longer be read.

<p align="center"><img src="docs/behind.gif" width="720" alt="The same shot twice with one giant Bangla word: left it lies on his hair, right it stands behind his head"></p>

<p align="center"><img src="docs/ad-behind.gif" width="608" alt="The same in a vertical ad: left the caption lies on his hair, right it stands behind his head"></p>

**Clean cut-out, no green screen.** Hair, ears, glasses and hands, from a normal clip in a normal room.

<p align="center"><img src="docs/cutout.gif" width="720" alt="Left the raw clip, right the same man cut out while the background behind him changes: transparent grid, fireworks, blue tech, sparklers, flat lime"></p>

<p align="center"><img src="docs/ad-cutout.gif" width="712" alt="Three steps side by side: the raw clip, the man cut out on flat lime, and the same man in front of fireworks in the ad"></p>

**Captions on the word.** Every word lands when it is spoken, Bangla and English in one line.

<p align="center"><img src="docs/captions.gif" width="720" alt="Four Bangla caption styles: gradient, letter by letter, highlight bar and dashed box"></p>

<p align="center"><img src="docs/ad-captions.gif" width="712" alt="Three shots: a headline above a laptop, a dial that lights up around the presenter, an offer line over a sparkler"></p>

**Words fit into each other.** Bangla letters such as ি, ট and জি rise above the top bar. The small word drops into the empty pocket between them, instead of floating above the line.

<p align="center"><img src="docs/placement.jpg" width="720" alt="Three Bangla captions, before and now: the small white word moves from above the big word into the space between its tall strokes"></p>

**Transitions with their own sound.** Light leak, circle, curve, zoom, flash and more.

<p align="center"><img src="docs/transitions.gif" width="720" alt="Five numbered transitions: light leak, circle, curve, zoom and flash"></p>

<p align="center"><img src="docs/ad-transitions.gif" width="712" alt="Six short shots joined by six different transitions"></p>

## Your brand colour

Lime is only the colour of these previews. The skill has no colour of its own:

- **You name a colour:** it uses exactly that one, for example `#E98249`.
- **You give a logo or a website:** it reads the colour from there.
- **You give neither:** it shows you these options and asks. You can also answer with your own.

The caption gradient, light leaks, bars and the call to action all follow from that one colour. Lettering on a bright colour turns dark by itself, so it stays readable.

<p align="center"><img src="docs/colours.jpg" width="720" alt="Six cards with the same caption, bar and light scene in lime, orange, crimson, gold, sky and emerald"></p>

## What it does

- Listens to the raw clips, helps choose the best takes and builds the edit list
- Finds the start of every spoken word, so each caption word lands on time
- Checks the fonts in your folder, and has two good ones ready if you bring none
- Cuts out the presenter with whole hair, ears, glasses and beard, also in front of dark shelves, and re-lights the room behind him
- Keeps his head in front of every caption, dashed box included
- Uses your brand colour everywhere, or shows options and asks when you have not named one
- Drops the small word of a caption into the space between the tall strokes of the big one
- Sets Bangla in a display font and every English word in capitals, sized to match the মাত্রা automatically
- Places your own app or terminal on real laptop and phone screens in stock footage
- Light leak, circle, curve, zoom, burn and other transitions, each with its sound
- Mixes voice, 57 real sound effects and music to -13.6 LUFS
- Checks the result: cut-off words, words hidden by his head, safe zone in every shot, black or frozen frames, loudness, and what changed between two versions

It was distilled from three real Bangla ads and every correction their client wrote. Those corrections are now rules in [`references/`](references).

![Stills from one ad with the included fonts. The white line is the Reels safe zone.](examples/style-sheet.jpg)

## Install

**Claude app:** download `cinematic-ad-reel.skill` from the [latest release](../../releases/latest) and add it where you manage your skills.

**Claude Code:**

```bash
git clone https://github.com/shahemtiaj/cinematic-ad-reel ~/.claude/skills/cinematic-ad-reel
```

Then give Claude a folder with your raw clips and say something like:

> Edit this into a vertical ad reel from A to Z. The website is example.com.

A reference video, your own fonts and your logo make the result better.

## Update to a newer version

Your version is the `version:` line at the top of `SKILL.md`. What is new stands on the [releases page](../../releases). To hear about new versions, choose **Watch → Custom → Releases** on this page.

**Installed with git clone (Claude Code):**

```bash
cd ~/.claude/skills/cinematic-ad-reel
git pull
```

Then start a new Claude session, so it reads the new version. If `git pull` complains about files you changed yourself, keep them aside first: `git stash`, `git pull`, `git stash pop`.

To stay on one fixed version instead, or to go back to an older one:

```bash
git fetch --tags
git checkout v1.3.0        # any version from the releases page
git checkout main          # back to the newest
```

**Installed from a release (Claude app):**

1. Download the new `cinematic-ad-reel.skill` from the [latest release](../../releases/latest).
2. Add it where you manage your skills, the same way as the first time. It has the same name, so it takes the place of the old one. If you see both afterwards, remove the older one.
3. Start a new chat.

**Installed from a release (Claude Code, without git):** a `.skill` file is a zip. Remove the old folder first, so no old files stay behind:

```bash
rm -r ~/.claude/skills/cinematic-ad-reel
unzip cinematic-ad-reel.skill -d ~/.claude/skills/
```

**A reel you have already started** keeps the engine it was made with, so nothing changes in the middle of a job. To give it the new one, copy these over it. Your `config.py`, `segments.py` and `scenes.py` stay as they are:

```bash
S=~/.claude/skills/cinematic-ad-reel/assets
cp -r $S/template/{engine.py,colors.py,kit.py,timeline.py,sound.py,preview.py,render.py,fast.c,tools} my-reel/
cp $S/template/prep/6_cutout.py my-reel/prep/
cp $S/sfx/* my-reel/sfx/
```

## Fonts

**UN Bangla** and **Bebas Neue** are included, and they are the pair this style looks best with.

- **You add no fonts:** the skill uses UN Bangla for Bangla and Bebas Neue for English.
- **You add your own:** the skill checks them first. It tests whether Bangla is really Unicode (old Bijoy fonts are not), whether conjuncts (যুক্তাক্ষর) join and whether the weight is heavy enough for headlines. Then it shows them next to UN Bangla and Bebas Neue, and you choose.

You can run the check yourself:

```bash
python3 scripts/check_fonts.py my-folder
```

## Use it without Claude

```bash
bash scripts/new_project.sh my-reel      # makes a project, compiles the C part, downloads the matting model
cd my-reel                               # fill in config.py (brand colour!) and segments.py
python3 tools/palette.py colours.jpg      # brand colour options, if you have none yet
python3 prep/1_listen.py --sound         # what is said, and when
python3 prep/2_align.py                  # word timing
python3 prep/3_base.py
python3 prep/4_matte.py                  # rough mask of the presenter
python3 prep/5_voice.py
python3 preview.py out.jpg --safe 1.2 3.4   # stills with the safe zone while you write scenes.py
python3 tools/qa.py --layout             # every text and box against the safe zone
python3 prep/6_cutout.py                 # the final cut-out
python3 sound.py
python3 render.py reel.mp4 mix.wav
python3 tools/qa.py reel.mp4
```

To use your own fonts, add them to the first line: `new_project.sh my-reel headline.ttf small-lines.ttf english.ttf`. The full guide is in [`references/workflow.md`](references/workflow.md).

## Requirements

- Linux, Python 3.10 or newer, gcc, ffmpeg with zscale
- `pip install numpy opencv-python-headless pillow fonttools scipy regex onnxruntime mediapipe faster-whisper torch torchaudio uroman`
- About 8 GB of memory. No graphics card needed. On two CPU cores a 75-second reel takes 30 to 40 minutes for the rough mask, about 50 minutes for the final cut-out and about 5 minutes to render
- Optional: Playwright with Chrome, for the small UI pictures and logos

It has been built and tested on Linux only.

## Folder

| Path | What |
|---|---|
| `SKILL.md` | the instructions Claude reads first |
| `references/` | workflow, style, scene recipes, engine, B-roll, sound, checks |
| `scripts/` | font check and project setup |
| `assets/template/` | the edit engine and all tools |
| `assets/sfx/` | sound effects and music |
| `assets/fonts/` | UN Bangla and Bebas Neue with their licences |
| `examples/` | three complete scene files (36, 50 and 19 shots), their edit lists and a style sheet |

## Credits and licence

Made by **[Shah Emtiaj](https://shahemtiaj.com)** with Claude. The code and guides are under the [MIT licence](LICENSE): free to use, change and share, also in paid work. Videos you make with it need no credit.

Other parts keep their own terms. The full list is in [`CREDITS.md`](CREDITS.md):

- **UN Bangla:** designed by Rajon, Unicode by Rashed (IMGN), for UNDP Bangladesh. SIL Open Font License 1.1
- **Bebas Neue:** Ryoichi Tsunekawa, Dharma Type. SIL Open Font License 1.1
- **Sounds:** all CC0 from Freesound, authors in [`assets/sfx/CREDITS.md`](assets/sfx/CREDITS.md)
- **Matting models:** not included, downloaded from their own sources when needed. Robust Video Matting is GPL-3.0, the others are Apache 2.0
- **Preview pictures:** stock footage from Pexels, the presenter in the animations included. Product names and logos belong to their owners
