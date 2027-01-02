# tests: detective behind the newspaper from Don's sheet; Cain's and detective's room crops
import cv2,numpy as np
from picks import *
d=grid('u:pic_hands/don_gemini/library_v1/don_library_F_leisure.png',4,4,10,4); cv2.imwrite('picks/laikrastis_Donas.png',d)
k=3; d=cv2.resize(d,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
print(d.shape)
m=cut(frac(M,.12,.7,.29,.99)); a=m[...,3]; ys,xs=np.where(a>120); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
cv2.imwrite('cs/don10.png',d); cv2.imwrite('cs/mb.png',m); print(m.shape)
