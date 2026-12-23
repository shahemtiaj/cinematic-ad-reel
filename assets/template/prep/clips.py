"""Stock or user footage -> clips/<name>.mp4 at 1188x2112, 30 fps (10% larger than the frame, so slow pushes stay sharp).   python3 prep/clips.py [name ...]
CLIPS: name -> (file in clips/raw, start s, length s, crop centre x, crop centre y, zoom, speed, ffmpeg eq). Give each clip about 0.5 s more than the scene needs (handles for transitions)."""
import subprocess,sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
DARK='gamma=.86:contrast=1.08:saturation=.95'          # one shared mood: a little darker and calmer than the source, so captions glow
CLIPS={
 #'office':('12893572.mp4',3.0,2.0,.55,.5,1.0,1.25,DARK),
}
def prep(n):
    p,s,d,fx,fy,z,sp,eq=CLIPS[n]; src=f'{cfg.CLIPS}/raw/{p}'; w,h=[int(x) for x in subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')[:2]]; ch=min(h,w*16/9)/z; cw=ch*9/16; x=min(max(0,fx*w-cw/2),w-cw); y=min(max(0,fy*h-ch/2),h-ch)
    if ch<1000: print(f'warning: {n} uses only {int(ch)} px of height and will look soft; find a larger file or zoom less')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-i',src,'-an','-vf',f"setpts=PTS/{sp},fps={cfg.FPS},crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)},scale=1188:2112:flags=lanczos{',unsharp=5:5:.6' if ch<1900 else ''},eq={eq},format=yuv420p",'-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','12','-g','15',f'{cfg.CLIPS}/{n}.mp4'],check=True); print(n,flush=True)
if __name__=='__main__':
    for n in sys.argv[1:] or CLIPS: prep(n)
