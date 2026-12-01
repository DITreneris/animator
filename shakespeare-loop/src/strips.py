import numpy as np
from PIL import Image, ImageDraw, ImageFont
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",15)
def fr(c): return Image.open("build/out/f_%03d.png"%c)
# 10 fps strip: every 3rd frame, one bar a row
tw,th=176,313; S=Image.new("RGB",(15*(tw+4)+4,5*(th+22)+4),(14,11,9)); d=ImageDraw.Draw(S)
for k,c in enumerate(range(0,225,3)):
    x=4+(k%15)*(tw+4); y=4+(k//15)*(th+22); S.paste(fr(c).resize((tw,th),Image.LANCZOS),(x,y+18)); d.text((x+2,y),"%03d  %.2fs"%(c,c/30),font=f,fill=(232,200,140))
S.save("build/strip_10fps.jpg",quality=88)
def zoom(cs,box,name,cols,scale=0.5):
    w=int((box[2]-box[0])*scale); h=int((box[3]-box[1])*scale); rows=(len(cs)+cols-1)//cols
    Z=Image.new("RGB",(cols*(w+4)+4,rows*(h+20)+4),(14,11,9)); d=ImageDraw.Draw(Z)
    for k,c in enumerate(cs):
        x=4+(k%cols)*(w+4); y=4+(k//cols)*(h+20); Z.paste(fr(c).crop(box).resize((w,h),Image.LANCZOS),(x,y+18)); d.text((x+2,y),"%03d"%c,font=f,fill=(232,200,140))
    Z.save(name,quality=90)
zoom(list(range(6,26)),(60,300,860,820),"build/zoom_swallow_every_frame.jpg",5,0.5)
zoom(list(range(28,130,6)),(520,560,1000,1320),"build/zoom_glass.jpg",9,0.45)
zoom(list(range(128,184,4)),(300,150,1080,1700),"build/zoom_wake.jpg",7,0.33)
zoom(list(range(176,225,4))+[0],(60,300,860,820),"build/zoom_next_one.jpg",7,0.4)
# numbers: the join against the film's own steps, and what the still wall does
import cv2
sm=[np.asarray(fr(c).resize((266,266),Image.LANCZOS),np.float32) for c in range(225)]
st=[float(np.abs(sm[i+1]-sm[i]).mean()) for i in range(224)]; seam=float(np.abs(sm[224]-sm[0]).mean())
print("steps: median %.2f p80 %.2f max %.2f (at c=%d)   join 224->0: %.2f"%(np.median(st),np.percentile(st,80),max(st),int(np.argmax(st)),seam))
