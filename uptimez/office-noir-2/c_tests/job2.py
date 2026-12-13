from common import *
import on2_motion as m, noir2_cast as n, sofia_ob as so, sofia_v4 as sv, kit
n.V42[0] = True
LN = 48
dd = lambda g: (math.sin(math.radians(g)), math.cos(math.radians(g)))
def elbow_hand(side, a1, a2):
    sx, sy = so.SH[0 if side < 0 else 1]
    ex, ey = sx + dd(a1)[0] * LN, sy + dd(a1)[1] * LN
    return (ex, ey), (ex + dd(a1 + a2)[0] * LN, ey + dd(a1 + a2)[1] * LN)
def grip(k, x, feet, s, side, pose4, stick_len_pos, out=0.0):
    """the canon wrap_palm at one hand, the blower through it, perpendicular to the forearm"""
    a1, a2 = (pose4[0], pose4[1]) if side < 0 else (pose4[2], pose4[3])
    (ex, ey), (hx, hy) = elbow_hand(side, a1, a2)
    fa = math.atan2(hy - ey, hx - ex)
    return (x + hx * s, feet + hy * s), (x + ex * s, feet + ey * s), fa
VARS = {}
def var(name, pose4, hands, blow_at):
    VARS[name] = (pose4, hands, blow_at)
# A: one hand (screen-right), the blower across her chest diagonal like the 7.1 roll; the other arm down
var("A", so.LOW + so._ik(1, 2, so.BODY_TOP + 40), {1: "grip", -1: "quiet"}, 1)
# B: both hands on a diagonal blower: screen-left low, screen-right high
var("B", so._ik(-1, -4, so.BODY_TOP + 78) + so._ik(1, 6, so.BODY_TOP + 40), {1: "grip", -1: "grip"}, 0)
# C: one hand (screen-right), the blower upright at her breastbone; the other arm down
var("C", so.LOW + so._ik(1, 4, so.BODY_TOP + 70), {1: "grip", -1: "quiet"}, 1)
def make(name):
    pose4, hands, blow_at = VARS[name]
    so.POSES['_b'] = pose4
    def fn(k):
        c = k.c
        sv.NO_BALL[0] = True
        try:
            n.party(k, 270, 1090, 2.7, '_b', 'caught', (0.7, 0.0), hat=True)
        finally:
            sv.NO_BALL[0] = False
        x, feet, s = 270, 1090, 2.7
        gr = {}
        for side in (-1, 1):
            (hx, hy), (ex, ey), fa = grip(k, x, feet, s, side, pose4, 0)
            gr[side] = (hx, hy, ex, ey, fa)
            if hands[side] == "quiet":
                hp.draw(k, "quiet", hx, hy, 17 * s * 1.15, sv.SKIN, (hx - ex, hy - ey), side)
        sides = [sd for sd in (-1, 1) if hands[sd] == "grip"]
        if len(sides) == 1:
            hx, hy, ex, ey, fa = gr[sides[0]]
            ang = fa + math.pi / 2                       # the stick across the forearm, its rolled end up
            if math.sin(ang) > 0: ang += math.pi
        else:
            (x0, y0, *_), (x1, y1, *_) = gr[-1], gr[1]
            ang = math.atan2(y1 - y0, x1 - x0)
            if math.sin(ang) > 0: ang += math.pi
        for sd in sides:
            hx, hy, ex, ey, fa = gr[sd]
            h6.wrap_palm(c, hx, hy, 15 * s, ang, sv.SKIN, -sd if False else (1 if sd < 0 else -1), "back")
        hx, hy = (gr[sides[0]][0], gr[sides[0]][1]) if len(sides) == 1 else ((gr[-1][0] + gr[1][0]) / 2, (gr[-1][1] + gr[1][1]) / 2)
        sc = s * 0.85
        n.blower(k, hx + math.cos(ang) * 8 * sc, hy + math.sin(ang) * 8 * sc, sc, out=0.0, ang=ang)
        for sd in sides:
            hx, hy, ex, ey, fa = gr[sd]
            h6.wrap_palm(c, hx, hy, 15 * s, ang, sv.SKIN, (1 if sd < 0 else -1), "front")
        for sd in (-1, 1):
            hx, hy, ex, ey, fa = gr[sd]
            print(name, sd, hands[sd], 'forearm deg', round(math.degrees(fa)), 'stick deg', round(math.degrees(ang)), 'wrist-vs-stick', round((math.degrees(fa - ang)) % 180))
    return fn
cols = []; sils = []
import on2_board as b_
for name in "ABC":
    fn = make(name)
    colour(fn, '/tmp/sil/j2_%s.png' % name)
    sils.append(silhouette(fn))
    cols.append(colour(fn, '/tmp/sil/j2_%s_film.png' % name, bg=(0.93, 0.90, 0.82)))
from PIL import Image, ImageDraw
sheet(sils, '/tmp/sil/j2_sil.png', ['A', 'B', 'C'])
W, H = 270, 480
im = Image.new('RGB', (3 * W + 20, H + 30), (255, 255, 255)); dr = ImageDraw.Draw(im)
for i, c_ in enumerate(cols):
    im.paste(Image.fromarray((c_ * 255).astype('uint8')).resize((W, H)), (i * (W + 10), 30)); dr.text((i * (W + 10) + 8, 8), 'ABC'[i], fill=(0, 0, 0))
im.save('/tmp/sil/j2_film.png')
row = Image.new('RGB', (3 * 545, 960), (255, 255, 255))
for i, nm in enumerate("ABC"):
    row.paste(Image.open('/tmp/sil/j2_%s.png' % nm), (i * 545, 0))
row.crop((0, 200, 1635, 960)).save('/tmp/sil/j2_colour.png')
