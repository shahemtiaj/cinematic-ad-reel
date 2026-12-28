"""Brand colour: reading it, ready-made options, and what follows from it (caption gradient, readable lettering on it, the shade for light scenes)."""
# name: (brand colour, caption gradient on dark footage from top to bottom, tuned by eye)
PALETTES=dict(
 lime=((190,238,28),((0,(252,255,226)),(.24,(230,255,128)),(.50,(200,246,44)),(.78,(156,220,20)),(1,(96,176,12)))),
 orange=((253,73,0),((0,(255,206,164)),(.24,(255,160,92)),(.50,(255,112,34)),(.78,(255,82,8)),(1,(246,62,0)))),
 crimson=((240,20,62),((0,(255,220,212)),(.24,(255,140,138)),(.50,(255,62,88)),(.78,(238,18,62)),(1,(178,4,48)))),
 gold=((214,160,62),((0,(255,246,220)),(.24,(250,220,160)),(.50,(231,184,98)),(.78,(208,150,58)),(1,(172,112,34)))),
 sky=((40,170,255),((0,(228,246,255)),(.24,(150,216,255)),(.50,(72,184,255)),(.78,(28,152,246)),(1,(10,108,206)))),
 emerald=((22,200,120),((0,(224,255,238)),(.24,(140,246,194)),(.50,(48,222,144)),(.78,(18,190,112)),(1,(6,136,78)))))
ASK="""No brand colour chosen yet. Set BRAND in config.py:
  - the colour the user gave, as (R,G,B) or '#RRGGBB', or the main colour of their logo
  - or one of: """+', '.join(PALETTES)+"""
To let the user choose, make a picture of the options: python3 tools/palette.py colours.jpg"""
def parse(c):
    """name, '#RRGGBB', 'r,g,b' or (r,g,b) -> (r,g,b)"""
    if c is None: raise SystemExit(ASK)
    if isinstance(c,str):
        n=c.strip().lower()
        if n in PALETTES: return PALETTES[n][0]
        h=n.lstrip('#')
        try: c=tuple(int(h[i:i+2],16) for i in(0,2,4)) if len(h)==6 and ',' not in h else tuple(int(x) for x in h.split(','))
        except ValueError: raise SystemExit(f'BRAND {c!r} is not a colour. '+ASK)
    c=tuple(int(x) for x in c); assert len(c)==3 and all(0<=x<=255 for x in c),f'BRAND {c} is not an RGB colour'; return c
def mix(a,b,t): return tuple(int(round(x+(y-x)*t)) for x,y in zip(a,b))
def lum(c):
    """relative luminance, 0 black to 1 white (WCAG)"""
    q=[x/255/12.92 if x<=10 else ((x/255+.055)/1.055)**2.4 for x in c]; return .2126*q[0]+.7152*q[1]+.0722*q[2]
def contrast(a,b): x,y=sorted((lum(a),lum(b))); return (y+.05)/(x+.05)
def on(c,ink):
    """lettering that reads on a surface of colour c: white, or ink when the colour is bright"""
    return ink if contrast(c,(255,255,255))<2.8 else (255,255,255)
def stops(c):
    """caption gradient on dark footage for any colour. A dark brand colour is lifted until it glows on black"""
    for n,(p,s) in PALETTES.items():
        if tuple(c)==p: return s
    b=c
    if lum(b)<.17: k=255/max(1,max(c)); b=tuple(min(255,int(x*k)) for x in c)          # full strength first, so navy becomes blue and not grey
    while lum(b)<.17: b=mix(b,(255,255,255),.06)
    return ((0,mix(b,(255,255,255),.72)),(.24,mix(b,(255,255,255),.42)),(.50,mix(b,(255,255,255),.14)),(.78,b),(1,mix(b,(0,0,0),.16)))
def onlight(c):
    """the brand colour for big letters on an off-white scene, darkened until it reads"""
    if tuple(c)==PALETTES['lime'][0]: return (98,160,6)
    while contrast(c,(243,242,239))<2.9: c=mix(c,(0,0,0),.05)
    return c
