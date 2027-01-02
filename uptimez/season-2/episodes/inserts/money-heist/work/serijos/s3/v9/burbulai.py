"""Burbulų iššokimas (bendri/burbulas_pop.py) ant esamų piešimo funkcijų ir bendras filmo rašymas.
B.n – dabartinis filmo kadras (None: juostelėms, burbulas iškart pilnas); B.start – kada kuris burbulas pasirodė (pagal tai dedamas garsas)."""
import sys,subprocess,json; sys.path.insert(0,"/home/claude/ag/heist/serijos/bendri")
import cv2,numpy as np; from burbulas_pop import SCALES,pop,on,layer_of
class B: n=None; matytas={}; start=[]
def amzius(t):
    if B.n is None: return 99
    a=B.matytas.get(t)
    if a is None or B.n-a[1]>1: a=[B.n,B.n]; B.start.append((t,B.n/30))
    a[1]=B.n; B.matytas[t]=a; return B.n-a[0]
def didinta(f,tip,s):
    def g(c): x,y=tip; c.save(); c.translate(x,y); c.scale(s,s); c.translate(-x,-y); f(c); c.restore()
    return g
def iskart(modname,orig,nauja):
    for m in list(sys.modules.values()):
        if getattr(m,modname,None) is orig: setattr(m,modname,nauja)
def rasyk(frame,out,a,z):
    """a..z kadrai į FFV1; prieš a perbėgami 4 kadrai, kad burbulo amžius būtų teisingas"""
    for n in range(max(0,a-4),a): B.n=n; frame(n)
    B.start=[q for q in B.start if q[1]*30>=a-.01]
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",out],stdin=subprocess.PIPE)
    for n in range(a,z): B.n=n; p.stdin.write(cv2.resize(frame(n),(540,960),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait(); json.dump(B.start,open(out+".json","w")); print(B.start)
