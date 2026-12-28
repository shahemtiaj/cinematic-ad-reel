"""Scene building blocks: spoken-word timing, sound cues, captions, presenter placement and ready-made scene pieces.
A scene is a function s_name(d,t,f): paint into the 1080x1920 BGR buffer d for time t (seconds) / frame f.
Build text and sprites once with C(key, lambda: ...); cues registered while building reach sound.py by themselves."""
from engine import *
from engine import _qx,_qy
import json
FPS=cfg.FPS; F_=lambda s:int(round(s*FPS))
# ---------------------------------------------------------------- time
try: WT={a:b for a,b in json.load(open(cfg.WORK+'/words.json'))}
except FileNotFoundError: WT={}
def w(lab,i): return WT[lab][i][1]-.04                 # start of word i of a segment, a hair early so the eye never waits
def ws(lab,*i): return [w(lab,k) for k in i]
SEG_={x['label']:x for x in TL}
def seg(l): return SEG_[l]['f0']                       # first frame of a segment
def lastf(l): s=SEG_[l]; return s['f0']+s['n']-1       # last frame of a segment (clamp f to it so no wrong take flashes at a cut)
def ramp(t,a,b): return clamp((t-a)/(b-a))
def io(t,a,b): return eo((t-a)/(b-a))
_c={}
def C(key,fn):
    if key not in _c: _c[key]=fn()
    return _c[key]
# ---------------------------------------------------------------- sound cues
EV=[]                                                  # (kind, time, gain); kinds are listed in sound.py
def ev(k,t,g=1.): EV.append((k,t,g))
def cap(*a,snd=1.,tuck=True,**k):
    """Cap with a pop on every word. The small upper line settles into a pocket of the big word by itself; tuck=False leaves it on its side"""
    c=Cap(*a,**k)
    if c.a: [ev('pop',h,.8*snd) for h in c.a.hits]
    if c.b:
        if c.b.mode=='char': ev('type',c.b.t0,snd*min(1,len(c.b.hits)/8)); ev('pop2',c.b.t0,.9*snd)
        else: [ev('pop2',h,snd) for h in c.b.hits]
    if c.c: [ev('pop',h,.7*snd) for h in c.c.hits]
    if tuck and c.a and c.b and not c.b.box: c.a=pocket(c.b,c.a)
    return c
def tx(*a,snd=1.,**k):
    """Tx with a pop on every word"""
    c=Tx(*a,**k)
    if c.mode=='char': ev('type',c.t0,snd*min(1,len(c.hits)/8)); ev('pop2',c.t0,.9*snd)
    else: [ev('pop' if c.style in('ink','w','wp') else 'pop2',h,.85*snd) for h in c.hits]
    return c
# ---------------------------------------------------------------- safe zone: everything readable stays inside cfg.SAFE, in every scene
TOP=cfg.SAFE[1]+17; BOT=cfg.SAFE[3]-12; SX0,SX1=cfg.SAFE[0],cfg.SAFE[2]          # first and last usable height, left and right edge
def base(d,items,op=.92,**k):
    """dark band behind a caption block over footage. Follows the measured top of the text; the picture stays visible above and, dimmed, below"""
    veil(d,min(z.ink()[0] for z in items),op,**k)
# ---------------------------------------------------------------- footage, photos, logos
PH=lambda n:C('ph_'+n,lambda:Photo(n))
CL=lambda n,off=4:C('cl_'+n,lambda:Clip(n,off))
def foot(d,n,f,f0,t,a,b,z0=1.0,z1=1.07,off=4,dx=0,dy=0):
    """footage with a slow push from second a to b. dx, dy move the subject (dy=-120: up, clear of a caption); the zoom grows by itself so no edge shows"""
    c=max(1,(1+2*max(abs(dx)/1080,abs(dy)/1920))/min(z0,z1)); CL(n,off).draw(d,f-f0,c*lerp(z0,z1,ramp(t,a,b)),dx=dx,dy=dy)
def lgo(n,h): return C(('lg',n,h),lambda:load(cfg.LOGOS+'/'+n+'.png',h=h))                              # official tool logo at a height
def pop(sp,d,x,y,t,t0,op=1.):
    """logo or picture that pops in"""
    q=(t-t0)/.26
    if q>0: sp.draw(d,x,y,.7+.3*back(q,1.6) if q<1 else 1,0,clamp(q*4)*op)
def inklogo(w_,ink=INKC):
    """the brand logo with its coloured parts turned to ink, for a brand-coloured background"""
    im=np.array(Image.open(cfg.LOGO).convert('RGBA')); ys=np.where(im[...,3].max(1)>3)[0]; xs=np.where(im[...,3].max(0)>3)[0]; im=im[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].astype(np.float32)
    o=np.clip((im[...,:3].max(2)-im[...,:3].min(2))/200,0,1)[...,None]; im[...,:3]=im[...,:3]*(1-o)+np.array(ink,np.float32)*o; p=premul(im.astype(np.uint8)); k=w_/p.shape[1]
    return Sprite(np.ascontiguousarray(cv2.resize(p,(w_,round(p.shape[0]*k)),interpolation=cv2.INTER_AREA)))
def logo(d,y,q,w_=430):
    if q>0: C(('lgw',w_),lambda:inklogo(w_)).draw(d,540,y-(1-eo(q))*40,1,0,clamp(q*2))
# ---------------------------------------------------------------- hook: a bolt of light re-lights the presenter's room
_bn=np.random.default_rng(11).normal(0,1,(6,60)).astype(np.float32)
def bolt_y(x,t,T=.52):
    e=ramp(t,.0,T); y=lerp(1750,-520,e**.92)+(x-540)*lerp(-.05,.62,e); n=0
    for i,(sc,a) in enumerate(((60,34),(170,60),(23,13))):
        ph=int(t*30)//2; r=_bn[(i+ph)%6]; n=n+np.interp(x/sc+3,np.arange(60),r)*a
    return y+n
def relight(d,t,f,z,fy=.47,px=0,before='raw',after='cool'):
    """t counts from the first frame of the video. Above the line the raw room, below it the graded one. Returns the Face; call F.person(d) after drawing what belongs behind him."""
    xs=np.arange(QW)*4+2.; yl=bolt_y(xs,t)/4 if t<.6 else np.full(QW,-300.); dist=_qy-yl[None]; mk=sst(dist,-3,5)[...,None]
    def liq(q):
        if t>.6: return q
        a=np.exp(-(dist/42)**2)*16; mx=(_qx+a*np.sin(_qy/9+t*30)).astype(np.float32); my=(_qy+a*np.cos(_qx/11-t*26)).astype(np.float32); return cv2.remap(q,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    F=Face(d,f,z,fy,before,px=px,mix=(mk,after),bgfx=liq,pix=ramp(t,.2,.5))
    if t<.6:
        a=np.zeros((H//2,W//2),np.uint8); x=np.arange(-20,W+20,18.); y=bolt_y(x,t); P=np.stack([x/2,y/2],1)
        for i in range(len(P)-1): cv2.line(a,(int(P[i][0]*8),int(P[i][1]*8)),(int(P[i+1][0]*8),int(P[i+1][1]*8)),255,int(4+7*abs(math.sin(i*.35+t*9))),cv2.LINE_AA,3)
        g=cv2.GaussianBlur(a,(0,0),12); lay=np.clip(a[...,None].astype(np.float32)*np.array((250,250,250))/255+g[...,None]*2.4*np.array((255,190,140))/255,0,255).astype(np.uint8); L.screen(d,np.ascontiguousarray(cv2.resize(lay,(W,H))),W*H*3)
    C('bolt_cue',lambda:ev('bolt',0.))
    return F
# ---------------------------------------------------------------- the presenter
def face(d,t,lab,z0,z1,fy=.47,look='cool',px=0,pix=0,top=.6,bot=0,behind=None):
    """plain presenter shot: slow push over his whole segment, shade for a caption at the top. behind=lambda F: ... paints between room and person"""
    a=seg(lab)/FPS; b=lastf(lab)/FPS; f=min(F_(t),lastf(lab)); F=Face(d,f,lerp(z0,z1,ramp(t,a,b)),fy,look,px=px,pix=pix)
    if behind: behind(F)
    F.person(d); shade(d,top=top,th=.38)
    if bot: shade(d,bot=bot,bh=.42)
    return F
def sil(F,d,t,t0,c=OR):
    """silhouette strobe: for ten frames the cut-out flickers to a solid brand colour. True while solid."""
    k=int(round((t-t0)*30))
    if 0<=k<len(SIL) and SIL[k]: F.solid(d,c); return True
def drop(d,F):
    """soft contact shadow of the presenter on a flat poster"""
    g=cv2.GaussianBlur(cv2.resize(F.mm,(QW,QH),interpolation=cv2.INTER_AREA),(0,0),7); g=cv2.warpAffine(g,np.float32([[1,0,0],[0,1,5]]),(QW,QH)); L.fillm(d,np.ascontiguousarray(cv2.resize(g,(W,H))),W*H,0,26,110,62)
def pface(d,f,z,top,lab,dy=0,skip=44,cx=540):
    """presenter with his hair line at y=top and his head centred on x=540 (medians over the segment, so he never jitters). z grows by itself when the footage would end above the bottom of the frame"""
    def med():
        B_=BS(); a=seg(lab); b=lastf(lab)+1; T_=[];X=[]
        for i in range(min(a+skip,b-2),b,6): m=B_.M[i]>128; q=int(np.argmax(m.sum(1)>24)); c=m[q+60:q+200].sum(0); T_.append(q); X.append((np.arange(720)*c).sum()/max(1,c.sum()))
        im=B_.get(a); return float(np.median(X))*im.shape[1]/720,float(np.median(T_))*im.shape[1]/720,im.shape[1],im.shape[0]
    hx,ty,ww,hh=C(('med',lab),med); z=max(z,(H+6-top)/(hh-ty)*ww/W/1.19); fx,fy=FACE[SEG_[lab]['clip']]; k=W/ww*z*1.19; y0=clamp(fy*hh-.6*H/k,0,hh-H/k); x0=fx*ww-540/k; F=Face(d,f,z,.60,'cool',px=cx-(hx-x0)*k or .01,ky=top-(ty-y0)*k+dy); return F
def heads(lab):
    """head centre and hair line of the presenter for every frame of a segment, smoothed (matte pixels, 720 wide)"""
    def mk():
        from scipy.ndimage import gaussian_filter1d
        M=BS().M; a,b=seg(lab),lastf(lab); o=[]
        for f in range(a,b+1):
            m=M[f]>128; top=int(np.argmax(m.sum(1)>24)); h=m[top:top+230]; cols=h[60:200].sum(0); o.append(((np.arange(720)*cols).sum()/max(1,cols.sum()),top))
        return a,gaussian_filter1d(np.array(o,float),7,axis=0,mode='nearest')
    return C(('heads',lab),mk)
def squareface(d,f,lab,size,cx,cy,q,z=1.13,fy=.45,wide=780,headroom=.13,look='cool'):
    """the full shot (q=0) shrinks into a square (q=1) with the head centred in it. Paint stage() first. Returns the square's box."""
    fi=min(f,lastf(lab)); b=np.empty((H,W,3),np.uint8); F=Face(b,fi,z,fy,look); F.person(b); shade(b,top=.6*(1-q),th=.38)
    cw=int(lerp(W,size,q)); ch=int(lerp(H,size,q)); y_=int(lerp(960,cy,q)); a0,hh=heads(lab); hx,ty=hh[fi-a0]; k2=BS().get(fi).shape[1]/720*F.k; hx=hx*k2-F.x0*F.k; ty=ty*k2-F.y0*F.k
    sw=lerp(W,wide,q); sh=sw*ch/cw; x0=lerp(540,hx,q)-sw/2; y0=lerp(0,ty-sh*headroom,q); im=cv2.warpAffine(b,np.float32([[cw/sw,0,-x0*cw/sw],[0,ch/sh,-y0*ch/sh]]),(cw,ch),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return paste(d,im,lerp(540,cx,q),y_)
def paste(d,im,cx,cy):
    ch,cw=im.shape[:2]; X0,Y0=int(cx)-cw//2,int(cy)-ch//2; ya,yb=max(0,Y0),min(H,Y0+ch); xa,xb=max(0,X0),min(W,X0+cw); d[ya:yb,xa:xb]=im[ya-Y0:yb-Y0,xa-X0:xb-X0]; return X0,Y0,X0+cw,Y0+ch
def crop_square(im,c,size,z=1.,blur=0.):
    """square crop of a picture. c=(centre x, centre y, width) in its pixels"""
    r=c[2]/2/z; k=size/2/r; o=cv2.warpAffine(im,np.float32([[k,0,size/2-c[0]*k],[0,k,size/2-c[1]*k]]),(size,size),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); return cv2.GaussianBlur(o,(0,0),blur) if blur>.8 else o
def guides(d,cx,cy,size,g,col=BR):
    """thin crop guides that run past a square's edges"""
    if g<=0: return
    e=eo(g); xl,xr,yt,yb=cx-size//2,cx+size//2,cy-size//2,cy+size//2
    for p,q in(((xl,yt-34*e),(xl,yb+600*e)),((xr,yt-34*e),(xr,yb+600*e)),((xl-130*e,yt),(xr+130*e,yt)),((xl-130*e,yb),(xr+130*e,yb))): cv2.line(d,(int(p[0]),int(p[1])),(int(q[0]),int(q[1])),col,2,cv2.LINE_AA)
def loop(d,t,t0,cx,cy,rx,ry,col=BR):
    """a continuous line in the shape of an infinity loop, travelling behind the presenter (CI/CD, automation, repeat)"""
    e=ramp(t,t0,t0+1.0); a=np.zeros((H//2,W//2),np.uint8); hd=np.zeros_like(a); n=160
    def P(u): u=-math.pi/2+u*2*math.pi; s,c=math.sin(u),math.cos(u); k=1+s*s; return cx+rx*c/k,cy+ry*2*s*c/k
    m=int(n*eio(e)); pts=[P(i/n) for i in range(m+1)]
    for i in range(m): cv2.line(a,tuple(int(v*8) for v in pts[i]),tuple(int(v*8) for v in pts[i+1]),255,5,cv2.LINE_AA,4)
    u0=eio(e)+max(0,t-t0-1.0)*.55
    for i in range(34): p,q=P(u0-i/n),P(u0-(i+1)/n); cv2.line(hd,tuple(int(v*8) for v in p),tuple(int(v*8) for v in q),int(255*(1-i/34)),7,cv2.LINE_AA,4)
    if m<1: return
    L.fillm(d,np.ascontiguousarray(cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)),W*H,*col,256); L.fillm(d,np.ascontiguousarray(cv2.resize(hd,(W,H),interpolation=cv2.INTER_LINEAR)),W*H,255,255,255,256)
# ---------------------------------------------------------------- flat brand poster
def _ht():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); c=16.; a=math.radians(28); u=(x*math.cos(a)+y*math.sin(a)); v=(-x*math.sin(a)+y*math.cos(a)); r=np.hypot((u%c)-c/2,(v%c)-c/2); R=np.clip((y-620)/1300,0,1)**1.2*c*.62; m=np.clip((R-r)+.5,0,1); return np.ascontiguousarray((m*255).astype(np.uint8))
def poster(d): d[:]=BR; L.fillm(d,C('ht',_ht),W*H,*bgr(mixc(OR,(0,0,0),.12)),256)      # flat colour with a halftone that grows downwards
def lockup(k,y,l1,l2,ta,tb,wd=984,gap=34,style='fs'):
    """two lines set to the same full width. Returns (line1, line2)"""
    def mk(): a=tx(l1,'S',400,540,y,'c',style,'word',ta,maxw=wd); s=fit(l2,'S',wd,400); return a,tx(l2,'S',400,540,y+s*.70*LK+gap,'c',style,'word',tb,maxw=wd)
    return C(k,mk)
# ---------------------------------------------------------------- line spacing measured from letter to letter
_KE={}
def lmask(z):
    """the letters of a line exactly where they are painted, on an empty frame"""
    F_=font(z.f,z.size); im=Image.new('L',(W,H+800),0); F_.text(im,(z.x,z.y+400),z.t); return np.asarray(im)>90
def _lines(z): return [x for x in((z.a,z.b,z.c) if isinstance(z,Cap) else (z,)) if x]
def bmask(z):
    m=lmask(_lines(z)[0])
    for x in _lines(z)[1:]: m=m|lmask(x)
    for x in _lines(z):
        if x.box: p=BOXPAD+BOXTH; y0,y1=x.ink(); m=m.copy(); m[int(y0)+400:int(y1)+400,max(0,int(x.bb[0]-p)):int(x.bb[2]+p)]=True
    return m
def near(fix,mov,gap,below):
    """slides the block mov towards fix (from below or from above) until the nearest letters are gap apart. A tail or hook at the other end of the line no longer keeps them away from each other"""
    if gap not in _KE: _KE[gap]=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*gap-1,2*gap-1))
    m=cv2.dilate(bmask(fix).astype(np.uint8),_KE[gap])>0; n=bmask(mov); ys=np.where(n.any(1))[0]; a=ys[0]; n=n[a:ys[-1]+1]; k=len(n); my=np.where(m.any(1))[0]; st=-1 if below else 1; y=my[-1]+2 if below else my[0]-2-k
    while 0<=y+st and y+st+k<=len(m) and not (m[y+st:y+st+k]&n).any(): y+=st
    return mov.shift(y-a)
def pocket(b,a,smin=None,zone=None,gap=14):
    """Drops the small line a into the empty pocket between the tall strokes of the big line b (ি ী ট ঠ জি র্ stand above the top bar, the space between them is free), as low as the letters allow.
    It may shrink to smin (.62 of its size) to fit in. zone=(0,.5) keeps it over the left half of b, for two words in two pockets. Without a real pocket (flat top, capitals) it stays at its side of b, tucked close.
    Returns the placed line; use the returned one."""
    k=2*gap+1; B=cv2.dilate(lmask(b).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))>0; top=np.where(B.any(0),B.argmax(0),10**6); wb=b.bb[2]-b.bb[0]; xa,xb=int(b.bb[0]+wb*(zone or (0,1))[0]),int(b.bb[0]+wb*(zone or (0,1))[1]); R=[]
    def fall(sz):
        q=Tx(a.t,a.f,sz,540,960,'c',a.style,'word',-9); m=lmask(q); xs=np.where(m.any(0))[0]; x0,n=xs[0],xs[-1]+1-xs[0]; m=m[:,x0:x0+n]; bot=np.where(m.any(0),len(m)-1-m[::-1].argmax(0),-10**6); return q,x0,n,bot
    for sz in range(int(a.size),int(smin or a.size*.62)-1,-3):
        q,x0,n,bot=fall(sz)
        if xa+n>xb: continue
        X=np.arange(xa,xb-n+1,3); dy=np.array([(top[x:x+n]-bot).min()-1 for x in X]); d=dy.max(); ok=X[dy>=d-2]; g=max(np.split(ok,np.where(np.diff(ok)>3)[0]+1),key=len); R.append((sz,q.bb[3]+d,q.x+g[len(g)//2]-x0,960+d))
    if not R: return near(b,a,22,False)
    low=max(r[1] for r in R); sz,_,x,y=next(r for r in R if r[1]>=low-12)
    if zone is None:                                            # is it worth leaving its side?
        near(b,a,22,False)
        if low-a.bb[3]<max(14,.05*b.size): return a
    return Tx(a.t,a.f,sz,x,y,'l',a.style,a.mode,[u[1] for u in a.units],tout=a.tout)
def pockets(b,words):
    """several small words over one big line, each in a pocket of its own: pockets(big,[('৫টা',t1,(0,.46)),('সিনেমাটিক',t2,(.5,1))]) -> list of lines. zone = the part of the big line it belongs to"""
    return [pocket(b,tx(w_,'T',118,540,b.y,'c','w','word',t_),zone=z,smin=70) for w_,t_,z in words]
def tight(c,gap=22):
    """cap() with its small lines moved to the letters they stand next to, the upper one down into a pocket of the big word"""
    if c.b and not c.b.box:
        if c.a: c.a=pocket(c.b,c.a)
        if c.c: near(c.b,c.c,gap,True)
    return c
def snug(items,bottom=None,top=None,gap=24):
    """stacks blocks letter-tight, then stands the stack on bottom or hangs it from top"""
    items=[tight(z) if isinstance(z,Cap) else z for z in items]
    for u,v in zip(items,items[1:]): near(u,v,gap,True)
    I=[z.ink() for z in items]; m=(bottom-max(b for _,b in I)) if bottom is not None else (top-min(a for a,_ in I))
    return [z.shift(m) for z in items]
# ---------------------------------------------------------------- lines, tapes, splits
def polygraph(d,P,q,col=BR,th=20):
    """a growing line with an arrow head, painted straight on the footage. P: points, q: 0..1 of its length"""
    P=np.array(P,np.float32); S_=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]); l=S_[-1]*q; n=int(np.searchsorted(S_,l))
    if q<=.01: return
    u=(l-S_[n-1])/max(1e-3,S_[n]-S_[n-1]) if n<len(S_) else 1; e=P[n-1]+(P[min(n,len(P)-1)]-P[n-1])*u; pts=np.vstack([P[:n],e])
    cv2.polylines(d,[(pts*16).astype(np.int32)],False,col,th,cv2.LINE_AA,4); dr=e-pts[-2] if np.hypot(*(e-pts[-2]))>2 or len(pts)<3 else pts[-2]-pts[-3]; dr=dr/max(1e-6,np.hypot(*dr)); nr=np.array([-dr[1],dr[0]]); cv2.fillPoly(d,[(np.array([e+dr*62,e+nr*44-dr*14,e-nr*44-dr*14])*16).astype(np.int32)],col,cv2.LINE_AA,4)
def half(d,im,y0,y1,z,cy,dx=0):
    """a picture filling the band y0..y1 of the frame; cy = which height of the picture sits in the middle"""
    h_=y1-y0
    if h_<=0: return
    k=max(W/im.shape[1],h_/im.shape[0])*z; d[y0:y1]=cv2.warpAffine(im,np.float32([[k,0,540-im.shape[1]*k/2+dx],[0,k,h_/2-im.shape[0]*cy*k]]),(W,h_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(16,14,14))
def bandshade(d,y0,y1,bot=.88,top=0.):
    """darken the lower part (and optionally the top 300 px) of a band so a caption reads on it"""
    n=y1-y0
    if n<=0: return
    a=np.clip((np.arange(n)/n-.38)/.55,0,1)**.9*bot
    if top: a=np.maximum(a,np.clip(1-np.arange(n)/300,0,1)*top)
    d[y0:y1]=(d[y0:y1]*(1-a[:,None,None])+np.array((14,9,8))*a[:,None,None]).astype(np.uint8)
def tape(x,h=216,wd=1300,c=(214,16,44)):
    """a full-width tape carrying the Tx x; slap it on with .draw(d, 540+(1-eo(q))*-900, y, 1, -4)"""
    b=np.zeros((h,wd,3),np.uint8); b[:]=c[::-1]; tmp=np.zeros((H,W,3),np.uint8); tmp[:]=c[::-1]; x.y=0; x.draw(tmp,9,dy=960+x.size*.285); b[:,(wd-W)//2:(wd-W)//2+W]=tmp[960-h//2:960+h//2]; return Sprite(np.dstack([b,np.full((h,wd),255,np.uint8)]))
def band(d,y0,y1,q,col=INKB):
    """solid band that wipes in from the left"""
    if q>0: d[int(y0):int(y1),:int(W*eio(q))]=col
def sub_sel(d,t,k,txt,t0,cx,y,wd=None,size=64,s0=.28,sd=.34):
    """line of text that gets highlighted by a selection sweep. s0: delay of the sweep, sd: its length; shorten both near a cut so it is finished in time."""
    A=C(k,lambda:(Tx(txt,'S',size,cx,y,'c','ink','word',[t0+.07*i for i in range(6)],maxw=wd),Tx(txt,'S',size,cx,y,'c','wh','word',-9,maxw=wd),ev('swipe',t0+s0,.8),[ev('pop',t0+.07*i,.6) for i in range(len(txt.split(' ')))])); T_=A[0]; x0,x1=int(T_.bb[0]-22),int(T_.bb[2]+22); y0,y1=int(y-T_.size*.84),int(y+T_.size*.34); q=eio(ramp(t,t0+s0,t0+s0+sd)); T_.draw(d,t)
    if q>0: xe=int(lerp(x0,x1,q)); d[y0:y1,x0:xe]=BR; b=d.copy(); A[1].draw(b,9); d[y0:y1,x0:xe]=b[y0:y1,x0:xe]
# ---------------------------------------------------------------- lists and grids that stay typographic
def topic_list(d,t,key,rows,y0=None,rh=None,lm=76,lp=34,snd=True,top=None):
    """rows: (text, logo name or None, time). One size for all rows, side margins, hairlines, a brand bar only on the row being spoken. Fills the safe zone from top to bottom unless y0 and rh are given."""
    y0=TOP if y0 is None else y0; rh=rh or min(236,(BOT+4-y0)//len(rows)); top=top or rh*.9
    sz=C((key,'sz'),lambda:min(fit(n,'S',W-2*(lm+lp)-(130 if l else 0),int(top)) for n,l,_ in rows))
    B=C(key,lambda:[(Tx(n,'S',sz,lm+lp,y0+rh*i+rh//2+int(sz*.337),'l','wh','word',[t0+.09*j for j in range(len(n.split(' ')))]),t0,l,snd and ev('swipe',t0-.02,1),snd and [ev('pop2',t0+.09*j,.9) for j in range(len(n.split(' ')))]) for i,(n,l,t0) in enumerate(rows)])
    for i,b in enumerate(B):
        t0=b[1]-.05; q=eo((t-t0)/.24,4)
        if q<=0: break
        y=y0+rh*i; nx=B[i+1][1]-.05 if i+1<len(B) else 99; o=eio(ramp(t,nx,nx+.22)); xa,xb=int(lerp(lm,W-lm,o)),int(lerp(lm,W-lm,q))
        if xb>xa: d[y:y+rh,xa:xb]=BR
        d[y+rh-2:y+rh+1,lm:int(lerp(lm,W-lm,q))]=(150,148,150); b[0].draw(d,t)
        if b[2]: pop(lgo_fit(b[2],int(min(104,rh*.6))),d,W-lm-lp-52,y+rh//2,t,b[1]+.12)
def lgo_fit(n,box):
    """logo scaled to fit a box (width,height) or a square"""
    bw,bh=box if isinstance(box,tuple) else (box,box)
    def mk(): s=load(cfg.LOGOS+'/'+n+'.png'); return load(cfg.LOGOS+'/'+n+'.png',**({'w':bw} if s.w/s.h>bw/bh else {'h':bh}))
    return C(('lf',n,box),mk)
def logo_grid(d,t,key,items,t0,y0=622,cols=3,cell=(320,310),x0=60,box=(190,136),col=(196,199,203)):
    """items: (name, logo). Hairline grid with equal cells; use on stage()"""
    cw,ch=cell; nr=-(-len(items)//cols); g=eo(ramp(t,t0,t0+.4)); C((key,'c'),lambda:[ev('tick',t0+.10+i*.05,.8) for i in range(len(items))])
    for i in range(cols+1): cv2.line(d,(x0+i*cw,y0),(x0+i*cw,y0+int(nr*ch*g)),col,2)
    for i in range(nr+1): cv2.line(d,(x0,y0+i*ch),(x0+int(cols*cw*g),y0+i*ch),col,2)
    for i,(n,l) in enumerate(items): cx=x0+cw//2+(i%cols)*cw; cy=y0+(i//cols)*ch; ti=t0+.10+i*.05; pop(lgo_fit(l,box),d,cx,cy+134,t,ti); C((key,i),lambda:Tx(n,'S',62,cx,cy+272,'c','ink','word',ti+.06,maxw=cw-40)).draw(d,t)
def cells(d,t,key,rows,y0,y1,t0,cw=None,col=(196,199,203)):
    """short names in cells of one size, for example certificates. rows: [[(text,time),...],...]; a shorter row is centred under the longer one (3 above, 2 below).
    The cell being spoken is filled with the brand colour. Use on stage(). t0: when the lines draw themselves"""
    nc=max(map(len,rows)); cw=cw or int((SX1-SX0-2)//nc); ch=int((y1-y0)//len(rows)); g=eo(ramp(t,t0,t0+.4)); L_=[(n,ti,540-len(r)*cw//2+i*cw,y0+j*ch) for j,r in enumerate(rows) for i,(n,ti) in enumerate(r)]; T_=[x[1] for x in L_]
    sz=C((key,'sz'),lambda:min(fit(n,'S',cw-70,int(ch*1.02)) for n,_,_,_ in L_)); C((key,'ev'),lambda:[(ev('swipe',a-.03,.9),ev('pop2',a,.9)) for a in T_])
    for i,(n,a,x,y) in enumerate(L_):
        q=eo((t-a+.03)/.22,4); nx=T_[i+1]-.03 if i+1<len(T_) else 99; o=eio(ramp(t,nx,nx+.20)); xa,xb=int(lerp(x,x+cw,o)),int(lerp(x,x+cw,q))
        if q>0 and xb>xa: d[y:y+ch,xa:xb]=BR
        S_=C((key,i),lambda:[(lambda z:z.shift(y+ch/2-sum(z.ink())/2))(Tx(n,'S',sz,x+cw//2,0,'c',c,'word',b)) for c,b in(('wh',a),('ink',-9))])
        if q<=0: S_[1].draw(d,t,op=.17*ramp(t,t0+.18+.04*i,t0+.38+.04*i))
        elif o<=0: S_[0].draw(d,t)
        else: S_[1].draw(d,t); (o<1 and S_[0].draw(d,t,op=1-o))
    for _,_,x,y in L_:
        for a,b in(((x,y),(x+cw,y)),((x,y+ch),(x+cw,y+ch)),((x,y),(x,y+ch)),((x+cw,y),(x+cw,y+ch))): cv2.line(d,a,(int(lerp(a[0],b[0],g)),int(lerp(a[1],b[1],g))),col,2)
def buildup(k,lines,strip,y=None,gap=26,pad=28):
    """a product name that grows line by line on its spoken words, over changing footage: lines=[(text,times,style,maxsize,maxwidth),...], strip=(text,times) sits below on a brand bar.
    Returns draw(d,t). Shade the top yourself: shade(d,top=.93,th=.6)"""
    def mk():
        q=settle_top([tx(a,'S',s,540,0,'c',st,'word',ts,maxw=mw) for a,ts,st,s,mw in lines],y or TOP+4,gap); y0=q[-1].ink()[1]+gap+8; l=tx(strip[0],'S',fit(strip[0],'S',SX1-SX0-80,150),540,0,'c','wh','word',strip[1]); l.shift(y0+pad-l.ink()[0]); ev('swipe',l.t0-.04,1); return q,l,(y0,l.ink()[1]+pad)
    q,l,(y0,y1)=C(k,mk)
    def draw(d,t):
        [x.draw(d,t) for x in q]; e=eio(ramp(t,l.t0-.08,l.t0+.20))
        if e>0: d[y0:y1,SX0+10:SX0+10+int((SX1-SX0-20)*e)]=BR; l.draw(d,t)
    return draw
def typed(d,t,key,txt,t0,dur,x,y,size,f='T',style='ink',cursor=True):
    """text typed letter by letter (whole Bangla clusters) with a brand cursor"""
    cl=regex.findall(r'\X',txt); n=int(clamp((t-t0)/dur)*len(cl)); s=''.join(cl[:n]); C((key,'c'),lambda:ev('typing',t0-.02,1))
    if n>0: C((key,n),lambda:Tx(s,f,size,x,y,'l',style,'word',-9)).draw(d,9)
    if cursor and t>=t0: xc=int(x+(tw(s,f,size) if n else 0)+9); cv2.rectangle(d,(xc,int(y-size*.89)),(xc+5,int(y+size*.23)),BR,-1)
# ---------------------------------------------------------------- call to action
def urlbar(d,t,t0,y,dur=.5,h=170,clk=None,x0=cfg.SAFE[0],x1=cfg.SAFE[2],r=1.24,url=cfg.SITE):
    """sharp white address bar; types itself, turns brand colour when it is clicked"""
    q=eio(ramp(t,t0,t0+.22))
    if q<=0: return
    on=clk is not None and t>=clk; xa,xb=int(lerp(540,x0,q)),int(lerp(540,x1,q)); pr=int(8*math.sin(clamp((t-clk)/.2)*math.pi)) if clk is not None else 0
    cv2.rectangle(d,(xa+pr,y-h//2+pr//2),(xb-pr,y+h//2-pr//2),BR if on else (255,255,255),-1); n=int(clamp((t-t0-.16)/dur)*len(url)); S_=C(('us',h),lambda:fit(url,'S',x1-x0-70,h*r)); X=540-tw(url,'S',S_)/2
    if n>0: C(('ut',n,on,h,y),lambda:Tx(url[:n],'S',S_,X,y+S_*.337,'l','wh' if on else 'ink','word',-9)).draw(d,9)
    if n<len(url) and q>=1: x=int(X+(tw(url[:n],'S',S_) if n else 0)+8); cv2.rectangle(d,(x,y-int(h*.33)),(x+9,y+int(h*.33)),BR,-1)
def cursor(d,t,t0,clk,to,frm=(1130,1500),w_=104):
    """hand cursor flies in and presses at clk"""
    if t<=t0: return
    g=eo((t-t0)/.36); pr=math.sin(clamp((t-clk)/.2)*math.pi); C('cursor',lambda:load(cfg.UI+'/cursor.png',w=w_)).draw(d,lerp(frm[0],to[0],g),lerp(frm[1],to[1],g),1-.14*pr,0,clamp((t-t0)*10))
