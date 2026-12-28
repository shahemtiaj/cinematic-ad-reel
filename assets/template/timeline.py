"""Joins the scenes: transitions, fixed corner label, one function frame(f) -> 1080x1920 BGR."""
from scenes import *
import scenes as S,engine
CUTS=S.CUTS; END=S.END or cfg.END or TL[-1]['f0']/FPS+TL[-1]['n']/FPS; NF=int(END*FPS)
assert all(CUTS[i][0]<CUTS[i+1][0] for i in range(len(CUTS)-1)),'CUTS must be in time order'
HUD=None
def scene(i,t,f): engine.ON=None; d=np.empty((H,W,3),np.uint8); CUTS[i][1](d,t,f); return d
def mode(i,t): return S.hud_mode(CUTS[i][1],t)
def draw_hud(d,m):
    if m is not None: HUD.draw(d,m)
def frame(f):
    global HUD
    if HUD is None: HUD=Hud()
    t=f/FPS; i=max(k for k,c in enumerate(CUTS) if c[0]<=f); c=CUTS[i]; k=f-c[0]; tr=c[2]; li=mode(i,t)
    if tr and tr[0]=='curve' and k<15: d=scene(i-1,t,f); curve(d,scene(i,t,f),k); li=li if k>4 else mode(i-1,t)
    elif tr and tr[0]=='up' and k<15:                                     # the new sheet rises over the old scene and its label
        d=scene(i-1,t,f); draw_hud(d,mode(i-1,t)); n=scene(i,t,f); draw_hud(n,li); curve(d,n,k,up=True); li=None
    elif tr and tr[0]=='circle' and k<7: d=scene(i-1,t,f); circle(d,scene(i,t,f),k,*tr[1:]); li=li if k>5 else mode(i-1,t)
    elif tr and tr[0]=='push' and k<10: d=scene(i-1,t,f); push(d,scene(i,t,f),k); li=li if k>4 else mode(i-1,t)
    else: d=scene(i,t,f)
    n=CUTS[i+1] if i+1<len(CUTS) else None; kn=f-n[0] if n else -99; tn=n[2] if n else None
    if tn and tn[0]=='circle' and kn>=-12: circle(d,scene(i+1,t,f) if kn>=-5 else None,kn,*tn[1:])
    if tr and tr[0]=='blur': blurpop(d,k)
    if tr and tr[0]=='zoom': zoomcut(d,k)
    if tn and tn[0]=='zoom' and kn>=-4: zoomcut(d,kn)
    if tr and tr[0]=='burn': burn(d,k)
    draw_hud(d,li)
    if tr and tr[0]=='orb': orb(d,k,*tr[1:])
    if tn and tn[0]=='orb' and kn>=-8: orb(d,kn,*tn[1:])
    if tr and tr[0]=='leak': leak2(d,k,tr[1])
    if tn and tn[0]=='leak' and kn>=-6: leak2(d,kn,tn[1])
    return d
