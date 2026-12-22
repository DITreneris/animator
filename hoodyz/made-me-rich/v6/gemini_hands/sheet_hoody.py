"""MMR v6 (21 Dec, Tomas "proceed" on GEMINI_HANDS_PLAN step 1): Hoody's D sheet, 16 arm poses on his own rig
(comfort-zone cast_cz2.hoody2 + v5 g2.hoody_arm, the film's sizes), thighs up, 4 x 4, the coded mitts as Gemini's guide.
  python3 sheet_hoody.py [labels]  ->  hoody_sheet_D_work.png (or _labeled.png)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
V5 = os.path.join(HERE, '..', '..', 'v5'); sys.path.insert(0, V5); os.chdir(V5)
import g2
from cast import CV
import props as P

# name, (screen-left wrist (dx, dy), shape), (screen-right wrist (dx, dy), shape), prop; offsets from each shoulder in rig units
POSES = [
    ("rest",          ((-20, 205), 'mitt'), ((20, 205), 'mitt'), None),
    ("clasped",       ((60, 175), 'mitt'), ((-60, 175), 'mitt'), None),
    ("pocket",        ((-10, 190), 'fist'), ((20, 205), 'mitt'), None),
    ("fist hip",      ((-80, 150), 'fist'), ((20, 205), 'mitt'), None),
    ("fists hips",    ((-80, 150), 'fist'), ((80, 150), 'fist'), None),
    ("point side",    ((-165, 10), 'point'), ((20, 205), 'mitt'), None),
    ("point down",    ((-60, 190), 'point'), ((20, 205), 'mitt'), None),
    ("palm up, begging", ((-20, 205), 'mitt'), ((70, 150), 'palm'), None),
    ("palm chest",    ((-20, 205), 'mitt'), ((-70, 90), 'palm'), None),
    ("wave",          ((-20, 205), 'mitt'), ((110, -110), 'fan'), None),
    ("high five",     ((-20, 205), 'mitt'), ((60, -175), 'fan'), None),
    ("thumbs up",     ((-20, 205), 'mitt'), ((-40, 110), 'fist'), None),
    ("cup at waist",  ((-20, 205), 'mitt'), ((60, 160), None), 'cup'),
    ("cup held up",   ((70, 110), 'mitt'), ((-30, 120), None), 'cup'),
    ("cup over palm", ((70, 150), 'palm'), ((-10, 90), None), 'cupflip'),
    ("table",         ((40, 170), 'palm'), ((-40, 170), 'palm'), 'table'),
]
# sheet E (21 Dec, Tomas: "reikia dar ranku pozu ... kaip reusable asset"): money, the pig, the coin, phone, reactions
POSES_E = [
    ("hug pig",        ((70, 150), 'mitt'), ((-70, 150), 'mitt'), 'pig_belly'),
    ("pig over head",  ((-25, -205), 'mitt'), ((25, -205), 'mitt'), 'pig_up'),
    ("coin pinch up",  ((-20, 205), 'mitt'), ((40, -120), 'fist'), 'coin_R'),
    ("bill by corner", ((-20, 205), 'mitt'), ((60, -100), 'fist'), 'bill_R'),
    ("count cash",     ((70, 140), 'palm'), ((-40, 120), 'fist'), 'cash_L'),
    ("rub hands",      ((75, 115), 'mitt'), ((-75, 115), 'mitt'), None),
    ("please, 2 hands", ((85, 80), 'palm'), ((-85, 80), 'palm'), None),
    ("shrug",          ((-120, 60), 'palm'), ((120, 60), 'palm'), None),
    ("facepalm",       ((-20, 205), 'mitt'), ((-70, -185), 'palm'), None),
    ("hands on head",  ((-30, -195), 'mitt'), ((30, -195), 'mitt'), None),
    ("fist pump",      ((-20, 205), 'mitt'), ((40, -190), 'fist'), None),
    ("clap",           ((85, 100), 'fan'), ((-85, 100), 'fan'), None),
    ("phone read",     ((-20, 205), 'mitt'), ((-40, 85), 'fist'), 'phone_R'),
    ("laptop carried", ((60, 150), 'mitt'), ((-60, 150), 'mitt'), 'laptop'),
    ("catch coin",     ((65, 165), 'palm'), ((-65, 165), 'palm'), 'coin_catch'),
    ("pull lever",     ((-20, 205), 'mitt'), ((120, -50), 'fist'), 'lever'),
]
# sheet P (21 Dec, Tomas: "reikia kanonizuoti rankas su rekvizitais"): the film's props in the hands, pushed in to the chest
POSES_P = [
    ("cup held",        ((-20, 205), 'mitt'), ((40, 150), None), 'cup'),
    ("cup two hands",   ((70, 110), 'mitt'), ((-30, 120), None), 'cup'),
    ("cup over palm",   ((70, 150), 'palm'), ((-10, 90), None), 'cupflip'),
    ("coin pinch",      ((-20, 205), 'mitt'), ((-5, 60), 'fist'), 'coin_R'),
    ("coin on palm",    ((-20, 205), 'mitt'), ((70, 120), 'palm'), 'coin_palm'),
    ("coins into cupped hands", ((65, 165), 'palm'), ((-65, 165), 'palm'), 'coin_catch'),
    ("bill by corner",  ((-20, 205), 'mitt'), ((-5, 60), 'fist'), 'bill_R'),
    ("bill stretched",  ((45, 140), 'fist'), ((-45, 140), 'fist'), 'bills_two'),
    ("cash on palm",    ((70, 140), 'palm'), ((-40, 120), 'fist'), 'cash_L'),
    ("bills fanned",    ((-20, 205), 'mitt'), ((50, 60), 'fist'), 'fan'),
    ("hug pig",         ((70, 150), 'mitt'), ((-70, 150), 'mitt'), 'pig_belly'),
    ("pig shaken upside down", ((20, 40), 'mitt'), ((-20, 40), 'mitt'), 'pig_shake'),
    ("phone one hand",  ((-20, 205), 'mitt'), ((-40, 85), 'fist'), 'phone_R'),
    ("laptop tucked",   ((-20, 175), 'mitt'), ((20, 205), 'mitt'), 'laptop_tuck'),
    ("lever knob",      ((-20, 205), 'mitt'), ((40, 90), 'fist'), 'lever'),
    ("pig held out",    ((40, 120), 'mitt'), ((-40, 120), 'mitt'), 'pig_out'),
]
CELL, S = 512, 0.76
ZOOM = [1.0]
LAST = {}


def cell(c, cx, cy, pose):
    name, L, R, prop = pose
    s = S * ZOOM[0]; x = cx + CELL / 2; gy = (cy + 12 + 330 * s + 476 * s) if ZOOM[0] == 1.0 else (cy + 150 * s + 476 * s)
    neck = gy - 476 * s; shL, shR = (x - (92 * 1.1 * s - 14 * s), neck + 18 * s), (x + (92 * 1.1 * s - 14 * s), neck + 18 * s)
    Ln = (112 + 104) * s
    def tgt(sh, off):
        t = (sh[0] + off[0] * s, sh[1] + off[1] * s); r = math.hypot(t[0] - sh[0], t[1] - sh[1]) / Ln
        return g2.reach(sh, t, min(.93, max(.62, r)), Ln)
    tL, tR = tgt(shL, L[0]), tgt(shR, R[0])
    CV.FREE.clear(); CV.FREE.update({1: (tR, g2._lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1),
                                     -1: (tL, g2._lowbend(shL, tL, 112 * s, 104 * s, -1), None, 1)})
    CV.hoody2(c, x, gy, s, 'calm', 'light', arms=('free', 'free')); CV.FREE.clear()
    if prop == 'table':
        c.rectangle(cx, tL[1] + 10 * s, CELL, CELL); c.set_source_rgb(.36, .24, .16); c.fill_preserve()
        c.set_source_rgb(.1, .07, .05); c.set_line_width(5); c.stroke()
    LAST.update(tL=tL, tR=tR, s=s, cx=cx, cy=cy, x=x, neck=neck)
    if prop and prop not in ('cup', 'cupflip', 'table'):
        return prop_cell(c, prop, shL, shR, L, R)
    g2.hoody_arm(c, shL, tL, s, L[1], 1, q=-1)
    if prop in ('cup', None, 'table'):
        g2.hoody_arm(c, shR, tR, s, R[1] or 'mitt', -1, cup=((g2.CUP_K_HELD, 'empty') if prop == 'cup' else None), q=1)
    elif prop == 'cupflip':                                   # the cup upside down in the fist above the open palm
        wr, d, _ = g2.hoody_arm(c, shR, tR, s, 'fist', -1, q=1)
        c.save(); c.translate(wr[0] + d[0] * 30 * s, wr[1] + d[1] * 30 * s + 40 * s); c.rotate(math.pi)
        P.cup(c, 0, 0, g2.CUP_K_HELD, 'empty'); c.restore()
        g2.hoody_arm(c, shR, tR, s, 'fist', -1, q=1)


def prop_cell(c, prop, shL, shR, L, R):
    tL, tR, s = LAST['tL'], LAST['tR'], LAST['s']
    mid = ((tL[0] + tR[0]) / 2, (tL[1] + tR[1]) / 2)
    behind = prop in ('pig_belly', 'pig_up', 'laptop', 'coin_catch', 'pig_shake', 'pig_out', 'laptop_tuck', 'bills_two')
    def arms():
        g2.hoody_arm(c, shL, tL, s, L[1], 1, q=-1); return g2.hoody_arm(c, shR, tR, s, R[1], -1, q=1)
    if behind:
        if prop == 'pig_belly': P.piggy_bank(c, mid[0], mid[1] - 10 * s, 1.05 * s)
        elif prop == 'pig_up': P.piggy_bank(c, mid[0], mid[1] - 75 * s, 1.0 * s)
        elif prop == 'laptop': P.laptop(c, mid[0], mid[1] + 10 * s, .95 * s, 'shut')
        elif prop == 'coin_catch':
            for k, (dx, dy) in enumerate(((0, -70), (-25, -150), (20, -220))): P.coin(c, mid[0] + dx * s, mid[1] + dy * s, 1.2 * s)
        elif prop == 'pig_out': P.piggy_bank(c, mid[0], mid[1] - 10 * s, 1.0 * s)
        elif prop == 'pig_shake':
            c.save(); c.translate(mid[0], mid[1] - 20 * s); c.rotate(math.pi); P.piggy_bank(c, 0, 0, 1.0 * s); c.restore()
            P.coin(c, mid[0], mid[1] + 130 * s, 1.1 * s)
        elif prop == 'laptop_tuck':
            c.save(); c.translate(tL[0] - 30 * s, tL[1] - 40 * s); c.rotate(-math.pi / 2 + .12); P.laptop(c, 0, 0, .75 * s, 'shut'); c.restore()
        elif prop == 'bills_two': P.bill(c, mid[0], mid[1] - 5 * s, .85 * s)
        arms(); return
    if prop == 'lever':
        c.set_source_rgb(.1, .1, .12); c.set_line_width(26 * s); c.move_to(LAST['cx'] + CELL, LAST['cy'] + CELL); c.line_to(tR[0], tR[1])
        c.stroke(); c.set_source_rgb(.55, .57, .62); c.set_line_width(16 * s); c.move_to(LAST['cx'] + CELL, LAST['cy'] + CELL); c.line_to(tR[0], tR[1]); c.stroke()
    wr, d, _ = arms()
    tip = (wr[0] + d[0] * 60 * s, wr[1] + d[1] * 60 * s)
    if prop == 'coin_R': P.coin(c, tip[0], tip[1] - 30 * s, 1.1 * s)
    elif prop == 'bill_R': P.bill(c, tip[0] + 40 * s, tip[1] - 55 * s, .45 * s, -.3)
    elif prop == 'phone_R':
        g2.rr(c, tip[0] - 30 * s, tip[1] - 120 * s, 60 * s, 110 * s, 10 * s); g2.fs(c, (.12, .13, .16), 5)
        g2.rr(c, tip[0] - 22 * s, tip[1] - 110 * s, 44 * s, 88 * s, 6 * s); c.set_source_rgb(.85, .92, 1); c.fill()
    elif prop == 'coin_palm': P.coin(c, tip[0], tip[1] - 20 * s, 1.1 * s)
    elif prop == 'fan':
        for a in (-.5, -.15, .2): P.bill(c, tip[0] + 30 * s, tip[1] - 50 * s, .4 * s, a)
    elif prop == 'cash_L': P.cash_stack(c, tL[0] + 50 * s, tL[1] + 5 * s, .3 * s, layers=4)
    if prop == 'lever':
        c.arc(tR[0], tR[1] - 10 * s, 30 * s, 0, 6.3); g2.fs(c, (.85, .15, .15), 5); g2.hoody_arm(c, shR, tR, s, 'fist', -1, q=1)


def main():
    lab = 'labels' in sys.argv; sheet = 'P' if 'P' in sys.argv else ('E' if 'E' in sys.argv else 'D'); poses = {'P': POSES_P, 'E': POSES_E}.get(sheet, POSES)
    if sheet == 'P': ZOOM[0] = 1.45
    W = CELL * 4; surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, W); c = cairo.Context(surf)
    c.set_source_rgb(0.80, 0.82, 0.86); c.paint()
    for i, p in enumerate(poses):
        cx, cy = (i % 4) * CELL, (i // 4) * CELL
        c.save(); c.rectangle(cx, cy, CELL, CELL); c.clip(); cell(c, cx, cy, p); c.restore()
        c.set_source_rgb(0.25, 0.18, 0.15); c.set_line_width(4); c.rectangle(cx, cy, CELL, CELL); c.stroke()
        if lab:
            c.set_source_rgb(.8, 0, 0); c.set_font_size(22); c.move_to(cx + 8, cy + 26); c.show_text("%d %s" % (i + 1, p[0]))
    out = os.path.join(HERE, 'hoody_sheet_%s_%s.png' % (sheet, 'labeled' if lab else 'work'))
    surf.write_to_png(out); print(out)


if __name__ == '__main__':
    main()
