from common import *
import on2_motion as m, noir2_cast as n, on2_hands as oh
m.V34[0] = True
_ins = oh.insert
VAR = ["A", "B", "C"]
CUR = ["A"]
def insert(k, edge, wrist, shape, w, arm=1, under=None):
    v = CUR[0]
    if v == "A":                                  # thumb and index meeting on the coin's edge
        return _ins(k, edge, wrist, "pinch", w, arm, under)
    if v == "B":                                  # the hand round the coin (as shipped)
        return _ins(k, edge, wrist, "grab", w, arm, under)
    hx, hy = 326.0, 300.0                                 # C: the coin's edge inside the closing hand (wrap_palm)
    d = oh.forearm(k, edge[0], edge[1], hx, hy, w * 0.95, w * 0.62)
    ang = math.atan2(d[1], d[0]) + math.pi / 2
    h6.wrap_palm(k.c, hx - d[0] * w * 0.1, hy - d[1] * w * 0.1, w * 0.62, ang, n.KEY, arm, "back")
    import on2_board as b_
    b_.coin(k, 250, 330, 92)
    h6.wrap_palm(k.c, hx - d[0] * w * 0.1, hy - d[1] * w * 0.1, w * 0.62, ang, n.KEY, arm, "front")
    return d
oh.insert = insert
def make(v):
    def fn(k):
        CUR[0] = v
        hp.GLOVE[0] = oh.GLOVE_CFG
        m.m4_2(k, 7 / 12.0)
    return fn
cols = []; sils = []
for v in VAR:
    fn = make(v)
    cols.append(colour(fn, '/tmp/sil/j4_%s.png' % v, grade=True))
    sils.append(silhouette(fn))
from PIL import Image, ImageDraw
sheet(sils, '/tmp/sil/j4_sil.png', VAR)
W, H = 270, 480
im = Image.new('RGB', (3 * W + 20, H + 30), (255, 255, 255)); dr = ImageDraw.Draw(im)
for i, c_ in enumerate(cols):
    im.paste(Image.fromarray((c_ * 255).astype('uint8')).resize((W, H)), (i * (W + 10), 30)); dr.text((i * (W + 10) + 8, 8), VAR[i], fill=(0, 0, 0))
im.save('/tmp/sil/j4_film.png')
