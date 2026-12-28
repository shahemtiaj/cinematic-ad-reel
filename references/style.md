# Style guide

Contents: 1 Feel · 2 Type · 3 The caption · 4 Colour · 5 Layout and safe zone · 6 Presenter · 7 Footage look · 8 Designed scenes · 9 Motion · 10 Corner label · 11 Rejected, do not repeat

## 1. Feel

Dark, cinematic, fast, confident. Real people and real places with very large type on top. One brand colour does all the shouting. It should look like an editor cut it, not like a template filled itself in.

Look at `examples/style-sheet.jpg` (stills of the second ad, safe zone drawn in green) before reading on.

Test for the "AI slop vibe": cover the footage and look only at what was drawn. If there are cards, pills, icons in tiles, soft shadows, glass, gradients in the background or a fake browser window, it fails. If there is only type, a line, a flat colour field and a real logo, it passes.

## 2. Type

| Role | Face | Notes |
|---|---|---|
| Big Bangla | `'S'`: UN Bangla Bold, or the user's own heavy face | headline words, 180-460 px |
| Small Bangla | `'T'`: UN Bangla Bold, or the user's own clean face | tucked line, 84-130 px; corner line 28 px |
| All English, in every size | Bebas Neue, capitals, slight tracking (another Latin face only when the user wants it) | done automatically by `Mix`: every Latin run inside any text switches face and case |

- English words stay in Latin letters: PYTHON, AI ENGINEER, PORTFOLIO. Bangla words stay Bangla. Numbers follow the client's text: ২৬টি, ১০টি.
- **UN Bangla Bold and Bebas Neue are bundled** and are the suggestion for every job (see "Fonts" in `references/workflow.md`). Fonts the user brings are checked, shown next to this pair, and used when the user wants them. If the user names a font for a job, use it.
- Both bundled fonts are under the SIL Open Font License: free for every video, and the files may be passed on with their licence texts. Many other Bangla fonts are free to use but not to pass on, so a user's font files stay out of the skill and out of deliveries.
- English capitals are sized so their top meets the মাত্রা. The engine measures the Bangla face for this, so it works for any font; look at one mixed line anyway.
- Never stretch, outline or slant the type. Never use more than one Bangla family and one Latin face in a video.
- Let words be as large as the safe width allows: `maxw=930` (880 inside a dashed box, the box needs its padding) with a generous `size`; `Tx` shrinks to fit.

## 3. The caption

A block of two lines, sometimes three, made with `cap(small, big, times_small, times_big, y, ...)`.

- **Big line**: the one or two words to remember. On dark pictures the gradient `od`, made from the brand colour: very light at the top, glowing in the middle, the pure colour at the bottom, a slight diagonal shimmer, a thin lit top edge, a soft glow, a tight dark shadow. Flat one-colour text and a two-colour rainbow gradient were both rejected.
- **Small line**: white, and *inside* the shape of the big word. Bangla letters such as ি ী ট ঠ জি র্ rise above the top bar; between two of them is an empty pocket, and that is where the small word goes, as low as the letters allow, a little smaller if needed (client's drawing on three slides: "move the text, use this style in every text line"). `cap` does it by itself. Two words in two pockets: `pockets(big,[('৫টা',t1,(0,.46)),('সিনেমাটিক',t2,(.5,1))])`. A word with a flat top (পেছনে, দক্ষতা) or in capitals has no pocket: there `side='r'` puts the small line's right end over the right end of the big line, close enough to nearly touch it but never on top of a letter. `tuck=False` switches the pocket off. `Cap` measures the painted letters and keeps 16 px (12 px above a dashed box), so hooks such as ি need no hand tuning. `side='l'` for the left end when the picture needs the right side free. The client's words: a small line in the middle looks lost, move it to the right.
- **Third line** (`c=`): small, below the big one at the right.
- On light scenes: big line `light=True` (a darker shade of the brand colour, no glow), small line ink.
- **Dashed box** around the big line (`box=True`, default on dark): only in presenter shots, like a selection in an editor. Off (`box=False`) over footage. The client marked it seven times in one round, so its construction is fixed in the engine: four solid corner pieces that always meet, whole dashes with equal gaps between them, a full line on all four sides, the same distance (26 px) from the letters on every side, centred on the body of the letters so a hanging `?` or `ু` does not push the word up. Do not draw another box by hand.
- **Line gap**: lines of one block stand 24 px apart, measured from ink to ink. `snug([...],BOT)` or `snug([...],top=TOP)` measures from letter to letter and lets lines slide into each other; `settle` and `settle_top` measure whole lines. A gap that comes from font metrics or a guessed baseline looks far too wide with capitals; "the line gap is too much" was the first comment on the second ad.
- Words arrive exactly when spoken. `mode='char'` types letters of one strong word with a small pop, `mode='word'` lets each word rise and sharpen. Vary them.
- Two places only, both inside the safe zone: hanging from the top over the presenter's head (`.top(TOP)`, y 286 downwards), or standing on the bottom edge of the zone over footage (`settle(...,BOT)`, y 1236 upwards). Never in the lower third of the frame: that is where Reels puts its own text. Over footage always with `base(d,A)`, the dark band that follows the text.

The spoken sentence is not transcribed in full. The caption is a headline for the shot.

## 4. Colour

- One brand colour, ink (near-black 22,21,24), white, and an off-white for light scenes. Red only for "wrong, the old way": the turn from user to builder, the tape across "not the same thing".
- Presenter shots: cool blue-grey room (`'cool'`), so skin and brand colour stand out; `ROOM` in `config.py` tints it. `'red'` for the negative moment.
- Footage: a little darker and calmer than the original (gamma about .86, contrast 1.08, saturation .95), all clips with the same treatment so they feel like one shoot.
- The brand colour comes from the user or their logo; without either, show `tools/palette.py` and ask. Never keep a colour from another project.
- On a bright brand colour (lime, yellow, gold, sky) lettering is dark, on a deep one white. `Tx` switches white lettering that stands on a brand surface by itself; for a `Label` use `fg=ONB`.

## 5. Layout and safe zone

Canvas 1080x1920.

- Meta advises for Reels ads to keep text and logos out of the top 14%, the bottom 35% and 6% on each side. That leaves **x 65-1015, y 269-1248**. **Everything readable in every scene stays inside**: captions, dashed boxes, logos that carry meaning, lists, certificates, name plates, address bar, button. The client accepted low captions in the first ad and then asked for "the safe zone rule for all videos"; since then it is a fixed rule. Only the corner label and the round badge stay in the top corners, as approved.
- `python3 tools/qa.py --layout` measures every painted word against the zone. No CHECK line may remain.
- The subject of a clip has to live above the caption, between y 0 and about 650. Move it with `dy` in `foot()` (the zoom grows by itself so no edge shows) or crop it higher in `prep/clips.py`. The lower third may show dimmed footage; it does not need to be filled.
- Side margin: the safe zone (65 px) for type and address bar, 76 px for lists.
- Things in a grid have identical boxes and gaps. A line under a list row starts and ends where the row does.
- Two-line titles: both lines set to the same full width (`lockup`), so they form one solid block.
- **Head and face stay free.** Text that touches the head goes behind it, never on it: `Tx` and `cap` do this by themselves once `F.person(d)` has been called. Only hair or a part of one letter may cover a word. `qa.py --layout` reports a word that can no longer be read; then move the text above the hair (`.top(TOP)`), move him down (`ky=90` in `Face`) or make the words smaller. The client's words: "text is over his head", three times in one round.
- Text stands clear of the thing the clip shows: the last line ends above the laptop, at least 40 px. Move the clip down with `dy`, take 5% off the type.
- One graphic never lies on another: the dashed box ends above the dial, the logo beside the word.

## 6. Presenter

- Always the cut-out over his own room, blurred and re-coloured. It is his real room, which looks honest, but it no longer looks like a phone clip in an office.
- Head in the upper middle: `fy` about .47 (face height as a share of the frame), zoom 1.02-1.30, slow push the whole time. Change zoom or side between two presenter shots.
- No outline around him. The thin white line of the first ad draws the eye to every small fault of the edge, and it was removed after three comments on the background removal. Pixel grid (`pix=1`) at most in one or two punchy shots.
- The cut-out must pass on flat brand colour at full size: whole hair, ears, glasses and beard, nothing from the room stuck to the head. `prep/6_cutout.py` makes it, `work/cutout_check.jpg` shows it. Look at the hair in brightened footage: black hair in front of dark books is where it goes wrong.
- On a flat poster: `pface` places him by his measured hair line and head centre, so he stands exactly in the middle and slightly in front of the title. `drop()` gives him a soft contact shadow.
- In a square: `squareface` centres the measured head with 13% headroom. The client noticed a head that was a few centimetres off.
- After his last word he must keep living until the end. Use `TAIL`.

## 7. Footage look

- Real video first, photos second. Photos of a person get the 2.5D treatment (`Photo.draw`) so they breathe.
- Slow push in or out over the whole shot (1.0 to 1.10). Never still.
- Every caption over footage gets a dark band that starts above its first line and fades out below the safe zone (`base(d,A)`), so the subject above stays bright and the footage below stays visible. For a caption at the top use `shade(d,top=.93,th=.6)`.
- What the clip must show is decided by the script, see `references/broll.md`.

## 8. Designed scenes

Two to five per video, as rhythm changes:

- **Brand poster**: flat brand colour, fine halftone growing downwards, logo in ink, product name as a full-width white block, presenter cut out in front, ink band with the second line. Keep it for the closing screen. As a second poster in the middle it came back with "you don't need to add this in every video"; the product name in the middle gets another idea each time (`references/scenes.md`, recipe 8).
- **Light scene**: off-white with a faint moving grid. For the logo grid (hairlines, equal cells) and the square picture with crop guides that run past its edges.
- **Topic list**: footage at a quarter brightness, white capitals in one size, hairlines, the row being spoken filled with the brand colour, the tool's white logo at the right end, margins left and right.
- **Split**: two pictures share the frame, the "wrong" one turns grey, a red tape slaps over the seam.
- **Wall**: ten equal moving tiles with a brand band through the middle carrying the number.
- **Cells**: five or six short names (certificates, partners) in cells of one size on the light stage; a shorter second row is centred under the first.
- **Closing poster**: see `references/scenes.md`.

## 9. Motion

- Things arrive in 0.2-0.4 s with an ease-out; words overshoot a little. Nothing bounces for long, nothing spins, nothing flies in from far away.
- One thing moves at a time on top of the slow push.
- Holds: a caption stays complete for at least 0.3 s, better 0.6 s, before the shot is covered. Bring late words slightly forward (up to about 0.25 s) rather than cutting them off.

## 10. Corner label

Top left: a small line ("ভর্তি হতে ভিজিট করুন") over the site in capitals on a flat brand rectangle. Top right: the round logo badge. It stays in place through every cut, switches to its version for light or brand-coloured scenes (`hud_mode`), and disappears on the closing poster.

## 11. Rejected, do not repeat

- 3D icons and objects of any kind
- rounded cards, pill rows, icon tiles, check-mark lists, fake browser windows, glass
- English in lowercase or in the Bangla font's Latin letters
- small line centred above the big one
- flat or muddy caption gradient
- background colours that do not match the reference ("sky and ground difference")
- text or logo running to the frame edge in a list
- stock that only loosely fits the word
- synthesised beeps and swishes
- a word cut off by the transition
- a weak ending with only a logo
- captions or logos outside the safe zone, in any scene
- wide gaps between the lines of one block, or a small word floating above the tall strokes while there is an empty pocket beside them
- white lettering on a bright brand colour
- the same dashed box on every caption
- dashed boxes with open or uneven corners, or text that sits off-centre in its box
- text, boxes or name plates on his face or hair
- words that touch the laptop, phone or logo they talk about
- an opening shot without him, when he is the one who speaks
- a white outline around the presenter; jagged ears, chipped hair, a piece of the room stuck to his head
- the brand poster in the middle of every video
- a word, name or certificate on screen that he does not say
- lines of invented benefits, numbers or testimonials
