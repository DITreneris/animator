"""green sheets -> cut-outs.  python3 surink2.py cain|pam|suzan"""
import cv2,glob,sys,numpy as np
g=lambda b:cv2.imread(glob.glob('/tmp/claude-tool-results/*/*%s*.jpg'%b)[0])
def sheet(a,b): a,b=g(a),g(b); S=np.zeros((1024,1024,3),np.uint8); S[:732]=a[:,:1024]; S[620:]=b[108:512,:1024]; return S
def cut(S,name,rows,cols,inset=0):
    f=S.astype(np.float32); B,G,R=f[...,0],f[...,1],f[...,2]; bg=np.median(f.reshape(-1,3),0); ref=bg[1]-max(bg[0],bg[2]); ex=G-np.maximum(B,R); al=1-np.clip((ex-.12*ref)/(.62*ref),0,1); h,w=S.shape[:2]; a=al[...,None]
    c=np.clip((f-bg*(1-a))/np.maximum(a,.12),0,255); c[...,1]=np.where(al<.98,np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])),c[...,1]); H,W=h//rows,w//cols
    m=(al>.5).astype(np.uint8); n,l,s,ce=cv2.connectedComponentsWithStats(m); own={}
    for i in range(1,n):
        if s[i,4]<25: continue
        k=(min(int(ce[i][1]//H),rows-1),min(int(ce[i][0]//W),cols-1)); own.setdefault(k,[]).append(i)
    for (r,q),L in sorted(own.items()):
        mm=cv2.dilate(np.isin(l,L).astype(np.uint8),np.ones((3,3),np.uint8)); x,y,ww,hh=cv2.boundingRect(mm); p=np.dstack([c,al*255*mm])[y:y+hh,x:x+ww].astype(np.uint8); cv2.imwrite('poz/%s_%02d.png'%(name,r*cols+q+1),p)
    t=np.full((rows*260,cols*260,3),(200,90,200),np.uint8)
    for (r,q) in own: p=cv2.imread('poz/%s_%02d.png'%(name,r*cols+q+1),-1); k=min(1,255/max(p.shape[:2])); p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); A=p[...,3:]/255.; z=t[r*260:r*260+p.shape[0],q*260:q*260+p.shape[1]]; z[:]=z*(1-A)+p[...,:3]*A
    cv2.imwrite('chk_%s.png'%name,t); print(name,len(own))
if 'cain' in sys.argv: S=sheet('jda3my','ccjjn1'); cv2.imwrite('Cain_16_pozu.png',S); cut(S,'cain',4,4)
if 'pam' in sys.argv: S=sheet('24jjsn','23mqky'); cv2.imwrite('Pam_16_pozu.png',S); cut(S,'pam',4,4)
if 'suzan' in sys.argv: S=g(sys.argv[-1])[:,:1300]; S=S[:int(np.where(S.sum(2).mean(1)>30)[0].max())-1]; cv2.imwrite('Suzan_8_pozos.png',S); cut(S,'suzan',2,4)
