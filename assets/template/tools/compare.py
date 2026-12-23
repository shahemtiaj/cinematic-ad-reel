"""After a small correction round: proves that nothing else changed.   python3 tools/compare.py old.mp4 new.mp4 [allowed ranges in seconds, e.g. 10.9-12.8 38.4-43.3]
Prints the stretches where the two versions really differ (recompression noise is ignored)."""
import sys,cv2,numpy as np,subprocess
a,b=[cv2.VideoCapture(x) for x in sys.argv[1:3]]; R=[tuple(float(v) for v in x.split('-')) for x in sys.argv[3:]]; fps=a.get(5); D=[]; i=0
while 1:
    r,f=a.read(); s,g=b.read()
    if not r or not s: break
    f,g=[cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA).astype(np.int16) for x in(f,g)]; D.append(int(np.percentile(np.abs(f-g).max(2),99.9))); i+=1
print(int(a.get(7)),'and',int(b.get(7)),'frames'); X=[k for k,v in enumerate(D) if v>14]; S=[]
for k in X:
    if S and k-S[-1][1]<=3: S[-1][1]=k
    else: S.append([k,k])
S=[(s,e) for s,e in S if e-s>=2 or max(D[s:e+1])>26]          # a single slightly different frame is recompression
for s,e in S: t0,t1=s/fps,e/fps; print(f'{t0:7.2f} - {t1:7.2f} s ',('expected' if any(p-.45<=t0 and t1<=q+.45 for p,q in R) else 'NOT EXPECTED') if R else '')
h=lambda p:subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:a','-f','md5','-'],capture_output=True,text=True).stdout.strip(); print('sound','identical' if h(sys.argv[1])==h(sys.argv[2]) else 'different'); print('no picture differences' if not S else '')
