"""Study a reference video.
python3 tools/refs.py cuts ref.mp4                  list of hard cuts and flashes with times
python3 tools/refs.py sheet ref.mp4 out.jpg 2       contact sheet, 2 frames per second
python3 tools/refs.py zoom ref.mp4 out.jpg 4.1 4.9  every frame between two times (transitions, word timing)
python3 tools/refs.py levels ref.mp4                loudness, and how busy the sound is around each cut"""
import sys,cv2,numpy as np,subprocess
def read(p,w=270):
    v=cv2.VideoCapture(p); fps=v.get(5); o=[]
    while 1:
        ok,f=v.read()
        if not ok: return o,fps
        o.append(cv2.resize(f,(w,round(f.shape[0]*w/f.shape[1])),interpolation=cv2.INTER_AREA))
def save(o,T,out,c=8):
    o=[cv2.putText(f.copy(),f'{t:.2f}',(6,f.shape[0]-8),0,.6,(0,255,255),2) for f,t in zip(o,T)]; c=min(c,len(o)); o+=[o[0]*0]*(-len(o)%c); cv2.imwrite(out,np.vstack([np.hstack(o[i:i+c]) for i in range(0,len(o),c)]),[1,88])
m,p=sys.argv[1:3]
if m=='levels':
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; print('\n'.join(r.split('Summary:')[-1].strip().split('\n')))
else:
    F,fps=read(p,120 if m=='cuts' else 270)
    if m=='cuts':
        G=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32) for f in F]; D=np.array([0]+[np.abs(a-b).mean() for a,b in zip(G,G[1:])]); Y=np.array([g.mean() for g in G]); md=np.median(D)
        for i in range(2,len(D)-1):
            if D[i]>max(14,6*md) and D[i]>=D[i-1] and D[i]>=D[i+1]: print(f'{i/fps:7.2f}s  change {D[i]:.0f}  brightness {Y[i-1]:.0f} -> {Y[i]:.0f}'+('  flash' if Y[i]-Y[i-1]>45 else ''))
        print(len(F),'frames',round(fps,2),'fps',round(len(F)/fps,2),'s')
    elif m=='sheet': st=max(1,round(fps/float(sys.argv[4] if len(sys.argv)>4 else 2))); I=range(0,len(F),st); save([F[i] for i in I],[i/fps for i in I],sys.argv[3])
    elif m=='zoom': a,b=[int(float(x)*fps) for x in sys.argv[4:6]]; I=range(a,min(b+1,len(F))); save([F[i] for i in I],[i/fps for i in I],sys.argv[3])
