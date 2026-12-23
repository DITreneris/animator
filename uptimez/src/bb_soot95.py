"""THE BIG BANG (episode 17): 9.5's soot made flat (20 Dec, after the smoke audit: "reduce the muddy, photorealistic
texture"). The key stays the code work frame (`gemini/blown_9_5_work_1080.png`: throne, tag, robot, tape exactly as
drawn); the Gemini paint is used only to say WHERE the soot is (how much it darkened each pixel). That darkening is cut
into two flat tones, like 9.1's splats: a grey halo (wall/floor x0.55 toward grey) and a near-black core; the tape's
letters that the paint burnt through get a dark rim and the charred floor. Nothing that was already dark in the work
frame (throne, robot face, letters) is soot.

  python3 bb_soot95.py   ->  gemini/blown_9_5_flat.png (+ /tmp/sm4/95flat_cmp.png: work | paint | flat)
"""
import os
import sys

import cv2
import numpy as np

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "gemini") + os.sep
w=cv2.imread(G+"blown_9_5_work_1080.png"); p=cv2.imread(G+"blown_9_5_gemini.png")
p=cv2.resize(p,(w.shape[1],w.shape[0]),interpolation=cv2.INTER_LANCZOS4)
lw=cv2.cvtColor(w,cv2.COLOR_BGR2GRAY).astype(np.int16); lp=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY).astype(np.int16)
d=np.clip(lw-lp,0,255).astype(np.uint8)
d=cv2.GaussianBlur(d,(0,0),4)
# where the work frame is already dark (throne, ink, tape letters, robot face) nothing is soot
def mask(th,minarea):
    m=(d>th).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>=minarea: keep[lab==i]=1
    sm=cv2.GaussianBlur(keep.astype(np.float32),(0,0),3)   # round the edges, then flat again
    return (sm>0.5).astype(np.uint8)
m1=mask(int(sys.argv[1]) if len(sys.argv)>1 else 22,400)
m2=mask(int(sys.argv[2]) if len(sys.argv)>2 else 60,120)&m1
# soot sits on the wall, the floor and the tape; not on the throne or the robot (their own dark parts excluded)
out=w.copy().astype(np.float32)
a=m1.astype(bool); out[a]=out[a]*0.55+np.array([118,116,120])*0.45*0.82
# the tape burnt through: where the paint lightened the tape's black letters, the floor shows, charred
li=np.clip(lp-lw,0,255).astype(np.uint8); li=cv2.GaussianBlur(li,(0,0),3)
hole=((li>30)&(lw<90)).astype(np.uint8)
hole=cv2.morphologyEx(hole,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
hole=(cv2.GaussianBlur(hole.astype(np.float32),(0,0),3)>0.5)
rim=cv2.dilate(hole.astype(np.uint8),np.ones((7,7),np.uint8)).astype(bool)&~hole
floor=np.median(w[1500:1700,100:300].reshape(-1,3),axis=0)
out[rim]=np.array([50,48,52]); out[hole]=floor*0.62
b=m2.astype(bool); out[b]=np.array([50,48,52])
cv2.imwrite(G+"blown_9_5_flat.png",out.astype(np.uint8))
cmp=np.hstack([cv2.resize(x,(540,960)) for x in (w,p,out.astype(np.uint8))])
os.makedirs("/tmp/sm4",exist_ok=True); cv2.imwrite("/tmp/sm4/95flat_cmp.png",cmp)


# thin smoke wisps (Tomas, 20 Dec: "pridek"), as 9.1's: a tapered S rising from the soot, flat grey, no rim
import math
import cairo
WISPS = [   # base x, base y (1080 key), height, sway, base width
    (118, 1120, 300, 26, 16),
    (965, 1468, 240, 20, 14),
    (330, 1330, 190, 16, 11),
]
WISP = (0.74, 0.74, 0.76, 0.88)


def wisp(c, x, y, h, sway, w0, n=40):
    left, right = [], []
    for i in range(n + 1):
        u = i / n
        cx = x + sway * math.sin(u * 2 * math.pi * 1.1) * (0.4 + u)
        cy = y - h * u
        hw = w0 * 0.5 * (1 - u) ** 0.9 + 0.8
        dx = sway * 2 * math.pi * 1.1 / h * math.cos(u * 2 * math.pi * 1.1) * (0.4 + u)  # slope of the centre line
        nx, ny = 1 / math.hypot(1, dx), dx / math.hypot(1, dx)
        left.append((cx - nx * hw, cy - ny * hw)); right.append((cx + nx * hw, cy + ny * hw))
    c.move_to(*left[0])
    for p in left[1:]:
        c.line_to(*p)
    for p in reversed(right):
        c.line_to(*p)
    c.close_path()
    c.set_source_rgba(*WISP); c.fill()


src = cairo.ImageSurface.create_from_png(G + "blown_9_5_flat.png")
s = cairo.ImageSurface(cairo.FORMAT_RGB24, src.get_width(), src.get_height())
c = cairo.Context(s); c.set_source_surface(src, 0, 0); c.paint()
for wv in WISPS:
    wisp(c, *wv)
s.write_to_png(G + "blown_9_5_flat.png")
