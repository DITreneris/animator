"""Look B (audit 26 Dec 17:12): a rich music video in Sofia's shots, a plain cool office behind the scenes. Hard cut, no transitions."""
import paths as PT
import sys,functools,math,subprocess,numpy as np,cv2
import fly as FL,lips2,filmhd3 as M,look as LK
from PIL import Image,ImageDraw,ImageFont
film=M.film;H=M.H;B=M.B;FPS=24;N=606;V=lambda *a:np.array(a,np.float32)
GOLD,COOL=V(1.,.80,.40),V(.70,.55,1.)
near=lambda c,q,d:(np.abs(c-V(*q)).max(2)<d)
sh=lambda m,x,y:cv2.warpAffine(m,np.float32([[1,0,x],[0,1,y]]),(1080,1920))
soft=lambda m,s=1.2:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
# --- the fly: brighter belly and wings, 17 % bigger in the wide shots; where it is, there is no grain
FL.BELLY=(.13,.72,.68);FL.WING=(.93,.99,1.);POS=[];_fly=FL.fly
def fly(c,x,y,w,*a,**k):POS.append((x,y,w));return _fly(c,x,y,w,*a,**k)
_zoom=film.zoom
def zoom(im,s,at):POS[:]=[(x*s+at[0]*2*(1-s),y*s+at[1]*2*(1-s),w*s) for x,y,w in POS];return _zoom(im,s,at)
_flyp=film.flyp
def flyp(im,x,y,w,s,t,**k):
    if w in(210,200,150,130,185,112) and k.get('look')!=(-.9,.5):w=w*1.17
    return _flyp(im,x,y,w,s,t,**k)
for m in(M,film):m.fly=fly;m.zoom=zoom;m.flyp=flyp
# --- Sofia: gold edge on the hair, one flat shadow under the chin, deeper black, glossier red
def hairm(l):c=l[...,:3];return ((c[...,0]>.86)&(c[...,1]>.70)&(c[...,2]<.86)&(c[...,2]>.34)&(c[...,1]-c[...,2]>.12)&(l[...,3]>.9)&~near(c,(.87,.67,.52),.075)).astype(np.uint8)
def glam(l,f):
    l=l.copy();c=l[...,:3];al=(l[...,3]>.5).astype(np.uint8)
    dress=(c.max(2)<.20)&(c[...,2]>=c[...,0]*.98)&(al>0);l[...,:3]=c*(1-soft(dress,.8)*.38);c=l[...,:3]
    red=((c[...,0]>.55)&(c[...,1]<.28)&(c[...,2]<.30)).astype(np.uint8);r=soft(red,.8);l[...,:3]=c*(1-r)+np.clip(c*V(1.16,.85,.95),0,1)*r;c=l[...,:3]
    sk=cv2.morphologyEx((near(c,(.87,.67,.52),.10)&(al>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)));k,lb,st,_=cv2.connectedComponentsWithStats(sk)
    if k>1:
        j=1+int(np.argmax(st[1:,4]));face=(lb==j).astype(np.uint8);h=st[j,3];cs,_=cv2.findContours(face,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);fill=np.zeros_like(face);cv2.drawContours(fill,[max(cs,key=cv2.contourArea)],-1,1,-1)
        S=functools.reduce(np.maximum,[sh(fill,-int(h*.02*q/6),int(h*.105*q/6)) for q in range(1,7)])*sk*(1-fill);S[:st[j,1]+int(h*.6)]=0;s=soft(S,.8);l[...,:3]=l[...,:3]*(1-s*(1-V(.74,.60,.66)))
    hr=hairm(l);k,lb,st,_=cv2.connectedComponentsWithStats(hr);hr=np.isin(lb,[j for j in range(1,k) if st[j,4]>2600*f*f and st[j,1]+st[j,3]/2<1300]).astype(np.uint8);w=max(4,int(13*f));e=hr*(1-sh(hr,-w,w));e=cv2.morphologyEx(e,cv2.MORPH_OPEN,np.ones((3,3)));s=soft(e,.8)*.75;l[...,:3]=l[...,:3]*(1-s)+V(1.,.96,.78)*s
    o=int(9*f)+2;near_h=cv2.dilate(hr,np.ones((int(30*f)|1,)*2));out=soft(sh(al*near_h,o,-o)*(1-al),1.);out=out*(1-l[...,3:]);l[...,:3]+=GOLD*out;l[...,3:]+=out
    return l
G0_=M.G0
@functools.lru_cache(16)
def G0(n):
    l=G0_(n)
    if n in('n_plum','n_plumd','n_dark','n_two') and CLIP[0]:return l*.88
    if n=='n_stage':
        g=l.mean(2,keepdims=True);l=(g+(l-g)*.90);m=np.zeros((1920,1080),np.float32);m[560:980,:215]=1;m[560:980,850:]=1;return l*(1-.18*cv2.GaussianBlur(m,(0,0),30)[...,None])
    F=dict(s_=1.,g1=1.,g2b=.7,g2s=.46,sol=1.,w_=.55);k=next((k for k in F if n.startswith(k)),None)
    if k is None or n[:3]=='g1r' or n=='solo' and 0:return l
    if k=='w_' or k=='g2s':
        l=l.copy();c=l[...,:3];d=(c.max(2)<.20)&(c[...,2]>=c[...,0]*.98)&(l[...,3]>.9);
        if k=='w_':l[...,:3]=c*(1-soft(d,.8)*.38)
        return l
    return glam(l,F[k])
CLIP=[True];M.G0=lambda n:G0(n)
_lips=lips2.draw
def lips(c,X,Y,f,p,closed):
    _lips(c,X,Y,f,p,closed)
    if closed or p[1]*2*f<22*f:rx=p[0]*2*f;c.set_source_rgb(1,.62,.62);c.set_line_width(4*f);c.set_line_cap(1);c.move_to(X-rx*.55,Y-5.5*f);c.line_to(X-rx*.12,Y-6.5*f);c.stroke()
lips2.draw=lips
# --- the stage light: wider cone and floor pool, firmer contact shadow, warm edge on hair, cool edge on the dress
def sh_(x):return M.blob(None,(x,1766,225,21),.8)
def pool(x,rx,y=1760):
    rx=rx*1.15;src=(x+(540-x)*.35,-160);P=[[src[0]-52,src[1]],[src[0]+52,src[1]],[x+rx,y],[x-rx,y]];return M.blob(P,(x,y,rx,rx*.2),2),M.blob(None,(x,y,rx,rx*.2),1.5)
def wide(sx,look,i,px,rx,on=1.,mouth=None,shx=0):
    b=M.G(f'w_{look}0');b=M.warp(b,to=(270+(sx-540)/2,480));a=b[...,3:];bg=M.G('stage').copy();bg=bg*(1-.68*sh_(sx));sc=M.over(bg,b);al=a[...,0].copy();al[1738:]=0
    r=np.clip(al-sh(al,-10,4),0,1)[...,None]*a;r2=np.clip(al-sh(al,8,3),0,1)[...,None]*a;hm=soft(cv2.dilate(hairm(b),np.ones((27,27))),3);col=GOLD*hm+COOL*(1-hm)
    dk=sc*V(.42,.36,.58)+M.AMB*.12;dk=dk*(1-r*.95)+col*r*.95;dk=dk*(1-r2*.45)+col*.75*r2*.45;sc=sc*(1-r*.8)+col*r*.8
    if on<=0:return dk,sc
    m,e=pool(px,rx);m=m*on;e=e*on;im=dk*(1-m)+(sc*1.04+M.SPOT*.10)*m;return im+(M.SPOT-im)*e*(1-a)*.45,sc
M.sh_,M.pool,M.wide=sh_,pool,wide
# --- behind the scenes: Pam's arms shake under the fan
_G=M.G;TR=np.random.default_rng(5).uniform(-1,1,(400,2))
def turned(n,l):                                        # head turned: her painted lips open and close with the words
    q=M.spotlip(n)
    if q is None:
        if n!='g1_55':return l
        q=(258,1092,133,98)
    cx,cy,w,h=q[:4]
    if cx>=380:return l
    i=M.CUR[0]%N;p=M.LP[i];t=11 if M.LC[i] else max(17,min(66,p[1]*2*.92));s_=t/(h/2);H2=h/2;R=H2+62
    yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);d=np.abs(yy-cy);src=np.where(d<=t,d/s_,np.where(d<R,H2+(d-t)*(R-H2)/(R-t),d));f=np.clip((w/2+34-np.abs(xx-cx))/26,0,1)
    return cv2.remap(l,xx,(cy+np.sign(yy-cy)*(d+(src-d)*f)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def clmouth(l):                                         # beside the Client she is still singing the end of the line
    i=M.CUR[0]%N
    if M.LC[i]:return l
    cx,cy,f=800.5,1028,.44;l=l.copy();sk=np.median(l[995:1008,790:812].reshape(-1,l.shape[2]),0);e=np.zeros((1920,1080),np.uint8);cv2.ellipse(e,(800,1028),(36,13),0,0,360,255,-1,cv2.LINE_AA);e=cv2.GaussianBlur(e,(0,0),1.4).astype(np.float32)[...,None]/255
    l=l*(1-e)+sk*e;l[...,:3]=M.cdraw(l[...,:3],lambda c:lips2.draw(c,cx,cy,f,M.LP[i],False));return l
def G(n):
    if n=='g1_67':n='g1_68'                             # Gemini lost her ponytail for one frame
    l=_G(n)
    if n[:3]=='g1_':l=turned(n,l)
    if n in('cl0','cl1','cl2'):l=clmouth(l)
    if n[:2]=='pu' and n[2:].isdigit():
        d=TR[(M.CUR[0]//2)%400]*V(4.2,2.2);yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);w=np.clip((1345-yy)/170,0,1);l=cv2.remap(l,(xx-float(d[0])*w).astype(np.float32),(yy-float(d[1])*w).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return l
M.G=G;film.G=G
BACK=(M.s3,M.s4,M.s7,M.s10,M.s13)
def office(im):g=im.mean(2,keepdims=True);return np.clip((g+(im-g)*.90)*V(.93,1.0,1.06)+V(0,.006,.012),0,1)
def flymask():
    m=np.zeros((480,270),np.float32)
    for x,y,w in POS:cv2.ellipse(m,(int(x/4),int(y/4)),(int(w*.15),int(w*.13)),0,0,360,1,-1)
    return cv2.resize(cv2.GaussianBlur(m,(0,0),3),(1080,1920))[...,None]
FT=PT.FONTS
@functools.lru_cache(2)
def tl():
    L=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(L)
    def T(y,t,sz,w,it=0,sp=0,o=5):
        f=ImageFont.truetype(FT+('Montserrat-Italic-wght.ttf' if it else 'Montserrat-wght.ttf'),sz);f.set_variation_by_axes([w])
        for dx,dy,col in((o,o,(18,8,16,255)),(0,0,(255,255,255,255))):
            x=60+dx
            if not sp:d.text((x,y+dy),t,font=f,fill=col,stroke_width=1 if dx else 0,stroke_fill=col);continue
            for ch in t:d.text((x,y+dy),ch,font=f,fill=col);x+=d.textlength(ch,font=f)+sp
    T(1190,'Sofía',124,800,o=6);T(1318,'Bug in My Sobriety',58,700,1);T(1392,'UPTIMEZ RECORDS',28,700,sp=4,o=3);return np.array(L).astype(np.float32)/255
def title(im):t=tl();return im*(1-t[...,3:])+t[...,:3]*t[...,3:]
LOOK=dict(gr=.014)
def frame(i):
    T=i/FPS;M.CUR[0]=i;POS.clear()
    for (a,f),(b,_) in zip(M.SH,M.SH[1:]):
        if T<b*B-1e-6 or b==48:
            back=f in BACK
            if CLIP[0]==back:CLIP[0]=not back;G0.cache_clear()
            im=np.clip(f(T-a*B,T,i),0,1).astype(np.float32)
            im=office(im) if back else LK.look(im,'A',i,LOOK['gr'],flymask())
            if .75<=T<6*B-1e-6:im=title(im)
            return (np.clip(im,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p {PT.W}hd/p_{a}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(frame(i).tobytes())
    p.stdin.close();p.wait()
