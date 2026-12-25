"""Cuts the library cells (uptimez pic_hands, read only) into transparent PNGs, upscaled x5."""
import payday_paths as PTH
import cv2,numpy as np,json
B=PTH.PIC
UP=5
def cell(sheet,r,c,n=4,top=0,m=4):
    im=cv2.imread(B+sheet);H,W=im.shape[:2];h=(H-top)/n;w=W/n
    a=im[int(top+r*h)+m:int(top+(r+1)*h)-m,int(c*w)+m:int((c+1)*w)-m]
    a=cv2.resize(a,None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC);a=cv2.bilateralFilter(a,9,28,7)
    b=cv2.GaussianBlur(a,(0,0),4);return np.clip(a.astype(np.float32)*1.9-b.astype(np.float32)*.9,0,255).astype(np.uint8)
def key(a,tol=16):
    """background off by flood fill from the borders"""
    h,w=a.shape[:2];lab=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(int)
    bg=np.median(np.concatenate([lab[8:40,8:60].reshape(-1,3),lab[8:40,-60:-8].reshape(-1,3)]),0)
    near=(np.abs(lab-bg).max(2)<tol).astype(np.uint8);n,l=cv2.connectedComponents(near);keep=set(np.unique(np.concatenate([l[2],l[:,2],l[:,-3],l[-3]])))-{0}
    return l,near,keep
def rgba(a,m):
    m=cv2.GaussianBlur(m.astype(np.uint8)*255,(0,0),1.6);m=np.clip((m.astype(int)-90)*2.2,0,255).astype(np.uint8);return np.dstack([a,m])
def figure(a,tol=16):
    l,near,keep=key(a,tol);bg=np.isin(l,list(keep));return ~cv2.dilate(bg.astype(np.uint8),np.ones((3,3))).astype(bool)
def skin(a,box,lo,hi,grow=9):
    """the hand inside a box: skin colour, its creases, its outline"""
    x0,y0,x1,y1=[int(v*UP) for v in box];lab=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);m=cv2.inRange(lab,np.array(lo),np.array(hi));k=np.zeros_like(m);k[y0:y1,x0:x1]=m[y0:y1,x0:x1]
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)));n,l,st,_=cv2.connectedComponentsWithStats(k);i=1+np.argmax(st[1:,4]);k=(l==i).astype(np.uint8)
    return cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,2*grow+1))).astype(bool)
if __name__=='__main__':
    L1,L2='library_v1/','library_v2/'
    J={'f1':('father_gemini/'+L1+'father_library_C_personal.png',0,0),'f2':('father_gemini/'+L1+'father_library_C_personal.png',0,1),
       's7':('client_gemini/'+L2+'client_library_S_signing.png',1,2),'s15':('client_gemini/'+L2+'client_library_S_signing.png',3,2),'s16':('client_gemini/'+L2+'client_library_S_signing.png',3,3),'d16c':('client_gemini/'+L1+'client_library_D_basic.png',3,3),
       'd15':('don_gemini/'+L1+'don_library_D_basic.png',3,2),'d8':('don_gemini/'+L1+'don_library_D_basic.png',1,3),'d1':('don_gemini/'+L1+'don_library_D_basic.png',0,0),
       'r8':('robot_gemini/'+L1+'robot_library_D_basic.png',1,3),'r9':('robot_gemini/'+L1+'robot_library_D_basic.png',2,0),'r6':('robot_gemini/'+L1+'robot_library_D_basic.png',1,1)}
    from PIL import Image
    S=np.full((3*620,4*620,3),255,np.uint8)
    for i,(n,(s,r,c)) in enumerate(J.items()):
        a=cell(s,r,c);cv2.imwrite(PTH.OUT+f'/gem/{n}_raw.png',a);f=figure(a);o=rgba(a,f);cv2.imwrite(PTH.OUT+f'/gem/{n}.png',o)
        t=(a*(o[...,3:]/255.)+np.array([200,60,255])*(1-o[...,3:]/255.)).astype(np.uint8);t=cv2.resize(t,(610,610),interpolation=cv2.INTER_AREA);
        for g in range(0,10):cv2.putText(t,str(int(g*a.shape[1]/UP/10)),(g*61,10),0,.35,(0,0,0));cv2.putText(t,str(int(g*a.shape[0]/UP/10)),(0,g*61+10),0,.35,(0,0,0))
        S[i//4*620:i//4*620+610,i%4*620:i%4*620+610]=t;print(n,a.shape)
    cv2.imwrite(PTH.OUT+'/gem/sheet.png',S)
