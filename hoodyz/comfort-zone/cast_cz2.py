"""cast_cz2 (29 Nov, Comfort Zone animatic v2): cast_cz plus the arm target 'free', read from FREE[q] = (target, bend, shape, ts),
so the animatic can ease a hand between two poses. cast_cz.py untouched.

cast_cz (Comfort Zone, 29 Nov): every-failure/cast_v7 + the arm target 'pointfwd' (pointing level at the sign: elbow about 105 deg,
the hand a full arm away from the head). Nothing else changed."""
"""cast_v7 (28 Nov, Tomas 5a): cast_v6 with Hoody's arms 18 % thicker (cold viewers: thin arms read as sticks when he waves or throws),
and two bent arm targets: 'diag2' (the hero fist, elbow bent) and 'toss' (the follow-through of an underhand throw). cast_v6 untouched."""
"""cast_v6 (28 Nov, polish 1a): cast_v5 + one arm target, 'chest' (a stone held at the chest in both hands, for the underhand throws). Nothing else changed.

"""
"""Every Failure - cast v5 (28 Nov, after silhouette test 1: 3 of 8 read): three variants for each failed job, for silhouette test 2.
New hand shapes: point (index out), fan (palm to us, fingers spread). Hoody hero: punch / point up / diagonal fist; balance: fan hands
high-low / out / up with a lean. Eva shoot: phone out in two hands / one arm out / one arm out with a lean; Eva bored: phone low with the
screen lit / phone hanging and a yawn / landscape in two hands. The held stone is raised clear of his head. cast_v4.py is untouched.

cast_v4 notes: Every Failure - cast v4 (28 Nov, after the hand sheet audit): the hand is ONE contour from the cuff (no line across the wrist) in the
canon's jobs - mitt (quiet, a thumb bump on the body side), fist (a compact block, the thumb across its front), palm (open, thumb out),
under (the heel of the palm under a held stone, fingertips curled over its front face). Sleeves taper to the cuffs. Hoody: asymmetric
rest, a thumb hooked outside the pocket, the elbow under the stone, balance arms at two heights. Eva: film = one hand; shoot = the second
hand under the phone; scroll = the screen towards her, the thumb across it; selfie = a straighter arm, the phone above her eye line.
Writes hands_sheet_v2.png. cast_v3.py is untouched.

cast_v3 notes: Every Failure - cast v3 (28 Nov): cast_v2 with the canon hands and arms (uptimez docs/rules-hands-and-phones.md):
one hand for the cast (hands_ps shapes: quiet, fist, grab, palm), arms of two FIXED bones (ik2), elbows kept between ~20 and 140 degrees,
Hoody's resting arm clear of the torso with a lighter inner edge, Eva holds a phone (palm behind, thumb on the near edge, fingertips
round the far edge) instead of the drink. Writes hands_sheet_v1.png. cast_v2.py is untouched.

cast_v2 notes: Every Failure - cast redesign proposals (28 Nov; Tomas: Eva's dress figure + Hoody full redesign, after the story was approved).
New drawing functions ONLY in this file: the series rigs (perfect-date/*) are untouched, so every shipped episode rebuilds byte for byte.
Hoody v1 'light' / v2 'full' (audit: head -10 %, torso -12 %, thighs +20 %, calves +12 %, shoes +20 %, sleeves -10 %, a neck,
hood, kangaroo pocket, cuffs, a jeans hip block joining top and legs). Eva v1 (no neck) / v2 (neck): a dress cut to shoulders,
waist and hips, the sash on the waist, 2-3 folds, legs with thigh, knee, calf and ankle, weight on one leg, shoes with a toe and sole.
Writes cast_v2_sheet.png (current | v1 | v2, colour and black silhouettes at phone size)."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F
from frame0 import R, K, E, INK, WHITE, NAVY, hx, ell, fs, rr, txt

JEANS = R.JEANS; SHOE = hx('1f2230'); SOLE = hx('8a8f9c')
EVA = sys.modules[E.eva.__module__]; SKIN_E, COAT, SCARF = EVA.SKIN_E, EVA.COAT, EVA.SCARF
SKIN_H = K.SKIN
import importlib.util
_sp = importlib.util.spec_from_file_location('hands_ps_canon', '/home/claude/uptimez/src/hands_ps.py' if os.path.exists('/home/claude/uptimez/src/hands_ps.py') else os.path.join(HERE, 'hands_ps.py'))
HP = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(HP)                 # the canon hand; it only needs kit.INK (ours)
class _K:                                                                              # the canon's drawing context: just .c
    def __init__(s_, c): s_.c = c
def hand(c, shape, x, y, w, skin, d, arm):
    """One canon hand at the wrist (x, y), the forearm arriving along d; w = its width in px; arm -1 screen-left, 1 screen-right."""
    k = w / 17.0; c.save(); c.translate(x, y); c.scale(k, k); c.set_line_cap(cairo.LINE_CAP_ROUND)
    HP.draw(_K(c), shape, 0, 0, 17.0, skin, d, arm); c.restore()

def mitt(c, shape, wr, d, w, skin, ts=1, lw=6):
    """One hand, one contour, growing out of the cuff at the wrist wr along d. ts: the thumb's side (+1 / -1 across d). Draw the cuff AFTER it."""
    c.save(); c.translate(*wr); c.rotate(math.atan2(d[1], d[0])); c.translate(.22 * w, 0); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def stroke_fill(): c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    def cap(a, b, t):
        for st, col in ((t + lw * 2, INK), (t, skin)): c.move_to(*a); c.line_to(*b); c.set_source_rgb(*col); c.set_line_width(st); c.stroke()
    if shape == 'mitt':                                                             # at rest: a mitten, the thumb a small bump on the body side
        cap((.30 * w, ts * .34 * w), (.52 * w, ts * .50 * w), .26 * w)
        rr(c, -.25 * w, -.40 * w, 1.20 * w, .80 * w, .38 * w); stroke_fill()
        c.move_to(.62 * w, -ts * .10 * w); c.line_to(.86 * w, -ts * .10 * w); c.set_source_rgb(*INK); c.set_line_width(lw * .6); c.stroke()
    elif shape == 'fist':                                                           # a compact, squarer block; the thumb folded across its front
        rr(c, -.20 * w, -.48 * w, 1.08 * w, .96 * w, .22 * w); stroke_fill()
        for k in (-.16, .12): c.move_to(.62 * w, k * w - ts * .1 * w); c.line_to(.86 * w, k * w - ts * .1 * w); c.set_source_rgb(*INK); c.set_line_width(lw * .6); c.stroke()
        cap((.30 * w, ts * .40 * w), (.66 * w, ts * .12 * w), .28 * w)
    elif shape == 'point':                                                          # the fist with the index out along the forearm
        cap((.70 * w, -ts * .18 * w), (1.55 * w, -ts * .18 * w), .26 * w)
        rr(c, -.20 * w, -.48 * w, 1.08 * w, .96 * w, .22 * w); stroke_fill()
        cap((.30 * w, ts * .40 * w), (.66 * w, ts * .12 * w), .28 * w)
    elif shape == 'fan':                                                            # the palm to us, the fingers spread: reads as an open hand at any size
        F_ = [(a, .98 * w) for a in (-.62, -.21, .21, .62)] + [(ts * 1.35, .70 * w)]
        pc = (.42 * w, 0)
        for pass_ in (0, 1):
            for a, L in F_:
                c.move_to(*pc); c.line_to(pc[0] + L * math.cos(a), pc[1] + L * math.sin(a))
                c.set_source_rgb(*(INK if pass_ == 0 else skin)); c.set_line_width(.24 * w + (lw * 2 if pass_ == 0 else 0)); c.stroke()
            ell(c, pc[0], pc[1], .44 * w + (lw if pass_ == 0 else 0), .44 * w + (lw if pass_ == 0 else 0)); c.set_source_rgb(*(INK if pass_ == 0 else skin)); c.fill()
    elif shape == 'palm':                                                           # open: the fingers together, the thumb out
        cap((.26 * w, ts * .30 * w), (.50 * w, ts * .78 * w), .26 * w)
        rr(c, -.25 * w, -.42 * w, 1.42 * w, .84 * w, .36 * w); stroke_fill()
        for k in (-.14, .10): c.move_to(.72 * w, k * w); c.line_to(1.08 * w, k * w); c.set_source_rgb(*INK); c.set_line_width(lw * .6); c.stroke()
    c.restore()

def under_grip(c, wr, d, w, skin, part, lw=6):
    """Holding a stone from below, in two passes: 'heel' before the stone (the palm's base under its lower edge), 'tips' after it
    (four fingertips curled over its front face)."""
    c.save(); c.translate(*wr); c.rotate(math.atan2(d[1], d[0])); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if part == 'heel':
        rr(c, -.25 * w, -.62 * w, .95 * w, 1.24 * w, .34 * w); c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    else:
        for k in (-.45, -.15, .15, .45):
            for st, col in ((.24 * w + lw * 2, INK), (.24 * w, skin)): c.move_to(.62 * w, k * w); c.line_to(.98 * w, k * w); c.set_source_rgb(*col); c.set_line_width(st); c.stroke()
    c.restore()

def arm2(c, sh, tgt, up, fo, bend, ws, col, lw=7, edge=None):
    """Two fixed bones from the shoulder to the target (out of reach: straight, short of it). Returns (wrist, unit forearm direction)."""
    el, wr = F.ik2(sh, tgt, up, fo, bend)
    taper(c, [sh, el, wr], ws, col, lw=lw, cap0=False)
    if edge:                                                                           # a lighter line down the arm's inner side: it reads against the hoodie
        for a, b in ((sh, el), (el, wr)):
            dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; ox, oy = -dy / n * ws[1] * .28 * -bend, dx / n * ws[1] * .28 * -bend
            c.move_to(a[0] + ox, a[1] + oy); c.line_to(b[0] + ox, b[1] + oy); c.set_source_rgb(*edge); c.set_line_width(4); c.stroke()
    n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1
    return wr, ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)

def phone(c, x, y, s, rot=0.0, flash=0.0):
    """Her phone, back to us: a dark slab with a lens. Centre (x, y)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    rr(c, -26 * s, -50 * s, 52 * s, 100 * s, 12 * s); fs(c, hx('2a2f3d'), max(3, 6 * s))
    ell(c, -8 * s, -30 * s, 9 * s, 9 * s); fs(c, hx('8a8f9c'), 3)
    if flash > 0: ell(c, -8 * s, -30 * s, 60 * s * flash, 60 * s * flash); c.set_source_rgba(1, 1, 1, .8 * flash); c.fill()
    c.restore()

def taper(c, pts, ws, col, lw=7, cap0=True):
    """A limb whose width changes along it: pts and ws (full widths) per joint; rounded joints, one ink outline."""
    L, Rr = [], []
    for i, p in enumerate(pts):
        a = pts[min(i + 1, len(pts) - 1)]; b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
        L.append((p[0] + nx * ws[i] / 2, p[1] + ny * ws[i] / 2)); Rr.append((p[0] - nx * ws[i] / 2, p[1] - ny * ws[i] / 2))
    def shape():
        c.move_to(*L[0]); [c.line_to(*q) for q in L[1:]]; [c.line_to(*q) for q in reversed(Rr)]; c.close_path()
        for p, w in (((pts[0], ws[0]),) if cap0 else ()) + ((pts[-1], ws[-1]),): c.new_sub_path(); c.arc(p[0], p[1], w / 2, 0, 2 * math.pi)
    shape(); c.set_source_rgb(*INK); c.set_line_width(lw * 2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    shape(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.set_source_rgb(*col); c.fill()
    for i in range(1, len(pts) - 1): ell(c, *pts[i], ws[i] / 2, ws[i] / 2); c.set_source_rgb(*col); c.fill()   # smooth knee/elbow

def shoe(c, x, y, s, q, k=1.2, toe=0.0):
    """A shoe with a toe direction and a light sole: q = which way the toe points."""
    c.save(); c.translate(x, y); c.rotate(toe); c.scale(q * s * k, s * k)
    c.move_to(-26, 6); c.curve_to(-28, -14, -6, -18, 8, -12); c.curve_to(26, -8, 40, -2, 40, 8); c.line_to(-26, 8); c.close_path(); fs(c, SHOE, 5)
    c.rectangle(-26, 6, 66, 6); c.set_source_rgb(*SOLE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

FREE = {}
def hoody2(c, x, gy, s, expr='calm', variant='full', gaze=0, arms=('rest', 'rest'), rock=None, crouch=0.0, step=None, head=None, step_l=None):
    """Hoody, standing. variant 'light' (shoes, pocket, cuffs) or 'full' (the audit's proportions too)."""
    full = variant == 'full'
    head_k = .9 if full else 1.0; tw = .88 if full else 1.0
    waist = gy - 300 * s + crouch * s; hy = waist - (326 + (6 if full else 0)) * s          # crouch: the hips drop, the knees bend out (fixed bones)
    neck = hy + (150 + (14 if full else 0)) * s
    # legs: thigh, knee, calf, ankle - wider at the top, a real knee; weight on his left leg (screen-left), right knee eased
    for q, kx, fx, ease in ((-1, -46, -50, 0), (1, 52, 56, 10)):
        hip = (x + q * 38 * s * tw, waist - 6 * s); knee = (x + kx * s, waist + 140 * s - ease * s); ank = (x + fx * s, gy - 22 * s)
        if crouch: knee, ank = F.ik2(hip, (x + (fx + q * crouch * .5) * s, gy - 22 * s), 146 * s, 140 * s, -q)
        if step and q > 0: knee, ank = F.ik2(hip, step, 146 * s, 140 * s, -1)          # this foot steps to a point (fixed bones)
        if step_l and q < 0: knee, ank = F.ik2(hip, step_l, 146 * s, 140 * s, -1)      # (opt-in, V9 walk) the left foot too, the knee forward like the right's
        if full: taper(c, [hip, knee, ank], [52 * s, 40 * s, 30 * s], JEANS)
        else: taper(c, [hip, knee, ank], [44 * s, 40 * s, 38 * s], JEANS)
        shoe(c, ank[0] + q * 2 * s, (ank[1] + 12 * s) if ((step and q > 0) or (step_l and q < 0)) else gy - 10 * s, s, q, k=1.2 if full else 1.1)
    # the jeans hip block: joins hoodie and legs (no more legs straight out of the jumper)
    rr(c, x - 70 * s * tw, waist - 40 * s, 140 * s * tw, 62 * s, 22 * s); fs(c, JEANS, max(3, 7 * s))
    if full:                                                                     # hood: a soft collar of fabric behind the neck
        ell(c, x, neck - 2 * s, 100 * s * tw, 40 * s); fs(c, hx('101a33'), max(3, 6 * s))
        rr(c, x - 24 * s, neck - 62 * s, 48 * s, 64 * s, 14 * s); fs(c, SKIN_H, max(3, 5 * s))          # the neck
    # torso: the hoodie, narrower, tapering a little to the ribbed hem
    c.save(); c.translate(x, neck)
    W_ = 92 * tw * 1.1 * s; top = -26 * s; bot = (waist + 4 * s) - neck
    c.move_to(-W_, top + 40 * s); c.curve_to(-W_, top, -W_ * .5, top - 6 * s, 0, top - 6 * s); c.curve_to(W_ * .5, top - 6 * s, W_, top, W_, top + 40 * s)
    c.line_to(W_ * .94, bot - 10 * s); c.curve_to(W_ * .94, bot + 4 * s, W_ * .8, bot + 6 * s, W_ * .7, bot + 6 * s); c.line_to(-W_ * .7, bot + 6 * s)
    c.curve_to(-W_ * .8, bot + 6 * s, -W_ * .94, bot + 4 * s, -W_ * .94, bot - 10 * s); c.close_path(); fs(c, NAVY, max(3, 7 * s))
    c.rectangle(-W_ * .9, bot - 18 * s, W_ * 1.8, 20 * s); c.set_source_rgb(*hx('15203a')); c.fill()                        # ribbed hem
    c.move_to(-46 * s, bot - 22 * s); c.line_to(-34 * s, bot - 82 * s); c.line_to(34 * s, bot - 82 * s); c.line_to(46 * s, bot - 22 * s)   # kangaroo pocket
    c.set_source_rgb(*hx('0b1226')); c.set_line_width(5 * s); c.stroke()
    if not full: ell(c, 0, -16 * s, 74 * s, 34 * s); fs(c, hx('0b1020'), max(3, 6 * s))
    for q in (-1, 1): c.move_to(q * 16 * s, 0); c.line_to(q * 18 * s, 56 * s); c.set_source_rgb(.95, .95, .98); c.set_line_width(7 * s); c.stroke()
    c.restore()
    # arms: two fixed bones, sleeves tapering to the cuff; one-contour hands; the cuff is drawn over the hand's root
    UP, FO = 112 * s, 104 * s; HW = 60 * s
    rock_c = rock or (x + 150 * s, hy - 196 * s)                                           # where a held stone sits (pose 'stone'), out to the side, above the shoulder
    TG = {'rest': lambda q, sh: ((x + q * 116 * s, waist + 56 * s), -q, 'mitt', q),
          'ease': lambda q, sh: ((x + q * 98 * s, waist + 40 * s), -q, 'mitt', q),          # the other resting arm: closer, the elbow eased
          'pocket': lambda q, sh: ((x + q * 34 * s, waist - 46 * s), -q, None, q),
          'fist': lambda q, sh: ((sh[0] + q * 120 * s, sh[1] - 150 * s), q, 'fist', -q),
          'stone': lambda q, sh: ((rock_c[0] - q * 6 * s, rock_c[1] + 66 * s), q, 'under', q),
          'hi': lambda q, sh: ((sh[0] + q * 170 * s, sh[1] - 96 * s), -q, 'palm', -1),      # balance: this arm high and long
          'lo': lambda q, sh: ((sh[0] + q * 120 * s, sh[1] + 70 * s), q, 'palm', 1),        # ... this one low and bent
          'hip': lambda q, sh: ((x + q * 100 * s, waist - 16 * s), -q, 'mitt', -q),
          'braceLo': lambda q, sh: ((rock_c[0] + q * 128 * s, rock_c[1] + 108 * s), -q, 'under', q),   # the low corner: the elbow folds more
          'chest': lambda q, sh: ((rock_c[0] + q * 40 * s, rock_c[1] + 34 * s), -q, 'under', q),     # v6: a stone held at the chest, two hands, elbows bent
          'sackF': lambda q, sh: ((rock_c[0] - 74 * s, rock_c[1] + 56 * s), -1, 'under', 1),     # v6 test: stone on his shoulder - the far hand across his chest
          'sackU': lambda q, sh: ((rock_c[0] + 40 * s, rock_c[1] + 112 * s), -1, 'under', 1),    # ... the near hand under it
          'diag2': lambda q, sh: ((sh[0] + q * 112 * s, sh[1] - 150 * s), q, 'fist', -q),       # v7: the hero fist, the elbow bent (not a pole)
          'toss': lambda q, sh: ((sh[0] + q * 130 * s, sh[1] - 30 * s), -q, 'palm', -1),       # v7: an underhand throw's follow-through, forward and up
          'pointfwd': lambda q, sh: ((sh[0] + q * 144 * s, sh[1] - 4 * s), q, 'point', -q),     # level (rule: point level, not down), elbow ~104 deg
          'brace': lambda q, sh: ((rock_c[0] + q * 150 * s, rock_c[1] + 64 * s), -q, 'under', q),   # both palms under a big stone
          'punch': lambda q, sh: ((sh[0] + q * 34 * s, sh[1] - 214 * s), q, 'fist', -q),         # hero a: the fist straight up, high over his head
          'pointup': lambda q, sh: ((sh[0] + q * 70 * s, sh[1] - 196 * s), q, 'point', -q),     # hero b: index to the sky
          'diag': lambda q, sh: ((sh[0] + q * 160 * s, sh[1] - 140 * s), q, 'fist', -q),        # hero c: the arm long, out and up
          'fanhi': lambda q, sh: ((sh[0] + q * 170 * s, sh[1] - 96 * s), -q, 'fan', -1),
          'fanlo': lambda q, sh: ((sh[0] + q * 130 * s, sh[1] + 60 * s), q, 'fan', 1),
          'fanout': lambda q, sh: ((sh[0] + q * 168 * s, sh[1] - 12 * s), -q, 'fan', -1),
          'fanup': lambda q, sh: ((sh[0] + q * 140 * s, sh[1] - 160 * s), q, 'fan', -1),
          'free': lambda q, sh: FREE[q]}                                 # v2: a target placed by the animatic (in-betweens)
    if ARM_MIX:                                                              # opt-in (V9 motion): 'mix' = an in-between of two named arm poses; empty = as before
        def _mix(q, sh, T=dict(TG)):
            A, B, u = ARM_MIX[q]; (ta, ba, sa, xa), (tb, bb, sb, xb) = T[A](q, sh), T[B](q, sh)
            return ((ta[0] + (tb[0] - ta[0]) * u, ta[1] + (tb[1] - ta[1]) * u), bb if u > .5 else ba, sb if u > .5 else sa, xb if u > .5 else xa)
        TG['mix'] = _mix
    hands_out = []
    for q, a in zip((-1, 1), arms):
        sh = (x + q * (W_ - 14 * s), neck + 18 * s)
        tgt, bend, shape, ts = TG[a](q, sh)
        ws = [52 * s, 45 * s, 35 * s]
        el, wr = F.ik2(sh, tgt, UP, FO, bend); n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
        if shape == 'under': under_grip(c, wr, d, HW, SKIN_H, 'heel')
        elif shape: mitt(c, shape, wr, d, HW, SKIN_H, ts)
        arm2(c, sh, tgt, UP, FO, bend, ws, NAVY, edge=hx('33457a'))
        cf = (wr[0] - d[0] * 18 * s, wr[1] - d[1] * 18 * s); taper(c, [cf, (wr[0] - d[0] * 6 * s, wr[1] - d[1] * 6 * s)], [ws[2] + 8 * s, ws[2] + 6 * s], hx('15203a'))    # the cuff, over the hand's root
        hands_out.append((wr, d))
        if a == 'pocket':                                                            # the pocket's edge over the wrist; the thumb hooked outside it
            by = waist - 18 * s - neck
            c.save(); c.translate(x, neck)
            c.move_to(-50 * s, by); c.line_to(-36 * s, by - 66 * s); c.line_to(36 * s, by - 66 * s); c.line_to(50 * s, by); c.close_path()
            c.set_source_rgb(*NAVY); c.fill_preserve(); c.set_source_rgb(*hx('0b1226')); c.set_line_width(5 * s); c.stroke()
            c.move_to(q * 49 * s, by - 4 * s); c.line_to(q * 37 * s, by - 62 * s); c.set_source_rgb(*INK); c.set_line_width(8 * s); c.stroke()
            for st, col in ((24 * s, INK), (13 * s, SKIN_H)):
                c.move_to(q * 50 * s, by - 44 * s); c.line_to(q * 34 * s, by - 26 * s); c.set_source_rgb(*col); c.set_line_width(st); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            c.restore()
    K.hoodyz_head(c, x, hy, s * head_k, era='young', expr=expr, gaze=gaze, **(head or {}))      # head (opt-in, V9): op (mouth open), blink, f; None = as before
    return hands_out, rock_c

ARM_MIX = {}                                                             # opt-in (V9 motion): q -> (pose A, pose B, u) for arms='mix'
EVA_PH = {}                                                              # opt-in (V9): extra phone poses, name -> fn(x, hy, sh_y, waist_y, s) -> ((px, py), rot[, free]); free = (target, bend, shape, thumb side) for the other arm, else it holds the phone too like 'out2'. Empty = every film as before
PHONE_REST = set()                                                                   # opt-in (MMR v5): eva2 poses whose phone hand rests empty; empty = as before
ELBOW_OUT = [False]                                                                  # opt-in (My AI Made Me Rich v5, 13 Dec, Tomas pick A): Eva's elbows always away from her body; off = as before


def elbow_out(sh, tg, up, fo, q):
    """Of the two elbow solutions, the one on the outer side of the shoulder->target line (q: +1 the screen-right arm).
    When both are outside (or neither), the lower one."""
    vx, vy = tg[0] - sh[0], tg[1] - sh[1]; n = math.hypot(vx, vy) or 1; nx, ny = -vy / n, vx / n
    if nx * q < 0: nx, ny = -nx, -ny
    def out(b):
        el = F.ik2(sh, tg, up, fo, b)[0]; return (el[0] - sh[0]) * nx + (el[1] - sh[1]) * ny, el[1]
    a, b_ = out(-1), out(1)
    if (a[0] > 2) != (b_[0] > 2): return -1 if a[0] > b_[0] else 1
    return -1 if a[1] >= b_[1] else 1


def eva2(c, x, gy, s, expr='evacalm', neck=True, pose='film', cup=True, gaze=0, head_tilt=0, flash=0.0, head=None):
    """Eva in the summer dress: shoulders, waist, hips; weight on her right leg (screen-left), the other knee eased forward."""
    hy = gy - 690 * s
    hipy = gy - 300 * s; waist_y = hy + 300 * s; sh_y = hy + 112 * s           # shoulders up under the chin: no floating head
    tilt = 10 * s                                                                  # hip tilt: the standing side is higher
    # legs: thigh, knee, calf, ankle
    for q, kx, cx_, fx, dy in ((-1, -14, -12, -8, 0), (1, 44, 52, 66, 18)):        # left: the standing leg under her; right: knee eased, foot out
        hip = (x + q * 34 * s, hipy - (tilt if q < 0 else -tilt) * .5); knee = (x + kx * s, gy - 160 * s + dy * s)
        calf = (x + cx_ * s, gy - 100 * s + dy * .4 * s); ank = (x + fx * s, gy - 26 * s)
        taper(c, [hip, knee, calf, ank], [44 * s, 24 * s, 27 * s, 14 * s], SKIN_E, lw=5)
        c.save(); c.translate(ank[0], gy - 12 * s); c.scale(q * s, s)                                          # a flat with a pointed toe
        c.move_to(-16, 2); c.curve_to(-16, -14, 2, -16, 14, -10); c.curve_to(26, -6, 34, 0, 34, 6); c.line_to(-16, 6); c.close_path(); fs(c, SHOE, 5)
        c.rectangle(-16, 4, 50, 5); c.set_source_rgb(*SOLE); c.fill(); c.restore()
    if neck:                                                                       # tucked under the chin and the neckline: two side lines, no top or bottom edge
        c.move_to(x - 24 * s, hy + 70 * s); c.line_to(x + 24 * s, hy + 70 * s); c.line_to(x + 30 * s, sh_y + 14 * s); c.line_to(x - 30 * s, sh_y + 14 * s); c.close_path()
        c.set_source_rgb(*SKIN_E); c.fill()
        for q in (-1, 1): c.move_to(x + q * 24 * s, hy + 90 * s); c.line_to(x + q * 28 * s, sh_y + 4 * s); c.set_source_rgb(*INK); c.set_line_width(5 * s); c.stroke()
    # the dress: shoulders -> bodice -> waist (sash) -> A-line skirt over the hips, hem a little uneven
    sw, ww, hw, hem_w = 92 * s, 60 * s, 86 * s, 150 * s; hem_y = gy - 196 * s
    c.move_to(x - sw * .62, sh_y - 6 * s)
    c.curve_to(x - sw, sh_y, x - sw, sh_y + 50 * s, x - sw * .86, sh_y + 90 * s)                                # shoulder into the armhole
    c.curve_to(x - ww * 1.05, waist_y - 70 * s, x - ww, waist_y - 20 * s, x - ww, waist_y)                    # bodice into the waist
    c.curve_to(x - hw, waist_y + 50 * s, x - hem_w * .9, hem_y - 60 * s, x - hem_w, hem_y)                     # over the hip, flaring
    c.curve_to(x - hem_w * .5, hem_y + 14 * s, x + hem_w * .5, hem_y + 6 * s, x + hem_w, hem_y - 8 * s)       # the hem
    c.curve_to(x + hem_w * .9, hem_y - 60 * s, x + hw, waist_y + 50 * s, x + ww, waist_y)
    c.curve_to(x + ww, waist_y - 20 * s, x + ww * 1.05, waist_y - 70 * s, x + sw * .86, sh_y + 90 * s)
    c.curve_to(x + sw, sh_y + 50 * s, x + sw, sh_y, x + sw * .62, sh_y - 6 * s)
    c.curve_to(x + 30 * s, sh_y + 30 * s, x - 30 * s, sh_y + 30 * s, x - sw * .62, sh_y - 6 * s); c.close_path(); fs(c, COAT, max(3, 7 * s))
    for fx_, fl in ((-60, 70), (10, 90), (70, 60)):                                                             # folds
        c.move_to(x + fx_ * .5 * s, waist_y + 40 * s); c.curve_to(x + fx_ * .8 * s, waist_y + 90 * s, x + fx_ * s, hem_y - fl * s * .6, x + fx_ * 1.1 * s, hem_y - 4 * s)
        c.set_source_rgba(*hx('c99a12'), .9); c.set_line_width(5 * s); c.stroke()
    rr(c, x - ww - 4 * s, waist_y - 16 * s, 2 * ww + 8 * s, 30 * s, 12 * s); fs(c, SCARF, max(3, 5 * s))      # the sash, ON the waist
    c.move_to(x - 30 * s, sh_y + 4 * s); c.curve_to(x - 14 * s, sh_y + 30 * s, x + 14 * s, sh_y + 30 * s, x + 30 * s, sh_y + 4 * s); c.set_source_rgb(*INK); c.set_line_width(5 * s); c.stroke()
    # arms: two fixed bones; the phone in her screen-left hand (his side). Each job has its own grip.
    UP, FO = 112 * s, 104 * s; hy_ = hy; AW = [30 * s, 26 * s, 21 * s]; HW = 46 * s
    PH = EVA_PH[pose](x, hy_, sh_y, waist_y, s) if pose in EVA_PH else {'film': ((x - 150 * s, hy_ + 96 * s), -.12), 'scroll': ((x - 112 * s, waist_y - 78 * s), .22), 'selfie': ((x - 196 * s, hy_ - 44 * s), .25),
          'shoot': ((x - 128 * s, hy_ + 100 * s), -.08),
          'out2': ((x - 182 * s, sh_y + 46 * s), math.pi / 2), 'out1': ((x - 232 * s, sh_y + 4 * s), math.pi / 2),
          'low': ((x - 124 * s, waist_y + 64 * s), .3), 'yawn': ((x - 120 * s, waist_y + 96 * s), .12),
          'both': ((x - 150 * s, sh_y + 116 * s), math.pi / 2), 'both2': ((x - 150 * s, waist_y - 110 * s), .06)}[pose]
    FREE_ARM = PH[2] if len(PH) > 2 else None; PH = PH[:2]
    LIT = pose in ('scroll', 'low', 'both', 'both2')
    (px, py), prot = PH
    ca, sa = math.cos(prot), math.sin(prot)
    def P(u, v): return (px + (u * ca - v * sa) * s, py + (u * sa + v * ca) * s)
    def cap(a_, b_, t):
        for st, col in ((t + 8 * s, INK), (t, SKIN_E)): c.move_to(*a_); c.line_to(*b_); c.set_source_rgb(*col); c.set_line_width(st); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    # the free arm first (it is behind the phone hand in 'shoot')
    shr = (x + sw * .8, sh_y + 30 * s)
    if FREE_ARM: tg, bd, shp, ts = FREE_ARM
    elif pose in ('film', 'out1'): tg, bd, shp, ts = (x + ww + 10 * s, waist_y + 8 * s), -1, 'fist', -1
    elif pose in ('out2', 'both') or pose in EVA_PH: tg, bd, shp, ts = P(4, -46), 1, 'mitt', 1              # the second hand on the phone's other end
    elif pose == 'yawn': tg, bd, shp, ts = (x + 24 * s, hy + 64 * s), 1, 'mitt', 1         # a hand to the mouth
    elif pose == 'shoot': tg, bd, shp, ts = P(8, 66), 1, None, 1                       # the second hand comes under the phone
    else: tg, bd, shp, ts = (shr[0] + 30 * s, shr[1] + 206 * s), -1, 'mitt', -1
    if ELBOW_OUT[0]: bd = elbow_out(shr, tg, UP, FO, 1)
    el, wr = F.ik2(shr, tg, UP, FO, bd); n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
    if shp: mitt(c, shp, wr, d, HW, SKIN_E, ts, lw=5)
    arm2(c, shr, tg, UP, FO, bd, AW, SKIN_E, lw=5)
    # the phone arm
    shl = (x - sw * .8, sh_y + 30 * s)
    pb = 1 if pose in ('scroll', 'low', 'yawn', 'both2') else -1
    if ELBOW_OUT[0]: pb = elbow_out(shl, P(6, 40), UP, FO, -1)
    if pose in PHONE_REST:                                                       # opt-in (MMR v5, 13 Dec, Tomas 1A): no phone, the hand rests (no grip round nothing)
        el_, wr_ = F.ik2(shl, P(6, 40), UP, FO, pb); n_ = math.hypot(wr_[0] - el_[0], wr_[1] - el_[1]) or 1
        d_ = ((wr_[0] - el_[0]) / n_, (wr_[1] - el_[1]) / n_)
        taper(c, [shl, el_, (wr_[0] + d_[0] * .35 * HW, wr_[1] + d_[1] * .35 * HW)], AW, SKIN_E, lw=5, cap0=False)   # the forearm's round end inside the hand
        mitt(c, 'mitt', wr_, d_, HW, SKIN_E, -1, lw=5)                                   # the hand over it: no ring at the wrist
    else:
        arm2(c, shl, P(6, 40), UP, FO, pb, AW, SKIN_E, lw=5)
        if LIT:                                                            # the screen is towards her: we see its lit face, her thumb swiping across it
            c.save(); c.translate(px, py); c.rotate(prot); rr(c, -26 * s, -50 * s, 52 * s, 100 * s, 12 * s); fs(c, hx('2a2f3d'), max(3, 6 * s))
            rr(c, -20 * s, -42 * s, 40 * s, 80 * s, 6 * s); c.set_source_rgb(*hx('e9f3ff')); c.fill(); c.restore()
            if pose != 'both': cap(P(30, 44), P(-2, 14), 12 * s)                         # the thumb, across the screen
            for v in (20, 36): cap(P(-34, v), P(-24, v + 2), 9 * s)                         # two fingertips on the far edge
        else:
            ell(c, *P(4, 22), 24 * s, 28 * s); fs(c, SKIN_E, max(3, 5 * s))                 # the palm, behind the phone
            phone(c, px, py, s, prot, flash)
            for v in (10, 26, 42): cap(P(-34, v), P(-18, v + 2), 9 * s)                     # fingertips round the far edge
            cap(P(34, 34), P(14, 16), 11 * s)                                               # the thumb over the near edge
            if pose == 'shoot':                                                             # the second hand: palm under the phone, its thumb up to the shutter
                c.save(); c.translate(*P(6, 62)); c.rotate(prot); rr(c, -34 * s, -8 * s, 66 * s, 34 * s, 15 * s); c.set_source_rgb(*SKIN_E); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
                cap(P(26, 56), P(20, 30), 11 * s)
    EVA.eva_head(c, x, hy, .74 * s, expr, gaze, head_tilt, **(head or {}))                      # head (opt-in, V9): blink, op; None = as before

def hold_stone(c, x, gy, s, word='LATE'):
    """Hoody holding a stone up on one palm: heel under it (drawn by hoody2), the stone, then the fingertips over its front."""
    hands, rc = hoody2(c, x, gy, s, 'smug', 'light', arms=('hip', 'stone'), gaze=16)
    F.rock(c, rc[0], rc[1], .5, word, rot=.06)
    under_grip(c, hands[1][0], hands[1][1], 60 * s, SKIN_H, 'tips')

def lean(c, x, gy, a, fn):
    c.save(); c.translate(x, gy); c.rotate(a); c.translate(-x, -gy); fn(); c.restore()

VARIANTS = [                                     # (job, variant, draw(c, x, gy, s))
    ('hero', 'a', lambda c, x, gy, s: hoody2(c, x, gy, s, 'happy', 'light', arms=('pocket', 'punch'))),
    ('hero', 'b', lambda c, x, gy, s: hoody2(c, x, gy, s, 'happy', 'light', arms=('pocket', 'pointup'))),
    ('hero', 'c', lambda c, x, gy, s: hoody2(c, x - 30, gy, s, 'happy', 'light', arms=('pocket', 'diag'))),
    ('balance', 'a', lambda c, x, gy, s: hoody2(c, x + 20, gy, s, 'shock', 'light', arms=('fanhi', 'fanlo'))),
    ('balance', 'b', lambda c, x, gy, s: hoody2(c, x, gy, s, 'shock', 'light', arms=('fanout', 'fanout'))),
    ('balance', 'c', lambda c, x, gy, s: lean(c, x - 40, gy, .14, lambda: hoody2(c, x - 40, gy, s, 'shock', 'light', arms=('fanup', 'fanup')))),
    ('shoot', 'a', lambda c, x, gy, s: eva2(c, x + 60, gy, s, 'amused', pose='out2', gaze=-20)),
    ('shoot', 'b', lambda c, x, gy, s: eva2(c, x + 90, gy, s, 'amused', pose='out1', gaze=-20)),
    ('shoot', 'c', lambda c, x, gy, s: lean(c, x + 90, gy, -.12, lambda: eva2(c, x + 90, gy, s, 'amused', pose='out1', gaze=-20))),
    ('bored', 'a', lambda c, x, gy, s: eva2(c, x + 40, gy, s, 'dismissive', pose='low', head_tilt=-.22)),
    ('bored', 'b', lambda c, x, gy, s: eva2(c, x + 30, gy, s, 'dismissive', pose='yawn', head_tilt=.06)),
    ('bored', 'c', lambda c, x, gy, s: eva2(c, x + 60, gy, s, 'dismissive', pose='both', head_tilt=-.2))]

if __name__ == '__main__':
    Wc, Hc, s, gy = 560, 1100, .8, 1040
    k = 270 / Wc; th = int((Hc - 160) * k)
    for mode in ('sil', 'col'):
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, 270 * 6, (th + 36) * 2); c = cairo.Context(S); c.set_source_rgb(1, 1, 1) if mode == 'sil' else c.set_source_rgb(*hx('f6ead2')); c.paint()
        for i, (job, v, fn) in enumerate(VARIANTS):
            T = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wc, Hc); tc = cairo.Context(T); fn(tc, Wc / 2, gy, s)
            if mode == 'sil':
                M = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wc, Hc); mc = cairo.Context(M); mc.set_source_rgb(0, 0, 0); mc.mask_surface(T, 0, 0); T = M
            x, y = (i % 6) * 270, (i // 6) * (th + 36)
            c.save(); c.rectangle(x, y + 30, 270, th); c.clip(); c.translate(x, y + 30 - 160 * k); c.scale(k, k); c.set_source_surface(T, 0, 0); c.paint(); c.restore()
            txt(c, str(i + 1) if mode == 'sil' else f'{i + 1} {job} {v}', x + (24 if mode == 'sil' else 135), y + 18, 24, INK, lw=0)
        S.write_to_png(os.path.join(HERE, f'sil_test_v2_{mode}.png'))
    print('ok')
