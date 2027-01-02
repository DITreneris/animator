"""One Sip v11: po kirpimo kabo 0,6 s (buvo 1,02); visa kita – v10.   python3 os11_film.py OUT.mkv a-b"""
import sys; AR11=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v10")
import os10_film as F10; from os10_film import *
NJ,SN=(0,.08,.24,.42,.60,1.10),(0,.20,.46,.76,1.02,1.52)
rope11=lambda u:rope1(float(np.interp(u,NJ,SN)))
F10.SEG10[:]=[(rope11,1.10) if f is rope1 else (f,d) for f,d in F10.SEG10]; LEN11=sum(d if callable(f) else d-f for f,d in F10.SEG10)
frame=lambda n:F10.kadras_t(n/30+1e-4); N11=int(round(LEN11*30))
if __name__=="__main__" and AR11: a,z=(int(x) for x in AR11[1].split("-")); F9.BU.rasyk(frame,AR11[0],a,min(z,N11))
