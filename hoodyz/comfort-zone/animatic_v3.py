"""Comfort Zone - animatic v3 (29 Nov), 340 frames (11.3 s). animatic_v2.py untouched. Tomas's picks after the v2 video cold test
(3 of 5 beats; the motive misread the same way a third time -> change the gesture), all a:
  1 the motive is an object: a close insert of Eva's phone screen, REC on, him in its frame - at the start (0.47 s, he poses with
    the fist) and at the end (he sees it and the hero face snaps on; the shutter's flash becomes the photo card);
  2 the robot hops up onto the seat (an arc, the shadow climbs with it), then the squash and the cushion dip;
  3 medal no. 1: one clear look - on the lap the robot looks down at it and it glints (0.3 s);
  4 the lightning hits the hook beside the medal (flash and sparks there), the soot lands on him after.
v2 notes:
  1 hope, then the medal passes his palm, in one close shot: the medal glints, he notices and grins, reaches for it; the
    lightning knocks it up; he raises his palm to catch it; it passes over his fingertips by a hair, he grabs air, his eyes
    follow it out of frame; it drops onto the robot in the island shot and only then IT WON x2 pops;
  2 the motive, two looks at Eva's phone: at the start he turns to her phone and poses (the hero fist); at the end she raises
    the phone, he sees it, and the hero face snaps on (frame 0's pose). Eva is drawn mirrored so her phone points at him
    (eva2's phone hand was built for a partner on her left), with a blinking red REC light while she films;
  3 in-betweens: the robot lowers onto the sofa (squash, the cushion dips), pulls the plaid onto its lap; the cat wakes,
    hops onto the lap and snuggles; Hoody has three states (confident, hope, quiet humiliation) - no repeated shock pose;
  4 the chalked motto straight, in two lines, bigger: LEAVE YOUR / COMFORT ZONE! (world_v4);
  5 after this round: a silent video and a cold test from it.
  python3 animatic_v3.py strips | keys | mute DIR"""
import os, sys, math, cairo, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import world_v3 as Wd3
import cast_cz2 as CZ2
import keys_v2 as K2, keys_v1 as K1, world_v4 as Wd
for _m in (Wd3, K1, K2): _m.CV = CZ2                                    # one rig module everywhere (cast_cz + the 'free' arm target)
from world_v3 import F, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, HX, EX, AX, SOFA, SIGN, CAM0
from keys_v1 import TL, KP, FEET, slipper, cup, bolt, soot, hoody_at, scr, SEAT_Y, sofa_back_only
CV = CZ2

NF = 340
def ss(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def seg(n, a, b): return max(0., min(1., (n - a) / float(b - a)))
def lerp(a, b, t): return a + (b - a) * t
def lerp2(p, q, t): return (lerp(p[0], q[0], t), lerp(p[1], q[1], t))
def lerp3(p, q, t): return tuple(lerp(a, b, t) for a, b in zip(p, q))
def keyed(n, ks):
    """Piecewise smooth path through (frame, (x, y)) keys (Catmull-Rom)."""
    if n <= ks[0][0]: return ks[0][1]
    if n >= ks[-1][0]: return ks[-1][1]
    for i in range(len(ks) - 1):
        a, b = ks[i], ks[i + 1]
        if a[0] <= n <= b[0]:
            p0 = ks[max(0, i - 1)][1]; p1, p2 = a[1], b[1]; p3 = ks[min(len(ks) - 1, i + 2)][1]; t = (n - a[0]) / float(b[0] - a[0])
            return tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1))

CAMW, CAMH = K2.CAMW, K2.CAMH
CAMI = (1.72, 0, 410)
CAMR = (1.45, 330, 330)
CAMP = (1.7, 560, 230)
CAMC = (.95, 0, -255)
EX2 = K2.EX2
SL = ((612, GL + 6), (650, GL + 12))
PRIZE_ON = (SIGN[0] + 66, SIGN[1] + 68 + 50)
SX = 745                                                                # his place at the sign

# ---------------- the camera: hold, then ease (6-frame eases are the cuts)
CAMS = [(0, CAM0), (28, CAM0), (42, CAMW), (62, CAMW), (68, CAMR), (98, CAMR), (104, CAMH), (112, CAMH), (118, CAMI), (160, CAMI),
        (166, CAMH), (206, CAMH), (212, CAMI), (240, CAMI), (246, CAMP), (266, CAMP), (272, CAMC), (339, CAMC)]
def cam(n):
    for (a, ca), (b, cb) in zip(CAMS, CAMS[1:]):
        if a <= n <= b: return lerp3(ca, cb, ss(seg(n, a, b)))
    return CAMS[-1][1]

# ---------------- Hoody's arms: named targets (cast_cz2's formulas, 'light' rig) and in-betweens through the 'free' target
def _rig(x):
    s = HS; waist = GL - 300 * s; hy = waist - 326 * s; neck = hy + 150 * s; Wb = 92 * 1.1 * s
    return s, waist, neck, (lambda q: (x + q * (Wb - 14 * s), neck + 18 * s))
def target(name, q, x):
    s, waist, neck, shf = _rig(x); sh = shf(q)
    return {'rest': ((x + q * 116 * s, waist + 56 * s), -q, 'mitt', q),
            'ease': ((x + q * 98 * s, waist + 40 * s), -q, 'mitt', q),
            'hip': ((x + q * 100 * s, waist - 16 * s), -q, 'mitt', -q),
            'pointfwd': ((sh[0] + q * 144 * s, sh[1] - 4 * s), q, 'point', -q),
            'diag2': ((sh[0] + q * 112 * s, sh[1] - 150 * s), q, 'fist', -q),
            'reach': ((sh[0] + q * 196 * s, sh[1] + 10 * s), q, 'palm', -1),       # towards the medal on its hook, the palm open
            'catch': ((sh[0] + q * 150 * s, sh[1] + 44 * s), q, 'palm', -1),       # the palm out at chest height, under the sign: catch it
            'grab': ((sh[0] + q * 150 * s, sh[1] + 44 * s), q, 'fist', -q)}[name] # ... closed on nothing
def arms(x, left, right):
    """left / right: a target name or (a, b, t). Returns the names for hoody2 (in-betweens go through FREE)."""
    out = []
    for q, sp in ((-1, left), (1, right)):
        if isinstance(sp, str) and sp in ('reach', 'catch', 'grab'): sp = (sp, sp, 1.)
        if isinstance(sp, str): out.append(sp); continue
        a, b, t = sp; ta, tb = target(a, q, x), target(b, q, x)
        pick = tb if t >= .5 else ta
        CV.FREE[q] = (lerp2(ta[0], tb[0], ss(t)), pick[1], pick[2], pick[3]); out.append('free')
    return tuple(out)

# ---------------- Eva, mirrored: her phone hand points at him (right)
def eva_m(c, x, expr, pose='out2', gaze=0, lean=0.):
    c.save(); c.translate(x, GL); c.scale(-1, 1); c.rotate(-lean); c.translate(-x, -GL)
    if pose == 'selfie': CV.eva2(c, x, GL, HS, expr, pose='selfie', gaze=-gaze, flash=0.0)
    else: CV.eva2(c, x, GL, HS, expr, pose=pose, gaze=-gaze)
    c.restore()
def eva_phone(x, pose='out2'):
    s = HS; hy = GL - 690 * s; sh_y = hy + 112 * s
    return {'out2': (x + 182 * s, sh_y + 46 * s), 'selfie': (x + 196 * s, hy - 44 * s)}[pose]
def rec(c, x, n):
    if (n // 8) % 2: return
    px, py = eva_phone(x); ell(c, px + 4, py - 20, 7, 7); c.set_source_rgb(*hx('ff3b30')); c.fill()
    ell(c, px + 4, py - 20, 14, 14); c.set_source_rgba(1, .23, .19, .3); c.fill()

def eva(c, n):
    if n < 104: x, ex, pose, gz = EX, ('charmed' if 40 <= n < 62 else 'evacalm'), 'out2', 26
    elif n < 130: x, ex, pose, gz = lerp(EX, EX2, ss(seg(n, 104, 120))), 'charmed', 'low', 26     # on the island her phone is down (held out it crossed the robot)
    elif n < 212: x, ex, pose, gz = EX2, 'laugh' if n >= 142 else 'charmed', 'low', 26
    elif n < 224: x, ex, pose, gz = EX2, 'shock', 'low', 26
    elif n < 244:
        x = EX2 + 10; eva_m(c, x, 'laugh', 'selfie', gaze=10, lean=.08)
        if 228 <= n < 234: px, py = eva_phone(x, 'selfie'); K2.phone_glow(c, px, py - 30, 1 - seg(n, 228, 234) * .5)
        return
    elif n < 298: x, ex, pose, gz = EX2, 'amused', 'low', 0
    else: x, ex, pose, gz = EX2 + 20 * ss(seg(n, 298, 304)), 'evacalm', 'out2', 26
    eva_m(c, x, ex, pose, gz)
    if pose == 'out2': rec(c, x, n)

# ---------------- the cat: a clearer silhouette (big ears, curled tail, whiskers); asleep / awake / snuggling
TAB, TAB_D, PINK, CREAM = hx('e8a04a'), hx('b56f22'), hx('f29aa6'), hx('fbe7c6')
def cat2(c, x, y, s=.62, state='asleep', look=1, tilt=0.):
    c.save(); c.translate(x, y); c.scale(s, abs(s))                      # s < 0: facing left
    c.move_to(-82, -26); c.curve_to(-150, -30, -150, -110, -108, -132); c.curve_to(-96, -140, -84, -130, -92, -118)   # the tail, curled up
    c.set_source_rgb(*INK); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*TAB); c.set_line_width(14); c.stroke()
    ell(c, 0, -34, 92, 42); fs(c, TAB, 8)                                                       # the loaf
    for i in range(4): c.arc(-50 + i * 28, -56, 20, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*TAB_D); c.set_line_width(7); c.stroke()
    for q in (0, 1): ell(c, 40 + q * 30, -2, 18, 10); fs(c, CREAM, 6)                            # front paws
    hy_ = -50 - (34 if state in ('awake', 'snuggle') else 0)
    c.save(); c.translate(70, hy_); c.rotate(tilt)
    for q in (-1, 1):                                                                           # ears: big, with pink
        c.move_to(q * 38, -18); c.line_to(q * 34, -76); c.line_to(q * 6, -34); c.close_path(); fs(c, TAB, 7)
        c.move_to(q * 30, -26); c.line_to(q * 30, -60); c.line_to(q * 14, -36); c.close_path(); c.set_source_rgb(*PINK); c.fill()
    ell(c, 0, 0, 48, 40); fs(c, TAB, 8)
    ell(c, 0, 16, 22, 15); c.set_source_rgb(*CREAM); c.fill()
    c.move_to(-6, 8); c.line_to(6, 8); c.line_to(0, 15); c.close_path(); c.set_source_rgb(*PINK); c.fill()
    for q in (-1, 1):
        for k in (-1, 0, 1): c.move_to(q * 22, 16 + k * 6); c.line_to(q * 62, 10 + k * 12); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        if state == 'awake': ell(c, q * 17 + look * 4, -4, 8, 10); c.set_source_rgb(*INK); c.fill()
        elif state == 'snuggle': c.arc(q * 17, 0, 9, math.pi + .3, 2 * math.pi - .3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()   # happy ^ ^
        else: c.arc(q * 17, -4, 9, .2, math.pi - .2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore(); c.restore()
CAT0, CATL = (SOFA[0] + 105, GL - 128), (290 + 10, SEAT_Y - 16)       # on the lap it faces left: its head beside the robot's chest

# ---------------- the robot
RX = 290
def plaid(c, cx, cy, w, h, rot):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.translate(-w / 2, -h / 2); rr(c, 0, 0, w, h, 18); fs(c, hx('c23b33'), 7)
    c.save(); rr(c, 0, 0, w, h, 18); c.clip()
    for k in range(1, int(w / 30) + 1): c.rectangle(k * 30 - 4, 0, 8, h)
    for k in range(1, 4): c.rectangle(0, k * h / 4 - 4, w, 7)
    c.set_source_rgba(1, .92, .8, .55); c.fill(); c.restore(); c.restore()
PL_BACK, PL_LAP = ((SOFA[0] + 60 + 75, GL - 250 - 8 + 48), 150, 96, .04), ((RX, SEAT_Y - 34 + 46), 192, 92, 0.)

def robot(c, n):
    if n < 122:                                                        # standing, walking, stepping in, sitting down
        gy, sq = GL, 1.
        if n < 60: x, kw = AX, dict(eye='happy', look=(16, -10))
        elif n < 72: x, kw = lerp(AX, 600, seg(n, 60, 72)), dict(eye='happy', walk=n * .6, look=(14, -8))
        elif n < 86: x, kw = 600, dict(eye='happy', look=(0, 18), arms=('down', 'down'))
        elif n < 92: x, kw = 600, dict(eye='happy', arms=('hold', 'hold'), look=(-8, 10))
        elif n < 106: x, kw = lerp(600, RX, seg(n, 92, 106)), dict(eye='happy', walk=n * .6, arms=('hold', 'hold'))
        else:
            x, kw = RX, dict(eye='happy', arms=('hold', 'hold'), look=(0, 4))
            k = seg(n, 114, 122); gy = lerp(GL, SEAT_Y + 40, ss(k)) - 70 * math.sin(math.pi * k)   # a hop up onto the seat
        shy = lerp(GL, SEAT_Y + 40, ss(seg(n, 114, 122)))                # the shadow climbs onto the cushion with it
        F.shadow(c, x, 44, shy); A.myai(c, x, gy, AS, **kw); Wd.medals(c, x, gy, AS, 1)
        if n >= 78:
            for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, x + q * 26 * AS, gy - 4, AS * 1.15, q, 1.1)
        if n >= 86: h = A.hand_at(x, gy, AS, 1, 'hold'); cup(c, h[0] + 6, h[1] - 6)
        return
    gy = SEAT_Y + 40
    land = 222 <= n < 232
    n2 = 2 if n >= 218 else 1
    glint = 1 - seg(n, 218, 230) if 218 <= n < 230 else 0
    talk = abs(math.sin((n - 140) * 1.1)) if 140 <= n < 154 else 0.
    arms_ = ('hold', 'wave') if 226 <= n < 300 and (n // 10) % 2 == 0 else ('hold', 'hold')
    eye = 'open' if 214 <= n < 222 else 'happy'
    look = (0, 16) if (214 <= n < 226 or 131 <= n < 140) else ((-10, -10) if 140 <= n < 160 else (16, -6))   # 131-140: it admires medal no. 1
    sq = 1 - .1 * math.sin(math.pi * seg(n, 122, 128))                 # the squash as it lands on the cushion
    c.save(); c.translate(RX, gy); c.scale(1 + (1 - sq) * .6, sq); c.translate(-RX, -gy)
    A.myai(c, RX, gy, AS, eye=eye, arms=arms_, look=look, talk=talk)
    c.restore()
    x0, x1 = SOFA
    c.save(); c.rectangle(RX - 120, GL - 140, 240, 120); c.clip(); rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    dip = math.sin(math.pi * seg(n, 122, 132))                          # the cushion dips under it
    c.save(); c.translate(RX, GL - 120); c.scale(1, .3); c.arc(0, 0, 110, 0, math.pi); c.restore(); c.set_source_rgba(.2, .3, .15, .25 + .35 * dip); c.set_line_width(8); c.stroke()
    k = ss(seg(n, 124, 132)); (pa, wa, ha, ra), (pb, wb, hb, rb) = PL_BACK, PL_LAP          # it pulls the plaid off the back onto its lap
    pc = lerp2(pa, pb, k); pc = (pc[0], pc[1] - 40 * math.sin(math.pi * k))
    plaid(c, pc[0], pc[1], lerp(wa, wb, k), lerp(ha, hb, k), lerp(ra, rb, k))
    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, RX + q * 34, SEAT_Y + 66, AS * 1.15, q, 1.1)
    cat_on_lap(c, n)
    Wd.medals(c, RX, gy - 16, AS, n2, glint)
    if 132 <= n < 141:                                                 # medal no. 1 glints under its look
        g1 = math.sin(math.pi * seg(n, 132, 141)); mx, my = RX, gy - 16 - 280 * AS + 196 * AS
        for a in range(8):
            t = a * math.pi / 4 + .3; c.move_to(mx + 34 * math.cos(t), my + 34 * math.sin(t)); c.line_to(mx + (36 + 30 * g1) * math.cos(t), my + (36 + 30 * g1) * math.sin(t))
            c.set_source_rgba(1, 1, 1, .95); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if n < 226: h = A.hand_at(RX, gy, AS, 1, arms_[1]); cup(c, h[0] + 6, h[1] - 6)

def cat_on_lap(c, n):
    if n < 132:                                                        # the hop: up off the seat, onto the lap
        k = seg(n, 122, 132); p = lerp2(CAT0, CATL, ss(k)); cat2(c, p[0], p[1] - 110 * math.sin(math.pi * k), lerp(.62, .72, k) * (1 if k < .5 else -1), 'awake', 1, -.3 * math.sin(math.pi * k)); return
    if 218 <= n < 230 or 276 <= n < 290: cat2(c, *CATL, s=-.72, state='awake', look=-1 if n < 230 else 1); return
    w = math.sin((n - 132) * .45) if n < 170 else 0                     # the snuggle: the head rubs against the robot
    cat2(c, CATL[0] - 4 * w, CATL[1], -.72, 'snuggle', tilt=.1 + .12 * w)

# ---------------- Hoody: confident -> (the wind) -> hope -> quiet humiliation; two looks at her phone
def hoody(c, n):
    if n < 24 or n >= 306:
        c.push_group(); FEET['mode'] = 'slippers' if n < 24 else 'socks'; Wd.hoody0(c, 'point'); FEET['mode'] = 'slippers'; c.pop_group_to_source(); c.paint(); return
    if n < 40: x = lerp(690, 740, ss(seg(n, 28, 40))); hoody_at(c, x, 'hero', arms(x, 'hip', 'pointfwd'), feet='socks', lean=.06, gaze=12); return
    if n < 63:                                                         # look 1: he turns to her phone and poses
        t = seg(n, 40, 46) if n < 56 else 1 - seg(n, 56, 62)
        hoody_at(c, 740, 'hero', arms(740, ('hip', 'diag2', t), 'pointfwd'), feet='socks', lean=.06 * (1 - t), gaze=lerp(12, -44, ss(t))); return   # fist up on her side, still pointing at the goal
    if n < 98: x = lerp(740, 760, ss(seg(n, 62, 80))); hoody_at(c, x, 'hero', arms(x, 'hip', 'pointfwd'), feet='socks', lean=.06, gaze=12); return
    if n < 170:                                                        # the wind and the rain: he leans into it, still pointing
        x = 760 if n < 160 else lerp(760, SX, ss(seg(n, 160, 168)))
        hoody_at(c, x, 'wince', arms(x, 'hip', 'pointfwd'), feet='socks', lean=.1 * ss(seg(n, 96, 104)) * (1 - ss(seg(n, 164, 170))), gaze=4); return
    x = SX
    if n < 190:                                                        # hope: notices the glint, grins, reaches for it
        expr = 'notices' if n < 176 else ('wince' if 186 <= n < 189 else 'hopeful')
        hoody_at(c, x, expr, arms(x, 'hip', ('pointfwd', 'reach', seg(n, 170, 178))), feet='socks', gaze=lerp(4, 34, ss(seg(n, 168, 174))))
        if n >= 191: soot(c, x, GL)                                    # the soot lands after the hit
        return
    if n < 208:                                                        # it comes to him... over his palm, by a hair; he grabs air
        if n < 198: expr, a, g = 'hopeful', ('reach', 'catch', seg(n, 190, 195)), lerp(34, 0, seg(n, 190, 198))
        else: expr, a, g = 'notices', 'grab', lerp(0, -46, ss(seg(n, 198, 204)))
        hoody_at(c, x, expr, arms(x, 'hip', a), feet='socks', gaze=g); soot(c, x, GL); return
    if n < 266: hoody_at(c, x, 'deadpan', arms(x, ('hip', 'ease', seg(n, 208, 216)), ('grab', 'rest', seg(n, 208, 218))), feet='socks', gaze=0); soot(c, x, GL); return
    x = lerp(SX, 690, ss(seg(n, 266, 278)))
    if n < 294: expr, g = ('deadpan' if n < 280 else 'sheepish'), -20
    elif n < 300: expr, g = 'dismissive', 0                             # the sigh
    else: expr, g = 'notices', -44                                     # look 2: her phone is up
    hoody_at(c, x, expr, arms(x, 'ease', 'rest'), feet='socks', gaze=g)
    if n < 278: soot(c, x, GL)

# ---------------- weather
def weather(c, n):
    hx_ = 760 if n < 160 else (lerp(760, SX, ss(seg(n, 160, 168))) if n < 266 else lerp(SX, 690, ss(seg(n, 266, 278))))
    if n < 84 or n >= 306: return
    a = ss(seg(n, 84, 92)) * (1 - ss(seg(n, 296, 306)))
    cx, cy = hx_, GL - 600
    c.push_group()
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40), (0, 24, 50)): ell(c, cx + bx, cy + by, r, r * .8); c.set_source_rgb(*hx('2a3354')); c.fill()
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40)): ell(c, cx + bx, cy + by - 8, r * .8, r * .5); c.set_source_rgb(*hx('3b4670')); c.fill()
    if 98 <= n < 160:
        r_ = random.Random(n // 2)
        for _ in range(12):
            px, py = cx + r_.uniform(-40, 240), cy + r_.uniform(60, 520); ang = r_.uniform(0, 6.28)
            c.move_to(px + 30, py - 10); c.line_to(px + 90, py - 26); c.set_source_rgba(.75, .88, 1, .5); c.set_line_width(3); c.stroke()
            c.save(); c.translate(px, py); c.rotate(ang)
            if r_.random() < .5: ell(c, 0, 0, 14, 7); fs(c, hx('d9a441'), 3)
            else: c.rectangle(-10, -8, 20, 16); fs(c, hx('f4efe6'), 3)
            c.restore()
    if n >= 124:
        r_ = random.Random(n // 2 + 7)
        for _ in range(30):
            rx, ry = cx + r_.uniform(-110, 110), cy + 50 + r_.uniform(0, 600)
            c.move_to(rx, ry); c.line_to(rx - 4, ry + 18); c.set_source_rgba(.72, .86, 1, .85); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    if 186 <= n < 190:                                                 # the lightning hits the hook, beside the medal (not him)
        hk = (PRIZE_ON[0], PRIZE_ON[1] - 34)
        g = cairo.RadialGradient(hk[0], hk[1], 10, hk[0], hk[1], 220); g.add_color_stop_rgba(0, 1, 1, .85, .55); g.add_color_stop_rgba(1, 1, 1, .85, 0)
        ell(c, hk[0], hk[1], 220, 220); c.set_source(g); c.fill(); bolt(c, SIGN[0] + 150, cy + 40, hk[0], hk[1], seed=n)
    if 186 <= n < 193:                                                 # sparks off the hook
        r_ = random.Random(5); k = seg(n, 186, 193); hk = (PRIZE_ON[0], PRIZE_ON[1] - 34)
        for _ in range(10):
            a_ = r_.uniform(0, 6.28); d_ = 30 + 120 * k * r_.uniform(.6, 1)
            c.move_to(hk[0] + d_ * math.cos(a_), hk[1] + d_ * math.sin(a_)); c.line_to(hk[0] + (d_ + 22) * math.cos(a_), hk[1] + (d_ + 22) * math.sin(a_))
            c.set_source_rgba(1, .9, .4, 1 - k); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------------- the prize in flight: up off the hook, over his palm by a hair, out to the left; then down onto the robot
MK = .8
FLY = [(188, (PRIZE_ON[0], PRIZE_ON[1] + 74 * .62)), (191, (968, 918)), (194, (932, 908)), (197, (900, 910)), (199, (862, 918)), (201, (760, 926)), (203, (640, 922)), (205, (480, 916)), (207, (330, 910))]   # under the sign: never over its words
BEHIND = (200, 203)                                                      # it passes behind his head (it never covers his face)
LAND = (RX + 40 * AS, SEAT_Y + 40 - 280 * AS + 196 * AS)
DROP = [(210, (430, 330)), (214, (380, 760)), (218, LAND)]
def medal_at(c, p, k, spin):
    c.save(); c.translate(*p); c.rotate(spin); c.translate(-p[0], -p[1]); Wd.prize(c, p[0], p[1] - 74 * k, k); c.restore()
def prize(c, n, layer='front'):
    if (BEHIND[0] <= n < BEHIND[1]) != (layer == 'behind'): return
    if 188 <= n < 208:
        p = keyed(n, FLY); medal_at(c, p, lerp(.62, MK, seg(n, 188, 192)), .5 * math.sin((n - 188) * .5))
        if n >= 199:                                                   # speed streaks once it is past him
            c.move_to(p[0] + 40, p[1]); c.line_to(p[0] + 140, p[1] + 6); c.set_source_rgba(1, .95, .6, .5); c.set_line_width(6); c.stroke()
    elif 210 <= n < 218:
        p = keyed(n, DROP); medal_at(c, p, lerp(MK, .87, seg(n, 210, 218)), .3 * math.sin((n - 210) * .7))

def scene(n, bubbles=True, bar=True, camo=None, plain=False):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = camo or cam(n); c.save(); c.scale(z, z); c.translate(-wx, -wy)
    glow = 1 + .35 * ss(seg(n, 122, 138)) + .1 * ss(seg(n, 218, 230))
    Wd.void(c); Wd.arrow(c)
    sway = math.sin(n * .5) * .12 * (1 - seg(n, 30, 60)) if n >= 12 else 0
    if n < 188:
        Wd.sign(c, medal=False)
        px, py = PRIZE_ON; c.save(); c.translate(px, py - 30); c.rotate(sway); c.translate(-px, -(py - 30)); Wd.prize(c, px, py, k=.62); c.restore()
        if 168 <= n < 186:                                             # the glint that catches his eye
            mx, my = px, py + 74 * .62; g_ = 1 - abs(n - 176) / 9
            for a in range(8):
                t = a * math.pi / 4; c.move_to(mx + 36 * math.cos(t), my + 36 * math.sin(t)); c.line_to(mx + (40 + 30 * g_) * math.cos(t), my + (40 + 30 * g_) * math.sin(t)); c.set_source_rgba(1, .95, .6, .95); c.set_line_width(5); c.stroke()
    else: Wd.sign(c, medal=False)
    for i in range(18):
        k_ = (i + n // 2) % 18; bx = SIGN[0] - 104 + 8 + (k_ % 9) * (208 - 16) / 8; by = SIGN[1] - 68 - 6 if k_ < 9 else SIGN[1] + 68 + 6
        if i % 6 == 0: ell(c, bx, by, 7, 7); c.set_source_rgb(1, .9, .4); c.fill()
    if 6 <= n < 12:
        g = cairo.RadialGradient(SIGN[0], SIGN[1], 10, SIGN[0], SIGN[1], 170); g.add_color_stop_rgba(0, 1, .95, .6, .5 * (1 - abs(n - 9) / 3)); g.add_color_stop_rgba(1, 1, .9, .5, 0)
        ell(c, SIGN[0], SIGN[1], 170, 120); c.set_source(g); c.fill()
    motto = (1 - ss(seg(n, 24, 29))) if bubbles else 0                    # the first second; gone before the camera moves it past y 1600
    Wd.island(c, glow, motto); Wd.lamp(c, glow)
    if 22 <= n < 34:
        k_ = seg(n, 22, 34); c.save(); cx_, cy_, rx_, ry_ = Wd.ISL; c.translate(cx_, cy_); c.scale(1, ry_ / rx_)
        c.arc(0, 0, rx_ + 22, -.55 - .5 * k_, -.05 + .5 * k_); c.restore(); c.set_source_rgba(1, 1, .8, .8 * (1 - k_)); c.set_line_width(12); c.stroke()
    if n < 122: Wd.sofa(c)
    else: sofa_back_only(c)
    if n < 116: cat2(c, *CAT0, s=.62, state='asleep')
    elif n < 122: cat2(c, *CAT0, s=.62, state='awake', look=1)       # it wakes as the robot comes down on it
    if n < 86: cup(c, HX - 120, GL - 4)
    if 24 <= n < 78:
        for p in SL: slipper(c, *p)
    eva(c, n)
    robot(c, n)
    prize(c, n, 'behind')
    hoody(c, n)
    weather(c, n)
    prize(c, n)
    c.restore()
    if plain: return S
    if bubbles:
        if 140 <= n < 160:
            tip = scr(cam(n), (RX + 92 * AS + TL.GAP, SEAT_Y + 40 - 288 * AS))
            TL.bubble(c, ['COMFY!'], n - 140, tip, cy=760, cx=640, size=60, bend=.1)
        if 248 <= n < 270:
            tip = scr(cam(n), K1.head_side(SX))
            TL.bubble(c, ['...magic.'], n - 248, tip, cy=640, cx=250, size=54, bend=.05)
    label = 'IT WON x2' if 218 <= n < 312 else None
    pop = math.sin(math.pi * seg(n, 218, 230)) if 218 <= n < 230 else 0
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if bar: topbar(c, n)
    return S

def topbar(c, n):
    label = 'IT WON x2' if 218 <= n < 312 else None
    pop = math.sin(math.pi * seg(n, 218, 230)) if 218 <= n < 230 else 0
    if label and pop: KP.capsule_pop(c, label, 1 + .35 * pop)
    elif label: F.topbar(c, label)
    else: F.topbar(c, ' '); c.rectangle(748, 236, 178, 96); c.rectangle(926, 248, 13, 72); c.set_source_rgb(1, 1, 1); c.fill()

# ---------------- the insert: her phone's screen, REC, him in its frame (the motive as an object)
INS = ((48, 62), (300, 312))
def insert(n, bubbles=True):
    S = scene(n, bubbles, bar=False); c = cairo.Context(S)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .04, .72); c.fill()          # the world behind, dimmed
    hxp = 740 if n < 100 else 690
    view = scene(n, False, camo=(2.3, hxp - 540 / 2.3, 600), plain=True)        # what her camera sees
    px0, py0, pw, ph = 236, 420, 608, 1060; sx0, sy0, sw, sh = 260, 448, 560, 996
    SK = CV.SKIN_E
    c.move_to(470, 1940); c.line_to(560, 1400); c.line_to(720, 1400); c.line_to(660, 1940); c.close_path(); fs(c, SK, 7)   # her wrist and palm, behind the phone (out of the bottom edge)
    rr(c, px0, py0, pw, ph, 64); fs(c, hx('1c1f26'), 8)
    c.save(); rr(c, sx0, sy0, sw, sh, 44); c.clip()
    c.save(); c.translate(sx0, sy0); c.scale(sw / W, sh / H); c.set_source_surface(view, 0, 0); c.paint(); c.restore()
    for (ax, ay, dx, dy) in ((sx0 + 40, sy0 + 150, 1, 1), (sx0 + sw - 40, sy0 + 150, -1, 1), (sx0 + 40, sy0 + sh - 170, 1, -1), (sx0 + sw - 40, sy0 + sh - 170, -1, -1)):
        c.move_to(ax, ay + dy * 60); c.line_to(ax, ay); c.line_to(ax + dx * 60, ay); c.set_source_rgba(1, 1, 1, .85); c.set_line_width(6); c.stroke()   # viewfinder corners
    rr(c, sx0 + 30, sy0 + 40, 196, 76, 38); c.set_source_rgb(*hx('e53935')); c.fill()                 # REC: the one word on the screen
    if (n // 6) % 2 == 0: ell(c, sx0 + 72, sy0 + 78, 14, 14); c.set_source_rgb(1, 1, 1); c.fill()
    txt(c, 'REC', sx0 + 148, sy0 + 80, 44, (1, 1, 1), lw=0)
    ell(c, sx0 + sw / 2, sy0 + sh - 80, 46, 46); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(8); c.stroke()   # the shutter
    if n >= 309: c.rectangle(sx0, sy0, sw, sh); c.set_source_rgba(1, 1, 1, seg(n, 309, 312)); c.fill()    # the shot
    c.restore()
    c.save(); c.translate(px0 + 4, 1180); rr(c, -26, 0, 52, 130, 26); fs(c, SK, 7); c.restore()        # her thumb on the near edge
    for i in range(3): c.save(); c.translate(px0 + pw - 4, 1150 + i * 78); rr(c, -24, 0, 50, 64, 24); fs(c, SK, 7); c.restore()   # fingertips round the far edge
    topbar(c, n)                                                       # the series bar stays on top, undimmed
    return S

_BASE = {}
def draw(n, bubbles=True):
    if n == NF - 1: return draw(0, bubbles)
    if any(a <= n < b for a, b in INS): return insert(n, bubbles)
    if n < 312: return scene(n, bubbles)
    if 'b' not in _BASE: _BASE['b'] = scene(0, True, bar=False)        # her photo = frame 0 (with the chalked motto)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    if n < 315:
        S = insert(311, bubbles); c = cairo.Context(S); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, seg(n, 311, 315)); c.fill(); return S
    c.set_source_rgb(*hx('efe6d6')); c.paint()
    k = ss(seg(n, 316, NF - 3)); sc = lerp(.86, 1, k); a = lerp(-.045, 0, k)
    c.save(); c.translate(540, 960 + lerp(30, 0, k)); c.rotate(a); c.scale(sc, sc); c.translate(-540, -960)
    c.rectangle(-22, -14, W + 60, H + 60); c.set_source_rgba(0, 0, 0, .18); c.fill()
    c.rectangle(-34, -34, W + 68, H + 68); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_surface(_BASE['b'], 0, 0); c.paint(); c.restore()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 1 - seg(n, 315, 322)); c.fill()
    F.topbar(c, ' '); c.rectangle(748, 236, 178, 96); c.rectangle(926, 248, 13, 72); c.set_source_rgb(1, 1, 1); c.fill()
    return S

KEYS = [0, 52, 80, 118, 136, 146, 176, 188, 194, 200, 216, 234, 256, 290, 307, 324]

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'strips'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(frames, path, cols, tw, mute=False):
        th = int(tw * H / W); out = Image.new('RGB', (cols * tw, ((len(frames) + cols - 1) // cols) * (th + 22)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(frames):
            x, y = (i % cols) * tw, (i // cols) * (th + 22); out.paste(img(draw(f, not mute), tw), (x, y + 22)); d.text((x + 4, y + 5), '%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
        out.save(path)
    if cmd == 'strips':
        fr = list(range(0, NF, 8))
        grid(fr[:22], os.path.join(HERE, 'cz_an_v3_4fps_1.png'), 11, 196); grid(fr[22:], os.path.join(HERE, 'cz_an_v3_4fps_2.png'), 11, 196)
        grid(list(range(44, 66, 3)) + list(range(112, 142, 3)) + list(range(182, 204, 3)) + list(range(292, 318, 3)), os.path.join(HERE, 'cz_an_v3_10fps.png'), 10, 196)
    elif cmd == 'keys': grid(KEYS, os.path.join(HERE, 'cz_keys_v5_sheet.png'), 8, 270)
    elif cmd == 'mute':
        out = sys.argv[2]; fr = list(range(0, NF, 8))
        grid(fr[:22], os.path.join(out, 'sheet_1.png'), 11, 196, True); grid(fr[22:], os.path.join(out, 'sheet_2.png'), 11, 196, True)
    elif cmd == 'frames':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, NF)
        for f in range(a, b): draw(f, bubbles=False).write_to_png(os.path.join(out, 'f%04d.png' % f))
    print('ok')
