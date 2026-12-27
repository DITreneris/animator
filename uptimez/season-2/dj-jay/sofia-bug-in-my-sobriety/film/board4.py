"""stills for v2: the silent war for the light, and four effects. 1080x1920, no video."""
from kit3 import *
import random
FL=1560                                                # the stage floor line
def txt(c,s,x,y,z,col,b=1):c.select_font_face('Inter',0,b);c.set_font_size(z);e=c.text_extents(s);c.set_source_rgb(*col);c.move_to(x-e.width/2-e.x_bearing,y);c.show_text(s)
def invoice(c):                                        # canon: Daddy's Home, 200x260, centred
    RED=H('#D91E1E');c.rectangle(-100,-130,200,260);c.set_source_rgb(1,.99,.97);c.fill();txt(c,'INVOICE',0,-88,34,INK);txt(c,'COFFEE MACHINE',0,-60,17,INK,0);txt(c,'REPAIR',0,-40,17,INK,0)
    c.set_source_rgb(.68,.66,.62);c.set_line_width(3)
    for y in(-26,-17):c.move_to(-66,y);c.line_to(66,y);c.stroke()
    txt(c,'$80',0,54,76,RED);c.save();c.translate(0,92);c.rotate(-.17);c.rectangle(-66,-20,132,40);c.set_source_rgb(*RED);c.set_line_width(5);c.stroke();txt(c,'UNPAID',0,11,30,RED);c.restore()
def shred(c,i,L=90,bend=0.,lw=5):                      # one strip of the same invoice, 22 wide
    x0=-100+(i%9)*22.2;y0=(-130,-60,20,40)[i//9%4];c.save();poly=lambda:(c.new_path(),c.move_to(-11,-L/2),c.curve_to(-11+bend,-L/6,-11-bend,L/6,-11,L/2),c.line_to(11,L/2),c.curve_to(11-bend,L/6,11+bend,-L/6,11,-L/2),c.close_path())
    poly();c.save();c.clip();c.translate(-x0-11,-y0-L/2);invoice(c);c.restore();poly();c.set_source_rgb(*PR.INKB);c.set_line_width(lw);c.stroke();c.restore()
def draw(im,f):
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920);c=cairo.Context(q);c.set_line_join(1);c.set_line_cap(1);f(c);a,al=arr(q);return im*(1-al)+a
def rain(im,n,seed,z=(1.,1.5),avoid=()):
    r=random.Random(seed);P=[]
    while len(P)<n:
        x,y=r.uniform(30,1050),r.uniform(40,1880)
        if any(math.hypot(x-a,y-b)<120 for a,b in P) or any(math.hypot(x-a,y-b)<R for a,b,R in avoid):continue
        P.append((x,y))
    def f(c):
        for x,y in P:c.save();c.translate(x,y);c.rotate(r.uniform(-1.4,1.4));k=r.uniform(*z);c.scale(k,k);shred(c,r.choice((3,4,5,19,20,21,22,23,28,30,31,32,0,8)),r.uniform(70,105),r.uniform(-9,9));c.restore()
    return draw(im,f)
def stage():
    q,c,k=surf();c.identity_matrix();c.set_source_rgb(*H('#35142F'));c.paint()
    for r,col in((610,(.27,.09,.25)),(480,(.36,.11,.30)),(350,(.45,.14,.34))):c.arc(540,960,r,0,7);c.set_source_rgb(*col);c.fill()
    c.rectangle(0,FL,1080,400);c.set_source_rgb(*H('#24101F'));c.fill();c.set_source_rgb(*H('#1C0C1F'));c.rectangle(0,FL-5,1080,10);c.fill();return arr(q)[0]
COLD=lambda b=(-17,-17,1):{'lids':(.30,.30),'pupil':5.0,'look':(0,0),'closed':None,'brows':(b,b),'mouth':('line',8,0,0,0,0)}
def body(x,lk,s=1.72,P=None,lag=(0,0),wind=0.):q,c,k=surf();o=sofia(k,x/2,880,s,P or COLD(),lk,'W1_rest',lag=lag,wind=wind);a,al=arr(q);return np.dstack([a,al]),o
def pool(x,rx,y=1760):                                # a lamp from above: the cone and its pool on the floor
    src=(x+(540-x)*.35,-160);m=soft(lambda q:(cv2.fillPoly(q,[np.int32(np.array([[src[0]-26,src[1]],[src[0]+26,src[1]],[x+rx,y],[x-rx,y]])*8)],255,cv2.LINE_AA,3),cv2.ellipse(q,(int(x),y),(int(rx),int(rx*.20)),0,0,360,255,-1,cv2.LINE_AA)),4)
    e=soft(lambda q:cv2.ellipse(q,(int(x),y),(int(rx),int(rx*.20)),0,0,360,255,-1,cv2.LINE_AA),3);return m,e
def dim(sc,a,k=(.42,.36,.58)):d=sc*np.array(k,np.float32)+AMB*.12;r=rim(a,8)*a;return d*(1-r*.85)+RIML*r*.85
def war(sx,px,rx,lk,extra=None,**kw):
    b,o=body(sx,lk,**kw);bg=stage();bg=shadow(bg,sx,1764,250,24);sc=over(bg,b)
    if extra is not None:sc=extra(sc)
    a=b[...,3:];dk=dim(sc,a);m,e=pool(px,rx);im=dk*(1-m)+(sc*1.04+SPOT*.10)*m;return im+(SPOT-im)*e*(1-a)*.45,o
def slide(im,x0,x1,b,n=3):                            # she glides: flat ghosts behind her, two lines at the hem
    d=1 if x1>x0 else -1
    def f(c):
        for y,l in((1500,190),(1610,260),(1715,210)):
            xx=x1-d*330;c.set_source_rgb(*RIML.tolist());c.set_line_width(9);c.move_to(xx,y);c.line_to(xx-d*l,y);c.stroke()
    return draw(im,f)
S=[];Fr=[]
def add(im,t,what):Fr.append((np.clip(im,0,1),t,what));print(t,what,flush=True)
if __name__=='__main__':
    R_=((1.25,-.1),(1.25,-.1));L_=((-1.25,-.1),(-1.25,-.1));U=((.1,-1.25),(.1,-1.25))
    im,o=war(330,800,190,R_);print(o.get('head'));add(flyat(im,800,1050,210,'bored',air=1),'5,3 s','Šviesa paliko Sofíą. Ji žiūri tik akimis')
    im,o=war(715,240,185,L_);im=slide(im,330,715,None);add(flyat(im,240,980,210,'judges',v='front',air=1,look=(.9,0)),'6,3 s','Sofía nučiuožia į vietą. Musė jau kitur')
    # eyes only
    q,c,k=surf();s=8.6;sofia(k,270,520+272*s,s,COLD((-19,-17,1)),((-1.25,0),(-1.25,0)),lag=(0,0));a,al=arr(q);im=over(plum(.7),np.dstack([a,al]));im=dim(im,al,(.62,.54,.74));m=soft(lambda q_:cv2.rectangle(q_,(0,560),(1080,1330),255,-1),0);im=im*m+(1-m)*np.array(H('#120812'),np.float32);im[:,-14:]=im[:,-15:-14];add(im,'6,8 s','Kirtis: tik akys, juda paskui šviesą')
    b=plum(1.,((620,(.36,.12,.30)),(470,(.52,.15,.35)),(300,(.97,.86,.60))),(270,480));add(flyat(b,540,980,760,'judges',air=1),'7,4 s','Kirtis: musė laukia, kol prožektorius pasivys')
    # freeze
    def rays(c):
        c.set_source_rgb(1,.97,.88);c.paint();c.translate(650,1010);r=random.Random(4)
        for i in range(44):g=i*2*math.pi/44+r.uniform(-.04,.04);w=r.uniform(.018,.05);i0=r.uniform(400,560);c.move_to(i0*math.cos(g),i0*math.sin(g));c.line_to(1700*math.cos(g-w),1700*math.sin(g-w));c.line_to(1700*math.cos(g+w),1700*math.sin(g+w));c.close_path();c.set_source_rgb(*H('#35142F'));c.fill()
    im=draw(np.zeros((1920,1080,3),np.float32),rays);d,k=don('hit');s=.66;a=math.radians(12);R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])*s;o_=np.array([300,2060])-R@np.array([720,2576]);T=R@np.array([745,800])+o_
    im=over(im,cv2.warpAffine(d,np.float32(np.c_[R,o_]),(1080,1920),flags=cv2.INTER_AREA));im=over(im,lay(pam('base')[0],.56,725,2576,810,2060))
    im=draw(im,lambda c:(c.save(),c.translate(820,860),c.rotate(.35),c.scale(.62,.62),PR.fan(c,0,0,225,318,-350,(-240,-110,60,190)),c.restore(),[(c.save(),c.translate(620+i*66,1080-abs(i-2)*40),c.rotate(i*1.3),PR.poly(c,[(-26,-14),(24,-10),(5,24)]),PR.fs(c,'#8D86A6',7),c.restore()) for i in range(5)]))
    im=draw(im,lambda c:(PR.poly(c,[(T[0]+30+(170 if j%2==0 else 78)*math.cos(j*math.pi/8),T[1]-10+(170 if j%2==0 else 78)*math.sin(j*math.pi/8)) for j in range(16)]),PR.fs(c,'#FFD25A',12)))
    add(flyat(im,170,560,190,'bored',v='side',air=1),'12,1 s','Smūgis sustingsta 0,2 s. Musė jau pasitraukė')
    # the duet in three bands
    im=np.zeros((1920,1080,3),np.float32);cols=(('#8E2450',),('#C98A2B',),('#3B2A78',))
    l=sof1(205);b1=np.ones_like(im)*np.array(H('#8E2450'),np.float32);b1=over(b1,lay(l,1.10,398,880,540,300));im[0:640]=b1[0:640]
    b2=np.ones_like(im)*np.array(H('#D99A36'),np.float32);b2=draw(b2,lambda c:[(c.new_path(),c.arc(540,960,r,0,7),c.set_source_rgb(*H(h)),c.fill()) for r,h in((430,'#E3AC4E'),(300,'#EFC26B'))]);b2=put_fly(b2,540,985,560,**dict(STATES['high'],view='front'));im[640:1280]=b2[640:1280]
    kit3_LA=.87;b3=np.ones_like(im)*np.array(H('#3B2A78'),np.float32);r_=robot();b3=over(b3,lay(r_,1.05,560,800,430,1560));im[1280:]=b3[1280:]
    im=rain(im,17,8,z=(1.5,2.1),avoid=((540,340,330),(540,985,300),(400,1530,250)));im=draw(im,lambda c:[(c.rectangle(0,y-9,1080,18),c.set_source_rgb(*PR.INKB),c.fill()) for y in(640,1280)]);add(im,'14,5 s','Duetas trimis juostomis, lyja susmulkinta sąskaita')
    # through the fly's eyes
    src=over(plum(),sof1(205));src=src[330:1230,0:1000];im=np.ones((1920,1080,3),np.float32)*np.array(H('#1B0B14'),np.float32);R0=190;dx=R0*math.sqrt(3);r=random.Random(2)
    for j in range(-1,9):
        for i in range(-1,5):
            cx=i*dx+(dx/2 if j%2 else 0);cy=j*R0*1.5-20;hexa=np.array([[cx+(R0-9)*math.sin(t*math.pi/3),cy+(R0-9)*math.cos(t*math.pi/3)] for t in range(6)]);m=soft(lambda q_:cv2.fillPoly(q_,[np.int32(hexa*8)],255,cv2.LINE_AA,3),0)
            d=math.hypot(cx-540,cy-960)/900;z=(2*R0+20)/900*(1.12-.20*d);t=cv2.warpAffine(src,np.float32([[z,0,cx-410*z],[0,z,cy-470*z]]),(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
            t=t*(1.05-.38*d)*np.array([1.05,.93-.10*d,.80-.18*d],np.float32);im=im*(1-m)+t*m
    add(im,'17,6 s','Musės akimis: visur ta pati abejinga Sofía')
    im,o=war(540,540,250,U);hd=o['head'];print('HEAD',hd);hx,hy=hd[0]*2,hd[1]*2
    b,_=body(540,U);sc=over(shadow(stage(),540,1764,250,24),b);dk=dim(sc,b[...,3:]);P=(hx+40,hy-62*1.72*2-20);D=disc(P,150,4);B=beam(P,150,(900,-90));im=dk*(1-D)+(sc*1.02+SPOT*.14)*D;im=im+(SPOT-im)*B*(1-D)*.4
    im=slide(im,100,540,None);add(flyat(im,P[0],P[1]+10,200,'encore',air=1),'18,7 s','Karas II: ji pagaliau šviesos vidury. Musė atsistoja jai ant galvos')
    # darkness
    def dark(lk,lids=(.30,.30)):
        P=dict(COLD(),lids=lids);a,al=sof(P,lk,0,(3,-4));im=over(plum(),np.dstack([a,al]));w=(im.min(2)>.80)&(im.max(2)-im.min(2)<.12);yy,xx=np.mgrid[0:1920,0:1080];w&=(yy>770)&(yy<1010)&(xx<760)
        eye=np.zeros((1920,1080),np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(w.astype(np.uint8))
        for j in range(1,n):
            if st[j,4]>600:eye|=((lb==j)*255).astype(np.uint8)
        eye=cv2.morphologyEx(eye,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)));m=(cv2.GaussianBlur(cv2.dilate(eye,np.ones((9,9))),(0,0),1).astype(np.float32)/255)[...,None];base=im*.035+np.array(H('#0B050D'),np.float32);return base*(1-m)+im*np.array([.86,.80,1.],np.float32)*m,im
    im,_=dark(((0,0),(0,0)));add(im,'21,8 s','Visiška tamsa. Matyti tik jos akys')
    im,l=dark(((1.2,-.75),(1.2,-.75)));P=(850,430);D=disc(P,135,4);B=beam(P,135,(960,-90));im=im*(1-D)+(im*.5+SPOT*.50)*D;im=im+(SPOT-im)*B*(1-D)*.45;add(flyat(im,P[0],P[1],200,'bored',air=1,look=(-.9,.5)),'23,0 s','Musė grįžta ir atsineša šviesą')
    im=L('Bug_still_1_nose.png');D=disc((398,905),365,3);im=im*D+(im*np.array([.20,.16,.30],np.float32))*(1-D);add(im,'24,6 s','Musė ant nosies, šviesos ratas atsiveria → 1 kadras')
    im=np.ones((1920,1080,3),np.float32)*np.array(H('#EFEAF2'),np.float32)
    def sheet(c):
        c.save();c.translate(540,420);c.scale(2.3,2.3);invoice(c);c.rectangle(-100,-130,200,260);PR_=c.set_source_rgb(*PR.INKB);c.set_line_width(5);c.stroke();c.restore();txt(c,'SMULKINTUVAS',540,850,44,INK)
        c.set_source_rgb(*PR.INKB);c.rectangle(170,880,740,34);c.fill()
        for i in range(9):c.save();c.translate(186+i*88.5,1120+(i%3)*34);c.rotate((-.14,.05,.12)[i%3]);c.scale(2.1,2.1);shred(c,(3,4,5,21,22,23,30,31,32)[i],110,(6,-5,0)[i%3]);c.restore()
        txt(c,'ekrane',540,1470,44,INK)
        for i in range(12):c.save();c.translate(150+i*71,1600+(i%4)*62);c.rotate(i*1.7);c.scale(1.5,1.5);shred(c,(3,4,5,19,20,21,22,23,28,30,31,32)[i],90,7);c.restore()
    add(draw(im,sheet),'Konfeti','Ta pati neapmokėta $80 sąskaita iš „Daddy’s Home“')
    n=6;w,h=360,640;W_=60+n*(w+18);Ht=120+2*(h+110);sh=np.full((Ht,W_,3),.957,np.float32)
    for i,(im,_,_) in enumerate(Fr):x=34+(i%n)*(w+18);y=100+(i//n)*(h+110);sh[y:y+h,x:x+w]=cv2.resize(im.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W_,Ht);c=cairo.Context(q);c.set_source_rgb(*INK);t=lambda a,x,y,z,b:(c.select_font_face('Inter',0,b),c.set_font_size(z),c.move_to(x,y),c.show_text(a));t('BUG IN MY SOBRIETY: lenta v4, tik nauji kadrai',34,64,42,1)
    for i,(_,a0,wh) in enumerate(Fr):
        x=34+(i%n)*(w+18);y=100+(i//n)*(h+110)+h;t(f'{i+1}. {a0}',x,y+28,21,1);o=['']
        c.select_font_face('Inter',0,0);c.set_font_size(20)
        for v in wh.split():
            if c.text_extents(o[-1]+' '+v).x_advance>w:o.append(v)
            else:o[-1]=(o[-1]+' '+v).strip()
        for j,l_ in enumerate(o):t(l_,x,y+53+j*24,20,0)
    q.flush();a=np.ndarray((Ht,W_,4),np.uint8,q.get_data()).astype(np.float32)/255;sh=sh*(1-a[...,3:])+a[...,2::-1];Image.fromarray((np.clip(sh,0,1)*255).astype(np.uint8)).save(O+'Bug_lenta_v4.png')
    import pickle;pickle.dump(Fr,open(O+'board4.pkl','wb'))
