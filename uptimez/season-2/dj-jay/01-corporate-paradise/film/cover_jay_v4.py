"""B v4: Tomas's Gemini water (26 Dec 14:18) on our v3; only the water comes from it, the knob's leftover behind the stream is gone."""
import cv2,numpy as np
t=cv2.resize(cv2.imread('gemini/726d59cf-image.jpg'),(1080,1920),interpolation=cv2.INTER_AREA); v=cv2.imread('virselis/DJ_Jay_virselis_B_v3.png')
d=cv2.absdiff(cv2.GaussianBlur(t,(0,0),2),cv2.GaussianBlur(v,(0,0),2)).max(2); m=(d>14).astype(np.uint8); m[:1420]=0; m[1740:]=0; m[:,:540]=0; m[:,985:]=0; m=cv2.dilate(m,cv2.getStructuringElement(2,(25,25))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None]
def pild(P,col):                                               # rankenėlės likutis už srovės: siena, pulto kraštas, pultas
    k=np.zeros((1920*4//4,1080),np.float32); z=np.zeros((90*8,70*8),np.uint8); cv2.fillPoly(z,[np.int32([[(x-800)*8,(y-1500)*8] for x,y in P])],255); k[1500:1590,800:870]=cv2.resize(z,(70,90),interpolation=cv2.INTER_AREA)/255.; t[:]=(t*(1-k[...,None])+np.array(col)*k[...,None]).clip(0,255).astype(np.uint8)
md=lambda y0,y1,x0,x1:np.median(t[y0:y1,x0:x1].reshape(-1,3),0)
C1,C2,C3=md(1520,1532,860,874),md(1564,1567,855,870),md(1573,1580,852,866)
pild([(825.6,1531),(829.4,1540.5),(834,1552),(838,1562.2),(849,1562.2),(849,1553),(846,1544.5),(841,1537.5),(833,1531)],C1); pild([(840.6,1569.6),(849,1569.6),(849,1580),(844.2,1580)],C3); pild([(838,1562.2),(850,1562.2),(850,1569.6),(840.6,1569.6)],C2)
o=(v*(1-m)+t*m).clip(0,255).astype(np.uint8); cv2.imwrite('virselis/DJ_Jay_virselis_B_v4.png',o)
f=cv2.resize(o,(120,213),interpolation=cv2.INTER_AREA); c=cv2.resize(o[240:1680],(720,960),interpolation=cv2.INTER_AREA); s=np.full((960,1960,3),245,np.uint8); s[:,:720]=c; s[20:233,740:860]=f; s[:640,880:1960]=cv2.resize(o[1480:1620,740:976],(1080,640),interpolation=cv2.INTER_CUBIC); cv2.imwrite('an/w.png',s)
