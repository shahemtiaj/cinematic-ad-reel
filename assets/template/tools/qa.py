"""Last checks before a version goes out.   python3 tools/qa.py final.mp4
Technical: size, frame count, frame rate, colour tags, black or frozen frames, loudness, peak, sound and picture length.
Editorial: is every word fully on screen for long enough before its shot is covered; does every caption, dashed box and name plate of every scene lie inside the ad safe zone; are the lines of one block close together; can every word still be read where the presenter's head stands in front of it.
Writes work/qa_ends.jpg: the last clean frame of every shot with the safe zone drawn in. Pictures that are not text (logos, a screen, a pointer) are not measured: look for them there.
python3 tools/qa.py --layout checks only the words and the layout, without a finished video."""
import sys,os,subprocess,json,re,numpy as np,cv2; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
p=sys.argv[1]; LAY=p=='--layout'; bad=[]; ok=lambda c,m:(print(('ok    ' if c else 'CHECK ')+m),c or bad.append(m))
import timeline as Z
if not LAY:
    J=json.loads(subprocess.run(['ffprobe','-v','error','-count_packets','-show_streams','-show_format','-of','json',p],capture_output=True,text=True).stdout); V=next(s for s in J['streams'] if s['codec_type']=='video'); A=next((s for s in J['streams'] if s['codec_type']=='audio'),None)
    ok((V['width'],V['height'])==(1080,1920),f"{V['width']}x{V['height']}"); ok(int(V['nb_read_packets'])==Z.NF,f"{V['nb_read_packets']} frames (timeline {Z.NF}), {V['avg_frame_rate']} fps"); ok(V.get('color_space')=='bt709' and V.get('pix_fmt')=='yuv420p',f"{V.get('pix_fmt')} {V.get('color_space')}"); ok(bool(A) and abs(float(A['duration'])-float(V['duration']))<.06,f"sound {A and A['duration']} s, picture {V['duration']} s")
    v=cv2.VideoCapture(p); g0=None; blk=[]; frz=0; fr=[]; i=0
    while 1:
        r,f=v.read()
        if not r: break
        g=cv2.cvtColor(cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.int16)
        if g.max()<40: blk.append(i)
        frz=frz+1 if g0 is not None and np.abs(g-g0).max()<=1 else 0
        if frz==12: fr.append(round(i/Z.FPS,2))
        g0=g; i+=1
    ok(not blk,f'black frames {blk[:5]}'); ok(not fr,f'picture stands still for 12 frames around {fr}')
    e=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1]; I=float(re.search(r'I:\s*(-?[\d.]+) LUFS',e).group(1)); T=float(re.search(r'Peak:\s*(-?[\d.]+) dBFS',e).group(1)); ok(-15<=I<=-12.5,f'loudness {I} LUFS'); ok(T<=-.8,f'true peak {T} dBFS')
# words: build every scene and compare the moment its text is complete with the moment the next shot starts to cover it
import engine
from engine import Tx,Label
import gc
REC=[]; OBJ={}; X0,Y0,X1,Y1=cfg.SAFE
def spy(c,fn):
    g=c.draw
    def h(o,*a,**k): fn(o,*a,**k); return g(o,*a,**k)
    c.draw=h
done=lambda o,t: t>=max(o.hits)+(.24 if o.mode=='word' else .16) and not (o.tout and t>o.tout-.02)
def _tx(o,d,t,dx=0,dy=0,op=1.,front=False):
    OBJ[id(o)]=o
    if d.shape[:2]==(1920,1080) and op>.5 and t>=o.t0: p=29 if o.box else 0; y=o.ink(); REC.append((o.t,o.bb[0]-p+dx,y[0]+dy,o.bb[2]+p+dx,y[1]+dy,o.size,id(o),done(o,t)))
def _lab(o,d,cx,cy,t,t0,op=1):
    if t>t0+.25 and op>.5: REC.append(('name plate',cx-o.sp.w/2+30,cy-o.sp.h/2+30,cx+o.sp.w/2-30,cy+o.sp.h/2-30,0,0,True))
spy(Tx,_tx); spy(Label,_lab)
import kit
HID=[]
def _hid(o,d,t,dx=0,dy=0,op=1.,front=False):
    if d.shape[:2]==(1920,1080) and op>.5 and done(o,t) and not front: HID.append((o,int(dx),int(dy),engine.ON is not None and engine.ON[0] is d))
spy(Tx,_hid)
def hidden(name,d):
    """how much of each word or letter the presenter covers. Texts go behind his head by themselves; what is left has to be readable"""
    if engine.ON is None or engine.ON[0] is not d: return
    F=engine.ON[1]
    for o,dx,dy,after in HID:
        h=F.headmask(); m=h[0] if after and h else None if after else F.mm
        if m is None: continue
        L=np.roll(kit.lmask(o)[400:2320],(dy,dx),(0,1)); H_=m>128; allp=int(L.sum())
        if allp<50: continue
        w=[]
        for sp,_,_ in o.units:
            a,b=max(0,int(o.x+dx+sp.ink[0])),int(o.x+dx+sp.ink[2]); u=L[:,a:b]; n=int(u.sum()); n>50 and w.append(int((u&H_[:,a:b]).sum())/n)
        q=int((L&H_).sum())/allp
        if max(w,default=0)>(.45 if o.mode=='word' else .6) or q>.30: yield ('CHECK',f'{name}: "{o.t}" is outside of what can be read, his head hides {100*q:.0f} % of it: move it above his hair or below his beard, make it smaller, or move him (ky, pface)')
def layout(name,q):
    """q: what one frame painted"""
    o=set(); al=q; q=[z for z in q if z[7]]              # al: also lines whose words are still arriving
    for n,a,b,c,e,_,_,_ in q:
        m=[f'{v:.0f} px over the {k} edge' for k,v in(('left',X0-a),('top',Y0-b),('right',c-X1),('bottom',e-Y1)) if v>1.5]
        if m: o.add(('CHECK',f'{name}: "{n}" is outside the safe zone, '+', '.join(m)))
    L_=sorted({(z[2],z[4],z[1],z[3],z[0],z[5],z[6]) for z in q if z[4]-z[2]>=80 and z[6]}); G=[]
    for u,v in zip(L_,L_[1:]):
        if u[5]!=v[5] and min(u[3],v[3])-max(u[2],v[2])>.4*min(u[3]-u[2],v[3]-v[2]) and not any(z[2]>u[1]-12 and z[4]<v[0]+12 and z[6] for z in al): G.append((v[0]-u[1],u[4],v[4],u[6],v[6]))
    touch=lambda i,j: bool((cv2.dilate(kit.lmask(OBJ[i]).astype(np.uint8),np.ones((9,9),np.uint8))&kit.lmask(OBJ[j])).any())
    for g,a,b,i,j in G:                                 # rows of a list have one size and are left out; lines tucked into each other (snug) are fine as long as no letters touch
        if 48<g<150 or g<-12 and touch(i,j): o.add(('look ',f'{name}: gap of {g:.0f} px between "{a}" and "{b}"; lines of one block are about 24 px apart (settle)'))
    return o
LEAD=dict(circle=0,curve=2,up=2,push=1,leak=5,zoom=4,burn=0,orb=7,blur=0)
for k,c in enumerate(Z.CUTS):
    e=Z.CUTS[k+1][0] if k+1<len(Z.CUTS) else Z.NF; n0={id(o) for o in gc.get_objects() if isinstance(o,Tx)}
    out=set()
    for q in(0,.15,.35,.55,.75,.9,.97): f=int(c[0]+(e-c[0])*q); REC.clear(); HID.clear(); engine.ON=None; d_=Z.scene(k,f/Z.FPS,f); out|=layout(c[1].__name__,REC); out|=set(hidden(c[1].__name__,d_))
    seen={}
    for a,m in sorted(out):
        key=m.split(' is outside')[0].split(' px between')[0][:60]
        if key not in seen: seen[key]=1; print(a+(' ' if a=='CHECK' else ''),m); a=='CHECK' and bad.append(m)
    tr=Z.CUTS[k+1][2] if k+1<len(Z.CUTS) else None; end=(e-(LEAD.get(tr[0],0) if tr else 0))/Z.FPS
    for o in gc.get_objects():
        if isinstance(o,Tx) and id(o) not in n0 and o.t0>-1:
            last=max(o.hits)+(.20 if o.mode=='word' else .14); hold=(o.tout or end)-last
            if hold<.10: bad.append(o.t); print(f'CHECK  {c[1].__name__}: "{o.t}" is complete at {last:.2f} s but covered at {(o.tout or end):.2f} s ({hold:.2f} s to read)')
E=[]
for k,c in enumerate(Z.CUTS): e=Z.CUTS[k+1][0] if k+1<len(Z.CUTS) else Z.NF; tr=Z.CUTS[k+1][2] if k+1<len(Z.CUTS) else None; f=max(c[0],e-1-(LEAD.get(tr[0],0) if tr else 0)); d=Z.frame(f).copy(); cv2.rectangle(d,(X0,Y0),(X1,Y1),(0,255,0),4); d=cv2.resize(d,(270,480),interpolation=cv2.INTER_AREA); cv2.putText(d,f'{c[1].__name__} {f/Z.FPS:.2f}',(6,470),0,.45,(0,255,255),1); E.append(d)
E+=[E[0]*0]*(-len(E)%7); cv2.imwrite(cfg.WORK+'/qa_ends.jpg',np.vstack([np.hstack(E[i:i+7]) for i in range(0,len(E),7)]))
print('look at work/qa_ends.jpg.','To fix:' if bad else 'No automatic findings.',len(bad) or '')
