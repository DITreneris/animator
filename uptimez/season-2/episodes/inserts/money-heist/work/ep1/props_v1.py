"""The club's props, each on its own (31 Dec 16:01: "props irgi atskirai pasidarom"): props/*.png RGBA 1024 and one 4x4 sheet on flat pink. python3 props_v1.py after fetch.sh"""
import sets_v1 as Z, we_closed_stills_v1 as A, cv2, numpy as np, math, random
from board_v5 import clip
from club_v1 import card,chips,lamp
from we_closed_stills_v1 import INK,surf,fs,rr,OUT
P2=2*math.pi; N=1024; PINK=(203,84,255)
def cell(f):
    s,c=surf(); c.save(); f(c); c.restore(); a=A.arr(s)[:N,:N].astype(np.float32).copy(); al=a[...,3:]/255; a[...,:3]=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0).clip(0,255); return a
def T(c,x,y,s,a=0): c.translate(x,y); c.scale(s,s); c.rotate(a)
def sgn(t,hole=False):
    z=np.zeros((1920,1080,3),np.float32); w=z+255; b=Z.sign(z,512,512,2.2,t,hole)[:N,:N]; q=Z.sign(w,512,512,2.2,t,hole)[:N,:N]; al=1-(q-b).mean(2)/255; al=al.clip(0,1); return np.dstack([(b/np.maximum(al,1e-3)[...,None]).clip(0,255)*(al>0)[...,None],al*255])
def fan(c): T(c,512,780,5.2); [ (c.save(),c.rotate(q),card(c,0,-70,0,1,f),c.restore()) for q,f in ((-.55,"r"),(-.27,"b"),(0,"r"),(.27,"b"),(.55,"r"))]
def three(c): T(c,512,512,5); card(c,-64,0,-.06); card(c,0,0,0,1,"r"); card(c,64,0,.06,1,"b")
def stacks(c): T(c,512,650,4.2); chips(c,-76,20,5,(.80,.14,.18)); chips(c,0,30,3,(.93,.75,.25)); chips(c,76,20,7,(.20,.28,.52))
def ctop(c):
    for x,y,col in ((300,360,(.80,.14,.18)),(700,360,(.93,.75,.25)),(500,700,(.20,.28,.52))):
        c.arc(x,y,170,0,P2); fs(c,col,14); c.set_line_width(44); c.set_source_rgb(.97,.94,.88)
        for i in range(6): a=i*P2/6; c.arc(x,y,146,a,a+.36); c.stroke()
        c.arc(x,y,96,0,P2); fs(c,tuple(v*.82 for v in col),8)
def note(c,x,y,a):
    c.save(); c.translate(x,y); c.rotate(a); rr(c,-230,-112,460,224,14); fs(c,(.55,.74,.48),12); rr(c,-202,-84,404,168,8); c.set_line_width(7); c.set_source_rgb(.28,.48,.28); c.stroke(); c.arc(0,0,58,0,P2); c.fill(); c.restore()
def cash(c): [note(c,*p) for p in ((430,400,.35),(620,470,-.45),(380,610,1.0),(620,680,.12),(500,540,-.1))]
def cigar(c):
    T(c,512,512,1,-.25); rr(c,-330,-58,600,116,56); fs(c,(.46,.24,.12),14); c.rectangle(-190,-58,92,116); fs(c,(.86,.62,.22),11); rr(c,250,-54,96,108,30); fs(c,(.62,.60,.60),12); c.arc(352,0,40,0,P2); fs(c,(1,.45,.12),11)
def holder(c):
    T(c,512,512,1,-.35); c.new_path(); c.move_to(-400,-16); c.line_to(120,-32); c.line_to(120,32); c.line_to(-400,16); c.close_path(); fs(c,(.12,.08,.10),12); c.rectangle(84,-36,44,72); fs(c,(.86,.62,.22),10); rr(c,126,-26,230,52,8); fs(c,(.97,.95,.90),11); c.arc(362,0,28,0,P2); fs(c,(1,.45,.12),10)
def ash(c):
    c.save(); c.translate(512,600); c.scale(1,.5); c.arc(0,0,350,0,P2); c.restore(); fs(c,(.72,.76,.80),14); c.save(); c.translate(512,590); c.scale(1,.46); c.arc(0,0,250,0,P2); c.restore(); fs(c,(.36,.35,.38),11); c.translate(640,470); c.scale(.52,.52); c.translate(-512,-512); cigar(c)
def drinks(c):
    for x,col,h in ((270,(.20,.36,.26),560),(470,(.60,.22,.12),480)): rr(c,x-82,880-h,164,h,26); fs(c,col,14); rr(c,x-34,880-h-150,68,170,10); fs(c,col,13); rr(c,x-42,880-h-176,84,44,8); fs(c,(.86,.62,.22),11); c.rectangle(x-76,880-h*.66,152,h*.34); fs(c,(.95,.90,.74),9)
    c.new_path(); c.move_to(640,620); c.line_to(860,620); c.line_to(836,880); c.line_to(664,880); c.close_path(); fs(c,(.84,.92,.96),14); c.new_path(); c.move_to(652,740); c.line_to(848,740); c.line_to(836,874); c.line_to(664,874); c.close_path(); fs(c,(.90,.60,.20),8)
def glass(c):
    r=random.Random(7)
    for i in range(16):
        x,y=190+(i%4)*215+r.random()*50,190+(i//4)*215+r.random()*50; q=50+r.random()*60; t=r.random()*6
        for j in range(3): u=t+j*2.1+r.random()*.6; (c.move_to if j==0 else c.line_to)(x+q*math.cos(u),y+q*1.1*math.sin(u))
        c.close_path(); fs(c,(.74,.90,.97),11)
def rev():
    a=clip(8); a=a[395:790,1240:1690]; a=a.copy(); a[...,3]=np.where(np.minimum(a[...,3],255)>0,a[...,3],0); r=cv2.resize(a,None,fx=2.05,fy=2.05,interpolation=cv2.INTER_CUBIC); o=np.zeros((N,N,4),np.float32); y=(N-r.shape[0])//2; x=(N-r.shape[1])//2; o[y:y+r.shape[0],x:x+r.shape[1]]=r; o[...,3]=o[...,3].clip(0,255); return o
L=[("01_OPEN",sgn(0)),("02_Vartosi",sgn(.42)),("03_CLOSED",sgn(1,True)),("04_Asis",cell(lambda c:(T(c,0,0,1),Z.axle(c,130,894,512)))),("05_Lempa",cell(lambda c:(T(c,-450,60,1.78),lamp(c,540,330)))),("06_Kortu_veduokle",cell(fan)),("07_Kortos",cell(three)),("08_Zetonu_kruvos",cell(stacks)),("09_Zetonai_is_virsaus",cell(ctop)),("10_Pinigai",cell(cash)),("11_Cigaras",cell(cigar)),("12_Kandiklis",cell(holder)),("13_Pelenine",cell(ash)),("14_Buteliai_stikline",cell(drinks)),("15_Stiklo_sukes",cell(glass)),("16_Revolveris",rev())]
R=[]
for n,a in L:
    cv2.imwrite(OUT+"props/"+n+".png",a.clip(0,255).astype(np.uint8)); al=a[...,3:].clip(0,255)/255; R.append(cv2.resize((a[...,:3]*al+np.array(PINK)*(1-al)).clip(0,255).astype(np.uint8),(512,512),interpolation=cv2.INTER_AREA))
g=np.vstack([np.hstack(R[i*4:i*4+4]) for i in range(4)])
for k in range(1,4): g[k*512-2:k*512+2]=255; g[:,k*512-2:k*512+2]=255
cv2.imwrite(OUT+"Klubo_props_v1.png",g)
