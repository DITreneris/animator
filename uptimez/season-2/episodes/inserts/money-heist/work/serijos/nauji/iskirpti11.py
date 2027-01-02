"""Cain falls and lands, two sheets of 2 Jan 12:16 (green): cbA_1-8, cbB_1-8. Left arm of the picture blue in all but A8, B8."""
import numpy as np, json
from PIL import Image
from scipy import ndimage as N
J={}
for src,p in (("src/cain_bang_A.jpg","cbA"),("src/cain_bang_B.jpg","cbB")):
    im=np.array(Image.open(src).convert("RGB")).astype(float); H,W=im.shape[:2]; print(src,W,H)
    k=im[...,1]-np.maximum(im[...,0],im[...,2]); al=np.clip((85-N.gaussian_filter(k,.6))/60,0,1)
    lab,n=N.label(N.binary_dilation(al>.5,iterations=4)); big=[(q,s) for q,s in enumerate(N.sum(al>.5,lab,range(1,n+1)),1) if s>1500]
    cells={}
    for q,s in big:
        cy,cx=N.center_of_mass(lab==q); cells.setdefault(int(cy/(H/2))*4+int(cx/(W/4)),[]).append(q)
    for c in sorted(cells):
        m=N.binary_dilation(np.isin(lab,cells[c]),iterations=1); a=al*m; o=im.copy(); o[...,1]=np.minimum(o[...,1],np.maximum(o[...,0],o[...,2])+6)
        ys,xs=np.where(a>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        Image.fromarray(np.dstack([o,a*255])[y0:y1,x0:x1].clip(0,255).astype("uint8"),"RGBA").save(f"{p}_{c+1}.png"); J[f"{p}_{c+1}"]=[int(v) for v in (x0,y0,x1,y1)]
json.dump(J,open("cain_bang.json","w"))
L=[Image.open(f"{k}.png") for k in J]; S=Image.new("RGB",(8*300,2*380),(40,60,110))
for i,a in enumerate(L): a.thumbnail((290,370)); S.paste(a,((i%8)*300,(i//8)*380),a)
S.save("/tmp/z2/cb.png")
