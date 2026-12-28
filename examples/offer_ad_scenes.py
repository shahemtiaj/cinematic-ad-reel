"""Third finished example: a 33 s Bangla year-end offer (19 shots; the brand name is replaced), the approved layout after nine comments.
Copy from here: he stands in front of fireworks in the opening, a number that counts up behind his head, a dial of 24 marks around him, course tiles that get stamped, words kept clear of the laptop, a closing poster with the offer on one side and him on the other.
To run it, copy it over scenes.py in a project that has the same segments (offer_ad_segments.py), clips and logos."""
from kit import *
T0=lambda l:seg(l)/FPS
UI=cfg.UI+'/'
# ================================================================ 1 new year, new skill, ready?
TOP2,BOT2=271,1246                                      # the outermost lines of the safe zone (269 to 1248)
T27=.48
def s_ny(d,t,f):
    F=pface(d,f,lerp(1.06,1.12,ramp(t,0,1.2)),392,'hook',skip=0); foot(d,'ny',f,0,t,0,1.2,1.0,1.10,dy=-250); F.person(d); A=C('ny',lambda:(snug([tx('নতুন বছরে','S',360,540,900,'c','od','word',ws('hook',0,1),maxw=930)],BOT),ev('fire',.10,1),ev('fire',.66,.8))[0]); base(d,A,.86*ramp(t,.02,.36),rise=190); shade(d,top=.4,th=.2); A[0].draw(d,t)
    C('y27',lambda:near(A[0],Tx('2027','S',286,540,1500,'c','w','char',T27,stag=.035),26,True)).draw(d,t)          # the client marked this place himself, so it stands below the safe zone; everything else stays inside
T_SK=1.06
def s_skill(d,t,f):
    F=Face(d,min(f,lastf('ready')),lerp(1.16,1.22,ramp(t,T_SK,2.1)),.55,'cool'); F.person(d); shade(d,top=.62,th=.40)
    C('sk',lambda:cap('নতুন','স্কিল',w('hook',2),w('hook',3),0,big=290,mode='char',stag=.05,maxw=880,small=104).top(TOP)).draw(d,t)
def s_ready(d,t,f):
    a=T0('ready'); up=w('ready',4); F=Face(d,min(f,lastf('ready')),lerp(1.0,1.05,ramp(t,a,a+2.2)),.53,'cool',ky=92)
    A=C('rd',lambda:(cap('আপনি কি','প্রস্তুত',ws('ready',0,1),w('ready',2),0,big=260,mode='word',maxw=880,small=104,tout=2.90).top(TOP2),cap('নিজেকে','Upgrade',w('ready',3),up,0,big=330,maxw=880,small=104,stag=.03,c='করতে?',tc=w('ready',5)).top(TOP2),ev('riser',up,.6)))
    c=A[1].c
    if c.bb[0]>300: k=c.bb[0]-A[1].b.bb[0]; c.x-=k; c.bb=(c.bb[0]-k,c.bb[1],c.bb[2]-k,c.bb[3])
    polygraph(d,[(270,1290),(360,1370),(985,830)],clamp((eio(ramp(t,up-.05,up+.62))*1288-342)/946),th=26); F.person(d); shade(d,top=.62,th=.40); A[0].draw(d,t); A[1].draw(d,t)
# ================================================================ 2 the offer
def s_offer(d,t,f):
    foot(d,'spark',f,seg('offer'),t,4.1,5.8,1.0,1.12,dy=-250)
    A=C('of',lambda:(snug([tx('Year End','S',420,540,700,'c','w','word',ws('offer',0,1),maxw=930),tx('Offer চলছে','S',420,540,1100,'c','od','word',ws('offer',2,3),maxw=930)],BOT),ev('hit',w('offer',2),.9),ev('sparkler',4.24,1))[0]); base(d,A,.80,rise=170); shade(d,top=.4,th=.2); [x.draw(d,t) for x in A]
T_25=7.10
def s_courses(d,t,f):
    foot(d,'courses_c',f,seg('disc'),t,5.7,7.2,1.0,1.07,dy=70); shade(d,top=.96,th=.50); shade(d,bot=.5,bh=.35)
    A=C('co',lambda:snug([cap('YourBrand এর','সকল কোর্সে',[w('disc',0),w('disc',0)+.12],[w('disc',1)-.03,w('disc',2)-.10],0,big=340,box=False,mode='word',maxw=930,small=100)],top=TOP)); A[0].draw(d,t)
def s_25(d,t,f):
    n4=w('disc',4)+.02; F=Face(d,min(f,lastf('disc')),lerp(.90,.925,ramp(t,T_25,8.9)),.52,'warm',ky=34)
    N=C('n25',lambda:([Tx(x,'S',520,540,760,'c','od','word',-9,maxw=930) for x in('০৫%','১০%','১৫%','২০%')],Tx('২৫%','S',520,540,760,'c','od','word',-9,maxw=930)))
    A=C('n25b',lambda:(tx('পাচ্ছেন','T',104,82,TOP+80,'l','w','word',w('disc',3)),snug([tx('Discount','S',420,540,1200,'c','w','char',w('disc',6)-.10,maxw=500,stag=.03)],BOT2)[0],ev('riser',n4,.9),ev('hit',n4,1.),ev('success',n4+.06,.5)))
    shade(d,top=.72,th=.5); q=(t-T_25)/(n4-T_25); X=N[1] if q>=1 else N[0][max(0,min(3,int(q*4)))]
    k=1+.16*(1-eo((t-n4)/.22)) if q>=1 else .93+.05*q; dy=TOP+118-N[1].bb[1]; X.full.draw(d,540,(N[1].bb[1]+N[1].bb[3])/2+dy,k,0,1.); F.person(d)
    veil(d,A[1].ink()[0]+30,.86 if t>=w('disc',6)-.14 else .5,end=.30,rise=170,hold=1230); A[0].draw(d,t); A[1].draw(d,t)
    if 0<=t-n4<.35: burn(d,F_(t)-F_(n4))
# ================================================================ 3 the courses
def s_agent(d,t,f):
    a=T0('agent'); foot(d,'flow_c',f,seg('agent'),t,a,a+2.2,1.0,1.05,dy=125); shade(d,top=.90,th=.46); shade(d,bot=.45,bh=.35)
    A=C('ag',lambda:(snug([tx('AI Agent &','S',400,540,500,'c','w','word',ws('agent',0,1,2),maxw=850),tx('Automation','S',400,540,800,'c','od','char',w('agent',3),maxw=850,stag=.03)],top=TOP2),[ev('blip',a+x,.7) for x in(.17,.42,.77,1.02,1.27)])[0]); [x.draw(d,t) for x in A]
def s_agentic(d,t,f):
    a=T0('agentic'); foot(d,'draw',f,seg('agentic'),t,a,a+1.8,1.10,1.0,dy=-100); shade(d,top=.84,th=.52); shade(d,bot=.45,bh=.3)
    A=C('ac',lambda:snug([tx('Agentic AI','S',420,540,500,'c','w','word',ws('agentic',0,1),maxw=930),tx('Engineering','S',420,540,800,'c','od','char',w('agentic',2)-.05,maxw=930,stag=.025)],top=TOP)); [x.draw(d,t) for x in A]
def s_mkt(d,t,f):
    a=T0('mkt'); foot(d,'ads_c',f,seg('mkt'),t,a,a+1.9,1.0,1.06,dy=-150)
    A=C('mk',lambda:(snug([tx('AI Driven','S',230,82,700,'l','w','word',ws('mkt',0,1),maxw=930),tx('Digital','S',400,540,900,'c','od','word',w('mkt',2),maxw=930) if 0 else tx('Digital Marketing','S',400,540,900,'c','od','word',ws('mkt',2,3),maxw=930)],BOT),ev('scan',a+.25,.7))[0]); base(d,A,rise=200); shade(d,top=.5,th=.2); [x.draw(d,t) for x in A]
def s_wp(d,t,f):
    a=T0('wp'); foot(d,'shop',f,seg('wp'),t,a,a+1.6,1.0,1.10,dy=-40)
    A=C('wp',lambda:(snug([tx('WordPress &','S',300,290,700,'l','w','word',ws('wp',0,1),maxw=720),tx('E-commerce','S',420,540,900,'c','od','char',w('wp',2)-.14,maxw=930,stag=.025)],BOT),ev('label',w('wp',0),.8))[0]); base(d,A,rise=260); shade(d,top=.5,th=.2); [x.draw(d,t) for x in A]; pop(lgo('wordpress_w',178),d,166,(A[0].bb[1]+A[0].bb[3])/2-6,t,w('wp',0))
def s_cyber(d,t,f):
    a=T0('cyber'); foot(d,'hack',f,seg('cyber'),t,a,a+2.0,1.0,1.10,dy=-60)
    A=C('cy',lambda:(snug([tx('Cyber Security &','S',300,540,700,'c','w','word',ws('cyber',0,1,2),maxw=930),tx('Ethical Hacking','S',420,540,900,'c','od','word',[w('cyber',3),w('cyber',4)-.05],maxw=930)],BOT),ev('scan',a+.1,.6))[0]); base(d,A,rise=170); shade(d,top=.4,th=.2); [x.draw(d,t) for x in A]
def s_wpsec(d,t,f):
    a=T0('wpsec'); tl=w('wpsec',1); px=lerp(0,-150,eio(ramp(t,tl-.25,tl+.08))); F=Face(d,min(f,lastf('wpsec')),lerp(.92,.98,ramp(t,a,a+2.2)),.56,'cool',px=px)
    A=C('ws',lambda:(snug([tx('এবং WordPress','S',300,540,400,'c','w','word',ws('wpsec',0,1),maxw=930),tx('Security','S',400,540,700,'c','od','char',w('wpsec',2)-.03,maxw=930,stag=.03)],top=TOP),ev('whip',tl-.08,.8),ev('label',tl,1))[0])
    shade(d,top=.72,th=.44); pop(lgo('wordpress_w',300),d,850,1010,t,tl); F.person(d); [x.draw(d,t) for x in A]
# ---- all six courses at once: the discount is stamped on every one
CRS=[('flow_c',.52,'AI Agent','& Automation'),('draw',.62,'Agentic AI','Engineering'),('ads_c',.50,'AI Driven Digital','Marketing'),('shop',.28,'WordPress','& E-commerce'),('hack',.36,'Cyber Security','& Ethical Hacking'),(None,.5,'WordPress','Security')]
def wptile(tw_,th_):
    """tile without footage: the official logo on ink"""
    b=np.zeros((H,W,3),np.uint8); b[:]=(34,29,30); lgo('wordpress_w',190).draw(b,250,104,1,0,.95); return b[:th_,:tw_].copy()
def s_all(d,t,f):
    a=T0('all'); foot(d,'bgfw',f,seg('all'),t,a,a+2.4,1.0,1.08); d[:]=cv2.convertScaleAbs(d,alpha=1.25); veil(d,300,.72,end=0,rise=280,hold=1180); ti=w('all',3)-.10; y0=512; tw_,th_,g=468,232,14
    def mk():
        H_=snug([cap('সকল কোর্সে','থাকছে এই Discount',ws('all',0,1),[w('all',2),w('all',3)-.04,w('all',4)],0,big=300,box=False,mode='word',maxw=930,small=100,side='l')],top=TOP)
        L_=[tuple(Tx(l,'S',62,87+(i%2)*(tw_+g),y0+(i//2)*(th_+g)+th_-22-(1-j)*56,'l','wh','word',-9) for j,l in enumerate(c[2:])) for i,c in enumerate(CRS)]; P_=Tx('২৫%','S',82,540,700,'c','wh','word',-9)
        [ev('shutter' if i%2 else 'tick',a+.05+i*.06,.6) for i in range(6)]; [ev('pop2',ti+i*.075,1.) for i in range(6)]; ev('hit',ti+.02,.7); return H_,L_,P_
    H_,L_,P_=C('al',mk)
    for i,(n,cy,_,_) in enumerate(CRS):
        q=eo((t-(a+.02+i*.055))/.26)
        if q<=0: continue
        x=65+(i%2)*(tw_+g); y=y0+(i//2)*(th_+g)+int((1-q)*70); z=C('wptile',lambda:wptile(tw_,th_)) if n is None else None
        if n: im=CL(n).get(F_(t)-seg('all')+8+i*3); hh,ww=im.shape[:2]; k=tw_/ww*1.03; z=cv2.warpAffine(im,np.float32([[k,0,tw_/2-ww*k/2],[0,k,th_/2-hh*cy*k]]),(tw_,th_),flags=cv2.INTER_AREA)
        sh=np.clip((np.arange(th_)/th_-.10)/.9,0,1)[:,None,None]*.80+.12; z=(z*(1-sh)+np.array((12,8,7))*sh).astype(np.uint8); 
        y2=min(H,y+th_); r=d[y:y2,x:x+tw_]; r[:]=(r*(1-q)+z[:y2-y]*q).astype(np.uint8)
        for l in L_[i]: l.draw(d,9,dy=int((1-q)*70),op=q)
        s=(t-(ti+i*.075))/.18
        if s>0:
            e=back(s,2.2) if s<1 else 1; bw,bh=int(172*e),int(96*e); cx_,cy_=x+tw_-86,y+48; cv2.rectangle(d,(int(cx_-bw/2),int(cy_-bh/2)),(int(cx_+bw/2),int(cy_+bh/2)),BR,-1); P_.full.draw(d,cx_,cy_+1,max(.05,e),0,1)
    H_[0].draw(d,t)
# ================================================================ 4 live support
T_SUP=24.02
def dial(d,F,t,t0,t1,r=372):
    """24 marks behind his head light up one after another, like the hours of a day"""
    cx,cy=F.cx,F.cy+36; n=24*ramp(t,t0,t1)
    for i in range(24):
        an=math.radians(-90+15*i); on=i<n; c=BR if on else (92,84,80); k=1+.35*max(0,1-abs(n-i-1)) if on else 1; a,b=r-(46 if i%6 else 74)*k,r; p=lambda q:(int((cx+q*math.cos(an))*8),int((cy+q*math.sin(an))*8)); cv2.line(d,p(a),p(b),c,16 if i%6 else 22,cv2.LINE_AA,3)
def s_24(d,t,f):
    a=T0('sup'); ta=w('sup',2); F=Face(d,min(f,lastf('sup')),lerp(1.02,1.09,ramp(t,a,a+2.1)),.555,'cool',ky=50); dial(d,F,t,ta-.05,ta+.75); F.person(d); shade(d,top=.62,th=.40)
    C('s24',lambda:(cap('সাথে থাকছে','২৪ ঘণ্টার',ws('sup',0,1),ws('sup',2,3),0,big=300,mode='word',maxw=880,small=104).top(TOP2),[ev('tick',ta+.8*i/12,.45) for i in range(12)]))[0].draw(d,t)
def s_sup(d,t,f):
    foot(d,'agentp',f,F_(T_SUP),t,24.0,25.0,1.0,1.10,dy=-120); A=C('su',lambda:snug([tx('Live','S',420,82,800,'l','w','word',w('sup',4),maxw=930) if 0 else tx('Live Support','S',420,540,900,'c','od','word',ws('sup',4,5),maxw=930)],BOT)); base(d,A,rise=300); shade(d,top=.5,th=.2); A[0].draw(d,t)
# ================================================================ 5 learn
T_TR=26.20
def s_learn(d,t,f):
    a=T0('learn'); foot(d,'girl',f,seg('learn'),t,a,a+1.4,1.0,1.10,dy=-40); A=C('le',lambda:snug([cap('নতুন বছরে','শিখুন',ws('learn',0,1),w('learn',2),0,big=330,box=False,maxw=930,small=112,side='r',stag=.05)],BOT)); base(d,A,.88,rise=150); shade(d,top=.4,th=.18); A[0].draw(d,t)
def s_trend(d,t,f):
    F=Face(d,min(f,lastf('learn')),lerp(1.16,1.24,ramp(t,T_TR,T_TR+2)),.53,'cool'); arcline(d,540,1080,ramp(t,T_TR+.75,T_TR+1.5)); ts=w('learn',5)
    A=C('tr',lambda:(cap('Trendy ও','Demanding',ws('learn',3,4),ts,0,big=330,maxw=880,small=116,c='স্কিল',tc=w('learn',6),stag=.03).top(TOP),ev('arc',T_TR+.75,1),ev('strobe',ts,.9)))
    if not sil(F,d,t,ts): F.person(d)
    shade(d,top=.62,th=.40); A[0].draw(d,t)
# ================================================================ 6 call to action
T_END=29.36
def s_late(d,t,f):
    a=T0('cta'); foot(d,'sand',f,seg('cta'),t,a,a+1.2,1.0,1.12,dy=-250); A=C('la',lambda:snug([cap('তাই','দেরি না করে',w('cta',0),ws('cta',1,2,3),0,big=400,box=False,mode='word',maxw=930,small=116,side='l')],BOT)); base(d,A,rise=250); shade(d,top=.4,th=.2); A[0].draw(d,t)
def s_end(d,t,f):
    """closing poster: offer on the left, he stands on the right, the call to action sits below his face"""
    T=T_END; poster(d); logo(d,306,1,350)
    def mk():
        a=tx('Year End Offer','S',400,540,520,'c','fs','word',[T+.06,T+.14,T+.22],maxw=930); n=tx('২৫%','S',400,65,760,'l','fs','word',T+.42,maxw=470); c=tx('Discount','S',400,65,900,'l','fs','char',T+.60,maxw=470,stag=.025)
        a.shift(366-a.bb[1]); near(a,n,40,True); near(n,c,24,True); [ev('hit',T+.42,1),ev('success',T+.46,.4)]; return a,n,c
    a,n,c=C('en',mk); tmp=np.empty((H,W,3),np.uint8); F=pface(tmp,f,.90+.03*ramp(t,T,T+4),a.bb[3]+34,'cta',(1-eo(ramp(t,T,T+.5)))*380,cx=790); drop(d,F); F.person(d); a.draw(d,t); n.draw(d,t); c.draw(d,t)
    q=eio(ramp(t,T+.20,T+.54)); tc=T+2.12; Y0,Y1=1030,1268
    B=C('en2',lambda:(tx('আজই Admission নিন','S',126,540,1120,'c','wh','word',[T+.44,T+.52,w('cta',6)],maxw=930),ev('swoosh',T+.14,1),ev('typing',w('cta',7)-.02,.8),ev('mouse',tc,1),ev('success',tc+.08,1)))
    if q>0:
        y=int(lerp(H,Y0,q)); dy=y-Y0; d[y:min(H,Y1+dy)]=INKB; B[0].shift(0) if 0 else None; B[0].draw(d,t,dy=dy); urlbar(d,t,w('cta',7)-.14,1200,.42,96,clk=tc,r=1.16); cursor(d,t,tc-.40,tc,(935,1290))
# ---------------------------------------------------------------- order: (first frame, scene, transition INTO it)
END=33.26
CUTS=[(0,s_ny,None),(F_(T_SK),s_skill,('burn',)),(seg('ready'),s_ready,None),(seg('offer'),s_offer,('leak',1)),(seg('disc'),s_courses,('curve',)),(F_(T_25),s_25,('zoom',)),
 (seg('agent'),s_agent,('push',)),(seg('agentic'),s_agentic,('zoom',)),(seg('mkt'),s_mkt,('circle',540,1540)),(seg('wp'),s_wp,('leak',3)),(seg('cyber'),s_cyber,('burn',)),(seg('wpsec'),s_wpsec,('leak',5)),
 (seg('all'),s_all,('push',)),(seg('sup'),s_24,('leak',2)),(F_(T_SUP),s_sup,('zoom',)),(seg('learn'),s_learn,('blur',)),(F_(T_TR),s_trend,('leak',6)),(seg('cta'),s_late,('zoom',)),(F_(T_END),s_end,('up',))]
def hud_mode(fn,t): return None if fn is s_end else 0
