"""Shows the user what their ad looks like in different brand colours, so they can choose.
python3 tools/palette.py colours.jpg                          the ready-made colours
python3 tools/palette.py colours.jpg '#E98249' 12,120,220     your own ones, for example from a logo (names from colors.py work too)
python3 tools/palette.py --logo logo.png                      prints the main colours of a logo
Each card: corner label, caption, brand bar and light scene."""
import sys,os,subprocess,tempfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R)
import colors
def card(o,name):
    import cv2,numpy as np,config as cfg
    from engine import W,H,Tx,Cap,shade,BR,ONB,OR,STG,label,font,fit,INKB
    d=np.empty((H,W,3),np.uint8); d[:]=np.linspace(46,14,H)[:,None,None]
    s=label(cfg.SITE,OR,ONB,size=60,r=4,sh=0); s.put(d,22,40)
    try:
        from kit import cap; c=cap('আপনার','ব্র্যান্ড',-9,-9,560,big=430,box=False,maxw=930,small=118,mode='word')
    except BaseException: c=Cap('আপনার','ব্র্যান্ড',-9,-9,560,big=430,box=False,maxw=930,small=118,mode='word')
    c.draw(d,9); Tx('Colour','S',fit('Colour','S',930,330),540,890,'c','od','word',-9).draw(d,9)
    d[1010:1200]=BR; z=Tx('আজই ভর্তি হন','S',150,540,0,'c','wh','word',-9,maxw=900); z.shift(1105-sum(z.ink())/2); z.draw(d,9)
    d[1230:1560]=(239,242,243); z=Tx('ব্র্যান্ড Colour','S',210,540,0,'c','ol','word',-9,maxw=900); z.shift(1395-sum(z.ink())/2); z.draw(d,9)
    d[1590:]=INKB; h='#%02X%02X%02X'%OR; Tx(name if not name.startswith('#') and ',' not in name else 'your colour','S',150,540,1745,'c','w','word',-9).draw(d,9); Tx(h,'S',90,540,1855,'c','wp','word',-9).draw(d,9)
    cv2.imwrite(o,cv2.resize(d,(405,720),interpolation=cv2.INTER_AREA))
def logo(p):
    """main colours of a logo, greys left out"""
    import cv2,numpy as np
    im=cv2.imread(p,-1); assert im is not None,p; im=im[:,:,None].repeat(3,2) if im.ndim==2 else im; a=im[...,3]>128 if im.shape[2]==4 else np.ones(im.shape[:2],bool); q=im[...,:3][a].astype(int); q=q[q.max(1)-q.min(1)>50]
    if not len(q): print('no colour in this logo, only grey, black or white: ask the user'); return
    k,i,n=np.unique(q//24,axis=0,return_inverse=True,return_counts=True); i=i.ravel(); out=[]
    for j in np.argsort(-n):
        if n[j]<.03*len(q) and out: break
        c=tuple(int(x) for x in np.median(q[i==j],axis=0)[::-1])
        if all(sum(abs(x-y) for x,y in zip(c,o))>90 for o in out): out.append(c); print('#%02X%02X%02X'%c,c,f'{n[j]/len(q):.0%}')
        if len(out)==4: break
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='--card': card(a[1],a[2]); sys.exit()
    if a[0]=='--logo': logo(a[1]); sys.exit()
    import cv2,numpy as np
    N=a[1:] or list(colors.PALETTES); T=tempfile.mkdtemp(); I=[]
    for i,n in enumerate(N):
        c=colors.parse(n); subprocess.run([sys.executable,os.path.abspath(__file__),'--card',f'{T}/{i}.png',n],check=True,env={**os.environ,'REEL_BRAND':'%d,%d,%d'%c}); I.append(cv2.copyMakeBorder(cv2.imread(f'{T}/{i}.png'),6,6,6,6,cv2.BORDER_CONSTANT,value=(24,22,20)))
    w=min(3,len(I)) if len(I)<7 else 4
    while len(I)%w: I.append(I[0]*0+22)
    cv2.imwrite(a[0],np.vstack([np.hstack(I[i:i+w]) for i in range(0,len(I),w)]),[1,92]); print(a[0],': '+', '.join(N))
