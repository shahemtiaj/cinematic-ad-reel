"""python3 sound.py      collects the cues of every scene and mixes voice + effects + music into mix.wav
Every effect is a real recording (sfx/, CC0). Cues land with their loudest point on the picture event."""
import numpy as np,wave,subprocess,glob,os,sys
from scipy.signal import butter,sosfilt,fftconvolve
import config as cfg, timeline as Z
SR=48000; DUR=Z.NF/Z.FPS; N=int(DUR*SR); rng=np.random.default_rng(3); D=cfg.SFX+'/'
def rdf(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
def flt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'high',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(o,hi,'low',fs=SR,output='sos'),x,axis=0)
    return x
def S(p,a=None,b=None,sp=1.,lo=None,hi=None,fo=.05,fi=.002,mono=False):
    """load a recording, trim to a..b seconds, change speed, peak-normalise; returns (audio, time of its loudest point)"""
    x=rdf(D+p)
    assert len(x),f'cannot read {D+p}'
    if a is None:
        e=np.abs(x).max(1); i=np.argmax(e>e.max()*.03); a=max(0,i/SR-.004)
    x=x[int(a*SR):int(b*SR) if b else None]
    if sp!=1: i=np.arange(0,len(x)-1,sp); x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    x=flt(x,lo,hi)
    n=len(x); fo=int(min(fo*SR,n)); fi=int(min(fi*SR,n)); x=x.copy(); x[:fi]*=np.linspace(0,1,fi)[:,None]; x[n-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
    if mono: x=np.repeat(x.mean(1,keepdims=True),2,1)
    x/=np.abs(x).max()+1e-9; e=np.sqrt(np.convolve((x**2).mean(1),np.ones(480)/480,'same')); return x,np.argmax(e)/SR
db=lambda v:10**(v/20)
B={}
def b(k,*a,**kw): B.setdefault(k,[]).append(S(*a,**kw))
# one bubble pop per word, five real takes in rotation
for p,s in(('pop_733264.mp3',1.12),('pop_762781.mp3',1.),('pop_683587.mp3',.94),('pop_570459.mp3',1.05),('pop_878245.mp3',.80)): b('pop',p,sp=s,fo=.04)
b('big','big_882269.mp3',b=.4,sp=.92); b('big','big_879790.mp3',b=.40,sp=.95); b('body','body_686542.mp3',sp=.8,hi=900); b('thud','thud_653370.mp3',b=.45,hi=700)
for p in('key_701113.mp3','key_570754.mp3','key_378085.mp3'): b('key',p,b=.16,lo=350,fo=.06)
b('typing','typing_690655.mp3',b=.95); b('typing','typing_813214.mp3',b=.9)
b('label','label_878253.mp3',b=.42); b('glitch','glitch_458065.mp3',b=.30,lo=300); b('zap','zap_853286.mp3',a=.12,b=.95,lo=200); b('zap2','zap2_136542.mp3',b=.42,lo=300,hi=9000)
b('scan','scan_859535.mp3',a=.0,b=.95,fo=.2,fi=.1); b('riser','riser_561207.mp3',a=.9,b=1.99,fo=.01,fi=.4); b('riser2','riser2_881744.mp3',a=1.35,b=2.55,fo=.12,fi=.25)
b('light','light_701104.mp3',a=.22,b=1.05,fo=.35,fi=.1); b('air','air_327963.mp3',b=1.3,fo=.5); b('sw','sw_427823.mp3',fo=.2); b('sw','sw_60026.mp3',fo=.12); b('sw','sw_60007.mp3',fo=.12); b('sw','sw_60000.mp3',fo=.12); b('dbl','dbl_60025.mp3',fo=.2); b('back','back_446010.mp3',fo=.03); b('little','little_423798.mp3',b=.9,fo=.3); b('deep','deep_351256.mp3',b=1.5,fo=.8); b('deep2','deep2_325256.mp3',a=1.,b=3.2,fo=.8)
b('boom','boom_269099.mp3',b=.62,fo=.45,hi=420); b('kick','kick_339437.mp3',fo=.1,hi=600); b('soft','soft_560156.mp3',b=1.2,fo=.95); b('imp','imp_430978.mp3',b=.9,fo=.7,hi=2500)
b('dclick','dclick_534104.mp3',fo=.1); b('mouse','mouse_333575.mp3',fo=.08); b('shut','shut_170229.mp3',fo=.08); b('shut','shut_483382.mp3',fo=.1); b('shut','shut_391518.mp3',b=.5,fo=.2)
b('spark','spark_880771.mp3',b=1.3,fo=.8,lo=600); b('shine','shine_879797.mp3',b=1.5,fo=.9); b('wrong','wrong_886124.mp3',fo=.1); b('wrong2','wrong2_650842.mp3',fo=.05,hi=5000)
b('fire','fire_347119.mp3',b=1.3,fo=.4); b('fire','fire_376657.mp3',b=1.4,fo=.4); b('sparkler','sparkler_649292.mp3',a=.9,b=2.4,fo=.5,fi=.1,lo=500); b('blip','blip_760370.mp3',b=.4); b('blip','blip_760369.mp3',b=.4); b('ok','ok_878254.mp3',b=.6,fo=.3); b('ok','ok_886119.mp3',b=.69,fo=.3); b('hiss','hiss_584129.mp3',a=.1,b=.95,fo=.45,fi=.12,lo=900); b('paper','paper_352914.mp3',a=.30,b=.85,fo=.25); b('tick','tick_886114.mp3',b=.12); b('panel','panel_878250.mp3',b=.33); b('click','click_872340.mp3',b=.2)
_i={}
def nx(k): _i[k]=_i.get(k,-1)+1; return B[k][_i[k]%len(B[k])]
out=np.zeros((N+3*SR,2)); LOG=[]
TRIM=dict(pop=-4,big=-4,body=-8,thud=-9,key=-5,deep=-7,deep2=-3,soft=-5,imp=-5,air=-4,label=-3,obj=-4,typing=-4,scan=-4,little=-3,riser=-3,back=-2,boom=-2,kick=0,light=1.5,shut=1,dbl=1.5,sw=0)
def put(k,t,g,pan=0.,sp=None,start=False):
    """place so the loudest point of the recording lands on t (or its start with start=True); g = peak dBFS"""
    x,pk=nx(k) if isinstance(k,str) else k
    g+=TRIM.get(k,0)
    i=int((t-(0 if start else pk))*SR); j=max(0,-i); i=max(0,i); y=x[j:]; y=y[:max(0,len(out)-i)]; w=np.array([min(1,1-pan),min(1,1+pan)])*db(g); out[i:i+len(y)]+=y*w; LOG.append((round(t,2),k if isinstance(k,str) else '?',g))
def events():
    for i,c in enumerate(Z.CUTS):                 # build every scene once so its captions register their cues
        a=c[0]; e=Z.CUTS[i+1][0] if i+1<len(Z.CUTS) else Z.NF
        for q in(.0,.15,.35,.55,.75,.97): f=int(a+(e-a)*q); Z.scene(i,f/Z.FPS,f)
    E=sorted(set(Z.EV),key=lambda x:x[1])
    for i,c in enumerate(Z.CUTS):
        if not c[2]: continue
        t=c[0]/Z.FPS; k=c[2][0]; p=(-.25,.25)[i%2]
        if k=='circle':
            for j in(0,1,2): put('tick',t-.36+j*.11,-25)
            put('back',t-.02,-15); put('boom',t+.06,-8); put('sw',t+.05,-15); put('dclick',t+.30,-17)
        elif k in('curve','up'): put('sw',t+.18,-12,p); put('deep',t+.24,-13); put('thud',t+.42,-15)
        elif k=='leak': put('light',t+.03,-10.5,p); put('boom',t+.04,-10); put('air',t+.10,-20,-p); put('spark',t+.12,-27,start=True)
        elif k=='zoom': put('dbl',t,-12,p); put('kick',t+.03,-9.5); put('shut',t+.02,-19)
        elif k=='burn': put('shut',t,-13); put('zap2',t+.06,-20); put('soft',t+.05,-11); put('kick',t+.02,-11)
        elif k=='orb': put('riser',t-.02,-17); put('back',t-.03,-15); put('boom',t+.03,-8.5); put('shine',t+.05,-23,start=True)
        elif k=='blur': put('little',t+.08,-17,p); put('click',t+.03,-23)
        elif k=='push': put('sw',t+.15,-12,p); put('panel',t+.16,-20); put('thud',t+.32,-17)
    last={}
    for k,t,g in E:
        if t<-1: continue
        G=20*np.log10(max(g,.05))
        if k=='bolt': put('zap',t+.22,-13); put('deep',t+.35,-15); put('boom',t+.45,-10); put('riser2',t+.30,-24); continue
        if k=='flash': put('shut',t,-13); put('zap2',t+.06,-19); put('soft',t+.05,-10.5); put('kick',t+.02,-11); continue      # burn() used inside a scene
        if k=='whip': put('sw',t,-14); continue                                                                          # quick camera pan inside a scene
        if k in('pop','pop2') and t-last.get('p',-9)<.045: continue
        if k in('pop','pop2'): last['p']=t
        if k=='pop': put('pop',t+.05,-20.5+G,rng.uniform(-.2,.2))
        elif k=='pop2': put('big',t+.05,-18+G); put('body',t+.05,-21+G)
        elif k=='type': [put('key',t+.03+i*.052,-26+G+rng.uniform(-2.5,1),rng.uniform(-.3,.3)) for i in range(8)]
        elif k=='typing': put('typing',t,-19,start=True)
        elif k=='label': put('label',t+.02,-16,start=True); put('glitch',t+.05,-25,start=True)
        elif k=='scan': put('scan',t,-17,start=True); put('spark',t+.62,-22,start=True)
        elif k=='riser': put('riser',t,-18)
        elif k=='hit': put('imp',t+.03,-14+G); put('kick',t+.02,-13+G)
        elif k=='obj': put('sw',t+.06,-19); put('thud',t+.24,-17); put('body',t+.12,-20)
        elif k=='card': put('sw',t+.06,-15); put('panel',t+.16,-19)
        elif k=='bar': put('paper',t+.08,-19,rng.uniform(-.2,.2)); put('thud',t+.10,-20)
        elif k=='wrong': put('wrong',t+.01,-14,start=True); put('wrong2',t+.02,-25,start=True)
        elif k=='arc': put('light',t+.42,-20,-.3); put('spark',t+.30,-26,start=True)
        elif k=='strobe': [put('shut',t+j/30,-16) for j in(0,4,8)]; put('zap2',t+.12,-19); put('kick',t+.01,-12)
        elif k=='swipe': put('little',t+.14,-19)
        elif k=='sparkle': put('shine',t,-20,start=True)
        elif k=='click': put('dclick',t+.02,-21)
        elif k=='mouse': put('dclick',t+.02,-14)
        elif k=='blip': put('blip',t+.03,-16)
        elif k=='tick': put('tick',t+.03,-22+G,rng.uniform(-.3,.3))
        elif k=='shutter': put('shut',t+.02,-15); put('sw',t,-18)
        elif k=='swoosh': put('sw',t+.22,-13); put('deep',t+.25,-17); put('thud',t+.50,-17)
        elif k=='success': put('ok',t+.01,-17,start=True)
        elif k=='fire': put('fire',t,-13+G,rng.uniform(-.3,.3))
        elif k=='sparkler': put('sparkler',t,-19+G,start=True)
        elif k=='dust': put('hiss',t+.16,-17)
        elif k=='launch': put('deep2',t+.22,-12); put('light',t+.20,-17); put('hiss',t+.25,-22)
        else: raise SystemExit(f'unknown sound cue {k}')
def room(x):
    n=int(.55*SR); ir=rng.standard_normal((n,2))*np.exp(-np.arange(n)/SR*11)[:,None]; ir=flt(ir,350,6500); ir/=np.sqrt((ir**2).sum(0)); return x+.085*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768; return a.reshape(-1,w.getnchannels()).mean(1)
def wr(p,x):
    w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
def lufs(p): return float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if 'I:' in l][-1].split('I:')[1].split('LUFS')[0])
if __name__=='__main__':
    W_=cfg.WORK+'/'; events(); sfx=room(out)[:N]*db(-1.5); print('effects',len(LOG),'peak',round(20*np.log10(np.abs(sfx).max()),1),'dBFS')
    v=rd(W_+'voice.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v2=np.stack([v,v],1)
    m=rdf(D+cfg.MUSIC); m=np.tile(m,(int(np.ceil(N/len(m))),1))[:N]; m=flt(m,55,7800); e=np.sqrt(fftconvolve(v**2,np.ones(int(.12*SR))/(.12*SR),'same').clip(0)); e=np.clip(e/.09,0,1); k=int(.2*SR); e=fftconvolve(e,np.ones(k)/k,'same')
    a,b_=int(min(3,DUR*.2)*SR),int(max(DUR-3,DUR*.8)*SR); m*=db(-31.5)/np.sqrt((m[a:b_]**2).mean()); t=np.arange(N)/SR; m*=(1.25-.55*e)[:,None]; m*=(np.clip(t/.5,0,1)*np.clip((DUR-t)/1.4,0,1))[:,None]      # quiet bed, ducked under the voice
    x=v2+sfx+m; wr(W_+'mix_raw.wav',x*.72); wr(W_+'stem_sfx.wav',sfx); wr(W_+'stem_music.wav',m); g=cfg.LOUDNESS-lufs(W_+'mix_raw.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i',W_+'mix_raw.wav','-af',f'volume={g:.2f}dB,alimiter=limit=.86:attack=3:release=60:level=false','-ar','48000','mix.wav'],check=True)
    def st(x): n=int(.05*SR); y=x[:len(x)//n*n]; y=y.reshape(-1,n,*y.shape[1:]); w=20*np.log10(np.sqrt((y**2).reshape(len(y),-1).mean(1))+1e-6); return [round(float(np.percentile(w,p)),1) for p in(50,75,90,97,99.5)]
    print('mix.wav',round(lufs('mix.wav'),1),'LUFS'); print('50 ms levels p50/75/90/97/99.5\n  voice',st(v),'\n  effects',st(sfx),'\n  music',st(m))
