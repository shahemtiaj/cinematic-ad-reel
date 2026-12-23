# Checks, corrections, lessons

Contents: 1 Before every delivery · 2 Running a correction round · 3 What was corrected, version by version · 4 Technical lessons · 5 Honest reporting

## 1. Before every delivery

Automatic: `python3 tools/qa.py file.mp4` checks size, frames, colour tags, black and frozen pictures, loudness, peak, lengths, and lists every text that is not complete at least 0.1 s before its shot is covered.

By eye, on `work/qa_ends.jpg`, `work/qa_safe.jpg` and a full contact sheet:

- [ ] every word spelled as in the script, all conjuncts correct
- [ ] all English in Bebas Neue capitals, nowhere a Latin letter from the Bangla font
- [ ] small line sits right on the big line in every caption, without covering a hook (ি ী ট)
- [ ] every picture passes the literal test (`references/broll.md`)
- [ ] no caption over a face, no number half behind the edge
- [ ] equal boxes, equal margins; measure in pixels when in doubt
- [ ] cut-out clean around hair and hands, no green or grey rim, no hole
- [ ] nothing from the rejected list in `references/style.md`
- [ ] call to action inside the safe zone in the last three seconds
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

Add the next project's corrections here in the same form.

## 4. Technical lessons

- **Late words**: if a word is spoken right at the cut, show it up to 0.25 s early, or move the cut a few frames later. Never let the transition eat it.
- **Wrong frame at a cut**: scenes are drawn a few frames past their segment during transitions. Clamp with `min(f,lastf(label))`.
- **Matting**: feed the first frame of each segment four times before recording, otherwise the person fades in. Matte per segment, never across a cut.
- **Edge colour**: the cut-out's rim is desaturated towards the cool room (`Face` does it), otherwise the old room glows around him.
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
