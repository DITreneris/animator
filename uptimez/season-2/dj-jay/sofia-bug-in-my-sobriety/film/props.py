"""our own flat props: the desk fan, the stage lamp, the old TV. One ink, flat colours, one shade."""
import cairo,math,numpy as np,cv2
from costume import H
INKB=H('#231815')
def on(im,draw):                                       # draw on a BGR picture
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy();h,w=im.shape[:2]
    q=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,w,h,w*4);c=cairo.Context(q);c.set_line_join(1);c.set_line_cap(1);draw(c);q.flush();return a[...,:3].copy()
def fs(c,col,lw=12):c.set_source_rgb(*H(col));c.fill_preserve();c.set_source_rgb(*INKB);c.set_line_width(lw);c.stroke()
def ell(c,x,y,rx,ry):c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*math.pi);c.restore()
def poly(c,P):c.new_path();[c.line_to(*p) for p in P];c.close_path()
def fan(c,x,y,rx,ry,mx,st,turn=.3,lw=12):              # cage centre and radii, the motor's back end, the stand (x0,x1,top,bottom)
    a,b,t,u=st;poly(c,[(a+10,t),(b-10,t),(b,u),(a,u)]);fs(c,'#4B4753',lw)
    c.new_path();r=ry*.36;c.arc(mx+r*.7,y,r,math.pi/2,1.5*math.pi);c.line_to(x-rx*.3,y-r*.8);c.line_to(x-rx*.3,y+r*.8);c.close_path();fs(c,'#5B5666',lw)
    ell(c,x-rx*.16,y,rx,ry);fs(c,'#8B8798',lw)
    ell(c,x,y,rx,ry);fs(c,'#CFCBDA',lw)
    c.save();ell(c,x,y,rx,ry);c.clip()
    for i in range(3):
        g=turn+i*2*math.pi/3;c.save();c.translate(x,y);c.scale(rx/100,ry/100);c.rotate(g);c.new_path();c.move_to(8,-8);c.curve_to(30,-52,84,-46,82,-6);c.curve_to(78,20,36,20,8,8);c.close_path();c.restore();fs(c,'#8D86A6',lw*.7)
    c.restore();c.set_source_rgb(*INKB);c.set_line_width(lw*.5)
    for i in range(9):g=i*2*math.pi/9+.12;c.move_to(x+rx*.2*math.cos(g),y+ry*.2*math.sin(g));c.line_to(x+rx*math.cos(g),y+ry*math.sin(g));c.stroke()
    ell(c,x,y,rx*.60,ry*.60);c.stroke();ell(c,x,y,rx*.24,ry*.24);fs(c,'#4B4753',lw)
def switch(c,x,y,r,lw=9):ell(c,x,y,r*1.5,r);fs(c,'#E0262B',lw)
def lamp(c,px,py,ang,L=420,r0=120,r1=165,lw=12):       # a big stage lamp on a stand, tail at the pivot side
    poly(c,[(px-22,py),(px+22,py),(px+22,py+700),(px-22,py+700)]);fs(c,'#4B4753',lw)
    c.save();c.translate(px,py);c.rotate(ang)
    poly(c,[(L-14,-r1),(L+96,-r1-88),(L+110,-r1-70),(L+10,-r1+34)]);fs(c,'#37333F',lw)
    poly(c,[(L-14,r1),(L+96,r1+88),(L+110,r1+70),(L+10,r1-34)]);fs(c,'#37333F',lw)
    c.new_path();c.move_to(-120,-r0*.8);c.curve_to(-190,-r0*.6,-190,r0*.6,-120,r0*.8);c.line_to(L*.55,r0);c.line_to(L,r1);c.line_to(L,-r1);c.line_to(L*.55,-r0);c.close_path();fs(c,'#5B5666',lw)
    c.save();c.new_path();c.rectangle(-200,r0*.35,L+200,400);c.clip();c.new_path();c.move_to(-120,-r0*.8);c.curve_to(-190,-r0*.6,-190,r0*.6,-120,r0*.8);c.line_to(L*.55,r0);c.line_to(L,r1);c.line_to(L,-r1);c.line_to(L*.55,-r0);c.close_path();c.set_source_rgba(.10,.07,.16,.35);c.fill();c.restore()
    for x in(-60,-20,20):c.set_source_rgb(*INKB);c.set_line_width(lw);c.move_to(x,-r0*.55);c.line_to(x,r0*.55);c.stroke()
    ell(c,L,0,38,r1);fs(c,'#FFF1C4',lw);c.restore()
def tv(c,x,y,w,h,lw=10):                               # old wooden set; returns the screen's box
    for s in(-1,1):c.set_source_rgb(*INKB);c.set_line_width(lw*1.6);c.move_to(x+w*.5,y+6);c.line_to(x+w*.5+s*w*.24,y-h*.24);c.stroke();ell(c,x+w*.5+s*w*.24,y-h*.24,13,13);fs(c,'#D8A33A',lw*.7)
    for s in(.16,.84):poly(c,[(x+w*s-20,y+h-6),(x+w*s+20,y+h-6),(x+w*s+(14 if s<.5 else 6)-(24 if s<.5 else -6),y+h+80),(x+w*s-(24 if s<.5 else 2)-(12 if s<.5 else -6),y+h+80)]);fs(c,'#5A3322',lw)
    rr(c,x,y,w,h,38);fs(c,'#7A4630',lw);rr(c,x+w*.045,y+h*.04,w*.91,h*.80,44);fs(c,'#3A2420',lw)
    for i in(0,1):ell(c,x+w*(.76+i*.11),y+h*.92,26,26);fs(c,'#D8A33A',lw*.8)
    c.set_source_rgb(*INKB);c.set_line_width(7)
    for i in range(7):c.move_to(x+w*(.12+i*.05),y+h*.89);c.line_to(x+w*(.12+i*.05),y+h*.95);c.stroke()
    return x+w*.075,y+h*.065,w*.85,h*.75
def rr(c,x,y,w,h,r):
    c.new_path()
    for a,b,k in((x+w-r,y+r,-.5),(x+w-r,y+h-r,0),(x+r,y+h-r,.5),(x+r,y+r,1)):c.arc(a,b,r,k*math.pi,(k+.5)*math.pi)
    c.close_path()
