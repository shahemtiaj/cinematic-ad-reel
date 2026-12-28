# Engine reference

Contents: How a frame is made · Files · Time helpers · Text · Presenter · Footage and photos · Ready-made pieces · Transitions · Corner label · Sprites and raw drawing · Pitfalls

## How a frame is made

`timeline.frame(f)` finds the current scene in `CUTS`, calls it, adds the transition and the corner label. A scene is a plain function:

```python
def s_name(d,t,f):        # d: 1080x1920 BGR uint8 buffer to paint into; t: seconds; f: frame
    foot(d,'office',f,F_(12.6),t,12.6,13.7,1.0,1.10)          # 1 picture
    A=C('k',lambda:settle([cap('small','Big Word',t1,t2,0,big=400,box=False,maxw=930)],BOT))   # 2 text, built once, standing on the safe zone
    base(d,A); A[0].draw(d,t)                                 # 3 dark band that follows the text, then the text
```

Scenes are pure functions of time, so any frame can be drawn alone and in any order. Everything expensive or random is built once through `C(key, lambda: ...)`; keys must be unique in the whole file.

## Files

`config.py` project settings · `segments.py` edit list and spoken text · `tl.py` timeline from it · `engine.py` compositor · `kit.py` building blocks · `scenes.py` your scenes, `CUTS`, `END`, `hud_mode` · `timeline.py` joins scenes · `preview.py`, `render.py`, `sound.py` · `prep/` · `tools/` · `fast.c` pixel loops (rebuild with `gcc -O3 -march=native -ffast-math -shared -fPIC -o fast.so fast.c -lm`)

## Time helpers

| Call | Meaning |
|---|---|
| `w('hook',2)` | moment to show word 2 (counting from 0) of segment `hook`: its spoken start minus 0.04 s |
| `ws('hook',0,1)` | list of such moments |
| `seg('hook')`, `lastf('hook')` | first and last frame of a segment. Do `f=min(f,lastf('hook'))` in presenter scenes that run into a transition, otherwise the first frame of the next take flashes |
| `F_(12.6)` | seconds to frame |
| `ramp(t,a,b)` | 0 to 1 between a and b, linear. `eo` ease out, `eio` ease in and out, `back` overshoot, `lerp(a,b,q)` |
| `ev(kind,t,gain)` | sound cue, see `references/transitions-sound.md` |

## Text

`cap(small,big,t_small,t_big,y, big=168, side='r'|'l'|'c', mode='char'|'word', maxw=880, small=None, c=None, tc=0, light=False, box=None, stag=.05, tout=None, cx=540)` builds the caption block. `y` is the baseline of the big line; give 0 and let the placing calls below set it. `big` is its largest size, `small` the size of the small line (56-130), `c`/`tc` a third line below, `tout` the moment it leaves. The small lines are placed by their painted letters, 16 px from the big one (12 px from a dashed box). `t_*` is a number or a list with one time per word.

`tx(text,'S'|'T',size,x,y,'l'|'c'|'r',style,'word'|'char',times, stag=.05, maxw=None, tout=None)` is a single line. `cap` and `tx` also register pops; `Cap` and `Tx` are the silent versions. A time of -9 means "already there".

**Placing.** Never guess a baseline for more than one line:

| Call | What |
|---|---|
| `TOP`, `BOT` | first and last height for anything readable (286 and 1236 with the default zone) |
| `cap(...).top(TOP)` | a caption that hangs from the top of the zone, over the presenter |
| `settle([a,b,...],BOT,gap=24)` | stacks lines upwards from the bottom edge, exactly 24 px of air between the painted letters. Returns the list |
| `settle_top([a,b,...],TOP,gap=24)` | the same downwards |
| `snug([a,b,...],BOT)`, `snug([...],top=TOP)` | the tightest stack: distances from letter to letter, small caption lines included. First choice for captions without a dashed box |
| `pocket(big,small,smin=None,zone=None)` | drops a small line into the space between the tall strokes of a big one and returns it; `cap` calls it by itself (`tuck=False` to stop it) |
| `pockets(big,[(text,times,(from,to)),...])` | several small words, each in its own pocket; `(0,.46)` = left part of the big line. Returns the list; draw it together with the big line |
| `near(fixed,moving,gap,below)` | moves one block to another until the nearest letters are `gap` apart |
| `x.ink()` | top and bottom of what is painted, dashed box included. `x.shift(dy)` moves a line or a block |
| `base(d,A,op=.92,rise=380,end=.42)` | dark band behind the block `A` over footage. Smaller `rise` keeps more of the picture above clear |
| `veil(d,top,a,end,rise,hold)` | the same band by hand |

Build and place inside one `C(...)`, because `shift` moves the object: `A=C('fin',lambda:settle([cap(...),tx(...)],BOT))`.

Styles: `od` gradient on dark · `ol` gradient on light · `fo` flat brand · `fs` white with a light shadow (posters) · `w` white with glow · `wp` white with shadow · `wh` plain white (`wh`, `fs`, `w`, `wp` turn dark by themselves on a bright brand surface) · `ink` near-black · `gd` silver.

`fit(text,'S',width,maxsize)`, `tw(text,'S',size)` measure. `Label(text,bg=,fg=,logo=path,size=92)` is the flat name plate; draw with `.draw(d,cx,cy,t,t0)`. Register its sound with `ev('label',t0,1)`.

**Text and the presenter's head.** After `F.person(d)` every `Tx` and `cap` that touches his head is painted behind it, dashed box and glow included; light and shade on his face stay. In front of his body it stays in front. Nothing has to be called for this. `x.draw(d,t,front=True)` turns it off for words on a panel that covers him on purpose. A big number that should stand behind his whole body is drawn before `F.person(d)`. `F.headmask()` gives the head (hair to collar) and its box. `qa.py --layout` prints CHECK when more than 45% of a word, 60% of a typed letter or 30% of a line is hidden. `Label` and pictures are not moved behind by themselves: keep them off his head.

`x.bb` is the box of the ink (x0,y0,x1,y1), useful to align things to the text.

## Presenter

```python
F=Face(d,f,z,fy,look,px=0,ky=0,pix=0,dim=1.)    # paints the re-lit room into d and prepares the cut-out
...draw what belongs behind him...
F.person(d)                                    # then him, without an outline
```

`z` zoom (1.0-1.3), `fy` height of the face in the frame (.45-.52), `look` cool, red, warm, night, raw, `px`/`ky` shift in pixels, `pix` pixel grid 0-1. `F.cx,F.cy` face position on screen. `F.solid(d,rgb)` paints the silhouette.

`face(d,t,label,z0,z1,fy=.47,behind=None)` is the everyday presenter shot: slow push, him, shade for a caption at the top; `behind=lambda F: ...` paints between room and person.

The cut-out: `F.fine` is True when `prep/6_cutout.py` has done this frame. Otherwise the rough mask is used, good enough for placing things, not for delivery.

`pface(d,f,z,top,label,dy=0,skip=44,cx=540)` hair line at y=`top`, head centred, for posters and for every shot where text must clear the head (`skip=0` for a short piece, `cx` to put him on one side): paint it on a scratch buffer, then `drop(d,F); F.person(d)`. `squareface(d,f,label,size,cx,cy,q)` full frame to square. `relight(d,t,f,z,px=)` opening bolt. `sil(F,d,t,t0)` strobe. `arcline(d,540,1020,ramp(t,a,a+.8))` light streak, before `person`. `loop(d,t,t0,540,965,496,300)` infinity line behind him.

## Footage and photos

`foot(d,name,f,first_frame,t,a,b,z0,z1,off=4,dx=0,dy=0)` plays `clips/name.mp4` with a push from second a to b. `dx`, `dy` move the subject, for example `dy=-120` to lift it clear of a caption; the zoom grows by itself so the clip's edge never shows. `off` skips frames at the start and leaves room for a transition that begins earlier. `CL(name).get(i)` gives a raw frame.

`PH(name).draw(d,q,z0,z1,par=.045,dx=(0,0),dy=(0,0),mid=None)` a photo with parallax; `mid=lambda d: ...` paints between background and person (a number behind the head).

`shade(d,top=0,bot=0,th=.55,bh=.5)` run-off from the top or bottom: strength 0-1, height as a share of the frame. For a caption over footage use `base` instead.

## Ready-made pieces

| Call | What |
|---|---|
| `poster(d)` | flat brand colour with halftone |
| `logo(d,y,q,width)` | brand logo in ink on the poster, q 0-1 |
| `a,b=lockup(key,y,'LINE 1','LINE 2',t1,t2,wd=984)` | two lines of equal width; draw both |
| `band(d,y0,y1,ramp(..))` | ink band wiping in |
| `topic_list(d,t,key,[(text,logo or None,time),...])` | list with active row; fills the safe zone, rows and type size follow from the number of rows |
| `cells(d,t,key,[[(name,time),...],[...]],y0,y1,t0)` | short names in cells of one size on `stage`; a shorter row is centred; the spoken one fills with brand colour |
| `buildup(key,[(text,times,style,size,maxw),...],(text,times))` | product name that grows line by line over changing footage, last line on a brand bar; returns `draw(d,t)` |
| `logo_grid(d,t,key,[(name,logo),...],t0)` | equal cells with hairlines, on `stage(d,t)` |
| `stage(d,t)` | light background with grid |
| `polygraph(d,points,q)` | growing line with arrow head |
| `half(d,img,y0,y1,z,cy)` + `bandshade(d,y0,y1,bot,top)` | split screen parts |
| `tape(Tx(...))` | red tape sprite |
| `sub_sel(d,t,key,text,t0,cx,y,wd,size)` | second line that gets selected by a sweep |
| `guides(d,cx,cy,size,q)` · `crop_square(img,(cx,cy,w),size,z)` · `paste(d,img,cx,cy)` | the square picture scene |
| `typed(d,t,key,text,t0,dur,x,y,size)` | typing with cursor |
| `urlbar(d,t,t0,y,dur,h,clk=)` · `cursor(d,t,t0,clk,(x,y))` | address bar and click |
| `lgo(name,height)` · `lgo_fit(name,box)` · `pop(sprite,d,x,y,t,t0)` | logos |

## Transitions

Third entry of a `CUTS` row, played into that scene: `None`, `('leak',seed)`, `('circle',cx,cy)`, `('curve',)`, `('up',)`, `('push',)`, `('zoom',)`, `('burn',)`, `('blur',)`, `('orb',cx,cy)`. Both scenes are drawn during circle, curve, up and push, so the old scene must still look right up to 0.5 s after its end and the new clip needs `off` frames in hand.

Inside a scene, `burn(d,frames since the moment)` gives the same flash for a look change; add `ev('flash',t)`.

## Corner label

`hud_mode(fn,t)` in `scenes.py` returns 0 (dark), 1 (light), 2 (poster) or None (hidden).

## Sprites and raw drawing

`load(path,w=,h=)` a PNG as `Sprite`; `.draw(d,cx,cy,scale,rotation,opacity)`. Direct OpenCV drawing on `d` is fine; colours are then BGR (`BR` brand, `INKB` ink; as RGB: `OR` brand, `ONB` lettering that reads on it, `LIT` its shade for light scenes). `L.fillm(d,mask,W*H,B,G,R,256)` fills through a mask, `L.matte(d,front,mask,W*H)` composites, `L.screen(d,layer,W*H*3)` adds light. Arrays passed to `L` must be contiguous uint8.

## Pitfalls

- A `C` key used twice silently returns the first object. Prefix keys with the scene.
- `d` must be painted completely at the start of each scene; it arrives with random memory.
- Text built with times from `w()` moves when `segments.py` changes; hard-coded seconds do not. Prefer `w()`.
- `Tx` text must contain at least one visible glyph. A single ` · ` is a word and needs its own time.
- `.top()`, `.shift()` and `settle()` change the object. Call them once, inside the `C(...)` that builds it, never in the drawing part of a scene.
- `('circle',cx,cy)`: a white dot bounces at that point for 0.4 s before the cut. Put it where no caption is, for example (540,1540).
- Pillow needs RAQM, otherwise conjuncts break (`features.check('raqm')`).
