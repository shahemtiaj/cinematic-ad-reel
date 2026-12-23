"""python3 render.py out.mp4 [mix.wav]        renders all frames in parallel parts, joins them, adds the sound
   python3 render.py part.mp4 --range 120 300   one part only (frames), no sound"""
import sys,subprocess,time,os
def part(a,b,o):
    from timeline import frame,W,H,FPS
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-g','30','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-threads','2',o],stdin=subprocess.PIPE); t=time.time()
    for f in range(a,b):
        p.stdin.write(frame(f).tobytes())
        if (f-a)%150==0: print(f,round(time.time()-t,1),'s',flush=True)
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    if '--range' in sys.argv: i=sys.argv.index('--range'); part(int(sys.argv[i+1]),int(sys.argv[i+2]),sys.argv[1]); sys.exit()
    out=sys.argv[1]; wav=sys.argv[2] if len(sys.argv)>2 else None; assert not os.path.exists(out),f'{out} exists: use the next version number'
    from timeline import NF,FPS
    n=max(1,os.cpu_count() or 1); n=min(n,6); e=[round(NF*i/n) for i in range(n+1)]; J=[]
    for i in range(n): J.append(subprocess.Popen([sys.executable,os.path.abspath(__file__),f'work/part{i}.mp4','--range',str(e[i]),str(e[i+1])]))
    assert all(j.wait()==0 for j in J),'a part failed'
    open('work/parts.txt','w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(n)))
    subprocess.run(['ffmpeg','-v','error','-f','concat','-safe','0','-i','work/parts.txt',*(['-i',wav,'-map','0:v','-map','1:a','-c:a','aac','-b:a','256k'] if wav else []),'-c:v','copy','-t',f'{NF/FPS:.4f}','-movflags','+faststart',out],check=True); print('done',out,NF,'frames')
