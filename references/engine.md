# Engine reference

Contents: How a frame is made · Files · Time helpers · Text · Presenter · Footage and photos · Ready-made pieces · Transitions · Corner label · Sprites and raw drawing · Pitfalls

## How a frame is made

`timeline.frame(f)` finds the current scene in `CUTS`, calls it, adds the transition and the corner label. A scene is a plain function:

```python
def s_name(d,t,f):        # d: 1080x1920 BGR uint8 buffer to paint into; t: seconds; f: frame
    foot(d,'office',f,F_(12.6),t,12.6,13.7,1.0,1.10)          # 1 picture
    shade(d,bot=.96,bh=.52)                                   # 2 dark run-off for the text
    C('k',lambda:cap('small','Big Word',t1,t2,1600)).draw(d,t)  # 3 text, built once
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

`cap(small,big,t_small,t_big,y, big=168, side='r'|'l'|'c', mode='char'|'word', maxw=880, small=None, c=None, tc=0, light=False, box=None, stag=.05, gap=.70, tout=None, cx=540)` builds the caption block. `y` is the baseline of the big line, `big` its largest size, `small` the size of the small line (56-130), `c`/`tc` a third line below, `tout` the moment it leaves. For Latin capitals the small line sits closer; tune with `gap` when they collide. When the big word has a tall hook under the small line (ি ী ট ঠ, as in ইঞ্জিনিয়ারিং), use `gap=.88`; the default .70 is for words with a flat top. `t_*` is a number or a list with one time per word.

`tx(text,'S'|'T',size,x,y,'l'|'c'|'r',style,'word'|'char',times, stag=.05, maxw=None, tout=None)` is a single line. `cap` and `tx` also register pops; `Cap` and `Tx` are the silent versions. A time of -9 means "already there".

Styles: `od` gradient on dark · `ol` gradient on light · `fo` flat brand · `fs` white with a light shadow (posters) · `w` white with glow · `wp` white with shadow · `wh` plain white · `ink` near-black · `gd` silver.

`fit(text,'S',width,maxsize)`, `tw(text,'S',size)` measure. `Label(text,bg=,fg=,logo=path,size=92)` is the flat name plate; draw with `.draw(d,cx,cy,t,t0)`. Register its sound with `ev('label',t0,1)`.

`x.bb` is the box of the ink (x0,y0,x1,y1), useful to align things to the text.

## Presenter

```python
F=Face(d,f,z,fy,look,px=0,ky=0,pix=0,dim=1.)    # paints the re-lit room into d and prepares the cut-out
...draw what belongs behind him...
F.person(d,outline=0)                          # then him
```

`z` zoom (1.0-1.3), `fy` height of the face in the frame (.45-.52), `look` cool, red, warm, night, raw, `px`/`ky` shift in pixels, `pix` pixel grid 0-1. `F.cx,F.cy` face position on screen. `F.solid(d,rgb)` paints the silhouette.

`pface(d,f,z,top,label,dy=0)` hair line at y=`top`, head centred, for posters: paint it on a scratch buffer, then `drop(d,F); F.person(d)`. `squareface(d,f,label,size,cx,cy,q)` full frame to square. `relight(d,t,f,z,px=)` opening bolt. `sil(F,d,t,t0)` strobe. `arcline(d,540,1020,ramp(t,a,a+.8))` light streak, before `person`. `loop(d,t,t0,540,965,496,300)` infinity line behind him.

## Footage and photos

`foot(d,name,f,first_frame,t,a,b,z0,z1,off=4,dx=0,dy=0)` plays `clips/name.mp4` with a push from second a to b. `off` skips frames at the start and leaves room for a transition that begins earlier. `CL(name).get(i)` gives a raw frame.

`PH(name).draw(d,q,z0,z1,par=.045,dx=(0,0),dy=(0,0),mid=None)` a photo with parallax; `mid=lambda d: ...` paints between background and person (a number behind the head).

`shade(d,top=0,bot=0,th=.55,bh=.5)` run-off from the top or bottom: strength 0-1, height as a share of the frame.

## Ready-made pieces

| Call | What |
|---|---|
| `poster(d)` | flat brand colour with halftone |
| `logo(d,y,q,width)` | brand logo in ink on the poster, q 0-1 |
| `a,b=lockup(key,y,'LINE 1','LINE 2',t1,t2,wd=984)` | two lines of equal width; draw both |
| `band(d,y0,y1,ramp(..))` | ink band wiping in |
| `topic_list(d,t,key,[(text,logo or None,time),...])` | list with active row, up to 6 rows of 236 px |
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

`load(path,w=,h=)` a PNG as `Sprite`; `.draw(d,cx,cy,scale,rotation,opacity)`. Direct OpenCV drawing on `d` is fine; colours are then BGR (`BR` brand, `INKB` ink). `L.fillm(d,mask,W*H,B,G,R,256)` fills through a mask, `L.matte(d,front,mask,W*H)` composites, `L.screen(d,layer,W*H*3)` adds light. Arrays passed to `L` must be contiguous uint8.

## Pitfalls

- A `C` key used twice silently returns the first object. Prefix keys with the scene.
- `d` must be painted completely at the start of each scene; it arrives with random memory.
- Text built with times from `w()` moves when `segments.py` changes; hard-coded seconds do not. Prefer `w()`.
- `Tx` text must contain at least one visible glyph. A single ` · ` is a word and needs its own time.
- Pillow needs RAQM, otherwise conjuncts break (`features.check('raqm')`).
