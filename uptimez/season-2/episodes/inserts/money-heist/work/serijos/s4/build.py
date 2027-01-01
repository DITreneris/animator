"""Going Down (4 serija): juodraštiniai kadrai tuščiame name.   . /tmp/cv/env.sh; python3 build.py [nr ...]"""
import sys,os; OWN="/home/claude/ag/heist/serijos/s4/"; ARGS=sys.argv[1:]; sys.path.insert(0,"/home/claude/ag/heist/namas/H"); sys.argv=["x"]
from going_up import *
RE=lambda n: cell("reakcijos",n)
SL=lambda j: b_(j)-16                                             # viršus palangės, ant kurios jis stoja
def place(im,p,h,x,y,rot=0,flip=False,ax=.5):
    """visa figūra p, aukščio h; jos apačios vidurys ant x,y"""
    x0,y0,x1,y1=box(p); return stick(im,p,h/(y1-y0),x0+(x1-x0)*ax,y1,x,y,rot,flip)
@once
def don_mug():
    """Donas geria IŠ JOS geltono puodelio: baltas puodelis nudažytas jos spalva"""
    p=don().copy(); h,w=p.shape[:2]; a=p[...,:3]; m=((a.min(2)>150)&(np.ptp(a,2)<40)&(p[...,3]>.9)).astype(np.uint8); n,l,s,c=cv2.connectedComponentsWithStats(m,connectivity=4)
    K=[t for t in range(1,n) if 100<c[t][0]<190 and 125<c[t][1]<205 and s[t,1]>128 and s[t,1]+s[t,3]<212 and s[t,4]>8]; z=cv2.GaussianBlur(cv2.dilate(np.isin(l,K).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.5)[...,None]; p[...,:3]=a*(1-z)+a*np.float32(MUG)/250*z; return p
@once
def poz(n):
    """nauja poza be žalio krašto"""
    p=rgba(H_+"poz/%s.png"%n).copy(); p[...,1]=np.minimum(p[...,1],np.maximum(p[...,2],p[...,0]*.9)*np.where(p[...,2]>p[...,0],.86,1)+2); return p
def cup(im,x,y):
    """Pam pilnas puodelis ant stalo krašto (kaip 3 serijos 09B)"""
    return paint(im,lambda c:(c.arc(x+15,y-13,8,0,7),c.set_source_rgb(*INK),c.set_line_width(10),c.stroke(),c.arc(x+15,y-13,8,0,7),c.set_source_rgb(.87,.67,.26),c.set_line_width(4),c.stroke(),c.rectangle(x-13,y-28,26,28),fill(c,(.87,.67,.26),4),c.rectangle(x-11,y-27,22,5),fill(c,(.29,.16,.10),0)))
# ---- namas
def sky(im,x0,y0,x1,y1,sx): im[y0*Z:y1*Z,x0*Z:x1*Z]=im[y0*Z:y1*Z,sx*Z:(sx+x1-x0)*Z]
def shut(im):
    """Cain užsidarė langą: varčios ir užuolaidos lauke nebėra, liko rėmas sienoje"""
    sky(im,144,422,203,588,84); return paint(im,lambda c:(c.rectangle(198,RY[1]+14,14,157),fill(c,SASH[1],4)))
def broken(im,rot=38):
    """Vale palangė nulūžo ir kabo"""
    y=b_(2)-16; im[(y-3)*Z:(y+17)*Z,160*Z:204*Z]=im[(y+22)*Z:(y+42)*Z,160*Z:204*Z]
    return paint(im,lambda c:(c.save(),c.translate(208,y+4),c.rotate(-np.radians(rot)),c.rectangle(-48,-2,48,11),fill(c,(.50,.58,.72),4),c.restore()))
def tv_pic(f,h=372,x=352,y=404,flip=False):
    """detektyvo televizorius: ta pati gatvė per Ruby kamerą, Filipe už jos"""
    t=np.zeros((420,540,3),np.float32); t[:]=np.float32((150,118,96)); t=over(t,cv(lambda c:(c.rectangle(-9,-9,180,450),fill(c,(.10,.17,.36),0),c.rectangle(440,40,150,250),fill(c,(.13,.17,.30),9),c.rectangle(250,y-6,220,26),fill(c,(.50,.58,.72),8)),540,420,1))
    if f is not None: x0,y0,x1,y1=box(f); k=h/(y1-y0); w=cv2.warpAffine(f,np.float32([[k,0,x-k*(x0+x1)/2],[0,k,y-k*y1]]),(540,420),flags=cv2.INTER_AREA); t=t*(1-w[...,3:])+w[...,:3]
    k=.36; w=cv2.warpAffine(ruby(5),np.float32([[k,0,100-463*k],[0,k,236-391*k]]),(540,420),flags=cv2.INTER_AREA); t=t*(1-w[...,3:])+w[...,:3]
    return over(t,cv(lambda c:(c.rectangle(14,14,160,66),fill(c,(.88,.12,.14),0),c.select_font_face("Lilita One"),c.set_font_size(54),c.move_to(30,66),c.set_source_rgb(1,1,1),c.show_text("LIVE")),540,420,1))
def ppl(nm,im,tv=None):
    """žmogus savo lange, apkirptas stiklo"""
    o=im.copy(); k,_,v=nm.partition(":")
    if k=="pam": i,j=0,0; im=stick(im,poz("pam_"+v),.58,{"12":112,"15":52,"14":60}[v],244,CX[0]+78,b_(0)-38); im=front(im,0,0,rm(0,0,DESK)); im=cup(im,CX[0]+136,b_(0)-52) if v!="14" else im
    if k=="don": i,j=1,0; im=stick(im,don_mug(),.55,151,290,CX[1]+112,b_(0)+6)
    if k=="robot": return who("robot",im,2,0,0)
    if k=="cain":
        i,j=0,1; im=stick(im,poz("cain_12"),1.02,62,0,CX[0]+86,RY[1]+14) if v=="o" else stick(im,poz("cain_05"),*CAINP)
    if k=="boy": i,j=1,1; im=stick(im,boy(),.235,530,720,CX[1]+74,b_(1)+2)
    if k=="suzan": i,j=2,1; im=stick(im,poz("suzan_03"),.84,86,0,CX[2]+84,RY[1]+18)
    if k=="vale": return who("vale",im,1,2)
    if k=="must":
        i,j=1,3; n=int(v); x,y=ch(748,492); im=stick(im,rgba(H_+"poz/tyrejas_%02d.png"%n),.80,*((58,142) if n==1 else (70,142)),x,y); im=front(im,1,3,[ch(*p) for p in ((594,452),(700,452),(728,470),(737,500),(737,612),(600,612))])
    if k=="tv": i,j=2,3; im=screen(im,tv)
    if k=="otto": i,j=0,4; im=stick(im,rgba(PK+"otto_graztas.png"),.19,500,990,CX[0]+62,b_(4)+2)
    if k=="pat":
        i,j=1,4; im=pat_room(im,False)
    o[win(im,i,j)]=im[win(im,i,j)]; return o
def pat_room(im,two):
    x0,y0,s=110,1130,1270; im=room(im,IN+"otto_kabinetas_su_pacientu.jpg",1,4,x0,y0,s); k=WW/s; X=lambda x,y:(CX[1]+(x-x0)*k,RY[4]+(y-y0)*k)
    hx,hy=X(330,1500)
    if two: im=stick(im,otto_head(),.235,500,330,hx+16,hy+4,62)
    else: im=paint(im,lambda c:(c.arc(hx+3,hy,13,0,7),fill(c,(.86,.68,.55),4),c.arc(hx-2,hy-5,13,2.4,5.6),c.set_source_rgb(.45,.28,.16),c.set_line_width(7),c.stroke()))
    im_=room(np.zeros_like(im),IN+"otto_kabinetas_su_pacientu.jpg",1,4,x0,y0,s); m=np.zeros(im.shape[:2],np.uint8); P=[(366,1560),(440,1505),(530,1490),(640,1510),(760,1570),(890,1580),(1040,1550),(1180,1630),(1262,1740),(1262,1850),(1100,1885),(700,1880),(560,1770),(366,1660)]
    cv2.fillPoly(m,[np.int32([[v*Z for v in X(*p)] for p in P])],1,cv2.LINE_AA); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; im=im*(1-a)+im_*a
    def shoes(c):
        for n,(dx,dy,col) in enumerate(((0,0,(.45,.28,.20)),(17,2,(.45,.28,.20)))+(((-4,-31,(.93,.95,.97)),(13,-29,(.93,.95,.97))) if two else ())):
            x,y=X(1292,1735); c.save(); c.translate(x+dx-9,y+dy); c.scale(1,1.7); c.arc(0,0,8,0,7); c.restore(); fill(c,col,4)
    return paint(im,shoes)
def scene(lit,people=(),tv=None,top="open",sill="ok",cain_out=False,mid=None,car="ok",say=None,street=None,crew=True):
    """lit: uždegti langai; mid(im): kas kabo ar stovi prie namo; street(im): kas gatvėje už Ruby"""
    im=PL.copy()
    if top=="shut": im=shut(im)
    if sill=="broken": im=broken(im)
    for p in people: im=ppl(p,im,tv)
    for i in range(3):
        for j in range(5):
            if (i,j) not in lit and not(i==2 and j==4): s=win(im,i,j,1); g=im[s].mean(2,keepdims=True); im[s]=np.float32((58,34,24))*.80+(g*.6+im[s]*.4)*.10
    if cain_out:
        h=stick(im,poz("cain_05"),*CAINP); m=np.zeros(im.shape[:2]+(1,),np.float32); m[(RY[1]+56)*Z:(b_(1)+10)*Z,:206*Z]=1; im=im*(1-m)+h*m
    im=cabin(im,RY[0]) if top!="x" else im
    im=paint(im,lambda c:[(c.arc(LM,RY[j]+WH/2,9,0,7),fill(c,(1,.83,.25) if j==0 else (.20,.24,.36),4)) for j in range(5)])
    X0,Y0=118+(958-DENT[0])*.40,1500; im=paint(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    if mid and car=="ok": im=mid(im)
    im=stick(im,don_car("back"),.40,958,1010,X0,Y0); im=stick(im,don_car("front") if car=="ok" else dent_car(),.40,958,1010,X0,Y0)
    if mid and car!="ok": im=mid(im)
    if street: im=street(im)
    if crew:
        im=stick(im,ruby(5),.37,463,1780,842,1925); cm=camman().copy(); sc=im[1250*Z:1513*Z,660*Z:1019*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA); im=stick(im,cm,.50,0,1016,-4,2000)
    if say: im=paint(im,say)
    return im.clip(0,255)
def bub(lines,x,y,w,h,tip,base,size=43):
    """burbulas; uodega nuo dviejų taškų base iki tip"""
    def f(c):
        r=22; c.new_path(); [c.arc(*a) for a in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path(); fill(c,(1,.99,.95),6)
        (ax,ay),(bx,by)=base; c.move_to(ax,ay); c.line_to(*tip); c.line_to(bx,by); c.set_source_rgb(1,.99,.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        nx,ny=np.sign(x+w/2-ax)*6*(abs(ay-by)>abs(ax-bx)),np.sign(y+h/2-ay)*6*(abs(ax-bx)>=abs(ay-by)); c.move_to(ax,ay); c.line_to(bx,by); c.line_to(bx+nx,by+ny); c.line_to(ax+nx,ay+ny); c.close_path(); c.set_source_rgb(1,.99,.95); c.set_line_width(4); c.fill_preserve(); c.stroke()
        c.select_font_face("Lilita One"); c.set_font_size(size); c.set_source_rgb(*INK); n=len(lines)
        for q,t in enumerate(lines): e=c.text_extents(t); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2+size*.34+(q-(n-1)/2)*size*1.08); c.show_text(t)
    return f
def motion(im,L): return paint(im,lambda c:[(c.move_to(x,y),c.line_to(x,y-d),c.set_source_rgb(.93,.94,.97),c.set_line_width(5),c.stroke()) for x,y,d in L])
@once
def bagl():
    """krepšys su šviesiu kraštu: tamsiai žalias nakties danguje kitaip dingsta"""
    p=cv2.copyMakeBorder(bag(),30,30,30,30,cv2.BORDER_CONSTANT); a=cv2.GaussianBlur(cv2.dilate(p[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45))),(0,0),3); r=np.dstack([np.repeat((a*1)[...,None],3,2)*np.float32((196,214,190)),a]); return (p+r*(1-p[...,3:])).astype(np.float32)
CAINP=(1.15,4,58,160,492)                                          # jo ištiesta plaštaka ties 160,492
def bag_hang(im): return stick(im,bagl(),.105,630,740,166,SL(1)+1)    # krepšys nutūpė ant Cain palangės
def stub(im): return through(im,paint(im,lambda c:rope(c,[(CX[0]+30,b_(0)-44),(CX[0]-14,b_(0)-26),(190,b_(0)-20),(174,b_(0)-12),(172,b_(0)+14)],8)),0,0)
def burst(im,x,y,r0,r1,n=9): return paint(im,lambda c:[(c.move_to(x+r0*np.cos(t),y+r0*np.sin(t)),c.line_to(x+r1*np.cos(t),y+r1*np.sin(t)),c.set_source_rgb(.99,.96,.86),c.set_line_width(8),c.stroke()) for t in np.linspace(-3.05,-.1,n)])
P0_={(0,0),(1,2)}                                                # 3 serijos pabaiga: šviečia tik Pam ir Vale
L4=P0_|{(0,1)}; L4b=L4|{(1,1)}; L3=L4b|{(0,2)}; L2=L3|{(0,3),(1,3),(2,3)}; L1=L2|{(0,4)}; BANG=L1|{(1,4),(2,2),(2,0),(1,0)}; ALL=BANG|{(2,1)}
mid_=lambda p:(lambda b:((b[0]+b[2])/2,(b[1]+b[3])/2))(box(p))
def hang(im): return stub(bag_hang(im))
def s1():
    def m(im): f=cell("krenta",2).copy(); f[:118]=0; return stick(hang(im),f,.38,*mid_(f),112,478,0)
    return scene(P0_,["pam:12","vale"],mid=m)
def s2():
    def m(im): f=cell("krenta",4); return stick(hang(im),f,.44,*mid_(f),102,562,-4)
    return scene(L4,["pam:15","cain:","vale"],cain_out=True,mid=m,say=bub(["Vote Cain!"],418,458,344,92,(312,506),((421,480),(421,516)),52))
def s3(): return scene(L3,["pam:15","cain:","boy","vale"],cain_out=True,mid=lambda im: place(hang(im),RE(10),112,186,SL(2)+1))
def s4():
    def m(im): f=cell("krenta",5); return stick(motion(hang(im),[(70,800,70),(112,786,90),(150,806,60)]),f,.46,*mid_(f),96,880,-6)
    return scene(L3,["pam:15","cain:","boy","vale"],cain_out=True,mid=m,sill="broken",say=bub(["Obviously."],604,672,310,92,(562,712),((607,696),(607,732)),52))
def s5(): return scene(L2,["pam:15","cain:","boy","vale","must:3","tv"],tv=tv_pic(RE(15)),cain_out=True,mid=lambda im: place(hang(im),RE(15),160,186,SL(3)+1),sill="broken")
def s6(): return scene(L1,["pam:15","cain:","boy","vale","must:4","tv","otto"],tv=tv_pic(None),cain_out=True,mid=lambda im: place(hang(im),RE(5),158,166,SL(4)+1),sill="broken",say=bub(["Open","wide!"],424,1102,150,132,(348,1128),((427,1126),(427,1162)),52))
def sit(im,n=16,k=.72): return stick(im,whole_man(n),k,308,338,118,1500+(DENT[1]-1010)*.40)
def extra7():
    """smūgis: visas namas nušvinta"""
    def m(im): return stick(burst(hang(im),118,1380,120,170),whole_man(7),.44,290,318,118,1500+(DENT[1]-1010)*.40)
    return scene(BANG,["pam:15","don","cain:","boy","vale","must:4","tv","otto","pat","robot"],tv=tv_pic(None),cain_out=True,mid=m,sill="broken",car="dent")
FULL=["pam:14","don","cain:o","boy","suzan","vale","tv","otto","pat","robot"]
def s7():
    def m(im): return sit(stick(motion(stub(im),[(58,640,110),(104,620,140),(150,636,100)]),bagl(),.14,630,550,104,690,10),16)
    return scene(ALL,FULL+["must:4"],tv=tv_pic(None),top="shut",mid=m,sill="broken",car="dent")
def s8():
    """vienintelis stambus: priekinis dangtis; krepšys jau ore virš jo"""
    im=scene(ALL,["otto","pat"],tv=tv_pic(None),top="shut",sill="broken",car="dent",crew=False); k=1080/513; Y0=740; c=im[Y0*Z:(Y0+912)*Z,0:513*Z]; c=cv2.resize(c,(OW,OH),interpolation=cv2.INTER_CUBIC); X,Y=118*k,(1500+(DENT[1]-1010)*.40-Y0)*k
    c=stick(c,whole_man(15),.72*k,308,338,X,Y); c=motion(c,[(150,520,190),(244,490,230),(338,520,180)]); c=stick(c,bagl(),.155*k,630,550,X,520,-8)
    return paint(c,bub(["Perfetto."],470,1020,400,140,(340,1200),((473,1070),(473,1116)),80)).clip(0,255)
def lap(im,n): return stick(sit(im,n),bagl(),.155,630,830,106,1412,-3)
def s9(): return scene(ALL,FULL+["must:4"],tv=tv_pic(None),top="shut",mid=lambda im: lap(im,16),sill="broken",car="dent",say=bub(["Nothing ever","happens here."],588,1112,346,140,(850,1302),((770,1249),(820,1249)),50))
def s10():
    def m(im):
        im=paint(im,lambda c:(c.rectangle(600,1122,76,160),fill(c,(.80,.90,.92),5),c.move_to(600,1122),c.line_to(582,1134),c.line_to(582,1292),c.line_to(600,1282),c.close_path(),fill(c,(.95,.72,.35),5)))
        return lap(place(im,rgba(H_+"poz/tyrejas_13.png"),150,640,1290),15)
    return scene(ALL,FULL,tv=tv_pic(None),top="shut",mid=m,sill="broken",car="dent")
SH=[("01",s1,"0-1.2 kirpt"),("02",s2,"1.2-4.0 ranka"),("03",s3,"4.5-6.6 laukia"),("04",s4,"6.6-7.8 Vale"),("05",s5,"7.8-10.8 TV"),("06",s6,"11.3-13.0 Otto"),("07",s7,"15.3-16.6 krepsys"),("08",s8,"16.6-18.8 dangtis"),("09",s9,"18.8-21.2 Ruby"),("10",s10,"21.2-22.4 -> 5 serija"),("x_smugis",extra7,"")]
def sheet():
    T=[]
    for n,f,t in SH[:10]: a=cv2.copyMakeBorder(cv2.resize(cv2.imread(OWN+"st/%s.png"%n),(432,768),interpolation=cv2.INTER_AREA),46,10,8,8,cv2.BORDER_CONSTANT,value=(28,24,30)); cv2.putText(a,n+"  "+t,(12,32),0,.72,(235,235,235),2,cv2.LINE_AA); T.append(a)
    cv2.imwrite(OWN+"kadrai.png",np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
if __name__=="__main__":
    os.makedirs(OWN+"st",exist_ok=True)
    for n,f,t in SH:
        if not ARGS or n in ARGS: cv2.imwrite(OWN+"st/%s.png"%n,cv2.resize(f().astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA))
    sheet()
