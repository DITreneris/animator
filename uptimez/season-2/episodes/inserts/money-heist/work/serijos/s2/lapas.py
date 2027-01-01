"""Going Up: the storyboard, every picture drawn by the film's own code.   python3 lapas.py"""
import sys; sys.argv=["x"]
from film import *
import cv2
T=[(0,"krepsys lekia"),(.9,"Guard this."),(1.76,"liftas zemyn"),(2.24,"Cain begte namo"),(2.8,"tuscias krenta"),(3.6,"Filipe su virve"),(3.95,"Otto, bzzz"),(5.92,"stabdo, pasoka"),(6.8,"Shh!"),(9.86,"Not impressed."),(11.12,"grindys dingsta"),(12.16,"Cain atbega"),(13.0,"Vote Cain!"),(14.12,"Filipe pabega"),(15.5,"skenuoja"),(16.4,"Zero results."),(17.3,"rankove pries veida"),(17.53,"letai traukia krepsi"),(18.3,"Perfetto."),(19.7,"Ruby nieko nemato"),(20.62,"vagis veidrodyje"),(21.6,"pakreipia"),(23.7,"Perfect."),(24.5,"is naujo")]
L=[]
for i,(t,n) in enumerate(T):
    a=cv2.resize(frame(int(round(LK.film(t)*FPS))),(450,800),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,48,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(a,"%02d  %.1f s  %s"%(i+1,t,n),(10,33),0,.72,(25,25,25),2,cv2.LINE_AA); L.append(a)
L+=[np.full_like(L[0],255)]*(-len(L)%7); R=[np.hstack(L[i:i+7]) for i in range(0,len(L),7)]; cv2.imwrite("Going_Up_kadrai_v4.png",np.vstack(R)); [cv2.imwrite("/tmp/r%d.png"%i,r) for i,r in enumerate(R)]
