"""Contact sheet of Pexels videos or photos, so clips are chosen with the eyes and not by their titles.
python3 tools/stock.py out.jpg ids.txt            ids.txt: one per line, "<video id>/<thumbnail path>" as in https://images.pexels.com/videos/<this part>, or just a photo id
Collect the ids from the search pages with the browser or web search. Skip anything labelled AI-generated."""
import sys,subprocess,cv2,numpy as np,concurrent.futures as cf,tempfile,os
T=tempfile.mkdtemp()
def get(p):
    i=p.split('/')[0]; u=f'https://images.pexels.com/videos/{p}?auto=compress&cs=tinysrgb&w=300' if '/' in p else f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=300'; o=f'{T}/{i}.jpg'; subprocess.run(['curl','-sL','--max-time','25','-o',o,u],check=False); return i,cv2.imread(o) if os.path.exists(o) else None
L=open(sys.argv[2]).read().split(); n,h,w=8,330,230; o=[]
with cf.ThreadPoolExecutor(6) as e:
    for i,im in e.map(get,L):
        if im is None: print('no picture for',i); continue
        k=max(h/im.shape[0],w/im.shape[1]); q=cv2.resize(im,(int(np.ceil(im.shape[1]*k)),int(np.ceil(im.shape[0]*k)))); x=(q.shape[1]-w)//2; q=q[:h,x:x+w].copy(); cv2.putText(q,i,(4,h-8),0,.55,(0,255,255),2); o.append(q)
assert o,'nothing loaded'; k=len(o); o+=[o[0]*0]*(-len(o)%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,85]); print(k,'pictures ->',sys.argv[1])
