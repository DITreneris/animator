from pozos import *
import lenta,json,soundfile as sf,subprocess,bib2,pickle,hashlib
_face=lenta.face
def face(f):
    if isinstance(f,str) and '+' in f:
        b,k=f.split('+'); b=int(b) if b.isdigit() else b; R=_face(b).astype(np.float32)
        if k=='-': return _face(b)
        x=bib2.src(k); s=(slice(500,545),slice(190,205)); off=np.median((R-x)[s].reshape(-1,3),axis=0); off=np.clip(off,-25,25); m=bib2.m
        return np.clip(R*(1-m)+(x+off)*m,0,255).astype(np.uint8)
    return _face(f)
lenta.face=face; import pozos; pozos.face=face
T=json.load(open('voices/B2.json')); au,SR=sf.read('voices/B2.wav')
st=lambda i:T[i][3]; en=lambda i:T[i][4]
class _LC(dict):
    def __setitem__(s,k,v):
        if isinstance(v,np.ndarray) and sum(isinstance(x,np.ndarray) for x in s.values())>40: s.pop(next(q for q in s if isinstance(s[q],np.ndarray)))
        dict.__setitem__(s,k,v)
FPS=24; P,B,N=KL_['10.4'],NEWS['boom'],NEWS; pam=KL_['48.6']; ap=KL_['38.3']; pl=KL_['20.4']
FC=(350,1185); FL=(350,1020,185); C=_LC()
def jf(base,m,K,cl=None,nw=None,pose=None,txt=None,sh=False,rt=None,key=''):
    k=(str(base),m,K,key,pose,txt,sh,rt)
    if k not in C:
        f=f'{base}+{m}'; im=med((f,pose) if pose else f,cl=cl,nw=nw,K=K)
        if rt: im=rating(im,rt)
        if txt: im=sayK(im,txt,K,txt[:12] if m=='-' else '.',sh)
        C[k]=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA)
    return C[k]
def fix(key,fn):
    if key not in C: C[key]=cv2.resize(fn(),(1080,1920),interpolation=cv2.INTER_AREA)
    return C[key]
S=[] # (t0,t1,kind,kw)
def J(a,b,**k): S.append((a,b,'J',k))
def X(a,b,key,fn): S.append((a,b,key,fn))
X(0,.35,'on',lambda:cv2.imread('g0_ranka_0.png'))
X(.35,st(2)-.08,'off',lambda:cv2.imread('g0_ranka.png'))
J(st(2)-.08,st(3)-.04,base=3,K=KM,pose='moja',txt='Hello, city!')
J(st(3)-.04,st(5)-.04,base=2,K=K9,txt="You're on The Lunch Break!")
J(st(5)-.04,st(6)-.08,base='v1_03',K=K9,txt='I can feel you out there!')
X(st(6)-.08,st(8)-.1,'flora1',lambda:say(shop(2,35,None),'Jay. Not again.',FC,FL,[],'flora1'))
J(st(8)-.1,st(9)-.03,base='v2_03',K=K6,key='P',cl=P)
X(st(9)-.03,st(10)-.02,'moliugas',lambda:point(close(P,806,1015),420,1105))
J(st(10)-.02,st(14)-.1,base='v2_06',K=K6,key='P',cl=P,txt='Look at that pumpkin!')
X(st(14)-.1,st(15)-.03,'plunksna',lambda:point(close(pl,868,735,620,900),590,765,rot=56,s=1.15))
J(st(15)-.03,st(17)-.03,base=5,K=K6,key='pl',cl=pl)
J(st(17)-.03,st(18)-.03,base=4,K=K6,key='pl',cl=pl,txt='That poor leaf!')
J(st(18)-.03,st(19)-.1,base=4,K=K6,key='pl',cl=pl,txt='Bone dry!')
X(st(19)-.1,en(19)-.45,'hum',lambda:ins_clip(KL_['A'],bright=True))
X(en(19)-.45,en(19)+.05,'app',lambda:ins_clip(ap,bright=True))
X(en(19)+.05,st(21)-.1,'boom',lambda:ins_news(B))
J(st(21)-.1,en(21)+.3,base=5,K=K6,key='B',nw=B,cl=ap,txt='There goes UptimeZ.')
X(en(21)+.3,st(22)-.04,'fik',lambda:ins_news(N['fik']))
J(st(22)-.04,st(24)-.03,base='panika',K=K8,key='F',nw=N['fik'],cl=ap,txt='WAIT. THE FICUS?!',sh=True)
J(st(24)-.03,st(25)-.03,base='panika',K=K8,key='F',nw=N['fik'],cl=ap,txt='FORGET THE MEN!',sh=True)
J(st(25)-.03,st(26)-.1,base='panika',K=K8,key='F',nw=N['fik'],cl=ap,txt='SAVE THE FICUS!',sh=True)
X(st(26)-.1,en(26)+.05,'pam',lambda:ins_news(N['pam']))
J(en(26)+.05,st(28)-.06,base='v2_01',K=K6,key='pam',nw=N['pam'],cl=ap,txt='Oh, thank goodness.')
J(st(28)-.06,st(29)-.03,base=1,K=K6,key='g',cl=pam,txt='Anyway.')
X(st(29)-.03,st(30)-.08,'gele',lambda:point(close(pam,744,918),415,1085))
J(st(30)-.08,st(32)-.03,base='v2_03',K=KP,key='g',cl=pam,pose='piest',txt='Plot? No clue.')
J(st(32)-.03,st(34)-.03,base=2,K=KP,key='g',cl=pam,pose='piest',txt='Vocals? Missed them.')
J(st(34)-.03,st(36)-.04,base='v1_01',K=KP,key='g',cl=pam,pose='piest',txt='Plant care? Criminal!')
J(st(36)-.04,st(37)-.06,base='v2_03',K=KP,key='g',cl=pam,pose='piest',txt='Two cans out of five.',rt=2)
J(st(37)-.06,st(38)-.03,base=2,K=K6,key='g',cl=pam,txt="That's your Lunch Break!")
J(st(38)-.03,st(40)-.15,base=3,K=KM,key='g',cl=pam,pose='moja',txt='Water your plants!')
def ft():
    speech.MAX_W[0]=185; r=say(flora_tel(),"Jay. You were never on air.",(350,1196),(350,1025,190),[(506,900,900,1500)],'flora2'); speech.MAX_W[0]=300; return r
X(st(40)-.15,en(41)+.15,'flora2',ft)
X(en(41)+.15,st(42)-.05,'lempute',lambda:studio(('v2_03','tel'),cl=pam))
J(st(42)-.05,en(42)+.35,base=4,K=K6,key='g',cl=pam,pose='tel',txt='But I could feel them.')
t0=en(42)+.35
X(t0,t0+.6,'vel',lambda:studio(2,wave=True,on=True))
g0=cv2.imread('g0_ranka_0.png')
shp=lambda h:shop(2,h,g0[470:1060,250:1080])
X(t0+.6,t0+1.2,'tv27',lambda:shp(27)); END=t0+1.9; S.append((t0+1.2,END,'ZOOM',None))
if __name__=='__main__':
    e=np.array([np.sqrt((au[max(0,int((i/FPS-.02)*SR)):int((i/FPS+.04)*SR)]**2).mean()) if int(i/FPS*SR)<len(au) else 0 for i in range(int(END*FPS)+2)])
    def mth(i,base):
        t=(i//2*2)/FPS; q=[x for x in T if x[1]=='J' and x[3]-.02<=t<=x[4]-.04]
        if not q: return '-'
        x=q[0]; pk=e[int(x[3]*FPS):int(x[4]*FPS)+1].max(); r=e[i//2*2]/pk
        if r<.16: return 'M'
        if r<.36: return 'mazas'
        if r<.6: return 'E'
        w=x[2]; return 'O' if (i//4)%2 and any(z in w for z in('Oh','No','Proud','Round','Hello','out','goes','Wait','Forget')) else ('AA' if r>.85 else 'A')
    a_,b_=shp(17),shop(2,17,None); d=np.abs(a_.astype(int)-b_).max(2)>14; ys,xs=np.where(d); x0,x1,y0,y1=np.percentile(xs,.2),np.percentile(xs,99.8),np.percentile(ys,.2),np.percentile(ys,99.8); q=max((x1-x0)/830,(y1-y0)/590); print('tv',x0,x1,y0,y1,'q',q)
    pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i','voices/DJ_Jay_balsas_B2.mp3','-t',f'{END:.3f}','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','DJ_Jay_kalbanti_lenta.mp4'],stdin=subprocess.PIPE)
    n=round(END*FPS); used=[]
    for i in range(n):
        t=i/FPS; s=[x for x in S if x[0]<=t+1e-6][-1]
        if s[2]=='J': m=mth(i,0); m='-' if (m=='M' and False) else m; im=jf(m=m,**s[3])
        elif s[2]=='ZOOM':
            u=(t-s[0])/(s[1]-s[0]-1/FPS); u=u*u*(3-2*u); Z=(1/q)**u; # ekrano taškas TV (x0,y0) -> (250,470) g0 koordinatėse
            ex,ey=250+0,470+0; fx=(ex-x0/q)/(1-1/q); fy=(ey-y0/q)/(1-1/q); M=np.float32([[Z,0,fx*(1-Z)],[0,Z,fy*(1-Z)]]); im=cv2.warpAffine(a_,M,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            k=q*Z; G2=cv2.warpAffine(g0,np.float32([[k,0,fx*(1-k)],[0,k,fy*(1-k)]]),(1080,1920)); w=np.clip((u-.72)/.28,0,1); 
            im=cv2.addWeighted(im,1-w,cv2.resize(g0,(1080,1920)) if w>=1 else np.where(G2.any(2,keepdims=True),G2,im),w,0); im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA)
        else: im=fix(s[2],s[3])
        d=t-s[0]
        if s[2] not in('ZOOM','on','off') :        # trumpas šuolis kadro pradžioje ir lėtas priartėjimas
            z=1+.012*min(1,d/2.5)+(.02*max(0,1-d/.12)); im=cv2.warpAffine(im,np.float32([[z,0,270*(1-z)],[0,z,400*(1-z)]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            if s[2]=='J' and s[3].get('sh'): im=np.roll(im,(-1)**(i//2)*3,1)
        elif s[2]=='on': im=np.roll(im,(-1)**i*1,0)
        pr.stdin.write(im[...,::-1].tobytes())
    pr.stdin.close(); pr.wait()
    for r in REP:
        if r[0]!='.' or 'OK' not in r[2]: print(r[0],'|',r[1],'|',r[2])
    print('END',round(END,2),len(C)); json.dump([(round(s[0],2),round(s[1],2),s[2],(s[3] or {}).get('txt') if s[2]=='J' else '') for s in S],open('an/S.json','w'))
