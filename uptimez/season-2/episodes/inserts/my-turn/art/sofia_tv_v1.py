import sys; sys.path.insert(0,'.')
from cover_bug_v2 import *
s,x,y=3.1,260,470
im=rays('#8E1F50','#B02C66',(520,900));im=halo(im,(520,900),820,(1.,.50,.45),.42)
P=dict(S3.SING,mouth=('line',7,0,0,0,0)); l=sof(P,((.5,.05),(.5,.05)),s,x,y);cx=2*x;my=(y+32.6*s)*2
e=np.zeros((1920,1080),np.uint8);cv2.ellipse(e,(cx,int(my)),(90,40),0,0,360,255,-1,cv2.LINE_AA);e=cv2.GaussianBlur(e,(0,0),2).astype(np.float32)[...,None]/255;sk=np.median(l[int(my)+42:int(my)+56,cx-20:cx+20].reshape(-1,4),0);l=l*(1-e)+sk*e
print(list(lips2.SH)); k='A' if 'A' in lips2.SH else list(lips2.SH)[1]
l[...,:3]=M.cdraw(l[...,:3],lambda c:lips2.draw(c,cx,my+20,1.15,lips2.SH['O'],False)); im=np.clip(M.over(im,l),0,1);Image.fromarray((im*255+.5).astype(np.uint8)).save('/tmp/mt/sofia_tv.png')
q=np.dstack([l[...,:3]/np.maximum(l[...,3:],1e-3) if l[...,:3].max()<=1.001 and False else l[...,:3],l[...,3:]]); q=(np.clip(q,0,1)*255+.5).astype(np.uint8); Image.fromarray(q,'RGBA').save('/tmp/mt/sofia_layer.png')
r=rays('#8E1F50','#B02C66',(540,560)); Image.fromarray((np.clip(halo(r,(540,560),700,(1.,.50,.45),.42),0,1)*255).astype(np.uint8)).save('/tmp/mt/sofia_rays.png')
