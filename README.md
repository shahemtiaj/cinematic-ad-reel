# Cinematic Ad Reel

A Claude skill that turns raw talking-head takes into a finished vertical ad (1080x1920 MP4): Bangla and English kinetic captions timed to every spoken word, a cut-out presenter, real B-roll, transitions, sound design and a call to action that stays inside the Reels safe zone.

Everything is painted with code (Python, OpenCV, a little C) and encoded with ffmpeg. No AI video or image generator is used, and no video editor is needed.

<p align="center"><img src="docs/demo.gif" width="240" alt="Three shots with captions and transitions"></p>

![Stills in this style](examples/style-sheet.jpg)

## What it does

- Listens to the raw clips, helps choose the best takes and builds the edit list
- Finds the start of every spoken word, so each caption word lands on time
- Cuts out the presenter and re-lights the room behind him
- Sets Bangla in a display font and every English word in Bebas Neue capitals, sized to match the মাত্রা automatically
- Places your own app or terminal on real laptop and phone screens in stock footage
- Light leak, circle, curve, zoom, burn and other transitions, each with its sound
- Mixes voice, 54 real sound effects and music to -13.6 LUFS
- Checks the result: cut-off words, safe zone, black or frozen frames, loudness, and what changed between two versions

It was distilled from a real 75-second course ad that went through four rounds of client feedback. Those corrections are written down as rules in [`references/`](references).

## Install

**Claude app:** download `cinematic-ad-reel.skill` from the [latest release](../../releases/latest) and add it where you manage your skills.

**Claude Code:**

```bash
git clone https://github.com/shahemtiaj/cinematic-ad-reel ~/.claude/skills/cinematic-ad-reel
```

Then give Claude a folder with your raw clips and say something like:

> Edit this into a vertical ad reel from A to Z. The website is example.com.

A reference video, your own fonts and your logo make the result better.

## Use it without Claude

```bash
bash scripts/new_project.sh my-reel      # makes a project, compiles the C part, downloads the matting model
cd my-reel                               # fill in config.py and segments.py
python3 prep/1_listen.py --sound         # what is said, and when
python3 prep/2_align.py                  # word timing
python3 prep/3_base.py
python3 prep/4_matte.py                  # presenter cut-out
python3 prep/5_voice.py
python3 preview.py out.jpg 1.2 3.4       # stills while you write scenes.py
python3 sound.py
python3 render.py reel.mp4 mix.wav
python3 tools/qa.py reel.mp4
```

The full guide is in [`references/workflow.md`](references/workflow.md).

## Requirements

- Linux, Python 3.10 or newer, gcc, ffmpeg with zscale
- `pip install numpy opencv-python-headless pillow scipy regex onnxruntime faster-whisper torch torchaudio uroman`
- About 8 GB of memory. No graphics card needed: on two CPU cores a 75-second reel takes 30 to 40 minutes for the cut-out and about 5 minutes to render
- Optional: Playwright with Chrome, for the small UI pictures and logos

It has been built and tested on Linux only.

## Fonts

UN Bangla Bold and Bebas Neue are included. The original look used Shadhinata and Alinur Tatsama by Lipighor. They are free for design work but may not be redistributed, so [add your own copies](assets/fonts/lipighor/README.md) if you want them.

## Folder

| Path | What |
|---|---|
| `SKILL.md` | the instructions Claude reads first |
| `references/` | workflow, style, scene recipes, engine, B-roll, sound, checks |
| `assets/template/` | the edit engine and all tools |
| `assets/sfx/` | sound effects and music |
| `examples/` | the complete 36-shot scene file, the edit list and a style sheet |

## Licence and credits

The code and guides are under the [MIT licence](LICENSE). Other parts keep their own terms:

- **Sounds:** all CC0 from Freesound, authors listed in [`assets/sfx/CREDITS.md`](assets/sfx/CREDITS.md)
- **UN Bangla** (UNDP Bangladesh) and **Bebas Neue:** SIL Open Font License 1.1, texts in [`assets/fonts/`](assets/fonts)
- **Robust Video Matting:** not included, downloaded from [its own repository](https://github.com/PeterL1n/RobustVideoMatting) during setup, GPL-3.0
- **Preview images:** stock footage and photos from Pexels. Product names and logos belong to their owners

Made by [Shah Emtiaj](https://shahemtiaj.com) with Claude.
