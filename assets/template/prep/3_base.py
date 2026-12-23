"""Cuts and grades the presenter pieces and joins them: work/base.mp4 (all key frames close together, so scenes can jump around).   python3 prep/3_base.py"""
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
from tl import TL
S=cfg.WORK+'/seg'; os.makedirs(S,exist_ok=True); BW=cfg.BASE_W; BH=BW*16//9
def hdr(p):
    """phones often film in HLG or Dolby Vision: without this step the picture comes out grey and washed out"""
    t=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=color_transfer','-of','csv=p=0',p],capture_output=True,text=True).stdout
    return 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,' if ('arib' in t or '2084' in t) else ''
def cut(p,ss,n,o,extra='',dur=None):
    crop='crop=min(iw\\,ih*9/16):min(ih\\,iw*16/9),'                      # portrait 9:16 window from whatever came in (rotation is applied by ffmpeg)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}',*(['-t',str(dur)] if dur else []),'-i',p,'-an','-vf',f'fps={cfg.FPS},{hdr(p)}{crop}scale={BW}:{BH}:flags=area:in_range=auto:out_range=tv,format=yuv420p,{cfg.GRADE}{extra},format=yuv420p','-frames:v',str(n),'-c:v','libx264','-preset','ultrafast','-crf','13','-g','15',o],check=True)
    k=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip().strip(',')); assert k==n,f'{o}: {k} frames, expected {n} (out point after the end of the clip?)'
L=[]
for i,s in enumerate(TL): o=f'{S}/{i:02d}.mp4'; cut(cfg.RAW[s['clip']],s['a'],s['n'],o); L.append(o); print(i,s['label'],flush=True)
if cfg.TAIL: c,ss,dur,slow,n=cfg.TAIL; o=f'{S}/tail.mp4'; cut(cfg.RAW[c],ss,n,o,f',setpts={slow}*PTS,minterpolate=fps={cfg.FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1',dur); L.append(o); print('tail',n)
open(S+'/l.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in L)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',S+'/l.txt','-c','copy',cfg.WORK+'/base.mp4'],check=True); print('work/base.mp4 ready')
