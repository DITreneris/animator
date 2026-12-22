"""Cut a Gemini hand sheet laid out as a grid (cols x rows) into one transparent PNG per pose."""
import numpy as np, json, sys
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def cut(path, who, style, labels, cols, rows, outdir):
    img=Image.open(path).convert('RGB'); im=np.array(img).astype(int); H,W,_=im.shape
    bgc=np.median(np.concatenate([im[:8].reshape(-1,3),im[-8:].reshape(-1,3),im[:,:8].reshape(-1,3),im[:,-8:].reshape(-1,3)]),0)
    d=np.sqrt(((im-bgc)**2).sum(2)); tol=22 if path.endswith('jpg') else 16
    lab,_=ndi.label(d<tol); border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    lab2,n2=ndi.label(d<6); sizes=ndi.sum(np.ones_like(d),lab2,range(1,n2+1))
    for k,s in enumerate(sizes,1):
        if s>150: bg|=(lab2==k)
    fg=~bg; out=[]
    for q,name in enumerate(labels):
        r,c=q//cols,q%cols; y0,y1=r*H//rows,(r+1)*H//rows; x0,x1=c*W//cols,(c+1)*W//cols
        m=fg[y0:y1,x0:x1]; qh=y1-y0; cl,n=ndi.label(m); keep=np.zeros_like(m)
        for k,sl in enumerate(ndi.find_objects(cl),1):
            if sl is None: continue
            top,h=sl[0].start,sl[0].stop-sl[0].start; area=(cl[sl]==k).sum()
            if top>.70*qh and h<.16*qh: continue
            if sl[0].stop<.12*qh and h<.1*qh: continue
            if area<60: continue
            w=sl[1].stop-sl[1].start
            if (sl[1].start<=1 or sl[1].stop>=m.shape[1]-1) and w<.08*m.shape[1]: continue   # a sliver of the next pose
            keep|=(cl==k)
        ys,xs=np.where(keep)
        if not len(ys): continue
        bb=(xs.min()-6,ys.min()-6,xs.max()+7,ys.max()+7)
        a=Image.fromarray((keep*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))
        rgba=img.crop((x0,y0,x1,y1)).convert('RGBA'); rgba.putalpha(a); rgba=rgba.crop(bb)
        fn=f'{who}_{name}_{style}.png'; rgba.save(f'{outdir}/{fn}'); out.append(dict(file=fn,who=who,pose=name,style=style,size=rgba.size))
    return out
if __name__=='__main__':
    print(cut(*sys.argv[1:4], sys.argv[4].split(','), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]))
# After cutting, pieces under 12 % of a pose's largest part (slivers of the neighbouring pose) were removed.
