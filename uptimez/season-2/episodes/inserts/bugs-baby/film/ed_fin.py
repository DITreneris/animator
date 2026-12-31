import paths
import sys; import finale as FIN_; from finale import *; import stage as ST_, stk
from side import text as T_
def don_close(g):          # Don alone, singing, the number behind him
    i=g-368; a=scene(i)[0].astype(np.float32); a=cv2.GaussianBlur(a,(0,0),5)*.9; Z=3.05; k='051' if (g//4)%2 else '034'; S=ST_.pic(k,g); b=math.sin(math.pi*((g/16)%1))
    def f(c): c.translate(540+0,1075+16*(1-b)); c.rotate(.02*(1 if int(g/16)%2 else -1)*b); c.scale(Z/2,Z/2); c.set_source_surface(S,-640*2,-190*2); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    o=stk.lay(f); al=o[...,3:]/255; o=(a*(1-al)+o[...,:3]).clip(0,255); return o.astype(np.uint8)
def hny(c):
    GR.put(c,'MAX',608,250,1370,1.0); GR.put(c,'KEVIN',608,900,1370,1.0); GR.put(c,'RUSH',612,395,1450,1.02); GR.put(c,'DON',686,660,1500,1.18)
def tx(c,t,y,z,col):
    c.select_font_face('Lilita One'); c.set_font_size(z); e=c.text_extents(t); c.move_to(540-e.width/2-e.x_bearing,y-e.height/2-e.y_bearing); c.text_path(t); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.fill()
HL=None
def fr(g):
    global HL
    if 592<=g<608: return don_close(g)
    if 640<=g<664:
        if HL is None: HL=stk.lay(hny); 
        L=HL; t=stk.lay(lambda c:(tx(c,'HAPPY',290,185,'ffd21f'),tx(c,'NEW YEAR!',470,185,'ffd21f'))); L=L*(1-t[...,3:]/255)+t
        return stk.sticker(L,g-640,('3a2bc4','5140e0','ffffff'),900,pop=1.1)
    return FIN_.fin(g)
if __name__=='__main__':
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(fr(g)).resize((360,640)),(q%6*360,q//6*640)) for q,g in enumerate((592,598,604,622,630,634,637,639,640,650,664,680))]; w.save('view/ef.png')
    else:
        from multiprocessing import Pool
        def one(g): Image.fromarray(fr(g)).save(f'pov/cut/{g:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,[g for g in range(592,664) if g>=(int(sys.argv[2]) if len(sys.argv)>2 else 592) and (g<608 or 640<=g<664)]))
