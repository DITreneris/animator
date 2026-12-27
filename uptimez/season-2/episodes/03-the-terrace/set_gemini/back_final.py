"""E03 7b: the picked napkin take on model again; the hug and the print it leaves on her blouse (proposal)."""
import os,cv2,cairo,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/6_napkin_back/'; R=lambda p:cv2.imread(os.path.join(H,p))
def paste(im,src,P,f=1.):
    m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)],255); m=cv2.GaussianBlur(m,(0,0),f).astype(np.float32)[...,None]/255; return (im*(1-m)+src*m).astype(np.uint8)
def draw(im,fn):
    b=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA).copy(); s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,im.shape[1],im.shape[0]); c=cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); return b[...,:3].copy()
def blob(c,P,col,w=0):
    n=len(P); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); c.new_path(); c.move_to(*m(P[-1],P[0]))
    for i in range(n):
        p=c.get_current_point(); a=P[i]; b=m(P[i],P[(i+1)%n]); c.curve_to((p[0]+2*a[0])/3,(p[1]+2*a[1])/3,(b[0]+2*a[0])/3,(b[1]+2*a[1])/3,*b)
    c.close_path(); c.set_source_rgb(*col); c.fill()
W=(.45,.05,.22)
a=R('6_napkin_back/napkin_small_stain.jpg')
a=paste(a,R('5_spoon/client_wipes_ruby_angry.jpg'),[(150,752),(150,690),(200,650),(300,632),(400,640),(480,700),(488,770),(462,756),(300,757),(175,757)],1.)   # her own fringe
big=[(675,960),(705,945),(735,955),(765,945),(792,965),(786,1005),(794,1040),(780,1058),(768,1035),(758,1078),(744,1078),(736,1040),(722,1100),(708,1100),(702,1048),(688,1062),(676,1035),(660,1005)]
a=draw(a,lambda c:blob(c,big,W)); cv2.imwrite(D+'napkin_picked.png',a)
h=R('6_napkin_back/hug.jpg'); col=tuple(h[668,350][::-1]/255.)
def fr(c):
    c.new_path(); [c.line_to(*p) for p in ((236,734),(250,690),(300,676),(440,676),(486,700),(498,729))]; c.close_path(); c.set_source_rgb(*col); c.fill(); c.move_to(229,741); c.line_to(504,734); c.set_source_rgb(.15,.10,.09); c.set_line_width(7); c.stroke(); c.move_to(238,734); c.curve_to(300,690,430,680,496,728); c.set_line_width(5); c.stroke()
h=draw(h,fr); cv2.imwrite(D+'hug_picked.png',h)
f=draw(a,lambda c:blob(c,[(250,1040),(285,1012),(300,1050),(322,1040),(338,1000),(372,1012),(372,1085),(345,1128),(332,1105),(318,1140),(304,1100),(290,1118),(262,1080)],W))
w=((a.min(2)>205)&(a.max(2).astype(int)-a.min(2)<28)).astype(np.uint8); w=cv2.dilate(w,np.ones((3,3),np.uint8)); k=np.zeros_like(w); k[965:1165,255:365]=1; m=cv2.GaussianBlur((w*k).astype(np.float32),(0,0),.8)[...,None]
cv2.imwrite(D+'print_on_blouse.png',(a*(1-m)+f*m).astype(np.uint8))
