"""Last checks before a version goes out.   python3 tools/qa.py final.mp4
Technical: size, frame count, frame rate, colour tags, black or frozen frames, loudness, peak, sound and picture length.
Editorial: is every word fully on screen for long enough before its shot is covered, are the last captions inside the ad safe zone. Writes work/qa_ends.jpg (last clean frame of every shot) and work/qa_safe.jpg."""
import sys,os,subprocess,json,re,numpy as np,cv2; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
p=sys.argv[1]; bad=[]; ok=lambda c,m:(print(('ok    ' if c else 'CHECK ')+m),c or bad.append(m))
import timeline as Z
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
from engine import Tx
import gc
LEAD=dict(circle=0,curve=2,up=2,push=1,leak=5,zoom=4,burn=0,orb=7,blur=0)
for k,c in enumerate(Z.CUTS):
    e=Z.CUTS[k+1][0] if k+1<len(Z.CUTS) else Z.NF; n0={id(o) for o in gc.get_objects() if isinstance(o,Tx)}
    for q in(0,.15,.35,.55,.75,.97): f=int(c[0]+(e-c[0])*q); Z.scene(k,f/Z.FPS,f)
    tr=Z.CUTS[k+1][2] if k+1<len(Z.CUTS) else None; end=(e-(LEAD.get(tr[0],0) if tr else 0))/Z.FPS
    for o in gc.get_objects():
        if isinstance(o,Tx) and id(o) not in n0 and o.t0>-1:
            last=max(o.hits)+(.20 if o.mode=='word' else .14); hold=(o.tout or end)-last
            if hold<.10: bad.append(o.t); print(f'CHECK  {c[1].__name__}: "{o.t}" is complete at {last:.2f} s but covered at {(o.tout or end):.2f} s ({hold:.2f} s to read)')
E=[]
for k,c in enumerate(Z.CUTS): e=Z.CUTS[k+1][0] if k+1<len(Z.CUTS) else Z.NF; tr=Z.CUTS[k+1][2] if k+1<len(Z.CUTS) else None; f=max(c[0],e-1-(LEAD.get(tr[0],0) if tr else 0)); d=cv2.resize(Z.frame(f),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(d,f'{c[1].__name__} {f/Z.FPS:.2f}',(6,470),0,.45,(0,255,255),1); E.append(d)
E+=[E[0]*0]*(-len(E)%7); cv2.imwrite(cfg.WORK+'/qa_ends.jpg',np.vstack([np.hstack(E[i:i+7]) for i in range(0,len(E),7)])); d=Z.frame(Z.NF-2).copy(); x0,y0,x1,y1=cfg.SAFE; cv2.rectangle(d,(x0,y0),(x1,y1),(0,255,0),4); cv2.imwrite(cfg.WORK+'/qa_safe.jpg',d)
print('look at work/qa_ends.jpg and work/qa_safe.jpg.','To fix:' if bad else 'No automatic findings.',len(bad) or '')
