import cv2,numpy as np
from stills import greenkey
for f in ('g4_a.png','g4_b.png'):
    q=cv2.imread(f); print(f,q.shape)
q=cv2.imread('g4_a.png'); k=greenkey(q,18); a=(k[...,3]>110).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(a); ids=sorted([i for i in range(1,n) if s[i,4]>20000],key=lambda i:s[i,0]); print([tuple(s[i]) for i in ids])
for i,nm in zip(ids,('drive','hail','hey','climb')):
    m=cv2.dilate((l==i).astype(np.uint8),np.ones((5,5))); o=k.copy(); o[...,3]*=m; x,y,w,h=s[i][:4]; o=o[y-4:y+h+4,max(x-4,0):x+w+4]; cv2.imwrite('g4c_%s.png'%nm,o.clip(0,255).astype(np.uint8)); print(nm,x-4,y-4,o.shape)
g=cv2.imread('g1_1920.png')[500:700,660:860]; cv2.imwrite('v1.png',cv2.resize(g,None,fx=4,fy=4))
