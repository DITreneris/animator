src=open('kalba.py').read().split("S=[] #")[0].replace('B2.','B3.'); exec(src)
L_='../../../../bloopers/letters/'
VC=cv2.VideoCapture('local/corporate_paradise_720.mp4'); _vf={}
VO=cv2.VideoCapture('local/corporate_paradise_1080_30-44s.mp4'); _raw=[None,None]
def raw(t):                                             # 1080 originalas, atkarpa nuo 30 s
    i=int(round(round(t*15)/15*30))-900
    if _raw[0]!=i: VO.set(1,i); _raw[:]=[i,VO.read()[1]]
    return _raw[1]
PILNI=lambda t:36.3<=t<37.13 or 37.8<=t<39.37
def vfull(t):
    f=raw(t)[...,::-1]
    return cv2.warpAffine(f,np.float32([[1,0,0],[0,1,64]]),(1080,1920),borderMode=cv2.BORDER_REFLECT) if t>=40.2 else f
def vf(t):
    i=int(round(t*15))
    if i not in _vf:
        f=raw(t); f=f if PILNI(t) else f[74:1846,43:1037]; _vf[i]=Image.fromarray(cv2.resize(f,(712,1256),interpolation=cv2.INTER_AREA)[...,::-1].copy())
    return _vf[i]
def card(k,sub,big=False):                              # k – raidžių kadras 1..16
    a=cv2.imread(L_+f'v/{k:02d}.png',-1); y=np.linspace(0,1,1256)[:,None]; bg=np.repeat((np.array([210,232,244])*(1-.10*y))[:,None],712,1).reshape(1256,712,3)
    r=cv2.resize(a,(630,1120),interpolation=cv2.INTER_AREA).astype(np.float32); q=r[...,3:]/255; o=bg.copy(); r,q=r[70:],q[70:]; o[:1050,41:671]=o[:1050,41:671]*(1-q)+r[...,:3]*q
    p=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(p); f=F(76 if len(sub)<2 else 84 if big else 78)
    if big: d.text((356-d.textlength(sub[0],font=F(140))/2,890),sub[0],font=F(140),fill='#1f2a44'); d.text((356-d.textlength(sub[1],font=F(80))/2,1022),sub[1],font=F(80),fill='#1f2a44'); return p
    for i,s in enumerate(sub): d.text((356-d.textlength(s,font=f)/2,905+i*86),s,font=f,fill='#1f2a44')
    return p
AP=vf(36.8); END_=card(16,['99.9%','uptime'],True); TI=card(16,['CORPORATE','PARADISE'])
def boomtv(k):                                          # Ruby televizoriaus vaizdas: raidės sprogsta
    b=N['boom'].copy().convert('RGB'); W_,H_=b.size; a=cv2.imread(L_+f'boom_v/{k:02d}.png'); key=(np.abs(a.astype(int)-[255,0,255]).max(2)<60)
    s=H_*.74/1500; a=a[180:1680]; key=key[180:1680]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); m=cv2.resize((~key).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)[...,None]; m=np.clip((m-.35)/.5,0,1)
    o=np.zeros((H_,W_,3),np.float32); o[:]=(210,232,244); x=(W_-a.shape[1])//2; Y=slice(10,10+a.shape[0]); o[Y,x:x+a.shape[1]]=o[Y,x:x+a.shape[1]]*(1-m)+a*m
    e=np.array(b)[...,::-1]; hs=cv2.cvtColor(e,cv2.COLOR_BGR2HSV); red=((hs[...,0]<8)|(hs[...,0]>172))&(hs[...,1]>170)&(hs[...,2]<235); rows=np.where(red.mean(1)>.45)[0]; rows=rows[rows>H_*.5]
    if len(rows): o[rows.min():]=e[rows.min():]
    return Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1])
_b=None
def panel(im,n,pop=0):
    f=im.astype(np.float32); put(f,layer(lambda c:rr(c,48,238,840,186,16,'#fdf1d3')),sh=(10,12),op=.22,rim=False); r=G('can')
    for i in range(5):
        q=r.copy()
        if i>=n: g=q[...,:3].mean(2,keepdims=True); q[...,:3]=np.where(g<75,150,205+(g-128)*.12).clip(0,255)
        put(f,warp(q,142/r.shape[1]*(1+(.28*pop if i==n else 0)),133+i*168,380,rot=(-14*pop if i==n else 0))[0],sh=None,rim=False)
    return f.clip(0,255).astype(np.uint8)
def clipf(pic,n,key):                                    # klipas per visą kadrą + laistytuvai
    k=('clip',key,n)
    if k in C: return C[k]
    global _b
    z=1.78; x0,y0=463,268; r=G('big_w'); sc=(.90*758)/r.shape[0]*z
    if _b is None: _b=cam(studio(None,cl=TI,bright=True),x0,y0,z)
    im=_b.astype(np.float32); put(im,warp(screen(r,pic),sc,(768-x0)*z,(1222-y0)*z,rot=2)[0],sh=None,rim=False); im=im.clip(0,255).astype(np.uint8)
    if n: im=panel(im,n)
    C[k]=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA); return C[k]
def jr(base,m,K,n=None,pop=0,**k):                        # Jay su laistytuvais; burbulas nuo kadro pradžios
    key=(str(base),m,K,n,pop,str(sorted((a,b) for a,b in k.items() if a not in('cl','nw'))))
    if key not in C:
        im=med((f'{base}+{m}',k['pose']) if k.get('pose') else f'{base}+{m}',cl=k.get('cl'),nw=k.get('nw'),K=K)
        if n: im=panel(im,n,pop)
        if k.get('txt'): im=sayK(im,k['txt'],K,k['txt'][:12] if m=='-' else '.',False)
        C[key]=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA)
    return C[key]
def mygt(press,n=0):                                     # mygtukas arti, Jay ranka iš viršaus kairės
    z=2.5; x0,y0=572-600/z,1330-1010/z; b=studio(None,on=press,cl=pam); im=cam(b,x0,y0,z)
    return point(im,(572-x0)*z-10,((1352 if press else 1190)-y0)*z-n,rot=112,s=1.7)
S=[]
def J(a,b,**k): S.append((a,b,'J',k))
def X(a,b,key,fn): S.append((a,b,key,fn))
def CLP(a,b,n,fn): S.append((a,b,'C',(n,fn)))
ix={}
for i,x in enumerate(T): ix.setdefault(x[2].split()[0].strip(',.!?')+str(x[0]),i)
s_=lambda k:st(ix[k]); e_=lambda k:en(ix[k])
hold=lambda p,key:(lambda u:(p,key))
_g=np.load('rw/gagai.npz'); GG={'G1':_g['G1'],'G2':_g['G2']}
S.append((0,s_('Hello2')-.08,'G1',None))
J(s_('Hello2')-.08,s_('You2')-.04,base=3,K=KM,pose='moja',txt='Hello, city!')
J(s_('You2')-.04,s_('Today3')-.12,base=2,K=K9)
t3=s_('Today3')-.12
def title(u):
    k=min(16,max(1,1+int((u-1.35)*14))); sub=['CORPORATE','PARADISE'] if u>s_('Corporate3')-t3 else []
    if u<1.35: return AP0,'tuscia'
    return card(k,sub),('ti',k,len(sub))
AP0=card(1,[]).copy(); AP0.paste(AP0.getpixel((5,600)),(0,0,712,1256))
CLP(t3,s_('World3')-.06,0,title)
J(s_('World3')-.06,s_('I4')-.04,base='v1_03',K=K9,cl=TI,key='T',txt='World premiere!')
J(s_('I4')-.04,s_('Human5')-.12,base=2,K=K9,cl=TI,key='T',txt='I can feel you out there!')
t5=s_('Human5')-.12; h6=s_('The6')
def fight(u):
    t=t5+u
    if t<h6-.05: v=32.25+min(u,.75)*.95
    else: v=min(35.05+(t-h6)*.75,35.86)
    v=round(v*15)/15; return vf(v),('v',v)
CLP(t5,s_('Nothing6')-.06,5,fight)
R=lambda a,b,o,n,**k:S.append((a,b,'R',(o,n,k)))
kv=vf(35.6)
R(s_('Nothing6')-.06,s_('Wait7')-.15,5,4,base=5,K=K6,cl=kv,txt='Nothing happened.')
CLP(s_('Wait7')-.15,s_('A7')-.06,4,hold(AP,'AP'))
R(s_('A7')-.06,s_('Approved8')-.15,4,3,base='v1_02',K=K6,cl=AP,txt='A fight with paperwork?!')
t8=s_('Approved8')-.15; o8=s_('Ohhh8'); d8=s_('The8')
def ko(u):
    t=t8+u
    if t<t8+.75: v=37.62+u*.9 if u<.74 else 38.3
    elif t<o8-.1: v=38.5
    elif t<d8-.3: v=min(38.95+(t-o8+.1)*.7,39.33)
    elif t<d8+.15: v=39.45+(t-d8+.3)
    else: v=min(40.35+(t-d8-.15)*.9,41.5)
    v=round(v*15)/15; return vf(v),('v',v)
CLP(t8,s_('Too9')-.12,3,ko)
R(s_('Too9')-.12,s_('Ninety10')-.12,3,2,base='v2_03',K=K6,cl=vf(41),txt='Too realistic.')
CLP(s_('Ninety10')-.12,e_('Ninety10')+.12,2,hold(END_,'END'))
tb=e_('Ninety10')+.12
S.append((tb,s_('Well11')-.12,'B',None))
J(s_('Well11')-.12,s_('Anyway12')-.25,base=5,K=K6,key='B',nw=N['boom'],cl=END_,txt="There's the 0.1%.")
R(s_('Anyway12')-.25,s_('Two12')-.05,2,2,base=2,K=K6,cl=END_,txt='Anyway. Final score!')
R(s_('Two12')-.05,s_('Jay13')-.08,2,2,base='v2_03',K=KP,cl=END_,pose='piest',txt='Two out of five.')
J(s_('Jay13')-.08,s_('Jay14')-.2,base=3,K=KM,key='E',cl=END_,pose='moja',txt='Jay out!')
def ft():
    speech.MAX_W[0]=185; r=say(flora_tel(),"Jay. You were never on air.",(350,1196),(350,1025,190),[(506,900,900,1500)],'flora2'); speech.MAX_W[0]=300; return r
X(s_('Jay14')-.2,e_('You14')+.15,'flora2',ft)
X(e_('You14')+.15,s_('But15')-.05,'lempute',lambda:studio(('v2_03','tel'),cl=END_))
J(s_('But15')-.05,e_('But15')+.4,base=4,K=K6,key='E',cl=END_,pose='tel',txt='But I could feel them.')
t0=e_('But15')+.4
g2=len(GG['G2'])/FPS; S.append((t0,t0+g2,'G2',None)); tP1=t0+9/FPS; tP1e=t0+18/FPS; tM2=t0+42/FPS
g0=cv2.imread('g0_ranka_0.png'); shp=lambda h:shop(2,h,g0[470:1060,250:1080])
X(t0+g2,t0+g2+.5,'tv27',lambda:shp(27)); END=round((t0+g2+1.2)*FPS)/FPS; S.append((t0+g2+.5,END,'ZOOM',None))
if __name__=='__main__':
    code=open('kalba.py').read().split("if __name__=='__main__':")[1]
    code='if 1:'+code
    code=code.replace("if s[2] not in('ZOOM','on','off') :","if s[2] not in('ZOOM','G1','G2'):").replace("'voices/DJ_Jay_balsas_B2.mp3'","'an/garsas.wav'").replace("elif s[2]=='ZOOM':","""elif s[2]=='C': p,key=s[3][1](t-s[0]); im=clipf(p,s[3][0],key)
        elif s[2]=='R':
            o,n_,k=s[3]; u=t-s[0]; q_=n_ if u>=.42 else o; pop=0 if o==n_ or not .42<=u<.67 else (1,1,.5,.5,.2,.2,.1)[min(6,int((u-.42)*24))]; k=dict(k); im=jr(k.pop('base'),mth(i,0),k.pop('K'),q_,pop,**k)
        elif s[2]=='B':
            u=t-s[0]; kk=2 if u<.3 else min(9,3+int((u-.3)*16)); im=fix(('bt',kk),lambda:ins_news(boomtv(kk))) if kk<9 else fix('boom',lambda:ins_news(N['boom']))
        elif s[2] in GG: im=GG[s[2]][min(len(GG[s[2]])-1,int((t-s[0])*FPS+.5))]
        elif s[2]=='ZOOM':""").replace("(s[3] or {}).get('txt') if s[2]=='J' else ''","''")
    exec(compile(open('garsas3.py').read(),'g','exec'))
    exec(code)
