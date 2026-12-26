# Gyvi kadrai vietoj stovinčių: skaičiavimas 3-2-1, raidės į taktą, bėgantis 99.9 %, Jay galva ir kūnas, laistytuvų ruletė
NAVY=(31,42,68)
def _bg():
    y=np.linspace(0,1,1256)[:,None]; return np.repeat((np.array([210,232,244])*(1-.10*y))[:,None],712,1).reshape(1256,712,3).astype(np.float32)
def kort(k,sub,big=False,s=1.,dx=0,dy=0,rot=0):
    a=cv2.imread(L_+f'v/{k:02d}.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; h,w=a.shape[:2]; q=630/w*s; M=cv2.getRotationMatrix2D((w/2,h/2),rot,q); M[:,2]+=[356+dx-w/2,490+dy-h/2]
    r=cv2.warpAffine(a,M,(712,1256),flags=cv2.INTER_AREA); o=_bg()*(1-r[...,3:]/255)+r[...,:3]; p=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(p)
    if big: d.text((356-d.textlength('99.9%',font=F(140))/2+dx,890+dy),sub[0],font=F(140),fill='#1f2a44'); d.text((356-d.textlength(sub[1],font=F(80))/2+dx,1022+dy),sub[1],font=F(80),fill='#1f2a44'); return p
    f=F(76 if len(sub)<2 else 78); [d.text((356-d.textlength(x,font=f)/2,905+i*86),x,font=f,fill='#1f2a44') for i,x in enumerate(sub)]; return p
def skaic(u,D=1.2):                                             # premjeros skaičiavimas senu kino būdu
    n=min(2,int(u/D*3)); v=u/D*3-n; p=Image.fromarray(_bg().astype(np.uint8)[...,::-1]); S2=p.resize((1424,2512)); d=ImageDraw.Draw(S2); cx,cy,r=712,1190,560
    d.pieslice((cx-1500,cy-1500,cx+1500,cy+1500),-90,-90+360*v,fill=(214,196,160)); d.line((0,cy,1424,cy),fill=NAVY,width=10); d.line((cx,0,cx,2512),fill=NAVY,width=10)
    for q in (r,r-70): d.ellipse((cx-q,cy-q,cx+q,cy+q),outline=NAVY,width=16)
    z=1+.22*max(0,1-v/.3); f=F(int(760*z)); t='321'[n]; b=d.textbbox((0,0),t,font=f); d.text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),t,font=f,fill=(43,168,98) if n==2 else NAVY)
    return S2.resize((712,1256),Image.LANCZOS)
_BG={}
def _fonas(K,cl,nw):
    k=(K,id(cl),id(nw))
    if k not in _BG:
        if len(_BG)>5: _BG.pop(next(iter(_BG)))
        x0,y0,z=K; b=studio(None,nw=nw,cl=cl); b[1400:1484,0:30]=b[1400:1484,31:32]; _BG[k]=(lenta.cam(b,x0,y0,z),cl,nw)
    return _BG[k][0].astype(np.float32)
_LY={}
def _sl(f,ps,cx,chin,z):
    k=(f,ps,cx,chin,z)
    if k not in _LY:
        while len(_LY)>5: _LY.pop(next(iter(_LY)))
        r=headm(bgcut(lenta.face(f))); H=warp(r,150/(168*KSR/1.051)*z,cx,chin,ax=288*KSR/r.shape[1],ay=537*KSR/r.shape[0])[0]; T_=None
        if ps: bod,top,kk=pozos.PZ[ps]; KW=dict(ax=830*kk/bod.shape[1],ay=905*kk/bod.shape[0]); B=warp(bod,.6034/kk*z,cx,chin,**KW)[0]; T_=warp(top,.6034/kk*z,cx,chin,**KW)[0]
        else: B=warp(jay_fig.body(),.557*1.04*z,cx,chin,ax=830*jay_fig.KL/1728,ay=905*jay_fig.KL/2304)[0]
        _LY[k]=(B,H,T_)
    return _LY[k]
def gyvas(f,P,K,cl=None,nw=None,pose=None):                     # P=(rot,dx,dy,mastelis galvai, kūno pasvirimas) 1080 taškais
    x0,y0,z=K; X=lambda x:(x-x0)*z; Y=lambda y:(y-y0)*z; rot,dx,dy,sc,br=P; cx,ch=X(335),Y(1172); B,H,T_=_sl(f,pose,cx,ch,z)
    Mh=cv2.getRotationMatrix2D((cx,ch-60*z),rot,sc); Mh[:,2]+=[dx,dy]; Mb=cv2.getRotationMatrix2D((cx,Y(1398)),br,1); Mb[:,2]+=[dx*.3,dy*.3]; wa=lambda L,M:cv2.warpAffine(L,M,(1080,1920),flags=cv2.INTER_CUBIC)
    J_=merge(wa(B,Mb),wa(H,Mh)); J_=merge(J_,wa(T_,Mb)) if T_ is not None else J_
    im=_fonas(K,cl,nw); c_=max(0,min(1920,int(Y(1398)))); J_[c_:]=0; W_=np.zeros((1920,1080),np.uint8); W_[:c_]=255; put(im,J_,sh=(17,17),op=.2,rim=False,clip=W_)
    for n,w,x,y in (('pop',490,440,1484),('mic_c',172,150,1478)): put(im,warp(G(n),w/G(n).shape[1]*z,X(x),Y(y))[0],sh=(10,9),op=.2,rim=False)
    return im.clip(0,255).astype(np.uint8)
def panel2(im,n,sk=None):                                       # laistytuvai, kiekvienas su savo masteliu
    f=im.astype(np.float32); put(f,layer(lambda c:rr(c,48,238,840,186,16,'#fdf1d3')),sh=(10,12),op=.22,rim=False); r=G('can')
    for i in range(5):
        q=r.copy(); z=(sk or {}).get(i,1)
        if i>=n: g=q[...,:3].mean(2,keepdims=True); q[...,:3]=np.where(g<75,150,205+(g-128)*.12).clip(0,255)
        put(f,warp(q,142/r.shape[1]*z,133+i*168,380,rot=-14*(z-1)/.28)[0],sh=None,rim=False)
    return f.clip(0,255).astype(np.uint8)
_BB={}
def burb(K,txt,cl,nw,ps,f):                                     # burbulas vienas visam kadrui, stovi
    k=(K,txt,ps)
    if k not in _BB:
        a=gyvas(f,(0,0,0,1,0),K,cl,nw,ps); b=sayK(a,txt,K,txt[:12]); m=cv2.morphologyEx((cv2.absdiff(a,b).max(2)>3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); _BB[k]=(b,m[...,None])
    return _BB[k]
def sprogimas(i):                                               # sprogimas Ruby televizoriuje mirga
    k=i//3%4
    if ('nw',k) not in C:
        b=np.array(N['boom'].convert('RGB')); h,w=b.shape[:2]; hs=cv2.cvtColor(b,cv2.COLOR_RGB2HSV); red=((hs[...,0]<8)|(hs[...,0]>172))&(hs[...,1]>170)&(hs[...,2]<235); y=np.where(red.mean(1)>.45)[0]; y=y[y>h*.5]; y=int(y.min()) if len(y) else h
        M=cv2.getRotationMatrix2D((w/2,y/2),(0,4,-1,-5)[k],(1.02,1.12,1.05,1.16)[k]); o=cv2.warpAffine(b,M,(w,h),borderMode=cv2.BORDER_REPLICATE,flags=cv2.INTER_CUBIC); o[y:]=b[y:]; C[('nw',k)]=Image.fromarray(o)
    return C[('nw',k)]
# ---- įžanga: dainuotas jingle „DJ Jay! DJ Jay! He plays, you chew!“ (Runway, bb8d8041), žodžiai ir laidos vardas ekrane
_hm0=headm
def headm(r):                                                   # pilni žandai platesni už įprastą kaukę
    if not ZND[0]: return _hm0(r)
    m=jay_fig.poly_mask(r.shape[:2],[[(x*KSR,y*KSR) for x,y in [(0,0),(2000,0),(2000,462),(441,462),(428,482),(410,499),(385,510),(356,513),(340,531),(318,542),(290,544),(262,542),(235,531),(222,513),(205,512),(180,506),(158,494),(0,496)]]]); r=r.copy(); r[...,3]=cv2.min(r[...,3],m); return r
ZND=[0]
JGT=((0,'DJ JAY!'),(1.43,'DJ JAY!'),(2.81,'HE PLAYS!'),(4.21,'THE LUNCH BREAK'))
def izanga(r):
    j=[k for k,(a,_) in enumerate(JGT) if a<=r+1e-6][-1]; u=r-JGT[j][0]; b=np.exp(-((r-.02)%.706)*6); w=np.sin(2*np.pi*r/1.412); pop=np.exp(-u*11)
    f,P,K,ps=(('v3_08',(4*w,8*w,16*b,1,1.2*w),K6,None),('v2_06',(-4*w,-10*w,24*b,1+.03*pop,-1*w),KC,None),('v2_01',(7*np.sin(2*np.pi*(r-2.81)/.706),14*np.sin(2*np.pi*(r-2.81)/.706),34*b,1+.02*b,2.2*np.sin(2*np.pi*(r-2.81)/.706)),K6,None),('3+AA',(3*w,0,-14*pop,1+.03*pop,2.5*np.sin(2*np.pi*u*2.4)),KM,'moja'))[j]
    ZND[0]=f=='v3_09'; im=gyvas(f,P,K,pam,None,ps); ZND[0]=0
    q=im.astype(np.float32); put(q,layer(lambda c:rr(c,48,238,840,196,16,'#fdf1d3')),sh=(10,12),op=.22,rim=False); p=Image.fromarray(q.clip(0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(p)
    t=JGT[j][1]; big=j<3; s=(104 if big else 74)*(1+(.14 if big else .10)*pop); F_=F(int(s)); bx=d.textbbox((0,0),t,font=F_); top='THE LUNCH BREAK' if big else 'with DJ JAY'; F2=F(38)
    y0,y1=(252,368) if big else (384,316)                       # mažas laidos vardas viršuje, žodžiai apačioje; gale atvirkščiai
    d.text((468-d.textlength(top,font=F2)/2,y0 if big else 376),top,font=F2,fill='#215c41'); d.text((468-(bx[0]+bx[2])/2,y1-(bx[1]+bx[3])/2),t,font=F_,fill='#2ba862' if j==2 else '#1f2a44')
    return cv2.resize(np.array(p)[...,::-1],(1080,1920),interpolation=cv2.INTER_AREA)
