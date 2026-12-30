"""The four covers (v2, approved 30 Dec) from film frames kept in assets/."""
import cv2,numpy as np,sys
from mk import *
import neon
INK=(23,17,22)
def cut(im,box,seeds,ink=78,extra=None,hold=None,clear=()):
    """figures off their painted room: the room is flooded from its edges up to the ink; what is left in the largest pieces stays"""
    x0,y0,x1,y1=box; b=im[y0:y1,x0:x1]; big=cv2.resize(b,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); d=(big.max(2)<ink).astype(np.uint8); free=1-d; free=free if hold is None else free*(1-hold(big).astype(np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(free,connectivity=4); out=np.zeros(l.shape,bool)
    for x,y in seeds:
        q=l[(y-y0)*2,(x-x0)*2]; 
        if q: out|=l==q
    if extra is not None: out|=cv2.morphologyEx(extra(big).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0
    for u0,v0,u1,v1 in clear: out[(v0-y0)*2:(v1-y0)*2,max(0,(u0-x0)*2):(u1-x0)*2]=True
    k=(~out).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(k); keep=np.zeros_like(k)
    for i in range(1,n):
        if s[i,4]>60000: keep[l==i]=1
    a=cv2.GaussianBlur(cv2.erode(keep,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.1); return big,a
def ch(b): z=b.astype(int); return z[...,2],z[...,1],z[...,0]
def beige(b): R,G,B=ch(b); m=(R-B>10)&(R-B<52)&(R>112)&(R<217)&(abs(R-G)<26); m[int(1312-740)*2:]=False; return cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0
def ear(b): R,G,B=ch(b); m=np.zeros(R.shape,bool); m[(602-300)*2:(682-300)*2,(478-40)*2:(514-40)*2]=1; return m&(R-B>95)&(R>150)
def reg(b,ox,oy,box): m=np.zeros(b.shape[:2],bool); m[(box[1]-oy)*2:(box[3]-oy)*2,(box[0]-ox)*2:(box[2]-ox)*2]=1; return m
def beige1(b): R,G,B=ch(b); m=(R-B>6)&(R-B<56)&(R>140)&(R<232)&(abs(R-G)<30); return m&(reg(b,20,740,(536,1284,760,1307)))
def pink(b): R,G,B=ch(b); return (abs(G-B)<24)&(R-G>28)&(R-G<90)&(R>165)
def tugx(b): R,G,B=ch(b); return pink(b)&(reg(b,40,300,(185,650,262,805))|reg(b,40,300,(260,650,292,757))|reg(b,40,300,(478,480,560,700)))|((R>215)&(G>165)&(B<190)&(R-B>50))&reg(b,40,300,(720,318,960,346))
def tugs(b): R,G,B=ch(b); return ((R<195)&(R-B>70)&(G<112)&(G>34)&(R-G>45)&(G-B>8))|(B>R+45)|(reg(b,40,300,(478,480,548,690))&~pink(b))|((R>188)&(R-B>58)&(R-B<118)&(G>140)&(G<200)&(G-B>24))
def low(im,y0,cut,tone,k=.55):
    """the set's own wall goes on upwards from row y0, darker towards the title"""
    o=im.copy(); o[:y0]=im[y0:y0+3].mean(0,keepdims=True).astype(np.uint8); return o
def rays(a,b,cy=1100):
    Y,X=np.mgrid[0:H,0:W]; o=np.zeros((H,W,3),np.float32); o[:]=a; o[(np.floor(np.arctan2(Y-cy,X-540)/(np.pi/11))%2)==0]=b; v=1-.22*np.clip(np.hypot((X-540)/900,(Y-1000)/1300)-.35,0,1)[...,None]; return cv2.GaussianBlur(np.clip(o*v,0,255).astype(np.uint8),(3,3),0)
def lay(bg,fig,k,x,y):
    """k: film scale; (x,y) where the box's corner lands"""
    q,a=fig; M=np.float32([[k/2,0,x],[0,k/2,y]]); p=cv2.warpAffine(q.astype(np.float32)*a[...,None],M,(W,H),flags=cv2.INTER_AREA if k<1.4 else cv2.INTER_CUBIC); m=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)[...,None]; return np.clip(bg*(1-m)+p,0,255).astype(np.uint8)
def head(im,L):
    p=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(p)
    for t,s,y in L:
        f=ImageFont.truetype(LF,s); w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=(255,205,64),stroke_width=max(12,s//13),stroke_fill=(38,24,20))
    return np.array(p)[...,::-1].copy()
TY,Y1,Y2,SZ=284,360,537,176      # one height for the four covers
def two(im,a,b): return tag(head(im,[(a,SZ,Y1),(b,SZ,Y2)]),TY)
def tag(im,y=300):
    """the season's one small lockup: his neon letters and SEASON 2 on one row"""
    q=np.zeros((660,1080,3),np.uint8); s=.61; base=im.copy(); n=neon.draw(im,60,s,y); 
    d=np.abs(n.astype(int)-im).max(2); xs=np.where(d[y-60:y+60].max(0)>25)[0]; w0=xs[0]; w1=xs[-1]; f=ImageFont.truetype(LF,70); p=Image.new('RGB',(10,10)); tw=ImageDraw.Draw(p).textlength('SEASON 2',font=f); tot=(w1-w0)+36+tw; dx=int((W-tot)/2-w0)
    n=neon_at(im,y,s,dx); p=Image.fromarray(n[...,::-1]); d=ImageDraw.Draw(p); d.text((w1+dx+36,y),'SEASON 2',font=f,fill=(255,255,255),anchor='lm',stroke_width=8,stroke_fill=(38,24,20)); return np.array(p)[...,::-1].copy()
def neon_at(im,y,s,dx): return np.roll(neon.draw(np.roll(im,-dx,1),60,s,y,glow=.22,ink=8),dx,1)
def checks(n,im):
    d=im.copy(); o=d.copy(); o[:192]=(200,60,200); o[1440:]=(60,60,200); o[760:1720,940:]=(60,160,255); d=cv2.addWeighted(d,.62,o,.38,0); s=np.full((960,1180,3),245,np.uint8); s[:,:540]=cv2.resize(d,(540,960),interpolation=cv2.INTER_AREA); s[20:233,570:690]=cv2.resize(im,(120,213),interpolation=cv2.INTER_AREA); s[260:740,570:930]=cv2.resize(im[240:1680],(360,480),interpolation=cv2.INTER_AREA); s[20:233,720:840]=cv2.resize(cv2.GaussianBlur(im,(0,0),3),(120,213)); return s
def c1():
    im=cv2.imread(ASSETS+'cover_1_e01.png'); z=im.astype(int); q=(abs(z-np.array(im[936,350].astype(int))).max(2)<14); sd=[(x,y) for x in range(342,418,3) for y in range(918,952,3) if q[y-1:y+2,x-1:x+2].all()]; print(im[936,350],len(sd)); f=cut(im,(20,740,760,1452),sd+[(300,760),(560,770),(63,840),(63,943),(322,1110),(359,1234),(300,1010),(40,1100),(340,1000),(735,800)],extra=beige1,clear=((20,740,80,912),(20,905,98,975),(319,912,342,966),(338,916,416,927),(338,942,370,952),(311,918,322,926),(311,943,322,951))); bg=rays((48,34,196),(38,26,168)); bg=lay(bg,f,1.62,-10,775); sh=np.zeros((H,W),np.float32); cv2.fillPoly(sh,[np.int32([(672,1806),(1050,1806),(1085,1838),(716,1838)])],1); sh=cv2.GaussianBlur(sh,(0,0),7); w=cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY)<0; sh[:1806]=0; bg=np.clip(bg*(1-.42*sh[...,None]),0,255).astype(np.uint8); return two(bg,'CEO IS','MISSING.')
def dust(o,y0,h):
    """under the slab: its shadow on the room, plaster coming down, the old bump's ticks by the microphone gone"""
    Y=np.arange(H)[:,None]; e=(y0+h+9)[None]; d=Y-e; a=np.where(d>0,np.clip(1-d/95.,0,1),0)[...,None]; o=np.clip(o*(1-.5*a),0,255).astype(np.uint8)
    for x0,y0_,x1,y1 in ((832,1538,858,1577),(804,1566,835,1581)):
        z=o[y0_:y1,x0:x1].copy(); q=(z.max(2)<95).astype(np.uint8); o[y0_:y1,x0:x1]=cv2.inpaint(z,cv2.dilate(q,np.ones((5,5),np.uint8)),4,cv2.INPAINT_TELEA)
    o[1580:1632,794:834]=np.median(o[1580:1632,772:792],axis=1,keepdims=True).astype(np.uint8)      # the desk's own rows run on
    r=np.random.default_rng(5)
    for x,y,s,t in ((505,1010,26,.3),(585,1085,17,1.1),(640,1000,13,2.),(545,1185,12,.7),(618,1240,20,1.7),(60,985,20,.9),(1030,1010,22,.2),(95,1100,12,2.2),(1018,1120,13,1.3)):
        n=6; p=[(x+s*(.75+.35*r.random())*np.cos(t+k*2*np.pi/n),y+s*(.6+.35*r.random())*np.sin(t+k*2*np.pi/n)) for k in range(n)]; p=np.int32(np.array(p)*16)
        cv2.fillPoly(o,[p],(236,246,248),cv2.LINE_AA,4); cv2.polylines(o,[p],True,INK,6,cv2.LINE_AA,4)
    for _ in range(9): x,y=int(r.uniform(470,660)),int(r.uniform(960,1330)); cv2.circle(o,(x,y),int(r.integers(2,5)),(225,232,236),-1,cv2.LINE_AA)
    return o
def c2():
    im=cv2.imread(ASSETS+'cover_2_crisis.png'); k=1.1; x=-22; y=872-k*790; o=cv2.warpAffine(im,np.float32([[k,0,x],[0,k,y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    v=rays((132,48,96),(112,36,80)); o[:800]=v[:800]; sl=cv2.imread(ASSETS+'cover_2_ceiling.png')[30:268].astype(np.float32); m=np.zeros(sl.shape[:2],np.uint8); lit=(np.abs(sl-np.float32((184,190,190))).max(2)<30)|(np.abs(sl-np.float32((104,110,110))).max(2)<16); h=np.array([np.where(lit[:,c])[0].max() if lit[:,c].any() else 0 for c in range(W)]); h=cv2.blur(h.astype(np.float32)[None],(5,1))[0]
    q=np.clip(sl*1.3,0,255); q[(sl.max(2)<75)]=sl[sl.max(2)<75]; Y=np.arange(len(sl))[:,None]; a=np.clip(h[None]+9-Y,0,1)[...,None]; y0=718; o[y0:y0+len(sl)]=np.clip(o[y0:y0+len(sl)]*(1-a)+q*a,0,255); cv2.line(o,(0,y0+2),(W,y0+2),INK,10); o=dust(o,y0,h)
    return two(o,'ONLY','A CEILING.')
def c3():
    im=cv2.imread(ASSETS+'cover_3_debate.png'); f=cut(im,(40,300,1060,1332),[(50,330),(500,330),(1050,330),(545,700),(60,1300),(530,1300),(1040,1300),(620,480),(1040,900),(1000,1172),(1045,1172),(1045,1215),(225,670),(590,1200)],hold=tugs,extra=tugx,clear=((993,917,1060,936),)); bg=rays((98,45,17),(72,32,11)); bg=lay(bg,f,1.13,-24,755); return two(bg,'IS THIS','YOUR BAG?')
def figs4(im,k,x,y):
    """the two heads: they stay in front of the rays"""
    src=cv2.imread(ASSETS+'cover_4_e01.png'); b=src.astype(int); m=np.zeros((H,W),np.uint8); hair=(b[...,2]-b[...,0]>50)&(b[...,2]<215)&(b[...,1]<120)|(b.max(2)<95); foam=(b.min(2)>205); q=(hair|foam); q[:560]=0; q[:,430:680]&=foam[:,430:680]
    q=cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(q); z=np.zeros_like(q)
    for i in range(1,n):
        if s[i,4]>9000: c,_h=cv2.findContours((l==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(z,c,-1,1,-1)
    return cv2.GaussianBlur(cv2.warpAffine(z.astype(np.float32),np.float32([[k,0,x],[0,k,y]]),(W,H)),(0,0),1.2)
def c4():
    im=cv2.imread(ASSETS+'cover_4_e01.png'); k=1.14; x=-62; y=752-k*585; im=low(im,560,0,0); o=cv2.warpAffine(im,np.float32([[k,0,x],[0,k,y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); g=np.clip((760-np.arange(H))/520.,0,1)[:,None,None]; o=np.clip(o*(1-.62*g)+np.float32((40,70,214))*(.62*g),0,255).astype(np.uint8); v=rays((74,140,240),(48,104,226)); m=np.clip((860-np.arange(H))/200.,0,1)[:,None,None]; fg=figs4(im,k,x,y)[...,None]; m=m*(1-fg); o=np.clip(o*(1-m)+v*m,0,255).astype(np.uint8)
    dk=cv2.erode(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); g=o.max(2,keepdims=True); t=np.clip((120-dk.max(2,keepdims=True).astype(float))/60.,0,1)*fg; o=np.clip(o*(1-t)+dk*t,0,255); o=np.clip((o-128)*1.07+126,0,255).astype(np.uint8)
    return two(o,'JOINING','US LIVE.')
if __name__=='__main__':
    R=[]; Q=[]
    for n,f in enumerate((c1,c2,c3,c4),1):
        x=np.ascontiguousarray(f()); cv2.imwrite(f'A{n}.png',x); R.append(cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA)); Q.append(checks(n,x)); cv2.imwrite(f'P{n}.jpg',x)
    cv2.imwrite('ca.jpg',np.hstack(R)); cv2.imwrite('cq.jpg',np.vstack([np.hstack(Q[:2]),np.hstack(Q[2:])])); cv2.imwrite('cb.jpg',np.hstack([cv2.imread('A1.png')[780:],cv2.imread('A3.png')[740:1880]]))
