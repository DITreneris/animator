import cv2,numpy as np
im=cv2.imread('g2_raw.jpg').astype(float); b,g,r=[im[...,i] for i in range(3)]; mx=np.maximum(r,b)
a=np.clip(1-(g-mx-20)/110,0,1); o=im.copy(); o[...,1]=np.where(a<1,np.minimum(g,mx),g)
n,l,s,_=cv2.connectedComponentsWithStats((a>.4).astype(np.uint8)); big=sorted([i for i in range(1,n) if s[i,4]>20000],key=lambda i:s[i,0]); print([tuple(s[i]) for i in big])
for i,nm in zip(big,('points','sneak','coin','palm')):
    m=cv2.dilate((l==i).astype(np.uint8),np.ones((5,5))); x,y,w,h,_=s[i]; sl=(slice(max(y-6,0),y+h+6),slice(max(x-6,0),x+w+6))
    cv2.imwrite('don_%s.png'%nm,np.dstack([o,a*m*255])[sl].clip(0,255).astype(np.uint8))
