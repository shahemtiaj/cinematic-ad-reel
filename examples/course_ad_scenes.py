"""Finished example: the 75.7 s Bangla course ad this skill was distilled from (36 shots; the brand name is replaced).
Read it for ideas, transitions and timing. It is older than the rule that every caption stays inside the safe zone: its low captions (y 1500-1760), the middle poster
and the outline F.person(d,.9) are not to be copied; for layout see security_ad_scenes.py. To run it, copy it over scenes.py in a project that has the same segments, clips, photos and logos."""
from kit import *
UI=cfg.UI+'/'
# ---- 1 hook: a bolt of light re-lights the room; name plate behind his shoulder; gradient caption
def s_hook(d,t,f):
    f=min(f,lastf('hook')); z=lerp(1.04,1.20,eo(t/.5,2.5))+.035*ramp(t,.5,2.2); F=relight(d,t,f,z,px=lerp(0,-70,eio(ramp(t,1.42,1.75))))
    A=C('hook',lambda:(cap('আগামী দিনের','AI Engineer',ws('hook',0,1),w('hook',2),462,big=250,maxw=900,small=92),Label('হতে চান?',bg=OR,fg=(255,255,255),size=74),ev('label',w('hook',4),1)))
    A[1].draw(d,850,868,t,w('hook',4)); F.person(d,.9*ramp(t,.25,.5)); shade(d,top=.55*io(t,0,.4),th=.36); A[0].draw(d,t)
# ---- 2 three name plates with quick camera pans, then a red flash on the turn
def s_labels(d,t,f):
    f=min(f,lastf('notjust')); tr=w('notjust',5)-.02; tm=ws('notjust',1,2,4); red=t>=tr
    def pan(t): return -112+224*eio(ramp(t,tm[1]-.24,tm[1]+.10))-224*eio(ramp(t,tm[2]-.24,tm[2]+.10))+112*eio(ramp(t,tr,tr+.2))
    px=pan(t); v=pan(t+1/30)-pan(t-1/30); z=1.22+.02*math.sin(t) if not red else lerp(1.10,1.16,ramp(t,tr,6.1))
    F=Face(d,f,z,.47,'red' if red else 'cool',px=px,bx=px*.8,pix=1)
    A=C('lab',lambda:([Label(n,logo=cfg.LOGOS+f'/{l}.png',size=z,lh=q) for n,l,z,q in(('ChatGPT','openai',92,88),('Claude','claude',92,88),('Antigravity','antigravity',84,84))],cap('শুধু','ব্যবহার নয়',w('notjust',0),[w('notjust',5),5.56],462,big=200,mode='word'),[ev('label',x,1) for x in tm],[ev('whip',x-.07) for x in tm[1:]],ev('flash',tr)))
    if not red:
        t<tm[2]-.03 and A[0][0].draw(d,812+(px+112)*1.35,880,t,tm[0]); A[0][1].draw(d,262+(px-112)*1.35,880,t,tm[1])
        if t>tm[2]-.02: A[0][2].draw(d,806+(px+112)*1.35,880,t,tm[2])
    F.person(d,.9)
    if abs(v)>14: k=int(min(60,abs(v)*1.1)); k+=1-k%2; r=d[:]; d[:]=cv2.resize(cv2.blur(cv2.resize(d,(W//2,H//2),interpolation=cv2.INTER_AREA),(k//2+1,1)),(W,H))
    shade(d,top=.55,th=.36); A[1].draw(d,t); burn(d,int(round((t-tr)*30)))
# ---- 3 build it yourself
def s_make(d,t,f):
    foot(d,'make',f,F_(5.97),t,5.9,7.7,1.02,1.12); shade(d,bot=.95,bh=.60); shade(d,top=.55,th=.2)
    C('mk',lambda:cap('এবার নিজেই','তৈরি করুন',ws('build',0,1),w('build',2),1560,big=226,box=False,side='r',stag=.055,maxw=940,small=104)).draw(d,t)
# ---- 4 application on a real laptop, agent as real footage
def s_app(d,t,f):
    foot(d,'app_c',f,F_(7.46),t,7.4,8.8,1.0,1.10,dy=lerp(0,-60,ramp(t,7.4,8.8))); shade(d,top=.93,th=.50)
    C('app1',lambda:cap('নিজের','AI Application',w('build',4)+.20,ws('build',5,6),490,big=300,box=False,side='r',mode='word',maxw=950,small=104)).draw(d,t)
def s_agent(d,t,f):
    foot(d,'agent',f,F_(8.66),t,8.6,11.1,1.0,1.10); shade(d,bot=.96,bh=.52); shade(d,top=.5,th=.2)
    C('app2',lambda:cap('এবং Intelligent','AI Agent',ws('build',7,9),[w('build',10)-.30,w('build',10)-.02],1640,big=400,box=False,side='r',mode='word',maxw=940,small=112)).draw(d,t)
# ---- 5 business -> tech -> automation
def s_shop(d,t,f):
    foot(d,'biz',f,seg('biz'),t,10.9,12.8,1.02,1.12); shade(d,bot=.96,bh=.52); shade(d,top=.5,th=.2)
    C('sh',lambda:cap('বর্তমানে','Business',w('biz',0),w('biz',1),1580,big=360,box=False,side='l',c='থেকে শুরু করে',tc=[11.98,12.08,12.18],stag=.04,maxw=940,small=104)).draw(d,t)
def s_team(d,t,f):
    foot(d,'team',f,F_(12.62),t,12.5,13.7,1.10,1.02); shade(d,top=.95,th=.50); shade(d,bot=.5,bh=.25)
    C('tm',lambda:cap(None,'Tech Industry',0,ws('biz',5,6),470,big=330,box=False,mode='word',maxw=960)).draw(d,t)
def s_auto(d,t,f):
    foot(d,'auto',f,seg('auto'),t,13.5,15.4,1.0,1.10); shade(d,bot=.97,bh=.52); shade(d,top=.5,th=.2)
    C('au',lambda:cap('AI দিয়ে কাজ','Automate করা',ws('auto',0,1,2),[w('auto',3),14.78],1620,big=230,box=False,side='l',mode='word',maxw=950,small=104)).draw(d,t)
# ---- 6 demand: a line drawn over the city
GP=[(-20,1420),(110,1380),(210,1405),(330,1290),(440,1325),(560,1190),(660,1225),(775,1060),(850,1090),(985,840)]
def s_demand(d,t,f):
    foot(d,'demand',f,seg('demand'),t,15.2,18.5,1.0,1.10,off=8); shade(d,top=.90,th=.46); shade(d,bot=.95,bh=.42)
    A=C('dem',lambda:(cap('এবং Intelligent Solution','তৈরি করার চাহিদা',ws('demand',0,1,2),ws('demand',3,4,5),470,big=190,box=False,mode='word',maxw=960,side='r',small=92,gap=.80),tx('বাড়ছে','S',400,540,1700,'c','od','char',w('demand',7)-.06,stag=.05,maxw=900),ev('riser',17.80,.8),ev('hit',17.92,.8),ev('swoosh',15.70,.5)))
    q=.72*eio(ramp(t,15.7,17.6))+.28*eo(ramp(t,17.80,18.10)); polygraph(d,GP,q)
    A[0].draw(d,t); A[1].draw(d,t)
# ---- 7 using AI is not building AI: the frame splits in two
def s_differ(d,t,f):
    d[:]=(16,14,14); tn=w('differ',10); neg=eo(ramp(t,tn,tn+.25)); e0=eo(ramp(t,18.40,18.80),4); e1=eo(ramp(t,19.74,20.14),4); u=ramp(t,18.4,22.7); yb=int(lerp(1920,962,e1)); ya=int(lerp(1920,958,e1))
    half(d,PH('gpt').im,0,ya,1.02+.07*u,lerp(.50,.44,e1),0)
    if neg>0: r=d[0:ya]; g=cv2.cvtColor(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); d[0:ya]=cv2.addWeighted(r,1-neg,g,neg*.55,0)
    if yb<1920: half(d,CL('build').get(f-F_(19.74)),yb,1920,1.02+.06*u,.40,0)
    bandshade(d,0,ya,.88,.59); bandshade(d,yb,1920,.90)
    A=C('dif',lambda:(cap('কিন্তু','AI ব্যবহার করা',w('differ',0),ws('differ',1,2,3),750,big=180,box=False,side='l',mode='word',small=92),cap(None,'AI সিস্টেম তৈরি করা',0,ws('differ',5,6,7,8),1770,big=180,box=False,mode='word',maxw=960),Tx('এক ব্যাপার নয়!','S',180,540,0,'c','wh','word',-9,maxw=940),ev('swoosh',18.32,.7),ev('swoosh',19.62,1),ev('wrong',tn,1),ev('hit',tn+.02,.9)))
    A[0].draw(d,t); A[1].draw(d,t)
    if neg>0:                                  # full-width red tape slaps across the seam
        T_=C('tape',lambda:tape(A[2])); q=(t-tn)/.16; T_.draw(d,540+(1-eo(q))*-900,960,1,-4,clamp(q*3))
# ---- 8 brand
def s_brand(d,t,f):
    F=Face(d,f,lerp(1.14,1.22,ramp(t,22.6,24.2)),.475,'cool'); arcline(d,540,1020,ramp(t,22.95,23.72)); ts=23.50
    if not sil(F,d,t,ts): F.person(d)
    shade(d,top=.6,th=.38); C('br',lambda:(cap('তাই','YourBrand',w('brand',0),w('brand',1),462,big=280,c='নিয়ে এসেছে',tc=ws('brand',2,3),maxw=900,small=96),ev('arc',22.95,1),ev('strobe',ts,1))[0]).draw(d,t)
# ---- the orange poster: product name behind the presenter
def s_logo(d,t,f):
    poster(d); u=ramp(t,24.06,27.2); logo(d,268,ramp(t,24.14,24.5)); a,b=lockup('lk1',640,'Agentic AI','Engineering',[w('brand',4),w('brand',5)],w('brand',6))
    a.draw(d,t); b.draw(d,t); e=eo(ramp(t,24.06,24.62)); tmp=np.empty((H,W,3),np.uint8); F=pface(tmp,f,1.10+.05*u,812,'brand',(1-e)*500); drop(d,F); F.person(d)
    q=eio(ramp(t,25.30,25.62))
    if q>0:
        x1=int(W*q); d[1540:1760,:x1]=INKB
        S_=C('strip',lambda:(Tx('Complete Mastery Program','S',200,540,1650,'c','wh','word',ws('brand',7,8,9),maxw=940),[ev('pop',x,.9) for x in ws('brand',7,8,9)],ev('swipe',25.32,1))); S_[0].draw(d,t,dy=S_[0].size*.335)
# ---- 9 learn
def s_learn(d,t,f):
    f=min(f,lastf('learn')); F=Face(d,f,lerp(1.14,1.24,ramp(t,27.1,29.27)),.47,'cool'); F.person(d); shade(d,top=.6,th=.38)
    C('le',lambda:cap('এই কোর্সে','একদম বেসিক',ws('learn',0,1),w('learn',2),452,big=196,c='থেকে শিখবেন',tc=ws('learn',4,5),stag=.055,small=92,side='l')).draw(d,t)
# ---- 10 topics
def s_t1(d,t,f):
    foot(d,'python',f,seg('t1'),t,29.1,31.5,1.0,1.10); shade(d,bot=.97,bh=.56); shade(d,top=.5,th=.2)
    A=C('t1',lambda:(tx('Python','S',330,330,1580,'l','od','char',w('t1',0),stag=.05,maxw=690),tx('Programming for AI Engineer','S',150,540,1740,'c','w','word',ws('t1',1,2,3,4),maxw=930)))
    A[0].draw(d,t); A[1].draw(d,t); pop(lgo('python',230),d,190,1580-112,t,w('t1',0)+.02)
GRD=[('GPT','openai'),('Claude','claude'),('Gemini','gemini'),('Llama','meta'),('Mistral','mistral'),('DeepSeek','deepseek'),('Qwen','qwen'),('Grok','grok'),('Hugging Face','huggingface')]
def s_t2(d,t,f):
    T1,T2,T3=w('t2',1)-.05,w('t2',2)-.05,w('t2',3)-.03
    A=C('t2',lambda:([tx(n,'S',420,540,1420,'c',s_,'word',x+.02,maxw=900) for n,s_,x in(('GPT','wh',w('t2',0)),('Claude','ink',T1),('Gemini','ink',T2))],cap('ও বিভিন্ন','AI Model',ws('t2',3,4),ws('t2',5,6),540,big=360,light=True,mode='word',side='r',maxw=940,small=104),tx('Integration','S',330,540,1806,'c','fo','char',w('t2',7)-.05,stag=.024,maxw=940),[ev('shutter',x,.8) for x in(T1,T2)],ev('swoosh',T3-.1,.7)))
    if t<T3:
        i=0 if t<T1 else 1 if t<T2 else 2; d[:]=(INKB,(230,238,240),(255,255,255))[i]; t0=(31.40,T1,T2)[i]; z=.94+.06*eo((t-t0)/.3)+.05*(t-t0); lgo(('openai_w','claude','gemini')[i],520).draw(d,540,800,z); A[0][i].draw(d,t)
    else:
        stage(d,t); logo_grid(d,t,'grd',GRD,T3)
        A[1].draw(d,t); A[2].draw(d,t)
def s_prompt(d,t,f):
    f=min(f,lastf('t3')); F=Face(d,f,lerp(1.16,1.20,ramp(t,35.1,36.3)),.47,'cool'); F.person(d); shade(d,top=.6,th=.38); shade(d,bot=.6,bh=.4)
    A=C('pr',lambda:(load(UI+'bar.png',crop=False),cap(None,'Prompt Engineering',0,ws('t3',0,1),440,big=240,mode='word',maxw=930),))
    q=back((t-35.24)/.35,1.2) if t<35.59 else 1; A[0].draw(d,540,1470,.6+.4*q,0,clamp((t-35.24)/.1)); A[1].draw(d,t)
    if t>35.4: typed(d,t,'pt','একটি AI Agent বানাও',35.42,.66,110,1491,64)
def s_chat(d,t,f):
    foot(d,'chat_c',f,seg('t4'),t,36.2,38.5,1.0,1.06,off=6,dy=-40); shade(d,bot=.97,bh=.42); shade(d,top=.55,th=.2)
    C('ch',lambda:(cap(None,'AI Chatbot',0,ws('t4',0,1),1660,big=330,box=False,mode='word',c='ও Conversation Memory',tc=ws('t4',2,3,4),maxw=900,small=96),[ev('blip',36.27-.2+x,1) for x in(.55,.90,1.30,1.80)])[0]).draw(d,t)
LS=[('RAG',None,('t5',0)),('LangChain','langchain_w',('t5',2)),('AI Agent',None,('t6',0)),('Tool Calling',None,('t6',3)),('LangGraph','langgraph_w',('t7',0)),('MCP','mcp_w',('t7',2))]
def s_list(d,t,f):
    CL('list',4).draw(d,f-F_(38.40),lerp(1.0,1.08,ramp(t,38.4,43.3))); d[:]=cv2.convertScaleAbs(d,alpha=.27); shade(d,top=.5,th=.2); topic_list(d,t,'ls',[(n,l,w(*k)) for n,l,k in LS])
def s_test(d,t,f):
    foot(d,'test',f,F_(43.20),t,43.0,44.8,1.0,1.08); shade(d,bot=.95,bh=.5); shade(d,top=.4,th=.2)
    C('se',lambda:cap('AI Application','Testing',ws('t8',0,1),w('t8',2),1620,big=400,box=False,side='r',maxw=940,small=130,stag=.035)).draw(d,t)
def s_sec(d,t,f):
    foot(d,'sec',f,F_(44.62),t,44.6,45.7,1.0,1.08); shade(d,bot=.96,bh=.5); shade(d,top=.4,th=.2)
    C('se2',lambda:cap('ও','Security',w('t8',3),w('t8',4)-.04,1620,big=400,box=False,side='l',maxw=940,small=110,stag=.024)).draw(d,t)
def s_docker(d,t,f):
    foot(d,'dockterm_c',f,seg('t9'),t,45.5,46.7,1.11,1.16,off=11,dy=-98); shade(d,bot=.98,bh=.56); shade(d,top=.5,th=.2); C('dk',lambda:ev('hit',w('t9',0)+.02,.5))
    pop(lgo('docker_w',230),d,540,1200,t,w('t9',0)); C('dp1',lambda:tx('Docker','S',400,540,1640,'c','od','char',w('t9',0),stag=.04,maxw=900)).draw(d,t)
def s_vps(d,t,f):
    foot(d,'vps',f,F_(46.55),t,46.5,47.3,1.12,1.02); shade(d,bot=.96,bh=.5); shade(d,top=.4,th=.2)
    C('dp2',lambda:tx('VPS','S',560,540,1640,'c','od','char',w('t9',1),stag=.05,maxw=900)).draw(d,t)
def s_rocket(d,t,f):
    foot(d,'rocket',f,F_(47.22),t,47.2,48.4,1.0,1.12,off=2); shade(d,top=.86,th=.46)
    C('dp3',lambda:(cap('ও','Deployment',w('t9',2),w('t9',3)-.03,470,big=330,box=False,side='l',stag=.03,maxw=950,small=110),ev('launch',47.30,.8))[0]).draw(d,t)
def s_cicd(d,t,f):
    f=min(f,lastf('t10')); F=Face(d,f,lerp(1.12,1.18,ramp(t,48.3,50)),.50,'cool'); loop(d,t,48.45,540,965,496,300); F.person(d); shade(d,top=.6,th=.38)
    C('ci',lambda:(cap('এবং','CI/CD Pipeline',w('t10',0),ws('t10',1,2),470,big=270,mode='word',maxw=920,small=100),ev('arc',48.45,1))[0]).draw(d,t)
def s_notonly(d,t,f):
    f=min(f,lastf('notonly')); F=Face(d,f,lerp(1.24,1.30,ramp(t,49.9,51.2)),.47,'red',pix=1); F.person(d,.9); shade(d,top=.5,th=.36)
    C('no',lambda:cap('শুধু','শেখাই নয়!',w('notonly',0),[w('notonly',1),50.66],452,big=210,mode='word',small=96)).draw(d,t)
# ---- 11 live classes: number behind the student's head
def s_live(d,t,f):
    A=C('li',lambda:(tx('২৬টি','S',480,540,694,'c','od','word',w('live',0),maxw=900),Label('লাইভ ক্লাস',bg=OR,fg=(255,255,255),size=78),cap('এর মাধ্যমে','তৈরি করবেন',ws('live',2,3),[52.48,52.62],1610,big=190,box=False,side='r',mode='word',small=96),ev('label',w('live',1),1),ev('hit',w('live',0),1)))
    P=PH('live'); P.draw(d,ramp(t,51.0,53.4),1.06,1.14,par=.03,dy=(190,178),mid=lambda d:(shade(d,top=.80,th=.6),A[0].draw(d,t))); shade(d,bot=.94,bh=.42); A[1].draw(d,800,960,t,w('live',1)); A[2].draw(d,t)
# ---- ten projects: a wall of ten equal pictures
def s_projects(d,t,f):
    T_=C('tiles',lambda:np.load(cfg.CLIPS+'/tiles.npy',mmap_mode='r')); d[:]=INKB; j=int(clamp(f-F_(53.22)+4,0,47)); tw_=w('live',6); y0=(0,300,1020,1320,1620)
    A=C('pj',lambda:(tx('১০টি','S',360,46,928,'l','wh','word',tw_,maxw=470),tx('Practical','S',300,560,788,'l','wh','word',w('live',7),maxw=474),tx('AI Project','S',300,560,938,'l','wh','word',ws('live',8,9),maxw=474),[ev('tick',53.20+i*.04,1.2) for i in range(10)],ev('hit',tw_,.8)))
    for i in range(10):
        q=(t-(53.20+i*.04))/.18
        if q<=0: continue
        x,y=(i%2)*540,y0[i//2]; e=eo(q); im=T_[i,j][42:342]; z=1.16-.16*e
        if z>1.002: im=cv2.warpAffine(im,np.float32([[z,0,270*(1-z)],[0,z,150*(1-z)]]),(540,300),flags=cv2.INTER_LINEAR)
        d[y+3:y+297,x+(3 if i%2 else 0):x+540-(0 if i%2 else 3)]=cv2.convertScaleAbs(im[3:297,(3 if i%2 else 0):540-(0 if i%2 else 3)],alpha=lerp(1.6,.92,e))
        n=C(('no',i),lambda:label('০১২৩৪৫৬৭৮৯'[(i+1)//10]+'০১২৩৪৫৬৭৮৯'[(i+1)%10],bg=INKC,fg=(255,255,255),size=50,r=0,sh=0)); n.put(d,x+(540-n.w+30 if i%2 else -30+3*0),y+300-n.h+27,clamp(q*2))
    q=eo(ramp(t,53.22,53.44)); h_=int(210*q); d[810-h_:810+h_]=BR
    for x in A[:3]: x.draw(d,t)
def s_tested(d,t,f):
    foot(d,'tested',f,seg('real1'),t,54.6,56.5,1.0,1.10); shade(d,bot=.96,bh=.52); shade(d,top=.5,th=.2)
    C('te',lambda:cap('যা হবে আপনার','Tested',ws('real1',0,1,2),w('real1',3),1620,big=440,box=False,side='r',maxw=940,small=104,stag=.045)).draw(d,t)
def s_deployed(d,t,f):
    foot(d,'deployed',f,F_(56.40),t,56.3,57.4,1.0,1.08,off=2); shade(d,bot=.96,bh=.52); shade(d,top=.5,th=.2)
    C('te2',lambda:(cap('ও','Deployed',w('real1',4),w('real1',5)-.06,1620,big=440,box=False,side='l',maxw=940,small=110,stag=.026),ev('success',w('real1',5)+.14,1))[0]).draw(d,t)
def s_real(d,t,f):
    f=min(f,lastf('real2')); F=Face(d,f,lerp(1.12,1.20,ramp(t,57.3,58.7)),.475,'cool'); arcline(d,540,1020,ramp(t,57.45,58.25)); F.person(d); shade(d,top=.6,th=.38)
    C('re',lambda:(cap('Real-life','Project',w('real2',0),w('real2',1),500,big=330,stag=.04,small=130,side='l'),ev('arc',57.45,1))[0]).draw(d,t)
# ---- 12 the shot shrinks into a square with crop guides; content and word swap
CS,CY=704,892              # square size and centre
def s_card(d,t,f):
    t0=59.50; q=eio(ramp(t,t0,t0+.46)); k1=(60.80,62.16); src=0 if t<k1[0] else 1 if t<k1[1] else 2
    A=C('en',lambda:(cap('কোর্স','শেষে থাকছে',w('end',0),ws('end',1,2),440,big=200,mode='word',small=96,box=True),Cap('কোর্স','শেষে থাকছে',-9,-9,440,big=200,mode='word',small=96,light=True),tx('Portfolio','S',330,540,1490,'c','fo','char',w('end',3)+.04,stag=.04,maxw=650,tout=60.74),tx('Freelancing','S',330,540,1490,'c','fo','char',w('end',5),stag=.04,maxw=650,tout=62.08),tx('AI Engineering','S',140,540,1385,'c','ink','word',ws('end',7,8),maxw=650),tx('Career','S',330,540,1610,'c','fo','char',w('end',9),stag=.05,maxw=650),ev('swoosh',t0-.02,1),ev('shutter',k1[0],1),ev('shutter',k1[1],1)))
    if q<=0: F=Face(d,min(f,lastf('end')),1.13,.45,'cool'); F.person(d); shade(d,top=.6,th=.38); A[0].draw(d,t); return
    stage(d,t)
    if src==0: squareface(d,f,'end',CS,540,CY,q)
    else:
        ks=t-k1[src-1]; z=1.0+.06*ramp(ks,0,1.9)+.30*(1-eo(ks/.28)); pic,c=(CL('free',0).get(f-F_(k1[0])),FREEC) if src==1 else (PH('career').im,CAREC); paste(d,crop_square(pic,c,CS,z,(1-clamp(ks/.2))*9),540,CY)
    guides(d,540,CY,CS,ramp(t,t0+.30,t0+.60))
    x=eio(ramp(t,t0+.12,t0+.34)); A[0].draw(d,t,op=1-x) if x<1 else None; A[1].draw(d,t,op=x) if x>0 else None
    for y in A[2:6]: y.draw(d,t)
    if t<60.76: sub_sel(d,t,'ens1','Build-up',w('end',4),540,1640,650,130,.14,.24)
    if t>63.4: sub_sel(d,t,'ens2','Guideline',w('end',10)-.06,540,1770,650,130,.10,.22)
FREEC=(478,800,900); CAREC=(835,760,980)
# ---- 13 no Python? no problem
def s_py(d,t,f):
    PH('stress').draw(d,ramp(t,63.9,66.2),1.05,1.17); shade(d,top=.80,th=.5); shade(d,bot=.85*io(t,65.2,65.5),bh=.42)
    C('py',lambda:cap('আগে','Python জানেন না?',w('py',0),ws('py',1,2,3),462,big=190,box=False,side='l',mode='word',maxw=950,small=100)).draw(d,t); C('py2',lambda:cap('কোনো','সমস্যা নেই!',w('py',4)-.06,[65.38,65.50],1600,big=210,box=False,side='l',mode='word',small=100)).draw(d,t)
def s_enter(d,t,f):
    foot(d,'learnhome',f,F_(66.08),t,66.0,67.8,1.0,1.10); shade(d,top=.90,th=.46); shade(d,bot=.95,bh=.44)
    A=C('st',lambda:(cap('একদম','বেসিক থেকে',w('py',7),ws('py',8,9),470,big=230,box=False,side='r',mode='word',maxw=940,small=104),tx('শুরু করব','S',300,540,1680,'c','od','char',w('py',11),stag=.045,maxw=900),ev('hit',w('py',11)+.03,.7)))
    A[0].draw(d,t); A[1].draw(d,t)
# ---- 14 user -> builder
def s_user(d,t,f):
    f=min(f,lastf('user')); tb=w('user',3)-.02; red=t<tb; F=Face(d,f,lerp(1.18,1.22,ramp(t,67.7,69.05)) if red else lerp(1.08,1.16,ramp(t,tb,70.8)),.475 if red else .515,'red' if red else 'cool',px=112*(1-eio(ramp(t,tb,tb+.2))) if t<tb+.2 else 0,pix=1 if red else 0)
    A=C('us',lambda:(Label('AI ব্যবহারকারী',bg=(206,14,45),fg=(255,255,255),size=72),cap('AI Solution','Builder',ws('user',3,4),w('user',5),520,big=330,c='হতে চাইলে',tc=[70.04,70.18],stag=.05,small=120,side='l'),ev('label',67.80,1),ev('wrong',w('user',2),1),ev('arc',69.2,1),ev('strobe',69.86,1),ev('flash',tb)))
    if red:
        A[0].draw(d,262,850,t,67.80); q=eo(ramp(t,w('user',2),w('user',2)+.14))
        if q>0: cv2.line(d,(60,866),(int(lerp(60,466,q)),int(866-32*q)),(255,255,255),13,cv2.LINE_AA)
        F.person(d,.9)
    else:
        arcline(d,540,1020,ramp(t,69.2,69.98))
        if not sil(F,d,t,69.86): F.person(d)
    shade(d,top=.6 if not red else .4,th=.38)
    if not red: A[1].draw(d,t)
    burn(d,int(round((t-tb)*30)))
# ---- 15 call to action
def s_cta1(d,t,f):
    F=Face(d,f,lerp(1.02,1.07,ramp(t,70.8,72.4)),.505,'cool',ky=72); F.person(d); shade(d,top=.6,th=.38); shade(d,bot=.5,bh=.4)
    A=C('ct',lambda:(cap('আজই','ভর্তি হন',w('cta',0),ws('cta',1,2),560,big=250,mode='word',small=104),ev('click',71.50,.8),ev('typing',71.62,1))); A[0].draw(d,t); urlbar(d,t,71.44,1172,.48,150)
LKW=944
def lock1(d,t):
    """two-line lockup that closes up into one line when the call to action arrives"""
    a,b,one=C('lk3',lambda:(lambda a:(a,Tx('Engineering','S',400,540,574+fit('Engineering','S',LKW,400)*.70*LK+32,'c','fs','word',w('cta',6),maxw=LKW),Tx('Agentic AI Engineering','S',400,540,444,'c','fs','word',-9,maxw=LKW)))(Tx('Agentic AI','S',400,540,574,'c','fs','word',[w('cta',4),w('cta',5)],maxw=LKW)))
    q=ramp(t,73.50,73.94)
    if q<=0: a.draw(d,t); b.draw(d,t); return
    if q>=1: one.draw(d,t); return
    x0=one.bb[0]; xs=tw('Agentic AI ','S',one.size); wa=tw('Agentic AI','S',one.size); wb=tw('Engineering','S',one.size); cy=(one.bb[1]+one.bb[3])/2
    for z,x,w_,q in((a,x0+wa/2,wa,eio(ramp(t,73.50,73.76))),(b,x0+xs+wb/2,wb,eio(ramp(t,73.60,73.94)))):
        k=lerp(1,w_/(z.bb[2]-z.bb[0]),q); z.full.draw(d,lerp((z.bb[0]+z.bb[2])/2,x,q),lerp((z.bb[1]+z.bb[3])/2,cy,q),k,0,1)
def s_end(d,t,f):
    poster(d); u=ramp(t,72.3,75.7); logo(d,306,1,372); lock1(d,t)
    e=eo(ramp(t,72.30,72.8)); m_=eio(ramp(t,73.42,73.90)); tmp=np.empty((H,W,3),np.uint8); F=pface(tmp,f,lerp(.80,.815,m_)+.03*u,lerp(748,458,m_),'cta',(1-e)*380); drop(d,F); F.person(d)
    q=eio(ramp(t,73.42,73.78)); tc=74.62; Y0,Y1=884,1264
    A=C('cta',lambda:(tx('আজই ভর্তি হন','S',142,540,1037,'c','wh','word',[73.64,73.74,73.84],maxw=900),tx('২৬টি লাইভ ক্লাস  ·  ১০টি Practical Project','S',52,540,1109,'c','wh','word',[74.2+.05*i for i in range(9)],maxw=900,snd=.4),[ev('pop2',x,1) for x in(w('cta',4),w('cta',5),w('cta',6))],ev('swoosh',73.36,1),ev('typing',73.98,.8),ev('mouse',tc,1),ev('success',tc+.08,1)))
    if q>0:
        y=int(lerp(H,Y0,q)); dy=y-Y0; d[y:min(H,Y1+dy)]=INKB; A[0].draw(d,t,dy=dy); urlbar(d,t,73.86,1191,.40,106,clk=tc,r=1.12); A[1].draw(d,t,dy=dy)
        cursor(d,t,74.24,tc,(930,1280))
# ---------------------------------------------------------------- order
END=75.7
CUTS=[(0,s_hook,None),(seg('notjust'),s_labels,None),(F_(5.97),s_make,('circle',540,1010)),(F_(7.46),s_app,('curve',)),(F_(8.66),s_agent,('zoom',)),(seg('biz'),s_shop,('leak',1)),(F_(12.62),s_team,('zoom',)),(seg('auto'),s_auto,('burn',)),(seg('demand'),s_demand,('orb',540,880)),
 (seg('differ'),s_differ,('push',)),(seg('brand'),s_brand,('leak',3)),(F_(24.06),s_logo,('curve',)),(seg('learn'),s_learn,('leak',4)),(seg('t1'),s_t1,('zoom',)),(seg('t2'),s_t2,('orb',540,900)),(seg('t3'),s_prompt,('blur',)),(seg('t4'),s_chat,('curve',)),(F_(38.40),s_list,('push',)),
 (F_(43.20),s_test,('circle',540,960)),(F_(44.62),s_sec,('zoom',)),(seg('t9'),s_docker,('burn',)),(F_(46.55),s_vps,('zoom',)),(F_(47.22),s_rocket,('leak',5)),(seg('t10'),s_cicd,('leak',6)),(seg('notonly'),s_notonly,('burn',)),(seg('live'),s_live,('leak',0)),(F_(53.22),s_projects,('orb',540,960)),(seg('real1'),s_tested,('push',)),(F_(56.40),s_deployed,('zoom',)),
 (seg('real2'),s_real,('leak',1)),(seg('end'),s_card,('blur',)),(seg('py'),s_py,('leak',2)),(F_(66.08),s_enter,('orb',560,1000)),(seg('user'),s_user,('blur',)),(seg('cta'),s_cta1,('leak',5)),(F_(72.32),s_end,('up',))]
def hud_mode(fn,t):
    """corner label: 0 dark footage, 1 light stage, 2 brand poster, None hidden (the closing poster keeps its top clear)"""
    if fn is s_end: return None
    if fn is s_logo: return 2
    if fn is s_t2: return 0 if t<w('t2',1)-.05 else 1
    if fn is s_card: return int(t>59.86)
    return 0
