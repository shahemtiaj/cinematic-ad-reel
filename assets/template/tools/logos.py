"""Official tool logos as PNG from open icon packages (npm): lobehub icons for AI tools, devicon for developer tools.
python3 tools/logos.py openai claude gemini python docker      -> logos/<name>.png in colour, and logos/<name>_w.png in white for dark or brand-coloured backgrounds
The marks belong to their owners: use them only to name the tools the speaker really mentions, unchanged."""
import sys,os,re,subprocess,glob; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
from playwright.sync_api import sync_playwright
K=cfg.WORK+'/iconpk'; os.makedirs(K,exist_ok=True); os.makedirs(cfg.LOGOS,exist_ok=True)
if not os.path.isdir(K+'/node_modules'): subprocess.run(['npm','install','--silent','--no-audit','--no-fund','--ignore-scripts','--prefix',K,'@lobehub/icons-static-svg','devicon'],check=True)
LH=K+'/node_modules/@lobehub/icons-static-svg/icons/'; DV=K+'/node_modules/devicon/icons/'
def find(n,mono):
    c=[LH+n+'.svg',f'{DV}{n}/{n}-plain.svg',f'{DV}{n}/{n}-original.svg'] if mono else [LH+n+'-color.svg',f'{DV}{n}/{n}-original.svg',LH+n+'.svg']; return next((x for x in c if os.path.exists(x)),None)
ch=next((x for x in('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(x)),None)
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':ch} if ch else {}),args=['--no-sandbox']); g=b.new_page(viewport=dict(width=700,height=700))
    for n in sys.argv[1:]:
        for mono in(0,1):
            f=find(n,mono)
            if not f: print('not found:',n,'- similar:',[os.path.basename(x)[:-4] for x in glob.glob(LH+f'*{n[:4]}*.svg')][:8]); break
            s=re.sub(r'<\?xml.*?\?>','',open(f).read()); s=re.sub(r'<svg([^>]*)>',lambda m:'<svg'+re.sub(r'\s(width|height)="[^"]*"','',m.group(1))+' width="640" height="640">',s,count=1)
            if mono: s=re.sub(r'fill="#[0-9A-Fa-f]+"','fill="#fff"',s)
            g.set_content(f'<body style="margin:30px;background:transparent;color:{"#fff" if mono else "#000"}">{s}</body>'); g.screenshot(path=f"{cfg.LOGOS}/{n}{'_w' if mono else ''}.png",omit_background=True)
        else: print(n)
    b.close()
