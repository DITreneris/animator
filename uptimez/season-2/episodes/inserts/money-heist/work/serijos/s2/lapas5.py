"""Going Up: only the pictures that changed after the note of 18:55.   python3 lapas5.py"""
import sys; sys.argv=["x"]
from film import *
E0=2.955; T0=LK.film(17.02)
T=[(E0+.15,"tavo klipas"),(LK.film(3.6),"stiklines durys"),(T0+.14,"iseina is lifto"),(T0+.55,"iselina"),(T0+.80,"pritupia"),(T0+1.10,"tiesiasi"),(T0+1.45,"PYP! sustingsta"),(T0+1.80,"du pirstai"),(T0+2.3,"letai traukia"),(T0+2.6,"sulaiko kvapa"),(T0+2.95,"atbulas lauk"),(LK.film(18.3),"Perfetto.")]
L=[]
for i,(t,n) in enumerate(T): a=cv2.resize(frame(int(round(t*FPS))),(540,960),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,52,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(a,"%d  %.1f s  %s"%(i+1,t,n),(10,36),0,.85,(25,25,25),2,cv2.LINE_AA); L.append(a)
cv2.imwrite("Going_Up_kadrai_v5.png",np.vstack([np.hstack(L[:6]),np.hstack(L[6:])]))
