"""Exact start and end of every spoken word (forced alignment, 20 ms steps).   python3 prep/2_align.py
Needs segments.py filled in. Writes work/words.json = [[label,[[word,start,end],...]],...] in seconds of the finished timeline.
Reads low scores and long gaps out loud: they usually mean the text does not match what was really said."""
import sys,os,re,json,wave,pickle,numpy as np; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import torch,torchaudio,torchaudio.functional as AF,uroman as ur,config as cfg
from segments import TEXT
from tl import TL
B=torchaudio.pipelines.MMS_FA; m=B.get_model(with_star=False); LAB=B.get_labels(star=None); D={c:i for i,c in enumerate(LAB)}; U=ur.Uroman(); LG=getattr(cfg,'LCODE','ben'); torch.set_num_threads(os.cpu_count())
rom=lambda w:re.sub(r"[^a-z']","",U.romanize_string(w,lcode=LG).lower()); A={}; res=[]; bad=[]
def wav(n):
    if n not in A: w=wave.open(f'{cfg.WORK}/{n}_16k.wav'); A[n]=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    return A[n]
for s in TL:
    if s['label'] not in TEXT: print('no text for',s['label']); continue
    W=[tuple(x.split('=')) if '=' in x else (x,x) for x in TEXT[s['label']].split()]; t0=max(0,s['a']-.1); t1=s['a']+s['n']/cfg.FPS+.1; x=wav(s['clip']); p0=max(0,t0-1.5); y=x[int(p0*16000):int((t1+1.5)*16000)]
    with torch.inference_mode(): e,_=m(torch.from_numpy(y.copy())[None])
    e=torch.log_softmax(e,-1); i0=round((t0-p0)*50); E=e[:,i0:i0+round((t1-t0)*50)]; tok=[];sp=[]
    for _,sy in W: r=[D[c] for c in rom(sy) if c in D]; assert r,f'cannot romanise {sy}'; sp.append((len(tok),len(tok)+len(r))); tok+=r
    a,sc=AF.forced_align(E,torch.tensor([tok],dtype=torch.int32),blank=0); ts=AF.merge_tokens(a[0],sc[0].exp()); o=[]; line=[]
    for (show,_),(i,j) in zip(W,sp):
        q=ts[i:j]; b=t0+q[0].start/50; c=t0+q[-1].end/50; v=sum(k.score*len(k) for k in q)/sum(len(k) for k in q); f=lambda u:round(s['f0']/cfg.FPS+u-s['a'],2); o.append([show,f(b),f(c)]); line.append(f'{show} {f(b):.2f}'+('?' if v<.35 else ''))
        if v<.35: bad.append((s['label'],show,round(float(v),2)))
        if len(o)>1 and o[-1][1]-o[-2][2]>.45: bad.append((s['label'],f'gap before {show}',round(o[-1][1]-o[-2][2],2)))
    res.append([s['label'],o]); print(f"{s['label']} [{s['f0']/cfg.FPS:.2f}-{(s['f0']+s['n'])/cfg.FPS:.2f}]  "+'  '.join(line),flush=True)
    if o[0][1]*cfg.FPS<s['f0']-1 or o[-1][2]*cfg.FPS>s['f0']+s['n']+1: bad.append((s['label'],'a word touches the cut: move the in or out point',''))
json.dump(res,open(cfg.WORK+'/words.json','w'),ensure_ascii=False); print('check these by ear or against the transcript:',bad or 'nothing')
