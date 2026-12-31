"""Thank You, New Year 2027, with the new acting (31 Dec). film.py (the same film with the old faces) is imported and untouched.
Same story, sound, timing, bubbles and loop. New: Hoody's faces from the series library with takes, gaze, head tilt, blinks and lips;
the toaster redrawn from Tomas's Gemini design (toaster2.py): kitchen toaster in 2027, war machine in 2037; HARV and the robots act.
Usage: python3 film2.py stills OUTDIR"""
import sys, os, math, subprocess, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
import film as N, toaster2 as T2
sys.modules.pop('kit', None); import faces_lib as FL
F, R, Vv, K = N.F, N.R, N.Vv, FL.K
START, SHOTS, NF, SAFE, BOXES, HATS = N.START, N.SHOTS, N.NF, N.SAFE, N.BOXES, N.HATS
INK, WHITE, ell, rr, fs, hx = N.INK, N.WHITE, N.ell, N.rr, N.fs, N.hx
cl, oe = F.cl, F.oe
CUR = {'f': 0, 'shot': 'A', 'r': 0}

# ---- the voices drive the mouths: loudness per frame, 0..1, from the takes at the mix's own times
def _env(path, t0):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '24000', '-f', 's16le', '-'], capture_output=True, check=True).stdout, '<i2').astype(float)
    e = np.array([np.sqrt((x[i:i + 800] ** 2).mean()) for i in range(0, len(x), 800)]); e = np.clip(e / np.percentile(e, 92), 0, 1)
    return {int(round(t0 * 30)) + i: (float(v) if v > .18 else 0.) for i, v in enumerate(e)}
_v = lambda n: os.path.join(HERE, '..', *n.split('/'))
HOODY = {**_env(_v('v2/vo/g1.wav'), 7.45), **_env(_v('v2/vo/g2.wav'), 10.1), **_env(_v('v2/vo/g3.wav'), 13.6)}
HARV = {**_env(_v('v1/vo/v_r2.wav'), 2.08), **_env(_v('v1/vo/v_r3.wav'), 3.55), **_env(_v('v1/vo/v_r4.wav'), 8.25)}
RIGHT = _env(_v('v1/vo/v_r1.wav'), .05); TOAST = _env(_v('v2/vo/t1.wav'), 12.1)

# 31 Dec, Tomas: "lip sync": loudness alone only flaps. Now each line's sounds pick the shape (faces4.track, rules-lipsync 1-3); the loudness opens the jaw.
import faces4 as L4
_t = lambda n, path, t0: L4.track(n, _env(_v(path), t0))
SAY_H = {**_t('g1', 'v2/vo/g1.wav', 7.45), **_t('g2', 'v2/vo/g2.wav', 10.1), **_t('g3', 'v2/vo/g3.wav', 13.6)}
SAY_B = {**_t('r2', 'v1/vo/v_r2.wav', 2.08), **_t('r3', 'v1/vo/v_r3.wav', 3.55), **_t('r4', 'v1/vo/v_r4.wav', 8.25)}
SAY_R = _t('r1', 'v1/vo/v_r1.wav', .05); SAY_T = _t('t1', 'v2/vo/t1.wav', 12.1)

# ---- Hoody: (frame in the shot, face, gaze px, tilt). A new face pops 6 % for two frames; gaze and tilt ease over six.
K.ERA['young'] = dict(hair=K.HAIR_DARK, volume=1.0, beard=None, glasses=False, streak=False)
K.FACES['shout'] = ('open', ('angry', 'angry'), 'shout'); K.FACES['shutup'] = ('open', ('angry', 'angry'), 'teeth')
_mouth = K.mouth
def mouth(c, kind, op):
    if kind != 'shout': return _mouth(c, kind, op)
    h = 26 + 24 * op; rr(c, -34, 74 - h / 2, 68, h, min(18, h / 2)); fs(c, K.MOUTH, 6)
    rr(c, -24, 77 - h / 2, 48, 10, 4); c.set_source_rgb(1, 1, 1); c.fill()
    if op > .4: ell(c, 0, 70 + h / 2 - 6, 15, 6); c.set_source_rgb(*K.ROSE); c.fill()
K.mouth = mouth
ACT = {
 'A': [(0, 'terrified', 14, -.05), (24, 'terrified', -16, .04), (44, 'terrified', 14, -.05)],
 'B': [(0, 'terrified', 14, -.05), (5, 'shock', 20, .03), (24, 'hopeful', 16, .06)],
 'C': [(0, 'hopeful', 14, .05), (20, 'proud', 8, .08), (40, 'proud', 6, -.03)],
 'E': [(0, 'happy', 0, 0)],
 'F': [(0, 'relieved', 0, -.09)],
 'G': [(0, 'relieved', 0, -.05), (9, 'calm', 10, 0), (17, 'doubt', 18, .05), (29, 'realise', 22, .03), (46, 'aghast', 20, .05)],
 'H': [(0, 'shutup', 14, .03), (3, 'shout', 18, .08)],
 'I': [(0, 'aghast', 16, .03), (20, 'panic', 20, -.04), (42, 'terrified', 20, -.07)],
 'J': [(0, 'forced', 14, -.03), (3, 'forced', 16, -.08)],
 'K': [(0, 'forced', 16, -.08), (6, 'sheepish', 16, -.05), (12, 'aghast', 16, .02), (24, 'terrified', 14, -.05)]}
BLINK = {'B': (32,), 'C': (12,), 'E': (7, 22), 'G': (13, 25), 'J': (24,)}
WARM = {'hopeful', 'proud', 'happy', 'relieved', 'calm'}
_face0 = K.face
def head(c, x, y, s, expr='calm', cool=False, rot=0, f=0):
    sh, r = CUR['shot'], CUR['r']; keys = ACT[sh]; i = max(j for j, k in enumerate(keys) if k[0] <= r)
    t0, e, g, tilt = keys[i]; pg, pt = (keys[i - 1][2:] if i else (g, tilt)); u = oe((r - t0) / 6); g = pg + (g - pg) * u; tilt = pt + (tilt - pt) * u
    new = i and keys[i - 1][1] != e; pop = 1.06 if new and r - t0 < 2 else 1.0
    op = HOODY.get(CUR['f'], 0.) if sh in 'FHJ' else 0.
    if sh == 'E' and cool: e = 'smuggrin'
    blink = any(b <= r < b + 3 for b in BLINK.get(sh, ()))
    talk = SAY_H.get(CUR['f']) if sh in 'FHJ' else None; loud = HOODY.get(CUR['f'], 0.) if talk else 0.
    def turned(c2, ex, gx=0, bl=False, o=0):                                      # the features slide over the head: he turns
        c2.save(); c2.translate(g * .75, 0); L4.face(c2, e, g, 0, bl, talk, CUR['f'] % (NF - 1), shades=cool); c2.restore()
    jit = 1.5 * math.sin(CUR['f'] * 2.4) if e in ('terrified', 'panic') and 0 < CUR['f'] < NF - 1 else 0       # shivers; still on the seam
    c.save(); c.translate(x + jit * s, y + 95 * s + 5 * loud * s); c.rotate(tilt + .035 * loud * (1 if g >= 0 else -1)); c.scale(pop, pop); c.translate(0, -95 * s)      # he tilts from the neck
    K.face = turned
    try: K.hoodyz_head(c, 0, 0, s, era='young', expr='calm', gaze=0, blink=blink, op=op, f=1)
    finally: K.face = _face0
    if cool: Vv.shades(c, 0, 8 * s, s)
    c.restore()
Vv.head = head; R.head = head
F.angry_head = lambda c, x, y, s: head(c, x, y, s)
_dot = F.dot
def dot(c, x, y, f): _dot(c, x, y - (84 if CUR['shot'] == 'J' else 42), f)        # higher: clear of his brows, on the fringe
F.dot = dot; R.dot = dot

# ---- his arms (31 Dec, Tomas: "is Hoody without hands?"): four shots drew him with none or one. The gestures are his own library's
# (made-me-rich/v6 library_v1): hand on heart G2.14, rest D.1, clasped at the chest G1.7, fist at the hip D.4, praying G1.12.
# Drawn in the torso's own units, two bones of fixed length, one hand per wrist.
SKIN, NAVY = F.SKIN, F.NAVY
BODY = [0, 0, 1]; ARM = 84
_torso = Vv.torso
class _Cairo:                                                                      # H: the lamp's glow goes under him, not over his arm's outline
    def __getattr__(self, n): return getattr(cairo, n)
    def RadialGradient(self, *a):
        if CUR['shot'] == 'H' and a[:2] == (820, 1320): a = (-9000, 0, 1, -9000, 0, 2)   # the shot's own glow, sent off screen: torso() draws it first
        return cairo.RadialGradient(*a)
F.cairo = _Cairo()
# ---- legs (31 Dec, Tomas, /grill-me: "A, Hoody on legs, the robots fly"). rules-legs row `stand`: the series' own legs (comfort-zone/cast_cz2.py: tapered
# jeans, dark shoe with a light sole), shortened for this chibi body. The feet are put on the ground by the shot and stay there; the body moves over them.
JEANS, SHOE, SOLE = hx('4a78b8'), hx('1f2230'), hx('8a8f9c'); FEET = []            # FEET: [(x, y, lift) left, right], screen px
def shoe(c, x, y, s, q):
    c.save(); c.translate(x, y); c.scale(q * s * 1.2, s * 1.2)
    c.move_to(-26, 6); c.curve_to(-28, -14, -6, -18, 8, -12); c.curve_to(26, -8, 40, -2, 40, 8); c.line_to(-26, 8); c.close_path(); fs(c, SHOE, 5)
    c.rectangle(-26, 6, 66, 6); c.set_source_rgb(*SOLE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
def shade(c, x, y, w): ell(c, x, y, w, w * .13); c.set_source_rgba(.16, .04, .16, .38); c.fill()
def legs(c, x, y, s):
    shade(c, (FEET[0][0] + FEET[1][0]) / 2, FEET[0][1] + 4, 118 * s)
    for q, (fx, fy, up) in zip((-1, 1), FEET):
        hip = (x + q * 40 * s, y + 128 * s); an = (fx, fy - up - 26 * s)
        k, an = F.ik(hip, an, 47 * s, 47 * s, lambda cs: max(cs, key=lambda p: q * p[0]))
        for w, col in ((16, INK), (0, JEANS)):
            for a, b, wa, wb in ((hip, k, 56, 48), (k, an, 48, 42)):
                n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / n, (b[0] - a[0]) / n; wa, wb = (wa * s + w) / 2, (wb * s + w) / 2
                c.move_to(a[0] + nx * wa, a[1] + ny * wa); c.line_to(b[0] + nx * wb, b[1] + ny * wb); c.line_to(b[0] - nx * wb, b[1] - ny * wb); c.line_to(a[0] - nx * wa, a[1] - ny * wa); c.close_path()
                c.set_source_rgb(*col); c.fill(); ell(c, *b, wb, wb); c.set_source_rgb(*col); c.fill()
        shoe(c, an[0] + q * 3 * s, an[1] + 16 * s, s, q)
def torso(c, x, y, s):
    if CUR['shot'] == 'H':
        g = cairo.RadialGradient(820, 1320, 20, 820, 1320, 430); g.add_color_stop_rgba(0, 1, .6, .2, .3); g.add_color_stop_rgba(1, 1, .6, .2, 0); c.set_source(g); c.paint()
    sh = CUR['shot']; BODY[:] = [x, y, s]
    if sh in 'ABCGIK' and FEET: legs(c, x, y, s)
    if sh in 'FJH':                                                                # medium and close: the hoodie runs on to the frame's edge (H: down behind the table), never ends in the air
        c.save()
        if sh == 'H': c.rectangle(-200, -200, 1480, 1636); c.clip()
        c.translate(x, y); c.scale(s, s); c.move_to(-92, 40); c.curve_to(-92, -10, -70, -30, -32, -30); c.line_to(32, -30); c.curve_to(70, -30, 92, -10, 92, 40)
        c.curve_to(94, 150, 116, 230, 128, 460); c.line_to(-128, 460); c.curve_to(-116, 230, -94, 150, -92, 40); c.close_path(); fs(c, NAVY)
        if sh != 'H':                                                              # the series' front pocket
            c.move_to(-46, 178); c.line_to(46, 178); c.line_to(74, 236); c.line_to(74, 330); c.line_to(-74, 330); c.line_to(-74, 236); c.close_path(); fs(c, hx('24305c'), 5)
        c.restore()
        c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-300, -200, 600, 290); c.clip(); c.scale(1 / s, 1 / s); c.translate(-x, -y); _torso(c, x, y, s); c.restore()
    else: _torso(c, x, y, s)
    if CUR['shot'] == 'H':
        c.save(); c.translate(x, y); c.scale(s, s); arm(c, -1, (-100, 112), 'fist', ang=1.25); c.restore()
Vv.torso = torso; R.torso = torso
def union(c, parts, lines=(), lw=9, lines_w=4):
    """One hand, one outline: every part's edge first, then every part's skin, then the creases."""
    for w, col in ((lw, INK), (0, SKIN)):
        for p in parts:
            c.new_path(); p(c); c.set_source_rgb(*col); c.set_line_join(cairo.LINE_JOIN_ROUND)
            if w: c.set_line_width(w); c.stroke()
            else: c.fill()
    c.set_source_rgb(*INK); c.set_line_width(lines_w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for l in lines: c.new_path(); c.move_to(*l[0]); (c.curve_to(*l[1], *l[2], *l[3]) if len(l) == 4 else c.line_to(*l[1])); c.stroke()
def box(x, y, w, h, r, a=0, ox=0, oy=0):
    def p(c): c.save(); c.translate(ox, oy); c.rotate(a); rr(c, x, y, w, h, r); c.restore()
    return p
def flat(c, th=1):                                                                 # the back of a relaxed hand, fingers together
    f = ((-16, 25), (-5.5, 32), (5.5, 31), (16, 23))
    union(c, [box(-18, -21, 38, 42, 13)] + [box(4, y - 5.5, l + 8, 11, 5.5) for y, l in f] + [box(-6, -5.5, 29, 11, 5.5, th * .75, -6, th * 17)],
          [((14, y), (30, y)) for y in (-10.7, 0, 10.7)])
def fist(c, th=1):
    union(c, [box(-19, -19, 38, 38, 13), box(-9, -6, 24, 12, 6, th * .3, -2, th * 15)], [((8, y), (18, y)) for y in (-9, 0, 9)])
def pray(c):                                                                       # two palms together, the fingertips up
    def half(q):
        def p(c):
            c.move_to(0, -56); c.curve_to(q * 4, -66, q * 14, -64, q * 16, -52); c.curve_to(q * 20, -30, q * 27, -10, q * 29, 10)
            c.curve_to(q * 31, 26, q * 28, 38, q * 22, 46); c.line_to(0, 46); c.close_path()
        return p
    union(c, [half(-1), half(1)], [((0, -58), (0, 44))] + [((q * 8, -50), (q * 9, -34), (q * 11, -20), (q * 12, -4)) for q in (-1, 1)]
          + [((q * 15, -34), (q * 18, -22), (q * 20, -10), (q * 20, 0)) for q in (-1, 1)] + [((q * 4, 20), (q * 8, 8), (q * 14, 6), (q * 19, 12)) for q in (-1, 1)])
def clasp(c):                                                                      # one hand folded over the other, at the chest
    union(c, [box(-4, -20, 36, 42, 15), box(-30, -22, 38, 44, 15)] + [box(-10, y - 6, 34, 12, 6) for y in (-15, -4, 7)] + [box(-14, -5.5, 28, 11, 5.5, -.5, -8, -22)],
          [((-4, y), (20, y)) for y in (-9.5, 1.5, 12.5)])
def bones(c, q, wrist, pref='out'):
    sh = (q * 74, 12); e, w = F.ik(sh, wrist, ARM, ARM, (lambda cs: max(cs, key=lambda p: q * p[0])) if pref == 'out' else (lambda cs: max(cs, key=lambda p: p[1])))
    F._seg(c, sh, e, 38, NAVY); F._seg(c, e, w, 32, NAVY); ell(c, *w, 18, 18); fs(c, hx('2a3a66'), 5); return e, w
def arm(c, q, wrist, kind, ang=None, th=None, sc=1.0):
    e, w = bones(c, q, wrist); a = math.atan2(w[1] - e[1], w[0] - e[0]) if ang is None else ang
    c.save(); c.translate(w[0] + 23 * math.cos(a) * sc, w[1] + 23 * math.sin(a) * sc); c.rotate(a); c.scale(sc, sc); (flat if kind == 'flat' else fist)(c, q if th is None else th); c.restore()
def arms(c):
    sh, r = CUR['shot'], CUR['r']
    if sh not in 'FGJ': return
    c.save(); c.translate(BODY[0], BODY[1]); c.scale(BODY[2], BODY[2])
    if sh == 'F':                                                                  # "Phew.": hand on heart, one breath
        u = oe(r / 5); b = 3 * math.sin(min(1, r / 14) * math.pi)
        arm(c, 1, (100, 112), 'fist', ang=math.pi - 1.25); arm(c, -1, (lerp(-60, -22, u), lerp(120, 78, u) - b), 'flat', ang=-.32, th=-1)
    elif sh == 'G':                                                                # fists at the hips, proud; at 3:12 AM they fly to his chest
        u = oe((r - 40) / 7)
        if u < .98:
            for q in (-1, 1): arm(c, q, (q * lerp(100, 30, u), lerp(112, 84, u)), 'fist', ang=(math.pi - 1.25 if q > 0 else 1.25) if u < .1 else None)
        else:
            t = 1.2 * math.sin(CUR['f'] * 2.4)
            for q in (-1, 1): bones(c, q, (q * 36, 88 + t))
            c.save(); c.translate(0, 66 + t); clasp(c); c.restore()
    else:                                                                          # "...Thank you?": praying, a small shake
        u = F.back(r / 5) if r < 5 else 1; t = 2.2 * math.sin(CUR['f'] * 1.9) * (4 < r < 22)
        for q in (-1, 1): bones(c, q, (q * 32, lerp(120, 98, u) + t))
        c.save(); c.translate(0, lerp(78, 56, u) + t); c.scale(1.1, 1.1); pray(c); c.restore()
        for q in (-1, 1):                                                          # the cuffs close over the heels of the hands
            c.save(); c.translate(q * 27, lerp(126, 104, u) + t); c.rotate(-q * .5); ell(c, 0, 0, 23, 15); fs(c, hx('2a3a66'), 5); c.restore()
    c.restore()
lerp = F.lerp
_head_only = head
def head(c, *a, **k): _head_only(c, *a, **k); arms(c)
Vv.head = head; R.head = head
_bubJ = F.bubble
def bubble(c, lines, size, tip, cx=540, cy=560, **k):                              # J: lower and smaller, clear of the praying hands
    sh = CUR['shot']
    if sh == 'J': size, cx, cy = 80, 226, 1200
    elif sh == 'H': cy = 640
    _bubJ(c, lines, size, tip, cx=cx, cy=cy, **k)
F.bubble = bubble
def etap(f, q):                                                                    # E, 31 Dec: on every card one hand goes up and slaps SEND, the other keeps typing
    k = f - 180; n = k % 15; up = q == (1 if k // 15 % 2 == 0 else -1)
    return -215 * math.sin(math.pi * cl(n / 11)) ** 1.3 if up and n < 11 else 9 * math.sin(f * 1.7 + q)
def ego(c, f):                                                                     # him and the laptop 28 % bigger; the slap lands in the laptop
    n = (f - 180) % 15; c.translate(540, 1780 + 12 * math.exp(-(n - 11) / 1.5) * (n >= 11)); c.scale(1.28, 1.28); c.translate(-540, -1695)
import inspect; _ins = inspect
_src = _ins.getsource(R.E); _p = lambda a, b: _src.replace(a, b) if _src.count(a) == 1 else 1 / 0
_src = _p('    y = 1110\n', '    y = 1110; c.save(); ego(c, f)\n'); _src = _p('tap = 8 * math.sin(f * 1.7 + s_)', 'tap = etap(f, s_)'); _src = _p('    k = max(.02', '    c.restore()\n    k = max(.02'); _src = _p('_clamp(540, 640,', '_clamp(540, 592,')
_src = _p('_fit([l], 70, 100,', '_fit([l], 104, 104,'); _src = _p("size, INK, lw=0)\n", "size, INK, lw=0)\n    if i == 2: heart(c, x1 - 26, cy - h / 2 + 4, 34 * (1 + .12 * math.sin(f * 1.1)))\n")
def heart(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 1); c.curve_to(-1.9, -.3, -1, -1.5, 0, -.55); c.curve_to(1, -1.5, 1.9, -.3, 0, 1); c.close_path(); c.restore(); fs(c, hx('ff2f55'), 7)
F.heart = heart
F.ego, F.etap = ego, etap; exec(compile(_src, 'film2:E', 'exec'), F.__dict__)
_E = F.E
R.ME[:] = [(*m[:3], t, m[4]) for m, t in zip(R.ME, ('THANK YOU!', 'THANKS, KING!', 'LOVE YOU, AI!'))]       # one glance each, and it escalates (the review, 31 Dec)
def E(c, f):                                                                       # four fingers over the lid's edge, not a ball
    z = 1 + .055 * (1 - oe(((f - 180) % 15) / 7)); c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)      # a push on every card
    _E(c, f); c.save(); ego(c, f)
    for q in (-1, 1):
        c.save(); c.translate(540 + q * 220, 1395 + etap(f, q)); c.rotate(q * .05)
        union(c, [box(-31, -24, 62, 34, 15)] + [box(x - 7.5, -8, 15, 36 - abs(x + q * 6) * .35, 7.5) for x in (-23, -7.7, 7.7, 23)], [((x, 0), (x, 17)) for x in (-15.3, 0, 15.3)], lw=13, lines_w=5); c.restore()
    c.restore(); c.restore()
R.E = E; F.E = E

# ---- the toaster
def tstate():
    sh, r = CUR['shot'], CUR['r']
    if sh == 'B': return 'glare' if r < 16 else 'suspicion'
    if sh == 'C': return 'suspicion'
    if sh == 'G': return 'cold' if r < 24 else 'gotcha'
    if sh == 'I': return 'cold'
    if sh == 'K': return 'unimpressed' if r < 14 else 'grin' if r < 34 else 'glare'
    return 'glare'
def body(c, x, y, s, mood='glare', pop=0, walk=None, f=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if CUR['shot'] == 'H': c.translate(12, 138); c.scale(1.15, 1.15); c.translate(0, -138); T2.home(c, 'shocked' if CUR['r'] < 13 else 'tremble' if CUR['r'] < 22 else 'cry', f=CUR['f'])
    else: T2.war(c, tstate(), pop=pop, walk=walk, op=SAY_T.get(CUR['f'], 0) if CUR['shot'] == 'I' else 0)
    c.restore()
_hat = N.hat
def hat(c):
    if CUR['shot'] != 'H': return _hat(c)
    c.save(); c.translate(12, 138); c.scale(1.15, 1.15); c.translate(0, -138); _hat(c); c.restore()
N.hat = hat
N._toaster = body; F.squint = lambda *a: None                                     # its new lids do the squint

# ---- HARV and the robots: their faces, drawn over the plain ones
_base = F._robot0; TURN = [0.]
RED = F.ER
def _eyebar(c, q, o, i, w=11):
    c.move_to(q * 78, o); c.line_to(q * 18, i); c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def hover(f, p=0): return 7 * math.sin(2 * math.pi * (9 * f / 475 + p))               # whole turns in the film: the loop holds
def jet(c, x, y, s, rot, f, p=0):                                                  # why they are up there: a nozzle and a flame under the body
    fl = 1 + .16 * math.sin(2 * math.pi * (38 * f / 475 + p)) + .07 * math.sin(2 * math.pi * (76 * f / 475 + p))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for w, h, col, lw in ((27, 62 * fl, hx('ff9a2e'), 7), (15, 38 * fl, hx('fff0a0'), 0)):
        c.move_to(-w, 226); c.curve_to(-w * 1.15, 226 + h * .45, -w * .3, 226 + h * .7, 0, 226 + h); c.curve_to(w * .3, 226 + h * .7, w * 1.15, 226 + h * .45, w, 226); c.close_path()
        if lw: fs(c, col, lw)
        else: c.set_source_rgb(*col); c.fill()
    rr(c, -36, 208, 72, 24, 10); fs(c, hx('5b6478'), 7); c.restore()
def base(c, x, y, s, boss=False, **k):
    if CUR['shot'] in 'ABCFGIK': k['walk'] = None; jet(c, x, y, s, k.get('rot', 0), CUR['f'], .37 if boss else x / 1080)
    _base(c, x, y, s, boss=boss, **k); sh, r, f = CUR['shot'], CUR['r'], CUR['f']
    c.save(); c.translate(x, y); c.rotate(k.get('rot', 0)); c.scale(s, s)
    if boss:
        rr(c, -100, -87, 200, 164, 70); c.set_source_rgb(*WHITE); c.fill(); t = TURN[0]; up = F.back(t) if t < 1 else 1; op = HARV.get(f, 0.)
        if t > .05:                                                              # K: the shades go up on his head, red eyes where eyes belong
            for q in (-1, 1):
                gr = cairo.RadialGradient(q * 42, -2, 4, q * 42, -2, 48); gr.add_color_stop_rgba(0, 1, .2, .15, .5); gr.add_color_stop_rgba(1, 1, .2, .15, 0); c.set_source(gr); c.arc(q * 42, -2, 48, 0, 7); c.fill()
                ell(c, q * 42, -2, 20, 24); c.set_source_rgb(*RED); c.fill(); ell(c, q * 36, -10, 6, 6); c.set_source_rgb(1, .85, .8); c.fill(); _eyebar(c, q, -36, -20, 13)
        c.save(); c.translate(0, -12 - 84 * up); Vv.shades(c, 0, 0, 1.02 - .12 * up); c.restore()
        if t <= .05:
            l, rt = {'B': ((-62, -70), (-62, -70)), 'C': ((-58, -62), (-58, -62)), 'G': ((-54, -54), (-66, -76)), 'I': ((-52, -48), (-52, -48)), 'K': ((-54, -46), (-54, -46))}.get(sh, ((-56, -56), (-56, -56)))
            _eyebar(c, -1, *l, 9); _eyebar(c, 1, *rt, 9)
        c.new_path(); c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if f in SAY_B: c.save(); c.translate(4, 45 if sh == 'G' else 53); L4.say(c, *SAY_B[f], cv=.45 if sh == 'C' else .1, k=1.38 if sh == 'G' else 1.65, lw=5 if sh == 'G' else 5.5); c.restore()
        elif t > .05: c.move_to(-26, 60); c.curve_to(-10, 46, 16, 46, 32, 60); c.stroke()
        elif sh in 'IK': c.move_to(-20, 52); c.line_to(26, 52); c.stroke()
        elif sh == 'G' and r > 40: c.move_to(-20, 50); c.curve_to(-4, 52, 14, 50, 28, 44); c.stroke()
        else: c.move_to(-26, 46); c.curve_to(-10, 66, 22, 66, 36, 44); c.stroke()
    else:
        red = Vv.BLUE == RED; col = Vv.BLUE; rr(c, -82, -54, 164, 92, 40); fs(c, hx('0b1020'), 6)
        happy = not red and ((sh == 'C' and r > 26) or sh == 'F'); talk = RIGHT.get(f, 0.) if sh == 'A' and x > 540 else 0; lit = SAY_R.get(f) if sh == 'A' and x > 540 else None
        if lit: c.save(); c.translate(0, -12)
        for q in (-1, 1):
            if happy: c.new_path(); c.arc(q * 36, 4, 19, math.pi + .3, 2 * math.pi - .3); c.set_source_rgb(*col); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); continue
            big = 1.18 if not red and sh == 'C' and r < 26 else 1 + .1 * talk
            ell(c, q * 36, -8, 19 * big, 24 * big); c.set_source_rgb(*col); c.fill()
            if red: c.move_to(q * 64, -44); c.line_to(q * 8, -44); c.line_to(q * 8, -8); c.line_to(q * 64, -28); c.close_path(); c.set_source_rgb(*hx('0b1020')); c.fill()     # angry lids
        if lit: c.restore(); c.save(); c.translate(0, 21); [(rr(c, i * 13 - 4, -h / 2, 8, h, 4), c.set_source_rgb(*col), c.fill()) for i, h in ((i, 6 + (0 if lit[0] == 'M' else {0: 17, 1: 12, 2: 7}[abs(i)] * talk * (.75 + .25 * math.sin(f * 2.2 + i * 1.9)))) for i in range(-2, 3))]; c.restore()
    c.restore()
F._robot0 = base
_r2 = F._robot2
def robot(c, x, y, s, boss=False, arms=None, **k):
    if boss: TURN[0] = k.pop('peek', 0.)
    _r2(c, x, y, s, boss=boss, arms=arms, **k); TURN[0] = 0.
Vv.robot = robot; R.robot = robot

# ---- the staging (31 Dec, Tomas: "raise the title, then the robots do not stand on the toaster; nothing can be seen"). Every line-up shot is laid
# out again in SCREEN px, in rows that never touch: the bar 158-278, the bubble to ~540, the robots 545-960, Hoody and the toaster 860-1460.
# check.py measures it on every frame: the toaster against every robot, HARV and Hoody's face.
_cam0 = F.cam
# 31 Dec, Tomas: "lighter colours, easier on a phone". Only the sets change; the cast keeps the series' colours.
def relight(fn, **m):
    src = inspect.getsource(fn)
    for a, b in m.items():
        a = a[1:]; assert a in src, a; src = src.replace(a, b)
    ns = fn.__globals__; keep = ns[fn.__name__]; exec(compile(src, 'film2:' + fn.__name__, 'exec'), ns); out = ns[fn.__name__]; ns[fn.__name__] = keep; return out
_ruins = relight(R.ruins, _5a0f22='a92a5c', _e8452f='ffa04f', _7a1a2a='d0505c', _4a0e22='943161', _34101f='6e2a57')
N._D = relight(N._D, _24003f='6a2fc4', _050014='2a1170')
_bgn = N._bg
_hx = F.hx; F.hx = lambda h: _hx({'3a2a26': '8c5a48', '180b52': '3d22a8', '5a0f22': 'b52d5e', 'e8452f': 'ff8248'}.get(h, h))                 # the table at 3:12 AM, the 2025 card, his plea
N._bg = lambda c, a, b: _bgn(c, *((hx('4a63c4'), hx('3a3590')) if CUR['shot'] == 'H' else (a, b)))
def sign(c, x=414, y=668):                                                        # what year it is, on the city's own billboard, from frame 0 (both reviews: "2037 or 2027?")
    for q in (-1, 1): c.rectangle(x + q * 84 - 9, y + 90, 18, 660); fs(c, hx('5a2450'), 6)
    rr(c, x - 134, y - 98, 268, 196, 22); fs(c, hx('1b2350'), 9); rr(c, x - 120, y - 84, 240, 168, 14); c.set_source_rgb(*hx('ffd84a')); c.set_line_width(5); c.stroke()
    F.txt(c, 'JAN 1', x, y - 45, 54, hx('ffd84a'), lw=0); F.txt(c, '2037', x, y + 30, 98, WHITE, lw=0); BOXES.append(('JAN 1, 2037', x - 134, y - 98, x + 134, y + 98))
def ruins(c, f):
    c.save(); c.translate(0, -90); _cam0(c); _ruins(c, f); c.restore()
    if CUR['shot'] in 'ABCGIK':
        sign(c); g = hx('6e2a57')                                                      # the ground comes up to y 1400: he and the toaster stand on it
        for x, w, h in ((20, 170, 34), (260, 130, 22), (470, 180, 30), (700, 120, 20), (880, 170, 32), (1070, 120, 24)): ell(c, x, 1408, w, h); c.set_source_rgb(*g); c.fill()
        c.rectangle(0, 1404, 1080, 520); c.set_source_rgb(*g); c.fill()
        for x, y, w in ((90, 1500, 34), (985, 1560, 42), (640, 1625, 30), (190, 1690, 46), (860, 1730, 38), (480, 1790, 40), (1010, 1840, 30), (70, 1860, 34)): ell(c, x, y, w, w * .32); c.set_source_rgb(*hx('8a3a68')); c.fill()
R.ruins = ruins
F.cam = lambda c: None; F.scr = lambda x, y: (x, y); F.Z = 1.0
_BAR = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2160, 800); _BAR.set_device_scale(2, 2); N.SC.topbar(cairo.Context(_BAR), 'HAPPY 2027')
def topbar(c, pill=None):                                                         # the series bar, 82 %, up at y 158-278 (it was 218-364)
    c.save(); c.identity_matrix(); c.translate(540 * .18, 158 - 218 * .82); c.scale(.82, .82); c.set_source_surface(_BAR, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
F.topbar = topbar
def bump(r, a, b): u = cl((r - a) / (b - a)); return math.sin(math.pi * u) ** 2 if 0 < u < 1 else 0.
guy = F.guy
# the word DELETE is never covered (a review, 31 Dec): the ray has a grip under it, the arm goes behind the ray and only the fist comes round the grip
def ray2(c, x, y, s, d, rot):
    c.save(); c.translate(x, y); c.scale(d * s, s); c.rotate(rot); rr(c, -76, 24, 40, 72, 13); fs(c, hx('474e63')); c.restore(); F.ray(c, x, y, s, d, rot=rot)
def gunner(c, x, y, s, d, rx, ry, rs, rot, red=True, rrot=0):
    R.rb(c, x, y, s, red=red, arms='none', rot=rrot); g = F.ray_pt(rx, ry, rs, d, rot, -56, 68)
    F.draw_arms(c, x, y, s, [{'q': -d, 'h': (-d * 92, 222), 'kind': 'mitt', 'pref': 'out'}, {'q': d, 'h': F.loc(x, y, s, g), 'kind': 'fist', 'pref': 'down', 'th': -1}], rrot)
    ray2(c, rx, ry, rs, d, rot); F.hand(c, *g, math.pi / 2 - d * (math.pi / 2 - rot), 'fist', F.LIGHT, s, -1)
def gun(c, tx, ty, s=.72, rs=.55, rot=0, off=(-105, -6)):
    k = s / .72; rx, ry = tx + off[0] * k, ty + off[1] * k; g = F.ray_pt(rx, ry, rs * k, -1, rot, -56, 68); sh = (tx - 24 * s, ty + 84 * s)
    e, hd = F.ik(sh, g, 30 * s, 30 * s, lambda cs: max(cs, key=lambda q: q[1])); F._seg(c, sh, e, 13 * s, F.GREY); F._seg(c, e, hd, 13 * s, F.GREY)
    ray2(c, rx, ry, rs * k, -1, rot); F.hand(c, *g, math.pi, 'fist', F.GREY, .62 * k, 1)
LX, RX, RY, RS = 150, 868, 700, 1.0                                                # the two robots
GX, GY, GS = 425, 1080, 1.18                                                      # Hoody
TX, TY, TS = 795, 1292, 1.2                                                       # the toaster
LOW = dict(rs=.5, rot=0, off=(-76, 41))                                           # its ray: at his chest, under his chin
def robot_up(c, x, d, k=0, aim=1., red=True, hop=0):                              # a robot aiming: k leans in; aim 0 = the ray down on its own side
    y = RY + 12 * k - hop + hover(CUR['f'], .25 if d > 0 else .75); x += d * 26 * k; i, o = cl(aim * 2 - 1), cl(aim * 2)    # i: in and out, o: down and up
    gunner(c, x, y, RS, d, lerp(x - d * 34, x + d * (66 + 30 * k), i), lerp(y + 206, y + 112 - 12 * k, o), .8, lerp(1.5, .08 - .2 * k * d, o), red=red, rrot=d * .07 * k)
def toast(c, x=None, y=None, s=None, g=True, **k):
    x, y, s = x or TX, y or TY, s or TS; k.setdefault('pop', .5); shade(c, x, k.pop('floor', TY + 138 * TS) + 2, 112 * s); R.toaster(c, x, y, s, 'glare', **k)
    if g: gun(c, x, y, s, **LOW)
def hoody(c, f, x=None, y=None, s=None, d=True, **k):
    x, y, s = x or GX, y or GY, s or GS; feet = k.pop('feet', None) or ((GX, 0), (GX, 0)); gy = k.pop('ground', GY + 505 * GS / 1.18)
    FEET[:] = [(fx + q * 60 * s, gy, up) for q, (fx, up) in zip((-1, 1), feet)]; guy(c, x, y, s, 'small', f=f, **k)
    if d: F.dot(c, x, y - 55 * s, f)
def say(c, lines, size, tip, cx, cy, r, hl=()): F.bubble(c, lines, size, tip, cx=cx, cy=cy, hl=hl, r=r, bend=.14)

def A(c, f, r):                                                                   # "Any last words, human?": each of the three takes a turn at him
    ruins(c, f); a, b, t = bump(r, 3, 19), bump(r, 21, 37), bump(r, 38, 54)
    robot_up(c, LX, 1, b); robot_up(c, RX, -1, a)
    hoody(c, f, GX - 26 * a + 26 * b - 24 * t, GY + 14 * (a + b + t)); toast(c, TX - 14 * t, TY - 46 * t, pop=.5 + .4 * t)
    say(c, ['ANY LAST WORDS,', 'HUMAN?'], 78, F.robot_tip(RX, RY, RS), 440, 418, r - 1); topbar(c)
HX, HY, HS = 838, 700, 1.08                                                       # HARV
def B(c, f, r):                                                                   # HARV strides in, knocks the right robot out, STOP palm at the left one
    ruins(c, f); robot_up(c, LX, 1); p = F.back(r / 8); x = lerp(1300, HX, p); k = oe(r / 6)
    rx = lerp(RX, 1250, k)
    if rx < 1235: gunner(c, rx, RY, RS, -1, rx - 66, RY + 112, .8, -.08 - .6 * k, rrot=.35 * math.sin(math.pi * cl(r / 7)))
    hoody(c, f, d=False); toast(c)
    up = F.back((r - 4) / 7) if r > 4 else 0; sw = oe(r / 5) * (1 - oe((r - 7) / 6))
    Vv.robot(c, x, HY, HS, boss=True, rot=-.2 * (1 - oe(r / 11)),
             arms=[{'q': 1, 'h': (lerp(92, 190, sw), lerp(222, 120, sw)), 'kind': 'fist' if sw > .2 else 'mitt', 'pref': 'down'},
                   {'q': -1, 'h': F.loc(x, HY, HS, (lerp(x - 90, x - 192, up), lerp(HY + 230, HY + 62, up))), 'kind': 'open' if up > .3 else 'mitt', 'pref': 'down', 'ang': (-math.pi / 2 if up > .3 else None), 'th': 1, 'sc': 1 + .4 * cl(up)}])
    say(c, ['WAIT!', 'NOT THIS GUY!'], 82, F.robot_tip(x, HY, HS), 420, 420, r - 1, (0,)); topbar(c)
def C(c, f, r):                                                                   # the left robot puts its ray down and bounces; HARV pats Hoody's hair
    ruins(c, f); hop = 24 * abs(math.sin((r - 24) * math.pi / 11)) * (24 < r < 57); q = oe(r / 15)
    robot_up(c, LX, 1, aim=1 - q, red=r < 14, hop=hop)
    pat = abs(math.sin((r - 28) * math.pi / 9)) * (28 < r < 56); t = oe((r - 16) / 12)
    hoody(c, f, y=GY + 12 * (1 - pat) * (28 < r < 56), d=False); toast(c)
    hxx, hyy = HX - 62 * t, HY + 34 * t
    Vv.robot(c, hxx, hyy, HS, boss=True, arms=[{'q': 1, 'h': (92, 222), 'kind': 'mitt'},
             {'q': -1, 'h': F.loc(hxx, hyy, HS, (lerp(HX - 192, 606, t), lerp(HY + 62, 862, t) - 46 * pat)), 'kind': 'open', 'pref': 'down', 'ang': lerp(-math.pi / 2, -math.pi * 1.02, t), 'th': 1, 'sc': 1.4}])
    say(c, ['HE ALWAYS SAID', 'THANK YOU.'], 78, F.robot_tip(hxx, hyy, HS), 430, 418, r - 1, (1,)); topbar(c)
def G(c, f, r):                                                                   # the list unrolls above the toaster; it hops with joy when its night comes up
    ruins(c, f); robot_up(c, LX, 1, aim=oe((r - 41) / 7) * .0, red=r > 40)
    hoody(c, f, d=False, hands=0); toast(c, floor=TY + 14 + 138 * TS, y=TY + 14 - 20 * abs(math.sin((r - 22) * math.pi / 9)) * (22 < r < 49), g=False, pop=.36)
    x, y, S = 800, 648, 1.0; Vv.robot(c, x, y, S, boss=True, arms='none')
    lift = oe(r / 6); W = 262; x0 = x - W / 2; top = lerp(y + 190, y + 88, lift); h = max(10, lerp(0, 300, oe((r - 4) / 14)))
    rr(c, x0, top, W, h, 10); fs(c, hx('fbf8ee'), 7); c.save(); rr(c, x0, top, W, h, 10); c.clip()
    for i in range(2): F.txt(c, 'Thank you!', x, top + 70 + i * 40, 37, hx('2c7a4a'), lw=0)
    rr(c, x0 + 10, top + 142, W - 20, 148, 12); c.set_source_rgba(1, .2, .25, .12); c.fill()
    F.txt(c, '3:12 AM', x, top + 184, 60, F.RED, lw=0); F.txt(c, 'FLAGGED', x, top + 249, 52, F.RED, lw=0); c.restore()
    rr(c, x0 - 12, top - 16, W + 24, 26, 13); fs(c, hx('b98b5a'), 6)
    F.draw_arms(c, x, y, S, [{'q': q, 'h': F.loc(x, y, S, (x + q * (W / 2 + 4), top - 3)), 'kind': 'fist', 'pref': 'out', 'ang': -math.pi / 2} for q in (-1, 1)])
    if h > 66: rr(c, x - 56, top - 24, 112, 40, 20); fs(c, NAVY, 5); F.txt(c, 'HARV', x, top - 4, 29, WHITE, lw=0)     # the list hangs over his plate: the plate is its clip
    BOXES.append(('receipt', x0 - 12, top - 16, x0 + W + 12, top + h))
    say(c, ['EXCEPT...', 'THIS ONE TIME.'], 78, F.robot_tip(x, y, S), 372, 418, r - 1, (0,)); topbar(c)
def I(c, f, r):                                                                   # the toaster steps up between them, big: "I remember."
    ruins(c, f); p = oe(r / 12); u = cl(r / 22)
    gunner(c, lerp(LX, 135, p), lerp(RY, 655, p), .95, 1, lerp(LX, 135, p) - 45, lerp(RY, 655, p) + 128, .76, 1.5)
    Vv.robot(c, 868, 624, .8, boss=True, arms=F.CROSSED)
    a1, a2 = cl((r - 1) / 5), cl((r - 6) / 6)                                      # two small steps back, left foot then right
    hoody(c, f, lerp(300, 238, p), 1100, 1.0, d=False, ground=1526, feet=((lerp(300, 238, oe(a1)), 26 * math.sin(math.pi * a1)), (lerp(300, 238, oe(a2)), 26 * math.sin(math.pi * a2))))
    x, y, s = lerp(TX, 672, u), lerp(TY, 1212, u), lerp(TS, 1.68, oe(u)); pop = F.back((r - 26) / 6) if r >= 26 else 0
    toast(c, x, y, s, floor=y + 138 * s, pop=.5 + pop * .22, walk=(f * .9 if r < 22 else None))
    if r >= 20: F.bubble(c, ['I REMEMBER.'], 92, (x - 112 * s + 30, y - 78 * s - 26), cx=622, cy=392, r=r - 20, bend=-.1)
    topbar(c)
def Kk(c, f, r, d):                                                               # the turn, then everybody walks back to frame 0
    ruins(c, f); q1, hop, w, e = cl((r - 3) / 6), cl((r - 12) / 10), cl((r - 19) / 11), cl((r - 27) / 11)
    robot_up(c, LX, 1, aim=cl((r - 14) / 8))
    bx = lerp(HX, 1420, w ** 1.6); wk = None
    if bx < 1300: F.boss_turn(c, bx, HY - 14 + 8 * math.sin(r * .9) * (0 < w < 1), HS, q1, rot=.2 * oe(w * 3), arms=(F.CROSSED if w <= 0 else F.rest_specs(wk)))
    ex = lerp(1330, RX, oe(e))
    if ex < 1250:
        if e < 1:
            z = 1 - oe(e); gunner(c, ex, RY + 6 * math.sin(r * 1.1) * z, RS, -1, ex - 66, RY + 112 + 50 * z, .8, -.6 * z + .08 * (1 - z))
        else: robot_up(c, RX, -1)
    m = oe((r - 10) / 13); b1, b2 = cl((r - 10) / 5), cl((r - 16) / 6)
    hoody(c, f, lerp(395, GX, m), GY, feet=((lerp(395, GX, oe(b2)), 24 * math.sin(math.pi * b2)), (lerp(395, GX, oe(b1)), 24 * math.sin(math.pi * b1))))
    o = oe(hop); toast(c, lerp(806, TX, o), lerp(1262, TY, o) - math.sin(math.pi * hop) * 40, lerp(1.42, TS, o), floor=lerp(1262 + 138 * 1.42, TY + 138 * TS, o), g=hop >= 1, walk=(f * .9 if 0 < hop < 1 else None))
    topbar(c)
F.CROSSED[:] = [{'q': q, 'h': (q * 80, 196), 'kind': 'fist', 'pref': 'out'} for q in (-1, 1)]    # stern, fists at the hips: folded arms hid the name plate
F.A, F.B, F.C, F.G, F.I, F.K = A, B, C, G, I, Kk
src = inspect.getsource(F.J).replace('X + q * (300 + i * 10), 830 + ph * 160, 22, 32', 'X + q * (246 - i * 8), 905 + ph * 150, 19, 28').replace('    X = 640', '    c.save(); c.translate(-152, -438); c.scale(1.16, 1.16); X = 640').replace('    bubble(', '    c.restore()\n    bubble(').replace('(X - 122 * 2.3 - GAP, 1165)', '(1.16 * (X - 122 * 2.3) - 152 - GAP, 1.16 * 1165 - 438)')
exec(compile(src, 'film2:J', 'exec'), F.__dict__)
_txt0 = N._Ftxt                                                                   # H: the clock and the greeting follow the bar up
N._Ftxt = lambda c, t, x, y, *a, **k: _txt0(c, t, x, y - (62 if t in ('3:12 AM', 'HAPPY NEW YEAR 2027') and CUR['shot'] == 'H' else 34 if CUR['shot'] == 'E' and t in ('2024', '2025', '2026') else 0), *a, **k)

def draw(f):
    for n, d in SHOTS:
        if START[n] <= f < START[n] + d: CUR.update(f=f, shot=n, r=f - START[n])
    return N.draw(f)
STILLS = [('A', 6), ('B', 34), ('C', 34), ('E', 8), ('F', 9), ('G', 16), ('G', 36), ('G', 54), ('H', 8), ('H', 32), ('I', 46), ('J', 14), ('K', 9), ('K', 26), ('K', 39)]
if __name__ == '__main__':
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    for i, (n, r) in enumerate(STILLS): draw(START[n] + r).write_to_png(os.path.join(out, f'{i + 1:02d}_{n}{r:02d}.png'))
