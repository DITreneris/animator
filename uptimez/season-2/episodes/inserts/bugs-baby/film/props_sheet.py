import paths
src=open(BB+'board3.py').read(); exec(src.split("\nP=[(globals()")[0])
os.chdir(BB); CT=modat('s2c',R+'uptimez/season-2/split/s2_contract.py')
IV=(.985,.965,.91); RED=(.80,.12,.16); GOLD=(.96,.76,.26); INK=kit.INK
def stroke(c,w=10): c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(1); c.stroke()
def T(c,s,x,y,z,col): SC.text(c,s,x,y,z,col)
# ---- A: the long receipt (E04's contract ribbon, the series bill's red sum at its end)
def endtab(c,x,y,rot=0,k=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); w,h=430,210; c.move_to(-w/2,-h/2); c.line_to(w/2,-h/2); c.line_to(w/2,h/2)
    for i in range(12): c.line_to(w/2-w*(i+.5)/12,h/2-18); c.line_to(w/2-w*(i+1)/12,h/2)
    c.close_path(); c.set_source_rgb(*IV); c.fill_preserve(); stroke(c); T(c,'$1,000,000',0,-5,76,RED); c.restore()
def A(c):
    P=[CT.Piece([(150,-430),(-250,-330),(120,-230),(270,-120),(-200,-40),(-290,60),(120,110),(280,200),(0,290)],150,'front',seed=3)]; CT.draw(c,P,layer='front'); endtab(c,-30,330,-.05)
# ---- B: a tower of bills in a gold casino strap
def B(c):
    r=random.Random(3); n=15
    for i in range(n):
        y=250-i*34; dx=r.uniform(-22,22); a=r.uniform(-.022,.022); c.save(); c.translate(dx,y); c.rotate(a); c.rectangle(-330,-24,660,48); c.set_source_rgb(*(IV if i%2 else (.93,.90,.82))); c.fill_preserve(); stroke(c,7)
        if i%4==1: c.move_to(310,-10); c.line_to(385,16); c.line_to(300,30); c.close_path(); c.set_source_rgb(*IV); c.fill_preserve(); stroke(c,7)
        c.restore()
    c.rectangle(-352,-115,704,170); c.set_source_rgb(*GOLD); c.fill_preserve(); stroke(c,11); T(c,'$1,000,000',0,-30,122,RED)
# ---- C: the restaurant's bill folder, as big as the car
def C(c):
    c.save(); c.translate(40,205); c.rotate(-.03); w,h=520,250; c.move_to(-w/2,-h/2); c.line_to(w/2,-h/2); c.line_to(w/2,h/2)
    for i in range(12): c.line_to(w/2-w*(i+.5)/12,h/2-20); c.line_to(w/2-w*(i+1)/12,h/2)
    c.close_path(); c.set_source_rgb(*IV); c.fill_preserve(); stroke(c); T(c,'$1,000,000',0,40,92,RED); c.restore()
    SC.rr(c,-370,-290,740,440,34); c.set_source_rgb(.42,.08,.16); c.fill_preserve(); stroke(c,13); SC.rr(c,-338,-258,676,376,22); c.set_source_rgb(*GOLD); c.set_line_width(7); c.stroke()
    for sx in(-1,1):
        for sy in(-1,1): X,Y=sx*370,-70+sy*220; c.move_to(X,Y-sy*78); c.line_to(X,Y); c.line_to(X-sx*78,Y); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); stroke(c,8)
    T(c,'CASINO',0,-125,92,GOLD); T(c,'WE TAKE',0,-20,62,(.95,.55,.72))
def mic2(c,s=1):
    mic(c,0,0,s,0); c.save(); c.scale(s,s); c.set_source_rgb(*INK); c.set_line_width(2.5)
    for q in(-18,-6,6,18): c.move_to(-28,q); c.line_to(28,q); c.stroke(); c.move_to(q,-28); c.line_to(q,28); c.stroke()
    c.rectangle(-20,30,40,12); c.set_source_rgb(.62,.62,.66); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
def shot(c,prop,py,k,rot,front=None):
    bg(c,1.7,762,760); road(c); shade(c,470,1712,640,.6); D=11; CAR.WHEEL_DY[0]=D   # the body sinks on its springs, the wheels stay round
    CAR.back(c,470,1690+D*2.5,2.5)
    c.save(); c.rectangle(0,0,W,1530); c.clip(); put(c,faced(RAIN2,49),545,1845,1000); c.restore()
    CAR.front(c,470,1690+D*2.5,2.5); CAR.WHEEL_DY[0]=0
    c.save(); c.translate(545,py); c.rotate(rot); c.scale(k,k); prop(c); c.restore()
    if front: front(c)
def sA(c): shot(c,A,642,1.0,0,lambda c:None)
def sB(c): shot(c,B,712,1.08,.03)
def sC(c): shot(c,C,636,1.08,-.05)
def tile(f,w,h,k,cx=.5,cy=.5,bgc=(.95,.93,.88)):
    S=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(S); c.set_source_rgb(*bgc); c.paint(); c.translate(w*cx,h*cy); c.scale(k,k); f(c); S.flush(); a=np.ndarray((h,w,4),np.uint8,S.get_data()).copy(); return Image.fromarray(a[...,[2,1,0]])
def sil(f,w,h,k):
    S=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(S); c.translate(w/2,h/2); c.scale(k,k); f(c); S.flush(); a=np.ndarray((h,w,4),np.uint8,S.get_data())[...,3].astype(float)/255; g=np.array([242,237,224]); return Image.fromarray((g*(1-a[...,None])+np.array([25,22,30])*a[...,None]).astype(np.uint8))
def frame(f): S,c=new(); f(c); S.flush(); a=np.ndarray((H,W,4),np.uint8,S.get_data()).copy(); return Image.fromarray(a[...,[2,1,0]])
def Kc(c,f):
    old=dict(sys.modules); sys.modules.update({n:m for n,m in UZ.items() if 'uptimez/src' in str(getattr(m,'__file__',''))})
    c.save()
    try: f(kit.Ctx(c,0))
    finally: c.restore(); sys.modules.update(old)
REG=[('Mikrofonas','iš Dono lapo F',lambda c:(c.translate(0,-75),mic2(c,1.25)),1),('Akiniai','Hoodyz bling.py',lambda c:BL.shades_local(c,1.2),1),('Grandinė','Hoodyz bling.py',lambda c:(c.translate(0,-108),BL.chain_local(c)),1.7),
('$100','Hoodyz props.py',lambda c:PR.bill(c,0,0,1.15,-.1),1),('Automobilis','Hoodyz car3.py',lambda c:CAR.car3(c,0,65,.44,with_driver=False),1),('Lošimo automatas','Hoodyz scene.py',None,1),
('Bugas','musė iš Sofíos klipo',lambda c:flyb(c,0,0,210,lid=.2),1),('FINAL (3)','kanonas, Kevin',lambda c:Kc(c,lambda k:kit.file_sheet(k,0,0,150,90,'FINAL (3)',5)),1.3),('Kepurėlė','Ruby TV 4',lambda c:(c.translate(0,85),DOOR.hat(c,115,150)),1),
('Kompiuteris','kanonas, pt_room',lambda c:Kc(c,lambda k:pt_room.laptop_back(k,0,60,210)),1),('Skaičiuotuvas','Pam lapas E',None,1),('Čekis','nauja: 0:23, serijos $99 stilius',lambda c:(c.scale(.72,.72),endtab(c,0,0)),1)]
if __name__=='__main__':
    F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',int(z*.92)); I=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',z)
    Wd=2400; S=Image.new('RGB',(Wd,2960),(28,25,40)); d=ImageDraw.Draw(S); Y=(255,208,60); Wt=(240,240,245)
    d.text((40,28),'BUGS, BABY: rekvizitų lapas v1',font=F(58),fill=Y); d.text((40,104),'1. Didžioji sąskaita, 0:25. Trys variantai, renkasi Tomas.',font=I(32),fill=Wt)
    for i,(n,t,f,s,fr) in enumerate((('A','Ilgas čekis (E04 juosta): suvynioja Doną ir mašiną',A,.54,sA),('B','Sąskaitų krūva su aukso juosta: sunki',B,.58,sB),('C','Restorano sąskaitos aplankas, dydžio kaip mašina',C,.58,sC))):
        x=40+i*785; d.text((x,160),n,font=F(64),fill=Y); d.text((x+62,186),t,font=I(26),fill=Wt)
        S.paste(tile(f,480,560,s),(x,245)); S.paste(sil(f,235,275,.27),(x+495,245)); fi=frame(fr); fi.save(f'panels3/bill_{n}.png'); S.paste(fi.resize((730,1298),Image.LANCZOS),(x,820)); S.paste(fi.resize((152,270),Image.LANCZOS),(x+536,528))
    y0=2150; d.text((40,y0),'2. Kiti filmo rekvizitai (jau turimi, nieko negeneruojam; naujas tik čekis)',font=I(32),fill=Wt)
    sf=frame(p9).crop((150,300,1030,1650)); cal=CALC.crop((int(CALC.width*.5),int(CALC.height*.42),int(CALC.width*.86),int(CALC.height*.80)))
    for i,(n,t,f,k) in enumerate(REG):
        x=40+(i%6)*390; y=y0+60+(i//6)*370; w,h=370,280
        if f: im=tile(f,w,h,k)
        else:
            im=Image.new('RGB',(w,h),(242,237,224)); q=(sf if n[0]=='L' else cal).copy(); q=q.resize((int(q.width*(h-16)/q.height),h-16),Image.LANCZOS); im.paste(q,((w-q.width)//2,8),q if q.mode=='RGBA' else None)
        S.paste(im,(x,y)); d.text((x,y+h+4),n,font=F(30),fill=Y); d.text((x,y+h+40),t,font=I(21),fill=Wt)
    S.save('Bugs_Baby_props_v1.png')
