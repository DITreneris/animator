import paths as PT
from kit3 import *
g=cv2.imread(V+'g3/019.png');sk=np.median(g[600:606,336:342].reshape(-1,3),0)
P=np.array([(322,573),(331,578),(341,582),(352,578),(362,568),(365,574),(367.5,590),(348.5,684),(343,684),(321.5,594),(320,578)],float)
m=np.zeros(g.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(P*8)],255,cv2.LINE_AA,3);a=(m/255.)[...,None];g=(g*(1-a)+sk*a).astype(np.uint8)
w=np.median(g[600:640,385:395].reshape(-1,3),0);m[:]=0;cv2.fillPoly(m,[np.int32(np.array([(370.5,592),(392,592),(385,700),(349.5,700)])*8)],255,cv2.LINE_AA,3);a=(m/255.)[...,None];g=(g*(1-a)+w*a).astype(np.uint8)
n=np.zeros_like(m);n[554:558,353:359]=255;g=cv2.inpaint(g,n,3,cv2.INPAINT_TELEA)
top=np.median(g[512:516,335:345].reshape(-1,3),0)                                     # the painted chain goes: skin, chin shadow and both collar lines are drawn clean
for P_,co in(([(299,512.5),(380,512.5),(367.5,590),(347,704),(346,704),(320.5,590)],sk),([(299,512.5),(380,512.5),(378.4,519.5),(301.8,519.5)],top)):
    m[:]=0;cv2.fillPoly(m,[np.int32(np.array(P_)*8)],255,cv2.LINE_AA,3);a=(m/255.)[...,None];g=(g*(1-a)+co*a).astype(np.uint8)
def edges(c):
    c.rectangle(0,511.5,720,400);c.clip();c.set_source_rgb(.155,.115,.10);c.set_line_width(4.7);c.set_line_cap(1);c.set_line_join(1)
    for L_ in(((297.5,506),(317.5,588),(346.3,705)),((381.5,506),(367.6,588),(346.3,705))):
        c.move_to(*L_[0]);[c.line_to(*p) for p in L_[1:]];c.stroke()
g=PR.on(g,edges)
def hairs(c):                                          # five short ones, lighter, inside the collar, never moving
    c.set_source_rgb(.60,.47,.39);c.set_line_width(2.7)
    for x,y,d in((332,590,1),(347,592,-1),(338,606,-1),(350,609,1),(343,624,1)):c.move_to(x,y);c.curve_to(x+d*1.2,y+3,x+d*2.6,y+5.5,x+d*2.8,y+8.5);c.stroke()
g=PR.on(g,lambda c:(c.set_line_cap(1),hairs(c)))
l=lay(key(g,inner=2500),2.75,345,470,520,1010);np.save(PT.W+'cacheHD/client.npy',np.clip(l,0,1).astype(np.float16))
