"""Hear the raw clips: finds the spoken pieces and writes what is said in each, so good takes can be chosen.
python3 prep/1_listen.py [--no-asr] [--sound]      needs config.RAW. Writes work/<clip>_16k.wav, work/<clip>_48k.wav, work/listen.json
Channel: some phones and recorders put a dead or noisy microphone on one side; the louder clean side is used."""
import sys,os,subprocess,json,time,numpy as np,wave; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config as cfg
MODEL='large-v3'                          # clearly better than large-v3-turbo in Bangla; about 30 s per sentence on two cores
HOT=None                                  # names that steer the recogniser. For Bangla leave it None: a list of Latin words makes it answer in Latin letters
SOUND='--sound' in sys.argv               # second opinion: the plain sounds it hears, letter by letter, without any guessing of words
os.makedirs(cfg.WORK,exist_ok=True); O={}
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
def spoken(a):
    h=160; r=np.sqrt(np.convolve(a*a,np.ones(320)/320,'same')[::h]+1e-10); db=20*np.log10(r); fl=np.percentile(db,10); pk=np.percentile(db,95); on=db>fl+.35*(pk-fl); S=[];s=None
    for i,x in enumerate(on):
        if x: s=i if s is None else s; last=i
        elif s is not None and i-last>45: S.append((s*h/16000,last*h/16000)); s=None
    if s is not None: S.append((s*h/16000,last*h/16000))
    return [x for x in S if x[1]-x[0]>.25],fl,pk
S_={}; A={}
for n,p in cfg.RAW.items():
    r=subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=channels','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip(); ch=int(r or 0); assert ch,f'{p} has no sound'
    best=None
    for c in range(min(ch,2)):
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-map','0:a:0','-af',f'pan=mono|c0=c{c}','-ar','48000','-c:a','pcm_s16le',f'{cfg.WORK}/t{c}.wav'],check=True); a=rd(f'{cfg.WORK}/t{c}.wav'); e=np.sqrt((a[:len(a)//2400*2400].reshape(-1,2400)**2).mean(1)); s=np.percentile(e,90)/max(np.percentile(e,10),1e-5)*min(1,np.percentile(e,90)/.003); print(f'{n} channel {c}: speech/noise {20*np.log10(max(s,1e-3)):.1f} dB')
        if best is None or s>best[0]*1.12: best=(s,c)
    os.replace(f'{cfg.WORK}/t{best[1]}.wav',f'{cfg.WORK}/{n}_48k.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',f'{cfg.WORK}/{n}_48k.wav','-ar','16000',f'{cfg.WORK}/{n}_16k.wav'],check=True)
    a=rd(f'{cfg.WORK}/{n}_16k.wav'); S,fl,pk=spoken(a); print(f'== {n}: {len(a)/16000:.1f}s, noise floor {fl:.0f} dB, speech {pk:.0f} dB, {len(S)} pieces'); O[n]=[]
    S_[n]=S; A[n]=a
    if '--no-asr' in sys.argv: [print(f'   {s:7.2f} - {e:7.2f}') for s,e in S]; O[n]=[(s,e,'') for s,e in S]
snd={}
if SOUND:                                 # first this small model, then the big one: both together do not fit into 8 GB
    import torch,torchaudio,gc
    B=torchaudio.pipelines.MMS_FA; m=B.get_model(with_star=False); LB=B.get_labels(star=None)
    for n in S_:
        for s,e in S_[n]:
            with torch.inference_mode(): E,_=m(torch.from_numpy(A[n][int(max(0,s-.15)*16000):int((e+.15)*16000)].copy())[None])
            o='';p=lt=0
            for i,k in enumerate(E[0].argmax(1).tolist()):
                if k and k!=p: o+=(' ' if o and i-lt>6 else '')+LB[k]
                if k: lt=i
                p=k
            snd[n,s]=o
    del m,E; gc.collect()
if '--no-asr' not in sys.argv:
    from faster_whisper import WhisperModel; M=WhisperModel(MODEL,device='cpu',compute_type='int8',cpu_threads=os.cpu_count())
    for n in S_:
        print('==',n)
        for s,e in S_[n]:
            x=np.concatenate([A[n][int(max(0,s-.25)*16000):int((e+.3)*16000)],np.zeros(4000,np.float32)]); g,_=M.transcribe(x,language=getattr(cfg,'LANGUAGE','bn'),beam_size=4,condition_on_previous_text=False,temperature=[0,.4],without_timestamps=True,hotwords=HOT); t=' '.join(y.text.strip() for y in g); O[n].append((round(s,2),round(e,2),t,snd.get((n,s),''))); print(f'   {s:7.2f} - {e:7.2f}  {t}'+(f'\n                      sounds like: {snd[n,s]}' if SOUND else ''),flush=True)
            json.dump(O,open(cfg.WORK+'/listen.json','w'),ensure_ascii=False,indent=1)
json.dump(O,open(cfg.WORK+'/listen.json','w'),ensure_ascii=False,indent=1)
