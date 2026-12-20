"""T8 (stage 9, 20 Dec): shot 13, 60 frames (630-689). Tomas's pick D (after A elbow-out and B elbow-in both failed):
Eva sits with the shades already on (she put them on across the cut, D6a), lifts her chin, a glint crosses the lenses;
the $100 drifts out of the casino door, across the road, down into Hoody's cup. ITS -> OUR MONEY as it lands.

  F0-26   the bill: out of the door, up over the road, a flutter down, from above into the cup on F26
  F9-14   Eva's chin up (her head turns back a little) and stays; the same smug smile throughout
  F15-19  the white glint across both lenses
  F0-26   Hoody sheepish, his eyes on the bill; F27-32 the pause (realise); F33 on: the grin
python3 stage9/shades_t8.py   key strip PNG
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE)
sys.path.insert(0, V5); sys.path.insert(0, HERE)
import cairo
import g2, g4, props as P, scene as SC
import cast as C
from cast import CV, CS
import bling as BL

W, H = 1080, 1920
LAND, CHIN0, CHIN1, GL0, GL1, GRIN = 26, 9, 14, 15, 19, 33
TILT = -.08
STEP = (SC.STEPS_BOT - SC.STEPS_TOP) / 4
SEAT_Y = SC.STEPS_TOP + STEP; FEET_Y = SC.STEPS_TOP + 3 * STEP + 26
HX = SC.STREET_MARKS['hoody_seat'][0] + 30; EX = SC.STREET_MARKS['eva_seat'][0] - 30
ES = g2.ES; EGY = SEAT_Y + 300 * ES; EHY = EGY - 690 * ES
DOOR = SC.STREET_MARKS['casino_door']
MOUTH = (364, 1446)                                    # the cup's mouth (g2.hoody_steps returns it)
SH_K = .5                                              # the shades in her hand (g2.eva_shades_hand's k)
ON_FACE = [(EX + 4 * ES, EHY + 6 * ES), .62]           # where the shades sit on her face, and their k there (set by look)


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t


# ------------------------------------------------------------------ the bill
BILL_KEYS = [(0, (DOOR[0] - 10, DOOR[1] + 40), .55, .2), (7, (790, 900), .75, -.3), (13, (680, 870), .9, .25),
             (19, (540, 1060), 1.0, -.3), (23, (MOUTH[0] + 70, MOUTH[1] - 110), .85, .7), (26, (MOUTH[0] - 26, MOUTH[1] - 40), .7, 1.35)]
BILL_BEND = [(0, 'c', .6), (7, 's', 1.0), (13, 'c', .4), (19, 's', .8), (23, 'c', .4), (25, 'flat', 0)]   # from above into the mouth: never across his arm


def bill_at(f):
    if f > LAND: return None
    for (fa, pa, ka, ra), (fb, pb, kb, rb) in zip(BILL_KEYS, BILL_KEYS[1:]):
        if fa <= f <= fb:
            e = ease((f - fa) / (fb - fa)); x, y = lerp(pa[0], pb[0], e), lerp(pa[1], pb[1], e)
            x += 14 * math.sin(f * .7)                                                       # it flutters as it falls
            st, amt = 'flat', 0
            for fk, s_, a_ in BILL_BEND:
                if f >= fk: st, amt = s_, a_
            return x, y, P.SEAM_BILL_K * 1.3 * lerp(ka, kb, e), lerp(ra, rb, e) + .18 * math.sin(f * 1.1), st, amt
    return None


# ------------------------------------------------------------------ the shot
def eva_tilt(f): return TILT * ease((f - CHIN0) / (CHIN1 - CHIN0))
def eva_glint(f): return (f - GL0) / (GL1 - GL0) if GL0 <= f <= GL1 else None


def hoody_face(f, b):
    if f <= LAND: return 'sheepish', (0 if b is None else max(-10, min(14, (b[0] - HX) / 25)))
    if f < GRIN: return 'realise', 6
    return 'hopeful', 4


def draw(c, f):
    SC.street(c)
    g2.eva_steps(c, EX, SEAT_Y, FEET_Y, 'amused', True, eva_tilt(f), eva_glint(f))
    b = bill_at(f); landed = f > LAND
    expr, gz = hoody_face(f, b)
    g2.hoody_steps(c, HX, SEAT_Y, FEET_Y, 'bill' if landed else 'empty', expr, gaze=gz)
    P.sign(c, SC.STREET_PROPS[1][1][0], FEET_Y - 4, .62)
    C.ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, FEET_Y - 70, CS, 'awake', look=-1)
    if b: P.bill_bent(c, *b)


def shot13(lf):
    return (lambda c: draw(c, lf)), (1.0, 540, 960)


def label13(lf): return 'ITS MONEY' if lf <= LAND else 'OUR MONEY'


def still(fs=(0, 7, 12, 14, 17, 20, 24, 26, 27, 30, 33, 59)):
    from PIL import Image, ImageDraw
    out = os.path.join(HERE, 't8'); os.makedirs(out, exist_ok=True); ims = []
    for f in fs:
        M, z = shot13(f); s, fails = g4.render((13, 'x', M, z, label13(f), {}, [], False))
        p = '/tmp/t8_%02d.png' % f; s.write_to_png(p); ims.append(Image.open(p).convert('RGB'))
    sheet = Image.new('RGB', (270 * len(fs), 510), 'white'); d = ImageDraw.Draw(sheet)
    for i, (f, im) in enumerate(zip(fs, ims)):
        sheet.paste(im.resize((270, 480)), (i * 270, 26)); d.text((i * 270 + 6, 6), 'F%d' % f, fill='black')
    sheet.save(os.path.join(out, 't8_keys.png'))
    crop = Image.new('RGB', (360 * 5, 360), 'white')
    for i, f in enumerate((0, 14, 17, 27, 33)):
        crop.paste(Image.open('/tmp/t8_%02d.png' % f).convert('RGB').crop((0, 950, 540, 1490)).resize((360, 360)), (i * 360, 0))
    crop.save(os.path.join(out, 't8_eva_crop.png'))


if __name__ == '__main__':
    still()
