"""Going Up: only the pictures that changed after the note of 18:55.   python3 lapas5.py"""
import sys; sys.argv=["x"]
from film import *
E0=2.955; T0=LK.film(17.02)
T=[(0.,"krepsys lekia"),(.9,"Guard this."),(LK.film(15.5),"skenuoja"),(LK.film(16.5),"Zero results."),(T0+.50,"iselina"),(T0+1.10,"tiesiasi"),(T0+1.26,"PYP!"),(T0+1.90,"ziuri vienas i kita"),(T0+2.30,"uzsimerkia"),(T0+2.85,"ima krepsi"),(T0+3.55,"pramerkia viena aki"),(LK.film(18.2),"Perfetto.")]
L=[]
for i,(t,n) in enumerate(T): a=cv2.resize(frame(int(round(t*FPS))),(540,960),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,52,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(a,"%d  %.1f s  %s"%(i+1,t,n),(10,36),0,.85,(25,25,25),2,cv2.LINE_AA); L.append(a)
cv2.imwrite("Going_Up_kadrai_v6.png",np.vstack([np.hstack(L[:6]),np.hstack(L[6:])]))
