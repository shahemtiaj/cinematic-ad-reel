#!/usr/bin/env python3
"""Looks at the fonts a user has put into the project folder and says which can carry the captions.

python3 scripts/check_fonts.py <folder or font files ...> [--out font_check]

Reads .ttf .otf .ttc, also inside .zip files (they are unpacked into the --out folder). For every font: does it hold Bangla in Unicode, do conjuncts join (যুক্তাক্ষর),
is it an old Bijoy/ANSI font, does it hold Latin, how heavy is it, may the file be passed on. Writes <out>/font_check.jpg: the suggested pair on top, the user's fonts below, all with the same words.
Exit code 0: usable Bangla or Latin fonts found; 3: no fonts found, use the bundled pair without asking; 4: fonts found but none is usable."""
import sys,os,re,zipfile,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont,features
from fontTools.ttLib import TTFont,TTCollection
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); UN=os.path.join(HERE,'assets','fonts','UNBangla-Bold.ttf'); BE=os.path.join(HERE,'assets','fonts','BebasNeue-Regular.ttf'); EXT=('.ttf','.otf','.ttc')
a=sys.argv[1:]; out='font_check'
if '--out' in a: i=a.index('--out'); out=a[i+1]; del a[i:i+2]
if not a: sys.exit(__doc__)
if not features.check('raqm'): sys.exit('Pillow has no RAQM layout engine, Bangla cannot be judged. Reinstall pillow from PyPI.')
NEED=[*range(0x985,0x98C),0x98F,0x990,0x993,0x994,*range(0x995,0x9A9),*range(0x9AA,0x9B1),0x9B2,*range(0x9B6,0x9BA),*range(0x9BE,0x9C4),0x9C7,0x9C8,0x9CD,0x9CE,0x981,0x982,0x983,*range(0x9E6,0x9F0)]
CONJ=['ক্ষ','ঞ্জ','স্ট','ন্ত','ত্র','ব্য','র্ক','ঙ্গ']
def collect(paths):
    f=[]
    def one(p):
        l=p.lower()
        if os.path.basename(p).startswith('._'): return
        if l.endswith(EXT): f.append(p)
        elif l.endswith('.zip') and zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    b=os.path.basename(n)
                    if b.lower().endswith(EXT) and not b.startswith('._') and '__MACOSX' not in n:
                        os.makedirs(out+'/unpacked',exist_ok=True); q=os.path.join(out,'unpacked',b)
                        with open(q,'wb') as o: o.write(z.read(n))
                        f.append(q)
    for p in paths:
        if os.path.isdir(p):
            for r,d,n in os.walk(p):
                d[:]=[x for x in d if not x.startswith('.') and x not in('node_modules','unpacked','sfx','clips')]
                for x in sorted(n): one(os.path.join(r,x))
        elif os.path.exists(p): one(p)
    return f
def ink(p,t,s=400,idx=0):
    im=Image.new('L',(s*max(3,len(t)),s*3)); ImageDraw.Draw(im).text((s,s*2),t,font=ImageFont.truetype(p,s,index=idx,layout_engine=ImageFont.Layout.RAQM),fill=255,anchor='ls'); return np.array(im)>128
def look(p):
    r=dict(path=p,bangla=False,latin=False,note=[]); t=TTCollection(p).fonts[0] if p.lower().endswith('.ttc') else TTFont(p,lazy=True); n=lambda i:(t['name'].getDebugName(i) or '').strip(); r['name']=(n(16) or n(1) or os.path.basename(p))+' '+(n(17) or n(2)); c=t.getBestCmap() or {}; have=[u for u in NEED if u in c]
    lic=' '.join((n(13),n(0),n(14))).lower(); r['share']='may be passed on (Open Font License)' if 'open font' in lic or 'scripts.sil.org' in lic else 'check its licence before passing the file on'
    r['latin']=all(u in c for u in range(65,91)) and 'M' in map(chr,c)
    if len(have)>=.9*len(NEED):
        r['bangla']=True; miss=[chr(u) for u in NEED if u not in c]; miss and r['note'].append('missing: '+' '.join(miss)); bad=[]
        for x in CONJ:
            if np.array_equal(ink(p,x),ink(p,x.replace('\u09cd','\u09cd\u200c',1))): bad.append(x)
        if len(bad)>2: r['note'].append('conjuncts do not join: '+' '.join(bad)); r['bangla']=False
        elif bad: r['note'].append('look at '+' '.join(bad))
        m=ink(p,'কমল'); y,x=np.where(m); r['heavy']=round(float(m[y.min():y.max()+1,x.min():x.max()+1].mean()),2)
    elif have: r['note'].append(f'only {len(have)} of {len(NEED)} Bangla letters')
    elif re.search(r'(MJ\b|ANSI|Bijoy|Sutonny|OMJ)',r['name']+' '+os.path.basename(p),re.I): r['note'].append('old Bijoy/ANSI font: it cannot show Unicode text. Ask for the Unicode version'); r['latin']=False
    if r['bangla']==False and not r['latin'] and not r['note']: r['note'].append('neither Bangla nor Latin letters')
    return r
def runs(t): return [(m.group(),bool(re.match(r'[A-Za-z]',m.group()))) for m in re.finditer(r'[A-Za-z][A-Za-z0-9 ]*[A-Za-z0-9]|[^A-Za-z]+',t)]
def line(d,x,y,t,size,b,l,fill):
    capb=lambda p,g,s:(lambda m:s*2-int(np.where(m.sum(1)>m.sum(1).max()*.5)[0][0]))(ink(p,g,s))/s
    k=capb(b,'ম',400)/capb(l,'H',400)*1.085
    for s,lat in runs(t): F=ImageFont.truetype(l if lat else b,round(size*(k if lat else 1)),layout_engine=ImageFont.Layout.RAQM); s=s.upper() if lat else s; d.text((x,y),s,font=F,fill=fill,anchor='ls'); x+=F.getlength(s)
    return x
def sheet(rows):
    H=345; im=Image.new('RGB',(1500,H*len(rows)),(20,19,24)); d=ImageDraw.Draw(im)
    for i,(lab,b,l,top) in enumerate(rows):
        y=i*H; i and d.line((40,y,1460,y),fill=(70,68,76),width=2); d.text((40,y+44),lab.upper(),font=ImageFont.truetype(BE,34),fill=(255,150,70) if top else (170,168,176),anchor='ls'); line(d,40,y+122,'আগামী দিনের Smart মানুষ',62,b,l,(255,255,255)); line(d,40,y+262,'AI ইঞ্জিনিয়ারিং ২৬টি',138,b,l,(255,98,20)); line(d,40,y+322,'ক্লাসের ব্যবহারকারী, স্ট্রাটেজি, Portfolio',40,b,l,(200,198,206))
    os.makedirs(out,exist_ok=True); im.save(out+'/font_check.jpg',quality=92)
F=[]; md=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest(); own={md(UN):'UN Bangla Bold',md(BE):'Bebas Neue'}; seen=set(); have=set()
for p in collect(a):
    k=md(p)
    if k in seen: continue
    seen.add(k)
    if k in own: have.add(own[k]); continue
    try: F.append(look(p))
    except Exception as e: F.append(dict(path=p,name=os.path.basename(p),bangla=False,latin=False,note=[f'cannot be read ({type(e).__name__})'],share=''))
if have: print('Already in the folder: '+' and '.join(sorted(have))+' (the same files as in the skill)')
if not F: print('No other fonts in there. Use the bundled pair, UN Bangla + Bebas Neue, without asking.' if have else 'No fonts in there. Use the bundled pair, UN Bangla + Bebas Neue, without asking.'); sys.exit(3)
for r in F: print(('OK   ' if r['bangla'] or r['latin'] else 'NO   ')+r['name']+'\n       '+' · '.join([x for x in(('Bangla, '+('heavy: headlines' if r['heavy']>=.48 else 'medium' if r['heavy']>=.42 else 'light: small lines only')) if r['bangla'] else '','Latin' if r['latin'] else '',*r['note'],r['share']) if x])+'\n       '+r['path'])
B=sorted((r for r in F if r['bangla']),key=lambda r:-r['heavy']); L=[r for r in F if r['latin'] and not r['bangla']]
sheet([('Suggested: UN Bangla + Bebas Neue (come with the skill)',UN,BE,1)]+[(f"{r['name']} + Bebas Neue",r['path'],BE,0) for r in B[:6]]+[(f"UN Bangla + {r['name']}",UN,r['path'],0) for r in L[:3]])
print(f'\nLook at {out}/font_check.jpg and show it to the user.\nSuggest: UN Bangla + Bebas Neue for the best result. They come with the skill, their licence allows every use, and the engine\'s sizes and spacing are set for Bebas Neue.')
if B:
    fam=[r for r in B if r['name'].split()[0]==B[0]['name'].split()[0]]      # small lines: a lighter cut of the same family, else the same font
    print(f"If the user prefers their own: bash scripts/new_project.sh <new folder> \"{B[0]['path']}\" \"{fam[-1]['path']}\""+(f" \"{L[0]['path']}\"" if L else ''))
sys.exit(0 if B or L else 4)
