"""Not Mine (money heist 5), kadrai v4: Tomas's two drawings are in.   . /tmp/cv/env.sh; for a in '2 5' '6 7' '8' '10a 10b' '11a 11b' '12a 12b' lapas; do python3 nm_v4.py $a; done
   Only what changes against ../v3/nm_v3.py is here; 1, 3, 4, 9A, 9B are v3's own files."""
import sys; ME7="/home/claude/ag/heist/serijos/s5/v4/"; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v3")
import nm_v3 as V; from nm_v3 import *; import nm_v3, inspect
_st,_pt=NB._st,NB._pt; A5=NB.NMA; NEW="/home/claude/ag/heist/serijos/nauji/"; RIMC=np.float32((196,214,190))      # bendra.light's own colour
def el(r): r=max(1,int(round(r))); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def rimmed(P,r):
    """bendra.light at any size: its rim is 22 px on the bag's 1200 px canvas"""
    a=cv2.GaussianBlur(cv2.dilate(P[...,3],el(r)),(0,0),max(.6,r*3/22.))[...,None]; R=np.dstack([RIMC*a,a]); return (P+R*(1-P[...,3:])).astype(np.float32)
class D2R:
    """bendri/v2 with the rim of films 2 to 4 round the loose bag"""
    def __getattr__(s,n): return getattr(D2,n)
    def bag(s,k=1,state="dry",peel=None): return rimmed(D2.bag(k,state,peel),22*k)
V.D2=D2R(); N.COFF,N.COFH=D2.COF,D2.COFL                      # the falling coffee is the coffee on the bag
exec(inspect.getsource(N.must205).replace('p=gg(205); ','').replace('s.st(p,k,LENS[0],LENS[1],lx,ly)','cellz(s,205,k,LENS[0],LENS[1],lx,ly)').replace('DK.sticker(.40*s.k*k/1.6)','D2.sticker(.33*s.k*k/1.6,wet=True)').replace('lx-s.x0,ly-s.y0+2*k,-6','lx-s.x0-4*k,ly-s.y0+1*k,-6').replace('c.move_to(8,-22),c.curve_to(15,-12,15,4,10,16)','c.move_to(-8,-19),c.curve_to(-15,-9,-15,5,-10,16)')); V.must205=must205
@b.once
def pic(n): a=cv2.imread(NEW+n+".png",-1).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32)
@b.once
def small(n,z): return cv2.resize(pic(n),None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
def put(s,P,n,k,px,py,x,y): z=min(1.,k*s.k); return s.st(P if z==1 else cv2.resize(P,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),k/z,px*z,py*z,x,y)
# ---------- Filipe lifts the bag
KF=.1186; SEAT=(400,1600)                                     # his head as big as in 7; the point of the drawing that is on the bonnet
@b.once
def lifted():
    """the whole drawing with the same rim behind the bag"""
    p=pic("filipe_kelia_2_slapias"); c=p[...,:3]/np.maximum(p[...,3:],.02); m=((p[...,3]>.5)&~((c[...,2]>c[...,1]+45)&(c[...,2]>150)&(c[...,1]>90))).astype(np.uint8); m[502:]=0; m=cv2.morphologyEx(np.pad(m,80),cv2.MORPH_CLOSE,el(40))[80:-80,80:-80].astype(np.float32)
    a=cv2.GaussianBlur(cv2.dilate(m,el(15)),(0,0),2)[...,None]; a[520:]=0; return (p+np.dstack([RIMC*a,a])*(1-p[...,3:])).astype(np.float32)
def lift(s,x=HX+4,y=HY+15):
    s.pt(lambda c:(c.save(),c.translate(x-6,y+1),c.scale(36,5),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.05,.10,.45),c.fill())); return put(s,lifted(),"f",KF,*SEAT,x,y)
# ---------- 5: sparks at the hole only
def n5():
    src=inspect.getsource(V.n5); a=src.index("        spark(c,x-25"); z=src.index("    def kick(c):"); src=src[:a]+src[z:]; src=src.replace("s.pt(f); ","s.pt(f); hitz(s,x,y,k); ").replace("def n5","def n5_"); ns=dict(V.__dict__); ns["hitz"]=hitz; exec(src,ns); return ns["n5_"]()
def hitz(s,x,y,k): z=k*s.k; P=D2.sparks(z,(y-HOLE)/k,.46)[:,::-1].copy(); return s.st(P,1/s.k,P.shape[1]-DK.LFX*z,DK.LFY*z,x-5,y)
# ---------- 8: she points at her husband: his window is two to the left
def n8():
    lit={(0,1),(2,1)}; im=plate("F8",lambda:hus(lit,ppl=("otto:225","pat","boy","valesw","don","robot","pam:16"))); k=.1125; x,y=CX[2]+10,RY[1]+14
    s=box1(im,2,1); inroom(s,2,1,lambda s:put(s,pic("suzan_rodo"),"s",k,0,0,x,y)); return say(s,"Ask him.",400,BY_,430,176,96,s.X(x+770*k,y+566*k),600,"t").out()
# ---------- 10
def n10a():
    """Cain hangs over his ledge; the thief lifts the bag to him; a hand's breadth is missing"""
    s=Shot(plate("H",NIGHT_),-6,478,290); s.q[1240:1400,80:172]=s.q[1240:1400,180:272]; s.q=dusk(s.q,NIGHT); beam(s,((-60,380),(110,380),(330,800),(330,1050),(140,1050)))
    V.over_sill(s,58,218,578); keep=s.x0,s.y0,s.k; s.k=1080/205.; s.x0,s.y0=HX-452/s.k,HY-1455/s.k; s.pt(lambda c:(c.rectangle(-900,1462,2000,420),c.set_source_rgb(.118,.125,.215),c.fill())); q=s.q.copy()
    carin(s); m=np.abs(s.q-q).max(2,keepdims=True)>.5; s.q=np.where(m,s.q*np.float32((.74,.68,.66)),s.q); s.tint=MOON; lift(s); s.tint=None; s.x0,s.y0,s.k=keep; return s.out()
def n10b():
    s=Shot(plate("H",NIGHT_),40,962,408); carin(s); s.q=dusk(s.q,NIGHT); beam(s,((40,960),(190,960),(430,1500),(430,1690),(95,1690)),1.5); rag(s); s.tint=MOON; lift(s)
    x,y,k=LAMP; s.tint=(.95,.92,.90); V.lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; must205(s,x-1,HOLE,.60,True); s.tint=None; return s.out()
SH=dict(V.SH); SH.update({"5":n5,"8":n8,"10a":n10a,"10b":n10b})
CAP=dict(V.CAP); CAP["5"]=("5,0","ŠŪVIS","Netyčia, į stulpą. Kibirkštys tik prie skylės, šviesa mirkteli."); CAP["8"]=("9,8","„Ask him.“","Suzan rodo pirštu į Caino langą."); CAP["10a"]=("12,9","CAIN SIEKIA","Vagis pats kelia krepšį. Trūksta vieno delno."); CAP["10b"]=("14,2","SKYLĖ","Krepšys iškeltas tyrėjui už nugaros. Jis tiria skylę.")
CH=["2","5","6","7","8","10a","10b","11a","11b","12a","12b"]
def pair(w=330):
    """pries_po_v4.png: v3 over v4, only the changed ones"""
    from PIL import Image,ImageDraw,ImageFont
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",26); h=w*16//9; n=6; S=Image.new("RGB",(110+n*(w+12),2*(2*h+70)),"white"); d=ImageDraw.Draw(S)
    for i,k in enumerate(CH):
        x,y=110+i%n*(w+12),i//n*(2*h+70); d.text((x,y+8),k,font=F,fill=(196,30,38))
        for j,v in enumerate(("v3","v4")):
            d.text((12,y+44+j*(h+8)+h//2),("prieš","po")[j],font=F,fill=(28,24,26)); S.paste(Image.open("/home/claude/ag/heist/serijos/s5/%s/st/%s.png"%(v,k)).convert("RGB").resize((w,h),Image.LANCZOS),(x,y+44+j*(h+8)))
    S.save(ME7+"pries_po_v4.png"); print(S.size)
if __name__=="__main__":
    import resource,time
    for i,f in SH.items():
        if i in A5 and i in CH: t0=time.time(); cv2.imwrite(ME7+"st/%s.png"%i,f()); print(i,"%.1f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6),flush=True)
    if "lapas" in A5: V.ME6,V.CAP=ME7,CAP; src=inspect.getsource(V.sheet).replace("kadrai v3","kadrai v4"); exec(src,V.__dict__); V.sheet(name="Not_Mine_kadrai_v4.png"); pair()
