import paths
import sys,os,math,random
R=ANIM; sys.path.insert(0,R+'uptimez/src')
import kit,kevin_v3,rush_v3,robot_mf
UZ=dict(sys.modules); sys.path.remove(R+'uptimez/src')
for n,m in UZ.items():
    if 'uptimez/src' in str(getattr(m,'__file__','')): del sys.modules[n]
sys.path[:0]=[R+'hoodyz/made-me-rich/v5',R+'uptimez/season-2/dj-jay/sofia-bug-in-my-sobriety/film']
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
import scene as SC, props as PR, car3 as CAR, bling as BL
import fly
W,H=1080,1920; LIB=UPZ+'the-blueprint/rough_work/pic_hands/'
def srf(im):
    a=np.array(im.convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255
    b=a[...,[2,1,0,3]].astype(np.uint8).copy(); return cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,im.width,im.height),b
def cell(f,col,row,top=0,inset=6,big=True):
    im=Image.open(LIB+f).convert('RGB'); w=im.width/4; h=(im.height-top)/4
    im=im.crop((int(col*w)+inset,int(top+row*h)+inset,int((col+1)*w)-inset,int(top+(row+1)*h)-inset))
    m=im.copy(); 
    for p in [(1,1),(im.width-2,1),(1,im.height//2),(im.width-2,im.height//2),(1,im.height-3),(im.width-2,im.height-3)]:
        px=m.getpixel(p)
        if min(px)>150 and max(px)-min(px)<45: ImageDraw.floodfill(m,p,(255,0,255),thresh=34)
    a=np.array(m); k=(a==[255,0,255]).all(-1); 
    from scipy import ndimage as N
    keep=N.binary_erosion(~k,iterations=2); lab,nn=N.label(keep)
    if nn>1:
        z=N.sum(keep,lab,range(1,nn+1)); keep=np.isin(lab,[i+1 for i,v in enumerate(z) if (v>max(z)*.5 if big else v>60)])
    al=Image.fromarray((keep*255).astype('uint8'))
    im.putalpha(al); return im
def put(c,im,cx,by,size,rot=0,flip=False,squash=1):
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((int(size),int(size*im.height/im.width*squash)),Image.LANCZOS); s,_b=srf(im)
    c.save(); c.translate(cx,by); c.rotate(rot); c.set_source_surface(s,-im.width/2,-im.height); c.paint(); c.restore()
def new(): S=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return S,cairo.Context(S)
_n=None
def night():
    global _n
    if _n is None:
        S,_=SC.draw('street',bar=False); a=np.ndarray((H,W,4),np.uint8,S.get_data()).copy().astype(np.float32)
        yy,xx=np.mgrid[:H,:W]; glow=np.exp(-(((xx-880)/330)**2+((yy-800)/420)**2))[...,None]
        t=np.array([.62,.36,.33,1],np.float32); m=t+(1.05-t)*glow; m[...,3]=1; _n=np.clip(a*m,0,255).astype(np.uint8); _n[...,3]=255
    return cairo.ImageSurface.create_for_data(_n.copy(),cairo.FORMAT_ARGB32,W,H)
def bg(c,z=1,cx=540,cy=960):
    c.save(); c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy); c.set_source_surface(night(),0,0); c.paint(); c.restore()
COL=[(1,.82,.2),(.95,.25,.35),(.3,.85,.6),(.4,.7,1),(1,1,1)]
def confetti(c,n,seed):
    r=random.Random(seed)
    for i in range(n):
        c.save(); c.translate(r.uniform(0,W),r.uniform(0,1500)); c.rotate(r.uniform(0,3)); c.rectangle(-12,-6,24,12); c.set_source_rgb(*r.choice(COL)); c.fill(); c.restore()
def firework(c,x,y,R0,col):
    for i in range(16):
        a=i*math.pi/8; c.set_source_rgb(*col); c.set_line_width(9); c.set_line_cap(1); c.move_to(x+R0*.35*math.cos(a),y+R0*.35*math.sin(a)); c.line_to(x+R0*math.cos(a),y+R0*math.sin(a)); c.stroke()
def bills(c,n,seed,y0=300,y1=1300):
    r=random.Random(seed)
    for i in range(n): PR.bill(c,r.uniform(40,1040),r.uniform(y0,y1),r.uniform(.8,1.3),r.uniform(-1,1))
def loc(c,x,y,s,f): c.save(); c.translate(x,y); c.scale(s,s); f(c); c.restore()
def rig(c,f):   # the kit rigs live in 540 units
    c.save(); c.scale(2,2); f(kit.Ctx(c,0)); c.restore()
MIC=cell('don_gemini/library_v1/don_library_F_leisure.png',2,2)
RAIN=cell('don_gemini/library_v1/don_library_E_ceo.png',2,3,top=42,big=False)
CASH=cell('don_gemini/library_v1/don_library_E_ceo.png',1,0,top=48)
CALC=cell('pam_gemini/library_v1/pam_library_E_office.png',3,3)
SHADE=.0115
def donbling(c,cx,by,size,dy=0,rot=0):
    s=size/400; hx,hy=cx,by-size+ size*.235
    loc(c,hx-size*.03,hy-size*.0+dy,s*.62,BL.shades_local); 
def carcar(c,x,y,k,who):
    CAR.back(c,x,y,k); who(c); CAR.front(c,x,y,k)
def chain(c,x,y,s): loc(c,x,y-92*s,s,BL.chain_local)
def flyb(c,x,y,w,**kw):
    fly.fly(c,x,y,w,**kw); chain(c,x,y+w*.13,w/260)
def p1(c):
    bg(c,1.7,762,760)
    def who(c):
        put(c,MIC,560,1395,1050,rot=.06); 
        for q in range(3): chain(c,548,1000+q*34,2.0+q*.35)
        loc(c,558,570,2.1,BL.shades_local)
    carcar(c,470,1690,2.5,who)
def p2(c):
    bg(c,1.7,762,760)
    carcar(c,470,1690,2.5,lambda c:(put(c,RAIN,540,1400,1150),loc(c,520,650,2.3,BL.shades_local))); [PR.bill(c,x,y,1.15,r) for x,y,r in((110,420,.4),(300,300,-.3),(560,255,.1),(830,300,.4),(985,470,-.5),(75,1000,.8),(990,1010,-.7),(130,1450,.2),(900,1560,-.2),(420,1650,.3))]
def trio(c,s,by,kev=True):
    def f(k):
        robot_mf.robot(k,100,by,s*.92,'serve',badge=False,talk=.8,side=-1); rush_v3.rush(k,425,by,s,'shock','smug'); kevin_v3.kevin(k,258,by+14,s,'stand')
    rig(c,f)
def p3(c): bg(c,1.7,762,800); trio(c,1.36,770)
def p4(c):
    bg(c,1.7,762,565)
    firework(c,170,250,120,COL[1]); firework(c,930,220,110,COL[2]); SC.text(c,'2027',560,430,300,COL[0],stroke=26)
    def who(c):
        put(c,RAIN,600,1240,640); loc(c,589,822,1.3,BL.shades_local); rig(c,lambda k:(kevin_v3.kevin(k,372,690,.78,'stand'),robot_mf.robot(k,438,690,.78,'serve',badge=False)))
    c.save(); c.translate(470,1540); c.rotate(-.13); c.translate(-470,-1540); carcar(c,500,1500,1.42,who); c.restore(); confetti(c,120,5)
def p5(c):
    bg(c,1.9,795,860); rig(c,lambda k:kit.person(k,'MAX',270,800,1.75,pose='type'))
    (SC.rr(c,300,1010,480,310,26),c.set_source_rgb(.18,.2,.26),c.fill_preserve(),c.set_source_rgb(*kit.INK),c.set_line_width(10),c.stroke(),SC.text(c,'UptimeZ',540,1165,64,(.35,.85,.6)),SC.rr(c,250,1320,580,34,14),c.set_source_rgb(.62,.65,.7),c.fill_preserve(),c.set_source_rgb(*kit.INK),c.set_line_width(8),c.stroke()); confetti(c,26,9)
def p6(c): bg(c,2.0,800,800); trio(c,1.62,850); confetti(c,60,2)
def p7(c):
    bg(c,1.7,762,860); CAR.car3(c,300,1750,3.0,with_driver=False); put(c,CASH,600,1330,1250); flyb(c,300,1150,230,lid=.1,look=(1,-.4))
def p8(c):
    bg(c,1.7,762,860); 
    r=random.Random(4)
    for i in range(20):
        x=130+(i%4)*270+r.uniform(-20,20)+(i//4%2)*40; y=430+(i//4)*215; flyb(c,min(x,980),y,200,lid=1,mouth=11,arm='up',wing_a=-1.0)
def p9(c):
    SC.CASINO_STATE[0]='777'; SC.casino_insert(c)
    M=SC.MACH; cx=(M['x0']+M['x1'])/2
    for i in range(3): 
        x=cx+(i-1)*230; c.rectangle(x-85,610,170,225); c.set_source_rgb(*SC.CREAM); c.fill(); flyb(c,x,715,165,lid=.3)
def p10(c):
    bg(c,1.7,762,800)
    def f(k): robot_mf.robot(k,390,800,1.7,'serve',side=-1,badge=False)
    put(c,CALC,300,1400,900); rig(c,f)
    c.move_to(420,1120); c.curve_to(560,1050,600,1250,700,1290); c.line_to(640,1920); c.line_to(300,1920); c.close_path(); c.set_source_rgb(1,1,.97); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(8); c.stroke()
    for i in range(9): c.set_source_rgb(.55,.55,.6); c.set_line_width(9); c.move_to(400,1370+i*60); c.line_to(590,1370+i*60); c.stroke()
def p11(c):
    bg(c,1.7,762,760)
    c.save(); c.translate(470,1690); c.scale(1.06,.72); c.translate(-470,-1690)
    CAR.back(c,470,1690,2.5); c.save(); c.translate(560,1395); c.scale(1.05,.86); c.translate(-560,-1395); put(c,MIC,560,1500,1050); [chain(c,548,1130+q*34,2.0+q*.35) for q in range(3)]; c.restore(); CAR.front(c,470,1690,2.5); c.restore()
    c.rectangle(250,560,640,430); 
    c.new_path(); c.save(); c.translate(540,640); c.rotate(-.05); SC.rr(c,-330,-210,660,420,200); c.set_source_rgb(1,1,.97); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(12); c.stroke()
    SC.text(c,'BILL',0,-10,230,(.85,.12,.15)); c.restore()
P=[(p1,'1','0:00','"Fighting bugs till the sunrise"'),(p2,'2','0:02','"with your money and a light"'),(p3,'3','0:04','"Put your hands up high"'),(p4,'4','0:07','DROP: "Bugs, bugs, baby"'),(p5,'5','0:10','"Developers know how to party"'),(p6,'6','0:13','"Bugs, bugs, baby"'),(p7,'7','0:15','"Fix one…"'),(p8,'8','0:16','"…now there\'s twenty"'),(p9,'9','0:20','"Developers know how to party"'),(p10,'10','0:23','"Patch it, ship it, keep it moving"'),(p11,'11','0:25','"Don\'t let that bill get heavy"')]
if __name__=='__main__':
    os.chdir(BB)
    os.makedirs('panels',exist_ok=True); ims=[]
    for f,n,*_ in P:
        if len(sys.argv)>1 and n not in sys.argv[1:]: ims.append(Image.open(f'panels/{n}.png')); continue
        S,c=new(); f(c); S.write_to_png(f'panels/{n}.png'); ims.append(Image.open(f'panels/{n}.png'))
    w,h=360,640; cap=70; cols=6; B=Image.new('RGB',(cols*(w+16)+16,2*(h+cap+16)+16),(24,22,34)); d=ImageDraw.Draw(B)
    ft=ImageFont.truetype('/root/.fonts/LilitaOne-Regular.ttf',26); fi=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',18)
    for i,(im,p) in enumerate(zip(ims,P)):
        x=16+(i%cols)*(w+16); y=16+(i//cols)*(h+cap+16); B.paste(im.convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); d.text((x,y+h+6),f'{p[1]} · {p[2]}',font=ft,fill=(255,208,60)); d.text((x,y+h+38),p[3],font=fi,fill=(240,240,245))
    B.save('board.png')
