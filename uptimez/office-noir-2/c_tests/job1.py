from common import *
import on2_motion as m, noir2_cast as n, sofia_ob as so, on2_hands as oh, kit
from kit import cut, ellipse
n.HAND3[0] = True
LN = 48
COL = lambda: MAG if HANDMODE[0] == "flag" else n.KEY
def two_bone(sx, sy, tx, ty):
    d = min(math.hypot(tx - sx, ty - sy), 2 * LN - 0.5)
    mx, my = (sx + tx) / 2, (sy + ty) / 2
    h = math.sqrt(max(0, LN * LN - (d / 2) ** 2))
    ux, uy = (tx - sx) / d, (ty - sy) / d
    e1 = (mx - uy * h, my + ux * h); e2 = (mx + uy * h, my - ux * h)
    return max((e1, e2), key=lambda e: e[1] + 0.3 * e[0])      # the elbow low and out (screen-right arm)
def front_arm(k, x, feet, s, tgt, shape, fw=15):
    c = k.c
    sx, sy = 39, -214
    ex, ey = two_bone(sx, sy, *tgt)
    c.save(); c.translate(x, feet); c.scale(s, s)
    for (ax, ay, bx, by), w0, w1 in (((sx, sy, ex, ey), 19, 17), ((ex, ey, tgt[0], tgt[1]), 17, 12)):
        a = math.atan2(by - ay, bx - ax); nx, ny = -math.sin(a), math.cos(a)
        cut(k, [(ax + nx * w0 / 2, ay + ny * w0 / 2), (bx + nx * w1 / 2, by + ny * w1 / 2),
                (bx - nx * w1 / 2, by - ny * w1 / 2), (ax - nx * w0 / 2, ay - ny * w0 / 2)], COL(), shadow=False, lw=2)
    ellipse(k, ex, ey, 8.6, 8.6, COL(), 3, shadow=False, outline=False)
    d = DIR.get(shape) or (tgt[0] - ex, tgt[1] - ey)
    hp.draw(k, shape, tgt[0], tgt[1], 22, n.KEY, d, 1)
    c.restore()
    ang = math.degrees(math.acos(max(-1, min(1, ((sx - ex) * (tgt[0] - ex) + (sy - ey) * (tgt[1] - ey)) / (LN * LN)))))
    return (ex, ey), ang
VAR = [("A", "palm", (8, -224)), ("B", "quiet", (6, -226)), ("C", "fist", (4, -224))]
DIR = {"palm": (-0.55, -1.0), "quiet": (-0.35, -1.0), "fist": (-0.2, -1.0)}
def make(shape, tgt, info):
    so.POSES['_t'] = so.POSES['g_hide'][:2] + so._ik(1, *tgt)
    n.POSE_HANDS['_t'] = ('fist', shape)
    def fn(k):
        hp.GLOVE[0] = oh.GLOVE_CFG
        n.star(k, 290, 1210, 2.6, '_t', 'caught', (0.8, -0.6), wrap=False, roll=True)
        info.append(front_arm(k, 290, 1210, 2.6, tgt, shape))
    return fn
cols = []; sils = []
for lab, sh_, tgt in VAR:
    info = []
    fn = make(sh_, tgt, info)
    colour(fn, '/tmp/sil/j1_%s.png' % lab); sils.append(silhouette(fn))
    import noir2_cast as _n, on2_board as _b
    cols.append(colour(fn, '/tmp/sil/j1_%s_film.png' % lab, grade=True, bg=_b.NIGHT))
    print(lab, sh_, 'elbow', [round(v, 1) for v in info[0][0]], 'elbow bend', 180 - round(info[0][1]), 'reach', round(math.hypot(tgt[0]-39, tgt[1]+214), 1))
from PIL import Image
row = Image.new('RGB', (3 * 545, 960), (255, 255, 255))
for i, (lab, _, _) in enumerate(VAR):
    row.paste(Image.open('/tmp/sil/j1_%s.png' % lab), (i * 545, 0))
row.crop((0, 250, 1635, 960)).save('/tmp/sil/j1_colour.png')
sheet(sils, '/tmp/sil/j1_sil.png', ['A', 'B', 'C'])
sheet([c_.mean(2) * 0 + c_[:, :, 0] for c_ in cols], '/tmp/sil/_unused.png', ['A', 'B', 'C'])
W = 270; H = 480
im = Image.new('RGB', (3 * W + 20, H + 30), (255, 255, 255)); from PIL import ImageDraw; dr = ImageDraw.Draw(im)
for i, c_ in enumerate(cols):
    im.paste(Image.fromarray((c_ * 255).astype('uint8')).resize((W, H)), (i * (W + 10), 30)); dr.text((i * (W + 10) + 8, 8), 'ABC'[i], fill=(0, 0, 0))
im.save('/tmp/sil/j1_film.png')
