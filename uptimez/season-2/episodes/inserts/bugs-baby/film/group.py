import paths
import numpy as np,cv2,cairo,math
from PIL import Image
from scipy import ndimage as N
COL=dict(MAX=(60,470),RUSH=(500,905),DON=(955,1445),KEVIN=(1500,1860)); BOT=dict(MAX=[18.5,32,45.5,59,72.5],RUSH=[20,34,47,60,72],DON=[21,32.5,43.5,55.5,66],KEVIN=[20,20,20,20,20]); FEET=1020-200
_C={}
def frame_of(w,g): d=(g//2*2)/16; b=int(d)%4; p=d%1; T=BOT[w]; return int(round(T[b]+p*(T[b+1]-T[b])))
import sys; sys.path.insert(0,BB); import lips as LS
def spr(w,f,mo=None):
    if (w,f,mo) in _C: return _C[w,f,mo]
    x0,x1=COL[w]; a=np.array(Image.open(BB+f'grp/{f:03d}.png').convert('RGB')).astype(np.float32); a=LS.relip(a,LS.lenses(a,(1020,250,1290,560),38),mo) if mo is not None else a; a=a[200:1040,x0:x1]; r,g,b=a[...,0],a[...,1],a[...,2]
    al=1-np.clip((g-np.maximum(r,b)-30)/140,0,1); al[al<.05]=0; l,n=N.label(al>.3); z=N.sum(al>.3,l,range(1,n+1)); al*=N.binary_dilation(l==1+int(np.argmax(z)),iterations=2); k=al>.6; ix=N.distance_transform_edt(~k,return_indices=True)[1]
    a[...,1]=np.minimum(g,np.maximum(r,b)+4); a=np.where(k[...,None],a,a[ix[0],ix[1]]); a=np.clip(a*np.array([1.03,1.02,1.06])+3,0,255)
    q=np.dstack([a*al[...,None],al*255])[...,[2,1,0,3]].clip(0,255).astype(np.uint8).copy(); _C[w,f,mo]=(cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,q.shape[1],q.shape[0]),q); return _C[w,f,mo]
def put(c,w,g,x,feet,s,rot=0,dim=0,f=None,patch=None):
    S=spr(w,f or frame_of(w,g),LS.idx(g) if w=='DON' else None); W_=S[0].get_width(); c.save(); c.translate(x,feet); c.rotate(rot); c.scale(s,s); c.set_source_surface(S[0],-W_/2,-FEET); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    if dim: c.set_source_rgba(.10,.10,.35,dim); c.mask_surface(S[0],-W_/2,-FEET)
    if patch: patch(c)
    c.restore()
