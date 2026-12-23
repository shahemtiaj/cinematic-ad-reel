"""Find more CC0 sounds on Freesound.
python3 tools/sfx_find.py "fast swoosh" 0.2 1.2          list: id, seconds, title (only Creative Commons 0, only that length)
python3 tools/sfx_find.py get 60000 sw                   saves sfx/sw_60000.mp3 after checking the licence on the sound's own page, and adds the credit line"""
import subprocess,re,html,urllib.parse,sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import config as cfg
g=lambda u:subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
if sys.argv[1]=='get':
    i,role=sys.argv[2:4]; t=g(f'https://freesound.org/s/{i}/'); assert 'publicdomain/zero' in t,'this sound is not CC0'; mp=re.search(r'data-mp3="([^"]*)"',t).group(1).replace('-lq','-hq'); ti=html.unescape(re.search(r'<title>(.*?)</title>',t,re.S).group(1)).replace('Freesound - ','').replace('|','/').strip(); o=f'{cfg.SFX}/{role}_{i}.mp3'; subprocess.run(['curl','-sL','-m','60','-o',o,mp],check=True); open(cfg.SFX+'/CREDITS.md','a').write(f'| {role}_{i}.mp3 | {ti} | | https://freesound.org/s/{i}/ |\n'); print(o,ti,'- register it in sound.py with b(...)')
else:
    q,a,b=sys.argv[1:4]; t=g('https://freesound.org/search/?'+urllib.parse.urlencode(dict(q=q,f=f'license:"Creative Commons 0" duration:[{a} TO {b}]')))
    for x in re.split(r'(?=data-sound-id=")',t)[1:]:
        x=x[:4000]; i,d,ti=[re.search(p,x) for p in(r'data-sound-id="(\d+)"',r'data-duration="([\d.]+)"',r'data-title="([^"]*)"')]
        if ti: print(i.group(1),f'{float(d.group(1)):.2f}s' if d else '',html.unescape(ti.group(1))[:70])
