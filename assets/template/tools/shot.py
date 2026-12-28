"""HTML -> transparent PNGs: every element with class "a" and an id becomes ui/<id>.png.   python3 tools/shot.py ui/screens.html [scale]
Use it for screens that get placed on real devices, a prompt bar, the cursor, or a logo from an SVG."""
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
def brand(g):
    """the page follows BRAND in config.py: --b is the colour, --on the lettering that reads on it"""
    import config as cfg,colors
    b=colors.parse(cfg.BRAND); g.evaluate("([b,o])=>{let s=document.documentElement.style;s.setProperty('--b',b);s.setProperty('--on',o)}",['rgb(%d,%d,%d)'%b,'rgb(%d,%d,%d)'%tuple(colors.on(b,cfg.INK))])
p=os.path.abspath(sys.argv[1]); sc=float(sys.argv[2]) if len(sys.argv)>2 else 1; d=os.path.dirname(p); ch=next((x for x in('/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser') if os.path.exists(x)),None)
with sync_playwright() as w:
    b=w.chromium.launch(**({'executable_path':ch} if ch else {}),args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport=dict(width=1800,height=2400),device_scale_factor=sc); g.goto('file://'+p); brand(g); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    for i in g.evaluate("[...document.querySelectorAll('.a')].map(e=>e.id)"): g.locator('#'+i).screenshot(path=f'{d}/{i}.png',omit_background=True); print(i+'.png')
    b.close()
