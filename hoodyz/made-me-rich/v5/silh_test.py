"""My AI Made Me Rich v5 - silhouette tests for the two new hand jobs (HAND_JOBS.md; the hands canon, section 0 step 2):
three solid black variants side by side at 270 px, for two cold viewers. Nothing here enters a shot before a variant is picked.

JOB 1  Hoody hugs the piggy bank to his chest (shots 0-1: he won't let go)
       1 palms flat on its sides, elbows out   2 arms wrapped round its front   3 tucked under one arm at the hip
JOB 2  the two women lead MY AI off by the arms (shot 11: swept away, it goes gladly)
       1 hand in hand, the robot between them  2 lifted off the ground by both hands   3 one leads by the hand, the other pushes its back
Intended readings (not shown to the viewers) are in silh/INTENDED.md.

  python3 silh_test.py   -> silh/job1_*.png, silh/job2_*.png (colour 432 px for us; black 270 px tiles for the viewers)"""
import os, sys, math, cairo
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cast as C
from cast import CV, AI, HS, ES, AS, H_STAND
import women as WM
from frame0 import INK, hx, ell, fs, rr
OUT = os.path.join(HERE, 'silh'); os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1400

def piggy(c, x, y, s=1.0, rot=0.0):
    """The piggy bank (draft for the test; its prop sheet comes later): body, snout, ears, four legs, a curly tail, the coin slot."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pink, dark = hx('ff9bb2'), hx('ea7799')
    for lx in (-50, -18, 22, 54): rr(c, lx - 12, 40, 24, 34, 8); fs(c, dark, 6)
    c.move_to(-92, -6); c.curve_to(-122, -30, -128, 6, -104, 4); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    ell(c, 0, 0, 96, 70); fs(c, pink, 7)
    for q in (-1, 1): c.move_to(q * 30 + 40, -56); c.line_to(q * 16 + 46, -96); c.line_to(q * 4 + 62, -60); c.close_path(); fs(c, pink, 6)
    ell(c, 92, 12, 26, 20); fs(c, dark, 6); ell(c, 86, 12, 4, 7); c.set_source_rgb(*INK); c.fill(); ell(c, 98, 12, 4, 7); c.fill()
    ell(c, 56, -12, 7, 8); c.set_source_rgb(*INK); c.fill()
    rr(c, -34, -66, 46, 10, 5); fs(c, INK, 0)
    c.restore()

def hoody_two_pass(c, x, gy, s, arms, free, prop):
    """The rig drawn whole, then the prop, then the rig's own arms painted again over it, clipped to their corridors
    (the canon's "one hand, two passes": nothing new is drawn; the same arm and hand, in front of the prop)."""
    CV.FREE.clear(); CV.FREE.update(free)
    L = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); CV.hoody2(cairo.Context(L), x, gy, s, 'calm', 'light', arms=arms)
    c.set_source_surface(L, 0, 0); c.paint(); prop(c)
    waist = gy - 300 * s; hy = waist - 326 * s; neck = hy + 150 * s; W_ = 92 * 1.1 * s; UP, FO = 112 * s, 104 * s
    c.save()
    for q, a in zip((-1, 1), arms):
        if a != 'free': continue
        sh = (x + q * (W_ - 14 * s), neck + 18 * s); tg, bd = free[q][0], free[q][1]
        el, wr = CV.F.ik2(sh, tg, UP, FO, bd)
        mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)                 # from the upper arm's middle down: the shoulder stays behind
        n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; hand = (wr[0] + (wr[0] - el[0]) / n * 50 * s, wr[1] + (wr[1] - el[1]) / n * 50 * s)
        c.move_to(*mid); c.line_to(*el); c.line_to(*hand); c.set_line_width(90 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke_preserve(); c.new_path()
        c.move_to(*mid); c.line_to(*el); c.line_to(*hand)
        c.save(); c.set_line_width(90 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        P = c.copy_path(); c.restore(); c.new_path()
        c.push_group(); c.append_path(P); c.set_line_width(90 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(1, 1, 1); c.stroke()
        mask = c.pop_group()
        c.set_source_surface(L, 0, 0); c.mask(mask)
    c.restore(); CV.FREE.clear()

PIG_K = 1.25                                                             # a big piggy bank: it must show past his arms

def hoody_hug(c, x, gy, v):
    s = HS; neck = gy - 300 * s - 326 * s + 150 * s; chest = (x, neck + 150 * s)
    if v == 1:   # palms flat on its sides, elbows out
        hoody_two_pass(c, x, gy, s, ('free', 'free'), {-1: ((x - 110 * s, chest[1] + 14 * s), 1, 'palm', 1), 1: ((x + 118 * s, chest[1] + 14 * s), -1, 'palm', -1)},
                       lambda c_: piggy(c_, chest[0], chest[1] + 14 * s, PIG_K))
    elif v == 2:  # arms wrapped round its front: the forearms over the pig, the hands meeting low at its front
        hoody_two_pass(c, x, gy, s, ('free', 'free'), {-1: ((x - 20 * s, chest[1] + 62 * s), 1, 'mitt', 1), 1: ((x + 30 * s, chest[1] + 62 * s), -1, 'mitt', -1)},
                       lambda c_: piggy(c_, chest[0], chest[1] + 4 * s, PIG_K))
    else:        # tucked under one arm at the hip, the other arm free
        hoody_two_pass(c, x, gy, s, ('rest', 'free'), {1: ((x + 160 * s, chest[1] + 220 * s), -1, 'under', 1)},
                       lambda c_: piggy(c_, x + 120 * s, chest[1] + 150 * s, PIG_K * .85, rot=-.1))

def robot_with_hands(c, x, gy, s, poses, lift=0.0):
    AI.myai(c, x, gy - lift, s, eye='happy', arms=poses)
    return [AI.hand_at(x, gy - lift, s, q, p) for q, p in zip((-1, 1), poses)]

def lead(c, x, gy, v):
    if v == 1:   # hand in hand: the robot between them, its arms up to their lowered hands
        poses = ((128, 10), (128, 10)); hL, hR = [AI.hand_at(x, gy, AS, q, p) for q, p in zip((-1, 1), poses)]
        WM.woman(c, x - 210, gy, ES, 'A', arms={'R': (hR if False else hL, 'mitt', None)})
        WM.woman(c, x + 210, gy, ES, 'B', arms={'L': (hR, 'mitt', None)})
        robot_with_hands(c, x, gy, AS, poses)
    elif v == 2:  # lifted off the ground by both hands, swung along between them
        lift = 70; poses = ((150, 6), (150, 6)); hL, hR = [AI.hand_at(x, gy - lift, AS, q, p) for q, p in zip((-1, 1), poses)]
        WM.woman(c, x - 200, gy, ES, 'A', arms={'R': (hL, 'fist', None)})
        WM.woman(c, x + 200, gy, ES, 'B', arms={'L': (hR, 'fist', None)})
        ell(c, x, gy + 4, 60, 10); c.set_source_rgba(0, 0, 0, .2); c.fill()
        robot_with_hands(c, x, gy, AS, poses, lift)
    else:        # one leads by the hand ahead (to the right), the other pushes its back from behind
        poses = ((40, 6), (124, 10)); hL, hR = [AI.hand_at(x, gy, AS, q, p) for q, p in zip((-1, 1), poses)]
        WM.woman(c, x + 250, gy, ES, 'B', arms={'L': (hR, 'mitt', None)})
        robot_with_hands(c, x, gy, AS, poses)
        WM.woman(c, x - 190, gy, ES, 'A', arms={'R': ((x - 70, gy - 230 * AS), 'palm', None)})

def frame(fn, v, black):
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(S)
    if not black: c.set_source_rgb(*hx('fff4e6')); c.paint()
    fn(c, W / 2, H - 120, v)
    if black:
        a = np.ndarray((H, S.get_stride() // 4, 4), np.uint8, S.get_data()); a[..., :3] = 0; S.mark_dirty()
        B = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); b = cairo.Context(B); b.set_source_rgb(1, 1, 1); b.paint(); b.set_source_surface(S, 0, 0); b.paint(); S = B
    return S

def strip(fn, black, tile, n=3):
    k = tile / W; th = int(H * k); pad = 12
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, n * tile + (n + 1) * pad, th + 2 * pad + 30); c = cairo.Context(S); c.set_source_rgb(.85, .85, .85); c.paint()
    for i in range(n):
        F_ = frame(fn, i + 1, black); c.save(); c.translate(pad + i * (tile + pad), pad + 30); c.scale(k, k); c.set_source_surface(F_, 0, 0)
        c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(20); c.move_to(pad + i * (tile + pad) + 6, pad + 22); c.set_source_rgb(0, 0, 0); c.show_text(str(i + 1))
    return S

if __name__ == '__main__':
    for name, fn in (('job1', hoody_hug), ('job2', lead)):
        strip(fn, True, 270).write_to_png(os.path.join(OUT, name + '_black_270.png'))
        strip(fn, False, 432).write_to_png(os.path.join(OUT, name + '_colour_432.png'))
    print('elbows:', WM.ANGLES)

# ================================================================= round 2 (13 Dec, after round 1 failed 0/2 on both jobs)
def bill(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rr(c, -30, -64, 60, 128, 6); fs(c, hx('8fdc9a'), 5); rr(c, -20, -50, 40, 100, 4); fs(c, hx('c7f6a7'), 3)
    ell(c, 0, 0, 13, 17); fs(c, hx('5bb879'), 3); c.restore()

def hoody_hug2(c, x, gy, v, with_bill=False):
    s = HS; neck = gy - 300 * s - 326 * s + 150 * s; chest = (x, neck + 150 * s)
    if v == 1:   # the pig raised to his chin, his cheek on it; the snout and ears stick out past his arms (head tilted onto it)
        px, py, k = x + 34 * s, neck + 70 * s, PIG_K * 1.1
        hoody_two_pass(c, x, gy, s, ('free', 'free'), {-1: ((x - 40 * s, py + 74 * s), 1, 'under', 1), 1: ((x + 104 * s, py + 64 * s), -1, 'under', -1)},
                       lambda c_: (piggy(c_, px, py, k), with_bill and bill(c_, px - 10 * s * k, py - 96 * s * k, .9, -.08)))
    else:        # hugged sideways at his chest like a baby: the pig sticks out past his body on one side, arms round it
        px, py, k = x + 120 * s, chest[1] - 20 * s, PIG_K * 1.05
        hoody_two_pass(c, x, gy, s, ('free', 'free'), {-1: ((x + 60 * s, py + 40 * s), 1, 'palm', 1), 1: ((x + 150 * s, py + 70 * s), -1, 'under', -1)},
                       lambda c_: (piggy(c_, px, py, k), with_bill and bill(c_, px - 10 * s * k, py - 96 * s * k, .9, -.08)))

def lead2(c, x, gy, v):
    """Hand in hand, refined: the contact at the women's hip height with a gap; everyone leans the same way (to the door, right)."""
    lift = {1: 0, 2: 26, 3: 64}[v]; poses = ((146, 6), (146, 6)) if v != 3 else ((160, 4), (160, 4))
    hL, hR = [AI.hand_at(x, gy - lift, AS, q, p) for q, p in zip((-1, 1), poses)]
    lean = .07
    for wx, key, side, hand, free in ((x - 250, 'A', 'R', hL, {'L': ((x - 250 - 90, gy - 560 * ES), 'fist', 'glass')}),
                                      (x + 250, 'B', 'L', hR, {'R': ((x + 250 + 110, gy - 420 * ES), 'fist', 'bag')})):
        c.save(); c.translate(wx, gy); c.rotate(lean); c.translate(-wx, -gy)
        arms = dict(free); arms[side] = (hand, 'fist', None)
        WM.woman(c, wx, gy, ES, key, arms=arms); c.restore()
    if lift: ell(c, x, gy + 4, 60, 10); c.set_source_rgba(0, 0, 0, .2); c.fill()
    AI.myai(c, x, gy - lift, AS, eye='happy', arms=poses, walk=(None if v == 1 else .9), rot=.1)

if __name__ == '__main__' and os.environ.get('ROUND') == '2':
    for name, fn, n in (('job1_r2', hoody_hug2, 2), ('job2_r2', lead2, 3)):
        strip(fn, True, 270, n).write_to_png(os.path.join(OUT, name + '_black_270.png'))
        strip(fn, False, 432, n).write_to_png(os.path.join(OUT, name + '_colour_432.png'))
    strip(lambda c, x, gy, v: hoody_hug2(c, x, gy, v), False, 270, 2).write_to_png(os.path.join(OUT, 'job1_r2_colour_270.png'))
    strip(lead2, False, 270, 3).write_to_png(os.path.join(OUT, 'job2_r2_colour_270.png'))

# ================================================================= round 3 = R3 anatomy & contact polish (13 Dec, after the R2 audit)
import numpy as np

def _surf(fn):
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fn(cairo.Context(S)); return S

def _lowbend(sh, tg, UP, FO):
    return max((-1, 1), key=lambda b: CV.F.ik2(sh, tg, UP, FO, b)[0][1])

def _inner(sh, el, wr):
    a1 = math.atan2(sh[1] - el[1], sh[0] - el[0]); a2 = math.atan2(wr[1] - el[1], wr[0] - el[0])
    return round(abs(math.degrees((a1 - a2 + math.pi) % (2 * math.pi) - math.pi)))

def piggy3(c, x, y, s=1.0):
    """R3: the same draft pig, the ears bigger and apart, each with a dark inner triangle (they read as ears past his arm)."""
    piggy(c, x, y, s)
    c.save(); c.translate(x, y); c.scale(s, s)
    for ex, tip in ((14, -12), (64, 6)):
        c.move_to(ex - 22, -58); c.line_to(ex + tip, -118); c.line_to(ex + 24, -60); c.close_path(); fs(c, hx('ff9bb2'), 6)
        c.move_to(ex - 10, -64); c.line_to(ex + tip * .8, -100); c.line_to(ex + 12, -65); c.close_path(); c.set_source_rgb(*hx('ea7799')); c.fill()
    c.restore()

def hoody_hug3(c, x, gy, v=1):
    """The pig on his right hip, clear of his torso: the near hand UNDER it (heel below, fingertips over its front), the far hand across
    his chest, an open palm with the thumb on its upper side. The arms painted again over the pig: their exact pixels (a diff of three
    renders), not a corridor, so no torso line comes along."""
    s = HS; neck = gy - 300 * s - 326 * s + 150 * s; chest_y = neck + 150 * s; W_ = 92 * 1.1 * s; UP, FO = 112 * s, 104 * s
    k = PIG_K * .95; px, py = x + 158 * s, chest_y - 10 * s        # right of R2; lower than R2 only as far as his under-hand still reaches it
    shL, shR = (x - (W_ - 14 * s), neck + 18 * s), (x + (W_ - 14 * s), neck + 18 * s)
    tR = (px - 8 * k, py + 52 * k); tL = (px - 64 * k, py - 26 * k)
    free = {1: (tR, _lowbend(shR, tR, UP, FO), 'under', 1), -1: (tL, _lowbend(shL, tL, UP, FO), 'palm', -1)}
    CV.FREE.clear(); CV.FREE.update(free)
    Lf = _surf(lambda c_: CV.hoody2(c_, x, gy, s, 'calm', 'light', arms=('free', 'free')))
    La = _surf(lambda c_: CV.hoody2(c_, x, gy, s, 'calm', 'light', arms=('rest', 'rest')))
    Lb = _surf(lambda c_: CV.hoody2(c_, x, gy, s, 'calm', 'light', arms=('fist', 'fist')))
    Lc = _surf(lambda c_: CV.hoody2(c_, x, gy, s, 'calm', 'light', arms=('free', 'rest')))
    Ld = _surf(lambda c_: CV.hoody2(c_, x, gy, s, 'calm', 'light', arms=('free', 'fist')))
    A = [np.ndarray((H, S.get_stride() // 4, 4), np.uint8, S.get_data())[:, :W] for S in (Lf, La, Lb, Lc, Ld)]
    near = np.any(A[0] != A[3], axis=2) & np.any(A[0] != A[4], axis=2)       # the near (under) arm: it goes BEHIND the pig, only its fingertips in front
    arm = (np.any(A[0] != A[1], axis=2) & np.any(A[0] != A[2], axis=2) & (A[0][:, :, 3] > 0)) & ~near
    st = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8, W); M = np.zeros((H, st), np.uint8); M[:, :W] = arm * 255
    MS = cairo.ImageSurface.create_for_data(M, cairo.FORMAT_A8, W, H, st)
    c.set_source_surface(Lf, 0, 0); c.paint()
    piggy3(c, px, py, k)
    c.set_source_surface(Lf, 0, 0); c.mask_surface(MS, 0, 0)
    for q, sh in ((1, shR), (-1, shL)):
        tg, bd = free[q][:2]; el, wr = CV.F.ik2(sh, tg, UP, FO, bd); ELB[('hoody', q)] = _inner(sh, el, wr)
        if q == 1:
            n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; CV.under_grip(c, wr, ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n), 60 * s, CV.SKIN_H, 'tips')
    CV.FREE.clear()

ELB = {}
LEAN = .07
OPT = {'A': (158, {1: (150, (124, 0), -1.2), 2: (172, (128, -6), -1.2), 3: (196, (132, -12), -1.2)}),   # option A: the women apart (the R2 gap), the robot higher in the air
       'B': (132, {1: (96, (118, 0), -1.2), 2: (118, (124, -6), -1.2), 3: (142, (130, -12), -1.2)})}    # option B: the women close, the robot overlapping them
ELB_T, PH = OPT[os.environ.get('OPT', 'B')]   # measured 13 Dec: standing, its hand reaches 288 px up at most, hers 298 down at the least: every phase is off the ground    # lift, the robot's arm pose (out to the side: clear of its ear modules), the legs (apart in the air)

def _to_frame(p, o, a):
    dx, dy = p[0] - o[0], p[1] - o[1]; ca, sa = math.cos(-a), math.sin(-a)
    return (o[0] + dx * ca - dy * sa, o[1] + dx * sa + dy * ca)

def lead3(c, x, gy, v, D=None):
    """Three phases of one move (not alternatives): standing, lift, top. The women stay put; their contact arm keeps its two bones
    (no stretch), the fist closes over the robot's hand AFTER the robot is drawn."""
    DA, DB = LEAD_D; lift, pose, walk = PH[v]; poses = (pose, pose)
    hands = [AI.hand_at(x, gy - lift, AS, q, pose) for q in (-1, 1)]
    UP, FO, HW = 112 * ES, 104 * ES, 46 * ES
    setup = []
    for wx, key, side, hand, free, rot in ((x - DA, 'A', 'R', hands[0], {'L': ((x - DA - 72 * ES - 92 * ES, gy - 548 * ES + 118 * ES), 'fist', 'glass')}, LEAN),
                                           (x + DB, 'B', 'L', hands[1], {}, LEAN)):
        o = (wx, gy); hf = _to_frame(hand, o, rot); sh = (wx + (72 if side == 'R' else -72) * ES, gy - 548 * ES)
        dx, dy = hf[0] - sh[0], hf[1] - sh[1]; n = math.hypot(dx, dy) or 1
        tg = (hf[0] - dx / n * .5 * HW, hf[1] - dy / n * .5 * HW)               # the wrist short of the robot's hand: the fist's middle lands on it
        arms = dict(free); arms[side] = (tg, 'fist', None); setup.append((wx, key, side, rot, sh, tg))
        c.save(); c.translate(wx, gy); c.rotate(rot); c.translate(-wx, -gy); WM.woman(c, wx, gy, ES, key, arms=arms); c.restore()
    if lift: ell(c, x, gy + 4, 60, 10); c.set_source_rgba(0, 0, 0, .2); c.fill()
    AI.myai(c, x, gy - lift, AS, eye='happy', arms=poses, walk=walk, rot=.1)
    for wx, key, side, rot, sh, tg in setup:                                    # her fist again, over the robot's hand
        wr, d, hw, sk, ts, shape = WM.HANDS[(key, side)]
        c.save(); c.translate(wx, gy); c.rotate(rot); c.translate(-wx, -gy); CV.mitt(c, 'fist', wr, d, hw, sk, ts, lw=5); c.restore()
        (el, wr2), _ = WM._ik(sh, tg, UP, FO); ELB[(key, v)] = _inner(sh, el, wr2)

def _pick_D(x=W / 2, gy=1500):
    UP, FO = 112 * ES, 104 * ES; best = None
    out = []
    for q, side, key in ((-1, 'R', 'A'), (1, 'L', 'B')):
      best = None
      for D in range(110, 420, 2):
        angs = []
        for v in (1, 2, 3):
            lift, pose, _ = PH[v]
            if True:
                hand = AI.hand_at(x, gy - lift, AS, q, pose); wx = x + q * D; hf = _to_frame(hand, (wx, gy), LEAN)
                sh = (wx + (72 if side == 'R' else -72) * ES, gy - 548 * ES); dist = math.hypot(hf[0] - sh[0], hf[1] - sh[1]) - 23 * ES
                cosv = (UP * UP + FO * FO - dist * dist) / (2 * UP * FO); angs.append(180 if cosv < -1 else math.degrees(math.acos(max(-1, min(1, cosv)))))
        sc = max(abs(a - ELB_T) for a in angs)
        if best is None or sc < best[0]: best = (sc, D, [round(a) for a in angs])
      out.append(best)
    return out

if __name__ == '__main__' and os.environ.get('ROUND') == '3':
    WM.GLASS_K = 1.3
    pk = _pick_D(); LEAD_D = (pk[0][1], pk[1][1]); print('D', pk)
    strip(hoody_hug3, True, 270, 1).write_to_png(os.path.join(OUT, 'job1_r3_black_270.png'))
    strip(hoody_hug3, False, 432, 1).write_to_png(os.path.join(OUT, 'job1_r3_colour_432.png'))
    o = os.environ.get('OPT', 'B')
    strip(lead3, True, 270, 3).write_to_png(os.path.join(OUT, f'job2_r3{o}_black_270.png'))
    strip(lead3, False, 432, 3).write_to_png(os.path.join(OUT, f'job2_r3{o}_colour_432.png'))
    print('elbows', ELB)

# ================================================================= R3-A (13 Dec, grill pick 1: high and apart, real reach; the robot's tilt counted)
ROT = 0.0                                                                # R3-A: level (a 0.1 tilt lifted one hand 38 px: one woman folded, the other straight)
LEAN4 = .03                                                              # the lean toward the door kept small; the direction comes from the motion in shot 11

def hand_rot(x, gy, s, q, pose, rot, walk):
    """hand_at with myai's own transform: translate (x, gy), rotate, lift by 280 s + its step bob."""
    _, _, (hx_, hy), _ = AI.arm_points(q, pose)
    bob = abs(math.sin(walk)) * 8 * s if walk is not None else 0
    vx, vy = hx_ * s, -280 * s - bob + hy * s; ca, sa = math.cos(rot), math.sin(rot)
    return x + vx * ca - vy * sa, gy + vx * sa + vy * ca

def _contact(x, gy, wx, side, hand, rot):
    """Her contact target (wrist) and the inner elbow, in her leaned frame; None if out of reach."""
    UP, FO, HW = 112 * ES, 104 * ES, 46 * ES
    hf = _to_frame(hand, (wx, gy), rot); sh = (wx + (72 if side == 'R' else -72) * ES, gy - 548 * ES)
    dx, dy = hf[0] - sh[0], hf[1] - sh[1]; n = math.hypot(dx, dy) or 1
    tg = (hf[0] - dx / n * .5 * HW, hf[1] - dy / n * .5 * HW); d = math.hypot(tg[0] - sh[0], tg[1] - sh[1])
    if d > (UP + FO) * .995: return tg, None
    cosv = (UP * UP + FO * FO - d * d) / (2 * UP * FO); return tg, math.degrees(math.acos(max(-1, min(1, cosv))))

D4 = 250
POSE4 = {1: ((124, 0), -1.2), 2: ((128, -6), -1.2), 3: ((116, 36), -1.2)}   # T7 (20 Dec, audit): phase 3's arms 132 -> 116 deg, out to the side, the women's fists off its head
POSE4_T7 = [None]   # T7 (20 Dec): an opt-in phase-3 pose (the arms more out to the side, the women's fists off its head)   # hands round (13 Dec): phase 3 (shot 11) the robot's raised elbows bent 36 deg, pointing out and down
TGT4 = {1: 160, 2: 148, 3: 136}                              # lifting = bending the elbows (the audit's phase 2: the contact stays, the elbows fold)

def solve4(x=W / 2, gy=H - 120):
    """Each woman her own distance (the robot's tilt raises one hand, the lean moves her shoulder), fixed over the three phases; per phase the lift."""
    best = None
    for DA in range(180, 404, 8):
        for DB in range(180, 404, 8):
            tot, last, ph = 0, 0, {}
            for v in (1, 2, 3):
                pose, walk = POSE4[v]; bv = None
                for lift in range(last + 8, 360, 3):
                    hs = [hand_rot(x, gy - lift, AS, q, pose, ROT, walk) for q in (-1, 1)]
                    ea = _contact(x, gy, x - DA, 'R', hs[0], LEAN4)[1]; eb = _contact(x, gy, x + DB, 'L', hs[1], LEAN4)[1]
                    if ea is None or eb is None: continue
                    sc = max(abs(ea - TGT4[v]), abs(eb - TGT4[v]))
                    if bv is None or sc < bv[0]: bv = (sc, lift, 0, round(ea), round(eb))
                if bv is None: tot = 999; break
                ph[v] = bv; last = bv[1]; tot = max(tot, bv[0])
            if best is None or tot < best[0]: best = (tot, DA, DB, ph)
    global DAB; DAB = best[1:3]; print('D', DAB, 'worst', round(best[0]))
    return best[3]

def _old_solve4(x=W / 2, gy=H - 120):
    out = {}; last = 0
    for v in (1, 2, 3):
        pose, walk = POSE4[v]; best = None
        for lift in range(last + 6, 420, 2):
            for dxr in range(-40, 41, 4):
                hs = [hand_rot(x + dxr, gy - lift, AS, q, pose, ROT, walk) for q in (-1, 1)]
                ea = _contact(x, gy, x - D4, 'R', hs[0], LEAN4)[1]; eb = _contact(x, gy, x + D4, 'L', hs[1], LEAN4)[1]
                if ea is None or eb is None: continue
                sc = max(abs(ea - TGT4[v]), abs(eb - TGT4[v]))
                if best is None or sc < best[0]: best = (sc, lift, dxr, round(ea), round(eb))
        out[v] = best; last = best[1]
    return out

def lead4(c, x, gy, v):
    sc, lift, dxr, _, _ = SOL4[v]; pose, walk = POSE4[v]; rx = x + dxr
    hands = [hand_rot(rx, gy - lift, AS, q, pose, ROT, walk) for q in (-1, 1)]
    setup = []
    DA, DB = DAB
    shA = (x - DA - 72 * ES, gy - 548 * ES)                                                # hands round: her glass hand at 0.62 of her reach, down and out (was 0.36, folded)
    gA = (shA[0] - .2 * 134 * ES, shA[1] + 134 * ES)
    for wx, key, side, hand, free in ((x - DA, 'A', 'R', hands[0], {'L': (gA, 'fist', 'glass')}),
                                      (x + DB, 'B', 'L', hands[1], {})):
        tg, e = _contact(x, gy, wx, side, hand, LEAN4); arms = dict(free); arms[side] = (tg, 'fist', None); setup.append((wx, key, side))
        c.save(); c.translate(wx, gy); c.rotate(LEAN4); c.translate(-wx, -gy); WM.woman(c, wx, gy, ES, key, arms=arms); c.restore()
        ELB[(key, v)] = round(e)
    ell(c, rx, gy + 4, 60, 10); c.set_source_rgba(0, 0, 0, .2); c.fill()
    AI.myai(c, rx, gy - lift, AS, eye='happy', arms=(pose, pose), walk=walk, rot=ROT)
    for wx, key, side in setup:
        wr, d, hw, sk, ts, shape = WM.HANDS[(key, side)]
        c.save(); c.translate(wx, gy); c.rotate(LEAN4); c.translate(-wx, -gy); CV.mitt(c, 'fist', wr, d, hw, sk, ts, lw=5)
        mid = (wr[0] + d[0] * .55 * hw, wr[1] + d[1] * .55 * hw); c.restore()
        hand = hands[0] if key == 'A' else hands[1]; m = (wx + (mid[0] - wx) * math.cos(LEAN4) - (mid[1] - gy) * math.sin(LEAN4), gy + (mid[0] - wx) * math.sin(LEAN4) + (mid[1] - gy) * math.cos(LEAN4))
        MISS[(key, v)] = round(math.hypot(m[0] - hand[0], m[1] - hand[1]))

MISS = {}
if __name__ == '__main__' and os.environ.get('ROUND') == '4':
    WM.GLASS_K = 1.3
    SOL4 = solve4(); print('solve', SOL4)
    strip(lead4, True, 270, 3).write_to_png(os.path.join(OUT, 'job2_r3A_black_270.png'))
    strip(lead4, False, 432, 3).write_to_png(os.path.join(OUT, 'job2_r3A_colour_432.png'))
    print('elbows', ELB, 'fist-to-hand miss px', MISS)
