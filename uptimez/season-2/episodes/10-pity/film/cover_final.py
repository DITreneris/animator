"""E10 cover B, final: clear keys, no stain (cover only; in the film the stain stays, it is Don's own)"""
import sys; src=open('cover_e10.py').read().split("if __name__=='__main__' or True:")[0]; exec(src)
def clean(q):
    """the red spots on the shirt become shirt"""
    q=q.copy(); z=q[...,:3].astype(int); m=(z[...,2]-z[...,1]>70)&(z[...,2]-z[...,0]>60)&(z[...,1]<150)&(z[...,2]>120); m[:570]=False; m[570:586,:243]=False; m[720:]=False; m[:,:150]=False; m[:,263:]=False
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.dilate(m,np.ones((7,7),np.uint8))>0; ink=z.max(2)<95; m&=~ink; m&=~((z[...,2]-z[...,0]>90)&(z[...,1]>=120)); s0=m.copy(); q[m,:3]=(250,250,250); n=(cv2.dilate(s0.astype(np.uint8),np.ones((25,25),np.uint8))>0)&(z[...,1]>95)&(z[...,2]-z[...,1]>6)&~((z[...,1]>165)&(z[...,2]-z[...,0]>45)&(z[...,1]-z[...,0]>12)); n[:585]=False; n[:,259:]=False; q[n&~ink,:3]=(250,250,250); return q
def final(ang,dx,dy,k,words=True):
    global PM; o=PM; PM=clean(PM); kk=globals()['keys']; globals()['keys']=lambda im,*a:im; im=B(False); globals()['keys']=kk; PM=o
    x,y=285+(118-222)*1.22+dx,1215+(597-300)*1.22+dy
    b=kk(np.zeros((H,W,3),np.uint8),x,y,k,ang).astype(np.float32); w=kk(np.full((H,W,3),255,np.uint8),x,y,k,ang).astype(np.float32); a=1-((w-b).mean(2)/255).clip(0,1); t=np.dstack([(b/np.maximum(a,1e-3)[...,None]).clip(0,255),a*255]); im=lay(im,t,1,0,0,0,0,0,ring=5)
    return title(im,[("I EARNED",540,400,184),("THIS.",540,584,184)]) if words else im
if __name__=='__main__':
    F=(-100,-52,10,1.14); r=final(*F); cv2.imwrite('../covers/cover_e10_B.png',r); f=lambda i,w,h:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA)
    S=np.full((1067,1560,3),245,np.uint8); S[:,:600]=f(r,600,1067); S[10:223,620:740]=f(r,120,213); S[240:400,620:740]=f(r[240:1680],120,160); S[420:633,620:740]=f(final(*F,words=False),120,213); S[:1000,760:1560]=cv2.resize(r[1180:1780,20:500],(800,1000),interpolation=cv2.INTER_AREA); cv2.imwrite('../covers/cover_e10_B_checks.jpg',S)
