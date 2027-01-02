"""One Sip, juodraštis v4: tik nauja pabaiga (nuo 14,55 s), visa kita – s3/v6/os6_film.py.   python3 os7_film.py OUT.mkv a-b | LAPAS.png t,t,t"""
import sys; AF9=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v6")
import os6_film as F; from os6_film import *
A0=14.55; F.KRIST=17.30; F.END=18.50; AUGA=17.02; KLIPAS="/home/claude/ag/heist/serijos/nauji/pam_geria_kadrai/"
# Tomo klipas (24 k./s): kiekvienas piešinys stovi 2 filmo kadrus. 036 praleistas (išsiliejusi ranka)
EILE=[22,24,27,30,32,34,37,39,41,44]+[47,50,53,56,59,62,65,68,70]+[74,76,78,80,82,84,86,88,90]+[93,96,100,104,107]
N0=442; VERST=(N0+2*len(EILE))/30.                          # 14,73 s pradeda kelti; VERST – apverčia puodelį
@once
def akys16():
    """16 pozos akių baltymų viduriai (langelio taškais): pagal juos klipo galva to paties dydžio ir toje pačioje vietoje"""
    p,f=pam(16); w=((p[...,:3].min(2)>205)&(p[...,3]>.98)).astype(np.uint8); w[:int(74*f)]=0; w[int(97*f):]=0; n,l,s,c=cv2.connectedComponentsWithStats(w); q=sorted(range(1,n),key=lambda k:-s[k,4])[:2]; a,b=sorted(tuple(c[k]/f) for k in q); return a,b
AK=((329.,328.5),(517.5,328.5))                              # tos pačios vietos klipe (107 kadras)
def klipas(n):
    """klipo kadras; pilkas trikampis prie kaklo ir atitrūkęs grandinėlės taškas nuimti"""
    a=cv2.imread(KLIPAS+"%03d.png"%n,-1).astype(np.float32); al=a[...,3]/255; c=a[...,:3]; mx,mn=c.max(2),c.min(2); m=np.zeros(al.shape,np.uint8); q=(slice(478,532),slice(572,645)); m[q]=(mx[q]>70)&(mx[q]-mn[q]<30); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.dilate(m,np.ones((5,5),np.uint8)); dark=(mx<62).astype(np.uint8); m[dark>0]=0
    q=(slice(517,536),slice(170,194)); m[q]=np.maximum(m[q],((c[q][...,2]>c[q][...,0]+50)&(mx[q]>110)).astype(np.uint8)); al=al*(1-cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)); return np.dstack([c*al[...,None],al]).astype(np.float32),1.
def s9(t):
    """Tomo klipas: pakelia, prie lūpų, nieko, lėtai mirkteli ir nuleidžia; tada apverčia: vienas lašas"""
    K=fonas_d(); up=12; KR=F.KRIST; n=int(t*30+.01); (ax,ay),(bx,by)=akys16()
    if t<VERST: d=EILE[max(0,(n-N0)//2)]; k=(bx-ax)*KP/(AK[1][0]-AK[0][0]); lift=up-44*(1-eo((t-A0)/.16)); K.stick(klipas(d),k,(AK[0][0]+AK[1][0])/2,AK[0][1],310+((ax+bx)/2-138)*KP,324+((ay+by)/2-232)*KP-lift)
    else: u=t-VERST; lift=up; P(K,pam(16),310,324-lift,138,232); mirks4(K,t,(310,324-lift))
    K.stick(stalas_d(),K5,1.5,0,216,RY[0]+(790-322)*K5); zirkles(K,216+SCIS+22); x,y0=310+(84.5-138)*KP,324-up+(226-232)*KP; yd=336.; LOG.update(h=None,X=216.,ybaig=None)
    f=t-KR; tf=math.sqrt((yd-y0-6)/430.)
    if AUGA<=t<KR: g=es((t-AUGA)/.26); K.paint(lambda c:lasas(c,x,y0+1+5.2*g,.8+3.0*g,1.0))
    elif 0<=f<tf: K.paint(lambda c:lasas(c,x,y0+6.2+430*f*f,3.8,1.25))
    elif f>=tf: K.paint(lambda c:tiskalas(c,x,yd,f-tf))
    return K
mirks4=lambda K,t,a:F.mirks3(K,t-.87,a)                      # mirksnis 17,97 s
F.PL[-1]=(A0,s9); LETA9=[(a,b) for a,b in F.LETA if b<14.5]+[(N0/30-.01,VERST-.01),(17.74,17.94),(18.36,18.5)]
def kadras(n):
    t=n/FPS
    if any(a<=t<b for a,b in LETA9): n=max(n-n%2,max(int(round(x*FPS)) for x in F.CUTS if x<=t+1e-6))
    return n
if __name__=="__main__" and AF9:
    if AF9[0].endswith(".png"):
        L=[]
        for x in AF9[1].split(","): a=cv2.resize(F.frame(kadras(int(round(float(x)*FPS)))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%8); cv2.imwrite(AF9[0],np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)]))
    else:
        a,z=(int(x) for x in AF9[1].split("-")); last=None; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AF9[0]],stdin=subprocess.PIPE)
        for n in range(a,z):
            q=kadras(n)
            if last is None or last[0]!=q: last=(q,cv2.resize(F.frame(q),(540,960),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.write(last[1])
        p.stdin.close(); p.wait()
