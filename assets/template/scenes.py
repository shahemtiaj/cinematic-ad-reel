"""The scenes of this project, in order. This starter is a complete mini ad (hook, offer, product name, call to action) made only from presenter footage;
replace and extend it. Two full examples are in the skill: examples/course_ad_scenes.py and examples/security_ad_scenes.py (the newer one, use its layout habits).
Layout rule: everything readable stays inside the safe zone. Captions over the presenter hang from TOP (.top(TOP), settle_top), captions over footage stand on BOT (settle), lines of one block are 24 px apart."""
from kit import *
# ---- hook: a bolt of light re-lights the room; small line tucked onto a big gradient line; name plate behind the shoulder
def s_hook(d,t,f):
    f=min(f,lastf('hook')); F=relight(d,t,f,lerp(1.04,1.20,eo(t/.5,2.5))+.035*ramp(t,.5,2.2),px=lerp(0,-70,eio(ramp(t,w('hook',4)-.18,w('hook',4)+.15))))
    A=C('hook',lambda:(cap('আগামী দিনের','AI Engineer',ws('hook',0,1),w('hook',2),0,big=250,maxw=880,small=92).top(TOP),Label('হতে চান?',bg=OR,fg=(255,255,255),size=74),ev('label',w('hook',4),1)))
    A[1].draw(d,826,868,t,w('hook',4)); F.person(d); shade(d,top=.55*io(t,0,.4),th=.36); A[0].draw(d,t)
# ---- offer: streak of light around him, silhouette strobe on the key word
T_OFFER=seg('offer')/FPS
def s_offer(d,t,f):
    F=Face(d,f,lerp(1.14,1.22,ramp(t,T_OFFER,T_OFFER+1.6)),.475,'cool'); arcline(d,540,1020,ramp(t,T_OFFER+.35,T_OFFER+1.12)); ts=w('offer',2)
    if not sil(F,d,t,ts): F.person(d)
    shade(d,top=.6,th=.38); C('of',lambda:(cap('তাই আমরা','নিয়ে এসেছি',ws('offer',0,1),ws('offer',2,3),0,big=230,mode='word',maxw=880,small=96).top(TOP),ev('arc',T_OFFER+.35,1),ev('strobe',ts,1))[0]).draw(d,t)
# ---- the product name builds up behind his head. With footage at hand, use buildup() over two or three real shots instead. The orange poster is for the end only.
T_NAME=w('offer',4)-.12 if WT else T_OFFER+1.8
def s_name(d,t,f):
    A=C('nm',lambda:(settle_top([tx('AI','S',230,540,0,'c','od','word',w('offer',4),maxw=930),tx('Engineering','S',330,540,0,'c','od','word',w('offer',5),maxw=930)],TOP),settle([tx('Program','S',200,540,0,'c','w','word',w('offer',6),maxw=930)],BOT)))
    fi=min(f,lastf('offer')); F=Face(d,fi,lerp(.98,1.05,ramp(t,T_NAME,T_NAME+2)),.415,'cool'); shade(d,top=.7,th=.5); [x.draw(d,t) for x in A[0]]; F.person(d); veil(d,A[1][0].ink()[0]+30,.80,end=.30,rise=170,hold=1230); A[1][0].draw(d,t)
# ---- call to action: caption and address bar inside the safe zone, then the closing poster
T_CTA=seg('cta')/FPS; T_END=T_CTA+1.55
def s_cta(d,t,f):
    F=Face(d,f,lerp(.98,1.03,ramp(t,T_CTA,T_END)),.445,'cool'); F.person(d); shade(d,top=.6,th=.38); shade(d,bot=.5,bh=.4)
    C('ct',lambda:(cap('আজই','ভর্তি হন',w('cta',0),ws('cta',1,2),0,big=250,mode='word',small=104).top(TOP),ev('typing',T_CTA+.85,1)))[0].draw(d,t); urlbar(d,t,T_CTA+.68,1172,.48,150)
def s_end(d,t,f):
    T=T_END; poster(d); logo(d,306,1,372); l1=C('l1',lambda:tx('AI Engineering Program','S',400,540,444,'c','fs','word',[T+.05,T+.15,T+.25],maxw=944)); l1.draw(d,t)
    tmp=np.empty((H,W,3),np.uint8); F=pface(tmp,f,.815+.03*ramp(t,T,T+3),l1.bb[3]+10,'cta',(1-eo(ramp(t,T,T+.5)))*380); drop(d,F); F.person(d)
    q=eio(ramp(t,T+.35,T+.70)); tc=T+1.45; Y0,Y1=884,1264
    A=C('cta',lambda:(tx('আজই ভর্তি হন','S',142,540,1037,'c','wh','word',[T+.55,T+.65,T+.75],maxw=900),tx('২৬টি লাইভ ক্লাস  ·  ১০টি Project','S',52,540,1109,'c','wh','word',[T+.85+.05*i for i in range(9)],maxw=900,snd=.4),ev('swoosh',T+.28,1),ev('typing',T+.75,.8),ev('mouse',tc,1),ev('success',tc+.08,1)))
    if q>0: y=int(lerp(H,Y0,q)); dy=y-Y0; d[y:min(H,Y1+dy)]=INKB; A[0].draw(d,t,dy=dy); urlbar(d,t,T+.70,1191,.40,106,clk=tc,r=1.12); A[1].draw(d,t,dy=dy); cursor(d,t,T+1.07,tc,(930,1280))
# ---- order: (first frame, scene, transition INTO it). circle cx cy | curve | up | push | zoom | leak seed | burn | orb cx cy | blur | None = straight cut
END=T_END+2.9
CUTS=[(0,s_hook,None),(seg('offer'),s_offer,('leak',1)),(F_(T_NAME),s_name,('zoom',)),(seg('cta'),s_cta,('leak',5)),(F_(T_END),s_end,('up',))]
def hud_mode(fn,t):
    """corner label: 0 dark footage, 1 light stage, 2 brand poster, None hidden (the closing poster keeps its top 14% clear)"""
    return None if fn is s_end else 0
