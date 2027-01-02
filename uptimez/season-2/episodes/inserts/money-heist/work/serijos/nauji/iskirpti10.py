"""Mr. Mustard's two sheets of 2 Jan 12:12 (magenta) cut out: mj_1-8 (light switch, walk left 6-8), mr_1-8 (door handle, walk right 3). python3 iskirpti10.py"""
import numpy as np, json
from PIL import Image
from scipy import ndimage as N
J={}
for src,p in (("src/mustard_jungiklis_8.jpg","mj"),("src/mustard_rankena_8.jpg","mr")):
    im=np.array(Image.open(src).convert("RGB")).astype(float); H,W=im.shape[:2]; print(src,W,H)
    k=np.minimum(im[...,0],im[...,2])-im[...,1]; al=np.clip((170-N.gaussian_filter(k,.6))/110,0,1)
    lab,n=N.label(N.binary_dilation(al>.5,iterations=4)); big=[(q,s) for q,s in enumerate(N.sum(al>.5,lab,range(1,n+1)),1) if s>1500]
    cells={}
    for q,s in big:
        cy,cx=N.center_of_mass(lab==q); cells.setdefault(int(cy/(H/2))*4+int(cx/(W/4)),[]).append(q)
    for c in sorted(cells):
        m=N.binary_dilation(np.isin(lab,cells[c]),iterations=1); a=al*m; o=im.copy(); sp=np.clip(np.minimum(o[...,0],o[...,2])-o[...,1]-60,0,None)*(a<.98); o[...,0]-=sp; o[...,2]-=sp
        ys,xs=np.where(a>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        Image.fromarray(np.dstack([o,a*255])[y0:y1,x0:x1].clip(0,255).astype("uint8"),"RGBA").save(f"{p}_{c+1}.png"); J[f"{p}_{c+1}"]=[int(v) for v in (x0,y0,x1,y1)]
json.dump(J,open("mustard2.json","w"))
L=[Image.open(f"{k}.png") for k in J]; S=Image.new("RGB",(8*300,2*380),(40,60,110))
for i,a in enumerate(L): a.thumbnail((290,370)); S.paste(a,((i%8)*300,(i//8)*380),a)
S.save("/tmp/z2/mu.png")
