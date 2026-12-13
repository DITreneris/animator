"""Photo Booth: the outside, in the park (grill 12 Dec: A park, A magnifier on the booth's hook, A one fixed medium camera +
an insert, A the dog tied to the booth). Layout stills for Tomas, nothing animated.
  set (G1, no people) · s4 Eva takes the strip, the dog tied, their feet under the curtain · s6 insert: the strip in two
  hands, MY AI's magnifier over photo 3 · s9 Hoody holds up a coin to MY AI · props sheet.
The park is the canon's (Who's a Good Boy? via perfect-date R.park, the Perfect Trip bench framing). The booth, the hook and
magnifier, the strip and the coin are new props (props sheet first).
Hands: Hoody's are canon rows (quiet, pinch, thumb v4); MY AI's its rig mitts; Eva's are still her rig's ball hands (not
routed to the canon yet: flagged).  python3 exterior.py -> stills/ext_*.png"""
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
import cairo
K, R, A, E = F.K, F.R, F.A, F.R.E
spec3 = importlib.util.spec_from_file_location('s3', os.path.join(HERE, 'shot3.py')); S3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(S3)
_B3 = []
sys.path.insert(0, os.path.join(HERE, '..', 'perfect-date', 'characters')); import myai_claw as CL
def b3():
    if not _B3: _B3.append(S3.booth3b())
    return _B3[0]
_B2 = []
def b2():
    if not _B2:
        sp = importlib.util.spec_from_file_location('s2', os.path.join(HERE, 'shot2.py')); S2_ = importlib.util.module_from_spec(sp); sp.loader.exec_module(S2_)
        _B2.append(S2_.shot2b())
    return _B2[0]
P2C = (784, 743)                              # photo 2's crop centre in 2b: the head (653) and the neck under it
_B3B = []
def b3_bold():                                 # s5 audit P1: photo 3 in a SMALL strip, the thumb's outline 2.2x (the lens keeps b3)
    if not _B3B: _B3B.append(S3.booth3b(bold=2.2))
    return _B3B[0]
P3C = (600, 1050)                           # photo 3's crop centre in the 3b frame (the thumb and MY AI both in)
from kit import INK, WHITE, NAVY, SKIN, YEL, RED, rr, fs, ell, limb, txt, hx, W, H

GY = 1590                                   # feet on the park path (path band y 1420-1610), above the apps' bottom band
HS = 1.0; AS = 1.08 * HS; ES = 1.0          # Hoody and Eva the same height; MY AI 0.6 of it (series rule)
BX0, BX1, BTOP = 40, 600, 600               # the booth's box
DOOR = (64, 330)                            # the doorway (x0, x1) with its curtain
SLOT = (470, 1090, 96)                      # the strip slot: centre x, y, width
HOOK = (372, 1150)                          # the magnifier's hook
COIN = (520, 980)                           # the coin slot
RING = (588, 1520)                          # the leash ring at the base
BODY = hx('2d6f86'); BODY_D = hx('1d4d61'); TRIM = hx('f3e6cc')
TIP3 = []                                   # photo 3's thumb tip on screen, measured while drawing
PROPS = []                                  # (label, x0, y0, x1, y1): measured per frame, for the prop timeline

# ---------------- props ----------------
def magnifier(c, x, y, r=46, ang=0.0):
    """Gold rim, pale lens, a brown handle down from the rim. (x, y): the lens centre."""
    c.save(); c.translate(x, y); c.rotate(ang)
    rr(c, -11, r - 4, 22, r * 1.5, 9); fs(c, hx('8a4b2a'), 6)
    ell(c, 0, 0, r, r); c.set_source_rgba(.75, .92, 1, .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    ell(c, 0, 0, r, r); c.set_source_rgb(*YEL); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(-r * .25, -r * .25, r * .5, 3.5, 4.6); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    c.restore()

def hook_and_magnifier(c, on_hook=True):
    hx_, hy_ = HOOK
    c.new_path(); c.arc(hx_, hy_, 12, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if on_hook:
        for i in range(5):                                                # a short chain
            ell(c, hx_, hy_ + 14 + i * 16, 6, 9); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        magnifier(c, hx_, hy_ + 140, 46)
        PROPS.append(('magnifier', hx_ - 46, hy_ + 94, hx_ + 46, hy_ + 255))

def photo(c, x, y, w, i):
    """One photo of the strip, from the booth camera's own drawing (frame0.booth): 1 = the photo of shot 1 (MY AI alone);
    2 and 3 are drafts until shots 2 and 3 are drawn (2: its head fills the photo; 3: the curtain, and his smiley thumb)."""
    h = w * 1.25
    c.save(); c.rectangle(x, y, w, h); c.clip()
    if i == 1:
        src = F.booth(30)                                                 # shot 1's photo
        z = w / 700
        c.translate(x + w / 2, y + h / 2); c.scale(z, z); c.translate(-(F.AX - 60), -1050)
        c.set_source_surface(src); c.paint()
    elif i == 2:                                                          # photo 2 = shot 2b (= 2a2 frozen; Tomas A, 12 Dec):
        z = w / 520                                                       # its head up on the telescoped neck, his hair at the edge
        c.translate(x + w / 2, y + h / 2); c.scale(z, z); c.translate(-P2C[0], -P2C[1])
        c.set_source_surface(b2()); c.paint()
    else:                                                                 # photo 3 = shot 3b, the same drawing
        z = w / 700; c.translate(x + w / 2, y + h / 2); c.scale(z, z); c.translate(-P3C[0], -P3C[1])
        c.set_source_surface(b3_bold() if w < 150 else b3()); c.paint()
    c.restore()
    c.rectangle(x, y, w, h); c.set_source_rgb(*INK); c.set_line_width(max(2, w * .03)); c.stroke()
    return h

def strip(c, x, y, w, rot=0.0):
    """The strip: three photos on white paper, top to bottom. (x, y) its top-left. Returns its height."""
    pw = w * .84; ph = pw * 1.25; gap = w * .08; hgt = gap + 3 * (ph + gap) + w * .10
    c.save(); c.translate(x, y); c.rotate(rot)
    rr(c, 0, 0, w, hgt, w * .04); fs(c, WHITE, max(3, w * .035))
    for i in range(3): photo(c, (w - pw) / 2, gap + i * (ph + gap), pw, i + 1)
    c.restore()
    return hgt

def coin(c, x, y, r=16):
    ell(c, x, y, r, r); fs(c, YEL, 5); ell(c, x, y, r * .55, r * .55); c.set_source_rgb(*hx('c9a21a')); c.set_line_width(3); c.stroke()

def booth(c, curtain=0.0, feet=None, strip_out=False, magnifier_on=True, glow=0.0):
    """The booth from outside. curtain 0 closed. feet: draw the sitters' feet under the curtain (who is inside)."""
    ell(c, (BX0 + BX1) / 2 + 20, GY + 6, (BX1 - BX0) / 2 + 30, 18); c.set_source_rgba(0, 0, 0, .18); c.fill()   # contact shadow only
    rr(c, BX0, BTOP, BX1 - BX0, GY - BTOP + 6, 18); fs(c, BODY, 8)
    rr(c, BX0 + 14, BTOP + 14, BX1 - BX0 - 28, 96, 14); fs(c, YEL, 6)                  # the sign
    txt(c, 'PHOTO', (BX0 + BX1) / 2, BTOP + 62, 78, INK, lw=0)
    PROPS.append(('sign', BX0 + 14, BTOP + 14, BX1 - 14, BTOP + 110))
    d0, d1 = DOOR
    rr(c, d0, BTOP + 130, d1 - d0, GY - BTOP - 150, 10); fs(c, hx('1b1f2e'), 6)        # the doorway
    if feet:                                                                           # the sitters' feet under the curtain
        for fx, col in feet: ell(c, fx, GY - 24, 30, 14); fs(c, col, 5)
    cx1 = d1 - (d1 - d0) * .65 * curtain                                                # the curtain, gathered toward the door's left
    wave = lambda y: cx1 + 8 * math.sin((y - BTOP) / 60) * (1 - .6 * curtain)            # its free edge
    F.pleated(c, lambda y: d0, wave, BTOP + 130, GY - 80, 6 if curtain < .3 else 5, lw=6, seed=curtain * 3)   # grill 12 Dec
    if glow > 0:                                                                       # film s9: the flash flares through the curtain
        c.save(); rr(c, d0, BTOP + 130, d1 - d0, GY - BTOP - 150, 10); c.clip(); c.set_source_rgba(1, 1, .92, .75 * glow); c.paint(); c.restore()
    rr(c, d0 - 10, BTOP + 118, d1 - d0 + 20, 18, 8); fs(c, hx('9aa3b2'), 5)            # the rail
    # the right panel: the coin slot, the strip slot, the hook
    px0 = d1 + 22
    rr(c, px0, BTOP + 130, BX1 - px0 - 18, GY - BTOP - 150, 12); fs(c, BODY_D, 6)
    cx, cy = COIN; rr(c, cx - 52, cy - 34, 104, 68, 14); fs(c, TRIM, 5)                 # the coin plate: a coin beside its slot
    rr(c, cx + 8, cy - 22, 12, 44, 5); fs(c, INK, 0); coin(c, cx - 20, cy, 16)
    sx, sy, sw = SLOT; rr(c, sx - sw / 2 - 12, sy - 22, sw + 24, 44, 12); fs(c, TRIM, 5)
    rr(c, sx - sw / 2, sy - 6, sw, 12, 5); fs(c, INK, 0)
    PROPS.append(('strip slot', sx - sw / 2, sy - 6, sx + sw / 2, sy + 6))
    if strip_out:                                                                       # the strip hanging out of the slot
        h = strip(c, sx - 44, sy, 88); PROPS.append(('strip', sx - 44, sy, sx + 44, sy + h))
    hook_and_magnifier(c, magnifier_on)
    rx, ry = RING; ell(c, rx, ry, 14, 14); c.set_source_rgb(*hx('9aa3b2')); c.set_line_width(7); c.stroke()

def ground_shadow(c, x, w):
    ell(c, x, GY + 4, w, 14); c.set_source_rgba(0, 0, 0, .18); c.fill()

def park(c, f=0):
    R.park(c, f, zoom=1.35, cy=1500)

# ---------------- people on their marks ----------------
PINCH_ARM = [1]                              # which side the thumb of his raised strip hand is on
AWAY = [False]                               # opt-in: the resting hand a little out from his trousers (s5 only)
def hoody_standing(c, x, expr='calm', right=None, f=0, gaze=0, rot=0.0, sw=None, step=None):
    """R.hoody(pose='stand'), its K.arm calls captured; the arms drawn with canon hands. right: None (rest),
    ('coin', target) or ('strip', target): canon pinch on the strip's bottom-right corner (as in s6), the strip up-left."""
    cap = []; kits = [m for m in _kits() if 'arm' in m.__dict__]; origs = [(m, m.arm) for m in kits]   # every kit instance R may call
    for m in kits: m.arm = lambda c_, P, s_, *a, **k: cap.append([c_.user_to_device(*q) for q in P])
    try: R.hoody(c, x, GY, HS, expr=expr, pose='stand', arms=('rest', 'rest'), blink=False, gaze=gaze, f=f, rot=rot, step=step)
    finally:
        for m, o in origs: m.arm = o
    assert len(cap) == 2, 'hoody_standing: the arm capture missed (kit instance)'
    L1, L2 = 118 * HS, 112 * HS
    for q, P in zip((-1, 1), cap):
        sh = P[0]
        if q == 1 and right and right[0] == 'coin':
            e, h, inner = F.ik(sh, right[1], L1, L2)
            limb(c, [sh, e, h], 44 * HS, NAVY)
            n = math.hypot(h[0] - e[0], h[1] - e[1]); d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
            F.canon_hand(c, 'pinch', h, d, 1, w=56 * HS)
            coin(c, h[0] + d[0] * 30 * HS, h[1] + d[1] * 30 * HS - 14, 17)
            PROPS.append(('coin', h[0] - 20, h[1] - 50, h[0] + 50, h[1] + 10)); F.ANGLES[('coin', f)] = inner
        elif q == 1 and right and right[0] == 'strip':
            e, h, inner = F.ik(sh, right[1], L1, L2)
            n = math.hypot(h[0] - e[0], h[1] - e[1]); d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n); hw = 56 * HS
            notch = (h[0] + d[0] * .58 * hw, h[1] + d[1] * .58 * hw)                    # measured on the drawn pinch
            sw = sw or STRIP_W; sh_ = strip(c, notch[0] - sw + 6, notch[1] - sw * 3.57 + 6, sw)
            PROPS.append(('strip', notch[0] - sw + 6, notch[1] - sh_ + 6, notch[0] + 6, notch[1] + 6))
            limb(c, [sh, e, h], 44 * HS, NAVY)
            F.canon_hand(c, 'pinch', h, d, PINCH_ARM[0], w=hw)
            F.ANGLES[('strip', f)] = inner
        elif q == 1 and right and right[0] == 'grab':                          # his pinch onto the strip's bottom-right corner
            cx, cy = right[1]; hw = 56 * HS
            d = (.42, -.91); n = math.hypot(*d); d = (d[0] / n, d[1] / n)        # the hand's measured notch on the corner:
            for _ in range(4):                                                  # re-solved with the forearm IK gives (P0, audit)
                tgt = (cx - 6 - d[0] * .58 * hw, cy - 6 - d[1] * .58 * hw)
                e, h, inner = F.ik(sh, tgt, L1, L2)
                n = math.hypot(h[0] - e[0], h[1] - e[1]); d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
            limb(c, [sh, e, h], 44 * HS, NAVY)
            F.canon_hand(c, 'pinch', h, d, -1, w=hw)
        elif q == 1 and right and right[0] == 'to':                            # film: the arm on its way (canon quiet)
            fr = right[2]; tg = (P[2][0] + (right[1][0] - P[2][0]) * fr, P[2][1] + (right[1][1] - P[2][1]) * fr)
            e, h, inner = F.ik(sh, tg, L1, L2)
            limb(c, [sh, e, h], 44 * HS, NAVY)
            n = math.hypot(h[0] - e[0], h[1] - e[1]); d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
            F.canon_hand(c, right[3] if len(right) > 3 else 'quiet', h, d, PINCH_ARM[0] if len(right) > 3 else q, w=56 * HS)
        else:                                                                 # at rest: canon `quiet`, hanging by his side
            e, h = P[1], P[2]
            if AWAY[0]: e, h = (e[0] + q * 8 * HS, e[1]), (h[0] + q * 26 * HS, h[1] - 6 * HS)   # s5 audit 06: clear of the trousers
            limb(c, [sh, e, h], 44 * HS, NAVY)
            n = math.hypot(h[0] - e[0], h[1] - e[1]); d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
            F.canon_hand(c, 'quiet', h, d, q, w=56 * HS)

def new(c=None):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s, c

def shot_set():
    PROPS.clear(); s, c = new(); park(c); booth(c); F.topbar(c, 'ITS PHOTO'); return s

def shot4(slide=1.0, reach=1.0, expr='charmed', feet_dx=0.0, lift=0.0, bubble=0.0):
    """s4: their feet under the closed curtain; the strip hangs out of the slot; Eva, waiting with the dog tied to the ring,
    takes it, lights up. (Eva's reach hand is her rig's.)"""
    PROPS.clear(); s, c = new(); park(c)
    booth(c, feet=[(120 + feet_dx, hx('1f2230')), (172 + feet_dx, hx('1f2230')), (252 - feet_dx, WHITE), (290 - feet_dx, WHITE)], strip_out=slide >= 1 and lift == 0)
    if lift > 0:                                                               # film: she pulls it out and up to look at it
        sx, sy, _sw = SLOT; ox, oy = 90 * lift, -70 * lift; h_ = strip(c, sx - 44 + ox, sy + oy, 88)
        PROPS.append(('strip', sx - 44 + ox, sy + oy, sx + 44 + ox, sy + oy + h_))
    if slide < 1:                                                              # film: the strip prints down out of the slot
        sx, sy, _sw = SLOT; hh_ = 88 * 3.57
        c.save(); c.rectangle(0, sy, W, H); c.clip(); h_ = strip(c, sx - 44, sy - hh_ * (1 - slide), 88); c.restore()
        PROPS.append(('strip', sx - 44, sy - h_ * (1 - slide), sx + 44, sy + h_ * slide))
    dx = 640; ground_shadow(c, dx + 20, 70)
    collar = E.dog(c, dx, GY, .9, look=0)
    E.leash(c, collar, RING, sag=60)
    ex = 760; ground_shadow(c, ex, 90)
    # Tomas 12 Dec: "this time Eva has hands": canon v9.1 `grip` on the strip's right edge (as s5a/s7), canon `quiet` on
    # the hanging hand; both drawn over the rig's round hands.
    import hands_v9_pinch as P9
    x0, y0, x1, y1 = [p_ for p_ in PROPS if p_[0] == 'strip'][-1][1:]
    C = (x1 - 6, y0 + (y1 - y0) * .42); hy = GY - 690 * ES; hw = 52 * ES; sh = (ex - 76 * ES, hy + 142 * ES)
    W_ = (C[0] + 40, C[1] + 20)
    for _ in range(8):                                                         # the wrist so the forearm runs into the hand
        el = ((sh[0] + W_[0]) / 2 - 30 * ES, (sh[1] + W_[1]) / 2 + 10 * ES)
        n = math.hypot(W_[0] - el[0], W_[1] - el[1]); d = ((W_[0] - el[0]) / n, (W_[1] - el[1]) / n)
        W_ = (C[0] - d[0] * P9.RIM_X * hw, C[1] - d[1] * P9.RIM_X * hw)
    if reach < 1:                                                              # film: her hand from her side to the strip
        rest = (ex - 116 * ES, hy + 344 * ES); W_ = (rest[0] + (W_[0] - rest[0]) * reach, rest[1] + (W_[1] - rest[1]) * reach)
        el = ((sh[0] + W_[0]) / 2 - 30 * ES, (sh[1] + W_[1]) / 2 + 10 * ES)
        n = math.hypot(W_[0] - el[0], W_[1] - el[1]); d = ((W_[0] - el[0]) / n, (W_[1] - el[1]) / n)
    E.eva(c, ex, GY, ES, expr=expr, pose='holdlow', hand_to=W_, leash=False, cup=False, gaze=-14)
    if reach < 1: F.canon_hand(c, 'quiet', W_, d, -1, w=hw, skin=E.SKIN_E)
    else: k_ = hw / 16; c.save(); c.translate(*W_); c.scale(k_, k_); P9.draw(c, 0, 0, 16, E.SKIN_E, d, -1, 'grip', False); c.restore()
    rel = (ex + 120 * ES, hy + 262 * ES); rh = (ex + 116 * ES, hy + 344 * ES)
    n = math.hypot(rh[0] - rel[0], rh[1] - rel[1]); dq = ((rh[0] - rel[0]) / n, (rh[1] - rel[1]) / n)
    F.canon_hand(c, 'quiet', (rh[0] + dq[0] * .5 * hw, rh[1] + dq[1] * .5 * hw), dq, 1, w=hw, skin=E.SKIN_E)   # wrist at the cuff, not up the sleeve
    if bubble > 0: date_bubble(c, ex + 10, GY - 690 * ES - 190, bubble)
    F.topbar(c, 'ITS PHOTO'); return s

def date_bubble(c, x, y, k):
    """Tomas 2B-A (13 Dec): a wordless bubble over Eva, a heart and Hoody's face: she is waiting for HIM (his date).
    k: its pop (0..1+, scaled about the tail's tip)."""
    c.save(); c.translate(x - 40, y + 120); c.scale(k, k); c.translate(-(x - 40), -(y + 120))
    rr(c, x - 130, y - 70, 260, 140, 60); c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.move_to(x - 70, y + 66); c.line_to(x - 40, y + 120); c.line_to(x - 20, y + 66); c.set_source_rgb(*WHITE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.rectangle(x - 74, y + 60, 60, 10); c.set_source_rgb(*WHITE); c.fill()                           # the tail's join, open
    heart(c, x - 58, y - 4, 34)
    F.C.K.hoodyz_head(c, x + 58, y + 8, .34, era='young', expr='happy')
    c.restore()

STRIP_W = 66                                 # the strip in the medium shots (s4 slot: 96 slot width)
S5 = dict(keys=True, gaze=True, emotion=True, size=True)   # the s5 polish steps (audit 12 Dec), switchable for the before/after sheet

import contextlib
def _kits():
    """The kit module instances Hoody's drawing can reach (frame0's K, render's K, chars' K, sys.modules['kit']): an
    episode patch must reach the one actually called, whatever order the modules were loaded in (regress.py found it)."""
    seen = {}
    for m in (K, getattr(R, 'K', None), getattr(getattr(R, 'K', None), 'K', None), sys.modules.get('kit')):
        if m is not None: seen[id(m)] = m
    return list(seen.values())
@contextlib.contextmanager
def look(gy):
    """Hoody's pupils also up/down (gy, kit units; + down): an episode-only patch of kit.eye_open, restored after."""
    spaces = [m.__dict__ for m in _kits() if 'eye_open' in m.__dict__]          # every kit instance the faces may call
    orig = spaces[0]['eye_open']
    saved = [(d, d['eye_open']) for d in spaces]
    def eye_open(c, q, gx, big=False, lid=0, narrow=False):
        if big:
            ey = 8; ell(c, q * 42, ey, 30, 34); fs(c, WHITE, 6); ell(c, q * 42 + gx * .6, ey + gy * .6, 10, 12); c.set_source_rgb(*INK); c.fill(); return
        c.save(); c.translate(0, gy * .5); orig(c, q, gx, big, lid, narrow); c.restore()
    for d in spaces: d['eye_open'] = eye_open
    try: yield
    finally:
        for d, o in saved: d['eye_open'] = o

def eva_hands(c, x, pose, right=True, left=True, walk=None, s=None):
    """Tomas 12 Dec ("Eva has hands"): canon hands over the rig's round ones. right: the hanging right hand (cup=False),
    canon `quiet`, its wrist at the cuff. left by pose: 'hip' quiet on the hip; 'coffee' (hanging / walking) quiet,
    or 'leash' a canon v9.1 grip. Positions are the rig's own (characters/eva.py), so the hands sit on its sleeves."""
    import hands_v9_pinch as P9
    s = s or ES; gy = GY - (abs(math.sin(walk)) * 7 * s if walk is not None else 0); hy = gy - 690 * s; hw = 52 * s
    def quiet(el, h, side):
        n = math.hypot(h[0] - el[0], h[1] - el[1]); d = ((h[0] - el[0]) / n, (h[1] - el[1]) / n)
        F.canon_hand(c, 'quiet', (h[0] + d[0] * .5 * hw, h[1] + d[1] * .5 * hw), d, side, w=hw, skin=E.SKIN_E)
    if right: quiet((x + 120 * s, hy + 262 * s), (x + 116 * s, hy + 344 * s), 1)
    if not left: return
    if pose == 'hip': quiet((x - 168 * s, hy + 236 * s), (x - 96 * s, hy + 318 * s), -1)
    elif pose == 'leash':
        el, h = (x - 120 * s, hy + 262 * s), (x - 116 * s, hy + 344 * s)
        n = math.hypot(h[0] - el[0], h[1] - el[1]); d = ((h[0] - el[0]) / n, (h[1] - el[1]) / n)
        k_ = hw / 16; c.save(); c.translate(*h); c.scale(k_, k_); P9.draw(c, 0, 0, 16, E.SKIN_E, d, -1, 'grip', False); c.restore()
    else: quiet((x - 120 * s, hy + 262 * s), (x - 116 * s, hy + 344 * s), -1)

def speed_lines(c, p0, p1, k, n=3, sp=26):
    """Film (cold test 13 Dec: the snatch read as a hand-over): streaks from where it was to where it is, fading with k."""
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if L < 8 or k <= 0: return
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    for i in range(n):
        o = (i - (n - 1) / 2) * sp; ox, oy = -uy * o, ux * o
        c.new_path(); c.move_to(p0[0] + ox + ux * L * .15, p0[1] + oy + uy * L * .15); c.line_to(p1[0] + ox - ux * 30, p1[1] + oy - uy * 30)
        c.set_source_rgba(*INK, .55 * k); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def eva_strip(c, x, expr, gaze, hold='hold', sw=None):
    """Eva (reach pose). hold='hold': the strip hangs from her canon pinch at its top-right corner (the forearm visibly
    into the hand); 'both': the same, the strip also in Hoody's hand (drawn by him); 'back': she has let go, her hand
    drawn back to her chest (rig pose holdlow, elbow bent), canon quiet."""
    sw = sw or STRIP_W; hy = GY - 690 * ES
    if hold == 'back' and S5['keys']:                                          # P1 (audit): let go, the hand to her hip
        E.eva(c, x, GY, ES, expr=expr, pose='hip', leash=False, cup=False, gaze=gaze); eva_hands(c, x, 'hip')
        return (x - 96 * ES, hy + 318 * ES), None
    E.eva(c, x, GY, ES, expr=expr, pose='reach', leash=False, cup=False, gaze=gaze); eva_hands(c, x, 'reach', left=False)
    lh = (x - 250 * ES, hy + 236 * ES); el = (x - 170 * ES, hy + 214 * ES)
    n = math.hypot(lh[0] - el[0], lh[1] - el[1]); d = ((lh[0] - el[0]) / n, (lh[1] - el[1]) / n); hw = 52 * ES
    corner = None
    if hold in ('hold', 'both'):
        notch = (lh[0] + d[0] * .58 * hw, lh[1] + d[1] * .58 * hw)
        sh_ = strip(c, notch[0] - sw + 8, notch[1] - 8, sw); corner = (notch[0] + 8, notch[1] - 8 + sh_)
        PROPS.append(('strip', notch[0] - sw + 8, notch[1] - 8, notch[0] + 8, notch[1] - 8 + sh_))
    F.canon_hand(c, 'pinch' if hold in ('hold', 'both', 'empty') else 'quiet', lh, d, -1, w=hw, skin=E.SKIN_E)
    return lh, corner

def shot5(stage='a', out=1.0, grab=1.0, snatch=1.0, eva_hold=None, eva_expr=None, streak=0.0, lean=0.0):
    """s5 (Tomas A, 12 Dec: he SNATCHES it; polish audit 12 Dec, all A). Three keys:
    a: Hoody steps out past the curtain, leans in, eyes DOWN on the strip in Eva's pinch: surprise.
    ab: his right hand has the strip's bottom-right corner (canon pinch, as in s6) while hers still holds the top.
    b: she has let go, her hand back at her chest (amused); his strip up, eyes UP on it: indignant ("where am I?!").
    MY AI's feet no longer under the curtain (read as a third foot)."""
    PROPS.clear(); s, c = new(); park(c)
    booth(c, curtain=.45 * out, feet=None if S5['size'] else [(252, WHITE), (290, WHITE)])
    dx = 630; ground_shadow(c, dx + 20, 60); collar = E.dog(c, dx, GY, .8, look=0); E.leash(c, collar, RING, sag=50)
    ex = 820; ground_shadow(c, ex, 90); sw = round(STRIP_W * 1.18) if S5['size'] else STRIP_W
    hxp = 320 - 150 * (1 - out); ground_shadow(c, hxp, 90)                 # film: out < 1, he is still stepping out
    st = stage if S5['keys'] else ('b' if stage == 'b' else 'a')
    eva_expr = eva_expr or ('amused' if st == 'b' else 'charmed')
    lh, corner = eva_strip(c, ex, eva_expr, -14, hold=eva_hold or {'a': 'hold', 'ab': 'both', 'b': 'back'}[st], sw=sw)
    if st == 'b' and (snatch != 1 or streak > 0):                              # film: where the corner was in her pinch (ab)
        hy_ = GY - 690 * ES; lh_ = (ex - 250 * ES, hy_ + 236 * ES); el_ = (ex - 170 * ES, hy_ + 214 * ES)
        n_ = math.hypot(lh_[0] - el_[0], lh_[1] - el_[1]); d_ = ((lh_[0] - el_[0]) / n_, (lh_[1] - el_[1]) / n_)
        nt = (lh_[0] + d_[0] * .58 * 52 * ES, lh_[1] + d_[1] * .58 * 52 * ES); cor = (nt[0] + 8, nt[1] - 8 + sw * 3.57)
        start = (cor[0] - 6 - .42 * .58 * 56 * HS, cor[1] - 6 + .91 * .58 * 56 * HS)
    gy = (26 if st != 'b' else -22) if S5['gaze'] else 0
    gx = (22 if st != 'b' else 18) if S5['gaze'] else (14 if st != 'b' else 16)
    expr = {'a': 'shock', 'ab': 'deadpan', 'b': 'blown'}[st] if S5['emotion'] else 'shock'   # surprise -> realisation -> outrage
    AWAY[0] = S5['size']
    with look(gy):
        if st == 'a':
            hoody_standing(c, hxp, expr=expr if out > .6 else 'calm', gaze=gx, rot=.10 * out)
        elif st == 'ab' and grab < 1:                                          # film: his hand on its way to the corner
            hoody_standing(c, hxp, expr=expr, gaze=gx, rot=.10 - .04 * grab, right=('to', (corner[0] - 20, corner[1] + 24), grab))
        elif st == 'ab':
            hoody_standing(c, hxp, expr=expr, gaze=gx, rot=.06 - lean, right=('grab', corner))
        else:
            tgt = (hxp + 205, GY - 600) if S5['size'] else (hxp + 150, GY - 610)   # audit 06: clear of his hair
            if snatch != 1: tgt = (start[0] + (tgt[0] - start[0]) * snatch, start[1] + (tgt[1] - start[1]) * snatch)
            if streak > 0: speed_lines(c, (start[0], start[1] - sw * 1.8), (tgt[0], tgt[1] - sw * 1.8), streak)
            hoody_standing(c, hxp, expr=expr, gaze=gx, rot=.06 - .10 * min(1, snatch), right=('strip', tgt), sw=sw)
    AWAY[0] = False
    F.topbar(c, 'ITS PHOTO'); return s

S7A_C = [None]                               # film: 7a's contact (her grip on the strip), measured from shot7('a')
def shot7(stage='a', e=None, e_hand=None, streak=0.0, ai=None, curtain=.45):
    """s7 (Tomas A, 12 Dec: Eva takes it back). Hoody deadpan to us (the camera); Eva, laughing, eyes on the strip.
    a: his strip at chest height toward her (canon pinch, bottom-right corner); her canon pinch already on its top-right
       corner (rig pose holdlow, the hand solved onto the corner).
    b: the strip hangs from her pinch (as in s5a); his hand down, empty."""
    PROPS.clear(); s, c = new(); park(c)
    booth(c, curtain=curtain)
    if ai is not None:                                                     # grill 13 Dec, 2A: MY AI rolls out of the booth behind
        ax_, ph_, tl_ = ai                                                 # him, toward Eva (it was "suddenly there" in shot 8)
        ground_shadow(c, ax_, 70)
        A.myai(c, ax_, GY, AS, eye='happy', look=(14, 0), arms=('down', 'down'), walk=ph_, tilt=tl_)
    dx = 630; ground_shadow(c, dx + 20, 60); collar = E.dog(c, dx, GY, .8, look=0); E.leash(c, collar, RING, sag=50)
    ex = 820; ground_shadow(c, ex, 90); sw = round(STRIP_W * 1.18)
    hxp = 320; ground_shadow(c, hxp, 90)
    AWAY[0] = True
    with look(0):
        if e is not None:                                                     # film: his hand back to his side, empty
            eh = e if e_hand is None else e_hand
            hoody_standing(c, hxp, expr='deadpan', gaze=0, right=('to', (hxp + 250, GY - 470), 1 - eh) + (('pinch',) if eh < .3 else ()))
        elif stage == 'a':
            hoody_standing(c, hxp, expr='deadpan', gaze=0, right=('strip', (hxp + 250, GY - 470)), sw=sw)
        else:
            hoody_standing(c, hxp, expr='deadpan', gaze=0)
    AWAY[0] = False
    if stage == 'a' and e is None:
        x0, y0, x1, y1 = [p_ for p_ in PROPS if p_[0] == 'strip'][-1][1:]
        import hands_v9_pinch as P9                                           # the same canon pinch v9.1 `grip` as s7b: one
        C = (x1 - 6, y0 + 6); hy = GY - 690 * ES; hw = 52 * ES                # contact, the top-right corner (cold audit 12 Dec)
        S7A_C[0] = C
        sh = (ex - 76 * ES, hy + 142 * ES); W_ = (C[0] + 40, C[1] + 20)
        for _ in range(8):
            el = ((sh[0] + W_[0]) / 2 - 30 * ES, (sh[1] + W_[1]) / 2 + 10 * ES)
            n = math.hypot(W_[0] - el[0], W_[1] - el[1]); d = ((W_[0] - el[0]) / n, (W_[1] - el[1]) / n)
            W_ = (C[0] - d[0] * P9.RIM_X * hw, C[1] - d[1] * P9.RIM_X * hw)
        E.eva(c, ex, GY, ES, expr='laugh', pose='holdlow', hand_to=W_, leash=False, cup=False, gaze=-14); eva_hands(c, ex, 'holdlow', left=False)
        k_ = hw / 16; c.save(); c.translate(*W_); c.scale(k_, k_); P9.draw(c, 0, 0, 16, E.SKIN_E, d, -1, 'grip', False); c.restore()
    else:                                                                     # v3 (cold audit 12 Dec): canon pinch v9.1 `grip`
        import hands_v9_pinch as P9                                           # (a clear pincer), the strip's top-right corner
        hy = GY - 690 * ES; hw = 52 * ES; sh = (ex - 76 * ES, hy + 142 * ES)    # Tomas A (12 Dec): the arm out to the
        C = (ex - 250 * ES, hy + 236 * ES)                                     # side at chest height as in s4 (sleeve and
        if e is not None:                                                      # film: from where she took it (7a's corner)
            ca = S7A_C[0]; C = (ca[0] + (C[0] - ca[0]) * e, ca[1] + (C[1] - ca[1]) * e)
            if streak > 0: speed_lines(c, (ca[0] - sw / 2, ca[1] + sw * 1.8), (C[0] - sw / 2, C[1] + sw * 1.8), streak)
        W_ = (C[0] + 40, C[1] + 20)                                            # elbow show), the strip hangs from the grip
        for _ in range(8):                                                     # her wrist so the forearm runs into the hand
            el = ((sh[0] + W_[0]) / 2 - 30 * ES, (sh[1] + W_[1]) / 2 + 10 * ES)
            n = math.hypot(W_[0] - el[0], W_[1] - el[1]); d = ((W_[0] - el[0]) / n, (W_[1] - el[1]) / n)
            W_ = (C[0] - d[0] * P9.RIM_X * hw, C[1] - d[1] * P9.RIM_X * hw)
        E.eva(c, ex, GY, ES, expr='laugh', pose='holdlow', hand_to=W_, leash=False, cup=False, gaze=-14); eva_hands(c, ex, 'holdlow', left=False)
        h_ = strip(c, C[0] - sw + 8, C[1] - 6, sw)
        PROPS.append(('strip', C[0] - sw + 8, C[1] - 6, C[0] + 8, C[1] - 6 + h_))
        k_ = hw / 16; c.save(); c.translate(*W_); c.scale(k_, k_); P9.draw(c, 0, 0, 16, E.SKIN_E, d, -1, 'grip', False); c.restore()
    F.topbar(c, 'ITS PHOTO'); return s

def eva_bent(c, x, deg, expr='charmed', gaze=-10, pocket=True):
    """Eva bending forward (to screen-left) by `deg`: an episode-only composite (her rig has no bend). She is drawn alone on
    a layer; her legs stay, her coat and everything above turn about the coat's bottom centre; a coat-coloured hip
    covers the seam. pocket: the strip's top out of her coat pocket (she tucked it in). Returns her head's centre."""
    lay = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); l = cairo.Context(lay)
    l.set_line_cap(cairo.LINE_CAP_ROUND); l.set_line_join(cairo.LINE_JOIN_ROUND)
    E.eva(l, x, GY, ES, expr=expr, pose='coffee', leash=False, cup=False, gaze=gaze); eva_hands(l, x, 'coffee')
    piv = (x, GY - 226 * ES)
    if pocket:                                                                 # the pocket: on her right hip, the strip's top
        px, py = x + 52 * ES, GY - 330 * ES
        l.save(); l.rectangle(px - 30, py - 60, 60, 60); l.clip(); strip(l, px - 22, py - 46, 44); l.restore()
        rr(l, px - 34, py - 4, 68, 44, 10); fs(l, E.COAT, 6)
    a = -math.radians(deg)
    c.save(); c.rectangle(0, piv[1], W, H); c.clip(); c.set_source_surface(lay); c.paint(); c.restore()          # legs
    ell(c, piv[0], piv[1] - 10, 96 * ES, 26 * ES); c.set_source_rgb(*E.COAT); c.fill()                              # the hip (fill only)
    c.save(); c.translate(*piv); c.rotate(a); c.translate(-piv[0], -piv[1])
    c.rectangle(0, 0, W, piv[1] + 2); c.clip(); c.set_source_surface(lay); c.paint(); c.restore()                  # coat and up
    hy = GY - 690 * ES; hx_, hy_ = x, hy + 40 * ES                                                                  # her face
    dx, dy = hx_ - piv[0], hy_ - piv[1]
    return (piv[0] + dx * math.cos(a) - dy * math.sin(a), piv[1] + dx * math.sin(a) + dy * math.cos(a))

def heart(c, x, y, r, col=None):
    col = col or E.PINK if hasattr(E, 'PINK') else hx('ff5c8a')
    c.save(); c.translate(x, y); c.scale(r / 20, r / 20)
    c.move_to(0, 18); c.curve_to(-26, 0, -14, -22, 0, -8); c.curve_to(14, -22, 26, 0, 0, 18); c.close_path()
    fs(c, A.PINK, 4); c.restore()

def kiss_mark(c, x, y, s=1.0, rot=-0.25):
    """Eva's lipstick print (Tomas "tu parink" -> A, 12 Dec): the kiss read 0/2 as a moment, so the aftermath shows it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-22, 0); c.curve_to(-16, -12, -6, -12, 0, -5); c.curve_to(6, -12, 16, -12, 22, 0)      # the upper lip
    c.curve_to(12, 4, -12, 4, -22, 0); c.close_path()
    c.move_to(-22, 2); c.curve_to(-12, 16, 12, 16, 22, 2); c.curve_to(10, 6, -10, 6, -22, 2); c.close_path()   # the lower lip
    c.set_source_rgb(*hx('e8336e')); c.fill_preserve(); c.set_source_rgb(*hx('a3184a')); c.set_line_width(2.5); c.stroke()
    c.restore()

def myai_kiss_mark(c, x, s, tilt=0, bob=0):
    """The lipstick print on MY AI's dome in its own frame (it turns with the head's tilt): the same place as in s8b."""
    c.save(); c.translate(x, GY); c.translate(0, -280 * s - bob); c.scale(s, s)
    c.translate(*A.NECK); c.rotate(math.radians(max(-15, min(15, tilt)))); c.translate(-A.NECK[0], -A.NECK[1])
    kiss_mark(c, 42 / s, (1181 + 22 - (GY - 280 * s)) / s, 1.35 / s)
    c.restore()

def shot8(stage='a', bend=12, hop_k=1.0, dog_dx=0.0, walk_dx=0.0, walk_ph=1.0, heart_k=1.0, mark=False, smooch=0.0, squash=0.0, ax_fix=None):
    """s8 (shot list: Eva tucks the strip away, bends and kisses MY AI's dome, walks out right; MY AI's antenna lights, Hoody
    watches her go). a: the kiss: the strip's top out of her coat pocket, she bends to the dome, a heart, the antenna lit.
    b: she walks out right, the leash off-frame ahead (the dog gone first); MY AI and Hoody look after her."""
    PROPS.clear(); s, c = new(); park(c); booth(c)
    ax = 520; hxp = 250
    if stage == 'a':
        dx = 690 + dog_dx; ground_shadow(c, dx + 20, 60); collar = E.dog(c, dx, GY, .8, look=-1)
        if dog_dx == 0: E.leash(c, collar, RING, sag=40)
    ground_shadow(c, hxp, 90)
    AWAY[0] = True
    with look(0): hoody_standing(c, hxp, expr='deadpan' if stage == 'a' else 'dismissive', gaze=16 if stage == 'a' else 30)   # b: he watches her go, "of course" (Tomas 12 Dec)
    AWAY[0] = False
    ground_shadow(c, ax, 80)
    if stage == 'a':                                                          # v3 (Tomas A): she leans 12 deg, MY AI hops HIGH
        ex = 830                                                                # beside her face: the dome at her lips, no bodies
        piv = (ex, GY - 226 * ES); hy0 = GY - 690 * ES + 40 * ES; a_ = -math.radians(bend)    # crossing (v1 58, v2 28 failed)
        fx = piv[0] + (ex - piv[0]) * math.cos(a_) - (hy0 - piv[1]) * math.sin(a_)
        fy = piv[1] + (ex - piv[0]) * math.sin(a_) + (hy0 - piv[1]) * math.cos(a_)
        lips = (fx - 18, fy + 44)
        ground_shadow(c, ex, 90)
        face = eva_bent(c, ex, bend)                                           # v4: SHE is behind, MY AI hops up IN FRONT of
        ax = round(lips[0] - 84); hop = round((1181 - (lips[1] - 36)) * hop_k)  # her: the dome's top just under her lips (depth,
        ell(c, ax, GY + 4, 60, 12); c.set_source_rgba(0, 0, 0, .12); c.fill()   # not distance: beside her it always met her
        if ax_fix is not None: ax = ax_fix                                     # film: it jumps straight up, stays at one x
        if squash: c.save(); c.translate(ax, GY); c.scale(1 + squash, 1 - squash); c.translate(-ax, -GY)
        A.myai(c, ax, GY, AS, eye='happy', look=(0, -14), arms=('down', 'down'), bob=hop)   # shoulders, v3)
        if mark: myai_kiss_mark(c, ax, AS, bob=hop)                           # film: the print shows as she pulls away
        if squash: c.restore()
        tip = (ax, 1114 + 12 - hop)
        if heart_k > 0: heart(c, lips[0] + 70, lips[1] - 30 - 30 * (1 - heart_k), 24 * heart_k)
        for i in range(3 if smooch > 0 else 0):                                # film: the smooch, little hearts off the contact
            heart(c, lips[0] + 20 + 40 * i, lips[1] - 50 - 90 * smooch - 30 * i, 12 * (1 - .5 * smooch))
        PROPS.append(('eva_face', face[0] - 40, face[1] - 40, face[0] + 40, face[1] + 40))
    else:
        ground_shadow(c, ax, 80)
        A.myai(c, ax, GY, AS, eye='happy', look=(18, 0), arms=('down', 'down'))
        tip = (ax, 1114 + 12)
        kiss_mark(c, ax + 42, 1181 + 22, 1.35)                                # where her lips met the dome (top-right)
        ex = 830 + walk_dx; ground_shadow(c, ex, 90)
        lh = E.eva(c, ex, GY, ES, expr='charmed', pose='coffee', leash=False, cup=False, gaze=14, walk=walk_ph)
        limb(c, [lh, (lh[0] + 120, lh[1] + 60), (W + 40 + walk_dx, GY - 120)], 6, RED)   # the leash, the dog already off-frame
        eva_hands(c, ex, 'leash', walk=walk_ph)                                     # canon: the leash in a grip, the other quiet
    ell(c, *tip, 30, 30); c.set_source_rgba(1, .36, .54, .35); c.fill()       # the antenna lights (pink: the kiss)
    ell(c, *tip, 14, 14); fs(c, A.PINK, 4)
    F.topbar(c, 'ITS PHOTO'); return s

def shot10(t=0.5):
    """s10, the booth camera (480-497): they settle into frame 0's pose; t=1 IS frame 0 (locked k0). The key at t: Hoody
    drops in from the left onto the bench, MY AI hops in from the right, both already in frame 0's pose (the arms land with
    them); the bar back to OUR PHOTO and the caption, as frame 0 (the loop's seam is frame 0 itself)."""
    if t >= 1: return F.booth(0)
    F.BOXES.clear(); F.STORY.clear()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    F.booth_set(c); F.bench(c)
    e = 1 - F.ss(t)                                                           # 1 at the start of the settle, 0 at frame 0
    c.save(); c.translate(0, -70 * e); F.hoody(c, 0, 0.0, 'happy'); c.restore()          # v2: they DROP onto the bench (from the
    c.save(); c.translate(0, -130 * e); F.robot(c, 0, 0.0, 'happy'); c.restore()          # sides cut the thumb and its arm at the edges)
    F.topbar(c, 'OUR PHOTO')
    if F.CAPTION_ON[0]: F.caption(c)
    return surf

PUSH = 1.6                                   # s6's push-in (Tomas A, 12 Dec): hands ~1.6x, readable at insert size
def shot6(push=True, lens=True, e=None, lens_in=1.0):
    """s6, the insert (Tomas A, 12 Dec, after two failed holds): two keys of one shot.
    s6a (push=False, lens=False): the whole strip, all three photos, in ONE Hoody hand: canon `pinch` on its bottom-left
      corner, the forearm from the bottom-left (canon: a narrow card reads held when the forearm visibly goes into the
      hand; the thing runs away from the contact, never across the hand).
    s6 (push=True): the camera pushed in 1.6x on photo 3; MY AI's magnifier on the thumb (the lens shows 3b itself,
      magnified under its centre); the handle's butt inside MY AI's mitt (canon: the object first, its end in the fist)."""
    PROPS.clear(); s, c = new(); park(c)
    ee = 1.0 if e is None else e
    if push:                                                                            # step 4: the park 12 % less saturated in the push
        c.save(); c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5, .5, .5, .12 * ee); c.paint(); c.restore()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .25); c.fill()
    sw = 315; pw = sw * .84; ph = pw * 1.25; gap = sw * .08
    sx = (W - sw) / 2; sy = 400; p3top = sy + gap + 2 * (ph + gap)
    k = (1 + (PUSH - 1) * ee) if push else 1.0
    anchor, onto = (sx + sw / 2, p3top + ph / 2 + 60), (W / 2 - 40, 1130)
    if e is not None: onto = (anchor[0] + (onto[0] - anchor[0]) * ee, anchor[1] + (onto[1] - anchor[1]) * ee)      # step 4: 70 px lower (bar clear of photo 2)            # photo 3 just under the bar after the push
    c.save()
    if push: c.translate(*onto); c.scale(k, k); c.translate(-anchor[0], -anchor[1])
    scr = lambda X, Y: ((X - onto[0]) / k + anchor[0], (Y - onto[1]) / k + anchor[1]) if push else (X, Y)   # screen -> scene
    h = strip(c, sx, sy, sw); PROPS.append(('strip', sx, sy, sx + sw, sy + h))
    # Hoody's hand: canon pinch on the bottom-left corner, forearm from the bottom-left edge of the frame
    hw = 120; d = (-.42, -.91); n = math.hypot(*d); d = (d[0] / n, d[1] / n)       # from the bottom-RIGHT: the lens keeps the left
    contact = (sx + sw - 22, sy + h - 22)                                            # the corner sits in the pinch's notch,
    hh = (contact[0] + .21 * hw, contact[1] + .54 * hw)                               # measured on the drawn hand (-0.21, -0.54 w)
    far = scr(W + 80, H + 80) if push else (hh[0] - d[0] * 700, hh[1] - d[1] * 700)
    if e is not None and push:                                                          # film: the forearm keeps its line in the push
        far = (hh[0] - d[0] * 700, hh[1] - d[1] * 700)
    limb(c, [far, (hh[0] - d[0] * .65 * hw, hh[1] - d[1] * .65 * hw)], 92, NAVY)
    F.canon_hand(c, 'pinch', hh, d, -1, w=hw, skin=SKIN, line=.78)                    # step 2: outline 22 % thinner
    PROPS.append(('hoody_hand', contact[0] - 30, hh[1] - .6 * hw, hh[0] + .6 * hw, hh[1] + .6 * hw))
    if lens:
        z = pw / 700
        pcx, pcy = sx + sw / 2, p3top + ph / 2
        hcx, hcy = S3.HAND[0], S3.HAND[1] - 110
        tx, ty = pcx + (hcx - P3C[0]) * z, pcy + (hcy - P3C[1]) * z
        r = 116; mx, my = tx - 20, ty; m = 1.7
        if lens_in < 1: mx, my = mx - 420 * (1 - lens_in), my + 620 * (1 - lens_in)   # film: MY AI brings it in from the bottom-left
        if lens_in < 1:                                                                 # film (Tomas 13 Dec, "where does the
            s.flush(); snap = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)              # reflection come from?"): on its way in,
            cs_ = cairo.Context(snap); cs_.set_source_surface(s); cs_.paint()           # the glass magnifies what is UNDER it
            dxy = c.user_to_device(mx, my); rd = c.user_to_device_distance(r - 8, 0)[0]
            c.save(); c.identity_matrix(); c.new_path(); c.arc(dxy[0], dxy[1], rd, 0, 2 * math.pi); c.clip()
            c.translate(*dxy); c.scale(m, m); c.translate(-dxy[0], -dxy[1]); c.set_source_surface(snap); c.paint()
            c.restore()
        else:                                                                           # on the thumb: 3b itself, magnified (key s6)
            c.save(); c.new_path(); c.arc(mx, my, r - 8, 0, 2 * math.pi); c.clip()
            c.translate(mx, my); c.scale(z * m, z * m); c.translate(-(hcx - 20 / z), -hcy); c.set_source_surface(b3()); c.paint()
            c.restore()
        # MY AI's claw (series prop, perfect-date/characters/myai_claw.py; Tomas 12 Dec): the handle drawn first, its butt
        # between the claw's jaws; the arm from the bottom-left with its elbow in frame (UptimeZ's gripper lesson)
        a = math.radians(112); u = (math.cos(a), math.sin(a)); cs = 2.2; th = 44
        h0 = (mx + u[0] * (r - 6), my + u[1] * (r - 6)); hL = 230
        butt = (h0[0] + u[0] * hL, h0[1] + u[1] * hL)
        grip = (butt[0] - u[0] * CL.R * cs * 1.7, butt[1] - u[1] * CL.R * cs * 1.7)         # step 1 (12 Dec): the butt runs THROUGH
        c.save(); c.translate(*h0); c.rotate(a); rr(c, 0, -th / 2, hL, th, th / 2); fs(c, hx('8a4b2a'), 7); c.restore()   # the claw and out
        elbow = (grip[0] - 150, grip[1] + 40)
        shoulder = scr(-120, H + 60) if push else (grip[0] - 260, grip[1] + 420)
        for wd, col in ((A.ARM_W * cs + 16, INK), (A.ARM_W * cs, WHITE)):
            limb(c, [shoulder, elbow, grip], wd, col)
        CL.draw(c, *grip, a + math.pi, cs, 0, gap=th / cs)
        c.new_path(); c.arc(mx, my, r - 26, math.radians(198), math.radians(246))       # step 3: the glass's glint, top-left
        c.set_source_rgba(1, 1, 1, .75); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        ell(c, mx - (r - 26) * .42, my - (r - 26) * .93, 5, 5); c.set_source_rgba(1, 1, 1, .75); c.fill()
        ell(c, mx, my, r, r); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
        ell(c, mx, my, r, r); c.set_source_rgb(*YEL); c.set_line_width(10); c.stroke()
        PROPS.append(('magnifier', mx - r, my - r, mx + r, my + r)); PROPS.append(('claw', grip[0] - 50, grip[1] - 50, grip[0] + 50, grip[1] + 50))
    c.restore()
    if push:                                                                            # PROPS in screen coordinates
        PROPS[:] = [(n_, (x0 - anchor[0]) * k + onto[0], (y0 - anchor[1]) * k + onto[1], (x1 - anchor[0]) * k + onto[0], (y1 - anchor[1]) * k + onto[1]) for n_, x0, y0, x1, y1 in PROPS]
    F.topbar(c, 'ITS PHOTO'); return s

def shot6a(): return shot6(push=False, lens=False)

def handover(kind='snatch', t=0.0, streak=None):
    """The hand-over inserts (Tomas grill 13 Dec, 1A: six cold viewers read the wide-shot grab as "she hands it").
    Same look as s6: the park washed 25 %, the strip 315 px wide, canon `pinch` hands, forearms from the frame's edges.
    Eva (yellow sleeve) pinches the top-right corner from the right edge; Hoody (navy) the bottom-left from the bottom-left.
    kind 'snatch' (shot 5): HE yanks it to the left; her pinch stays, empty. kind 'back' (shot 7): SHE yanks it right;
    his pinch stays, empty. t: 0 both hold, ~.35 the yank under way, 1 it is gone with the winner's hand."""
    PROPS.clear(); s, c = new(); park(c)
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .25); c.fill()
    sw = 315; hw = 120; sx0 = (W - sw) / 2; sy0 = 470
    hgt = sw * .08 + 3 * (sw * .84 * 1.25 + sw * .08) + sw * .10
    cx0, cy0 = sx0 + sw / 2, sy0 + hgt / 2                                         # the strip's centre at rest
    sgn = -1 if kind == 'snatch' else 1                                            # snatch: to the left; back: to the right
    tt = max(0.0, min(1.0, t))
    dx, dy, rot = sgn * 900 * tt, (420 if kind == 'snatch' else -160) * tt, sgn * .28 * tt   # sideways, clear of the bar and the bottom edge
    def on_strip(px, py):                                                          # a point of the strip at rest -> now
        x, y = px - cx0, py - cy0; cr, sr = math.cos(rot), math.sin(rot)
        return (cx0 + dx + x * cr - y * sr, cy0 + dy + x * sr + y * cr)
    def hand(contact, d, side, sleeve, skin, rot_=0.0):
        cr, sr = math.cos(rot_), math.sin(rot_); d = (d[0] * cr - d[1] * sr, d[0] * sr + d[1] * cr)
        h = (contact[0] - d[0] * .58 * hw, contact[1] - d[1] * .58 * hw)          # canon pinch: its notch .58 w along d
        limb(c, [(h[0] - d[0] * 900, h[1] - d[1] * 900), (h[0] - d[0] * .65 * hw, h[1] - d[1] * .65 * hw)], 92, sleeve)
        if sleeve == NAVY:                                                         # round A (13 Dec): HIS hoodie's ribbed cuff,
            cx_, cy_ = h[0] - d[0] * .95 * hw, h[1] - d[1] * .95 * hw              # so the hand reads as Hoody's (cold test: "who won?")
            px_, py_ = -d[1], d[0]
            c.save(); c.translate(cx_, cy_); c.rotate(math.atan2(d[1], d[0]))
            rr(c, -26, -54, 52, 108, 14); fs(c, hx('2a3557'), 7)
            for k_ in (-14, 0, 14):
                c.new_path(); c.move_to(k_, -44); c.line_to(k_, 44); c.set_source_rgb(*hx('16203a')); c.set_line_width(5); c.stroke()
            c.restore()
        F.canon_hand(c, 'pinch', h, d, side, w=hw, skin=skin, line=.78)
        return h
    eva_c = (sx0 + sw - 22, sy0 + 22); hoo_c = (sx0 + 22, sy0 + hgt - 22)          # the two corners at rest
    d_eva = (-.93, .37); d_hoo = (.42, -.91)                                       # she stands right (her forearm from the right edge)
    d_eva = (d_eva[0] / math.hypot(*d_eva), d_eva[1] / math.hypot(*d_eva)); d_hoo = (d_hoo[0] / math.hypot(*d_hoo), d_hoo[1] / math.hypot(*d_hoo))
    k = streak if streak is not None else (1.0 if 0 < tt < 1 else (.6 if tt >= 1 else 0.0))
    if k > 0 and tt > 0:                                                           # speed lines along the yank
        speed_lines(c, (cx0, cy0), on_strip(cx0, cy0), k, n=5, sp=60)
    c.save(); c.translate(*on_strip(cx0, cy0)); c.rotate(rot); strip(c, -sw / 2, -hgt / 2, sw); c.restore()
    PROPS.append(('strip',) + tuple(on_strip(sx0, sy0)) + tuple(on_strip(sx0 + sw, sy0 + hgt)))
    if kind == 'snatch':                                                           # his hand travels with the strip,
        hand(on_strip(*hoo_c), d_hoo, 1, NAVY, SKIN, rot)                          # hers stays where the corner was
        hand(eva_c, d_eva, -1, E.COAT, E.SKIN_E)
    else:
        hand(hoo_c, d_hoo, 1, NAVY, SKIN)
        hand(on_strip(*eva_c), d_eva, -1, E.COAT, E.SKIN_E, rot)
    F.topbar(c, 'ITS PHOTO'); return s

def shot9(coin_dy=0.0, tilt=6, walk=0.0, glow=0.0, label='ITS PHOTO', inside=False, hop=0.0):
    """s9: Eva and the dog gone; Hoody holds up a coin to MY AI by the booth. Bar back to OUR PHOTO when the coin drops."""
    PROPS.clear(); s, c = new(); park(c)
    if inside:                                                           # film: they are in, the coin dropped, the flash
        booth(c, feet=[(120, hx('1f2230')), (172, hx('1f2230')), (252, WHITE), (290, WHITE)], glow=glow)
        F.topbar(c, label); return s
    booth(c, curtain=.5 * min(1, walk * 2))
    # grill 13 Dec, 4A: he goes first (he is nearer the door), three steps; MY AI rolls after him, leaning into it, and
    # stops clear of him (x 430: its left edge right of his right edge); both hop for the door at the end
    wh = min(1.0, walk / .8); wa = max(0.0, (walk - .25) / .75)
    ax = 780 - 350 * wa; ground_shadow(c, ax, 80)
    c.save(); c.translate(0, -hop)                                   # measured: its right edge (x + 156) clear of the rail (x <= 940)
    A.myai(c, ax, GY, AS, eye='happy', look=(-14, 0), arms=('hip', 'hip'), tilt=tilt, walk=(wa * 14 if walk > 0 else None),
           rot=(-.12 * math.sin(math.pi * wa) if walk > 0 else 0))
    myai_kiss_mark(c, ax, AS, tilt=tilt)
    c.restore()                                    # s8's print stays on its dome (Tomas A, 12 Dec)
    hxp = 520 - 330 * wh; ground_shadow(c, hxp, 90)                      # beside the booth, clear of the hook and of MY AI
    c.save(); c.translate(0, -hop - (14 * abs(math.sin(wh * 3 * math.pi)) if 0 < wh < 1 else 0))   # his steps' bounce
    hoody_standing(c, hxp, expr='hopeful', right=('coin', (hxp + 200, GY - 560 + coin_dy)), gaze=14,
                   step=(wh * 6 * math.pi if 0 < wh < 1 else None))
    c.restore()   # over the gap, off its antenna; elbow 83 deg (74-145)   # chest height, toward MY AI (a coin at the ear reads as a phone call)
    F.topbar(c, label); return s

if __name__ == '__main__':
    out = os.path.join(HERE, 'stills'); os.makedirs(out, exist_ok=True)
    for name, fn in (('ext_set', shot_set), ('ext_s4', shot4), ('ext_s5a', lambda: shot5('a')), ('ext_s5ab', lambda: shot5('ab')), ('ext_s5b', lambda: shot5('b')), ('ext_s7a', lambda: shot7('a')), ('ext_s7b', lambda: shot7('b')), ('ext_s8a', lambda: shot8('a')), ('ext_s8b', lambda: shot8('b')), ('ext_s10a', lambda: shot10(0.45)), ('ext_s6a', shot6a), ('ext_s6', shot6), ('ext_s9', shot9)):
        surf = fn(); surf.write_to_png(os.path.join(out, name + '.png'))
        print(name, [(p[0], round(p[1]), round(p[2]), round(p[3]), round(p[4])) for p in PROPS])
    print('coin arm bend', {k: round(v) for k, v in F.ANGLES.items() if isinstance(k, tuple) and k[0] == 'coin'})
