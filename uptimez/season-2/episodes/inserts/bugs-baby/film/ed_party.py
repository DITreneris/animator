import paths
import sys; import gags as GA; from gags import *; import stk
# KEVIN: his head in the air as a sticker (296..303), then the gag goes on from the same place
_ro,_sp,_cf=GA.room,GA.speaker,GA.confetti
def kev_layer(i):
    n=lambda *a,**k:None; GA.room=GA.speaker=GA.confetti=n; sv=cairo.Context.stroke
    d=i; S=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH)
    f=GA.gkev; a=None
    src=GA._src
    exec(src,GA.__dict__); L=GA.gkevL(i); GA.room,GA.speaker,GA.confetti=_ro,_sp,_cf; return L
import inspect
s=inspect.getsource(GA.gkev).replace('def gkev(i)','def gkevL(i)').replace('if 0<q<1:','if 0:').replace("[...,2::-1].copy()","[...,[2,1,0,3]].astype(np.float32).copy()"); GA._src=s
KL=None
def fr(g):
    global KL
    if g<296: return GA.gkev(g-288)
    if g<304:
        if KL is None: L=kev_layer(8); a_=cv2.morphologyEx(L[...,3],cv2.MORPH_OPEN,cv2.getStructuringElement(2,(17,17))); L=L*np.clip(cv2.dilate(a_,cv2.getStructuringElement(2,(5,5)))/200,0,1)[...,None]; from scipy import ndimage as N; l,n=N.label(L[...,3]>60); z=N.sum(L[...,3]>60,l,range(1,n+1)); L=L*N.binary_dilation(np.isin(l,1+np.where(z>5000)[0]),iterations=2)[...,None]; KL=cv2.warpAffine(L,np.float32([[.84,0,86],[0,.84,190]]),(VW,VH))
        return stk.sticker(KL,g-296,('f03a7d','ff5c96','ffe3ee'),900)
    return GA.gkev(g-296)
if __name__=='__main__':
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,640)); [w.paste(Image.fromarray(fr(g)).resize((360,640)),(q*360,0)) for q,g in enumerate((290,295,296,302,304,312))]; w.save('view/ek.png')
    else: [Image.fromarray(fr(g)).save(f'pov/cut/{g:03d}.png',compress_level=1) for g in range(296,320)]
