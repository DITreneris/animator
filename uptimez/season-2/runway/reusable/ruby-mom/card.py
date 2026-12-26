"""the reel's BLOOPERS and TAKE cards"""
import cairo,numpy as np
W,H=1080,1920; INK=(.13,.07,.07)
def ink(im,fn):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); fn(c); q=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); a=q[...,3:]/255; return (im*(1-a)+q[...,:3]).clip(0,255).astype(np.uint8)
def text(c,s,x,y,z,col=(1,1,1),line=0,face="Lilita One"):
    c.select_font_face(face,0,1 if face=="Inter" else 0); c.set_font_size(z); e=c.text_extents(s); c.move_to(x-e.width/2-e.x_bearing,y); c.text_path(s)
    if line: c.set_source_rgb(*INK); c.set_line_width(line); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
def card(im,n):
    def f(c):
        c.rectangle(400,262,280,78); c.set_source_rgb(.96,.93,.86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); text(c,"TAKE %d"%n,540,320,54,INK); text(c,"BLOOPERS",540,232,112,(1,.86,.45),14)
    return ink(im,f)
