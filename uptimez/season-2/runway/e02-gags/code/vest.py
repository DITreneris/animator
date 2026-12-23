import cv2,numpy as np,cairo
OUT='/home/claude/E02-gagai/kadrai/'
def sm(c,p):                                             # a smooth line through the points
    for i in range(len(p)-1):
        a=p[max(i-1,0)];b=p[i];d=p[i+1];e=p[min(i+2,len(p)-1)]
        c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
L=[(903,1208),(921,1248),(948,1294),(977,1343),(998,1380),(1011,1402)]
B=[(1035,1419),(1054,1398),(1081,1408)]
R=[(1081,1408),(1069,1360),(1046,1300),(1019,1240),(996,1184)]
V=[(991,1196),(986,1232),(983,1268),(955,1256),(925,1232),(905,1211)]
INK=(.075,.05,.045)
def go(im):
    h,w=im.shape[:2]; a=np.dstack([im,np.full((h,w),255,np.uint8)]).copy(); s=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); c.set_line_join(1)
    wh=tuple(np.median(im[1225:1240,972:984].reshape(-1,3),0)[::-1]/255.)
    def body():
        c.move_to(*L[0]); sm(c,L); [c.line_to(*q) for q in B]; sm(c,R); [c.line_to(*q) for q in V]; c.close_path()
    body(); c.set_source_rgb(*wh); c.fill()
    c.save(); body(); c.clip(); c.move_to(*L[0]); sm(c,L); c.set_source_rgb(.74,.79,.87); c.set_line_width(20); c.stroke(); c.restore()
    c.set_source_rgb(*INK)
    c.set_line_width(4.6); P=[(944,1200),(966,1240),(990,1284),(1016,1332),(1038,1372),(1054,1398)]; c.move_to(*P[0]); sm(c,P); c.stroke()
    c.set_line_width(6); c.move_to(*L[0]); sm(c,L); c.stroke(); c.move_to(*R[0]); sm(c,R); c.stroke(); c.move_to(*L[-1]); [c.line_to(*q) for q in B]; c.stroke()
    s.flush(); return a[...,:3].copy()
r=[]
for n in (3,4):
    o=go(cv2.imread('k%d.png'%n)); cv2.imwrite('k%dv.png'%n,o); f=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA); cv2.imwrite(OUT+'29-%d_kept_v2.png'%n,f); r.append(f)
cv2.imwrite('v.jpg',np.hstack([cv2.resize(cv2.imread('k3v.png')[1000:1480,640:1300],None,fx=1.6,fy=1.6)]+[cv2.resize(i[480:1360],(662,540)) for i in ()])); cv2.imwrite('w.jpg',np.hstack([i[500:1360] for i in r]))
