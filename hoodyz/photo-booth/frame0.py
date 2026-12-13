"""Photo Booth: frame 0 and the elbow shove (shot 1a-1b), as stills for Tomas before any motion.
The film's frame is the booth camera (grill 3, A). One pose function, booth(f), draws every frame of shot 1, so the
loop's last frame can call booth(0) and match exactly.

Hands: Hoody's thumbs-up is the canon row `thumb` from DITreneris/uptimez main (src/hands_ps.py), loaded from
$UPTIMEZ (default /home/claude/uptimez/src); MY AI keeps its rig mitts.
  python3 frame0.py            -> stills/k0_frame0.png ... k3_photo.png, stills/sheet_270.png"""
import os, sys, math, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); PD = os.path.join(HERE, '..', 'perfect-date')
UZ = os.environ.get('UPTIMEZ', '/home/claude/uptimez/src')

# the canon hand module, with uptimez's own kit (both repos call their kit "kit")
sys.path.insert(0, UZ); import hands_ps as HP, canon_hands as CH
CH.setup()                             # the current edition (thumb, palm v6, quiet v8, left/right rule)
sys.path.remove(UZ)
for m in ('kit',): sys.modules.pop(m, None)
sys.path[:0] = [PD, os.path.join(PD, 'characters')]
import cairo
import kit as K
from kit import INK, WHITE, NAVY, SKIN, YEL, rr, fs, ell, limb, txt, hx, lerp, ss, cl, W, H
import chars as C                     # also registers the 'young' era
import myai as A
import render as R                     # Perfect Date's Hoody: the canonical seated figure (Perfect Trip's bench uses it)

# ---------------- sizes (series rule: MY AI 0.6 of Hoody's standing height = 1.08 x his scale) ----------------
S = 1.7; AS = 1.08 * S
SEAT = 1480                            # the bench top: everything that reads sits above ~1600
HX, AX = 330, 784                      # Hoody's and MY AI's x on the bench
JEANS = hx('3b4a6b'); BENCH = hx('2d6f86'); BENCH_D = hx('1d4d61')
CURT_A, CURT_B = hx('ffd3ad'), hx('e8706a'); DRAPE = hx('b8344a'); DRAPE_L = hx('d7484b')

DRAPE_D = hx('8a2238')
def bez_fn(p0, p1, p2, p3, n=80):
    """x(y) of a cubic bezier that runs downward (sampled; for a drape's edge)."""
    pts = []
    for i in range(n + 1):
        t = i / n; m = 1 - t
        pts.append((m**3 * p0[1] + 3 * m * m * t * p1[1] + 3 * m * t * t * p2[1] + t**3 * p3[1],
                    m**3 * p0[0] + 3 * m * m * t * p1[0] + 3 * m * t * t * p2[0] + t**3 * p3[0]))
    def f(y):
        if y <= pts[0][0]: return pts[0][1]
        for (ya, xa), (yb, xb) in zip(pts, pts[1:]):
            if y <= yb: return xa + (xb - xa) * (y - ya) / max(1e-6, yb - ya)
        return pts[-1][1]
    return f

def pleated(c, left, right, y0, y1, n, lw=7, hem=True, seed=0.0):
    """A drape in the series' flat style (Tomas grill 12 Dec, A): pleats as alternating dark/light bands that span the
    drape's own width at every height, so they bunch where it is narrow (at the rail, at a pulled edge) and fan out where
    it is wide; a highlight down each light band; a scalloped hem. left/right: x(y) of the drape's sides."""
    ys = list(range(int(y0), int(y1) + 1, 8))
    def u_x(u, y):
        w = right(y) - left(y)
        uu = u + (.018 * math.sin(y / 190 + u * 9 + seed) if 0 < u < 1 else 0)
        return left(y) + uu * w
    def outline():
        c.new_path(); c.move_to(left(y0), y0)
        for y in ys: c.line_to(right(y), y)
        if hem:
            for i in range(n, 0, -1):
                xa, xb = u_x(i / n, y1), u_x((i - 1) / n, y1)
                c.curve_to(xa, y1 + 14, xb, y1 + 14, xb, y1) if i % 2 else c.curve_to(xa, y1 - 6, xb, y1 - 6, xb, y1)
        else: c.line_to(left(y1), y1)
        for y in reversed(ys): c.line_to(left(y), y)
        c.close_path()
    outline(); c.set_source_rgb(*DRAPE); c.fill_preserve(); c.save(); c.clip()
    for i in range(n):
        a, b = i / n, (i + 1) / n
        if i % 2 == 0:                                                   # the pleat turning away: a dark band
            c.new_path(); c.move_to(u_x(a, y0), y0)
            for y in ys: c.line_to(u_x(a + (b - a) * .15, y), y)
            c.line_to(u_x(a + (b - a) * .15, y1 + 20), y1 + 20); c.line_to(u_x(b - (b - a) * .1, y1 + 20), y1 + 20)
            for y in reversed(ys): c.line_to(u_x(b - (b - a) * .1, y), y)
            c.close_path(); c.set_source_rgb(*DRAPE_D); c.fill()
        else:                                                            # the pleat facing us: a highlight down its crest
            c.new_path(); c.move_to(u_x(a + (b - a) * .45, y0), y0)
            for y in ys: c.line_to(u_x(a + (b - a) * .45, y), y)
            c.set_source_rgb(*DRAPE_L); c.set_line_width(max(6, (right(y1) - left(y1)) / n * .22)); c.stroke()
    c.restore()
    if lw: outline(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()

# ---------------- set: the booth seen from its lens ----------------
def booth_set(c, side_curtain=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *CURT_A); g.add_color_stop_rgb(1, *CURT_B)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for x in range(-40, W + 80, 118):                         # back-curtain folds
        c.move_to(x, 0); c.curve_to(x + 30, 600, x - 10, 1300, x + 14, H)
        c.set_source_rgba(.7, .2, .3, .10); c.set_line_width(34); c.stroke()
    for q in (0, 1):                                          # the booth's side drapes, left and right edges
        c.save()
        if q: c.translate(W, 0); c.scale(-1, 1)
        pleated(c, lambda y: -20, bez_fn((120, 0), (96, 520), (40, 1100), (18, H)), 0, H + 30, 4, hem=False, seed=q)   # grill 12 Dec
        c.restore()

SEAT_TOP = SEAT - 56                   # the seat's top surface, seen a little from above (the lens is at face height)
FLOOR_Y = SEAT + int(176 * S) + 14     # where Hoody's canon shoes rest (R.hoody sit: shoes at waist + 176 s)
BENCH_TOP = hx('4aa3bd'); BENCH_EDGE = hx('1d4d61'); FLOOR = hx('3a2f3f')
def bench(c):
    """The booth bench, one blue: a lighter seat surface, a darker front face down to the floor, the floor under it.
    The seat's front lip is drawn later, over the legs (R.hoody's seat_front, recoloured), as the canon orders it."""
    c.rectangle(0, FLOOR_Y, W, H - FLOOR_Y); c.set_source_rgb(*FLOOR); c.fill()
    c.move_to(-20, FLOOR_Y); c.line_to(W + 20, FLOOR_Y); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    rr(c, -40, SEAT, W + 80, FLOOR_Y - SEAT + 40, 0); fs(c, BENCH, 7)                   # the front face (the base)
    c.rectangle(0, FLOOR_Y - 26, W, 26); c.set_source_rgba(0, 0, 0, .18); c.fill()       # the face darkens at the floor
    c.move_to(-40, SEAT); c.line_to(-40, SEAT_TOP + 10); c.line_to(W + 40, SEAT_TOP + 10); c.line_to(W + 40, SEAT); c.close_path()
    fs(c, BENCH_TOP, 7)                                                                  # the seat surface
    seat_lip(c)                                                                          # the edge, also where nobody sits

def contact(c, x, w, y=None):
    """A soft contact shadow on the seat surface under a sitter."""
    ell(c, x, (SEAT - 22) if y is None else y, w, 20); c.set_source_rgba(0, 0, 0, .22); c.fill()

def seat_lip(c):
    """The seat's front edge over the legs, the canon's seat_front, across the whole bench, in the darker blue."""
    rr(c, -40, SEAT - 12, W + 80, 34, 12); fs(c, BENCH_EDGE, 7)

# ---------------- Hoody, seated, seen from the lens ----------------
def ik(sh, h, L1, L2):                                        # two bones, the lower elbow (rules: the elbow stays low)
    dx, dy = h[0] - sh[0], h[1] - sh[1]; d = min(math.hypot(dx, dy), L1 + L2 - .5); th = math.atan2(dy, dx)
    a = math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    cands = [(sh[0] + L1 * math.cos(th + b * a), sh[1] + L1 * math.sin(th + b * a)) for b in (-1, 1)]
    e = max(cands, key=lambda p: p[1]); h2 = (sh[0] + d * math.cos(th), sh[1] + d * math.sin(th))
    inner = math.degrees(math.pi - math.acos(max(-1, min(1, (L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2)))))
    return e, h2, 180 - inner                                 # elbow, hand, the elbow's inner angle (degrees)

class _K:                                                     # hands_ps wants an object with .c
    def __init__(s, c): s.c = c

ANGLES = {}                                                   # measured per drawing, for the checklist

def smiley(c, x, y, r):
    ell(c, x, y, r, r); fs(c, YEL, max(3, r * .16))
    for q in (-1, 1): ell(c, x + q * r * .36, y - r * .18, r * .12, r * .17); c.set_source_rgb(*INK); c.fill()
    c.arc(x, y + r * .05, r * .5, .45, math.pi - .45); c.set_source_rgb(*INK); c.set_line_width(max(2.5, r * .13)); c.stroke()

def smiley_big(c, x, y, r):
    """The simpler smiley for the bigger thumb: a yellow disc, two dots, one thick smile."""
    ell(c, x, y, r, r); fs(c, YEL, max(3, r * .14))
    for q in (-1, 1): ell(c, x + q * r * .34, y - r * .20, r * .13, r * .13); c.set_source_rgb(*INK); c.fill()
    c.arc(x, y + r * .02, r * .52, .5, math.pi - .5); c.set_source_rgb(*INK); c.set_line_width(max(3, r * .17)); c.set_line_cap(1); c.stroke()

class _Thin:                                                  # a context whose strokes are `f` as wide (an insert's big hand)
    def __init__(s, c, f): s._c, s._f = c, f
    def set_line_width(s, w): s._c.set_line_width(w * s._f)
    def __getattr__(s, n): return getattr(s._c, n)

def canon_hand(c, g, h, d, arm, w, skin=None, line=1.0):
    """Any canon row at Hoodyz's line weight: built at width 16 and scaled (outline about 12 px). skin: the owner's.
    line < 1 thins the outline (12 Dec, Photo Booth s6: a hand drawn big in an insert scales its outline with it)."""
    w0 = 16.0; k = w / w0
    c.save(); c.translate(*h); c.scale(k, k); HP.draw(_K(c if line == 1.0 else _Thin(c, line)), g, 0, 0, w0, skin or SKIN, d, arm); c.restore()

_TIP = {}
def thumb_tip(d, w):
    """Where the canon thumb's tip lands, measured on the drawn hand (not guessed): the topmost skin pixel, offscreen."""
    key = (round(d[0], 2), round(d[1], 2), round(w))
    if key not in _TIP:
        n = int(4 * w); surf = cairo.ImageSurface(cairo.FORMAT_RGB24, n, n); c = cairo.Context(surf)
        c.set_source_rgb(1, 1, 1); c.paint(); canon_hand(c, 'thumb', (n / 2, n / 2), d, -1, w)
        import numpy as np
        a = np.frombuffer(surf.get_data(), np.uint8).reshape(n, surf.get_stride() // 4, 4)[:, :n, :3].astype(int)
        skin = (abs(a[..., 2] - 255) < 8) & (abs(a[..., 1] - 222) < 10) & (abs(a[..., 0] - 194) < 12)
        ys, xs = np.nonzero(skin); top = ys.min(); x = xs[ys <= top + w * .12].mean()
        _TIP[key] = (x - n / 2, top - n / 2)
    return _TIP[key]

THUMB = ['v5b']                      # 12 Dec: Tomas picked v5b (was 'canon', then v4 via the gates)
HANDFILL = [None]                     # the silhouette test in the frame: the whole hand filled black                     # 'v2': thumb_v2.py, the attempt after Tomas's thumb audit (not canon yet)
SMILEY = [True]
def thumb_hand(c, hx_, hy, d, w=100):
    """Canon row `thumb`; the smiley sits on the pad of the thumb, just under its measured tip."""
    if THUMB[0] in ('v4', 'v5a', 'v5b'):
        import thumb_v4 as T4, thumb_v5 as T5
        ww = w * 1.20                                         # 20 % bigger than v2 in the frame
        fill = HANDFILL[0] or SKIN
        if THUMB[0] == 'v4': (tx, ty), wt = T4.draw(c, hx_, hy + .10 * ww, ww, fill, side=-1, d=d, arm_w=44 * S)
        else: (tx, ty), wt = T5.draw(c, hx_, hy + .10 * ww, ww, fill, side=-1, d=d, arm_w=44 * S, variant=THUMB[0][-1])   # candidates, 12 Dec
        STORY.append(('thumb', *c.user_to_device(hx_ - .55 * ww, ty - wt * .6), *c.user_to_device(hx_ + .55 * ww, hy + .2 * ww)))
        if SMILEY[0] and not HANDFILL[0]: smiley_big(c, tx, ty + wt * .50, wt * .46 * (.32 / .28 if THUMB[0] == 'v5b' else 1))   # v5b's thumb is slimmer: the smiley keeps its size
        return tx, ty
    if THUMB[0] == 'v3':
        import thumb_v3 as T3
        ww = w * 1.12                                         # 12 % bigger: the gesture reads on a phone
        (tx, ty), wt = T3.draw(c, hx_, hy + .25 * ww, ww, SKIN, side=-1)
        if SMILEY[0]: smiley(c, tx, ty + wt * .62, wt * .36)
        return tx, ty
    if THUMB[0] == 'v2':
        import thumb_v2 as T2
        (tx, ty), wt = T2.draw(c, hx_, hy + .25 * w, w * 1.05, SKIN, side=1)
        if SMILEY[0]: smiley(c, tx, ty + wt * .55, wt * .38)
        return tx, ty
    canon_hand(c, 'thumb', (hx_, hy), d, -1, w)
    ox, oy = thumb_tip(d, w); r = .15 * w
    if SMILEY[0]: smiley(c, hx_ + ox, hy + oy + r * 1.05, r)
    return hx_ + ox, hy + oy

def hoody(c, f, pop=0.0, expr='happy', back_drop=0.0):
    """Hoody seated, drawn by the canon: R.hoody(pose='sit') - legs, knees, shoes, hoodie and head exactly as Perfect Date
    and Perfect Trip draw him. Only the arms are ours (canon hand rows): R.hoody's own K.arm calls are captured for
    their shoulder points and not drawn. pop 0..1: the shove - he slides out of the left edge, tipping away."""
    lean = .07 - .55 * pop
    px = -820 * ss(pop) ** 1.6; py = -50 * math.sin(math.pi * pop)
    x0, gy = HX + px, SEAT + py
    cap = []                                                  # every kit instance R may call (12 Dec: loaded through
    kits = {id(m): m for m in (K, getattr(R, 'K', None), getattr(getattr(R, 'K', None), 'K', None), sys.modules.get('kit'))
            if m is not None and 'arm' in m.__dict__}.values()   # exterior.py, R reached another copy and the capture missed)
    origs = [(m, m.arm) for m in kits]
    for m in kits: m.arm = lambda c_, P, s_, *a, **k: cap.append([c_.user_to_device(*q) for q in P])
    wood = R.seat_front
    try:                                   # the canon's seat lip, kept in its place in the order (legs, lip,
        def _lip(c_, a, b, y):                                # knees), drawn straight across the whole bench in its blue
            c_.save(); c_.identity_matrix(); seat_lip(c_); c_.restore()
        R.seat_front = _lip
        R.hoody(c, x0, gy, S, expr=expr, pose='sit', seat=(x0 - 150 * S, x0 + 150 * S), arms=('rest', 'rest'), rot=lean,
                blink=False, gaze=14 if pop < .3 else 0, f=f)
    finally:
        for m, o in origs: m.arm = o
        R.seat_front = wood
    assert len(cap) == 2, 'frame0.hoody: the arm capture missed (kit instance)'
    sh_l, sh_r = c.device_to_user(*cap[0][0]), c.device_to_user(*cap[1][0])   # 13 Dec: device -> user (under shot2's kneel
                                                                    # translate the arms were shifted twice: 120 px above the body)
    hy = gy - 326 * S; head = (x0 - (hy - gy) * math.sin(lean), gy + (hy - gy) * math.cos(lean))
    if pop == 0: STORY.append(('hoody face', head[0] - 100 * S, head[1] - 72 * S, head[0] + 100 * S, head[1] + 106 * S))
    L1, L2 = 118 * S, 112 * S
    if pop < .05:                                             # right arm round MY AI's back: hidden by its body
        limb(c, [sh_r, (sh_r[0] + 120 * S, sh_r[1] + (40 + back_drop * .6) * S), (sh_r[0] + 210 * S, sh_r[1] + (20 + back_drop) * S)], 44 * S, NAVY)   # back_drop: kneeling, down behind its body
    else:                                                     # flung off: the arm flails up and away, palm open (fix 3:
        e2, h2, inner2 = ik(sh_r, (sh_r[0] + 70 * S, sh_r[1] - 150 * S), L1, L2); ANGLES[(f, 'reach')] = inner2   # it read "whose hand?")
        limb(c, [sh_r, e2, h2], 44 * S, NAVY)
        n = math.hypot(h2[0] - e2[0], h2[1] - e2[1]); d2 = ((h2[0] - e2[0]) / n, (h2[1] - e2[1]) / n)
        canon_hand(c, 'palm', h2, d2, 1, w=56 * S)
    # the thumbs-up arm: elbow low by his side, the fist in front of his belly, the thumb up at chest height (clear of the face)
    # v4: the fist to the side, over the light curtain (Tomas, A), clear of the hair; elbow below the hand, in frame
    tgt = (sh_l[0] - 74 * S, sh_l[1] - 28 * S) if THUMB[0] in ('v4', 'v5a', 'v5b') else (sh_l[0] + 55 * S, sh_l[1] + 95 * S) if THUMB[0] == 'v3' else (sh_l[0] + 14 * S, sh_l[1] + 100 * S) if THUMB[0] == 'v2' else (sh_l[0] + 62 * S, sh_l[1] + 78 * S)   # v2: clear of the drawstrings
    e, h, inner = ik(sh_l, tgt, L1, L2); ANGLES[f] = inner
    limb(c, [sh_l, e, h], 44 * S, NAVY)
    n = math.hypot(h[0] - e[0], h[1] - e[1]); d = ((h[0] - e[0]) / n, (h[1] - e[1]) / n)
    thumb_hand(c, h[0], h[1], d, w=56 * S)
    return head

def robot(c, f, flare=0.0, eye='happy', lean=0.0):
    """Hands on hips; flare 0..1 swings the screen-left elbow out sideways into him (shoulder 42 -> 102, elbow folded);
    lean 0..1 tips it into the hit (fix 1: the elbow has to land in his side, the body behind it). Returns the elbow tip."""
    a1 = lerp(42, 102, flare); a2 = lerp(-104, -140, flare)
    gy = SEAT - 30 + 60 * AS                                  # body bottom (local 220 of 280) on the seat surface
    x = AX - 26 * lean; rot = -.13 * lean
    contact(c, AX, 120 * AS * .62)
    A.myai(c, x, gy, AS, eye=eye, look=(0, 6), arms=((a1, a2), 'hip'), tilt=-4 * flare, rot=rot)
    STORY.append(('robot face', x - 82 * AS, gy - 280 * AS - 54 * AS, x + 82 * AS, gy - 280 * AS + 38 * AS))
    _, (ex, ey), _, _ = A.arm_points(-1, (a1, a2))
    px_, py_ = ex * AS, -280 * AS + ey * AS
    return (x + px_ * math.cos(rot) - py_ * math.sin(rot), gy + px_ * math.sin(rot) + py_ * math.cos(rot))

def topbar(c, label): C.topbar(c, label)

CAPTION = ('Asked my AI for', 'ONE photo together.')
CAPTION_ON = [True]
BOXES = []                                                    # text boxes, for the safe-zone check
STORY = []                                                    # story boxes (faces, the thumb, the contact): (label, x0, y0, x1, y1)
def caption(c, a=1.0):
    for i, s in enumerate(CAPTION):
        size = 56; y = 440 + i * 68
        c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); e = c.text_extents(s); c.restore()
        BOXES.append((s, W / 2 - e.width / 2, y - size * .5, W / 2 + e.width / 2, y + size * .5))
        txt(c, s, W / 2, y, size, WHITE if i == 0 else YEL, lw=12)

# ---------------- shot 1: the shove ----------------
# f0-7 lean in, f8-14 the elbow flares and he pops out, f20-22 the flash, then the photo holds (bar ITS PHOTO)
def impact(c, x, y, k):
    """The bonk at the elbow tip (fix 1: the strokes sat by his mouth and read as "a strange line"): a white burst with an
    ink outline, on his side where the elbow lands, never on his face."""
    if k <= 0: return
    c.save(); c.translate(x - 10, y); c.scale(k, k)
    n = 8; c.new_path()
    for i in range(2 * n):
        r = 62 if i % 2 == 0 else 26; a = i * math.pi / n + .2
        (c.move_to if i == 0 else c.line_to)(r * math.cos(a), r * math.sin(a))
    c.close_path(); fs(c, WHITE, 7)
    c.restore()

def trail(c, head, k):
    """Speed lines behind his head as he flies out to the left."""
    for i in range(3):
        y = head[1] - 120 + i * 120
        c.move_to(head[0] + 230, y); c.line_to(head[0] + 230 + 220 * k, y)
        c.set_source_rgba(*INK, .55 * k); c.set_line_width(9); c.stroke()

# f0-8 the lean-in hold (breathing), f9-12 the elbow flares, f12 contact, f12-21 he pops out of the left edge,
# f22-25 the flash, then the photo holds (bar ITS PHOTO)
FLARE = (9, 12); POP = (12, 21); FLASH = 22
def booth(f):
    BOXES.clear(); STORY.clear()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    booth_set(c); bench(c)
    flare = ss((f - FLARE[0]) / (FLARE[1] - FLARE[0])) - ss((f - 22) / 8)   # fix 2: back to hands on hips for the photo
    hit = ss((f - FLARE[0]) / (FLARE[1] - FLARE[0])) - ss((f - POP[0] - 2) / 6)
    pop = ss((f - POP[0]) / (POP[1] - POP[0]))
    if pop < 1:                                               # one draw order for the whole shot: him, then the robot over him
        if pop < .05: contact(c, HX, 150 * S)
        head = hoody(c, f, pop, 'happy' if f < POP[0] else 'shock')
        if .05 < pop < .9: trail(c, head, math.sin(math.pi * pop))
    elbow = robot(c, f, flare, 'happy', lean=hit)
    if FLARE[1] <= f <= POP[0] + 4:                           # the bonk, at the elbow tip
        impact(c, elbow[0], elbow[1], 1 - (f - FLARE[1]) / 6)
        STORY.append(('contact', elbow[0] - 62, elbow[1] - 62, elbow[0] + 62, elbow[1] + 62))
    if FLASH <= f <= FLASH + 3:                               # the booth's flash
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, [.85, .6, .35, .15][f - FLASH]); c.fill()
    topbar(c, 'OUR PHOTO' if f < FLASH else 'ITS PHOTO')
    if f < 45 and CAPTION_ON[0]: caption(c)
    return surf

if __name__ == '__main__':
    out = os.path.join(HERE, 'stills'); os.makedirs(out, exist_ok=True)
    keys = [(0, 'k0_frame0'), (12, 'k1_contact'), (16, 'k2_out'), (30, 'k3_photo')]
    files = []
    for f, name in keys:
        p = os.path.join(out, name + '.png')
        with CH.shot(name, jobs=(1 if f < POP[0] + 1 else 2) if f < POP[1] else 0, strict=False):
            surf = booth(f)
        surf.write_to_png(p); files.append(p)
        print(name, 'thumb arm %.0f deg, reach arm %s' % (ANGLES.get(f, float('nan')), ('%.0f deg' % ANGLES[(f, 'reach')]) if (f, 'reach') in ANGLES else '-'), 'boxes', [(round(b[1]), round(b[2]), round(b[3]), round(b[4])) for b in BOXES])
    # 270 px sheet (feed size) of the four keys, side by side
    tw, th = 270, 480; sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * 4 + 50, th + 60); c = cairo.Context(sheet)
    c.set_source_rgb(1, 1, 1); c.paint()
    for i, p in enumerate(files):
        img = cairo.ImageSurface.create_from_png(p)
        c.save(); c.translate(10 + i * (tw + 10), 10); c.scale(tw / W, th / H); c.set_source_surface(img); c.paint(); c.restore()
        c.select_font_face('DejaVu Sans'); c.set_font_size(18); c.set_source_rgb(0, 0, 0)
        c.move_to(14 + i * (tw + 10), th + 40); c.show_text(keys[i][1])
    sheet.write_to_png(os.path.join(out, 'sheet_270.png'))
    a, b = booth(0), booth(0)
    import numpy as np
    d = np.abs(np.frombuffer(a.get_data(), np.uint8).astype(int) - np.frombuffer(b.get_data(), np.uint8).astype(int)).max()
    print('frame 0 drawn twice, max diff %d/255' % d)
