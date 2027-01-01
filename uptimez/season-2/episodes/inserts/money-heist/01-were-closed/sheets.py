"""Tomas's nine green sheets (31 Dec 18:23): cell(name,n) = pose n, keyed, premultiplied float, in its own cell (all cells of a sheet share one scale)"""
import cv2,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))+"/lapai/"; G={"dad8":(4,2)}; _={}
def cell(name,n,pad=.10,solo=True):
    k=(name,n)
    if k in _: return _[k]
    im=cv2.imread(D+name+".jpg"); h,w=im.shape[:2]; c,r=G.get(name,(4,4)); cw,ch=w/c,h/r; j,i=(n-1)%c,(n-1)//c; px=int(cw*pad); x0,y0=int(round(j*cw)),int(round(i*ch)); a=cv2.copyMakeBorder(im,0,0,px,px,cv2.BORDER_REPLICATE)[y0:int(round((i+1)*ch)),x0:x0+int(cw)+2*px].astype(np.float32)
    b,g,rr=cv2.GaussianBlur(a[...,0],(0,0),.7),cv2.GaussianBlur(a[...,1],(0,0),.7),cv2.GaussianBlur(a[...,2],(0,0),.7); e=g-np.maximum(b,rr); al=1-np.clip((e-12)/(34 if name!="dad8" else 60),0,1)
    if solo:                                                       # what leans in from the neighbours goes
        q,l,s,ce=cv2.connectedComponentsWithStats((al>.4).astype(np.uint8)); keep=[t for t in range(1,q) if px*.9<ce[t][0]<a.shape[1]-px*.9 and s[t,4]>25]; al*=cv2.dilate(np.isin(l,keep).astype(np.uint8),np.ones((5,5),np.uint8))
    a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+3); o=np.dstack([a*al[...,None],al]).astype(np.float32); _[k]=o; return o
if __name__=="__main__":
    for n in ("durys","langas","virve","virve_sonas","reakcijos","lipa_langas","krenta","dad16","dad8"):
        im=cv2.imread(D+n+".jpg"); c,r=G.get(n,(4,4)); T=[]
        for k in range(1,c*r+1): p=cell(n,k); bg=np.full(p.shape[:2]+(3,),(70,40,110),np.float32); T.append(cv2.resize((bg*(1-p[...,3:])+p[...,:3]).astype(np.uint8),(290,240 if r==4 else 325)))
        print(n,im.shape); cv2.imwrite("/dev/shm/l_%s.png"%n,np.vstack([np.hstack(T[i:i+c]) for i in range(0,c*r,c)]))
