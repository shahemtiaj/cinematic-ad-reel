"""Ten small moving pictures for a wall of equal tiles ("10 projects").   python3 prep/tiles.py   -> clips/tiles.npy (10,48,384,540,3)
TILES: (clip name, first frame, crop centre x, y, zoom). Every tile must show a different, recognisable thing."""
import cv2,numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
TILES=[
 #('office',10,.5,.55,1.0),
]
assert TILES,'fill TILES'
o=np.lib.format.open_memmap(cfg.CLIPS+'/tiles.npy','w+',np.uint8,(len(TILES),48,384,540,3))
for k,(n,s,fx,fy,z) in enumerate(TILES):
    v=cv2.VideoCapture(f'{cfg.CLIPS}/{n}.mp4'); v.set(1,s); f=None
    for i in range(48):
        ok,g=v.read(); f=g if ok else f; h,w=f.shape[:2]; cw=w/z; ch=cw*384/540; x=min(max(0,fx*w-cw/2),w-cw); y=min(max(0,fy*h-ch/2),h-ch); o[k,i]=cv2.resize(f[int(y):int(y+ch),int(x):int(x+cw)],(540,384),interpolation=cv2.INTER_AREA)
o.flush(); I=[o[i,20] for i in range(len(TILES))]; I+=[I[0]*0]*(-len(I)%5); cv2.imwrite(cfg.WORK+'/tiles.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)])[::2,::2]); print('work/tiles.jpg')
