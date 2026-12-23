"""Photos -> photos/<name>.png graded at 1296x2304; with a person also the cut-out (_m.png) and a filled background (_bg.png) so Photo.draw can move them apart (2.5D).   python3 prep/photos.py [name ...]
PHOTOS: name -> (file in photos/raw, crop centre x, y, zoom, person in front? 1/0, exposure, saturation)"""
import cv2,numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
from PIL import Image,ImageOps
PW,PH=1296,2304
PHOTOS={
 #'student':('8770667.jpg',.64,.5,1.0,1,.80,1.0),
}
S=None
def prep(n):
    global S
    p,fx,fy,z,per,ex,sat=PHOTOS[n]; im=np.array(ImageOps.exif_transpose(Image.open(f'{cfg.PHOTOS}/raw/{p}')).convert('RGB'))[...,::-1]; h,w=im.shape[:2]; ch=min(h,w*PH/PW)/z; cw=ch*PW/PH; x=np.clip(fx*w-cw/2,0,w-cw); y=np.clip(fy*h-ch/2,0,h-ch); raw=cv2.resize(np.ascontiguousarray(im[int(y):int(y+ch),int(x):int(x+cw)]),(PW,PH),interpolation=cv2.INTER_AREA if ch>PH else cv2.INTER_CUBIC); c=raw
    if ch<PH: c=cv2.addWeighted(c,1.5,cv2.GaussianBlur(c,(0,0),1.6),-.5,0)
    f=c.astype(np.float32)/255; g=f@np.array([.114,.587,.299],np.float32); f=np.clip((g[...,None]*(1-sat)+f*sat)*ex,0,1); f=f+(f*f*(3-2*f)-f)*.35; f*=np.array([1.04,1.0,.985],np.float32); yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32); f*=(1-.42*np.clip((((xx/PW-.5)/.62)**2+((yy/PH-.5)/.66)**2)-.35,0,1))[...,None]; c=np.clip(f*255,0,255).astype(np.uint8); cv2.imwrite(f'{cfg.PHOTOS}/{n}.png',c)
    if per:
        if S is None: import onnxruntime as ort; S=ort.InferenceSession(cfg.P('models','rvm_resnet50_fp32.onnx'),providers=['CPUExecutionProvider'])
        t=cv2.cvtColor(cv2.resize(raw,(720,1280),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2,0,1)[None]/255; r=[np.zeros((1,1,1,1),np.float32)]*4
        for _ in range(4): o=S.run(None,{'src':t,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.375],np.float32)}); r=o[2:]
        m=cv2.resize((np.clip(o[1][0,0],0,1)*255).astype(np.uint8),(PW,PH)); mm=cv2.dilate(cv2.resize(m,(PW//2,PH//2)),np.ones((13,13),np.uint8)); s4=cv2.resize(c,(PW//8,PH//8),interpolation=cv2.INTER_AREA); m4=(cv2.resize(mm,(PW//8,PH//8),interpolation=cv2.INTER_AREA)>8).astype(np.uint8); b=cv2.resize(cv2.inpaint(s4,m4,6,cv2.INPAINT_TELEA),(PW,PH),interpolation=cv2.INTER_CUBIC); a=cv2.GaussianBlur(cv2.resize(mm,(PW,PH)),(0,0),5).astype(np.float32)[...,None]/255
        cv2.imwrite(f'{cfg.PHOTOS}/{n}_bg.png',(c*(1-a)+b*a).astype(np.uint8)); cv2.imwrite(f'{cfg.PHOTOS}/{n}_m.png',m)
    print(n,flush=True)
if __name__=='__main__':
    for n in sys.argv[1:] or PHOTOS: prep(n)
