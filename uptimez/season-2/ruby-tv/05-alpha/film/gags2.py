"""Ruby and Mom: four gags and the blooper reel. Tomas's 18 takes, cut out, over the empty studio.
python3 gags2.py [name|bloopers|all]   python3 gags2.py stills name t t ..."""
import cv2,numpy as np,math,sys,os,subprocess,soundfile as sf,cairo
import scipy.signal as sg
W0=os.path.dirname(os.path.abspath(__file__))+"/"; from cuts import cut,P
OD="/mnt/user-data/outputs/"; INK=(.13,.07,.07); _L={}
SPLIT={2:570,15:697}; PAIR={3,17,18}
HEART={12:(735,895,870,1080),10:(640,935,785,1075)}
def layers(n):
    """the take's two figures as premultiplied float layers (Ruby, Mom); a pair that holds hands stays one layer"""
    if n in _L: return _L[n]
    im,m=cut(n)
    if n in HEART: x0,y0,x1,y1=HEART[n]; m[y0:y1,x0:x1][heartmask(n)>0]=0
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9); s=np.full((2688,1),SPLIT.get(n,740)); 
    if n==2: s[1480:]=760
    L=np.arange(1512)[None]<s; f=lambda a:np.dstack([im*a[...,None],a*255]).clip(0,255).astype(np.uint8)
    _L[n]={"P":f(a)} if n in PAIR else {"R":f(a*L),"M":f(a*~L)}; return _L[n]
def heartmask(n):
    x0,y0,x1,y1=HEART[n]; a=cv2.cvtColor(cv2.imread(W0+"set/%02d.webp"%n)[y0:y1,x0:x1],cv2.COLOR_BGR2HSV); im=cv2.imread(W0+"set/%02d.webp"%n)[y0:y1,x0:x1].astype(int)
    r=((im[...,2]>190)&(im[...,1]<150)&(im[...,2]-im[...,1]>85)&(im[...,0]>70)).astype(np.uint8); _,l,q,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)))
    r=(l==1+q[1:,4].argmax()).astype(np.uint8); c,_=cv2.findContours(r,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); r=np.zeros_like(r); cv2.drawContours(r,c,-1,1,-1); return cv2.dilate(r,cv2.getStructuringElement(2,(17,17)))
ss=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
spring=lambda t,f=3.1,d=8.:math.exp(-d*t)*math.cos(2*math.pi*f*t) if t>=0 else 0.
def over(dst,l,x0=0,y0=0):
    h,w=l.shape[:2]; r=dst[y0:y0+h,x0:x0+w]; r[:]=cv2.add(cv2.multiply(r,cv2.merge([255-l[...,3]]*3),scale=1/255),l[...,:3])
Y0,Y1=640,1960
gx,gy=np.meshgrid(np.arange(1512,dtype=np.float32),np.arange(Y0,Y1,dtype=np.float32))
U=np.clip((1500-gy)/700,0,None)
def bend(l,lean,sq,hand=0.):
    """the figure bends from the hip: the head goes furthest; sq presses her down; hand moves only the joined hands"""
    if abs(lean)<.3 and abs(sq)<.3 and abs(hand)<.3: return l[Y0:Y1]
    x=gx-lean*U**1.5; y=gy-sq*U
    if hand: y=y-hand*np.exp(-((gx-735)/170)**4-((gy-1330)/130)**4)
    return cv2.remap(l[Y0:Y1],x,y-Y0,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def acting(seq,t):
    """seq: (time, take, direction, size). Wind up the other way, jump, pass the pose, settle, then lean a little further into it."""
    i=max(k for k in range(len(seq)) if seq[k][0]<=t+1e-6); T,n,d,a=seq[i]; q=t-T; lean=sq=0.
    if i: lean=-52*d*a*spring(q); sq=-24*a*spring(q,2.8,9.)
    lean+=d*7*ss(q/1.4); sq+=3.2*math.sin(2*math.pi*q/3.5)
    if i+1<len(seq):
        v=ss((t-(seq[i+1][0]-.2))/.17); lean-=seq[i+1][2]*24*seq[i+1][3]*v; sq+=17*seq[i+1][3]*v
    return n,lean,sq,q if i else 9.,d
def lines(im,who,d,q):
    """speed lines on the side she left, for four frames"""
    if q>.13 or d==0: return
    cx={"R":330,"M":1140}[who]-d*(275 if who=="R" else 300); s=q/.13
    for k,(dy,L) in enumerate(((-150,62),(-60,95),(40,70))):
        x=int(cx-d*30*s); y=930+dy; cv2.line(im,(x,y),(int(x-d*L*(1-.55*s)),y),(18,18,33),9-int(4*s),cv2.LINE_AA)
def cam(im,z,cx,cy):
    k=z*1080/1512; return cv2.warpAffine(im,np.float32([[k,0,540-cx*k],[0,k,(960-cy*k) if z>1 else 0]]),(1080,1920),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def push(z,cx,cy,v): z1=1+(z-1)*v; a=756/z1; b=1344/z1; return z1,min(1512-a,max(a,756+(cx-756)*v)),1344+(cy-1344)*v
def heart(im,t,T,D,a,b,n):
    if not T<=t<T+D: return
    x0,y0,x1,y1=HEART[n]; m=heartmask(n).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1); src=cv2.imread(W0+"set/%02d.webp"%n)[y0:y1,x0:x1]; l=np.dstack([src*m[...,None],m*255]).astype(np.uint8)
    u=(t-T)/D; e=u*u*(3-2*u)*.6+u*.4; x=a[0]+(b[0]-a[0])*e; y=a[1]+(b[1]-a[1])*e-190*math.sin(math.pi*u); z=.75+.75*math.sin(math.pi*min(1,u*.75)); 
    M=cv2.getRotationMatrix2D(((x1-x0)/2,(y1-y0)/2),math.degrees(.22*math.sin(2*math.pi*u)),z); M[0,2]+=200-(x1-x0)/2; M[1,2]+=200-(y1-y0)/2; o=cv2.warpAffine(l,M,(400,400)); over(im,o,int(x)-200,int(y)-200)
    if u>.12:
        d=1 if b[0]>a[0] else -1
        for k in(-28,2,30): cv2.line(im,(int(x-d*78),int(y+k)),(int(x-d*(125+12*(k==2))),int(y+k*1.2)),(150,120,245),7,cv2.LINE_AA)
def walker(t):
    """take 16 walked off: the legs swing from the hem, the body rises over each step"""
    im,m=cut(16); m=m.copy(); m[:,:745]=0; hem=np.zeros_like(m); cv2.fillPoly(hem,[np.int32([(700,0),(1512,0),(1512,1640),(1345,1640),(1312,1727),(1240,1752),(1180,1752),(1100,1735),(1000,1702),(930,1690),(700,1690)])],1)
    f=lambda m:(lambda a:np.dstack([im*a[...,None],a*255]).astype(np.uint8))(cv2.GaussianBlur(m.astype(np.float32),(0,0),.9))
    if "w" not in _L: g=np.arange(1512)[None]<1155; _L["w"]=(f(m*hem),f(m*(1-hem)*g),f(m*(1-hem)*~g))
    body,l1,l2=_L["w"]; ST=.29; k=t/ST; X=0 if t<=0 else 640*(t/1.25)**1.15; swing=(1-math.cos(math.pi*k))/2 if t>0 else 0.; up=-15*abs(math.sin(math.pi*k)) if t>0 else 0; tilt=2.2 if t>0 else 0
    out=np.zeros((2688,1512,4),np.uint8)
    for l,px,an in((l1,1050,38*swing),(l2,1215,-34*swing)):
        M=cv2.getRotationMatrix2D((px,1690),an,1.); M[0,2]+=X; M[1,2]+=up-10-(abs(math.sin(math.pi*k))*10 if t>0 else 0); o=cv2.warpAffine(l,M,(1512,2688)); r=out; r[:]=cv2.add(cv2.multiply(r,cv2.merge([255-o[...,3]]*4),scale=1/255),o)
    M=cv2.getRotationMatrix2D((1150,1750),-tilt,1.); M[0,2]+=X; M[1,2]+=up; o=cv2.warpAffine(body,M,(1512,2688)); return cv2.add(cv2.multiply(out,cv2.merge([255-o[...,3]]*4),scale=1/255),o)
def stage(t,R=None,M=None,PR=None,post=None,z=None,hand=0.,walk=None):
    im=P.copy()
    if PR: n,le,sq,q,d=PR; over(im,bend(layers(n)["P"],le,sq,hand),0,Y0)
    if walk is not None and walk<1.45: over(im,walker(walk)) if walk>0 else over(im,layers(16)["M"])
    for who,s in(("M",M),("R",R)):
        if s: n,le,sq,q,d=s; over(im,bend(layers(n)[who],le,sq),0,Y0)
    if post: post(im)
    return cam(im,*(z or(1,756,1344)))
def steps(t,S,v=.09):
    """from place to place, each arriving fast with one small rebound: no two pulls the same"""
    x=0.
    for T,to in S:
        if t>=T: q=t-T; x=to+(x-to)*math.exp(-q/v*1.6)*math.cos(2*math.pi*2.6*q)
    return x
def mikrofonas(t):
    if t<.6 : return stage(t,acting([(0,4,0,0)],t),acting([(0,4,0,0),(.6,3,-1,1.15)],t))
    if t<2.5:
        q=t-.6; X=steps(t,[(1.0,20),(1.4,-30),(1.9,46)]); wind=ss((t-2.3)/.18); v=ss((t-.95)/1.2)
        return stage(t,PR=(3,X+34*spring(q)+14*wind,-14*spring(q)+10*wind,q,-1),z=push(1.32,720,1130,v))
    v=1-ss((t-2.5)/.16); R=[(0,3,0,0),(2.5,2,-1,1.7),(3.55,8,1,.7),(4.75,4,1,.7)]; M=[(0,3,0,0),(2.5,2,-1,-1.1),(3.72,8,1,.9),(4.9,4,0,.6)]
    return stage(t,acting(R,t),acting(M,t),z=push(1.32,720,1130,v))
def buciniai(t):
    R=[(0,4,0,0),(1.27,11,-1,1.2),(2.35,10,1,1.),(3.3,9,1,.6),(4.5,4,-1,.6)]; M=[(0,4,0,0),(.5,12,-1,1.),(1.42,11,-1,.5),(2.5,10,1,.5),(3.12,9,1,1.2),(4.62,4,0,.6)]
    return stage(t,acting(R,t),acting(M,t),post=lambda im:(heart(im,t,.62,.65,(800,985),(385,1215),12),heart(im,t,2.47,.65,(712,1005),(1130,1215),10)))
def isejimas(t):
    R=[(0,4,0,0),(.65,6,-1,1.),(1.47,7,-1,1.),(2.3,15,-1,.9),(3.2,16,1,.7),(5.5,8,1,.9)]; M=[(0,4,0,0),(.52,6,1,.7),(1.35,7,-1,1.3),(2.17,15,1,1.2),(3.02,16,1,1.)]
    w=t-3.5; z=push(1.3,1130,1010,ss((t-1.5)/.5)*(1-ss((t-2.9)/.16)))
    return stage(t,acting(R,t),acting(M,t) if w<0 else None,walk=w if w>=0 else None,z=z)
def rankos(t):
    if t<.5: return stage(t,acting([(0,4,0,0),(.5,18,1,.9)],t),acting([(0,4,0,0),(.5,18,-1,.9)],t))
    if t<1.8: q=t-.5; h=-34*math.exp(-1.5*q)*math.sin(2*math.pi*2.5*q); return stage(t,PR=(18,0,-14*spring(q)+15*ss((t-1.6)/.17)+.16*h,q,0),hand=h)
    if t<3.05: q=t-1.8; return stage(t,PR=(17,0,-20*spring(q)+4*ss(q)+14*ss((t-2.85)/.17),q,0))
    return stage(t,acting([(0,17,0,0),(3.05,4,-1,.7)],t),acting([(0,17,0,0),(3.05,4,1,.7)],t))
GAG={"mikrofonas":(mikrofonas,5.5,[(.6,"grab"),(1.0,"tug"),(1.4,"tug"),(1.9,"tug2"),(2.5,"pop"),(2.52,"whoosh"),(3.6,"sigh"),(4.75,"soft")]),
"buciniai":(buciniai,5.2,[(.55,"kiss"),(.7,"fly"),(1.27,"ding"),(2.4,"kiss"),(2.55,"fly"),(3.12,"ding"),(4.5,"soft")]),
"isejimas":(isejimas,6.7,[(.52,"thud"),(1.35,"thud"),(2.17,"thud2"),(3.02,"whoosh")]+[(3.5+.29*k,"step") for k in range(1,5)]+[(5.6,"sigh")]),
"rankos":(rankos,3.7,[(.5,"pop"),(.62,"soft"),(1.02,"soft"),(1.42,"soft"),(1.8,"ding"),(3.05,"soft")])}
SR=48000; rng=np.random.default_rng(7)
def snd(k):
    x=lambda d:np.arange(int(d*SR))/SR; bp=lambda n,a,b:sg.sosfilt(sg.butter(2,[a,b],"band",fs=SR,output="sos"),rng.normal(size=n)); tau=2*np.pi
    if k in("grab","pop"): t=x(.10); return np.sin(tau*(380*t+1100*t*t))*np.exp(-t*40)*.6
    if k=="soft": t=x(.09); return np.sin(tau*(260*t+300*t*t))*np.exp(-t*45)*.3
    if k in("thud","thud2"): t=x(.28); return np.sin(tau*(95*t-60*t*t))*np.exp(-t*16)*(1. if k=="thud" else 1.3)
    if k in("tug","tug2"): L=.3 if k=="tug" else .5; t=x(L); f=(330+380*t/L)*(1. if k=="tug" else 1.25); return (np.sin(tau*np.cumsum(f)/SR)*.25+bp(len(t),500,2600)*.2)*np.sin(np.pi*t/L)
    if k=="whoosh": t=x(.35); return bp(len(t),300,2200)*np.sin(np.pi*t/.35)**2*.7
    if k=="fly": t=x(.5); return np.sin(tau*(700*t+500*np.sin(np.pi*t/.5)*.12))*np.sin(np.pi*t/.5)**2*.14
    if k=="sigh": t=x(.6); return bp(len(t),700,2300)*np.sin(np.pi*t/.6)**1.5*.4
    if k=="kiss": t=x(.13); return np.sin(tau*(700*t+3200*t*t))*np.exp(-t*24)*.5
    if k=="ding": t=x(.7); return (np.sin(tau*1318*t)+.5*np.sin(tau*1976*t))*np.exp(-t*7)*.3
    if k=="step": t=x(.12); return (np.sin(tau*150*t)*.7+bp(len(t),900,3000)*.25)*np.exp(-t*38)
    if k=="clap": t=x(.09); return bp(len(t),900,6000)*np.exp(-t*60)*.5
def write(path,n,fr,ev):
    a=np.zeros(int(n/30*SR)+SR)
    for t,k in ev: b=snd(k); i=int(t*SR); a[i:i+len(b)]+=b
    a+=sg.sosfilt(sg.butter(2,[120,900],"band",fs=SR,output="sos"),rng.normal(size=len(a)))*.004      # the room
    a=np.tanh(a*3.4)*.66; sf.write("out/g.wav",a[:int(n/30*SR)],SR)
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i","out/g.wav","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-movflags","+faststart",path],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(cv2.cvtColor(fr(i/30),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait()==0; print(path,n/30)
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="stills": 
        for t in a[2:]: cv2.imwrite("x/s_%s_%s.jpg"%(a[1],t),GAG[a[1]][0](float(t)))
    elif a[0]=="bloopers":
        import cairo
        R3=["mikrofonas","buciniai","isejimas"]; END={"mikrofonas":4.75,"buciniai":4.5,"isejimas":6.7}; T=[]; ev=[]; t=0
        for g in R3: T.append(t); ev+=[(t,"clap")]+[(t+q,k) for q,k in GAG[g][2] if q<END[g]]; t+=END[g]
        import film_text as ft
        def reel(q): i=max(j for j in range(3) if T[j]<=q+1e-6); return ft.card(GAG[R3[i]][0](q-T[i]),i+1)
        write(OD+"Ruby_Mom_bloopers.mp4",round(t*30),reel,ev)
    else:
        for g in(GAG if a[0]=="all" else a):
            f,L,ev=GAG[g]; write(OD+{"isejimas":"Ruby_Mom_gegas_isejo.mp4"}.get(g,"Ruby_Mom_gegas_%s.mp4"%g),round(L*30),f,ev)
