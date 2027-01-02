"""Going Down v12: gale Mr. Mustard nulipa nuo šaligatvio, praeina už Ruby ir išeina prieš mašinos galą – didelis, su lupa. Ilgis tas pats. Visa kita – v11.   python3 gd12_film.py OUT.mkv a-b"""
import sys; AR12=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_4/v11")
import gd11_film as F11; from gd11_film import *
ZT=4/30.; EINA=.30
# kelias: (piešinys, apverstas, stovinčios pėdos x, pėdų y, mastelis). Žingsnis į šoną – tiek, kiek nupiešta; gilyn ir artyn kinta mastelis
def kelias():
    L=[]; x=652.; y=1288.; k=.225
    D=[("mj_6",1),("mr_5",1),("mj_6",1),("mr_3",1),("mj_6",1)]                       # iš durų dešinėn, už Ruby
    for i,(n,d) in enumerate(D):
        L.append((n,n=="mj_6",x,y+24*i,k+.021*i)); r,f,_=PD[n]; x+=abs(f-r)*(k+.021*i) if n[:2]=="mr" else 0
    x=790.; Y=[1455,1494,1524,1546,1558,1566]; KK=[.36,.40,.435,.46,.48,.495]
    for i,n in enumerate(("mj_6","mj_7","mj_6","mj_8","mj_6","mj_7")):                # už jos plaukų apsisuka ir išeina kairėn
        L.append((n,False,x,Y[i],KK[i])); r,f,_=PD[n]; x-=abs(f-r)*KK[i] if n!="mj_6" else 0
    return L,x
PD["mr_5"]=(110,257,633)
KEL,XG=kelias(); YG,KG_=1569,.50; LK2=KG_*635*.94/G.lupa(98).shape[0]
def seselis(im,x,y,k): return pt(im,lambda c:(c.save(),c.translate(x,y),c.scale(165*k,24*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.05,.12,.45),c.fill()))
def Q12(t):
    u=t-G.T["ruby"]; im=G.BG("Q11",lambda:G.full4({(0,1),(0,3),(1,4),(0,4)},cain="cain:o",top="shut",suz=True,m=0,bagp=False)).copy()
    a=es((u-DUR)/.20)*(1-es((u-1.0)/.25)); im=durys(im,a) if a>.02 else im; n=int((u-EINA)/ZT+1e-3) if u>=EINA else 0
    def jis(im):
        if u<DUR+.10: return im
        if n<len(KEL):
            s,fl,x,y,k=KEL[n]; im=seselis(im,x-(70 if not fl else -70)*k,y,k) if y>1330 else im; return zingsnis(im,s,x,y,k,fl)
        m=int((u-EINA-len(KEL)*ZT)*9)%12; p=G.lupa(98+(m if m<7 else 12-m))[:,::-1]; return st(seselis(im,XG+48,YG,KG_),p,LK2,p.shape[1]*.62,p.shape[0],XG+12,YG)
    pries=n>=len(KEL) or KEL[n][3]>1470                      # jau ant gatvės, prieš mašiną
    im=im if pries else jis(im)
    for c_ in (b.don_car("back"),b.dent_car()): im=st(im,c_,.40,958,1010,CX0,G.Y0)
    im=G.seat_(G.lamp(im,t),118); return jis(im) if pries else im
G.Q=Q12
if __name__=="__main__" and AR12: a,z=(int(x) for x in AR12[1].split("-")); BU.rasyk(frame,AR12[0],a,min(z,N11))
