import cv2,numpy as np
import e03_film_v2 as V
s=V.cam(V.rd(V.G+"6_napkin_back/napkin_picked.png"),760,400,850);h=V.big4(68)
k=cv2.cvtColor(h,cv2.COLOR_BGR2HSV).astype(int);box=np.zeros((1920,1080),bool);box[820:960,300:408]=True
w=box&((k[...,0]>160)|(k[...,0]<8))&(k[...,1]>90)&(k[...,2]>50)
w&=V.XX>335-(V.YY-790)*25/145+6
w=cv2.morphologyEx(cv2.dilate(w.astype(np.uint8),np.ones((13,13),np.uint8)),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(bool)&box&(V.XX>335-(V.YY-790)*25/145+9)
gold=(k[...,0]>=12)&(k[...,0]<=30)&(k[...,1]>120)
h[w&~gold]=(250,250,250)
q=np.float32([(150,316),(182,322),(238,324),(256,314),(272,350),(283,398),(274,436),(262,450),(212,452),(160,461),(132,468),(140,420),(146,360)])*1.5+(0,300)
o=V.mix(s,h,V.poly(tuple(map(tuple,q.tolist())),4));cv2.imwrite('/home/claude/ag/out/e03/gemini_video/e03_start_napkin_hug.png',o);cv2.imwrite('/tmp/e3v2/q.jpg',o[640:1200,120:1000])
cv2.fillPoly(o,[np.int32([(309,892),(334,850),(338,870),(330,945),(317,944),(322,905)])],(250,250,250))
def f(c):
    for w_,col in ((9,V.INK),(5,(.86,.66,.16))): c.move_to(335,781); c.curve_to(334,850,325,905,309,944); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
b=o.copy(); o=V.draw(o,f); o[930:]=b[930:]; cv2.imwrite('/home/claude/ag/out/e03/gemini_video/e03_start_napkin_hug.png',o); cv2.imwrite('/tmp/e3v2/q.jpg',o[740:1020,180:460])
