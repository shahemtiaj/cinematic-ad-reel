"""Cuts the voice to the timeline, evens the level piece by piece, light tone shaping: work/voice.wav.   python3 prep/5_voice.py [--check]
Noise reduction is left out on purpose: on phone speech it eats consonants. --check compares what a recogniser hears before and after."""
import sys,os,wave,subprocess,numpy as np; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
from tl import TL,NF
SR=48000; EQ=getattr(cfg,'VOICE_FILTER','highpass=f=75,equalizer=f=280:t=q:w=1.1:g=-2,equalizer=f=3600:t=q:w=1.0:g=2.2,equalizer=f=9500:t=q:w=.9:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7')
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
S={n:rd(f'{cfg.WORK}/{n}_48k.wav') for n in {s['clip'] for s in TL}}; out=np.zeros(int(NF/cfg.FPS*SR)+SR,np.float32); f=360
for s in TL:
    x=S[s['clip']]; a=int(s['a']*SR); n=int(s['n']/cfg.FPS*SR); y=x[a:a+n+240].copy(); r=np.sort([np.sqrt((y[i:i+2400]**2).mean()) for i in range(0,len(y)-2400,2400)]); g=min(6,.11/max(float(r[len(r)//2:].mean()),1e-4)); y*=g; y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); o=int(s['f0']/cfg.FPS*SR); out[o:o+len(y)]+=y; print(s['label'],round(20*np.log10(g),1),'dB')
R=cfg.WORK+'/voice_raw.wav'; w=wave.open(R,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg','-v','error','-y','-i',R,'-af',EQ,'-ar',str(SR),cfg.WORK+'/voice.wav'],check=True); print('work/voice.wav ready')
if '--check' in sys.argv:
    import torch,torchaudio; B=torchaudio.pipelines.MMS_FA; m=B.get_model(with_star=False); LB=B.get_labels(star=None)
    def hear(p,s):
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ar','16000','-ac','1',cfg.WORK+'/vt.wav'],check=True); a=rd(cfg.WORK+'/vt.wav'); x=a[int(max(0,s['f0']/cfg.FPS-.15)*16000):int(((s['f0']+s['n'])/cfg.FPS+.15)*16000)]
        with torch.inference_mode(): e,_=m(torch.from_numpy(x.copy())[None])
        o='';q=0
        for c in e[0].argmax(1).tolist():
            if c and c!=q: o+=LB[c]
            q=c
        return o
    for s in TL: a,b=hear(R,s),hear(cfg.WORK+'/voice.wav',s); print('same ' if a==b else 'DIFF ',s['label'],a,'' if a==b else '-> '+b)
