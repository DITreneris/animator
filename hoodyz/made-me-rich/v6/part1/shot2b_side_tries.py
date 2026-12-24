"""v6 part 1, shot 2b (new, 1.5 s = 45 frames). Tomas 21 Dec: staging B, after two failed tries with the pig held up
(it hid his eye, his arms crossed, the bill came out of its side). The pig stays on the desk, where his hands already work:

  F0-8    he tips the pig onto its side (its slot turns toward MY AI), proud
  F8-26   he shakes it on the desk (rocks +-8 deg with a bounce, an anticipation up, two hard shakes, a stop): nothing
  F24     MY AI's hand starts moving: before the bill shows (it knows); its eyes open at F20 and lock on the slot at F24
  F28-32  the $100 (20 % larger) slides out of the slot toward the robot
  F31     the claw takes its far end while it is still sliding; F31-44 pulls it out and up; happy eyes again at F40
  Hoody: proud, excited, expectant, confused, worried, surprised, then relieved; his eyes on the pig, not the robot
python3 part1/shot2b.py   key stills
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5)
import cairo
import g2, g4, props as P, scene as SC
from cast import AI, AS, HS, CV
from frame0 import W, H

IN = 8
D = SC.DESK; SEAT_Y = 1250; X = SC.CHAIR_X; S = HS; GY = SEAT_Y + 300 * S
NECK = GY - 476 * S
K = g2.PIG_K
REST = (X + 158 * S + g2.F0_PIG_DX[0], D['top'] + 26 - 74 * K)        # the pig on the desk, as in frame 0
RX, RGY = REST[0] + 265, D['top'] + 4                                   # MY AI on the desk right of the pig (as frame 0): the slot turns toward it


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t


SHAKES = [(8, 0), (12, -5), (15, 8), (19, -4), (23, 9), (26, 0)]           # (frame, rock deg): anticipation, a shake, a rebound, a harder shake, the stop
BILL_K = P.SEAM_BILL_K * 1.2
# the robot's take (hands audit 21 Dec, Tomas "tvarkom"): lift shut, reach, open, grip the edge, pause, pull, out, up beside its face
LIFT, REACH, OPEN, GRAB, SQUEEZE, PULL, FREE_, SHOW = 24, 27, 29, 31, 33, 36, 39, 44
PL = P.PINCER_L * AS


def pig_state(f):
    """(centre, rotation): tipped onto its side (slot to the right), then rocked."""
    e = ease(f / IN); rot = math.pi / 2 * e
    side = (REST[0] + 10, D['top'] - 96 * K + 4); ctr = (lerp(REST[0], side[0], e), lerp(REST[1], side[1], e) - 30 * math.sin(math.pi * e))
    if f >= IN:
        for (fa, da), (fb, db) in zip(SHAKES, SHAKES[1:]):
            if fa <= f <= fb: d = lerp(da, db, ease((f - fa) / (fb - fa))); rot += math.radians(d); ctr = (ctr[0], ctr[1] - abs(d) * .9); break
    return ctr, rot


def rot_pt(c, rot, p):
    dx, dy = p[0] - c[0], p[1] - c[1]; cs, sn = math.cos(rot), math.sin(rot)
    return (c[0] + dx * cs - dy * sn, c[1] + dx * sn + dy * cs)


def draw_pig(c, ctr, rot):
    c.save(); c.translate(*ctr); c.rotate(rot); c.translate(-ctr[0], -ctr[1]); P.piggy_bank(c, ctr[0], ctr[1], K); c.restore()


def take(f, slot):
    """(pincer tip, pincer angle, opening, bill right end or None, bill angle). The bill's right end is out of the slot from
    OPEN; from GRAB it is between the fingers and goes where the tip goes."""
    L = 220 * BILL_K; h0 = AI.hand_at(RX, RGY, AS, -1, g2.ROBOT_REST)
    edge = (slot[0] + 26, slot[1])                                                    # the bill's edge, just out
    up = (RX - 175 * AS, RGY - 300 * AS)                                               # beside its face, to the left of the head
    if f < LIFT: return None
    if f < REACH: e = ease((f - LIFT) / (REACH - LIFT)); tip = (lerp(h0[0], RX - 60 * AS, e), lerp(h0[1], RGY - 150 * AS, e)); return tip, math.pi * .8, 0, None, 0
    if f < GRAB:
        e = ease((f - REACH) / (GRAB - REACH)); a = (RX - 60 * AS, RGY - 150 * AS); tip = (lerp(a[0], edge[0], e), lerp(a[1], edge[1], e))
        opn = .55 * ease((f - REACH) / (OPEN - REACH)) if f < OPEN else .55
        bill = (slot[0] + 26 * ease((f - OPEN) / (GRAB - OPEN)), slot[1]) if f >= OPEN else None
        return tip, math.pi, opn, bill, 0
    if f < PULL: return edge, math.pi, .55 * (1 - ease((f - GRAB) / 2)), edge, 0        # it shuts on the edge, then holds still (the pause)
    if f < FREE_:
        e = ease((f - PULL) / (FREE_ - PULL)); tip = (lerp(edge[0], slot[0] + L + 10, e), edge[1]); return tip, math.pi, 0, tip, 0
    e = ease((f - FREE_) / (SHOW - FREE_)); a = (slot[0] + L + 10, edge[1]); tip = (lerp(a[0], up[0], e), lerp(a[1], up[1], e))
    return tip, math.pi + .5 * e, 0, tip, .5 * e


def solve_hand(hand_t, prev=None):
    """The arm pose whose hand centre is nearest hand_t, with the elbow BELOW the wrist (the audit: no folded white triangle)."""
    best = None
    for a1 in range(0, 181, 3):
        for a2 in range(-150, 151, 3):
            if not g2.robot_pose_ok(-1, (a1, a2)): continue
            (sx, sy), (ex, ey), (hx_, hy), _ = AI.arm_points(-1, (a1, a2))
            if ey < hy - 4: continue                                                    # local y grows down: the elbow not above the hand
            h = AI.hand_at(RX, RGY, AS, -1, (a1, a2)); d = math.hypot(h[0] - hand_t[0], h[1] - hand_t[1])
            d += .6 * max(0, abs(a2) - 35)                                             # an open elbow (a fold reads as a white V)
            if prev: d += .05 * (abs(a1 - prev[0]) + abs(a2 - prev[1]))
            if best is None or d < best[0]: best = (d, (a1, a2), h)
    return best


def hoody_face(f):
    for fa, e in ((0, 'happy'), (IN, 'greedy'), (14, 'hopeful'), (20, 'doubt'), (26, 'worried'), (OPEN, 'shock'), (FREE_, 'happy'), (42, 'hopeful')):
        if f >= fa: cur = e
    return cur


_PREV = {}
def frame(f, out=None):
    Sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(Sf)
    SC.home(c); P.laptop(c, g2.LAPTOP_X[0], D['top'] + 24, .5, 'open_back')
    ctr, rot = pig_state(f)
    slot = rot_pt(ctr, rot, (ctr[0] - 16 * K, ctr[1] - 70 * K))
    tk = take(f, slot); L = 220 * BILL_K
    if f < 20: eye, look = 'happy', (-14, 6)
    elif f < FREE_: eye, look = ('open' if f < LIFT else 'focus'), (-22, 12)
    else: eye, look = 'happy', (-10, 2)
    pose = None
    if tk:
        tip, ang = tk[0], tk[1]; hand_t = (tip[0] - math.cos(ang) * PL, tip[1] - math.sin(ang) * PL)
        b = solve_hand(hand_t, _PREV.get(f - 1)); pose = b[1]; _PREV[f] = pose
    AI.myai(c, RX, RGY, AS, eye=eye, look=look, arms=(None if pose else g2.ROBOT_REST, g2.ROBOT_REST))   # the taking arm drawn later, whole
    # Hoody: the upper hand grips the pig's rump end, the lower palm holds its lower side (both locked to the pig)
    xh = X; shL, shR = (xh - (92 * 1.1 * S - 14 * S), NECK + 18 * S), (xh + (92 * 1.1 * S - 14 * S), NECK + 18 * S)
    tR = rot_pt(ctr, rot, (ctr[0] - 84 * K, ctr[1] + 26 * K)); tL = rot_pt(ctr, rot, (ctr[0] + 36 * K, ctr[1] + 80 * K))
    free = {1: (tR, g2._lowbend(shR, tR, g2.UP_H, g2.FO_H, 1), None, -1), -1: (tL, g2._lowbend(shL, tL, g2.UP_H, g2.FO_H, -1), None, -1)}
    CV.FREE.clear(); CV.FREE.update(free); CV.hoody2(c, xh, GY, S, hoody_face(f), 'light', arms=('free', 'free')); CV.FREE.clear()
    c.save(); c.rectangle(0, D['top'] + 2, D['x1'] + 20, H); c.clip(); SC.home(c); c.restore()
    c.save(); c.translate(ctr[0], D['top'] + 6); c.scale(1, .18); c.arc(0, 0, 100 * K, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.1, .12, .2, .2); c.fill()
    if pose:
        hd = AI.hand_at(RX, RGY, AS, -1, pose)
        P.pincer(c, hd[0], hd[1], AS, tk[1], 'back', tk[2])                           # the finger behind the bill
    if tk and tk[3]:                                                                  # the bill: its right end at the grip, the rest toward the slot (inside the pig clipped while in it)
        end, ba = tk[3], tk[4]; ctr_b = (end[0] - (L / 2 - 8) * math.cos(ba), end[1] - (L / 2 - 8) * math.sin(ba))
        c.save()
        if f < FREE_: c.rectangle(slot[0], 0, W, H); c.clip()
        P.bill(c, ctr_b[0], ctr_b[1], BILL_K, ba); c.restore()
    draw_pig(c, ctr, rot)
    g2.hug_arm(c, shL, tL, S, -1); g2.hug_arm(c, shR, tR, S, 1)
    if pose:
        g2.robot_arm_v2(c, RX, RGY, pose, 0.0)                                         # the arm whole, over his sleeve
        P.pincer(c, hd[0], hd[1], AS, tk[1], 'front', tk[2])                          # the finger in front of the bill
    if out: Sf.write_to_png(out)
    return Sf


_CAM = []
def cam():
    """Shot 1's camera (frame 0's seam camera), so 2b sits in the same framing."""
    if not _CAM:
        g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); _CAM.append(g4.seam_cam(g2.CLAW0[0]))
    return _CAM[0]


def shot2b(lf):
    S_ = frame(lf); return (lambda c: (c.set_source_surface(S_, 0, 0), c.paint())), cam()


def still(fs=(0, 4, 12, 24, 28, 31, 33, 36, 39, 44)):
    from PIL import Image, ImageDraw
    os.makedirs(os.path.join(HERE, 'keys'), exist_ok=True)
    sheet = Image.new('RGB', (270 * len(fs), 510), 'white'); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(fs):
        M, z = shot2b(f); s, _ = g4.render((2, 'x', M, z, 'OUR MONEY', {}, [], False)); p = '/tmp/s2b_%02d.png' % f; s.write_to_png(p)
        sheet.paste(Image.open(p).convert('RGB').resize((270, 480)), (i * 270, 26)); d.text((i * 270 + 6, 6), 'F%d' % f, fill='black')
    sheet.save(os.path.join(HERE, 'keys', 'shot2b_keys.png'))


if __name__ == '__main__':
    still()
