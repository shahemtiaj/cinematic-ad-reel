"""Second finished example: a 97.6 s Bangla course ad on cyber security (50 shots; the brand name is replaced), version 2 after 14 comments.
This is the one to copy layout habits from: every caption inside the safe zone, lines 24 px apart, footage moved clear of the text, no poster in the middle.
To run it, copy it over scenes.py in a project that has the same segments (security_ad_segments.py), clips and logos."""
from kit import *
UI=cfg.UI+'/'; O2=(255,255,255)
# ================================================================ 1 every day: websites, software, APIs, finance under attack
def s_hook(d,t,f):
    f=min(f,lastf('hook')); z=lerp(1.04,1.20,eo(t/.5,2.5))+.03*ramp(t,.5,1.7); F=relight(d,t,f,z,px=lerp(0,-34,eio(ramp(t,.9,1.3))))
    A=C('hook',lambda:cap('এখন প্রতিনিয়ত','হাজার হাজার',[.06,.30],[.90,1.10],470,big=250,maxw=880,small=96,mode='word')); C('hook_',lambda:settle_top([A],TOP))
    F.person(d); shade(d,top=.55*io(t,0,.4),th=.38); A.draw(d,t)
def s_website(d,t,f):
    foot(d,'website',f,F_(1.64),t,1.5,2.5,1.0,1.10,dy=-120); A=C('h1',lambda:settle([tx('Website','S',430,540,1620,'c','od','char',1.64,stag=.03,maxw=930)],BOT)); base(d,A); shade(d,top=.45,th=.2); A[0].draw(d,t)
def s_software(d,t,f):
    foot(d,'software',f,F_(2.38),t,2.3,3.3,1.10,1.0,dy=-60); A=C('h2',lambda:(settle([tx('Software','S',430,540,1620,'c','od','char',2.40,stag=.03,maxw=930)],BOT),ev('shutter',2.38,.9))[0]); base(d,A); shade(d,top=.45,th=.2); A[0].draw(d,t)
def s_apis(d,t,f):
    foot(d,'apilap_c',f,F_(3.20),t,3.1,4.2,1.06,1.14,dy=-60); A=C('h3',lambda:(settle([tx('API','S',440,540,1680,'c','od','char',3.24,stag=.05,maxw=930)],BOT),ev('shutter',3.20,.9))[0]); base(d,A,.95,rise=260); shade(d,top=.55,th=.25); A[0].draw(d,t)
def s_finance(d,t,f):
    foot(d,'finance',f,F_(4.06),t,4.0,5.5,1.0,1.10,dy=-170); A=C('h4',lambda:settle([cap('এবং','Financial',3.95,w('hook',8),1500,big=390,box=False,side='l',maxw=930,small=110,stag=.035),tx('System','S',300,540,1770,'c','od','word',w('hook',9),maxw=930)],BOT)); base(d,A,rise=230); shade(d,top=.45,th=.2)
    A[0].draw(d,t); A[1].draw(d,t)
def s_attack(d,t,f):
    foot(d,'attack',f,F_(5.44),t,5.4,6.6,1.0,1.12); A=C('h5',lambda:(settle([tx('Cyber','S',330,540,1420,'c','od','word',5.46,maxw=930),tx('Attack','S',400,540,1770,'c','od','char',w('hook',11),stag=.03,maxw=930)],BOT),ev('hit',w('hook',11)+.03,1),ev('wrong',5.46,.7))[0]); base(d,A); shade(d,top=.45,th=.2)
    A[0].draw(d,t); A[1].draw(d,t)
# ================================================================ 2 not enough skilled people
def s_amaze(d,t,f):
    face(d,t,'short',1.18,1.42)
    C('am',lambda:cap('কিন্তু','অবাক করা ব্যাপার',w('short',0),ws('short',1,2,3),462,big=210,mode='word',maxw=880,small=100,side='l').top(TOP)).draw(d,t)
def s_dhaka(d,t,f):
    foot(d,'dhaka',f,F_(8.02),t,7.9,9.4,1.0,1.10,off=8,dy=-60); A=C('dh',lambda:settle([cap(None,'বাংলাদেশে',0,w('short',5),1560,big=330,box=False,maxw=930,c='এখনো',tc=w('short',6),stag=.045)],BOT)); base(d,A); shade(d,top=.5,th=.2); A[0].draw(d,t)
def s_pro(d,t,f):
    foot(d,'pro',f,F_(9.30),t,9.2,12.0,1.0,1.12); A=C('pr',lambda:settle([cap('Skilled','Cyber Security',w('short',7),ws('short',8,9),1510,big=300,box=False,side='l',mode='word',maxw=930,small=130),tx('Professional','S',330,540,1752,'c','w','char',w('short',10),stag=.035,maxw=930)],BOT)); base(d,A); shade(d,top=.5,th=.2)
    A[0].draw(d,t); A[1].draw(d,t)
def s_empty(d,t,f):
    foot(d,'empty',f,F_(11.96),t,11.8,13.5,1.10,1.0); shade(d,top=.93,th=.60); shade(d,bot=.5,bh=.25)
    A=C('em',lambda:(cap('যথেষ্ট','অভাব',w('short',11),w('short',12),590,big=460,box=False,mode='char',maxw=900,small=120,stag=.05),tx('রয়েছে','T',120,985,742,'r','w','word',w('short',13)),ev('wrong',w('short',12),.6),0)); C('em_',lambda:settle_top(A[:2],TOP,22)); A[0].draw(d,t); A[1].draw(d,t)
# ================================================================ 3 why
def s_why(d,t,f):
    face(d,t,'why',1.36,1.62,fy=.49,pix=1)
    C('why',lambda:cap(None,'কেন জানেন?',0,ws('why',0,1),440,big=260,mode='word',maxw=880).top(TOP)).draw(d,t)
def s_attacker(d,t,f):
    foot(d,'attacker',f,F_(14.32),t,14.2,15.6,1.0,1.10,dy=-40); A=C('at',lambda:(settle([cap('কারণ','Attacker',w('why',2)-.02,w('why',3),1620,big=430,box=False,side='l',maxw=930,small=120,stag=.035)],BOT),ev('hit',w('why',3)+.02,.7))[0]); base(d,A); shade(d,top=.4,th=.2); A[0].draw(d,t)
def s_aiatt(d,t,f):
    foot(d,'aiatt',f,F_(15.50),t,15.4,17.5,1.0,1.12,dy=-150); A=C('ai',lambda:settle([cap('AI ব্যবহার করে','Attack',ws('why',5,6,7),w('why',8),1640,big=400,box=False,side='r',maxw=930,small=120,c='করছে',tc=w('why',9),stag=.035)],BOT)); base(d,A,rise=300); shade(d,top=.4,th=.2); A[0].draw(d,t)
def s_defend(d,t,f):
    foot(d,'defend',f,seg('defn'),t,17.3,19.8,1.0,1.10); A=C('df',lambda:settle([tx('Defender','S',290,75,1236,'l','w','char',w('defn',0),stag=.03,maxw=930),cap('AI দিয়ে','Defend',ws('defn',1,2),w('defn',3),1660,big=350,box=False,side='r',maxw=930,small=104,c='করছে',tc=w('defn',4),stag=.035)],BOT)); base(d,A); shade(d,top=.4,th=.2)
    A[0].draw(d,t); A[1].draw(d,t)
def s_old1(d,t,f):
    foot(d,'old1',f,seg('old'),t,19.5,21.7,1.02,1.12); shade(d,top=.82,th=.46); shade(d,bot=.6,bh=.35)
    C('o1',lambda:settle_top([cap('কিন্তু','বেশিরভাগ মানুষ',w('old',0),ws('old',1,2),446,big=250,box=False,side='l',mode='word',maxw=930,small=100)],TOP)[0]).draw(d,t)
def s_old2(d,t,f):
    foot(d,'old2',f,F_(21.56),t,21.4,22.9,1.0,1.12,dy=-180); A=C('o2',lambda:settle([cap('এখনো','পুরনো নিয়মে',21.42,ws('old',5,6),1580,big=290,box=False,mode='word',maxw=930,c='শিখছে',tc=w('old',7)-.05)],BOT)); base(d,A,rise=260); shade(d,top=.5,th=.2); A[0].draw(d,t)
# ================================================================ 4 the course
def s_brand(d,t,f):
    f=min(f,lastf('brand')); F=Face(d,f,lerp(1.14,1.26,ramp(t,22.8,25.5)),.475,'cool'); arcline(d,540,1020,ramp(t,23.62,24.42)); ts=24.18
    if not sil(F,d,t,ts): F.person(d)
    shade(d,top=.6,th=.38); C('br',lambda:(cap('এই ব্যাপারটা মাথায় রেখে','YourBrand',ws('brand',1,2,3,4),w('brand',5),515,big=280,c='নিয়ে এসেছে',tc=ws('brand',6,7),maxw=880,small=92,stag=.035).top(TOP),ev('arc',23.62,1),ev('strobe',ts,1))[0]).draw(d,t)
def s_course(d,t,f):
    """the course name builds up line by line over three real shots: code screens, an analyst at work, a student in a live class"""
    t1=w('brand',12)+.02; t2=w('brand',15)-.06; i=(t>=t1)+(t>=t2); n,a,b=(('c_ai',25.42,t1),('c_eth',t1,t2),('c_live',t2,30.2))[i]
    foot(d,n,f,F_(a),t,a,b+.1,*((1.0,1.09),(1.10,1.0),(1.0,1.06))[i],dy=(0,0,125)[i]); shade(d,top=.93,th=.60); shade(d,bot=.35,bh=.3); C('crs_',lambda:(ev('shutter',t1,.9),ev('shutter',t2,.8)))
    buildup('crs',[('AI Driven',ws('brand',8,9),'w',150,700),('Cyber Security',ws('brand',10,11),'od',400,930),('Ethical Hacking',ws('brand',13,14),'od',400,930)],('Live Online Course',ws('brand',15,16,17)))(d,t)
# ================================================================ 5 how hackers think, weak points, lab
def s_learn(d,t,f):
    face(d,t,'think',1.12,1.32)
    C('le',lambda:cap('যেখানে আপনি','প্রথমে শিখবেন',ws('think',0,1),ws('think',2,3),462,big=230,mode='word',maxw=880,small=96).top(TOP)).draw(d,t)
def s_think(d,t,f):
    foot(d,'think',f,F_(31.84),t,31.7,34.0,1.0,1.12,dy=-130); A=C('th',lambda:settle([tx('Hacker','S',270,75,1430,'l','w','char',w('think',4),stag=.03,maxw=620),cap(None,'চিন্তা করে',0,ws('think',6,7),1690,big=300,box=False,mode='word',maxw=930)],BOT)+[tx('কীভাবে','T',110,1004,0,'r','w','word',w('think',5))]); C('th_',lambda:A[2].shift(A[0].ink()[1]-A[2].ink()[1])); base(d,A); shade(d,top=.4,th=.2)
    [x.draw(d,t) for x in A]
def reticle(d,cx,cy,r,q,col=BR,th=9):
    """four corner brackets that close in on a spot"""
    L_=int(r*.42)
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=int(cx+sx*r),int(cy+sy*r*.78); cv2.polylines(d,[np.int32([(x-sx*L_,y),(x,y),(x,y-sy*L_)])],False,col,th,cv2.LINE_AA)
def s_weak(d,t,f):
    foot(d,'weak',f,seg('weak'),t,33.8,36.0,1.0,1.10,dy=-150); tl=w('weak',1)
    A=C('we',lambda:(settle([cap('System এর','দুর্বলতা',w('weak',0),w('weak',1),1610,big=310,box=False,side='r',maxw=930,small=110,c='কোথায়?',tc=w('weak',2),stag=.045)],BOT)[0],ev('scan',33.98,1),ev('click',tl+.02,.9))); base(d,A[:1],rise=240); shade(d,top=.4,th=.2)
    P=[(300,440),(820,500),(420,610),(690,520)]; T_=[33.98,34.14,34.32,tl]; i=max(0,sum(t>=x for x in T_)-1); q=eo((t-T_[i])/.13); p0=P[max(0,i-1)]; p=P[i]; lock=ramp(t,tl,tl+.16)
    if t>=33.98: reticle(d,lerp(p0[0],p[0],q),lerp(p0[1],p[1],q),lerp(200,122,eo(lock))+(7*math.sin((t-tl)*16) if t>tl+.2 else 0),1)
    A[0].draw(d,t)
def s_lab(d,t,f):
    foot(d,'lab',f,seg('lab'),t,35.8,37.3,1.0,1.10,dy=-60); A=C('la',lambda:settle([cap('Hacking','Lab Setup',w('lab',0),ws('lab',1,2),1640,big=420,box=False,side='l',mode='word',maxw=930,small=130)],BOT)); base(d,A); shade(d,top=.4,th=.2); A[0].draw(d,t)
# ================================================================ 6 web hacking
def s_web(d,t,f):
    face(d,t,'web',1.22,1.36)
    C('wb',lambda:cap('এরপর শিখবেন','Website Hacking',ws('web',0,1),ws('web',2,3),462,big=260,mode='word',maxw=880,small=100).top(TOP)).draw(d,t)
def s_owasp(d,t,f):
    foot(d,'shopweb',f,seg('owasp'),t,39.4,41.6,1.0,1.10,off=8); A=C('ow',lambda:(settle([tx('OWASP','S',390,540,1470,'c','od','char',w('owasp',0),stag=.17,maxw=900),tx('Top 10','S',290,540,1735,'c','w','word',ws('owasp',1,2),maxw=900)],BOT),ev('hit',w('owasp',1),.5))[0]); base(d,A,.95,rise=560); shade(d,top=.5,th=.2)
    pop(lgo('owasp_w',210),d,540,A[0].ink()[0]-46-105,t,w('owasp',0)); A[0].draw(d,t); A[1].draw(d,t)
def s_sqli(d,t,f):
    foot(d,'app_c',f,F_(41.50),t,41.4,42.9,1.20,1.30,dx=-90,dy=-110); shade(d,top=.90,th=.46); shade(d,bot=.7,bh=.35)
    C('sq',lambda:(settle_top([cap(None,'SQL Injection',0,ws('sqli',0,1),500,big=330,box=False,mode='word',maxw=930)],TOP)[0],ev('typing',41.92,.8),ev('wrong',42.44,.7))[0]).draw(d,t)
def s_list(d,t,f):
    CL('hud',4).draw(d,f-F_(42.74),lerp(1.0,1.08,ramp(t,42.7,45.1))); d[:]=cv2.convertScaleAbs(d,alpha=.42); shade(d,top=.5,th=.2)
    C('lsn',lambda:[(ev('swipe',x-.02,1),ev('pop2',x,.9)) for x in(w('sqli',2),w('csrf',0),w('csrf',1))])
    topic_list(d,t,'ls',[('OWASP Top 10','owasp_w',42.30),('SQL Injection',None,42.36),('XSS',None,w('sqli',2)),('CSRF',None,w('csrf',0)),('SSRF',None,w('csrf',1))],y0=286,rh=190,snd=False,top=170)
def s_wall(d,t,f):
    T_=C('tiles',lambda:np.load(cfg.CLIPS+'/tiles.npy',mmap_mode='r')); d[:]=INKB; j=int(clamp(f-F_(45.06)+3,0,53)); t0=45.06; tn=w('csrf',5)
    A=C('wl',lambda:(cap('সহ','আরো',w('csrf',2),w('csrf',4),1010,big=250,box=False,mode='word',maxw=600,small=100,side='l') and None,Tx('সহ আরো','S',210,540,1020,'c','wh','word',[w('csrf',2),w('csrf',4)],tout=tn-.10,maxw=900),tx('২০+','S',430,70,1072,'l','wh','word',tn,maxw=500),tx('ধরনের','S',150,600,908,'l','wh','word',w('csrf',6),maxw=410),tx('Attack','S',330,598,1108,'l','wh','word',w('csrf',7),maxw=410),[ev('tick',t0+i*.028,.9) for i in range(0,24,2)],ev('hit',tn,.9)))
    n=0
    for r in range(6):
        y=r*250 if r<3 else 1170+(r-3)*250
        for c in range(4):
            i=r*4+c; q=(t-(t0+((i*7)%24)*.028))/.18
            if q<=0: continue
            e=eo(q); im=T_[i,j]; z=1.14-.14*e; g=cv2.warpAffine(im,np.float32([[z*270/324,0,135*(1-z)],[0,z*250/300,125*(1-z)]]),(270,250),flags=cv2.INTER_LINEAR); d[y+3:y+247,c*270+3:c*270+267]=cv2.convertScaleAbs(g[3:247,3:267],alpha=lerp(1.6,.95,e))
    h_=int(207*eo(ramp(t,t0+.04,t0+.28))); d[960-h_:960+h_]=BR
    for x in A[1:5]: x.draw(d,t)
# ================================================================ 7 bug bounty
def s_bounty(d,t,f):
    foot(d,'money',f,seg('bug'),t,47.3,48.8,1.0,1.12,dy=-60); A=C('bb',lambda:settle([cap(None,'Bug Bounty',0,ws('bug',0,1),1590,big=400,box=False,mode='word',maxw=930,c='Hunting',tc=w('bug',2))],BOT)); base(d,A); shade(d,top=.5,th=.2); A[0].draw(d,t)
def s_plat(d,t,f):
    t0=seg('h1')/FPS; T1=w('crowd',1)-.06; T2=w('crowd',2)-.04
    A=C('pl',lambda:(tx('HackerOne','S',330,540,1190,'c','wh','char',w('h1',0),stag=.028,maxw=900),tx('Bugcrowd','S',330,540,1190,'c','ink','word',T1+.02,maxw=900),cap('কাজ করার','Practical',ws('crowd',2,3),w('crowd',4),1470,big=300,light=True,mode='word',side='r',maxw=900,small=96),tx('Skill','S',300,540,1760,'c','fo','word',w('crowd',5)-.05,maxw=900),ev('shutter',T1,.9),ev('swoosh',T2-.06,.7))); C('pl_',lambda:settle([A[2],A[3]],BOT))
    if t<T2:
        i=int(t>=T1); d[:]=(INKB,(230,238,240))[i]; tt=(t0,T1)[i]; z=.94+.06*eo((t-tt)/.3)+.05*(t-tt); lgo(('hackerone_w','bugcrowd')[i],430).draw(d,540,640,z); A[i].draw(d,t); return
    stage(d,t); g=eo(ramp(t,T2,T2+.3)); x0,y0,cw,ch=66,290,474,360
    for i in range(3): cv2.line(d,(x0+i*cw,y0),(x0+i*cw,y0+int(ch*g)),(196,199,203),2)
    for i in range(2): cv2.line(d,(x0,y0+i*ch),(x0+int(2*cw*g),y0+i*ch),(196,199,203),2)
    for i,(n,l) in enumerate((('HackerOne','hackerone'),('Bugcrowd','bugcrowd'))):
        cx=x0+cw//2+i*cw; pop(lgo_fit(l,(170,170)),d,cx,y0+130,t,T2+.02+.06*i); C(('pln',i),lambda:Tx(n,'S',96,cx,y0+314,'c','ink','word',T2+.06+.06*i,maxw=cw-60)).draw(d,t)
    A[2].draw(d,t); A[3].draw(d,t)
# ================================================================ 8 API, AI and LLM
def s_api(d,t,f):
    foot(d,'api2_c',f,seg('api'),t,51.4,52.9,1.12,1.22,off=8,dx=-60,dy=-130); A=C('ap',lambda:(settle([cap('API','Hacking',w('api',0),w('api',1),1650,big=430,box=False,side='l',maxw=930,small=130,stag=.035)],BOT),ev('typing',51.6,.8))[0]); base(d,A,.95,rise=200); shade(d,top=.6,th=.25); A[0].draw(d,t)
def s_llm(d,t,f):
    face(d,t,'api',1.10,1.34)
    C('lm',lambda:cap('AI এবং','LLM Pentesting',ws('api',2,3),ws('api',4,5),500,big=290,mode='word',maxw=880,small=104,side='l').top(TOP)).draw(d,t)
LY=900
def s_gpt(d,t,f):
    f=min(f,lastf('llm')); tm=(w('llm',0)+.06,w('llm',2))
    def pan(t): return -20+84*eio(ramp(t,tm[1]-.22,tm[1]+.12))
    px=pan(t); F=Face(d,f,lerp(1.10,1.26,ramp(t,55.2,58.5)),.505,'cool',px=px,bx=px*.6,pix=1)
    A=C('gp',lambda:([Label(n,logo=cfg.LOGOS+f'/{l}.png',size=64,lh=60) for n,l in(('ChatGPT','openai'),('Claude','claude'))],cap('এর মতো','AI System',[w('llm',3)-.10,w('llm',3)],ws('llm',4,5),520,big=290,mode='word',maxw=880,small=100,c='ব্যবহার করে',tc=[57.60,57.80]).top(TOP),[ev('label',x,1) for x in tm],ev('whip',tm[1]-.07,.8)))
    wl=[z.sp.w-60 for z in A[0]]; A[0][0].draw(d,1008-wl[0]/2,LY,t,tm[0]); A[0][1].draw(d,72+wl[1]/2,LY,t,tm[1]); F.person(d); shade(d,top=.58,th=.40); A[1].draw(d,t)
def s_find(d,t,f):
    foot(d,'find',f,F_(58.42),t,58.3,60.5,1.0,1.06,dy=-150); A=C('fi',lambda:settle([cap('কীভাবে System এর','দুর্বলতা',ws('llm',8,9),w('llm',10),1500,big=290,box=False,side='r',mode='word',maxw=930,small=100),tx('খুঁজতে হয়','S',170,540,1770,'c','w','word',ws('llm',11,12),maxw=900)],BOT)); base(d,A,rise=210); shade(d,top=.4,th=.2)
    A[0].draw(d,t); A[1].draw(d,t)
def s_inj(d,t,f):
    foot(d,'chat_c',f,seg('inj'),t,60.3,62.5,1.0,1.08,off=8,dy=-190); A=C('ij',lambda:(settle([cap(None,'Prompt Injection',0,ws('inj',0,1),1640,big=330,box=False,mode='word',maxw=930,c='কীভাবে কাজ করে',tc=ws('inj',2,3,4))],BOT),[ev('blip',60.4-.27+x,1) for x in(.50,.90)],ev('wrong',60.13+1.34,.6))[0]); base(d,A,.95,rise=160); shade(d,top=.55,th=.2); A[0].draw(d,t)
def s_27(d,t,f):
    A=C('27',lambda:(settle_top([tx('২০২৭','S',640,540,700,'c','od','word',w('s27',5),maxw=930)],TOP)[0],settle([cap('সবচেয়ে','Demanding Skill',w('s27',6),[w('s27',7),w('s27',8)-.05],1490,big=400,box=False,side='l',mode='word',maxw=930,small=100)],BOT)[0],settle([tx('এই Skill গুলো হবে','S',190,540,1590,'c','w','word',[62.55,62.68,62.84,63.10],maxw=900,tout=63.46)],BOT-20)[0],ev('hit',w('s27',5),1),ev('riser',63.35,.7)))
    face(d,t,'s27',.98,1.08,fy=.40,top=0,bot=0,behind=lambda F:(shade(d,top=.7,th=.5),A[0].draw(d,t))); veil(d,A[1].ink()[0]+30,.80,end=.30,rise=170,hold=1230); A[1].draw(d,t); A[2].draw(d,t)
def s_few(d,t,f):
    foot(d,'crowd',f,seg('few'),t,65.2,67.6,1.14,1.0); shade(d,top=.90,th=.46); shade(d,bot=.95,bh=.40)
    A=C('fe',lambda:(settle_top([cap('খুব','কম মানুষ',w('few',1),ws('few',2,3),560,big=330,box=False,side='l',mode='word',maxw=930,small=120)],TOP)[0],settle([tx('জানে','S',330,540,1720,'c','od','char',w('few',7)-.08,stag=.05,maxw=900)],BOT)[0]))
    base(d,[A[1]],.80,rise=230); A[0].draw(d,t); A[1].draw(d,t)
# ================================================================ 9 system, cloud
def s_msf(d,t,f):
    foot(d,'msf_c',f,seg('sys'),t,67.3,69.8,1.03,1.09,off=14,dx=46,dy=-190); A=C('ms',lambda:(settle([cap('System Hacking','Metasploit',ws('sys',1,2),w('sys',3),1730,big=360,box=False,side='l',maxw=930,small=130,stag=.035)],BOT)[0],ev('typing',67.75,.7),ev('hit',w('sys',3)+.02,.5))); base(d,A[:1],.96,rise=200); shade(d,top=.6,th=.24)
    pop(lgo('metasploit_w',150),d,925,A[0].b.ink()[0]-104,t,w('sys',3)); A[0].draw(d,t)
def s_priv(d,t,f):
    foot(d,'priv',f,seg('priv'),t,69.5,71.3,1.0,1.10); A=C('pv',lambda:(settle([cap('Privilege','Escalation',w('priv',0),w('priv',1),1640,big=390,box=False,side='l',maxw=930,small=130,stag=.03)],BOT)[0],Tx('User','S',180,80,800,'l','w','word',69.72),Tx('Root','S',270,1002,476,'r','od','word',70.52),ev('riser',70.42,.6),ev('success',70.52,.7),ev('swoosh',70.12,.6)))
    base(d,A[:1],rise=260); shade(d,top=.5,th=.4); polygraph(d,[(330,738),(500,738),(500,630),(860,630),(860,572)],eio(ramp(t,69.95,70.52)),th=16); A[1].draw(d,t); A[2].draw(d,t); A[0].draw(d,t)
def s_aws(d,t,f):
    foot(d,'aws',f,F_(71.12),t,71.0,73.0,1.12,1.02,off=8); A=C('aw',lambda:(settle([cap(None,'Cloud',0,w('priv',3),1510,big=400,box=False,maxw=930,stag=.035),tx('Security','S',310,540,1790,'c','w','char',w('priv',4),stag=.03,maxw=930)],BOT),ev('hit',w('priv',2)+.02,.6))[0]); base(d,A); shade(d,top=.4,th=.2); pop(lgo('aws_w',270),d,540,A[0].ink()[0]-60-135,t,w('priv',2)); A[0].draw(d,t); A[1].draw(d,t)
def s_cloud(d,t,f):
    face(d,t,'cloud',1.24,1.40)
    C('cl',lambda:cap('Cloud','Environment এ',w('cloud',1),w('cloud',2),500,big=270,mode='word',maxw=880,small=150,side='l').top(TOP)).draw(d,t)
def s_sim(d,t,f):
    foot(d,'sim',f,F_(74.62),t,74.5,76.6,1.0,1.12); A=C('si',lambda:(settle([cap('Real Attack','Simulation',ws('cloud',3,4),w('cloud',5),1640,big=420,box=False,side='l',maxw=930,small=140,stag=.03)],BOT),ev('hit',w('cloud',5)+.02,.6))[0]); base(d,A); shade(d,top=.4,th=.2); A[0].draw(d,t)
def s_teams(d,t,f):
    a=eo(ramp(t,77.26,77.52),4); u=ramp(t,76.4,78.1); ya=int(lerp(1920,957,a)); yb=int(lerp(1926,963,a)); d[:]=(16,14,14)
    r=CL('red').get(f-seg('team')+4); half(d,r,0,ya,1.04+.06*u,lerp(.46,.38,a)); x=d[:ya]; g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY); x[:]=cv2.addWeighted(cv2.merge([cv2.convertScaleAbs(g,alpha=.30),cv2.convertScaleAbs(g,alpha=.26),cv2.convertScaleAbs(g,alpha=1.75)]),.62,x,.38,0)
    if yb<1920:
        half(d,CL('blue').get(f-F_(77.26)+4),yb,1920,1.02+.06*u,.40); x=d[yb:]; g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY); x[:]=cv2.addWeighted(cv2.merge([cv2.convertScaleAbs(g,alpha=1.7),cv2.convertScaleAbs(g,alpha=.72),cv2.convertScaleAbs(g,alpha=.22)]),.62,x,.38,0)
    bandshade(d,0,ya,.86,.5)
    if yb<1920: n=1920-yb; q=(1-np.clip((np.arange(n)-300)/330,0,1))**1.2*.80; d[yb:]=(d[yb:]*(1-q[:,None,None])+np.array((14,9,8))*q[:,None,None]).astype(np.uint8)
    A=C('te',lambda:(Tx('Red Teaming','S',330,540,0,'c','wh','word',ws('team',1,2),maxw=930),settle([Tx('Blue Teaming','S',330,540,1800,'c','wh','word',[77.28,77.42],maxw=930)],BOT-20)[0],[ev('pop2',x,.9) for x in(*ws('team',1,2),77.28,77.42)],ev('swoosh',77.18,1)))
    A[0].draw(d,t,dy=int(lerp(BOT,957-76,a))); A[1].draw(d,t)
def s_cert(d,t,f):
    foot(d,'cert',f,F_(78.02),t,77.8,79.7,1.0,1.10,dy=-120); A=C('ce',lambda:settle([cap('Certification','Preparation',w('team',6),w('team',7),1620,big=390,box=False,side='l',maxw=930,small=130,c='তো থাকছেই',tc=ws('team',8,9),stag=.03)],BOT)); base(d,A,rise=260); shade(d,top=.5,th=.2); A[0].draw(d,t)
# ================================================================ 10 mentors, support, projects
def s_ment(d,t,f):
    face(d,t,'ment',1.16,1.40)
    C('mn',lambda:cap('সাথে','থাকছেন',w('ment',0),w('ment',1),510,big=280,maxw=880,small=104,stag=.04,side='l').top(TOP)).draw(d,t)
def s_grid(d,t,f):
    """the five certificates he names, in five cells of one size: three above, two centred below"""
    stage(d,t); C('gr',lambda:settle_top([cap('সাথে থাকছেন আমাদের','Mentor',-9,80.68,572,big=300,light=True,mode='char',maxw=900,small=92,stag=.03)],TOP))[0].draw(d,t)
    cells(d,t,'ce5',C('cet',lambda:[[('OSCP',w('ment',3)),('CRTO',w('ment',4)),('CRTP',w('ment',5))],[('PNPT',w('ment2',0)),('CEH',w('ment2',2))]]),656,1240,80.62,cw=316)
def s_mentor(d,t,f):
    foot(d,'mentor',f,F_(85.46),t,85.3,86.8,1.0,1.10,dy=-60); A=C('me',lambda:settle([cap('Certified','Mentor',85.50,w('ment2',4)-.08,1630,big=440,box=False,side='l',maxw=930,small=140,stag=.03)],BOT)); base(d,A); shade(d,top=.5,th=.2); A[0].draw(d,t)
def s_support(d,t,f):
    foot(d,'support',f,seg('live'),t,86.6,88.0,1.0,1.10,dy=-60); A=C('su',lambda:settle([cap('Instant','Live Support',w('live',1)-.10,[87.22,87.36],1620,big=360,box=False,side='l',mode='word',maxw=930,small=130)],BOT)); base(d,A); shade(d,top=.5,th=.2); A[0].draw(d,t)
def s_project(d,t,f):
    foot(d,'project',f,F_(87.92),t,87.7,89.4,1.0,1.10,dy=-60); A=C('po',lambda:settle([cap('Project Based','Learning',ws('live',4,5),w('live',6)-.04,1630,big=440,box=False,side='l',maxw=930,small=130,stag=.03)],BOT)); base(d,A); shade(d,top=.5,th=.2); A[0].draw(d,t)
# ================================================================ 11 call to action
def s_cta1(d,t,f):
    F=Face(d,min(f,lastf('cta')),lerp(1.02,1.08,ramp(t,89.3,91.6)),.418,'cool'); F.person(d); shade(d,top=.6,th=.38); shade(d,bot=.5,bh=.4)
    A=C('ct',lambda:(cap('তাই আজই','Enroll করুন',ws('cta',0,1),ws('cta',2,3),520,big=250,mode='word',small=100,maxw=880).top(TOP),ev('click',90.52,.8),ev('typing',90.64,1))); A.__getitem__(0).draw(d,t); urlbar(d,t,90.46,1172,.46,150)
def s_end(d,t,f):
    """closing poster: title on the spoken words, then it closes up into two lines and the call to action rises"""
    poster(d); u=ramp(t,91.5,97.63); logo(d,304,1,350); wa=ws('cta',5,6,7,8,10,11); LW=900
    def mk():
        a=tx('AI Driven','S',100,540,416,'c','ink','word',[max(91.62,wa[0]),wa[1]],maxw=500); s1=fit('Cyber Security','S',LW,400); y1=440+s1*.70*LK; b=Tx('Cyber Security','S',400,540,y1,'c','fs','word',wa[2:4],maxw=LW); c=Tx('Ethical Hacking','S',400,540,y1+26+fit('Ethical Hacking','S',LW,400)*.70*LK,'c','fs','word',wa[4:6],maxw=LW)
        [ev('pop2',x,1) for x in wa[2:]]; ev('swoosh',94.16,.6)
        sz=fit('AI Driven Cyber Security','S',LW,400); one=Tx('AI Driven Cyber Security','S',400,540,364+sz*.70*LK,'c','fs','word',-9,maxw=LW); two=Tx('Ethical Hacking','S',400,540,364+sz*.70*LK+20+c.size*.70*LK,'c','fs','word',-9,maxw=LW); a2=Tx('AI Driven','S',100,540,416,'c','fs','word',-9,maxw=500); return a,b,c,one,two,a2
    a,b,c,one,two,a2=C('en',mk); q=ramp(t,94.16,94.66)
    if q<=0: [x.draw(d,t) for x in(a,b,c)]
    elif q>=1: one.draw(d,t); two.draw(d,t)
    else:
        S1=one.size; x0=one.bb[0]; wA=tw('AI Driven','S',S1); xs=tw('AI Driven ','S',S1); wB=tw('Cyber Security','S',S1); cy=(one.bb[1]+one.bb[3])/2
        u1=1-ramp(t,94.16,94.26); u2=eo(ramp(t,94.42,94.64))
        if u1>0: a.draw(d,t,op=u1)
        if u2>0: a2.full.draw(d,x0+wA/2-(1-u2)*90,cy,wA/(a2.bb[2]-a2.bb[0]),0,u2)
        for z,x,w_,y,e_ in((b,x0+xs+wB/2,wB,cy,eio(ramp(t,94.16,94.46))),(c,540,two.bb[2]-two.bb[0],(two.bb[1]+two.bb[3])/2,eio(ramp(t,94.20,94.60)))):
            k=lerp(1,w_/(z.bb[2]-z.bb[0]),e_); z.full.draw(d,lerp((z.bb[0]+z.bb[2])/2,x,e_),lerp((z.bb[1]+z.bb[3])/2,y,e_),k,0,1)
    e=eo(ramp(t,91.50,92.0)); m_=eio(ramp(t,94.24,94.74)); tmp=np.empty((H,W,3),np.uint8); F=pface(tmp,f,lerp(.88,.85,m_)+.02*u,lerp(c.bb[3]+34,two.bb[3]+10,m_),'cta',(1-e)*380); drop(d,F); F.person(d)
    q=eio(ramp(t,94.30,94.66)); tc=96.10; Y0,Y1=930,1268
    B=C('en2',lambda:(tx('আজই Enroll করুন','S',128,540,1050,'c','wh','word',[94.50,94.60,94.70],maxw=900),tx('Live Online Course  |  Verified Certificate','S',60,540,1121,'c','wh','word',[*ws('cta',12,13,14),95.60,95.66,95.72,95.80,95.86],maxw=900,snd=.5),ev('swoosh',94.24,1),ev('typing',95.06,.8),ev('mouse',tc,1),ev('success',tc+.08,1)))
    if q>0:
        y=int(lerp(H,Y0,q)); dy=y-Y0; d[y:min(H,Y1+dy)]=INKB; B[0].draw(d,t,dy=dy); urlbar(d,t,94.92,1195,.44,106,clk=tc,r=1.12); B[1].draw(d,t,dy=dy); cursor(d,t,95.72,tc,(930,1284))
# ---------------------------------------------------------------- order
END=97.63
CUTS=[(0,s_hook,None),(F_(1.64),s_website,('zoom',)),(F_(2.38),s_software,None),(F_(3.20),s_apis,None),(F_(4.06),s_finance,('zoom',)),(F_(5.44),s_attack,('burn',)),
 (seg('short'),s_amaze,('leak',1)),(F_(8.02),s_dhaka,('curve',)),(F_(9.30),s_pro,('zoom',)),(F_(11.96),s_empty,('blur',)),(seg('why'),s_why,('leak',2)),(F_(14.32),s_attacker,('burn',)),(F_(15.50),s_aiatt,('zoom',)),
 (seg('defn'),s_defend,('push',)),(seg('old'),s_old1,('leak',3)),(F_(21.56),s_old2,('circle',540,960)),(seg('brand'),s_brand,('leak',4)),(F_(25.42),s_course,('curve',)),(seg('think'),s_learn,('leak',5)),(F_(31.84),s_think,('blur',)),
 (seg('weak'),s_weak,('zoom',)),(seg('lab'),s_lab,('leak',6)),(seg('web'),s_web,('burn',)),(seg('owasp'),s_owasp,('curve',)),(F_(41.50),s_sqli,('zoom',)),(F_(42.74),s_list,('push',)),(F_(45.06),s_wall,('orb',540,960)),
 (seg('bug'),s_bounty,('leak',1)),(seg('h1'),s_plat,('orb',540,900)),(seg('api'),s_api,('curve',)),(F_(52.80),s_llm,('leak',2)),(seg('llm'),s_gpt,('blur',)),(F_(58.42),s_find,('zoom',)),(seg('inj'),s_inj,('circle',540,1520)),
 (seg('s27'),s_27,('leak',3)),(seg('few'),s_few,('push',)),(seg('sys'),s_msf,('zoom',)),(seg('priv'),s_priv,('burn',)),(F_(71.12),s_aws,('curve',)),(seg('cloud'),s_cloud,('leak',4)),(F_(74.62),s_sim,('zoom',)),
 (seg('team'),s_teams,('push',)),(F_(78.02),s_cert,('leak',5)),(seg('ment'),s_ment,('blur',)),(F_(80.62),s_grid,('orb',540,900)),(F_(85.46),s_mentor,('circle',540,1560)),(seg('live'),s_support,('zoom',)),(F_(87.92),s_project,('leak',6)),
 (seg('cta'),s_cta1,('leak',0)),(F_(91.50),s_end,('up',))]
def hud_mode(fn,t):
    """corner label: 0 dark footage, 1 light stage, 2 brand poster, None hidden"""
    if fn is s_end: return None
    if fn is s_plat: return 0 if t<w('crowd',1)-.06 else 1
    if fn is s_grid: return 1
    return 0
