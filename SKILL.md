---
name: cinematic-ad-reel
description: Edits a vertical 9:16 talking-head ad reel from raw takes to finished MP4 in a bold real-footage style - big gradient Bangla captions with Bebas Neue capitals for English, presenter cut out over his re-lit room, real stock B-roll that matches the script, light-leak, circle and curve transitions, real sound effects, brand poster and a call to action inside the Meta safe zone. Use it for any promo, course ad or client reel with a person talking, especially when the user says "same as reference", "edit A to Z", "remove the AI slop", asks for Bangla kinetic captions, or gives a folder with raw clips, fonts and reference videos. Prefer it over card or glass style motion-graphics skills when the look should be cinematic with real footage and no cards, pills or 3D. Includes the working edit engine, sound library and checks.
---

# Cinematic ad reel

A complete way to turn raw talking-head takes into a finished vertical ad: choosing takes, word-exact timing, cut-out, scenes, stock footage, transitions, sound, checks and correction rounds. It was distilled from a 75.7 s Bangla course ad that went through four versions and about thirty written corrections before the client approved it. The point of the skill is to start the next video where that one ended.

Everything is made with code in the workspace: a small compositor (Python, OpenCV, a little C) paints 1080x1920 frames, ffmpeg encodes them. No AI video or image generator is used: stock footage plus careful type looks more real anyway.

## When this skill, and when another

| Wanted look | Use |
|---|---|
| Cinematic, real footage, huge gradient captions, cut-out presenter, no cards | this skill |
| Flat cards, checklists, glass UI, animated explainers | a motion-graphics skill (Remotion or similar) |
| Only cut the silences and bad takes | a rough-cut skill |
| Editable After Effects layers wanted | another route: this skill delivers a flat MP4 |

If the user gives a reference video, the reference decides. Study it first (references/workflow.md, step 1) and change this style where the reference differs.

## What is in the folder

| Path | What | Read or run it |
|---|---|---|
| `references/workflow.md` | the whole job step by step, with commands and gates | at the start, always |
| `references/style.md` | type, colour, layout, captions, presenter, motion, and what was rejected | before designing any scene |
| `references/scenes.md` | a recipe per story beat, with code | when planning and building scenes |
| `references/engine.md` | every building block and its parameters | while writing scenes |
| `references/broll.md` | finding footage that fits the script, licences, UI on real screens, logos | before collecting material |
| `references/transitions-sound.md` | which transition where, which sound with it, levels, mix | when ordering scenes and mixing |
| `references/qa-corrections.md` | checks before delivery, how to run a correction round, lessons from v1 to v4 | before every delivery and after every round of feedback |
| `scripts/new_project.sh` | makes a ready project from the template | first command |
| `assets/template/` | engine, scene kit, preparation, preview, render, sound, checks | copied by the script |
| `assets/sfx/` | 54 real sound effects and a music bed, all CC0, with credits | copied by the script |
| `assets/fonts/` | UN Bangla Bold and Bebas Neue, both under the Open Font License | copied by the script |
| `examples/style-sheet.jpg` | stills in this style | look at it first: this is the target look |
| `examples/*.py` | the full 36-shot scene file and edit list of the ad this was distilled from | read for composition and timing |

## The job in short

1. **Take stock.** Look into the project folder: raw takes, fonts, references, brand. Work on copies; originals stay untouched. Ask only for what is missing and cannot be found (usually: the website for the call to action, brand colour or logo). When a website is given, take the logo and colour from it.
2. **Study the reference frame by frame** and write down what it really does: caption size and place, how the gradient runs, how long shots last, each transition with its sound. "Same as reference" was the first request and the first complaint.
3. `bash scripts/new_project.sh <folder>` (add `unbangla` or font files for another typeface), then fill `config.py`.
4. **Listen**: `prep/1_listen.py` lists everything said. Choose the best take of each line, write `segments.py`, order it so it makes sense as an ad.
5. **Timing**: `prep/2_align.py` gives the start of every word to 20 ms. All animation hangs on these times.
6. **Presenter**: `prep/3_base.py`, `prep/4_matte.py` (start it early, about 1 s per frame), `prep/5_voice.py`.
7. **Plan the shots**: one row per shot with time, spoken words, picture, caption, transition. A new picture every 1 to 2.5 s. Presenter on screen a bit over a third of the time. Collect footage for every row that needs it.
8. **Build scenes** in `scenes.py`, looking at stills all the time with `preview.py`.
9. **Sound**: `sound.py` collects the cues from the scenes by itself.
10. **Render** with `render.py`, then **check** with `tools/qa.py` and with your own eyes on the sheets it writes.
11. **Deliver** as `<Name> - Edited vN.mp4` in chat and in the user's final folder. Never overwrite an earlier version.
12. **Corrections**: read every comment, change exactly those things, prove with `tools/compare.py` that nothing else moved.

Details, commands and time budgets are in `references/workflow.md`.

## The rules that decided whether the client was happy

Each of these comes from a real correction. They are more important than any single effect.

1. **The picture shows what is being said, literally.** A fruit shop is not "Business", a container port is not "Docker". Business is a presenter in front of charts; Docker is a terminal with a docker build running on a real laptop. If a viewer with the sound off could not guess the topic, find another clip.
2. **No AI-slop look.** No 3D icons, no rounded cards with shadows, no pills in a row, no fake browser frames, no glassy panels, no emoji-like icons, no purple gradients. Type, real footage, real logos, hairlines and flat brand colour do the work.
3. **English is always Bebas Neue in capitals, Bangla is always the chosen Bangla face**, also inside one line and in the smallest label. The engine does this by itself through `Tx`, `Cap` and `Label`.
4. **The small caption line is tucked onto the big one**, at its right end by default, so the two read as one block. Not floating in the middle above it.
5. **Every word is fully on screen before the shot is covered.** A word that is still animating when the transition starts looks like a mistake. `tools/qa.py` finds these.
6. **Boxes, rows and columns are measured, not eyeballed.** Equal widths, equal gaps, a side margin on lists (76 px), a face centred in its square by the measured head.
7. **The call to action is strong and safe.** It fills the frame with brand colour, has the site typed and clicked, and everything readable lies inside x 65-1015, y 269-1248 because Reels covers the rest with its own buttons.
8. **Sounds are recordings, never synthesised**, and each has its loudest point on the picture event. The first version was rejected mainly for its beeps.
9. **Transitions come from the reference, with their sound.** A cut without a transition is fine; the same transition four times in a row is not.
10. **In a correction round, change only what was asked.** "Don't change anything else" was written once and is meant every time.

## Working habits

- Preview constantly. A still costs a fifth of a second and shows what the code cannot. Read every word on every still, check Bangla conjuncts (যুক্তাক্ষর), look at the edges of the cut-out at full size.
- Show the user a finished video, not a plan, unless the request is unclear or footage is missing. Mention invented words on screen, if there are any.
- You cannot hear. Say so, rely on measured levels, and never claim that a sound "sounds good".
- Only free-licence footage and sound (Pexels, Freesound CC0). Skip clips labelled AI-generated, and never use photos of public figures. Keep a list of sources for the reply.
- Tool logos only for tools the speaker names, from official icon sets, unchanged.
- File names: letters, digits, spaces and `. _ -` only.
- Workspace files can disappear. Put finished videos into the user's folder as soon as they pass the checks.
- After a project: add new corrections to `references/qa-corrections.md` and good new building blocks to `kit.py`, and offer the user the updated skill.
