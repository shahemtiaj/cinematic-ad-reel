"""Cuts the presenter out of every frame (Robust Video Matting, CPU, about 1 s per frame on two cores).   python3 prep/4_matte.py [model.onnx]
Writes work/matte.u8 and work/matte_check.jpg, and suggests FACE for config.py. Restart-safe: finished pieces are skipped."""
import sys,os,time,cv2,json,numpy as np,onnxruntime as ort; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
from tl import TL,NF
mp=sys.argv[1] if len(sys.argv)>1 else cfg.P('models','rvm_resnet50_fp32.onnx'); so=ort.SessionOptions(); so.intra_op_num_threads=os.cpu_count(); s=ort.InferenceSession(mp,so,providers=['CPUExecutionProvider']); v=cv2.VideoCapture(cfg.WORK+'/base.mp4'); N=int(v.get(7)); p=cfg.WORK+'/matte.u8'; J=cfg.WORK+'/matte_done.json'
new=not os.path.exists(p) or os.path.getsize(p)!=N*1280*720; M=np.memmap(p,np.uint8,'w+' if new else 'r+',shape=(N,1280,720)); done={} if new or not os.path.exists(J) else json.load(open(J)); t=time.time(); k=0
R=[(x['f0'],x['f0']+x['n'],f"{x['label']}:{x['clip']}:{x['a']}:{x['n']}:{x['f0']}") for x in TL]+([(NF,N,'tail'+str(cfg.TAIL))] if N>NF else [])
for a,e,key in R:
    if key in done: continue
    v.set(cv2.CAP_PROP_POS_FRAMES,a); r=[np.zeros((1,1,1,1),np.float32)]*4
    for j in range(a,e):
        ok,f=v.read(); assert ok,j; x=cv2.cvtColor(cv2.resize(f,(720,1280),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2,0,1)[None]/255
        for _ in range(4 if j==a else 1): o=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.55],np.float32)}); r=o[2:]      # warm up on the first frame, or the cut-out fades in
        M[j]=(np.clip(o[1][0,0],0,1)*255).astype(np.uint8); k+=1
    done[key]=1; M.flush(); json.dump(done,open(J,'w')); print(key.split(':')[0],round((time.time()-t)/k,2),'s/frame',flush=True)
F={}
for x in TL:
    for i in range(x['f0'],x['f0']+x['n'],12):
        m=M[i]>128
        if m.sum()<2000: continue
        q=int(np.argmax(m.sum(1)>24)); c=m[q+60:q+200].sum(0); F.setdefault(x['clip'],[]).append(((np.arange(720)*c).sum()/max(1,c.sum())/720,(q+100)/1280))
print('FACE =',{k:tuple(round(float(np.median([z[i] for z in q])),3) for i in(0,1)) for k,q in F.items()},'  (centre of the head; check against work/matte_check.jpg)'); I=[]
for x in TL[:12]:
    i=x['f0']+x['n']//2; v.set(cv2.CAP_PROP_POS_FRAMES,i); f=cv2.resize(v.read()[1],(270,480),interpolation=cv2.INTER_AREA); a=cv2.resize(np.array(M[i]),(270,480),interpolation=cv2.INTER_AREA)[...,None]/255.; I.append((f*a+np.array((0,200,0))*(1-a)).astype(np.uint8))
n=min(6,len(I)); I+=[I[0]*0]*(-len(I)%n); cv2.imwrite(cfg.WORK+'/matte_check.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
