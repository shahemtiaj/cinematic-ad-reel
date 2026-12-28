---
name: cinematic-ad-reel
description: Edits a vertical 9:16 talking-head ad reel from raw takes to finished MP4 in a bold real-footage style - big gradient Bangla captions with Bebas Neue capitals for English, presenter cleanly cut out over his re-lit room, real stock B-roll that matches the script, light-leak, circle and curve transitions, real sound effects, every caption inside the Meta safe zone. Use it for any promo, course ad or client reel with a person talking, especially when the user says "same as reference", "edit A to Z", "remove the AI slop", "improve the background removal", asks for Bangla kinetic captions, or gives a folder with raw clips, fonts and reference videos. Prefer it over card or glass style motion-graphics skills when the look should be cinematic with real footage and no cards, pills or 3D. Includes the working edit engine, fonts, sound library and checks.
license: MIT for code and guides, other parts see CREDITS.md
metadata:
  author: Shah Emtiaj
  version: 1.3.0
  website: https://shahemtiaj.com
  source: https://github.com/shahemtiaj/cinematic-ad-reel
---

# Cinematic ad reel

*Made by [Shah Emtiaj](https://shahemtiaj.com). Fonts: UN Bangla by UNDP Bangladesh, Bebas Neue by Dharma Type. All credits: [CREDITS.md](CREDITS.md).*

A complete way to turn raw talking-head takes into a finished vertical ad: choosing takes, word-exact timing, cut-out, scenes, stock footage, transitions, sound, checks and correction rounds. It was distilled from three real Bangla ads (75.7, 97.6 and 33 s) and more than fifty written corrections, from "the line gap is too much" to "the text is over his head". The point of the skill is to start the next video where the last one ended.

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
| `references/qa-corrections.md` | checks before delivery, how to run a correction round, what the client corrected in all three ads and why | before every delivery and after every round of feedback |
| `scripts/check_fonts.py` | looks at the fonts in the user's folder and draws them next to the suggested pair | as soon as the folder is there |
| `scripts/new_project.sh` | makes a ready project from the template | first command of the edit |
| `assets/template/` | engine, scene kit, preparation, preview, render, sound, checks | copied by the script |
| `assets/sfx/` | 57 real sound effects and a music bed, all CC0, with credits | copied by the script |
| `assets/fonts/` | UN Bangla Bold and Bebas Neue with their licences | copied by the script; used when the user brings no fonts |
| `examples/style-sheet.jpg` | stills of the second ad with the bundled fonts, safe zone drawn in | look at it first: this is the target look |
| `examples/security_ad_scenes.py`, `security_ad_segments.py` | scene file (50 shots) and edit list of the second ad | copy layout habits from here |
| `examples/offer_ad_scenes.py`, `offer_ad_segments.py` | a short offer ad (19 shots), the newest one | for a sale or a deadline: opening with him, counting number behind the head, stamped tiles, offer poster |
| `examples/course_ad_scenes.py`, `course_ad_segments.py` | the same for the first ad (36 shots) | for ideas and timing; its low captions and middle poster are no longer done |
| `CREDITS.md`, `LICENSE` | who made what, and the terms | when the skill is shared or somebody asks |

## The job in short

1. **Take stock.** Look into the project folder: raw takes, fonts, references, brand. Work on copies; originals stay untouched. Ask only for what is missing and cannot be found (usually the website for the call to action). When a website is given, take the logo from it.
2. **Settle the fonts** as soon as the user's folder is there: `python3 scripts/check_fonts.py <folder>`.
   - *No fonts in it*: use the bundled pair, **UN Bangla** for Bangla and **Bebas Neue** for English. Do not ask, just mention it.
   - *Fonts in it*: say in a sentence or two which were found and whether they work (Bangla in Unicode, joined conjuncts, heavy enough for headlines), show `font_check.jpg`, and **suggest UN Bangla + Bebas Neue for the best result**. The user decides. If they already said which fonts to use, or nobody is there to answer, use theirs where the check says OK, fill gaps with the bundled ones, and name the suggestion once in the reply.
   - Fonts from the user are for that user's videos. Never copy them into this skill or hand the files on.
3. **Settle the brand colour.** The skill has no colour of its own; `config.py` starts with `BRAND=None` and stops until one is set.
   - *The user named a colour*: use exactly that one.
   - *There is a logo, website or brand guide*: read the colour from it (`python3 tools/palette.py --logo logo.png`), use it and say in a sentence which one it is.
   - *Neither*: ask. Make the options with `python3 tools/palette.py colours.jpg` (lime, orange, crimson, gold, sky, emerald), show the picture and let the user pick one or give their own. Put it into the same message as the other questions.
   - *Nobody is there to answer*: take the option that suits the topic and stands out from the footage, and say at the top of the reply that the colour was chosen for them and is one line to change.
   Caption gradient, light leaks, corner label, bars, call to action and the interface pictures all follow from this one colour. On a bright colour white lettering turns dark by itself.
4. **Study the reference frame by frame** and write down what it really does: caption size and place, how the gradient runs, how long shots last, each transition with its sound. "Same as reference" was the first request and the first complaint.
5. `bash scripts/new_project.sh <folder>` (UN Bangla + Bebas Neue; add font files for the user's own choice), then fill `config.py`.
6. **Listen**: `prep/1_listen.py` lists everything said. Choose the best take of each line, write `segments.py`, order it so it makes sense as an ad.
7. **Timing**: `prep/2_align.py` gives the start of every word to 20 ms. All animation hangs on these times.
8. **Presenter**: `prep/3_base.py`, `prep/4_matte.py` (rough mask; start it early, about 1 s per frame), `prep/5_voice.py`.
9. **Plan the shots**: one row per shot with time, spoken words, picture, caption, transition. A new picture every 1 to 2.5 s. Presenter on screen a bit over a third of the time. Collect footage for every row that needs it.
10. **Build scenes** in `scenes.py`, looking at stills all the time with `preview.py --safe`. Then `python3 tools/qa.py --layout` until no CHECK line is left (it also reports words his head hides), and start `prep/6_cutout.py` for the real cut-out (about 3 s per frame that shows him).
11. **Sound**: `sound.py` collects the cues from the scenes by itself.
12. **Render** with `render.py`, then **check** with `tools/qa.py` and with your own eyes on the sheets it writes.
13. **Deliver** as `<Name> - Edited vN.mp4` in chat and in the user's final folder. Never overwrite an earlier version.
14. **Corrections**: read every comment, change exactly those things, prove with `tools/compare.py` that nothing else moved.

Details, commands and time budgets are in `references/workflow.md`.

## The rules that decided whether the client was happy

Each of these comes from a real correction. They are more important than any single effect.

1. **The picture shows what is being said, literally.** A fruit shop is not "Business", a container port is not "Docker". Business is a presenter in front of charts; Docker is a terminal with a docker build running on a real laptop. If a viewer with the sound off could not guess the topic, find another clip.
2. **No AI-slop look.** No 3D icons, no rounded cards with shadows, no pills in a row, no fake browser frames, no glassy panels, no emoji-like icons, no purple gradients. Type, real footage, real logos, hairlines and flat brand colour do the work.
3. **English is always in capitals of one Latin face (Bebas Neue), Bangla is always in the chosen Bangla face**, also inside one line and in the smallest label. The engine does this by itself through `Tx`, `Cap` and `Label`.
4. **Lines of one block stand close together.** The small word sits *in* the big one: it drops into the empty pocket between the tall strokes (ি ী ট ঠ র্ rise above the top bar, between them there is room) instead of floating above them. `cap` finds the pocket by itself; a flat word or English capitals have none, there it stays tucked onto the right end. Two small words can take two pockets (`pockets`). Lines are 24 px apart, measured from letter to letter (`snug`), so one hanging ু does not push a whole line away.
5. **Every word is fully on screen before the shot is covered.** A word that is still animating when the transition starts looks like a mistake. `tools/qa.py` finds these.
6. **Boxes, rows and columns are measured, not eyeballed.** Dashed boxes close at all four corners with the same distance to the text on every side. Equal widths, equal gaps, a side margin on lists (76 px), a face centred in its square by the measured head.
7. **The safe zone holds for everything readable in every scene**, not only for the call to action: x 65-1015, y 269-1248, because Reels covers the rest with its own buttons and texts. Captions hang from the top of the zone over the presenter and stand on its bottom edge over footage; the subject of a clip is moved clear of them. Only the small corner label and badge stay above it. The call to action itself fills the frame with brand colour and has the site typed and clicked.
8. **Sounds are recordings, never synthesised**, and each has its loudest point on the picture event. The first version was rejected mainly for its beeps.
9. **Transitions come from the reference, with their sound.** A cut without a transition is fine; the same transition four times in a row is not.
10. **In a correction round, change only what was asked.** "Don't change anything else" was written once and is meant every time.
11. **The cut-out is judged at the ear, the beard and the hair.** Deliver only with `prep/6_cutout.py`, look at heads in full size on flat colour, and put no outline around him.
12. **Do not repeat a designed scene from the last video.** The brand poster belongs to the ending; the product name in the middle gets a new form each time.
13. **No text lies on his head or face.** Whatever touches his head goes behind it; the engine does this by itself for every `Tx` and `cap`. Behind is only right while the words can still be read: a caption that would vanish behind his face is moved above the hair or below the beard, made smaller, or he is moved. Best is clear air between hair and text. Text also stays off the main thing in the footage (a laptop, a phone) and off other graphics (a dial, a logo).
14. **On screen only what he says.** Names, certificates and numbers come from the transcript, not from the script or the website.

## Working habits

- Preview constantly. A still costs a fifth of a second and shows what the code cannot. Read every word on every still, check Bangla conjuncts (যুক্তাক্ষর), look at the edges of the cut-out at full size.
- Show the user a finished video, not a plan, unless the request is unclear or footage is missing. Mention invented words on screen, if there are any.
- You cannot hear. Say so, rely on measured levels, and never claim that a sound "sounds good".
- Only free-licence footage and sound (Pexels, Freesound CC0). Skip clips labelled AI-generated, and never use photos of public figures. Keep a list of sources for the reply.
- Tool logos only for tools the speaker names, from official icon sets, unchanged.
- File names: letters, digits, spaces and `. _ -` only.
- Workspace files can disappear. Put finished videos into the user's folder as soon as they pass the checks.
- A box or an arrow the client draws on the frame is the exact place: put the thing there, even if a general rule says otherwise, and tell him about the rule in one sentence.
- After a project: add new corrections to `references/qa-corrections.md` and good new building blocks to `kit.py`, and offer the user the updated skill.

## Credits

Made by **Shah Emtiaj** ([shahemtiaj.com](https://shahemtiaj.com), [GitHub](https://github.com/shahemtiaj)). UN Bangla: UNDP Bangladesh, designed by Rajon, Unicode by Rashed (IMGN). Bebas Neue: Ryoichi Tsunekawa, Dharma Type. Both fonts are under the SIL Open Font License 1.1. Sounds, models and the rest are in `CREDITS.md`.

These credits belong to the skill. Keep them in it when it is shared or changed. Do not put them into a user's video, captions, file names or delivery message; when somebody asks who made the skill or the fonts, answer from here.
