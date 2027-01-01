import sys,cv2,numpy as np
from sheets import cell
import run_v1 as R
from PIL import Image,ImageDraw,ImageFont
import glob
ft=ImageFont.truetype([x for x in glob.glob("/usr/share/fonts/**/*.ttf",recursive=True) if "LiberationSans-Bold.ttf" in x][0],40)
B=Image.new("RGB",(2400,1560),(60,151,87)); d=ImageDraw.Draw(B)
def put(q,x,y,h):
    q=q.astype(np.float32).copy()
    if q[...,3].max()>1.5: q[...,:3]*=q[...,3:]/255; q[...,3]/=255
    a=q[...,3]>.5; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; q=q[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; k=h/q.shape[0]; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=np.clip(q[...,3:],0,1); bg=np.float32((87,151,60)); im=np.clip(q[...,:3]+bg*(1-a),0,255).astype(np.uint8); B.paste(Image.fromarray(im[...,::-1]),(int(x-q.shape[1]/2),int(y-h)))
d.text((40,20),"THE MAN: face, hair, suit, line, colours",font=ft,fill="white"); d.text((40,800),"THE SAME MAN FROM BEHIND (suit and hair from the back)",font=ft,fill="white")
for i,n in enumerate((10,12,13,9)): put(cell("durys",n),330+i*590,770,660)
for i,n in enumerate((32,64,31)): put(R.run(n),420+i*780,1530,640)
B.save("uzsakymai/Pavyzdys_6_durys.png")
