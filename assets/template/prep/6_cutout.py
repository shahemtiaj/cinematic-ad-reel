"""The final cut-out of the presenter: clean hair, ears, glasses and beard, at full size.   python3 prep/6_cutout.py [--frames 0-50,195-243] [--all] [--redo]
Run it when scenes.py stands: only frames that the scenes really show are worked on (about 3 s each on two cores, so start it in the background).
Until then, and for frames not done yet, the engine uses the rough mask of prep/4_matte.py by itself. Restart-safe; after a change of segments.py finished pieces are kept.

How it works. Body and hands: three models vote on every pixel, so the mistakes of one do not show. Head: a model that knows hair, face, clothes and glasses finds the outline and ignores
things standing behind the head; a hair-detail model then works only on a narrow band along that outline. Both look at a copy with lifted shadows, so black hair and dark things behind it
are not the same black. Then every head is compared with heads of the same pose that stand in front of another part of the room: what sticks to the outline in one place only is cut off. At the end each frame is averaged with its neighbours along the motion, so the edge does not shimmer.
Writes work/alpha.u8, work/cutout_check.jpg (on flat brand colour, the hardest test) and work/cutout_jumps.jpg (frames where the head outline changes most: look at these).
Needs: pip install mediapipe onnxruntime scipy. Models (296 MB, all Apache 2.0) are fetched once: ormbg, ViTMatte small, MediaPipe multiclass selfie segmentation."""
import sys,os,json,time,subprocess,hashlib; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,ROOT); os.chdir(ROOT); os.environ.setdefault('GLOG_minloglevel','2')
import numpy as np,cv2,config as cfg,colors
from tl import TL
A=sys.argv[1:]; opt=lambda k,d=None: A[A.index(k)+1] if k in A else d
W_=cfg.WORK; V=cv2.VideoCapture(W_+'/base.mp4'); N,BW,BH=int(V.get(7)),int(V.get(3)),int(V.get(4)); S=(N,BH,BW); FN,DN,KN=W_+'/alpha.u8',W_+'/alpha_done.u8',W_+'/alpha_keys.json'
PW,PH=576,640                     # head patch for the hair model (multiples of 32)
MODELS={'ormbg.onnx':('https://huggingface.co/onnx-community/ormbg-ONNX/resolve/main/onnx/model.onnx','2830b6f461809cdc'),
 'vitmatte.onnx':('https://huggingface.co/Xenova/vitmatte-small-composition-1k/resolve/main/onnx/model.onnx','bf28d2e0be2c0732'),
 'face_landmarker.task':('https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task',''),
 'mc.tflite':('https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite','c6748b1253a99067')}
def models():
    for n,(u,h) in MODELS.items():
        p=cfg.P('models',n)
        if not os.path.exists(p): print('fetching',n,flush=True); subprocess.run(['curl','-fL','--retry','3','-sS','-o',p+'.part',u],check=True); os.replace(p+'.part',p)
        g=hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
        if h and g!=h: sys.exit(f'{n} is not the file this was tested with ({g}). Delete it and try again, or check the source.')
# ---------------------------------------------------------------- models
def sess(n):
    import onnxruntime as ort; o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get('TH','1')); o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False      # without these two it needs several GB
    return ort.InferenceSession(cfg.P('models',n),o,providers=['CPUExecutionProvider'])
def body_model(s,im):
    x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255; p=s.run(None,{'pixel_values':x.transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()+1e-6); return (cv2.resize(p,(im.shape[1],im.shape[0]))*255).clip(0,255).astype(np.uint8)
def hair_model(s,im,tri):
    x=(im[...,::-1].astype(np.float32)/255-.5)/.5; x=np.concatenate([x,tri[...,None].astype(np.float32)/255],2).transpose(2,0,1)[None]; return (s.run(None,{'pixel_values':x})[0][0,0]*255).clip(0,255).astype(np.float32)
class Classes:
    """0 background, 1 hair, 2 body skin, 3 face skin, 4 clothes, 5 other things worn (glasses)"""
    def __init__(s):
        import mediapipe as mp; from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as Q
        s.mp=mp; s.g=Q.ImageSegmenter.create_from_options(Q.ImageSegmenterOptions(base_options=P.BaseOptions(model_asset_path=cfg.P('models','mc.tflite')),output_confidence_masks=True))
    def __call__(s,im,x,y,n,size=None):
        """class probabilities in the square x,y,n of the frame (it may reach over the edge)"""
        h,w=im.shape[:2]; l,t,r,b=max(0,-x),max(0,-y),max(0,x+n-w),max(0,y+n-h); c=im[max(0,y):y+n,max(0,x):x+n]
        if l or t or r or b: c=cv2.copyMakeBorder(c,t,b,l,r,cv2.BORDER_REPLICATE)
        if size: c=cv2.resize(c,(size,size),interpolation=cv2.INTER_AREA)
        return [np.squeeze(m.numpy_view()) for m in s.g.segment(s.mp.Image(image_format=s.mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB).copy())).confidence_masks]
def lift(im,X,Y,w,h):
    """the same picture with open shadows. A dark room is opened far, a bright one hardly"""
    p=float(np.percentile(im[Y:Y+h,X:X+w].max(2),25))/255; g=float(np.clip(np.log(.58)/np.log(np.clip(p,.02,.95)),.35,1)); return cv2.LUT(im,np.clip((np.arange(256)/255.)**g*255+.5,0,255).astype(np.uint8))
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def sst(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def head_track(cl,a,b):
    """centre, hair line and width of the head for each frame a..b, in base pixels, smoothed"""
    from scipy.ndimage import median_filter,gaussian_filter1d
    q=[]; idx=[]; V.set(1,a); k=BH/256
    for f in range(a,b+1):
        if (f-a)%3 and f!=b: V.grab(); continue
        im=V.read()[1]; P=np.stack(cl(im,(BW-BH)//2,0,BH,256)); L=P.argmax(0); m=((L==3)|(L==1)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m)
        if n<2 or (L==3).sum()<12: continue
        i=max(range(1,n),key=lambda j:((L==3)&(l==j)).sum()); r=(l==i); w=r.sum(1); w=w[w>0]; x=np.where((r&(L==3)).any(0))[0]; q.append(((x[0]+x[-1]+1)/2*k+(BW-BH)//2,np.where(r.sum(1)>=2)[0][0]*k,np.percentile(w,85)*k)); idx.append(f)
    if not q: return None
    q=np.array(q); q=np.stack([np.interp(np.arange(a,b+1),idx,q[:,i]) for i in range(3)],1); return np.stack([gaussian_filter1d(median_filter(q[:,i],13,mode='nearest'),4 if i<2 else 20,mode='nearest') for i in range(3)],1)
def clutter(f): x=next((x for x in TL if x['f0']<=f<x['f0']+x['n']),TL[-1]); return [(int(p*BW),int(q*BH),int(r*BW),int(s*BH)) for p,q,r,s in getattr(cfg,'CLUTTER',{}).get(x['clip'],[])]
def tidy(B):
    """a faint piece of the room that is not joined to him goes; a hand that comes into the picture is solid and stays"""
    q=cv2.resize(B,(BW//3,BH//3),interpolation=cv2.INTER_AREA); n,l,st,_=cv2.connectedComponentsWithStats((q>14).astype(np.uint8)); keep=np.ones(n,np.uint8)
    for i in range(1,n):
        x,y,w,h,_=st[i]; keep[i]=(q[y:y+h,x:x+w][l[y:y+h,x:x+w]==i]>215).mean()>.12
    if keep.all(): return B
    m=cv2.dilate((keep[l]==0).astype(np.uint8),K(5)); return np.where(cv2.resize(m,(BW,BH),interpolation=cv2.INTER_NEAREST)>0,0,B).astype(np.uint8)
def work(R,part,parts):
    M=np.memmap(W_+'/matte.u8',np.uint8,'r',shape=(N,1280,720)); O=np.memmap(FN,np.uint8,'r+',shape=S); D=np.memmap(DN,np.uint8,'r+',shape=(N,)); so,sv,cl=sess('ormbg.onnx'),sess('vitmatte.onnx'),Classes()
    fy=np.minimum(1,np.minimum(np.arange(PH)+1,(PH-np.arange(PH))/40.)); fx=np.minimum(1,np.minimum((np.arange(PW)+1)/30.,(PW-np.arange(PW))/30.)); FE=(fy[:,None]*fx[None]).astype(np.float32); t0=time.time(); k=0
    for a,b in R:
        if not (D[a:b+1]==0).any(): continue
        T=head_track(cl,a,b); V.set(1,a)
        for f in range(a,b+1):
            if f%parts!=part or D[f]: V.grab(); continue
            im=V.read()[1]; o2=cv2.resize(np.array(M[f]),(BW,BH),interpolation=cv2.INTER_LINEAR); hx,ty,hw=T[f-a] if T is not None else (BW/2,BH*.2,HEAD); u=float(np.clip(hw/HEAD,.4,3)); e=u if u>1.12 else 1.
            # body: the middle one of three opinions
            y=max(0,int(ty-120*u)); n=BH-y; x=(BW-n)//2; o1=np.zeros((BH,BW),np.uint8); o1[y:]=body_model(so,im[y:]); q=(1-cl(im,x,y,n)[0])*255; o3=np.zeros_like(o1); xa,xb=max(0,x),min(BW,x+n); o3[y:,xa:xb]=q[:,xa-x:xb-x].astype(np.uint8); B=np.maximum(np.minimum(o1,o2),np.minimum(np.maximum(o1,o2),o3)); B[:max(0,int(ty-60*u))]=0
            # head: outline from the class model, hair detail in a narrow band along it
            pw,ph=min(BW,int(round(PW*e))),int(round(PH*e)); X=int(np.clip(hx-pw/2,0,BW-pw)); Y=int(np.clip(ty-70*e,0,BH-ph)); n=int(760*u); x,y=int(hx-n/2),int(ty-150*u); li=lift(im,X,Y,pw,ph); q=1-cl(li,x,y,n)[0]; q=cv2.warpAffine(q,np.float32([[1,0,x-X],[0,1,y-Y]]),(pw,ph)); fit=lambda z,i=cv2.INTER_AREA: z if z.shape[:2]==(PH,PW) else cv2.resize(z,(PW,PH),interpolation=i)
            q=cv2.GaussianBlur(fit(q),(0,0),2.2); bp=fit(B[Y:Y+ph,X:X+pw]); m=(q>.5).astype(np.uint8); out=np.full((PH,PW),18.,np.float32)
            for c in clutter(f):
                c=np.array(c,float); c[::2]=np.clip((c[::2]-X)*PW/pw,0,PW); c[1::2]=np.clip((c[1::2]-Y)*PH/ph,0,PH); xa,ya,xb,yb=c.astype(int); out[ya:yb,xa:xb]=9; op=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(23)); m[ya:yb,xa:xb]=op[ya:yb,xa:xb]
            if out.min()<18: out=cv2.GaussianBlur(out,(0,0),8)
            nc,l,st,_=cv2.connectedComponentsWithStats(m)
            if nc>1:
                big=1+np.argmax(st[1:,4]); g=np.zeros_like(m)
                for i in range(1,nc):
                    if i==big or (st[i,4]>500 and np.median(bp[l==i])>150): g[l==i]=1          # a hand next to the head stays, a stray piece of the room goes
                m=cv2.morphologyEx(g,cv2.MORPH_CLOSE,K(9)); di,do=cv2.distanceTransform(m,cv2.DIST_L2,5),cv2.distanceTransform(1-m,cv2.DIST_L2,5); tri=np.full(m.shape,128,np.uint8); tri[di>15]=255; tri[do>out]=0
                H=hair_model(sv,fit(li[Y:Y+ph,X:X+pw]).copy(),tri)*(1-sst((do/out-.4)/.6)); w=FE if (pw,ph)==(PW,PH) else cv2.resize(FE,(pw,ph)); H=H if (pw,ph)==(PW,PH) else cv2.resize(H,(pw,ph),interpolation=cv2.INTER_CUBIC); B[Y:Y+ph,X:X+pw]=(B[Y:Y+ph,X:X+pw]*(1-w)+H*w+.5).clip(0,255).astype(np.uint8)
            O[f]=tidy(B); D[f]=1; k+=1
            if k%20==1: print(f'part {part}: frame {f}, {(time.time()-t0)/k:.1f} s per frame here',flush=True)
        O.flush(); D.flush()
RIG=[33,133,362,263,168,6,197,195,5,4,1,10,151,9,8,107,336,70,300,109,338,67,297,103,332,127,356,234,454]      # face points that do not move when he speaks
def simi(s,t):
    ms,mt=s.mean(0),t.mean(0); a=(s-ms)@np.array([1,1j]); b=(t-mt)@np.array([1,1j]); z=(np.conj(a)@b)/(np.conj(a)@a); return np.array([[z.real,-z.imag,mt[0]-(z.real*ms[0]-z.imag*ms[1])],[z.imag,z.real,mt[1]-(z.imag*ms[0]+z.real*ms[1])]])
def same_pose(R):
    """the hair of one person has one shape. Each head is laid over the heads with the nearest pose that stood somewhere else in the room; what is not hair in most of them is cut off, a hole in dark hair is filled"""
    import mediapipe as mp; from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as Q; from scipy.ndimage import gaussian_filter1d
    O=np.memmap(FN,np.uint8,'r+',shape=S); D=np.memmap(DN,np.uint8,'r+',shape=(N,)); FR=[f for a,b in R for f in range(a,b+1)]
    if not any(D[f]==1 for f in FR): return
    CW,CH=620,640; cl=Classes(); det=Q.FaceLandmarker.create_from_options(Q.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path=cfg.P('models','face_landmarker.task')),num_faces=1)); L={}
    for a,b in R:
        T=head_track(cl,a,b); V.set(1,a)
        for f in range(a,b+1):
            im=V.read()[1]
            if T is None: continue
            hx,ty,hw=T[f-a]; n=int(hw*2.6); x,y=int(np.clip(hx-n/2,0,max(0,BW-n))),int(np.clip(ty-n*.2,0,max(0,BH-n))); c=im[y:y+n,x:x+n]; r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB).copy()))
            if r.face_landmarks: q=r.face_landmarks[0]; L[f]=np.array([(q[i].x*c.shape[1]+x,q[i].y*c.shape[0]+y) for i in RIG])
    F_=[f for f in FR if f in L]
    if len(F_)<40: print('too few frames with a visible face for the comparison of heads: skipped'); return
    X=np.stack([L[f] for f in F_]); cut=[0]+[i for i in range(1,len(F_)) if F_[i]!=F_[i-1]+1 or any(F_[i]==a for a,_ in R)]+[len(F_)]
    for a,b in zip(cut,cut[1:]): X[a:b]=gaussian_filter1d(X[a:b],.8,axis=0,mode='nearest')
    size=np.hypot(*(X[:,-1]-X[:,-2]).T).mean()                          # turned heads come out narrower, so the scale is taken from the whole take
    mean=X[np.argmax(np.hypot(*(X[:,-1]-X[:,-2]).T))]; mean=(mean-mean.mean(0))*305/size
    for _ in range(4): q=[simi(x,mean) for x in X]; m2=np.stack([x@m[:,:2].T+m[:,2] for x,m in zip(X,q)]).mean(0); m2-=m2.mean(0); mean=m2*np.sqrt((mean**2).sum()/(m2**2).sum())
    mean=mean+np.array([CW/2,CH*.52]); M=[simi(x,mean) for x in X]; Y=np.stack([x@m[:,:2].T+m[:,2] for x,m in zip(X,M)]); C8=np.stack([cv2.warpAffine(np.array(O[f]),m,(CW,CH)) for f,m in zip(F_,M)]); pos=np.stack([cv2.invertAffineTransform(m)@np.array([CW/2,CH/2,1.]) for m in M]); far=7*size/305
    el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); yy=np.arange(CH,dtype=np.float32)[:,None]; TOPW=np.clip((CH*.60-yy)/60,0,1); r=40; ed=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/r,0,1); WN=(ed(CH)[:,None]*ed(CW)[None]).astype(np.float32)*np.clip((500-yy)/60,0,1); few=0
    for i,f in enumerate(F_):
        V.get(1)!=f and V.set(1,f); im=V.read()[1]
        if D[f]!=1: continue
        e=np.sqrt(((Y-Y[i])**2).sum(2).mean(1)); pick=[]
        for j in np.argsort(e):
            if e[j]>4.5 and len(pick)>=9 or e[j]>7: break
            if all(np.hypot(*(pos[j]-pos[k]))>far for k in pick): pick.append(j)
            if len(pick)==21: break
        if len(pick)<7: few+=1; continue                             # he hardly moves: nothing to compare with
        c=cv2.GaussianBlur(np.median(C8[pick],0).astype(np.float32),(0,0),.8); z=2*int(round(1.5+max(0,e[pick].mean()-1.5)*1.2))+1; hi=cv2.GaussianBlur(cv2.dilate(c,el(z)),(0,0),1.); hi=hi*TOPW+cv2.GaussianBlur(cv2.dilate(c,el(17)),(0,0),2.)*(1-TOPW)
        dark=np.clip((70-cv2.GaussianBlur(cv2.warpAffine(im,M[i],(CW,CH)),(0,0),1.5).max(2).astype(np.float32))/20,0,1); lo=cv2.GaussianBlur(cv2.erode(c,el(19)),(0,0),1.)*TOPW*dark; a=C8[i].astype(np.float32)
        d=cv2.warpAffine((np.clip(a,lo,np.maximum(hi,lo))-a)*WN,M[i],(BW,BH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); y=np.where(np.abs(d).max(1)>0)[0]
        if len(y): O[f,y[0]:y[-1]+1]=np.clip(O[f,y[0]:y[-1]+1]+d[y[0]:y[-1]+1]+.5,0,255).astype(np.uint8)
    O.flush(); print(f'compared {len(F_)-few} of {len(FR)} heads with others of the same pose',flush=True)
def steady(R):
    O=np.memmap(FN,np.uint8,'r+',shape=S); D=np.memmap(DN,np.uint8,'r+',shape=(N,)); cv2.setNumThreads(os.cpu_count()); qs=(BW//3,BH//3); F=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); up=lambda z:cv2.resize(z,(BW,BH),interpolation=cv2.INTER_LINEAR)
    def warp(z,fl): g=up(fl)*3; return cv2.remap(z,xx+g[...,0],yy+g[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for a,b in R:
        if (D[a:b+1]==2).all(): continue
        V.set(1,a); G=[cv2.cvtColor(cv2.resize(V.read()[1],qs,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for _ in range(a,b+1)]; prev=None
        for f in range(a,b+1):
            c=np.array(O[f])
            if D[f]==1:
                i=f-a; acc=c.astype(np.float32)*2; w=np.full(c.shape,2,np.float32); g0=up(G[i]).astype(np.float32)
                for j,z in((i-1,prev),(i+1,np.array(O[f+1]) if f<b else None)):
                    if z is None: continue
                    fl=F.calc(G[i],G[j],None); r=np.clip(1.3-cv2.blur(np.abs(warp(up(G[j]),fl).astype(np.float32)-g0),(9,9))/14,0,1); acc+=warp(z,fl)*r; w+=r      # a neighbour only counts where the motion was followed well
                O[f]=(acc/w+.5).astype(np.uint8); D[f]=2
            prev=c
        O.flush(); D.flush()
def shown():
    """the presenter frames that scenes.py uses, found by drawing every fifth frame and the frames around each cut"""
    import timeline as Z,engine; B=engine.BS(); g=B.get; hit=set(); B.get=lambda f:(hit.add(int(f)),g(f))[1]; T=set(range(0,Z.NF,5))
    for c in Z.CUTS: T|=set(range(max(0,c[0]-12),min(Z.NF,c[0]+16),2))
    seen=set()
    for f in sorted(T): hit.clear(); Z.frame(f); seen|=hit
    keep=set()
    for x in TL+([dict(f0=TL[-1]['f0']+TL[-1]['n'],n=N-TL[-1]['f0']-TL[-1]['n'])] if N>TL[-1]['f0']+TL[-1]['n'] else []):
        a,b=x['f0'],x['f0']+x['n']-1; s=sorted(f for f in seen if a<=f<=b)
        for f in s: keep|=set(range(max(a,f-5),min(b,f+5)+1))
    return keep
def ranges(q):
    cut={x['f0'] for x in TL}; o=[]
    for f in sorted(q):
        if o and f==o[-1][1]+1 and f not in cut: o[-1][1]=f
        else: o.append([f,f])
    return [tuple(x) for x in o]
def store():
    """opens the result files; after an edit of segments.py finished pieces move to their new place"""
    key=lambda x:f"{x['label']}:{x['clip']}:{x['a']}:{x['n']}"; new=dict(size=S,keys={key(x):[x['f0'],x['n']] for x in TL},tail=[str(cfg.TAIL),TL[-1]['f0']+TL[-1]['n']],grade=cfg.GRADE); old=json.load(open(KN)) if os.path.exists(KN) and os.path.exists(FN) else None
    if old and json.loads(json.dumps(new))==old: return
    mv=[]
    if old and old['size'][1:]==list(S[1:]):
        mv=[(old['keys'][k][0],*v) for k,v in new['keys'].items() if k in old['keys']]
        if old['tail'][0]==new['tail'][0]: mv.append((old['tail'][1],new['tail'][1],min(old['size'][0]-old['tail'][1],N-new['tail'][1])))
        os.replace(FN,FN+'.old'); os.replace(DN,DN+'.old'); OO=np.memmap(FN+'.old',np.uint8,'r',shape=tuple(old['size'])); DD=np.memmap(DN+'.old',np.uint8,'r',shape=(old['size'][0],))
    O=np.memmap(FN,np.uint8,'w+',shape=S); D=np.memmap(DN,np.uint8,'w+',shape=(N,))
    for a,b,n in mv:
        for i in range(n):
            if DD[a+i]: O[b+i]=OO[a+i]; D[b+i]=DD[a+i]
    O.flush(); D.flush(); json.dump(new,open(KN,'w')); [os.path.exists(p) and os.remove(p) for p in(FN+'.old',DN+'.old')]
def sheets(R):
    O=np.memmap(FN,np.uint8,'r',shape=S); bg=np.array((colors.parse(cfg.BRAND) if cfg.BRAND else (190,238,28))[::-1],np.float32); cl=Classes(); al=[f for a,b in R for f in range(a,b+1)]; tile=[]; J=[]
    def show(f,x0,y0,w,h,size,t):
        V.set(1,f); c=V.read()[1]; x0,y0=int(np.clip(x0,0,max(0,BW-w))),int(np.clip(y0,0,max(0,BH-h))); c=c[y0:y0+h,x0:x0+w]; k=np.array(O[f][y0:y0+h,x0:x0+w])[...,None]/255.; q=cv2.resize((c*k+bg*(1-k)).astype(np.uint8),size,interpolation=cv2.INTER_AREA); cv2.putText(q,t,(5,20),0,.55,(255,255,255),2,16); return q
    def save(n,I): I+=[I[0]*0]*(-len(I)%7); cv2.imwrite(W_+'/'+n,np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)]),[1,92])
    save('cutout_check.jpg',[show(al[int((i+.5)*len(al)/21)],0,0,BW,BH,(243,432),f'{al[int((i+.5)*len(al)/21)]/cfg.FPS:.2f} s') for i in range(min(21,len(al)))])
    for a,b in R:
        T=head_track(cl,a,b)
        if T is None: continue
        Q=[]
        for f in range(a,b+1): hx,ty,hw=T[f-a]; r=hw*.95; Q.append(cv2.warpAffine(np.array(O[f]),np.float32([[150/r,0,150-hx*150/r],[0,150/r,20-ty*150/r]]),(300,230),flags=cv2.INTER_AREA))
        for i in range(len(Q)): L=[Q[j] for j in range(max(0,i-4),min(len(Q),i+5)) if j!=i]; L and J.append((int((np.abs(Q[i].astype(float)-np.median(np.stack(L),0))>110).sum()),a+i,T[i]))
    J.sort(key=lambda z:-z[0]); used=[]
    for s,f,(hx,ty,hw) in J:
        if len(used)<21 and all(abs(f-g[0])>=4 for g in used): used.append((f,show(f,hx-hw*1.1,ty-hw*.2,int(hw*2.2),int(hw*2.35),(270,288),f'{f/cfg.FPS:.2f} s  {s}')))
    if used: save('cutout_jumps.jpg',[g[1] for g in used])
HEAD=272                          # head width in pixels for which the patch sizes were chosen
if __name__=='__main__':
    P=lambda s:[tuple(int(v) for v in (x.split('-') if '-' in x else (x,x))) for x in s.split(',')]
    if '--part' in A: work(P(opt('--ranges')),*map(int,opt('--part').split('/'))); sys.stdout.flush(); os._exit(0)      # MediaPipe complains when Python closes it
    models(); store()
    if '--frames' in A: q={f for a,b in P(opt('--frames')) for f in range(a,b+1)}
    elif '--all' in A: q=set(range(N))
    else: print('looking up which frames the scenes show ...',flush=True); q=shown()
    R=ranges(f for f in q if 0<=f<N); D=np.memmap(DN,np.uint8,'r+',shape=(N,))
    if '--redo' in A:
        for a,b in R: D[a:b+1]=0
        D.flush()
    todo=sum(int(D[f]==0) for a,b in R for f in range(a,b+1)); mem=int(next(l.split()[1] for l in open('/proc/meminfo') if l.startswith('MemAvailable')))/1e6 if os.path.exists('/proc/meminfo') else 4; n=max(1,min(os.cpu_count() or 1,int(mem//1.6))); print(f'{sum(b-a+1 for a,b in R)} frames in {len(R)} pieces, {todo} to do, {n} at a time',flush=True)
    if todo:
        s=','.join(f'{a}-{b}' for a,b in R); ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'--part',f'{i}/{n}','--ranges',s],env=dict(os.environ,OMP_NUM_THREADS='1',TH=str(max(1,(os.cpu_count() or 1)//n)))) for i in range(n)]
        if any([p.wait() for p in ps]): sys.exit('a part stopped; run the same command again, finished frames are kept')
    print('comparing heads of the same pose ...',flush=True); same_pose(R); print('steadying the edge ...',flush=True); steady(R); sheets(R); print('look at work/cutout_check.jpg and work/cutout_jumps.jpg. Something behind the head still sticks to it: name its place in CLUTTER (config.py) and run again with --redo.',flush=True); os._exit(0)
