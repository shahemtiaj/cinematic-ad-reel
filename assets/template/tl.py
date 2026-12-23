"""Turns segments.py into the timeline. TL: dicts with clip, a (in point, seconds), n (frames), label, f0 (first frame on the timeline).   python3 tl.py prints it."""
from segments import SEG
import config as cfg
def build():
    t=0;out=[]
    for n,a,b,l in SEG: f=round((b-a)*cfg.FPS); out.append(dict(clip=n,a=a,n=f,label=l,f0=t)); t+=f
    return out,t
TL,NF=build()
assert len({x['label'] for x in TL})==len(TL),'segment labels must be unique'
if __name__=='__main__':
    for s in TL: print(f"{s['f0']/cfg.FPS:7.2f} {s['n']/cfg.FPS:5.2f}s  {s['clip']} {s['a']:.2f}  {s['label']}")
    print('total',NF,'frames',round(NF/cfg.FPS,2),'s')
