# Cinematic Ad Reel

A free Claude skill that turns raw talking-head takes into a finished vertical ad (1080x1920 MP4): Bangla and English kinetic captions timed to every spoken word, a clean cut-out of the presenter, real B-roll, transitions, sound design and a call to action, all inside the Reels safe zone.

Everything is painted with code (Python, OpenCV, a little C) and encoded with ffmpeg. No AI video or image generator is used, and no video editor is needed.

<p align="center"><img src="docs/demo.gif" width="728" alt="Three vertical ads playing side by side: gradient Bangla and English captions over real footage, with zoom, curve, light and light-leak transitions"></p>

<p align="center"><b><a href="../../releases/latest">Download the skill</a></b> · made by <a href="https://shahemtiaj.com">Shah Emtiaj</a></p>

## What it does

- Listens to the raw clips, helps choose the best takes and builds the edit list
- Finds the start of every spoken word, so each caption word lands on time
- Checks the fonts in your folder, and has two good ones ready if you bring none
- Cuts out the presenter with whole hair, ears, glasses and beard, and re-lights the room behind him
- Sets Bangla in a display font and every English word in capitals, sized to match the মাত্রা automatically
- Places your own app or terminal on real laptop and phone screens in stock footage
- Light leak, circle, curve, zoom, burn and other transitions, each with its sound
- Mixes voice, 54 real sound effects and music to -13.6 LUFS
- Checks the result: cut-off words, safe zone in every shot, black or frozen frames, loudness, and what changed between two versions

It was distilled from two real Bangla course ads and every correction their client wrote. Those corrections are now rules in [`references/`](references).

![Stills from one ad with the included fonts. The green line is the Reels safe zone.](examples/style-sheet.jpg)

## Install

**Claude app:** download `cinematic-ad-reel.skill` from the [latest release](../../releases/latest) and add it where you manage your skills.

**Claude Code:**

```bash
git clone https://github.com/shahemtiaj/cinematic-ad-reel ~/.claude/skills/cinematic-ad-reel
```

Then give Claude a folder with your raw clips and say something like:

> Edit this into a vertical ad reel from A to Z. The website is example.com.

A reference video, your own fonts and your logo make the result better.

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
cd my-reel                               # fill in config.py and segments.py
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
- About 8 GB of memory. No graphics card needed. On two CPU cores a 75-second reel takes 30 to 40 minutes for the rough mask, about 45 minutes for the final cut-out and about 5 minutes to render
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
| `examples/` | two complete scene files (36 and 50 shots), their edit lists and a style sheet |

## Credits and licence

Made by **[Shah Emtiaj](https://shahemtiaj.com)** with Claude. The code and guides are under the [MIT licence](LICENSE): free to use, change and share, also in paid work. Videos you make with it need no credit.

Other parts keep their own terms. The full list is in [`CREDITS.md`](CREDITS.md):

- **UN Bangla:** designed by Rajon, Unicode by Rashed (IMGN), for UNDP Bangladesh. SIL Open Font License 1.1
- **Bebas Neue:** Ryoichi Tsunekawa, Dharma Type. SIL Open Font License 1.1
- **Sounds:** all CC0 from Freesound, authors in [`assets/sfx/CREDITS.md`](assets/sfx/CREDITS.md)
- **Matting models:** not included, downloaded from their own sources when needed. Robust Video Matting is GPL-3.0, the others are Apache 2.0
- **Preview pictures:** stock footage from Pexels. Product names and logos belong to their owners
