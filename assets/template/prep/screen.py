"""Puts your own UI on a real laptop or phone screen in stock footage. The screen in the footage must be bright and plain (white, grey or a green screen), with its edges in frame.
1. python3 prep/screen.py frames <clip>                      writes work/<clip>_f.jpg with a pixel ruler; read the four screen corners off it (order: top left, top right, bottom right, bottom left)
2. fill SCREENS below, then  python3 prep/screen.py track <clip>    follows the edges frame by frame, writes clips/<clip>_q.npy and a check picture work/<clip>_t.jpg
3. python3 prep/screen.py comp <clip>                        renders clips/<clip>_c.mp4; hands and the notch stay in front
Look at every check picture: a corner that slides off the bezel is the one mistake everybody notices."""
import cv2,numpy as np,subprocess,sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
from scipy.ndimage import gaussian_filter1d
FW,FH=1188,2112; X=cfg.CLIPS+'/'
eo=lambda x:1-(1-min(1,max(0,x)))**3
def still(p): im=cv2.imread(p); return lambda t:im
def appear(p,rows,x0=0,dur=.22):
    """UI whose rows appear one after another. rows: ((y0,y1),time) in UI pixels; the area is white before its time"""
    im=cv2.imread(p)
    def f(t):
        a=im.copy()
        for (y0,y1),t0 in rows: k=eo((t-t0)/dur); r=a[y0:y1,x0:]; r[:]=255 if k<=0 else np.clip(255-(255.-r)*k,0,255)
        return a
    return f
def bubbles(p,msgs,times,right=(0,2),y=232,m=26):
    """chat: message pictures pop in one after another (right = indexes of the user's own messages)"""
    b0=cv2.imread(p); M=[cv2.imread(q,-1) for q in msgs]
    def f(t):
        b=b0.copy(); yy=y
        for i,mi in enumerate(M):
            q=(t-times[i])/.2
            if q<=0: break
            k=.7+.3*eo(q); mm=cv2.resize(mi,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else mi; h,w=mm.shape[:2]; x=b.shape[1]-m-w if i in right else m; r=b[yy:yy+h,x:x+w]; al=mm[...,3:4].astype(np.float32)/255*min(1,q*2); r[:]=np.clip(r*(1-al)+mm[...,:3]*al,0,255); yy+=mi.shape[0]+m
        return b
    return f
def seq(ps,times):
    """whole pages, one after another: a login that fills in, then the result"""
    im=[cv2.imread(p) for p in ps]
    return lambda t: im[max(i for i,x in enumerate(times) if t>=x)]
def lines(p,n,t0,step,top=76,h=84,bg=(22,15,11)):
    """terminal: n lines appear one after another"""
    im=cv2.imread(p)
    def f(t):
        a=im.copy(); k=int(np.floor((t-t0)/step))+1; k=min(n,max(0,k)); a[top+k*h:]=bg; return a
    return f
def scroll(p,h,y0,y1,t0,dur):
    """a long page that is scrolled: window of height h (page pixels) from y0 to y1"""
    im=cv2.imread(p)
    def f(t): q=min(1,max(0,(t-t0)/dur)); q=q*q*(3-2*q); y=int(y0+(y1-y0)*q); return im[y:y+h].copy()
    return f
SCREENS={
 # clip: corners in frame i0 | i0 | spans: parts of each edge that are never covered, clockwise and in this direction: top left->right, right top->bottom, bottom RIGHT->left, left BOTTOM->top; 0..1, leave out fingers, corners and the notch | ui(t) | th: how bright the lit screen is (0-255) | grow: closes gaps in the lit area | lit: brightness of the finished screen (number or BGR triple) | big: 1.007 makes the picture a hair larger when a bright rim of the old screen shows
 #'laptop':dict(q=[(200,600),(1000,610),(1010,1100),(190,1090)],i0=0,spans=[[(.06,.94)]]*4,ui=lambda:appear(cfg.UI+'/app.png',(((130,250),.42),((262,390),.72)),310),th=170,grow=9,lit=.985),
}
def frames(n):
    v=cv2.VideoCapture(X+n+'.mp4'); o=[]
    while 1:
        ok,f=v.read()
        if not ok: return o
        o.append(f)
def inter(a,b): p=np.cross(np.cross([*a[0],1],[*a[1],1]),np.cross([*b[0],1],[*b[1],1])); return p[:2]/p[2]
def refine(g,q,spans,R,lim=99,lost=[]):
    """finds the bright-to-dark edge near each side and refits the four lines; an edge that is lost (few points, or further than lim px away) stays where it was"""
    ln=[]
    for k in range(4):
        a,b=q[k],q[(k+1)%4]; d=(b-a)/np.linalg.norm(b-a); nr=np.array([d[1],-d[0]]); nr=-nr if (a-q.mean(0))@nr<0 else nr; P=[]
        for lo,hi in spans[k]:
            for u in np.linspace(lo,hi,26):
                p=a+(b-a)*u; s=np.arange(-R,R+1); Z=p[None]+nr[None]*s[:,None]; v=cv2.remap(g,Z[:,0].astype(np.float32)[None],Z[:,1].astype(np.float32)[None],cv2.INTER_LINEAR)[0].astype(np.float32); v=np.convolve(v,np.ones(3)/3,'same'); dr=v[:-4]-v[4:]; j=np.argmax(dr)
                if dr[j]>28: P.append(p+nr*(s[j]+2))
        P=np.array(P)
        if len(P)<10: lost.append(k); ln.append((a,b)); continue
        for _ in range(4):
            vx,vy,x0,y0=cv2.fitLine(P.astype(np.float32),cv2.DIST_HUBER,0,.01,.01).ravel(); r=np.abs((P-[x0,y0])@[vy,-vx]); P=P[r<max(2.5,np.median(r)*2.5)]
        c0=np.array([x0,y0]); u=np.array([vx,vy]); off=max(abs(u[0]*(e-c0)[1]-u[1]*(e-c0)[0]) for e in(a,b))
        if off>lim: lost.append(k); ln.append((a,b)); continue        # the line moved too far: it caught a finger or another edge
        ln.append((c0,c0+u*100))
    return np.array([inter(ln[3],ln[0]),inter(ln[0],ln[1]),inter(ln[1],ln[2]),inter(ln[2],ln[3])])
def track(n):
    c=SCREENS[n]; F=frames(n); B=260; G=[cv2.copyMakeBorder(cv2.GaussianBlur(f,(0,0),1.6).min(2),B,B,B,B,cv2.BORDER_REPLICATE) for f in F]; Q=[None]*len(F); q=np.array(c['q'],float)+B; i0=c['i0']
    for _ in range(3): q=refine(G[i0],q,c['spans'],26)
    Q[i0]=q; miss={}; ln=lambda a,b:np.hypot(*(b-a)); A=q
    for dr in(1,-1):
        p=Q[i0]; i=i0+dr
        while 0<=i<len(F):
            for _ in range(2):
                lost=[]; r=refine(G[i],p,c['spans'],16,c.get('lim',9),lost)
                if r[[1,2],0].min()>FW+B-8:                 # right edge has left the frame: corners from the measured edge lengths
                    k=ln(r[0],r[3])/ln(A[0],A[3]); dt=r[1]-r[0]; db=r[2]-r[3]; r[1]=r[0]+dt/np.hypot(*dt)*ln(A[0],A[1])*k; r[2]=r[3]+db/np.hypot(*db)*ln(A[3],A[2])*k
                p=r
            for k in lost: miss[k]=miss.get(k,0)+1
            Q[i]=p; i+=dr
    Q=np.array(Q)-B; S=gaussian_filter1d(Q,1.6,axis=0,mode='nearest'); np.save(X+n+'_q.npy',S); print(n,'largest smoothing shift',np.abs(Q-S).max().round(2),'px (over 3 means the track jumps)'); [print(f'  {("top","right","bottom","left")[k]} edge not found in {v} of {len(F)} frames'+(': narrow its span to the part that is never covered' if v>len(F)*.2 else '')) for k,v in sorted(miss.items())]; o=[]
    for i in np.linspace(0,len(F)-1,6).astype(int): im=F[i].copy(); cv2.polylines(im,[(S[i]*16).astype(np.int32)],True,(0,0,255),3,cv2.LINE_AA,4); o.append(cv2.resize(im,None,fx=.32,fy=.32,interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'{cfg.WORK}/{n}_t.jpg',np.hstack(o))
def bright(f,q,th,grow):
    """lit screen area inside the quad: whatever is darker (hands, notch) stays in front"""
    g=cv2.GaussianBlur(f.min(2),(0,0),1.2); b=(g>th).astype(np.uint8)*255; z=np.zeros_like(b); cv2.fillConvexPoly(z,(q+(q-q.mean(0))*.01).astype(np.int32),255); b&=z; b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(grow,grow))); cs,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); o=np.zeros_like(b)
    if cs: cv2.drawContours(o,[max(cs,key=cv2.contourArea)],-1,255,-1)
    return cv2.GaussianBlur(cv2.dilate(o,np.ones((3,3),np.uint8)),(0,0),1.1)
def comp(n):
    c=SCREENS[n]; Q=np.load(X+n+'_q.npy'); ui=c['ui'](); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{FW}x{FH}','-r',str(cfg.FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-g','15','-pix_fmt','yuv420p',f'{X}{n}_c.mp4'],stdin=subprocess.PIPE); o=[]; F=frames(n)
    for i,(f,q) in enumerate(zip(F,Q)):
        q=q.mean(0)+(q-q.mean(0))*c.get('big',1.0)
        u=ui(i/cfg.FPS); h,w=u.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q.astype(np.float32)); k=max(1,np.hypot(*(q[1]-q[0]))/w); u2=cv2.GaussianBlur(u,(0,0),.45*w/np.hypot(*(q[1]-q[0]))) if w>1.3*np.hypot(*(q[1]-q[0])) else u; W_=cv2.warpPerspective(u2,M,(FW,FH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((FH,FW),np.uint8); cv2.fillConvexPoly(m,(q*16).astype(np.int32),255,cv2.LINE_AA,4); a=(np.minimum(bright(f,q,c['th'],c['grow']),m).astype(np.float32)/255)[...,None]; f=np.clip(f*(1-a)+W_.astype(np.float32)*np.float32(c.get('lit',.97))*a,0,255).astype(np.uint8); p.stdin.write(f.tobytes())
        if i in np.linspace(0,len(F)-1,5).astype(int): o.append(cv2.resize(f,None,fx=.38,fy=.38,interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); cv2.imwrite(f'{cfg.WORK}/{n}_comp.jpg',np.hstack(o)); print(n+'_c.mp4 ready, look at work/'+n+'_comp.jpg')
def ruler(n):
    F=frames(n); o=[]
    for i in(0,len(F)//2,len(F)-1):
        f=F[i].copy()
        for x in range(0,FW,100): cv2.line(f,(x,0),(x,FH),(0,255,255) if x%500==0 else (0,140,140),1); cv2.putText(f,str(x),(x+3,24),0,.7,(0,255,255),2)
        for y in range(0,FH,100): cv2.line(f,(0,y),(FW,y),(0,255,255) if y%500==0 else (0,140,140),1); cv2.putText(f,str(y),(3,y-4),0,.7,(0,255,255),2)
        cv2.putText(f,f'frame {i}',(20,FH-20),0,1.4,(0,255,0),3); o.append(cv2.resize(f,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'{cfg.WORK}/{n}_f.jpg',np.hstack(o)); print(f'work/{n}_f.jpg')
if __name__=='__main__': {'frames':ruler,'track':track,'comp':comp}[sys.argv[1]](sys.argv[2])
