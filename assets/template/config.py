"""Everything that belongs to one project lives here. The other files should not need client details."""
import os
ROOT=os.path.dirname(os.path.abspath(__file__))
P=lambda *a: os.path.join(ROOT,*a)

# ---- raw footage: short name -> file. Never edit the originals in place.
RAW={'a':'/path/to/raw_1.mov'}
FACE={'a':(.50,.38)}              # face centre in each raw clip, as a fraction of width and height (prep/4_matte.py suggests it)
BASE_W=1620                       # presenter footage is stored at this width: 1620 for 4K sources, 1080 for 1080p sources
GRADE="curves=all='0/0 0.12/0.08 0.5/0.52 0.82/0.875 1/1',eq=saturation=1.02,unsharp=5:5:.45"     # ffmpeg grade for the presenter
TAIL=None                         # ('a',93.30,.78,2.6,52) = clip, start, seconds, slow-down, frames: a held pose after the last word
CLUTTER={}                        # only if a thing behind the head sticks to the cut-out (an award, a lamp): {'a':[(x0,y0,x1,y1)]} as fractions of the raw frame; prep/6_cutout.py is stricter there

# ---- type. S = heavy Bangla display face, T = clean Bangla text face, LATIN = every English word, set in capitals
FONT_S=P('fonts','display-bangla.ttf')
FONT_T=P('fonts','text-bangla.ttf')
FONT_LATIN=P('fonts','latin.ttf')      # Bebas Neue unless the user chose another
LATIN_SCALE=None                  # None = measured for each Bangla face, so the capitals meet its top bar; or a number such as .965

# ---- brand
# The colour of captions, bars, light leaks and the call to action. An (R,G,B), a '#RRGGBB', or one of the ready names in colors.py: lime, orange, crimson, gold, sky, emerald.
# It is the user's choice: take the one they gave, or read it from their logo, or ask and show them `python3 tools/palette.py colours.jpg`. Never ship a colour nobody chose.
BRAND=None
CAPTION_STOPS=None                # caption gradient on dark footage, top to bottom: None = made from BRAND, or your own ((0,(r,g,b)),(.24,...),(.50,...),(.78,...),(1,...))
ROOM=None                         # tint of the room behind the presenter: None = cool blue, or an (R,G,B) / name, for example (24,138,104) for a green room with lime text
INK=(22,21,24)                    # near-black for panels and text on light
RED=(206,14,45)                   # "wrong / old way" only
SITE='yoursite.com'               # shown in capitals in the corner label and the call to action
SITE_LINE='ভর্তি হতে ভিজিট করুন'       # small line above the corner label
BADGE=P('ui','badge.png')         # round logo, top right
LOGO=P('ui','logo_light.png')     # full logo for dark or coloured backgrounds, transparent PNG

# ---- folders made or filled during the project
WORK=P('work'); CLIPS=P('clips'); PHOTOS=P('photos'); LOGOS=P('logos'); UI=P('ui')
SFX=os.environ.get('REEL_SFX',P('sfx'))        # copied from the skill's assets/sfx
MUSIC='music_bed.mp3'

# ---- output
FPS=30
END=None                          # seconds; None = end of the footage plus the tail
SAFE=(65,269,1015,1248)           # Meta's Reels ad zone on 1080x1920: 14% top, 35% bottom, 6% each side (x0,y0,x1,y1). Every caption, logo, list and button in every scene stays inside
LOUDNESS=-13.6
