from common import *
import on2_motion as m, noir2_cast as n, don_on as dn
from kit import cut
_el = n.ellipse
def no_ball(k, x, y, rx, ry, col, *a, **kw):
    if (rx, ry) == (11, 12):                                     # the ball at his wrist (noir2_cast detective_back)
        return None
    return _el(k, x, y, rx, ry, col, *a, **kw)
n.ellipse = no_ball
D = n.d
SKIN = D.SKIN
WRAP = (0.05, 0.05, 0.06)
def stole(k, x, y, s, rot=0.2):
    c = k.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    n.fur_poly(k, [(-12, 0), (12, 0), (24, 40), (26, 70), (20, 110), (14, 150), (-6, 170), (-20, 140), (-24, 120), (-24, 80), (-22, 50)]) if n.FUR[0] else \
        cut(k, [(-12, 0), (12, 0), (26, 70), (14, 150), (-6, 170), (-24, 120), (-22, 50)], WRAP, shadow=False, lw=1.8)
    c.restore()
n.FUR[0] = True
X, FEET, S = 360, 983, 2.4
def make(var):
    def fn(k):
        c = k.c
        o = n.detective_back(k, X, FEET, S, steps=((-14, 0), (16, 10)), wrap=False)
        hx, hy = o["hands"][0]
        hx, hy = X + (-64) * S, FEET + (D.BT + 140) * S                 # his left hand, at the arm's end (drawn by _seg)
        if var == "A":                       # the wrap over his wrist, the hand quiet under it (no grip)
            hp.draw(k, "quiet", hx, hy, 26 * S, SKIN, (0, 1), -1)
            stole(k, hx - 4 * S, hy - 18 * S, S, 0.15)
        elif var == "B":                     # a fist round its top; the wrap out of the bottom of the fist
            stole(k, hx, hy + 4 * S, S, 0.15)
            hp.draw(k, "fist", hx, hy - 2 * S, 26 * S, SKIN, (0, 1), -1)
        else:                                # pinched at one corner by thumb and finger, hanging from the fingertips
            stole(k, hx + 2 * S, hy + 14 * S, S * 0.95, 0.10)
            hp.draw(k, "pinch", hx, hy, 26 * S, SKIN, (0, 1), -1)
    return fn
cols = []; sils = []
for v in "ABC":
    fn = make(v)
    cols.append(colour(fn, '/tmp/sil/j3_%s.png' % v, grade=True, bg=(0.45, 0.45, 0.48)))
    sils.append(silhouette(fn))
from PIL import Image, ImageDraw
sheet(sils, '/tmp/sil/j3_sil.png', ['A', 'B', 'C'])
W, H = 270, 480
im = Image.new('RGB', (3 * W + 20, H + 30), (255, 255, 255)); dr = ImageDraw.Draw(im)
for i, c_ in enumerate(cols):
    im.paste(Image.fromarray((c_ * 255).astype('uint8')).resize((W, H)), (i * (W + 10), 30)); dr.text((i * (W + 10) + 8, 8), 'ABC'[i], fill=(0, 0, 0))
im.save('/tmp/sil/j3_film.png')
row = Image.new('RGB', (3 * 545, 960), (255, 255, 255))
for i, v in enumerate("ABC"):
    row.paste(Image.open('/tmp/sil/j3_%s.png' % v), (i * 545, 0))
row.crop((0, 300, 1635, 960)).save('/tmp/sil/j3_colour.png')
