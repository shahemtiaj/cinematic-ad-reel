# Checks, corrections, lessons

Contents: 1 Before every delivery · 2 Running a correction round · 3 What was corrected, version by version · 4 Technical lessons · 5 Honest reporting

## 1. Before every delivery

Automatic: `python3 tools/qa.py file.mp4` checks size, frames, colour tags, black and frozen pictures, loudness, peak, lengths. It lists every text that is not complete at least 0.1 s before its shot is covered, every word, box or name plate that leaves the safe zone in any scene, and line gaps that look too wide. `python3 tools/qa.py --layout` does the word and layout part without a video, in about two minutes: run it before rendering. No line with CHECK may remain. Lines with `look` are hints: judge them by eye (text on a colour bar is measured to its letters and shows a larger gap).

By eye, on `work/qa_ends.jpg` (safe zone drawn in) and a full contact sheet:

- [ ] every word spelled as in the script, all conjuncts correct
- [ ] all English in capitals of the Latin face, nowhere a Latin letter from the Bangla font
- [ ] small line sits in the pocket of the big word, or right on it where there is none, without covering a hook (ি ী ট)
- [ ] the colour is the one the user gave or chose; lettering on it reads, dark on bright colours
- [ ] every picture passes the literal test (`references/broll.md`)
- [ ] no text, box or name plate on his face or hair; what stands behind his head can still be read; no number half behind the edge
- [ ] no text on the laptop or phone it talks about, no dashed box on another graphic
- [ ] equal boxes, equal margins; measure in pixels when in doubt
- [ ] logos, screens and pointers that must be read lie inside the zone too (the check only measures text)
- [ ] dashed boxes closed at all four corners, text centred
- [ ] every name on screen is really said
- [ ] `prep/6_cutout.py` has run; two or three heads looked at in full size: ears, beard and hair whole, no rim, nothing from the room on the head
- [ ] nothing from the rejected list in `references/style.md`
- [ ] no wrong take flashing at a segment border: look at the first and last two frames of each presenter shot
- [ ] presenter alive until the last frame

By number: alignment of a few word times against the waveform, sound length equals picture length.

## 2. Running a correction round

1. Read all comments with their timestamps, including replies and drawings. For Frame.io or similar links open the page, collect every comment as text with its time, and note the frame it points at. Do not answer or resolve comments there unless asked.
2. Write a list: time, words of the client, what will be changed, how it is checked. A comment like "same here" applies to a class: find all places of that class.
3. Change those things. When the client writes that nothing else may change, treat every other pixel as locked.
4. If a comment is general ("remove the AI slop vibe"), go through all scenes with that eye and list what falls under it.
5. Render the next version number, keep the old one.
6. Prove it: `python3 tools/compare.py old.mp4 new.mp4 10.9-12.8 45.5-46.6` must show differences only in the expected ranges; if the sound was not touched it must be identical.
7. Answer comment by comment in one short line each, plus anything that could not be done.

## 3. What was corrected, version by version

**v1, sent back.** Not close enough to the reference: effects were synthesised, pictures were drawn instead of real, background colours differed, the caption gradient was flat, transitions simpler than the reference.
Lesson: study first, then build. Real sounds, real footage, the reference's transitions with their sounds.

**v2, 17 comments.** No 3D icons. English in Bebas Neue, all capitals, everywhere. Small caption line to the right. Real tool logos. List, pills, cards and the browser picture look like a template. Boxes uneven. A word missing because the shot ended. Face not centred in the square. Call to action too weak.
Lesson: decoration reads as template. Take things away until type, footage and colour remain, and measure alignment.

**v3, 4 comments.** Fruit shop does not match Business. Container port does not match Docker. The list needs a margin at the sides. The call to action must follow the safe zone. Nothing else may change.
Lesson: literal pictures, margins, platform rules; and precise, provable small edits.

**v4, approved.**

**Second ad (cyber security, 97.6 s, 50 shots), v1, 14 comments.** The first version already followed everything above, so these are the finer points:

| Comment | Cause | Now |
|---|---|---|
| "The line gap is too much" (twice) | baselines placed by eye, 76 and 91 px of air between capitals | `settle`, 24 px measured on the letters |
| "Follow the safe zone rule for all videos" | only the call to action was inside | everything readable in every scene; measured by `qa.py --layout` |
| "Box corner" (seven times) | one dash pattern running round the box ended anywhere | corner pieces, whole dashes per side |
| "Text alignment inside the box" (twice) | padding from font size | padding from the painted letters, centred on their body |
| "Background removal" (three times) | video matting alone, with a dark object behind the head, plus a white outline that showed every fault | `prep/6_cutout.py`, no outline |
| "You don't need to add this in every video" | the brand poster of the first ad used again in the middle | a new idea for the product name each time |
| "He is not saying CPENT" | name taken from the script | names from the transcript only |

Lesson: a comment on one shot is nearly always about a whole class. "Box corner" at one second means every box; look for all of them, fix the building block, not the scene. And what was approved once is not a template: repeat the quality, not the picture.

**Third ad (year-end offer, 33 s, 19 shots), v1, 8 comments, then one more:**

| Comment | Cause | Now |
|---|---|---|
| "Text is over his head" (twice), later "move it to the back of the head" as a rule for every video | caption hung from the top of the zone, he stood too high under it | text goes behind the head by itself; `ky=90` gives clear air; `qa.py` reports hidden words |
| "Lower the discount text" | word under the chin touched the beard | on the lowest line of the zone, a little smaller, he a little higher |
| "Keep text above the laptop" | words ran into the screen edge as the clip zoomed in | clip 65 px lower, type 5% smaller, checked at the end of the push |
| "One animation overlaying another" | dashed box lay on the dial around his head | text at the very top, he and the dial lower |
| "Keep him in the opening scene, particles look good" | fireworks alone, voice without a face | he stands in front of them from the first frame |
| "Move the text to the box" (drawn on the frame) | small line left above, space free on the right | small line slid onto the bar of the big word (`near`) |
| "Maybe background removal needs upgrade" (arrow at the hair) | black hair before dark books: the models took a piece of the books for hair | the models see lifted shadows, and heads of the same pose are compared (`prep/6_cutout.py`) |
| "Add 2027 here" (box drawn) | | put exactly there, although below the safe zone, and said so |

Lesson: check every caption against the head, the object in the clip and the other graphics at the first, middle and last frame of the shot, because pushes and nods move things together.

Add the next project's corrections here in the same form.

**Social posts for this skill (six square clips), four rounds.** Smaller work, but these comments hold for every ad:

| Comment | Cause | Now |
|---|---|---|
| "Move the text, use this style in every text line" (drawn on three slides) | small word above the tall strokes, an empty pocket beside them | `pocket`: the small word drops in between them |
| "You used the dashed box for everything" | one good idea on every slide | each shot shows its own idea, a device appears once or twice |
| "Why is the character not centred" | centred by the ears; a slightly turned head looks off to one side | centre on the middle between the ears and the bridge of the nose, and check with a line down the middle |
| "This text looks like a beginner made it" | flat black words across the chest | the caption style of the ad, or no words: the effect explains itself |
| "Why only English" | language guessed from the platform | the language of the audience, Bangla first here |
| "This colour is boring" | a safe pair chosen without asking | show options, let the user choose |

## 4. Technical lessons

- **Late words**: if a word is spoken right at the cut, show it up to 0.25 s early, or move the cut a few frames later. Never let the transition eat it.
- **Wrong frame at a cut**: scenes are drawn a few frames past their segment during transitions. Clamp with `min(f,lastf(label))`.
- **Matting**: feed the first frame of each segment four times before recording, otherwise the person fades in. Matte per segment, never across a cut.
- **Edge colour**: half-transparent edge pixels still carry the old room. `clean_edge` rebuilds their colour from the solid person next to them; without it a red shelf glows round his hair.
- **A thing right behind the head** (an award, a lamp, a dark shelf) sticks to every general background-removal model. Painting it over first takes bites out of the beard. A model that knows hair, face and clothes as classes ignores it; the hair-detail model then only sees a narrow band.
- **Black hair before something black**: lift the shadows before asking a model; what looks the same in the graded picture is different in the raw one. And use the clip itself: the shape of the hair stays, the thing behind it does not move along.
- **The painted room behind him** needs a wider hole than the cut-out, or light from his skin leaks into it as a glow beside his ear.
- **Finding the head** in a mask: the neck is where the outline gets narrow and wide again. Shoulders under a jacket or scarf slope too gently to be found by a jump in width.
- **A single letter or word** must get its place from the finished line, not from its own font: the hyphen in E-COMMERCE pushed the C under the O while it was typed.
- **Moving footage up** leaves an empty edge at the bottom; `foot(dy=)` zooms just enough to cover it.
- **Noise reduction** ate consonants on phone speech. EQ and light compression were enough.
- **Zoom blur** needs enough samples or it shows as ghost copies.
- **Screen tracking**: fit lines to edges, not corners; ignore covered parts; when an edge leaves the frame, continue from the measured edge lengths; choose the part of the clip where all edges are visible.
- **Phone HDR** (HLG) looks grey unless it is tone-mapped; `prep/3_base.py` detects it.
- **Scripted edits** to the scene file: use exact replacements that fail loudly when the old text is not found, or changes disappear silently.
- **Colour tags**: tag the output bt709, limited range, or phones show it paler.
- **Parallel parts** joined with `-c:v copy` have key frames at the joins and no visible seam.
- **Fonts**: load Bangla through RAQM; cut Bangla text only at whole clusters (`regex` `\X`).

## 5. Honest reporting

Say what was checked and how. Sound was judged by measurement, not by ear. Name words on screen that are not in the script, footage that is only roughly right, and anything the user should look at himself. One or two sentences are enough.
