src=open('gagai.py').read().split("seq=[")[0]; exec(src)
def mac(**k):
    q=open('gscene.py').read()
    for z in ('put(img,layer(dreba if start else fx),sh=None,rim=False)','put(img,layer(stream),sh=None,rim=False)','if not start: put(img,layer(water),sh=None,rim=False)'): assert q.count(z)==1; q=q.replace(z,'pass')
    ns={}; exec(q,ns); return ns['macro'](**k)
rs=open('ranka.py').read().split("im=macro(")[0].replace("from gscene import *","").replace("; h_=","\nh_="); exec(rs)
V=mac(hand=h_,on=True,start=True)                           # laistytuvas be vandens, eteris dega
m=(cv2.absdiff(V,CON).max(2)>5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); cl=np.zeros((1920,1080+700,3),np.uint8); 
def slide(dx):
    M=np.float32([[1,0,dx],[0,1,-dx*.15]]); mm=cv2.GaussianBlur(cv2.warpAffine(m.astype(np.float32),M,(1080,1920)),(0,0),.7)[...,None]; return mix(CON,cv2.warpAffine(V,M,(1080,1920)),mm)
def pour(u):
    y=int(740+u*620); k=np.zeros((1920,1080,1),np.float32); k[:y]=1; o=mix(V,ON,k); return o
top=lambda i:btn(i)[1]
seq=[(96,330,0),(96,240,0),(96,120,0),(96,0,0),(44,0,0),(46,0,0)]+[(None,0,1,(0,5,-5,3,-2,0,0,0,0,0)[k]) for k in range(10)]+[(None,g,1) for g in (40,110,210,340,500)]
G=[g2(*x) for x in seq]+[CON]*3+[slide(d) for d in (620,470,330,210,115,50,12,0)]+[V]*2+[pour(u) for u in (.2,.5,.8,1.)]+[ON]*2
half=lambda L:np.array([cv2.resize(x,(1080,1920),interpolation=cv2.INTER_AREA) for x in L]); G=half(G); np.save('rw/slam.npy',G); print(len(G),len(G)/24)
cv2.imwrite('an/w.png',np.hstack([cv2.putText(cv2.resize(G[i],(216,384),interpolation=cv2.INTER_AREA),str(i),(4,376),0,.7,(0,0,255),2) for i in (0,2,3,5,7,14,17,20,23,26,28,34,37,len(G)-1)]))
