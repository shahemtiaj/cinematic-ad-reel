"""python3 preview.py out.jpg 1.2 3.4 5.6 ...     contact sheet of single frames (seconds)
   python3 preview.py out.jpg 5.8-6.4              every frame between two times (transitions, word timing)
   add --safe to draw the ad safe zone"""
import sys,cv2,numpy as np,time
from timeline import *
a=sys.argv[2:]; safe='--safe' in a; a=[x for x in a if x!='--safe']; fr=[]
for x in a: fr+=list(range(F_(float(x.split('-')[0])),F_(float(x.split('-')[1]))+1)) if '-' in x[1:] else [F_(float(x))]
s=270 if len(fr)>14 else 360 if len(fr)>5 else 480; im=[]; t0=time.time()
for f in fr:
    d=frame(min(f,NF-1))
    if safe: x0,y0,x1,y1=cfg.SAFE; cv2.rectangle(d,(x0,y0),(x1,y1),(0,255,0),4)
    q=cv2.resize(d,(s,s*16//9),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{f/FPS:.2f}',(8,s*16//9-10),0,.7,(0,255,255),2); im.append(q)
c=min(len(im),7)
while len(im)%c: im.append(im[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(im[i:i+c]) for i in range(0,len(im),c)]),[1,90]); print(round((time.time()-t0)/len(fr),2),'s per frame')
