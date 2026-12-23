# Scene recipes

Contents: 1 How to pick · 2 Hook · 3 Naming tools · 4 Footage with a headline · 5 Demand line · 6 "Not the same thing" split · 7 Brand name · 8 Product poster · 9 Topics: footage, logo grid, list · 10 Prompt bar · 11 App or chat on a real screen · 12 Loop behind the presenter · 13 Number behind a head · 14 Wall of projects · 15 What you get: square · 16 Objection and answer · 17 From user to builder · 18 Call to action · 19 Closing poster

The code is shortened from `examples/course_ad_scenes.py`, where every scene is complete. Times such as `T` stand for real seconds.

## 1. How to pick

Go through the script line by line and ask what a viewer without sound should see. Choose from left to right and take the first that fits:

1. A real thing exists that shows it: footage (recipe 4), your UI on a real device (11), a photo with depth (13).
2. It is a named tool or brand: real logo (3, 9).
3. It is a list: rows that arrive on their words (9).
4. It is a contrast: split (6) or colour turn (17).
5. It is about the offer itself: poster (8), closing (19).
6. It is a promise or feeling said by the person: presenter with one strong effect (7, 12).

Do not use the same recipe twice in a row, apart from 4.

## 2. Hook (0-2 s)

A bolt of light runs through the frame and turns his real room into the dark film room, while the first words arrive. It works because something changes within half a second and it says "this is edited". Caption over the head, name plate behind his shoulder on the last words.

```python
def s_hook(d,t,f):
    f=min(f,lastf('hook')); F=relight(d,t,f,lerp(1.04,1.20,eo(t/.5,2.5))+.035*ramp(t,.5,2.2),px=lerp(0,-70,eio(ramp(t,1.42,1.75))))
    A=C('hook',lambda:(cap('আগামী দিনের','AI Engineer',ws('hook',0,1),w('hook',2),462,big=250,maxw=900,small=92),Label('হতে চান?',bg=OR,fg=(255,255,255),size=74),ev('label',w('hook',4),1)))
    A[1].draw(d,850,868,t,w('hook',4)); F.person(d,.9*ramp(t,.25,.5)); shade(d,top=.55*io(t,0,.4),th=.36); A[0].draw(d,t)
```

`relight` counts from 0, so it belongs at the very start of the video.

## 3. Naming tools or brands

He says three names; a white plate with the real logo snaps in on each name, left and right in turn, and the camera pans quickly to that side (`px` with `eio`, motion blur while it moves, `ev('whip',t)`). On "not enough" the room turns red with a burn flash. See `s_labels`.

## 4. Footage with a headline

The work horse. Clip with a slow push, dark run-off, caption in the lower third or upper third depending on where the subject is.

```python
def s_team(d,t,f):
    foot(d,'team',f,F_(12.62),t,12.5,13.7,1.10,1.02); shade(d,top=.95,th=.50); shade(d,bot=.5,bh=.25)
    C('tm',lambda:cap(None,'Tech Industry',0,ws('biz',5,6),470,big=330,box=False,mode='word',maxw=960)).draw(d,t)
```

Alternate the caption side and height between neighbours. Alternate `z` in and out. A long word may be brought forward if the shot is short.

## 5. Demand line

"The demand is growing": a thick brand line with an arrow head grows over a city, slowly during the sentence, with a last jump on the word "growing". `polygraph(d,points,q)`. No axes, no invented numbers.

## 6. "Not the same thing" split

First full-frame: a phone with a chat ("using AI"). On the second half of the sentence it shrinks to the top, a developer's screen slides in below ("building AI"). On the word "not" the top turns grey and a red tape slaps over the seam. `half`, `bandshade`, `tape`. See `s_differ`.

## 7. Brand name

Presenter, light streak around him, on the name his silhouette flickers in brand colour for ten frames, then he is back. Caption: small word, the name typed letter by letter, a third line below. `arcline`, `sil`, `ev('arc',..)`, `ev('strobe',..)`. Use the strobe at most twice per video.

## 8. Product poster

Curve transition into a flat brand field. Logo in ink, two-line title at equal width, he rises in front of it and overlaps the lower line a little, then an ink band wipes in with the second name. `poster`, `logo`, `lockup`, `pface`, `drop`, `band`. The starter's `s_poster` is complete.

## 9. Topics

Vary the form while the list goes on, or the middle of the video dies:

- a big first topic over matching footage with the official logo beside the word
- **logo sequence**: three full-screen logos, one per word, background switching dark, off-white, white, hard cuts with a camera click; then the grid with all names (`logo_grid`), title above, a big word below
- **row list** (`topic_list`): for five or six short names said quickly. One size for all rows, margins, active row filled
- two or three terms as separate short shots with footage (testing, security, a real terminal, server racks, a launch)

## 10. Prompt bar

Presenter; in front of him, at chest height, a white prompt bar pops in and types a Bangla prompt with a brand cursor. `ui/bar.png` and `typed`. Presenter dimmed at the bottom so the bar reads.

## 11. App or chat on a real screen

Real footage of a laptop or a phone in hands with a plain bright screen; your own UI is placed on it with `prep/screen.py`, rows or messages appear one after another, fingers stay in front. The UI must show the thing being said (a bot that remembers a name for "conversation memory", a docker build for "Docker"). Far better than a drawn mock-up.

## 12. Loop behind the presenter

For CI/CD, automation, "again and again": an infinity line draws itself behind him and a bright point keeps travelling. `loop`.

## 13. Number behind a head

"26 live classes": photo of a student with headphones, the number large behind the head (drawn in `mid`), name plate on the word, caption below. `PH('live').draw(...,mid=lambda d:(shade(...),number.draw(d,t)))`.

## 14. Wall of projects

Ten equal tiles of moving footage, each with a small number, arrive within 0.4 s; a brand band opens in the middle with "১০টি" and the two words beside it. Tiles from `prep/tiles.py`. Boxes must be exactly equal: the client spotted uneven ones.

## 15. What you get: square

The full shot shrinks into a square on the light stage, thin crop guides run past its edges. Below it the first benefit is typed; the picture in the square is swapped with a shutter for each next benefit. Second lines are selected by a sweep (`sub_sel`). `squareface`, `crop_square`, `paste`, `guides`. See `s_card`.

## 16. Objection and answer

"No Python? No problem": a photo of someone stuck, almost without colour, question at the top; the answer arrives at the bottom on its words. Next shot is warm and hopeful: someone learning at home.

## 17. From user to builder

Red room and a name plate "AI user" that gets struck through; on "builder" a burn flash, the cool room, light streak and strobe, large caption. The strongest emotional turn; put it right before the call to action.

## 18. Call to action

Presenter from closer, caption "আজই / ভর্তি হন" on its words, a sharp white address bar types the site at y 1172. Everything inside the safe zone. `urlbar(d,t,t0,1172,.48,150)`.

## 19. Closing poster (3-4 s)

Rises from below over the last sentence:

1. brand poster, logo at y 306, product name as two big lines on the spoken words
2. the title closes up into one line at the top while an ink band rises to y 884-1264
3. in the band: the action in large Bangla, one line of facts from the script, the address bar typing itself
4. a cursor flies in and clicks, the bar turns brand colour, a success sound
5. he stands behind the band and keeps moving until the last frame

All of 1-4 lies between y 269 and 1248. `s_end` in the example, a simpler one in the starter. Only facts from the script; no invented discounts, dates or student numbers.
