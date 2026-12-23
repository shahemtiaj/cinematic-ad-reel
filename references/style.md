# Style guide

Contents: 1 Feel · 2 Type · 3 The caption · 4 Colour · 5 Layout and safe zone · 6 Presenter · 7 Footage look · 8 Designed scenes · 9 Motion · 10 Corner label · 11 Rejected, do not repeat

## 1. Feel

Dark, cinematic, fast, confident. Real people and real places with very large type on top. One brand colour does all the shouting. It should look like an editor cut it, not like a template filled itself in.

Look at `examples/style-sheet.jpg` before reading on.

Test for the "AI slop vibe": cover the footage and look only at what was drawn. If there are cards, pills, icons in tiles, soft shadows, glass, gradients in the background or a fake browser window, it fails. If there is only type, a line, a flat colour field and a real logo, it passes.

## 2. Type

| Role | Face | Notes |
|---|---|---|
| Big Bangla | `'S'`: Shadhinata, or the client's own heavy face | headline words, 180-460 px |
| Small Bangla | `'T'`: Alinur Tatsama, or the client's own clean face | tucked line, 84-130 px; corner line 28 px |
| All English, in every size | Bebas Neue, capitals, slight tracking | done automatically by `Mix`: every Latin run inside any text switches face and case |

- English words stay in Latin letters: PYTHON, AI ENGINEER, PORTFOLIO. Bangla words stay Bangla. Numbers follow the client's text: ২৬টি, ১০টি.
- UN Bangla Bold is bundled (`assets/fonts/`). Two free Lipighor faces are supported by name once the user has put his own copies into `assets/fonts/lipighor/` (see the README there). Choose by name in `new_project.sh`:

  | Name | Character | Use |
  |---|---|---|
  | `shadhinata` | heavy, a little playful, wide | headlines; the original look |
  | `tatsama` | same family feeling, lighter | small lines; the original look |
  | `unbangla` | bold, clean, neutral, somewhat narrower and lower | headlines and small lines for sober brands, long words, or whenever nothing else is chosen |

  A font the client supplies always wins. If the user names a font for a job, use it. Do not mix UN Bangla with the other two in one video.
- Shadhinata and Alinur Tatsama belong to Lipighor: fine in finished videos, but the files must not be handed on, so they are not part of this skill. UN Bangla and Bebas Neue are under the Open Font License.
- English capitals are sized so their top meets the মাত্রা. The engine measures the Bangla face for this, so it works for any font; look at one mixed line anyway.
- Never stretch, outline or slant the type. Never use more than these three faces.
- Let words be as large as the width allows: `maxw` 900-960 with a generous `size`; `Tx` shrinks to fit.

## 3. The caption

A block of two lines, sometimes three, made with `cap(small, big, times_small, times_big, y, ...)`.

- **Big line**: the one or two words to remember. On dark pictures the gradient `od`: pale peach at the top, bright orange in the middle, pure brand orange at the bottom, a slight diagonal shimmer, a thin lit top edge, a soft glow, a tight dark shadow. Flat orange text and a two-colour rainbow gradient were both rejected.
- **Small line**: white, `side='r'` puts its right end over the right end of the big line, close enough to nearly touch it but never on top of a letter (tall hooks such as ি need `gap=.88`). `side='l'` for the left end when the picture needs the right side free. The client's words: a small line in the middle looks lost, move it to the right.
- **Third line** (`c=`): small, below the big one at the right.
- On light scenes: big line `light=True` (plain orange tones, no glow), small line ink.
- **Dashed box** around the big line (`box=True`, default on dark): only in presenter shots, like a selection in an editor. Off (`box=False`) over footage.
- Words arrive exactly when spoken. `mode='char'` types letters of one strong word with a small pop, `mode='word'` lets each word rise and sharpen. Vary them.
- Put it where the picture is calm: over the presenter's head (baseline of the big line around y 450-560), or in the lower third over footage (y 1560-1660). Always over a `shade()`.

The spoken sentence is not transcribed in full. The caption is a headline for the shot.

## 4. Colour

- One brand colour, ink (near-black 22,21,24), white, and an off-white for light scenes. Red only for "wrong, the old way": the turn from user to builder, the tape across "not the same thing".
- Presenter shots: cool blue-grey room (`'cool'`), so skin and orange stand out. `'red'` for the negative moment.
- Footage: a little darker and calmer than the original (gamma about .86, contrast 1.08, saturation .95), all clips with the same treatment so they feel like one shoot.
- Ask for or read the brand colour; never invent one.

## 5. Layout and safe zone

Canvas 1080x1920.

- Meta advises for Reels ads to keep text and logos out of the top 14%, the bottom 35% and 6% on each side. That leaves **x 65-1015, y 269-1248**. The call to action, the site and the price belong inside. Captions during the video may sit lower (they did, around y 1600, and the client accepted it), but nothing a viewer must act on.
- Side margin for full-width type 45-60 px, for lists 76 px, for the address bar the safe zone.
- Things in a grid have identical boxes and gaps. A line under a list row starts and ends where the row does.
- Two-line titles: both lines set to the same full width (`lockup`), so they form one solid block.
- Leave the face free. The number or word that should be "behind" the person is drawn before the cut-out.

## 6. Presenter

- Always the cut-out over his own room, blurred and re-coloured. It is his real room, which looks honest, but it no longer looks like a phone clip in an office.
- Head in the upper middle: `fy` about .47 (face height as a share of the frame), zoom 1.02-1.30, slow push the whole time. Change zoom or side between two presenter shots.
- A thin white outline (`F.person(d,.9)`) in the punchy shots, none in the calm ones. Pixel grid (`pix=1`) only with the outline look.
- On a flat poster: `pface` places him by his measured hair line and head centre, so he stands exactly in the middle and slightly in front of the title. `drop()` gives him a soft contact shadow.
- In a square: `squareface` centres the measured head with 13% headroom. The client noticed a head that was a few centimetres off.
- After his last word he must keep living until the end. Use `TAIL`.

## 7. Footage look

- Real video first, photos second. Photos of a person get the 2.5D treatment (`Photo.draw`) so they breathe.
- Slow push in or out over the whole shot (1.0 to 1.10). Never still.
- Every caption over footage gets a dark run-off from its side (`shade(d,bot=.96,bh=.52)`), strong at the edge and gone by the middle, so the subject stays bright.
- What the clip must show is decided by the script, see `references/broll.md`.

## 8. Designed scenes

Two to five per video, as rhythm changes:

- **Brand poster**: flat brand colour, fine halftone growing downwards, logo in ink, product name as a full-width white block, presenter cut out in front, ink band with the second line.
- **Light scene**: off-white with a faint moving grid. For the logo grid (hairlines, equal cells) and the square picture with crop guides that run past its edges.
- **Topic list**: footage at a quarter brightness, white capitals in one size, hairlines, the row being spoken filled with the brand colour, the tool's white logo at the right end, margins left and right.
- **Split**: two pictures share the frame, the "wrong" one turns grey, a red tape slaps over the seam.
- **Wall**: ten equal moving tiles with a brand band through the middle carrying the number.
- **Closing poster**: see `references/scenes.md`.

## 9. Motion

- Things arrive in 0.2-0.4 s with an ease-out; words overshoot a little. Nothing bounces for long, nothing spins, nothing flies in from far away.
- One thing moves at a time on top of the slow push.
- Holds: a caption stays complete for at least 0.3 s, better 0.6 s, before the shot is covered. Bring late words slightly forward (up to about 0.25 s) rather than cutting them off.

## 10. Corner label

Top left: a small line ("ভর্তি হতে ভিজিট করুন") over the site in capitals on a flat brand rectangle. Top right: the round logo badge. It stays in place through every cut, switches to its version for light or orange scenes (`hud_mode`), and disappears on the closing poster.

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
- lines of invented benefits, numbers or testimonials
