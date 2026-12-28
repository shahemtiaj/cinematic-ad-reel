"""Frame compositor for vertical reels: sprites, mixed Bangla/Latin captions, presenter cut-out, footage, transitions.
All frames are 1080x1920 BGR uint8. Colours in arguments are RGB unless a comment says BGR."""

import ctypes,numpy as np,cv2,math,os,functools,regex
import config as cfg, colors
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H=1080,1920
L=ctypes.CDLL(cfg.P('fast.so'))
u8=np.ctypeslib.ndpointer(np.uint8,flags='C'); f32=np.ctypeslib.ndpointer(np.float32,flags='C'); I=ctypes.c_int; F=ctypes.c_float
L.over.argtypes=[u8,I,I,u8,I,I,I,I,I]; L.warp.argtypes=[u8,I,I,u8,I,I,f32,I,I,I,I,I]; L.matte.argtypes=[u8,u8,u8,I]
L.fill.argtypes=[u8,I,I,I,I,I]; L.fillm.argtypes=[u8,u8,I,I,I,I,I]; L.scrim.argtypes=[u8,I,I,u8,I,I,I,I]; L.screen.argtypes=[u8,u8,I]; L.addc.argtypes=[u8,u8,I]; L.subc.argtypes=[u8,u8,I,I]

OR=colors.parse(os.environ.get('REEL_BRAND') or cfg.BRAND); INKC=cfg.INK; ONB=colors.on(OR,INKC); RED=cfg.RED; bgr=lambda c:tuple(int(x) for x in c[::-1]); BR=bgr(OR); INKB=bgr(INKC)      # BR, INKB: BGR, for direct painting
mixc=lambda a,b,k:tuple(int(round(x+(y-x)*k)) for x,y in zip(a,b))

clamp=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
def eo(x,p=3): return 1-(1-clamp(x))**p
def ei(x,p=3): return clamp(x)**p
def eio(x): x=clamp(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x,s=1.5): x=clamp(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def lerp(a,b,t): return a+(b-a)*t
def premul(rgba):
    a=rgba[...,3:4].astype(np.uint16); bgr=rgba[...,[2,1,0]].astype(np.uint16)
    return np.ascontiguousarray(np.concatenate([(bgr*a+127)//255,a],-1).astype(np.uint8))
class Sprite:
    def __init__(s,img): s.im=np.ascontiguousarray(img); s.h,s.w=img.shape[:2]; s._b={}
    def blurred(s,r):
        r=int(round(r)); 
        if r<=0: return s,0
        if r not in s._b:
            p=r*2+2; im=cv2.copyMakeBorder(s.im,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0)); s._b[r]=(Sprite(cv2.GaussianBlur(im,(0,0),r)),p)
        return s._b[r]
    def put(s,d,x,y,op=1.,blur=0):
        q,p=s.blurred(blur) if blur>=.7 else (s,0)
        L.over(d,W,H,q.im,q.w,q.h,int(round(x-p)),int(round(y-p)),int(clamp(op)*256))
    def draw(s,d,cx,cy,sc=1.,rot=0.,op=1.,ax=.5,ay=.5,blur=0,persp=None,skew=0.):
        """centre (or anchor ax,ay) at cx,cy"""
        if op<=.003 or sc<=.002: return
        q,p=s.blurred(blur) if blur>=.7 else (s,0)
        a=(s.w*ax+p,s.h*ay+p); 
        if abs(sc-1)<1e-4 and abs(rot)<1e-3 and persp is None and not skew: return L.over(d,W,H,q.im,q.w,q.h,int(round(cx-a[0])),int(round(cy-a[1])),int(clamp(op)*256))
        r=math.radians(rot); c,sn=math.cos(r)*sc,math.sin(r)*sc
        M=np.array([[c,-sn+skew*sc,cx-(c*a[0]+(-sn+skew*sc)*a[1])],[sn,c,cy-(sn*a[0]+c*a[1])],[0,0,1]],np.float64)
        if persp is not None:
            P=np.array([[1,0,0],[0,1,0],[persp[0],persp[1],1]],np.float64); T=np.array([[1,0,cx],[0,1,cy],[0,0,1]],np.float64); M=T@P@np.linalg.inv(T)@M
        s._warp(d,q,M,op)
    def _warp(s,d,q,M,op):
        co=M@np.array([[0,q.w,q.w,0],[0,0,q.h,q.h],[1,1,1,1]],np.float64); co=co[:2]/co[2]
        Hi=np.linalg.inv(M).astype(np.float32).ravel().copy()
        L.warp(d,W,H,q.im,q.w,q.h,Hi,int(co[0].min())-1,int(co[1].min())-1,int(co[0].max())+2,int(co[1].max())+2,int(clamp(op)*256))
def load(path,w=None,h=None,crop=True):
    im=np.array(Image.open(path).convert('RGBA'))
    if crop:
        ys=np.where(im[...,3].max(1)>3)[0]; xs=np.where(im[...,3].max(0)>3)[0]; im=im[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
    p=premul(im)
    if w or h:
        k=(w/p.shape[1]) if w else h/p.shape[0]; p=cv2.resize(p,(max(1,round(p.shape[1]*k)),max(1,round(p.shape[0]*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
        p[...,:3]=np.minimum(p[...,:3],p[...,3:4])
    return Sprite(p)
def shadow_of(sp,blur=26,col=(150,60,15),op=.34,squash=None):
    a=sp.im[...,3]; q=4; p=blur*2; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    s=cv2.resize(a,(a.shape[1]//q,a.shape[0]//q),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),blur/q); s=cv2.resize(s,(a.shape[1],a.shape[0]))
    al=(s*op).astype(np.uint8); o=np.zeros((*al.shape,4),np.uint8); 
    for k,c in enumerate(col[::-1]): o[...,k]=(al.astype(np.uint16)*c//255)
    o[...,3]=al; r=Sprite(o); r.pad=p; return r

# ---------- text
FN={'S':cfg.FONT_S,'T':cfg.FONT_T}
LAT=cfg.FONT_LATIN
def _lk(p):
    """size of the Latin capitals next to a Bangla face, from the measured height of its top bar (tuned by eye: bar .622 of the size, Latin .965). A Latin face other than Bebas Neue is brought to the same capital height"""
    im=Image.new('L',(1600,2000)); ImageDraw.Draw(im).text((300,1300),'ম',font=ImageFont.truetype(p,1000,layout_engine=ImageFont.Layout.RAQM),fill=255,anchor='ls'); r=(np.array(im)>128).sum(1); b=ImageFont.truetype(LAT,1000,layout_engine=ImageFont.Layout.RAQM).getbbox('H',anchor='ls'); return round(.965*(1300-int(np.where(r>r.max()*.8)[0][0]))/622*(1 if abs(b[3]-b[1]-700)<4 else 700/(b[3]-b[1])),3)
LKS={k:cfg.LATIN_SCALE or _lk(p) for k,p in FN.items()}; LK=LKS['S']
_run=regex.compile(r"^-$|[A-Za-z0-9&](?:[A-Za-z0-9 .,/&+:'%()!?\-]*[A-Za-z0-9.!?)%+&\-])?")
class Mix:
    """Bangla in its own face, every Latin run in capitals of the Latin face (Bebas Neue)"""
    def __init__(s,f,sz):
        s.b=ImageFont.truetype(FN[f],sz,layout_engine=ImageFont.Layout.RAQM); s.l=ImageFont.truetype(LAT,max(4,round(sz*LKS[f])),layout_engine=ImageFont.Layout.RAQM); s.tr=sz*.006; s.c={}
    def runs(s,t):
        if t in s.c: return s.c[t]
        o=[];p=0;x=0.
        def add(u,F,lat):
            nonlocal x
            if u: o.append((x,u,F,lat)); x+=F.getlength(u)+(s.tr*len(u) if lat else 0)
        for m in _run.finditer(t): add(t[p:m.start()],s.b,0); add(m.group().upper(),s.l,1); p=m.end()
        add(t[p:],s.b,0); s.c[t]=(o,x); return s.c[t]
    def getlength(s,t): return s.runs(t)[1]
    def at(s,t,i):
        """where character i of the whole line starts, so a single word or letter stands exactly where it does in the finished line"""
        p=0
        for x,u,F,lat in s.runs(t)[0]:
            if i<p+len(u): return x+F.getlength(u[:i-p])+(s.tr*(i-p) if lat else 0)
            p+=len(u)
        return s.runs(t)[1]
    def text(s,im,xy,t):
        d=ImageDraw.Draw(im); X,Y=xy
        for x,u,F,lat in s.runs(t)[0]:
            if lat:
                for i,c in enumerate(u): d.text((X+x+F.getlength(u[:i])+s.tr*i,Y),c,font=F,fill=255,anchor='ls')
            else: d.text((X+x,Y),u,font=F,fill=255,anchor='ls')
def islat(t): return not regex.search(r'\p{Bengali}',t)
@functools.lru_cache(None)
def font(f,s): return Mix(f,s)
def tw(t,f,s): return font(f,s).getlength(t)
def fit(t,f,maxw,maxs):
    s=maxs
    while tw(t,f,s)>maxw: s-=2
    return s

def white(d,a,c=(255,255,255)):
    if a>0: L.fill(d,W*H,c[2],c[1],c[0],int(255*clamp(a)))

_ys=np.arange(H)/H
def scrim(d,top=0.,bot=0.,th=.52,bh=.5,col=(20,18,19)):
    a=np.zeros(H,np.float32)
    if top>0: a=np.maximum(a,top*np.clip(1-_ys/th,0,1)**.85)
    if bot>0: a=np.maximum(a,bot*np.clip(1-(1-_ys)/bh,0,1)**.8)
    if a.max()>0: L.scrim(d,W,H,(np.clip(a,0,1)*255).astype(np.uint8),col[2],col[1],col[0],190)

QW,QH=270,480
_yy,_xx=np.mgrid[0:QH,0:QW].astype(np.float32); _rng=np.random.default_rng(5)
BP=130
_yb,_xb=np.mgrid[0:QH+BP,0:QW+BP].astype(np.float32)
def blobs(seed,n=9):
    r=np.random.default_rng(seed); f=np.zeros((QH+BP,QW+BP),np.float32)
    for _ in range(n): f+=r.uniform(.5,1)*np.exp(-(((_xb-r.uniform(-30,QW+BP+30))/r.uniform(50,110))**2+((_yb-r.uniform(-30,QH+BP+30))/r.uniform(60,140))**2))
    return f/f.max()
def bl(i,a=0,b=0): return BL[i%8][BP-1-a:BP-1-a+QH,BP-1-b:BP-1-b+QW]
BL=[blobs(k) for k in range(8)]

def orb(d,k,cx=540,cy=850):
    """k -8..-1 grows, 0..8 white fades"""
    if k<0:
        e=(k+8)/7; R=int([70,120,175,240,330,480,760,1250][k+8]); white(d,.16+.4*e,(232,242,250))
        q=4; m=np.zeros((QH,QW),np.uint8); cy2=cy-130+130*e; cv2.circle(m,(int((cx+40*(1-e))/q),int(cy2/q)),R//q,255,-1,cv2.LINE_AA)
        core=cv2.GaussianBlur(m,(0,0),2.2+R/170); glow=cv2.GaussianBlur(m,(0,0),max(5,R/26))
        G=cv2.resize(glow,(W,H)); L.fillm(d,np.ascontiguousarray(G),W*H,255,228,190,int(256*.75)); 
        G=cv2.resize(core,(W,H)); L.fillm(d,np.ascontiguousarray(G),W*H,255,255,255,256)
    elif k<9: white(d,(1.,.94,.8,.62,.44,.28,.16,.08,.03)[k])

ODARK=(not os.environ.get('REEL_BRAND') and cfg.CAPTION_STOPS) or colors.stops(OR); LIT=colors.onlight(OR)
OLIGHT=((0,mixc(LIT,(255,255,255),.12)),(.40,mixc(LIT,(255,255,255),.03)),(.75,mixc(LIT,(0,0,0),.04)),(1,mixc(LIT,(0,0,0),.12)))
GLOW=mixc(OR,(255,255,255),.12)
WHITE=((0,(255,255,255)),(1,(255,255,255))); INKS=((0,(38,36,40)),(1,(20,19,22))); GREY=((0,(255,255,255)),(.6,(226,226,232)),(1,(176,178,190)))
STY=dict( # stops, glow colour, glow gain, shadow, bevel
 od=(ODARK,GLOW,.50,.85,.16), ol=(OLIGHT,None,0,0,0), fo=(((0,OR),(1,OR)),None,0,0,0), fs=(WHITE,None,0,.30,0), w=(WHITE,(255,255,255),.60,.55,0), wp=(WHITE,None,0,.62,0), ink=(INKS,None,0,0,0), gd=(GREY,(255,255,255),.18,.8,.1), wh=(WHITE,None,0,.0,0))
def _field(w,h,size,asc,st):
    y=np.arange(h,dtype=np.float32)[:,None]; x=np.arange(w,dtype=np.float32)[None]
    v=(y-(asc-.80*size))/(1.02*size)           # 0 at the top bar, 1 under the baseline
    if len(st)>2: v=v*.80+.13+.15*np.sin(x/size*1.55+y/size*1.3+.5)      # diagonal shimmer, as in the references
    v=np.clip(np.broadcast_to(v,(h,w)),0,1); o=np.empty((h,w,3),np.float32); P=[a for a,_ in st]
    for k in range(3): o[...,k]=np.interp(v,P,[c[k] for _,c in st])
    return o
def styled(m,col,size,style):
    """mask -> premultiplied BGRA float with glow, tight dark offset shadow, lit top edge"""
    st,gc,gg,sh,bv=STY[style]; al=m.astype(np.float32)/255; rgb=col.copy()
    if bv:
        k=max(1,int(round(size*.017))); up=np.zeros_like(al); up[k:]=al[:-k]; hi=np.clip(al-up,0,1)[...,None]; dn=np.zeros_like(al); dn[:-k]=al[k:]; lo=np.clip(al-dn,0,1)[...,None]
        rgb=rgb*(1-lo*.30*bv/.55)+0; rgb=rgb+(255-rgb)*hi*bv*1.15
    out=np.zeros((*m.shape,4),np.float32); 
    if gc is not None:
        q=4; sm=cv2.resize(m,(max(1,m.shape[1]//q),max(1,m.shape[0]//q)),interpolation=cv2.INTER_AREA).astype(np.float32)
        g=cv2.GaussianBlur(sm,(0,0),max(.8,size*.055/q))*.62+cv2.GaussianBlur(sm,(0,0),max(1.5,size*.17/q))*.75; g=cv2.resize(g,(m.shape[1],m.shape[0]))/255*gg
        for k,c in enumerate(gc[::-1]): out[...,k]=g*c
        out[...,3]=g*70                        # mostly additive light
    if sh:
        s1=cv2.GaussianBlur(m,(0,0),max(.6,size*.012)); dy=max(2,size*.030); s1=cv2.warpAffine(s1,np.float32([[1,0,dy*.35],[0,1,dy]]),(m.shape[1],m.shape[0])).astype(np.float32)
        s2=cv2.warpAffine(cv2.GaussianBlur(m,(0,0),max(1,size*.07)),np.float32([[1,0,0],[0,1,size*.05]]),(m.shape[1],m.shape[0])).astype(np.float32)
        a=np.clip(np.maximum(s1*1.05,s2*.62)*sh,0,255); d_=(1-a/255)[...,None]; out[...,:3]*=d_
        if style=='ol':
            for k,c in enumerate((14,40,120)): out[...,k]+=a/255*c
        out[...,3]=out[...,3]*d_[...,0]+a
    A=al[...,None]; out[...,:3]=rgb[...,::-1]*A+out[...,:3]*(1-A); out[...,3]=255*al+out[...,3]*(1-al)
    return np.clip(out,0,255).astype(np.uint8)
class Tx:
    """caption line. x anchor, y baseline; words or letters on their own times"""
    def __init__(s,t,f,size,x,y,al='l',style='od',mode='word',times=0.,stag=.05,maxw=None,tout=None,box=False,boxt=None):
        if maxw: size=fit(t,f,maxw,size)
        s.size=size;s.t=t;s.f=f;s._dk=None;s.y=y;s.mode=mode;s.tout=tout;s.box=box;s.style=style
        F_=font(f,size); tot=F_.getlength(t); s.w=tot; s.x=x-(tot/2 if al=='c' else tot if al=='r' else 0)
        asc=int(size*1.2); Hh=asc+int(size*.55); pad=int(size*.3); gl=int(size*.42)+6 if STY[style][1] is not None else int(size*.24)+4
        G=_field(int(tot)+2*pad,Hh,size,asc,STY[style][0])
        def mk(txt,x0):
            w_=int(F_.getlength(txt))+2*pad+4; im=Image.new('L',(w_,Hh),0); F_.text(im,(pad+x0%1,asc),txt); m=np.asarray(im)
            xs=np.where(m.max(0)>0)[0]; ys=np.where(m.max(1)>0)[0]
            if len(xs)==0: return None
            r_=(m>90).sum(1); y_=np.where(r_>r_.max()*.17)[0]      # rows that carry the body of the letters, without single tails, dots and signs
            a0,a1,b0,b1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; M=cv2.copyMakeBorder(m[a0:a1,b0:b1],gl,gl,gl,gl,cv2.BORDER_CONSTANT,value=0)
            gx=np.clip(np.arange(b0+int(x0)-gl,b1+int(x0)+gl),0,G.shape[1]-1); gy=np.clip(np.arange(a0-gl,a1+gl),0,Hh-1)
            o=Sprite(styled(M,G[gy][:,gx],size,style)); o.ox=b0-gl+int(x0)-pad; o.oy=a0-gl-asc; o.ink=(b0+int(x0)-pad,a0-asc,b1+int(x0)-pad,a1-asc); o.body=(y_[0]-asc,y_[-1]+1-asc); return o
        s.full=mk(t,0); times=[times] if not isinstance(times,(list,tuple)) else list(times); s.units=[]; pos=k=0
        if mode=='word':
            for i,w_ in enumerate(t.split(' ')):
                x0=F_.at(t,pos); sp=mk(w_,x0); tm=times[i] if i<len(times) else times[-1]+.1*(i-len(times)+1)
                if sp: s.units.append((sp,tm,i))
                pos+=len(w_)+1
        else:
            for c in regex.findall(r'\X',t):
                if c!=' ':
                    x0=F_.at(t,pos); sp=mk(c,x0)
                    if sp: s.units.append((sp,times[0]+k*stag,k)); k+=1
                pos+=len(c)
        s.t0=s.units[0][1]; s.tset=s.units[-1][1]+(.30 if mode!='word' else .42); s.hits=[u[1] for u in s.units]
        x0,y0,x1,y1=s.full.ink; s.bb=(s.x+x0,y+y0,s.x+x1,y+y1); s.lat=islat(t); s.top=y-(.775 if s.lat else .74)*size; s.bot=y+(.095 if s.lat else .17)*size; s.boxt=s.t0-.03 if boxt is None else boxt; s.body=(y+s.full.body[0],y+s.full.body[1])
    def shift(s,dy):
        dy=int(round(dy)); s.y+=dy; s.bb=(s.bb[0],s.bb[1]+dy,s.bb[2],s.bb[3]+dy); s.top+=dy; s.bot+=dy; s.body=(s.body[0]+dy,s.body[1]+dy); return s
    def ink(s):
        """top and bottom of what is really painted, dashed box included"""
        if not s.box: return s.bb[1],s.bb[3]
        p=BOXPAD+BOXTH; q=14+BOXTH; return min(s.body[0]-p,s.bb[1]-q),max(s.body[1]+p,s.bb[3]+q)      # optically centred: equal air above and below the body, tails stay inside
    def onbrand(s,d,dx,dy):
        """white lettering that stands on a bright brand surface (bar, band, poster) turns to ink by itself"""
        x0,x1=int(clamp(s.bb[0]+dx,0,W-1)),int(clamp(s.bb[2]+dx,1,W)); y0,y1=int(clamp(s.bb[1]+dy,0,H-1)),int(clamp(s.bb[3]+dy,1,H)); r=d[y0:y1:6,x0:x1:6]
        if not r.size or (np.abs(r.astype(np.int16)-np.array(BR,np.int16)).max(-1)<60).mean()<=.55: return s
        if s._dk is None: s._dk=Tx(s.t,s.f,s.size,s.x,s.y,'l','ink',s.mode,[u[1] for u in s.units],tout=s.tout)
        s._dk.y=s.y; s._dk.bb=s.bb; return s._dk
    def draw(s,d,t,dx=0,dy=0,op=1.,front=False):
        """a text that touches the presenter's head goes behind it by itself. front=True only for words on a panel that covers him on purpose"""
        if t<min(s.t0,s.boxt): return
        if ONB!=(255,255,255) and s.style in('wh','fs','w','wp') and (z:=s.onbrand(d,dx,dy)) is not s: return z.draw(d,t,dx,dy,op,front)
        g=int(s.size*.9)+40; q=lambda: s._draw(d,t,dx,dy,op)
        return q() if front else behind(d,(s.bb[0]+dx-g,s.bb[1]+dy-g,s.bb[2]+dx+g,s.bb[3]+dy+g),q)
    def _draw(s,d,t,dx,dy,op):
        o=1.;bl=0;ey=0
        if s.tout is not None and t>s.tout:
            q=(t-s.tout)/.17
            if q>=1: return
            o=1-q; bl=q*s.size*.09; ey=-ei(q,2)*14
        o*=op
        if s.box: p=BOXPAD+BOXTH; ya_,yb_=s.ink(); dash(d,s.bb[0]-p+dx,ya_+dy+ey,s.bb[2]+p+dx,yb_+dy+ey,clamp((t-s.boxt)/.42),o,STY[s.style][1] or (255,255,255))     # the same distance from the letters on all four sides
        if t>=s.tset: return s.full.put(d,s.x+s.full.ox+dx,s.y+s.full.oy+dy+ey,o,bl)
        for sp,tm,i in s.units:
            if t<tm: continue
            if s.mode=='word':
                q=(t-tm)/.36; e=back(q,1.5) if q<1 else 1; e0=eo(q)
                sp.put(d,s.x+sp.ox+dx+(1-e0)*s.size*.30,s.y+sp.oy+dy+ey+(1-e)*s.size*.62,o*clamp(q*2.4),max(bl,(1-clamp(q*1.5))*s.size*.10))
            else:
                q=(t-tm)/.24; k=(.22+.78*back(q,1.3)) if q<1 else 1
                sp.draw(d,s.x+sp.ox+dx+sp.w/2,s.y+dy+ey-(1-k)*s.size*.06,k,0,o*clamp(q*3),ax=.5,ay=(-sp.oy-.30*s.size*(1-k))/sp.h,blur=max(bl,(1-clamp(q*1.4))*s.size*.045))
_dash={}
BOXPAD,BOXTH,BOXARM=26,3,30          # letters to line, line thickness, length of the solid corner pieces
def _sides(n):
    """dashes between two corner pieces: whole dashes only, equal gaps, so a side never ends in a stump"""
    r=n-2*BOXARM; g=11; k=max(1,round((r-g)/27)); l=(r-(k+1)*g)/k; return [(BOXARM+g+i*(l+g),BOXARM+g+i*(l+g)+l) for i in range(k)]
def dash(d,x0,y0,x1,y1,q,op,col):
    """dashed selection box. Four solid corners first, then the dashes run from the corners to the middle of each side"""
    x0,y0,x1,y1=[int(round(v)) for v in(x0,y0,x1,y1)]; w,h=x1-x0,y1-y0; key=(w,h,col); n=20; qi=int(round(clamp(q)*n))
    if qi<=0: return
    if (key,qi) not in _dash:
        P=14; u=qi/n; im=np.zeros((h+2*P,w+2*P),np.uint8); T=BOXTH; arm=int(round(BOXARM*eo(u/.35))); v=clamp((u-.25)/.75)
        R=lambda xa,ya,xb,yb: im.__setitem__((slice(P+ya,P+yb),slice(P+xa,P+xb)),255)
        for cx in(0,1):
            for cy in(0,1): R(*((0,arm) if not cx else (w-arm,w))[:1],(0,h-T)[cy],((arm,w)[cx]),(T,h)[cy]); R((0,w-T)[cx],(0,h-arm)[cy],(T,w)[cx],(arm,h)[cy])
        for L_,hor in((w,1),(h,0)):
            for a,b in _sides(L_):
                if min(a,L_-b)>v*L_/2: continue
                a,b=int(round(a)),int(round(b))
                for o_ in(0,(h if hor else w)-T): R(a,o_,b,o_+T) if hor else R(o_,a,o_+T,b)
        g=cv2.GaussianBlur(im,(0,0),3.2).astype(np.float32); c=np.array(col,np.float32)*.42+255*.58; o=np.zeros((*im.shape,4),np.float32); al=np.clip(im.astype(np.float32)*.96+g*.45,0,255)
        for k in range(3): o[...,k]=al/255*c[2-k]
        o[...,3]=al; _dash[(key,qi)]=(Sprite(o.astype(np.uint8)),P)
    sp,P=_dash[(key,qi)]; sp.put(d,x0-P,y0-P,op)
class Cap:
    """small line tucked onto a big gradient line (the references' caption)"""
    def __init__(s,a,b,ta,tb,y,big=168,light=False,maxw=880,side='r',mode='char',stag=.05,box=None,tout=None,c=None,tc=0,cx=540,k=.53,gap=.70,small=None):
        st='ol' if light else 'od'; box=(not light) if box is None else box
        s.b=Tx(b,'S',big,cx,y,'c',st,mode,tb,stag,maxw,tout,box) if b else None; B=s.b; sz=small or int(B.size*k); sz=max(56,min(sz,100))
        x=B.bb[2]-6 if side=='r' else B.bb[0]+6 if side=='l' else cx
        s.a=Tx(a,'T',sz,x,y-B.size*gap-sz*(.32 if B.lat else .20),{'r':'r','l':'l','c':'c'}[side],'ink' if light else 'w','word',ta,tout=tout) if a else None
        cs=int(sz*.92) if c else 0; wide=c and tw(c,'T',cs)>B.bb[2]-B.bb[0]
        s.c=Tx(c,'T',cs,cx if wide else B.bb[2]-4,y+B.size*(.085 if B.lat else .17)+sz*.92,'c' if wide else 'r','ink' if light else 'w','word',tc,tout=tout,maxw=940) if c else None
        if s.b:                                   # measured, so the small line always sits equally close to the big one
            T_,B_=s.b.ink()
            if s.a: s.a.shift(T_-(12 if s.b.box else 16)-s.a.bb[3])
            if s.c: s.c.shift(B_+(16 if s.b.box else 20)-s.c.bb[1])
    def ink(s): q=[z.ink() for z in(s.a,s.b,s.c) if z]; return min(a for a,_ in q),max(b for _,b in q)
    def shift(s,dy): [z.shift(dy) for z in(s.a,s.b,s.c) if z]; return s
    def top(s,y): return s.shift(y-s.ink()[0])
    def draw(s,d,t,**k):
        for z in(s.b,s.a,s.c):
            if z: z.draw(d,t,**k)
    def hits(s): return [h for z in(s.a,s.b,s.c) if z for h in z.hits]
def settle(items,bottom=1238,gap=24):
    """stack lines upwards from a bottom edge with one exact gap between the letters. Everything readable has to end inside the safe zone."""
    for z in reversed(items): z.shift(bottom-z.ink()[1]); bottom=z.ink()[0]-gap
    return items
def settle_top(items,top=284,gap=24):
    """the same from a top edge downwards"""
    for z in items: z.shift(top-z.ink()[0]); top=z.ink()[1]+gap
    return items
# ---------- light stage: off-white with a fine grid
_g=np.random.default_rng(4); _yb,_xb=np.mgrid[0:760,0:520].astype(np.float32)
def _stage():
    c=np.zeros((760,520,3),np.float32)+np.array((243,242,239),np.float32); v=((_xb-260)/330)**2+((_yb-380)/480)**2; c-=np.clip(v-.45,0,2)[...,None]*np.array((13,13,14),np.float32); return np.ascontiguousarray(np.clip(c,0,255)[...,::-1])
STG=_stage(); GRID=np.zeros((H,W,3),np.uint8); GRID[24::72]=np.array((17,17,17),np.uint8); GRID[:,36::72]=np.array((17,17,17),np.uint8)
def stage(d,t):
    a,b=30*math.sin(t*.35+.4)+60,24*math.cos(t*.3)+48
    M=np.float32([[4.,0,-a*4],[0,4.,-b*4]]); cv2.warpAffine(STG,M,(W,H),dst=_sf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); cv2.convertScaleAbs(_sf,dst=d); L.subc(d,GRID,W*H*3,256)
_sf=np.empty((H,W,3),np.float32)
PIX=np.zeros((H,W,3),np.uint8); PIX[::6]=255; PIX[:,::6]=255
# ---------- the presenter, cut out over his own re-lit, defocused room
from tl import TL
class Base:
    """presenter footage (work/base.mp4) and its cut-out (work/matte.u8, one 720x1280 byte mask per frame)"""
    def __init__(s):
        s.v=cv2.VideoCapture(cfg.WORK+'/base.mp4'); s.i=-1; s.n=int(s.v.get(7)); s.w,s.h=int(s.v.get(3)),int(s.v.get(4)); s.c={}
        s.M=np.memmap(cfg.WORK+'/matte.u8',np.uint8,'r',shape=(s.n,1280,720))                  # small mask (prep/4_matte.py): measures the head, and is a rough cut-out while scenes are built
        a=cfg.WORK+'/alpha.u8'; ok=os.path.exists(a) and os.path.getsize(a)==s.n*s.w*s.h
        s.A=np.memmap(a,np.uint8,'r',shape=(s.n,s.h,s.w)) if ok else None; s.D=np.memmap(cfg.WORK+'/alpha_done.u8',np.uint8,'r',shape=(s.n,)) if ok else None      # the real cut-out at full size (prep/6_cutout.py)
    def fine(s,f): return s.A is not None and s.D[f]==2
    def get(s,i):
        i=min(max(i,0),s.n-1)
        if i in s.c: return s.c[i]
        if i!=s.i+1:
            if 0<i-s.i<25:
                for _ in range(i-s.i-1): s.v.grab()
            else: s.v.set(cv2.CAP_PROP_POS_FRAMES,i)
        ok,f=s.v.read(); assert ok,i; s.i=i; s.c={i:f}; return f
_BS=None
def BS():
    global _BS
    if _BS is None: _BS=Base()
    return _BS
FACE=cfg.FACE
NOISE=np.random.default_rng(2).integers(0,5,(H,W,3)).astype(np.uint8)
_qy,_qx=np.mgrid[0:QH,0:QW].astype(np.float32)
VIG=np.clip(1.08-.55*(((_qx/QW-.5)/.62)**2+((_qy/QH-.48)/.62)**2),.25,1.05)[...,None]
ROOMC=np.array([.92,.60,.34],np.float32) if getattr(cfg,'ROOM',None) is None else np.array(colors.parse(cfg.ROOM)[::-1],np.float32)/255
WARMC=np.array([.12,.34,.95],np.float32) if OR[0]>=max(OR[1:]) else np.array(BR,np.float32)/max(OR)*.72          # 'warm': the room in brand light
def grade(b,g):
    """b float BGR 0..255 quarter size"""
    if g=='raw': return b*.86*VIG
    Y=(b@np.array([.114,.587,.299],np.float32))[...,None]; y=Y/255; y=np.clip(y*y*(3-2*y)*.85+y*.35,0,1)*255
    if g=='cool': c=y*ROOMC*.88+b*np.array([.10,.10,.22],np.float32)*.55
    elif g=='red': c=y*np.array([.05,.03,1.0],np.float32)*.95+b*np.array([.03,.03,.25],np.float32)
    elif g=='night': c=y*np.array([.62,.50,.44],np.float32)*.42
    elif g=='warm': c=y*WARMC*.75+b*.10
    return np.clip(c*VIG,0,255)
_ALUT=np.clip((np.arange(256)-10)*1.065,0,255).astype(np.uint8)
def clean_edge(fg,mm):
    """takes the old background out of half-transparent edge pixels: their colour is rebuilt from the solid person right next to them"""
    a=cv2.resize(mm,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float32)/255; I_=cv2.resize(fg,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float32)
    def est(w,r1,r2):
        x=I_*w[...,None]; n1,d1=cv2.blur(x,(r1,r1)),cv2.blur(w,(r1,r1)); n2,d2=cv2.blur(x,(r2,r2)),cv2.blur(w,(r2,r2)); return (n1+.02*n2)/(d1+.02*d2+1e-5)[...,None]
    Fg=est(np.clip((a-.93)/.07,0,1),13,61); Bg=est(np.clip((.06-a)/.06,0,1),13,61); y,x=np.nonzero((mm>0)&(mm<250)); al=mm[y,x].astype(np.float32)[:,None]/255; F_=Fg[y>>1,x>>1]; fg[y,x]=np.clip(F_+al*(fg[y,x]-al*F_-(1-al)*Bg[y>>1,x>>1]),0,255).astype(np.uint8)
def fill_hole(c,w):
    """the room where the person stands, grown in from the rim of the hole at every scale, so no outline of him stays behind in it"""
    P=[]; C=c*w[...,None]; A=w
    while min(A.shape)>4: P.append((C,A)); C,A=cv2.pyrDown(C),cv2.pyrDown(A); g=np.minimum(1/np.maximum(A,1e-3),4.); C,A=C*g[...,None],A*g
    q=C/np.maximum(A,1e-3)[...,None]
    for C,A in reversed(P): q=C+cv2.pyrUp(q,dstsize=(A.shape[1],A.shape[0]))*(1-A)[...,None]
    return q
def _geo(m):
    """hair line, centre, width and lower end (collar) of the head in one small mask"""
    m=m>128; r=np.where(m.sum(1)>24)[0]
    if not len(r): return None
    top=int(r[0]); c=m[top:top+60].sum(0); cx=int((np.arange(m.shape[1])*c).sum()/max(1,c.sum())); w=[]
    for y in range(top,min(top+640,len(m))):
        row=m[y]
        if not row[cx]: w.append(0); continue
        a,b=np.where(~row[:cx])[0],np.where(~row[cx:])[0]; w.append((cx+b[0] if len(b) else len(row))-(a[-1] if len(a) else 0))
    w=np.convolve(np.pad(np.array(w,float),4,mode='edge'),np.ones(9)/9,'valid'); lo=None
    for i in range(60,len(w)):                                          # the neck: the outline gets narrower below the ears and wider again at the shoulders
        big=w[10:i].max()
        if w[i]<.88*big and (lo is None or w[i]<w[lo]): lo=i
        if lo is not None and w[i]>1.28*w[lo]: return top,cx,int(w[10:lo].max()),int(i+.06*w[10:lo].max())          # beard and chin included
        if lo is None and (w[i]>1.28*w[10:max(11,i-14)].max() or i>=1.6*big): return top,cx,int(w[10:max(11,i-14)].max()),i      # no neck to be seen (long hair, beard, hood): shoulders, or the proportions of a head
    return None
_GEO={}
def head_geo(f):
    """(top, centre, width, height) of the head for frame f, smoothed over its take, in pixels of the 720 wide mask"""
    x=next((x for x in TL if x['f0']<=f<x['f0']+x['n']),None); a,n=(x['f0'],x['n']) if x else (TL[-1]['f0']+TL[-1]['n'],BS().n-TL[-1]['f0']-TL[-1]['n'])
    if a not in _GEO:
        from scipy.ndimage import median_filter,gaussian_filter1d
        fs=list(range(a,a+max(1,n),3)); g=[_geo(BS().M[min(k,BS().n-1)]) for k in fs]; ok=[(k,v) for k,v in zip(fs,g) if v]
        if not ok: _GEO[a]=None
        else:
            k_=[k for k,_ in ok]; v=np.array([v for _,v in ok],float); al=np.arange(a,a+max(1,n)); tc=[gaussian_filter1d(np.interp(al,k_,median_filter(v[:,i],3,mode='nearest')),2,mode='nearest') for i in(0,1)]; _GEO[a]=(tc[0],tc[1],float(np.median(v[:,2])),float(np.median(v[:,3])))
    G=_GEO[a]
    if G is None: return None
    i=min(max(0,f-a),len(G[0])-1); return G[0][i],G[1][i],G[2],G[3]
ON=None                           # the presenter painted last, and the picture he was painted on
def behind(d,box,paint):
    """paints a text so that his head stays in front of it. Whatever was there before the text comes back inside the outline of the head: shade and light stay, only the letters disappear behind him"""
    if ON is None or ON[0] is not d: return paint()
    m=ON[1].headmask()
    if m is None: return paint()
    hm,(x0,y0,x1,y1)=m; x0,y0,x1,y1=max(x0,int(box[0])),max(y0,int(box[1])),min(x1,int(box[2])),min(y1,int(box[3]))
    if x1-x0<2 or y1-y0<2 or not hm[y0:y1,x0:x1].any(): return paint()
    old=d[y0:y1,x0:x1].copy(); paint(); a=cv2.merge([hm[y0:y1,x0:x1]]*3); new=d[y0:y1,x0:x1]
    d[y0:y1,x0:x1]=cv2.add(cv2.multiply(old,a,scale=1/255.),cv2.multiply(new,255-a,scale=1/255.))
class Face:
    """one frame: .fg .mm and the painted background"""
    def __init__(s,d,f,z=1.15,fy=.46,look='cool',px=0,bx=None,bz=None,mix=None,bgfx=None,dim=1.,pix=0,ky=0):
        z=z*1.19; g=next((x for x in TL if x['f0']<=f<x['f0']+x['n']),TL[-1]); B_=BS(); im=B_.get(f); hh,ww=im.shape[:2]; fx,fyy=FACE[g['clip']]; k=W/ww*z
        s.f=f; s.hm=None; s.k=k; s.x0=fx*ww-540/k; s.x0=clamp(s.x0,0,ww-W/k) if not px else s.x0; s.y0=clamp(fyy*hh-fy*H/k,0,hh-H/k); ox,oy=-s.x0*k+px,-s.y0*k+ky; s.ox,s.oy=ox,oy
        s.fg=cv2.warpAffine(im,np.float32([[k,0,ox],[0,k,oy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        fi=min(f,B_.n-1); s.fine=B_.fine(fi); m=np.ascontiguousarray((B_.A if s.fine else B_.M)[fi]); k2=k if s.fine else k*ww/720
        s.mm=np.ascontiguousarray(cv2.LUT(cv2.warpAffine(m,np.float32([[k2,0,ox],[0,k2,oy]]),(W,H),flags=cv2.INTER_LINEAR),_ALUT if s.fine else _MLUT))
        s.cx=fx*ww*k+ox; s.cy=fyy*hh*k+oy
        cv2.transform(s.fg,_SAT,dst=s.fg)                  # calmer skin against the cool room
        clean_edge(s.fg,s.mm)
        # room without the person (normalised blur), at quarter size
        sw,sh=405,720; sm=cv2.resize(im,(sw,sh),interpolation=cv2.INTER_AREA).astype(np.float32); mr=cv2.resize(m,(sw,sh),interpolation=cv2.INTER_AREA); mr=np.maximum(mr,cv2.resize(np.array(B_.M[fi]),(sw,sh),interpolation=cv2.INTER_AREA)) if s.fine else mr; w_=1-cv2.dilate(mr,_K7).astype(np.float32)/255
        room=fill_hole(sm,w_); room=cv2.GaussianBlur(room,(0,0),2.6)
        kb=(QW/sw)*(bz or (1+(z-1)*.72)); bx=(px*.45 if bx is None else bx); X0=fx*sw-135/kb; X0=clamp(X0,0,sw-QW/kb) ; Y0=clamp(fyy*sh-fy*QH/kb,0,sh-QH/kb)
        q=cv2.warpAffine(room,np.float32([[kb,0,-X0*kb+bx/4],[0,kb,-Y0*kb+ky*.4/4]]),(QW,QH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        if bgfx: q=bgfx(q)
        if mix is None: c=grade(q,look)
        else: mk,l2=mix; c=grade(q,look); c=c+(grade(q,l2)-c)*mk
        c=np.clip(c*dim,0,255); cv2.resize(c.astype(np.float32),(W,H),dst=_sf,interpolation=cv2.INTER_CUBIC); cv2.convertScaleAbs(_sf,dst=d); L.addc(d,NOISE,W*H*3)
        if pix: L.subc(d,PIX,W*H*3,int(pix*26))
    def headmask(s):
        """his head only (hair to collar, without hands and shoulders) as it stands in the picture, and its box"""
        if s.hm is None:
            g=head_geo(s.f); s.hm=()
            if g:
                k=s.k*BS().w/720; top,cx,hw,hh=g[0]*k+s.oy,g[1]*k+s.ox,g[2]*k,g[3]*k; x0,x1=int(clamp(cx-.74*hw,0,W)),int(clamp(cx+.74*hw,0,W)); y0,y1=int(clamp(top-.12*hw,0,H)),int(clamp(top+hh,0,H))
                if x1>x0 and y1>y0:
                    m=np.zeros((H,W),np.uint8); e=.12*hw; fade=np.clip((y1-np.arange(y0,y1))/max(1,e),0,1)[:,None]; m[y0:y1,x0:x1]=(s.mm[y0:y1,x0:x1]*fade).astype(np.uint8); s.hm=(m,(x0,y0,x1,y1))
        return s.hm or None
    def person(s,d,outline=0.):
        global ON
        ON=(d,s)
        if outline>0:
            m=s.mm; e=cv2.subtract(cv2.dilate(m,_K9),m); e=cv2.GaussianBlur(e,(0,0),.9); L.fillm(d,np.ascontiguousarray(e),W*H,255,255,255,int(230*outline))
        L.matte(d,s.fg,s.mm,W*H)
    def solid(s,d,c,glow=1.):
        global ON
        ON=(d,s)
        g=cv2.GaussianBlur(cv2.resize(s.mm,(QW,QH),interpolation=cv2.INTER_AREA),(0,0),5); g=np.ascontiguousarray(cv2.resize(g,(W,H))); L.fillm(d,g,W*H,c[2],c[1],c[0],int(200*glow)); L.fillm(d,s.mm,W*H,c[2],c[1],c[0],256)
_q=.86; _SAT=np.array([[_q+(1-_q)*.114,(1-_q)*.587,(1-_q)*.299],[(1-_q)*.114,_q+(1-_q)*.587,(1-_q)*.299],[(1-_q)*.114,(1-_q)*.587,_q+(1-_q)*.299]],np.float32)*np.array([[1.03],[1.0],[.975]],np.float32)
_K7=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); _K9=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
_MLUT=np.clip((np.arange(256)-26)*1.16,0,255).astype(np.uint8)
# ---------- photo B-roll with 2.5D parallax
class Photo:
    def __init__(s,n):
        p=cfg.PHOTOS+'/'+n; s.im=cv2.imread(p+'.png'); s.m=None
        if os.path.exists(p+'_m.png'): s.m=cv2.imread(p+'_m.png',0); s.bg=cv2.imread(p+'_bg.png'); s.m=cv2.LUT(s.m,_MLUT)
        s.ph,s.pw=s.im.shape[:2]
    def _w(s,im,z,dx,dy): 
        k=W/s.pw*z; return cv2.warpAffine(im,np.float32([[k,0,540-s.pw/2*k+dx],[0,k,960-s.ph/2*k+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    def draw(s,d,q,z0=1.05,z1=1.15,par=.045,dx=(0,0),dy=(0,0),mid=None):
        z=lerp(z0,z1,q); x,y=lerp(*dx,q),lerp(*dy,q)
        if s.m is None or not par:
            d[:]=s._w(s.im,z,x,y); mid and mid(d); return
        d[:]=s._w(s.bg,z,x,y); mid and mid(d); zf=z*(1+par*q)+.012; s.fg=s._w(s.im,zf,x*1.5,y*1.5+18*q); s.mm=np.ascontiguousarray(s._w(s.m,zf,x*1.5,y*1.5+18*q)); L.matte(d,s.fg,s.mm,W*H)
def shade(d,top=0.,bot=0.,th=.55,bh=.5): scrim(d,top,bot,th,bh,(8,9,14))
_veil={}
def veil(d,top,a=.9,end=.42,rise=380,hold=1262):
    """darkens the band behind a caption that starts at height top; the footage stays visible above and (dimmed) below"""
    k=(int(top),a,end,rise,hold)
    if k not in _veil:
        y=np.arange(H,dtype=np.float32); u=np.clip((y-(top-rise))/(rise+30),0,1); u=u*u*(3-2*u)*a; v=np.clip((y-hold)/360,0,1); v=v*v*(3-2*v); _veil[k]=(np.clip(u*(1-v)+np.minimum(u,end)*v,0,1)*255).astype(np.uint8)
    L.scrim(d,W,H,_veil[k],14,9,8,190)
# ---------- transitions
O1=np.array(bgr(mixc(OR,(255,120,0),.25) if OR[0]>=max(OR[1:])*1.3 and OR[1]>=OR[2] else OR),np.float32); O2=np.array(bgr(mixc(OR,(255,255,255),.80)),np.float32)
def sst(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def leak2(d,k,seed=0,cx=540,cy=820):
    """light leak as in the references. k = frame relative to the cut: -6..9"""
    if k<-6 or k>9: return
    I_=np.zeros((QH,QW),np.float32); D=(_qx/QW*.55+_qy/QH*.85)/1.4; arc=None
    if k<-3:
        r=(14,24,34)[k+6]; a=(.35,.75,.95)[k+6]; I_=a*np.exp(-(((_qx-cx/4)/r)**2+((_qy-cy/4)/(r*1.25))**2))
    elif k<0:
        e=(k+4)/3; b=bl(seed+1,int(8*e),0); I_=np.clip(b*1.5-1.15+e*.72,0,1)*(1-np.exp(-(((_qx-135)/70)**2+((_qy-215)/110)**2))*.7); arc=(300+70*e,360+95*e,-150+90*e+seed*30,190+60*e)
    elif k<2: I_=1.30-.22*k+.35*bl(seed,k*8,k*10)-.34*sst(bl(seed+3),.35,1.0)
    else:
        th=(0,0,-.18,.02,.22,.42,.58,.72,.86,.95)[k]; g=(0,0,1.25,1.15,1.05,.95,.8,.6,.4,.2)[k]; I_=g*sst(D+.16*(bl(seed+2,k*9,k*12)-.4),th,th+.42)*(.72+.45*bl(seed,k*12,k*9)); 
        if k<5: arc=(150+20*k,190+16*k,20+k*16,120)
    lay=O1*np.clip(I_,0,1)[...,None]+(O2-O1)*np.clip((I_-.58)*1.05,0,1)[...,None]+np.array((255,255,255),np.float32)*np.clip(I_-1.05,0,1)[...,None]*.6
    if arc is not None:
        a=np.zeros((QH,QW),np.uint8); cv2.ellipse(a,(int(cx/4),int(cy/4)+(0 if k<0 else -90)),(int(arc[0]/4*1.0),int(arc[1]/4)),0,arc[2],arc[2]+arc[3],255,2,cv2.LINE_AA); gl=cv2.GaussianBlur(a.astype(np.float32),(0,0),2.6)*2.6+a; lay+=np.clip(gl,0,255)[...,None]/255*np.array(bgr(mixc(OR,(255,255,255),.65)),np.float32)*(1 if k<0 else .55)
    big=cv2.resize(np.clip(lay,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC); L.screen(d,np.ascontiguousarray(big),W*H*3)
    if 0<=k<4: white(d,(.36,.22,.12,.05)[k],mixc(OR,(255,255,255),.5))
def burn(d,k):
    """overexposed blurred flash: k 0..6"""
    if k<0 or k>6: return
    g=(3.6,3.0,2.1,1.55,1.28,1.12,1.04)[k]; b=(9,8,6,4,2.4,1.2,0)[k]
    if b>=1: s=cv2.resize(d,(W//3,H//3),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),b/1.6); d[:]=cv2.resize(s,(W,H),interpolation=cv2.INTER_LINEAR)
    d[:]=cv2.convertScaleAbs(d,alpha=g,beta=(36,26,14,6,2,0,0)[k])
def blurpop(d,k):
    """face returns: sharp frame, quick defocus, sharp"""
    b=(0,5,9,10,7,3,1)[k] if 0<=k<7 else 0
    if b: s=cv2.resize(d,(W//3,H//3),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),b/2.0); d[:]=cv2.resize(s,(W,H),interpolation=cv2.INTER_LINEAR)
CR=(9,11,9,12,9,11,14,20,30,44,66,100,150,225,335,490,700,960,1300)
def circle(d,n,k,cx=540,cy=930):
    """n shows through a crisp circle; k=-12.. dot bounces first. returns True while the old scene is visible"""
    i=k+12
    if i<0: return
    r=CR[min(i,len(CR)-1)]; yy=cy+(150-120*min(1,i/6))*(1-min(1,i/7))-26*abs(math.sin(i*.85))*(1 if i<7 else 0)
    m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(cx*16),int(yy*16)),int(r*16),255,-1,cv2.LINE_AA,4)
    if i<9: 
        g=cv2.GaussianBlur(m,(0,0),7); L.fillm(d,g,W*H,255,255,255,150); L.fillm(d,m,W*H,255,255,255,256)
    if i>=7: L.matte(d,n,m,W*H)
def curve(d,n,k,N=15,up=False):
    """big curved sheet drops over the shot (up: rises from below)"""
    e=eio((k+1)/N); y=lerp(-420,H+40,e) if not up else lerp(H+420,-40,e); x=np.linspace(0,W,41); b=280*math.sin(math.pi*clamp(e*.94+.05))+30
    if not up: ed=y+b*(1-((x-540)/540)**2); P=np.concatenate([np.stack([x,ed],1),[[W,-10],[0,-10]]])
    else: ed=y-b*(1-((x-540)/540)**2); P=np.concatenate([np.stack([x,ed],1),[[W,H+10],[0,H+10]]])
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(P*16).astype(np.int32)],255,cv2.LINE_AA,4); sh=cv2.GaussianBlur(cv2.resize(m,(QW,QH)),(0,0),7); L.fillm(d,np.ascontiguousarray(cv2.resize(sh,(W,H))),W*H,10,8,8,90); L.matte(d,n,m,W*H)
def zoomcut(d,k):
    """whip-zoom between two photos: k -4..-1 out, 0..5 in"""
    if k<0: z=(1.04,1.12,1.26,1.5)[k+4]; b=(1.5,4,8,13)[k+4]
    elif k<6: z=(1.42,1.24,1.13,1.06,1.025,1.008)[k]; b=(12,8,5,2.6,1.2,0)[k]
    else: return
    s=cv2.resize(d,(W//2,H//2),interpolation=cv2.INTER_AREA); acc=np.zeros(s.shape,np.float32); n=max(1,int(round(b*1.6))) if b else 1
    for i in range(n): zz=z*(1+b*.016*i/max(1,n-1)); acc+=cv2.warpAffine(s,np.float32([[zz,0,270*(1-zz)],[0,zz,480*(1-zz)]]),(W//2,H//2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    d[:]=cv2.resize((acc/n).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def arcline(d,cx,cy,p,rx=500,ry=330,col=mixc(OR,(255,255,255),.35),tilt=-14):
    """thin glowing streak travelling around the person (drawn before the cut-out)"""
    if p<=0 or p>=1: return
    a=np.zeros((H//2,W//2),np.uint8); st=200-p*270; span=95*math.sin(math.pi*clamp(p*1.05))
    pts=[]; 
    for i in range(40):
        u=math.radians(st-span*i/39); x=rx*math.cos(u); y=ry*math.sin(u); r=math.radians(tilt); pts.append((cx+x*math.cos(r)-y*math.sin(r),cy+x*math.sin(r)+y*math.cos(r)))
    for i in range(39): cv2.line(a,(int(pts[i][0]*8),int(pts[i][1]*8)),(int(pts[i+1][0]*8),int(pts[i+1][1]*8)),255,1+int(3*math.sin(math.pi*i/39)),cv2.LINE_AA,4)
    g=cv2.GaussianBlur(a,(0,0),7); lay=np.clip(a[...,None].astype(np.float32)*np.array((235,248,255),np.float32)/255+g[...,None].astype(np.float32)*2.6*np.array(col[::-1],np.float32)/255,0,255).astype(np.uint8)
    big=np.ascontiguousarray(cv2.resize(lay,(W,H),interpolation=cv2.INTER_LINEAR)); L.screen(d,big,W*H*3)
SIL=(1,1,1,0,1,1,0,0,1,1)
def bulge(sp,a):
    """label arrives warped: wide ends, pinched middle"""
    if a<.02: return sp
    h,w=sp.h,sp.w; x=(np.arange(w,dtype=np.float32)/w*2-1)[None]; y=(np.arange(h,dtype=np.float32)/h*2-1)[:,None]
    sy=1+a*(1.5*x*x-.62); sx=1-a*.35*np.cos(x*math.pi*.5)*np.sin(y*3+1); u=np.broadcast_to(x*sx*(1+a*.12),(h,w)); v=np.broadcast_to(y/sy*1.0,(h,w)); return Sprite(cv2.remap(sp.im,((u+1)/2*w).astype(np.float32),((v+1)/2*h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT))
def rrect(w,h,r,S=4):
    m=Image.new('L',(w*S,h*S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*S-1,h*S-1),r*S,fill=255); return np.asarray(m.resize((w,h),Image.LANCZOS))
def label(txt,bg=(255,255,255),fg=(24,23,26),logo=None,size=92,f='S',lh=84,r=12,sh=.42):
    """flat name plate, with the tool's own logo where there is one"""
    F_=font(f,size); tw_=int(F_.getlength(txt)); lg=load(logo,h=lh) if logo else None; gap=24; px=34; h=int(size*1.46); w=px*2+tw_+(lg.w+gap if lg else 0); p=30
    m=np.zeros((h+2*p,w+2*p),np.uint8); m[p:p+h,p:p+w]=rrect(w,h,r); g=cv2.warpAffine(cv2.GaussianBlur(m,(0,0),10),np.float32([[1,0,0],[0,1,8]]),(w+2*p,h+2*p)).astype(np.float32)*sh; t=Image.new('L',(w+2*p,h+2*p),0); F_.text(t,(p+px+(lg.w+gap if lg else 0),p+h/2+size*(.335 if islat(txt) else .29)),txt)
    a=m.astype(np.float32)/255; T_=np.asarray(t).astype(np.float32)/255; c=np.array(bg,np.float32)*(1-T_[...,None])+np.array(fg,np.float32)*T_[...,None]; o=np.empty((*m.shape,4),np.float32); o[...,:3]=c[...,::-1]*a[...,None]; o[...,3]=m+g*(1-a); o=np.clip(o,0,255).astype(np.uint8)
    if lg: y=p+(h-lg.h)//2; q=o[y:y+lg.h,p+px:p+px+lg.w].astype(np.uint16); q[:]=lg.im+q*(255-lg.im[...,3:4].astype(np.uint16))//255; o[y:y+lg.h,p+px:p+px+lg.w]=np.clip(q,0,255)
    return Sprite(np.ascontiguousarray(o))
class Label:
    """flat name plate that snaps in with a short bulge"""
    def __init__(s,*a,**k): s.sp=label(*a,**k); s.v=[bulge(s.sp,x) for x in(1.25,1.0,.72,.46,.24,.1)]
    def draw(s,d,cx,cy,t,t0,op=1):
        k=int((t-t0)*30+.01)
        if k<0: return
        sp=s.v[k] if k<6 else s.sp; sp.draw(d,cx,cy,(.72,.86,.95,1.04,1.03,1.01)[k] if k<6 else 1,0,op*clamp((k+1)/2.5))
class Clip:
    """real footage, prepared at 1188x2112 / 30 fps"""
    def __init__(s,n,off=0): s.v=cv2.VideoCapture(f'{cfg.CLIPS}/{n}.mp4'); s.n=int(s.v.get(7)); s.i=-1; s.f=None; s.off=off; s.nm=n
    def get(s,i):
        i=int(clamp(i+s.off,0,s.n-1))
        if i==s.i: return s.f
        if i!=s.i+1:
            if 0<i-s.i<12:
                for _ in range(i-s.i-1): s.v.grab()
            else: s.v.set(cv2.CAP_PROP_POS_FRAMES,i)
        ok,f=s.v.read(); assert ok,(s.nm,i); s.i=i; s.f=f; return f
    def draw(s,d,i,z=1.,dx=0,dy=0):
        im=s.get(i); hh,ww=im.shape[:2]; k=W/ww*z; cv2.warpAffine(im,np.float32([[k,0,540-ww/2*k+dx],[0,k,960-hh/2*k+dy]]),(W,H),dst=d,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
# ---------- fixed label and logo
class Hud:
    """mode 0 dark footage, 1 light stage, 2 brand poster"""
    def __init__(s):
        s.badge=load(cfg.BADGE,w=126); s.sh=shadow_of(s.badge,10,(0,0,0),.45); s.lb=[Tx(cfg.SITE_LINE,'T',28,52,78,'l',a,'word',-9) for a in('wp','ink')]
        s.site=[label(cfg.SITE,bg,ONB if bg==OR else (255,255,255),size=60,r=4,sh=0) for bg in(OR,OR,INKC)]
        for x in s.site: x.im=np.ascontiguousarray(x.im[30:-30,30:-30]); x.h,x.w=x.im.shape[:2]
        for i,x in enumerate(s.site): q=cv2.resize(x.im,(int(x.w*.94),int(x.h*.86)),interpolation=cv2.INTER_AREA); s.site[i]=Sprite(q)
    def draw(s,d,mode=0,op=1.):
        mode=int(mode); s.sh.draw(d,972,112,1,0,op*(.35 if mode else 1)); s.badge.draw(d,972,106,1,0,op); s.site[mode].put(d,50,90,op); s.lb[mode==1].draw(d,9)

def push(d,n,k,N=11):
    """old scene is carried up, the new one follows (vertical motion blur)"""
    e=eio((k+1)/N); y=int(e*H); v=(eio((k+1.5)/N)-eio((k+.5)/N))*H; o=np.empty_like(d); 
    if y>0: o[H-y:]=n[:y]
    o[:H-y]=d[y:]
    if v>12: b=int(min(70,v*.5)); b+=1-b%2; o=cv2.resize(cv2.blur(cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA),(1,b)),(W,H))
    d[:]=o
