import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F='../../fonts/'
src=Image.open('../sources/valsas_0001.png').convert('RGB')          # 4320x7680
base=np.asarray(src.resize((1080,1920),Image.LANCZOS)).astype(float)
S=4
PX0,PY0,PW=9,429,1062           # picture window in the original layout (1080 scale)
K=1.13; TOP=345; NH=int(round(PW*K))   # 1200
def picture(frame_img):
    pic=frame_img.crop((PX0*S,PY0*S,(PX0+PW)*S,(PY0+PW)*S)).resize((NH,NH),Image.LANCZOS)
    c=(NH-PW)//2
    return pic.crop((c,0,c+PW,NH))
canvas=base.copy()
# erase the top diamond (rows 248-322, x 340-740) with texture copied from the side of the same rows
for y in range(244,330):
    canvas[y,330:750]=np.concatenate([base[y,240:330]]*5,0)[:420]
# bottom band: original rows from TOP+NH .. 1920 stay where they are
out=np.zeros_like(base); out[:]=canvas
GOLD=np.array([206,158,92.])
def age_gold(arr,y0,y1):
    reg=arr[y0:y1]; g=(reg[...,0]>110)&(reg[...,0]-reg[...,2]>45)
    rng=np.random.default_rng(3)
    n=np.asarray(Image.fromarray((rng.random(reg.shape[:2])*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.5))).astype(float)/255
    k=0.86+0.22*n[...,None]+rng.normal(0,0.03,reg.shape[:2])[...,None]
    reg[g]=np.clip(reg[g]*k[g],0,255)
def title(img,font,small,big,track_s,track_b,ys,yb):
    d=ImageDraw.Draw(img)
    def sp(text,f,track,ytop):
        ws=[d.textlength(c,font=f) for c in text]; W=sum(ws)+track*(len(text)-1); x=540-W/2
        asc=f.getbbox('M')[1]
        for c,w in zip(text,ws): d.text((x,ytop-asc),c,font=f,fill=tuple(GOLD.astype(int))); x+=w+track
        return W
    fs=ImageFont.truetype(F+font,small); fb=ImageFont.truetype(F+font,big)
    return sp('EVERY NIGHT AT',fs,track_s,ys), sp('MIDNIGHT',fb,track_b,yb)
def compose(frame_img,font,small,big,ts,tb,ys,yb):
    o=Image.fromarray(np.clip(out,0,255).astype('uint8'))
    title(o,font,small,big,ts,tb,ys,yb)
    a=np.asarray(o).astype(float); age_gold(a,0,TOP); age_gold(a,TOP+NH,1920); o=Image.fromarray(a.astype('uint8'))
    o.paste(picture(frame_img),(PX0,TOP))
    d=ImageDraw.Draw(o); g=tuple(GOLD.astype(int))
    d.rectangle([PX0-2,TOP-2,PX0+PW+1,TOP+NH+1],outline=g,width=2)
    return o
if __name__=='__main__':
    A=compose(src,'Cinzel.ttf',30,92,10,10,238,262); A.save('cinzel.png')
    B=compose(src,'Limelight.ttf',28,84,8,6,238,264); B.save('limelight.png')
    for n,im in (('cinzel',A),('limelight',B)): print(n,im.size)
