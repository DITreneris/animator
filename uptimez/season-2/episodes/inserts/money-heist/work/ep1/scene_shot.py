import props_in as P, neon_v1 as N, cv2, numpy as np
from we_closed_stills_v1 import OUT,surf,over
V=N.V; T=[]
for l,v in (("7","7"),("9","9"),("10a  BANG","10a"),("10b","10b"),("10c",None),("4","4")):
    im=V.S[v] if v else N.S[5][1]; im=np.clip(im,0,255).astype(np.uint8); g=np.full((1012,556,3),255,np.uint8); g[46:1006,8:548]=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA); cv2.putText(g,l,(12,34),0,.9,(30,30,30),2,cv2.LINE_AA); T.append(g)
cv2.imwrite(OUT+"We_Closed_suvio_scena.png",np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
