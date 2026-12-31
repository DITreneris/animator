import paths
src=open(BB+'props_sheet.py').read(); exec(src.split("if __name__=='__main__':")[0])
os.chdir(BB)
# --- E04's own paper: ribbon(), roll(), burst(), bez() taken as they are from e04_strip_v2.py; only the canvas is ours
t=open(BB+'e04/e04_strip_v2.py').read(); a=t.index('INK, CREAM, SHADE'); b=t.index('def puff')
class M:
    @staticmethod
    def surf(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
    @staticmethod
    def over(c,s): c.set_source_surface(s,0,0); c.paint(); return c
E4=dict(M=M,math=math,np=np,cv2=cv2,W=W,H=H); exec(t[a:b],E4); ribbon,roll4,burst,bez=(E4[k] for k in('ribbon','roll','burst','bez'))
def tab(c,x,y,rot=0,k=1.):      # the bill's end: B's big sum on A's paper
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); w,h=730,220; c.move_to(-w/2,-h/2); c.line_to(w/2,-h/2); c.line_to(w/2,h/2)
    for i in range(14): c.line_to(w/2-w*(i+.5)/14,h/2-20); c.line_to(w/2-w*(i+1)/14,h/2)
    c.close_path(); c.set_source_rgb(*E4['CREAM']); c.fill_preserve(); c.set_source_rgb(*E4['INK']); c.set_line_width(10); c.set_line_join(1); c.stroke(); T(c,'$1,000,000',0,-8,118,RED); c.restore()
def wrap(c,cx,cy,rx,ry,h,tilt=0.):   # the front half of one turn
    n=40; P=[(cx+rx*math.cos(math.pi*(1-i/n)),cy+ry*math.sin(math.pi*i/n)+tilt*rx*math.cos(math.pi*(1-i/n))) for i in range(n+1)]; ribbon(c,P,h,h,False); c.set_source_rgb(*E4['INK']); c.set_line_width(6); [(c.move_to(q[0],q[1]),c.line_to(q[0],q[1]-h),c.stroke()) for q in (P[0],P[-1])]
wave=lambda x0,y0,x1,y1,am,q=3.,ph=0.,n=60:[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n+am*math.sin(ph+q*2*math.pi*i/n)) for i in range(n+1)]
def stage(c,D,don,paper,back=None):
    bg(c,1.7,762,760); road(c); shade(c,470,1712,640,.6); CAR.WHEEL_DY[0]=D; CAR.back(c,470,1690+D*2.5,2.5)
    if back: back(c)
    c.save(); c.rectangle(0,0,W,1530); c.clip(); don(c); c.restore(); paper(c,0); CAR.front(c,470,1690+D*2.5,2.5); CAR.WHEEL_DY[0]=0; paper(c,1)
UP=lambda f:lambda c:put(c,faced(RAIN2,f),545,1600,1000)
IN=lambda f,dy=0:lambda c:put(c,faced(CASH,f),560,1640+dy,900)
def k1(c):
    def p(c,z):
        if z: ribbon(c,bez([(1100,560),(960,700),(980,980),(800,880)]),95,105,False); roll4(c,700,860,1.75,.6,deg=-12,shadow=False); lines(c,((410,760,330,720),(390,860,300,860),(440,670,380,600),(420,960,340,1000))); sh(c,330,440,1.7,-.5)
    stage(c,0,UP(63),p)
def k2(c):
    def p(c,z):
        if z: ribbon(c,bez([(1100,520),(900,560),(1000,900),(760,1010)]),95,110,False); tab(c,510,1180,-.05,1.22)
    stage(c,3,UP(119),p)
def torso(c,n,top):
    for i in range(n): wrap(c,555,1480-i*72,232-6*i,34,84,(-1)**i*.07)
def carwrap(c,n=2):
    if n>1: ribbon(c,bez([(-40,1660),(300,1620),(760,1520),(1130,1400)]),105,105,False)
    ribbon(c,bez([(-40,1400),(300,1470),(720,1580),(1130,1680)]),105,105,False)
def k3(c):
    def p(c,z):
        if not z: torso(c,3,0)
        else: ribbon(c,bez([(770,1300),(1010,1230),(1010,960),(820,900)]),90,84,False); ribbon(c,bez([(820,900),(560,800),(230,850),(120,1040)]),84,95,False); tab(c,262,1150,.35,.62)
    stage(c,6,IN(37),p)
def k4(c):
    def p(c,z):
        if not z: torso(c,4,0)
        else: carwrap(c,1); tab(c,500,1375,-.05,.90)
    stage(c,11,IN(49,20),p)
def parcel(c,z):
    if not z:
        torso(c,5,0); wrap(c,560,1255,214,40,92,.04); wrap(c,555,1000,176,-26,84,-.05); wrap(c,552,935,130,-30,74,.05)
    else: carwrap(c); tab(c,500,1375,-.05,.98)
def k5(c): stage(c,16,IN(37,30),parcel)
def k6(c):
    stage(c,16,IN(73,30),parcel); flyb(c,250,820,470,lid=1,mouth=13,rot=-.1,wing_a=-1.0,arm='wide'); c.save(); c.translate(335,905); c.rotate(.35); mic2(c,1.9); c.restore()
K=[(k1,'0:25,4','Ritinys atlekia ir trenkia Donui į veidą. Akiniai nulekia.'),(k2,'0:25,9','Galas atsivynioja: suma per visą kadrą.'),(k3,'0:26,4','Čekis pats sukasi apie Doną.'),(k4,'0:26,9','Apvynioja ir mašiną. Ji sėda ant ratų.'),(k5,'0:27,3','Siuntinys. Kyšo tik akys.'),(k6,'0:27,7','Bugas ištraukia mikrofoną ir dainuoja. Kilpa į 0:00.')]
if __name__=='__main__':
    F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',z); I=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',z); Y=(255,208,60); Wt=(240,240,245)
    w,h=480,853; S=Image.new('RGB',(3*(w+24)+24,2*(h+120)+150),(28,25,40)); d=ImageDraw.Draw(S); d.text((24,20),'Čekis A v2, 0:25–0:28',font=F(46),fill=Y); d.text((24,84),'Popierius ir ritinys: E04 „The First Contract“ kodas. Suma: iš varianto B.',font=I(25),fill=Wt)
    import textwrap
    for i,(f,tt,s) in enumerate(K):
        fr=frame(f); fr.save(f'panels3/r{i+1}.png'); x=24+(i%3)*(w+24); y=136+(i//3)*(h+120); S.paste(fr.resize((w,h),Image.LANCZOS),(x,y)); d.text((x,y+h+6),tt,font=F(30),fill=Y)
        for j,l in enumerate(textwrap.wrap(s,38)): d.text((x,y+h+44+j*28),l,font=I(23),fill=Wt)
    S.save('Bugs_Baby_cekis_v2.png')
