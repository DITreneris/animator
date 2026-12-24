import numpy as np, json
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
sheets=[('89ca45cf-image.png','myai','bold',['R1','R2','R3','R4']),('43ecea36-image.png','hoody','bold',['H13','H14','H15','H16']),
 ('f2d01a69-image.jpg','hoody','fine',['H1','H2','H3','H4']),('ae860b2a-image.jpg','myai','fine',['R1','R2','R3','R4']),
 ('98b7cf8a-image.png','hoody','bold',['H9','H10','H11','H12']),('e4119cd7-image.png','myai','bold',['R5','R6','R7','R8']),
 ('92f1f32d-image.png','hoody','bold',['H5','H6','H7','H8'])]
out=[]
for f,who,style,labs in sheets:
    img=Image.open('src/'+f).convert('RGB'); im=np.array(img).astype(int); H,W,_=im.shape
    bgc=np.median(np.concatenate([im[:8].reshape(-1,3),im[-8:].reshape(-1,3),im[:,:8].reshape(-1,3),im[:,-8:].reshape(-1,3)]),0)
    d=np.sqrt(((im-bgc)**2).sum(2)); tol=22 if f.endswith('jpg') else 14
    lab,_=ndi.label(d<tol); border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    # enclosed pockets of pure background (between fingers)
    lab2,n2=ndi.label(d<6)
    sizes=ndi.sum(np.ones_like(d),lab2,range(1,n2+1))
    for k,s in enumerate(sizes,1):
        if s>150: bg|=(lab2==k)
    fg=~bg
    for q,name in enumerate(labs):
        r,c=q//2,q%2; y0,y1=r*H//2,(r+1)*H//2; x0,x1=c*W//2,(c+1)*W//2
        m=fg[y0:y1,x0:x1].copy(); qh=y1-y0
        cl,n=ndi.label(m); keep=np.zeros_like(m)
        for k,sl in enumerate(ndi.find_objects(cl),1):
            if sl is None: continue
            top,h=sl[0].start,sl[0].stop-sl[0].start; area=(cl[sl]==k).sum()
            if top>.72*qh and h<.14*qh: continue      # the label
            if sl[0].stop<.12*qh and h<.1*qh: continue   # the label of the pose above
            if area<60: continue
            keep|=(cl==k)
        ys,xs=np.where(keep)
        if len(ys)==0: continue
        bb=(xs.min()-6,ys.min()-6,xs.max()+7,ys.max()+7)
        a=Image.fromarray((keep*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))
        rgba=img.crop((x0,y0,x1,y1)).convert('RGBA'); rgba.putalpha(a)
        rgba=rgba.crop(bb)
        fn=f'{who}_{name}_{style}.png'; rgba.save('out/'+fn)
        out.append(dict(file=fn,who=who,pose=name,style=style,src=f,size=rgba.size))
json.dump(out,open('out/index.json','w'),indent=1)
print(len(out))
