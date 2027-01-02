"""Going Down, juodraštis v7: nauja pagavimo vieta ir Cainas, lendantis paskui krepšį; visa kita – patikra_4/v6/gd6_film.py.   python3 gd7_film.py OUT.mkv a-b | LAPAS.png t,t,t"""
import sys; AFX=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_4/v6")
import gd6_film as F; from gd6_film import *; from gd6_film import _kel
ND=H_6+"nauji/"; _n={}
def nau(n,gain=None):
    if n not in _n:
        a=cv2.imread(ND+n+".png",-1).astype(np.float32); al=a[...,3:]/255; c=a[...,:3]
        if gain: g=((c[...,1]>c[...,2]+22)&(c[...,1]>c[...,0]+10)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1.)[...,None]; c=c*(1-g)+c*np.float32(gain)*g
        _n[n]=np.dstack([c*al,al]).astype(np.float32)
    return _n[n]
# ---------- Cainas: pamato, kad krepšys slysta, griebia, atsigula ant palangės, kojos pakyla
SUV=15.98                                                    # supranta
KA,KS=.145,.372
CP={"A":("cain_siekia_A",KA,(680,395)),14:("cain_s14",KS,(290,157)),15:("cain_s15",KS,(290,152)),16:("cain_s16",KS,(292,172))}
def cainas(im,v,x,y,rot=0):
    """kumštis ant x,y. Siena tarp šoninio ir priekinio lango lieka priekyje: liemuo išlenda pro šoninį langą, kojos matyti pro priekinį"""
    n,k,(px,py)=CP[v]; o=im.copy(); im=st(im,nau(n),k,px,py,x,y,rot); s=(slice(int((RY1-9)*Z),int((b_(1)+30)*Z)),slice(int(212*Z),int(231*Z))); im[s]=o[s]; s=(slice(int((b_(1)-1)*Z),int((b_(1)+60)*Z)),slice(int(212*Z),int(430*Z))); im[s]=o[s]; return im
RY1=G.RY[1]
def leaf_x(t): return mix(197,148,eo((t-SUV-.02)/.12))
def s10(t):
    if t<SUV: return F.s10(t)
    im=G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(); im=G.lamp(im,t); im=G.leaf(im,leaf_x(t)); u=G.T["push"]*0+.50+t-N["push"]; U=t-N["push"]; p=es((U-.18)/.46); q=ei((U-.66)/.30); im=G.bagon(im,G.BAGX-44*p-8*q,-4*p-16*es((U-.50)/.24),SL(1)+2+5*es((U-.50)/.24)); im=siekia7(im,t); return vaizdas(G.seat_(im,505),*KAM_B)[0]
def siekia7(im,t):
    v=t-SUV; w=t-N["bag"]
    if v<.07: s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(0,420*Z)); sv=im[s].copy(); im=st(im,K2.g(407),.50,0,368,186-6*cl(v/.07),b_(1)-4); im[s]=sv; return im
    if w<.16: e=eo((v-.07)/.12); return cainas(im,"A",mix(214,203,e)-5*cl(w/.14),mix(534,538,e),mix(6,0,e))
    if w<.21: return cainas(im,14,191,SL(1)+3,5)
    if w<.28: return cainas(im,15,187-2*cl((w-.21)/.07),SL(1)+4,2)
    q=w-.28; return cainas(im,16,183,SL(1)+5,-1+3*math.exp(-q*8)*math.cos(q*30))
# ---------- pagavimas: delnai, veidas, krūtinė, apkabinimas; dubuo ir kojos prirakinti prie mašinos, mašina sėda kartu su krepšiu
KF_=KK/2                                                     # kelia_1 mastelis pilno dydžio taškais
REG={"filipe_prie_veido":(1.2198,114.5,550.6),"filipe_prie_krutines":(1.2164,59.0,614.0)}       # kojų sutapatinimas su kelia_1 (SIFT, 60 ir 54 taškai)
GAIN=(.88,.92,.83)
def laiko(im,n,dy):
    r,tx,ty=REG[n]; k=KF_*r; px,py=(KP_[0]*2-tx)/r,(KP_[1]*2-ty)/r; return st(im,nau(n,GAIN),k,px,py,G.HX-23.7,G.HY+7.7+dy)
SEDA=[(1.5,2.),(2.3,3.),(2.0,2.6),(1.6,2.2),(2.3,3.),(3.0,4.),(3.2,4.2),(2.9,3.8),(3.3,4.3),(3.5,4.6),(3.2,4.2),(2.6,3.4)]
def sedimas(v):
    i=int(v*30+.01)
    if i<12: return SEDA[i]
    u=v-.4; return 2.6*math.exp(-u*7)*math.cos(u*19),3.4*math.exp(-u*7)*math.cos(u*19)
def s11(t):
    c=kam_b(t)
    if t<N["catch"]:
        u=t-N["bag"]; im=G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(); im=G.leaf(G.lamp(im,t),leaf_x(t)); x,y,r,k=krepsio_kelias(u)
        if u>.16: im=lines(im,[(x-28,y-44,min(170,190*u)),(x,y-54,min(200,230*u)),(x+28,y-44,min(150,170*u))])
        im=siekia7(st(im,b.bagl(),k,630,600,x,y,r),t); im=G.seat_(im,505 if u<.20 else 506)          # krepšys už jo rankos: beveik pagavo
        return vaizdas(im,*c)[0]
    v=t-N["catch"]; fr=int(v*30+.01); im=G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)); im=G.inwh(G.lamp(im,t),12); a,d=sedimas(v); y=DY*a+d; im=masina(im,a,d) if v<1.1 else im
    if fr<4: im=pelke(im,y)
    elif fr<8: im=laiko(im,"filipe_prie_veido",y)
    elif fr<12: im=laiko(im,"filipe_prie_krutines",y)
    else: im=G.seat_(im,507 if fr<16 else 118,y)
    if fr<4: X,Y=delnai(); im=pt(im,lambda c_:([(c_.move_to(X+sx*w,Y+y+e),c_.line_to(X+sx*(w+14),Y+y+e+f)) for sx,w,e,f in ((-1,44,-6,-5),(-1,42,10,5),(1,44,-6,-5),(1,42,10,5))],c_.set_source_rgb(1,1,1),c_.set_line_width(4.5),c_.stroke()))
    q,x0,y0,k=vaizdas(im,*c); return zodis(q,x0,y0,k,"Perfetto.",470,560,470,178,98,(131,1342)) if N["perf"]<=t<N["perf"]+.86 else q
F.PL[:]=[(a,s10 if f is F.s10 else s11 if f is F.s11 else f) for a,f in F.PL]
if __name__=="__main__" and AFX:
    if AFX[0].endswith(".png"):
        L=[]
        for x in AFX[1].split(","): a=cv2.resize(F.frame(int(round(float(x)*FPS))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%8); cv2.imwrite(AFX[0],np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)]))
    else:
        a,z=(int(x) for x in AFX[1].split("-")); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AFX[0]],stdin=subprocess.PIPE)
        for n in range(a,z): p.stdin.write(cv2.resize(F.frame(n),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
