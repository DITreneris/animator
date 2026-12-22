"""Studio framing check (22 Dec review): Ruby and Don seated as labelled stand-ins (planning only, lesson 145) on the
approved studio + sun panel, to test the halo and the crops ST-W, ST-C, ST-1 before any rig or paint is placed.
  python3 s2_studio_seated_check_v1.py "{name: (cx, cy, z) or None}" <out.png>
"""
import sys, os, math
ARGS = list(sys.argv)
sys.path[:0]=['.','../../src']
import cairo, cv2, numpy as np, kit
import s2_cams as C
import studio_sun_panel_v1 as SUN, studio_downtime_s2 as SD
def seated(c, x, f, label):
    hy = SUN.SUN[1]; r = 24
    c.set_source_rgba(0.20,0.22,0.28,0.86)
    c.arc(x, hy, r, 0, 2*math.pi); c.fill()
    c.move_to(x-30, SD.SEAT_Y); c.curve_to(x-34, hy+30, x-20, hy+r+4, x, hy+r+4); c.curve_to(x+20, hy+r+4, x+34, hy+30, x+30, SD.SEAT_Y); c.close_path(); c.fill()
    c.rectangle(min(x, x+f*70), SD.SEAT_Y-18, 70, 18); c.fill()
    c.set_source_rgb(1,1,1); c.select_font_face("DejaVu Sans",0,1); c.set_font_size(11)
    e=c.text_extents(label); c.move_to(x-e.width/2, hy+4); c.show_text(label)
s = SUN.render("C", 2); c = cairo.Context(s); c.scale(2,2)
seated(c, 122, 1, "RUBY"); seated(c, 418, -1, "DON"); s.flush()
a = np.ndarray((1920,1080,4),np.uint8,s.get_data())[...,:3].copy()
cams = eval(ARGS[1]); tiles=[]
for n,(cam) in cams.items():
    im = a if cam is None else C.frame_units_crop(a,*cam)[0]
    t = cv2.resize(im,(300,533)); t=cv2.copyMakeBorder(t,30,4,4,4,cv2.BORDER_CONSTANT,value=(255,255,255))
    cv2.putText(t,n,(6,22),0,0.5,(0,0,0),1); tiles.append(t)
cv2.imwrite(ARGS[2], np.hstack(tiles))
