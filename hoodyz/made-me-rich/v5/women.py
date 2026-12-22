"""v6.1 (13 Dec, Tomas's second cast note): B becomes Latina (warm caramel skin, dark brown hair, a fuller wavy ponytail), big bold gold
hoops (Eva wears mini hoops: these are three times the size and read in the silhouette), a waist and a hip line on her dress (modest);
arms for both: the upper arm fuller than the forearm, the forearm narrowing to the wrist, an elbow crease, angles measured (ANGLES).

My AI Made Me Rich v5 - the two casino women, v6 (13 Dec, Tomas agreed with the cast audit: "luxury lifestyle, not a Las
Vegas costume party"; and "the earrings can't be the same as Eva's").

A film-local rig built from the series' parts, so the shared kit is not touched (eva2 stays as it is for every shipped film):
  - the legs, arms (two fixed bones), hands (series mitt shapes, canon jobs) and the line weight are cast_cz2's (Eva's construction);
  - the head is Eva's construction (skull, K.face, the lash flick) with hair and earrings of their own;
  - the size rule: 740 px standing, like Eva.
                Eva                     Woman A                           Woman B
  style         casual                  glamorous                         elegant
  colour        yellow                  red                               emerald
  dress         flared, cap sleeves     fitted, to the knee, straps       straight column, boat neck, below the knee
  hair          curls                   long, wavy, blonde, side part     high ponytail falling to one side (asymmetric)
  earrings      gold mini hoops         gold drops                        pearl studs
  prop          phone                   cocktail glass (+ a thin bracelet) small handbag on a short strap
  stance        weight left, hand on hip weight right, relaxed, glass up   straight, feet together, chin up
Hand jobs (HAND_JOBS.md): the glass upright along the raised forearm = `fist` (the Office Noir 2 row); the bag hanging from the
hand = `fist` with the strap in it (the "soft thing carried hanging from the hand" row); a hanging hand = `mitt` (quiet)."""
import math, cairo
import sys
CV = sys.modules['cast_cz2']; F = CV.F
from frame0 import INK, hx, ell, fs, rr
EVA = CV.EVA; K = EVA.K
GOLD, PEARL = hx('ffd23f'), hx('fbf6ea')

LOOKS = {'A': dict(dress=hx('d8263f'), dress_d=hx('a3122b'), hair=hx('f2c14e'), hair_d=hx('c99a3a'), skin=hx('f0c19a')),
         'B': dict(dress=hx('14a37a'), dress_d=hx('0c7556'), hair=hx('2b1a14'), hair_d=hx('4a3024'), skin=hx('c98d5f'))}   # v6.1: Latina, warm caramel skin, dark brown hair
ANGLES = {}                                                              # the elbows' inner angles, measured on every draw (the canon's corridor: 74-145 on a reach)

def _blobs(c, blobs, col, lw=16):
    for b in blobs: ell(c, *b)
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    for b in blobs: ell(c, *b)
    c.set_source_rgb(*col); c.fill()

def head(c, x, y, s, key, expr='evacalm', gaze=0, tilt=0.0):
    """Eva's head construction with their own hair and earrings. (x, y, s) as eva_head's."""
    L = LOOKS[key]; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    if key == 'A':                                           # long waves to below the shoulders, about 20 % less volume than the v5 mane
        back = [(0, -60, 104, 92), (-92, 10, 52, 70), (92, 10, 52, 70), (-100, 100, 46, 64), (100, 100, 46, 64), (-92, 180, 40, 56), (92, 180, 40, 56)]
        _blobs(c, back, L['hair'])
    else:                                                    # sleek to the skull; a high ponytail from the crown, falling to her left (asymmetric)
        c.move_to(30, -118); c.curve_to(170, -180, 250, -40, 196, 70); c.curve_to(176, 120, 222, 170, 182, 230); c.curve_to(160, 270, 120, 270, 112, 230)
        c.curve_to(140, 190, 96, 150, 110, 90); c.curve_to(124, 30, 96, -70, 30, -96); c.close_path(); fs(c, L['hair'], 14)   # v6.1: a fuller, wavy ponytail
        for (a, b, c2, d) in ((150, -60, 190, 20, ), (160, 60, 170, 150)): c.move_to(a, b); c.curve_to(a + 30, b + 30, c2 - 20, d - 30, c2, d)
        c.set_source_rgb(*L['hair_d']); c.set_line_width(6); c.stroke()
        ell(c, 40, -110, 24, 20); fs(c, GOLD, 8)                                                  # the band round the ponytail
        _blobs(c, [(0, -40, 104, 92)], L['hair'])
    if key == 'B':                                           # sleek hair shows her ears: the studs sit on the lobes, never in the air
        for q in (-1, 1): ell(c, q * 90, 42, 18, 28); fs(c, L['skin'], 8)
    rr(c, -92, -70, 184, 176, 84); fs(c, L['skin'])
    if key == 'A':                                           # a side part: the fringe swept to one side
        c.move_to(-96, -6); c.curve_to(-104, -90, -10, -112, 56, -90); c.curve_to(10, -70, -40, -56, -88, -26); c.close_path()   # swept above the eyes, never across them
        c.set_source_rgb(*L['hair']); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.move_to(40, -92); c.curve_to(90, -86, 100, -40, 94, 0); c.curve_to(80, -40, 64, -60, 40, -72); c.close_path(); c.set_source_rgb(*L['hair']); c.fill()
    else:                                                    # sleek: a smooth hairline, a centre-left parting line
        c.move_to(-94, 0); c.curve_to(-96, -96, 96, -96, 94, 0); c.curve_to(70, -50, -70, -50, -94, 0); c.close_path()
        c.set_source_rgb(*L['hair']); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.move_to(-24, -84); c.curve_to(-30, -60, -40, -46, -52, -36); c.set_source_rgb(*L['hair_d']); c.set_line_width(5); c.stroke()
    for q in (-1, 1):
        if key == 'A':                                       # gold drops: a stud and a teardrop on a short wire
            ell(c, q * 98, 90, 9, 9); fs(c, GOLD, 6)
            c.move_to(q * 98, 100); c.line_to(q * 98, 116); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.move_to(q * 98, 116); c.curve_to(q * 98 - 16, 140, q * 98 - 12, 158, q * 98, 158); c.curve_to(q * 98 + 12, 158, q * 98 + 16, 140, q * 98, 116)
            fs(c, GOLD, 6)
        else:                                                # v6.1: big bold gold hoops from the lobes (Eva's are mini hoops: these are three times her size, and read in silhouette)
            ell(c, q * 104, 112, 34, 40); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke()
            ell(c, q * 104, 112, 34, 40); c.set_source_rgb(*GOLD); c.set_line_width(11); c.stroke()
    old = K.SKIN; K.SKIN = L['skin']
    try: K.face(c, expr, gaze, False, 0)
    finally: K.SKIN = old
    for q in (-1, 1):
        if expr in EVA.HAPPY: c.move_to(q * 60, 20); c.line_to(q * 74, 12)
        else: c.move_to(q * 60, -6); c.line_to(q * 74, -16)
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()

def _ik(sh, tg, UP, FO, q=None):
    """Both IK solutions. Hands round (13 Dec, Tomas: no elbows bent into the body): the elbow away from the body
    (q: -1 her screen-left arm, +1 the other; cast_cz2.elbow_out); q None keeps the old lower-elbow rule."""
    if q is not None:
        b = CV.elbow_out(sh, tg, UP, FO, q); return F.ik2(sh, tg, UP, FO, b), b
    sols = [F.ik2(sh, tg, UP, FO, b) for b in (-1, 1)]
    return max(sols, key=lambda e: e[0][1]), (-1, 1)[max(range(2), key=lambda i: sols[i][0][1])]

GLASS_K = 1.0                                                            # R3 (13 Dec): a pose may draw the glass bigger
FIX_BD = {}; BD = {}                                                      # T7: (key, side) -> a fixed elbow side (opt-in); the side last drawn
HANDS = {}                                                               # R3: (key, 'L'|'R') -> (wrist, dir, HW, skin, ts, shape): a hand drawn again over a contact

def glass(c, x, y, s):
    """A cocktail glass, the stem's middle at (x, y): bowl, stem, foot, an olive."""
    c.move_to(x - 44 * s, y - 92 * s); c.line_to(x + 44 * s, y - 92 * s); c.line_to(x, y - 34 * s); c.close_path(); fs(c, hx('e9f6ff'), max(3, 5 * s))
    c.move_to(x - 30 * s, y - 78 * s); c.line_to(x + 30 * s, y - 78 * s); c.line_to(x, y - 44 * s); c.close_path(); c.set_source_rgb(*hx('ffb3c7')); c.fill()
    ell(c, x + 8 * s, y - 74 * s, 9 * s, 9 * s); fs(c, hx('6aa84f'), max(2, 3 * s))
    for st, col in ((9 * s, INK), (4 * s, hx('e9f6ff'))):
        c.move_to(x, y - 36 * s); c.line_to(x, y + 34 * s); c.set_source_rgb(*col); c.set_line_width(st); c.stroke()
    ell(c, x, y + 36 * s, 24 * s, 6 * s); fs(c, hx('e9f6ff'), max(2, 4 * s))

def handbag(c, x, y, s, col):
    """A small handbag hanging from a short strap; (x, y) = where the strap is gripped."""
    c.move_to(x - 16 * s, y + 46 * s); c.curve_to(x - 18 * s, y - 62 * s, x + 18 * s, y - 62 * s, x + 16 * s, y + 46 * s)   # R3: the strap's loop shows above the fist
    c.set_source_rgb(*INK); c.set_line_width(9 * s); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4 * s); c.stroke()
    rr(c, x - 44 * s, y + 44 * s, 88 * s, 58 * s, 14 * s); fs(c, col, max(3, 5 * s))
    c.move_to(x - 44 * s, y + 66 * s); c.line_to(x + 44 * s, y + 66 * s); c.set_source_rgb(*INK); c.set_line_width(4 * s); c.stroke()
    ell(c, x, y + 68 * s, 7 * s, 7 * s); fs(c, GOLD, max(2, 3 * s))

def woman(c, x, gy, s, key, expr='evacalm', gaze=0, arms=None):
    """arms (opt-in, silhouette tests and poses): {'L'|'R': (target, shape, prop)} replaces that arm's job; None = the sheet pose."""
    L = LOOKS[key]; SK = L['skin']
    hy = gy - 690 * s; hipy = gy - 300 * s; waist_y = hy + 300 * s; sh_y = hy + 112 * s
    # legs: A carries her weight on the other leg from Eva (mirrored); B stands straight, feet together
    legs = {'A': ((-1, -40, -48, -58, 18), (1, 16, 14, 10, 0)), 'B': ((-1, -22, -20, -18, 0), (1, 22, 20, 18, 0))}[key]
    for q, kx, cx_, fx, dy in legs:
        hip = (x + q * 30 * s, hipy); knee = (x + kx * s, gy - 160 * s + dy * s); calf = (x + cx_ * s, gy - 100 * s + dy * .4 * s); ank = (x + fx * s, gy - 26 * s)
        CV.taper(c, [hip, knee, calf, ank], [42 * s, 23 * s, 26 * s, 14 * s], SK, lw=5)
        c.save(); c.translate(ank[0], gy - 12 * s); c.scale(q * s, s)                              # a low heel: a pointed toe and a heel block
        c.move_to(-16, 2); c.curve_to(-16, -14, 2, -16, 14, -10); c.curve_to(26, -6, 34, 0, 34, 6); c.line_to(-16, 6); c.close_path()
        fs(c, L['dress_d'] if key == 'A' else hx('1d1a24'), 5); rr(c, -18, 0, 9, 14, 2); fs(c, INK, 0); c.restore()
    # the neck
    c.move_to(x - 24 * s, hy + 70 * s); c.line_to(x + 24 * s, hy + 70 * s); c.line_to(x + 30 * s, sh_y + 14 * s); c.line_to(x - 30 * s, sh_y + 14 * s); c.close_path()
    c.set_source_rgb(*SK); c.fill()
    for q in (-1, 1): c.move_to(x + q * 24 * s, hy + 90 * s); c.line_to(x + q * 28 * s, sh_y + 4 * s); c.set_source_rgb(*INK); c.set_line_width(5 * s); c.stroke()
    sw, ww = 90 * s, 56 * s
    # arms: two fixed bones, the lower elbow; each hand is the job's shape, drawn before the sleeve-less arm as in eva2
    UP, FO = 112 * s, 104 * s; AW = [36 * s, 26 * s, 17 * s]; HW = 46 * s          # v6.1: the upper arm fuller than the forearm, the forearm narrowing to the wrist
    shl, shr = (x - sw * .8, sh_y + 30 * s), (x + sw * .8, sh_y + 30 * s)
    if key == 'A':
        jobs = [(shl, (shl[0] - 44 * s, shl[1] + 196 * s), 'mitt', -1, None),                      # relaxed, hanging a little out
                (shr, (shr[0] + 120 * s, sh_y + 150 * s), 'fist', -1, 'glass')]                         # the glass at chest height in front of her, the elbow low
    else:
        jobs = [(shl, (shl[0] - 34 * s, shl[1] + 196 * s), 'mitt', -1, None),                     # a little out from the body, the elbow eased
                (shr, (shr[0] + 30 * s, shr[1] + 196 * s), 'fist', 1, 'bag')]                         # the bag hanging from her hand
    if arms:
        jobs = [(sh, *(arms.get(k, (tg, shape, prop))[:1]), arms.get(k, (tg, shape, prop))[1], ts, arms.get(k, (tg, shape, prop))[2]) for k, (sh, tg, shape, ts, prop) in zip('LR', jobs)]
    for side, (sh, tg, shape, ts, prop) in zip('LR', jobs):
        if (key, side) in FIX_BD: bd = FIX_BD[(key, side)]; el, wr = F.ik2(sh, tg, UP, FO, bd)   # T7 (20 Dec): the elbow side held through a motion (elbow_out flips as the hand passes her shoulder line)
        else: (el, wr), bd = _ik(sh, tg, UP, FO, -1 if side == 'L' else 1)
        BD[(key, side)] = bd
        n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
        hc = (wr[0] + d[0] * .55 * HW, wr[1] + d[1] * .55 * HW)                                       # the fist's middle
        HANDS[(key, side)] = (wr, d, HW, SK, ts, shape)
        if prop == 'glass': glass(c, hc[0], hc[1] - 6 * s * GLASS_K, s * GLASS_K)                                       # the object first, the fingers over its stem
        if prop == 'bag': handbag(c, hc[0], hc[1] - 4 * s, s, hx('1d1a24'))
        CV.mitt(c, shape, wr, d, HW, SK, ts, lw=5)
        CV.arm2(c, sh, tg, UP, FO, bd, AW, SK, lw=5)
        a1 = math.atan2(sh[1] - el[1], sh[0] - el[0]); a2 = math.atan2(wr[1] - el[1], wr[0] - el[0])
        inner = abs(math.degrees((a1 - a2 + math.pi) % (2 * math.pi) - math.pi)); ANGLES[(key, prop or shape, round(sh[0]))] = round(inner)
        if inner < 165:                                                                              # the elbow is a joint: a short crease on its inside
            mx, my = (sh[0] + wr[0]) / 2 - el[0], (sh[1] + wr[1]) / 2 - el[1]; m = math.hypot(mx, my) or 1
            c.move_to(el[0] + mx / m * 6 * s, el[1] + my / m * 6 * s); c.line_to(el[0] + mx / m * 16 * s, el[1] + my / m * 16 * s)
            c.set_source_rgb(*INK); c.set_line_width(3.5 * s); c.stroke()
        if prop == 'glass':                                                                          # a thin gold bracelet at the wrist
            c.save(); c.translate(*wr); c.rotate(math.atan2(d[1], d[0])); rr(c, -14 * s, -14 * s, 12 * s, 28 * s, 5 * s); fs(c, GOLD, max(2, 4 * s)); c.restore()
    if key == 'B':                                           # round shoulder caps over the arms' tops (B's dress is sleeveless)
        for sh in (shl, shr): ell(c, sh[0], sh[1] - 4 * s, 22 * s, 24 * s); fs(c, SK, max(3, 5 * s))
    # the dress after the arms: it covers their tops, so a shoulder is round, never a square patch (the canon's arm faults)
    if key == 'A':                                           # bare shoulders with thin straps; a fitted dress to just above the knee, no folds, no sash
        rr(c, x - sw * .9, sh_y + 2 * s, sw * 1.8, 60 * s, 26 * s); c.set_source_rgb(*SK); c.fill()        # the shoulders (no outline across the neck)
        hw, hem_w, hem_y, top = 74 * s, 84 * s, gy - 214 * s, sh_y + 44 * s
        c.move_to(x - sw * .72, top); c.curve_to(x - ww * 1.1, waist_y - 60 * s, x - ww, waist_y - 20 * s, x - ww, waist_y)
        c.curve_to(x - hw * 1.12, waist_y + 60 * s, x - hem_w, hem_y - 80 * s, x - hem_w, hem_y)
        c.curve_to(x - hem_w * .4, hem_y + 8 * s, x + hem_w * .4, hem_y + 8 * s, x + hem_w, hem_y)
        c.curve_to(x + hem_w, hem_y - 80 * s, x + hw * 1.12, waist_y + 60 * s, x + ww, waist_y)
        c.curve_to(x + ww, waist_y - 20 * s, x + ww * 1.1, waist_y - 60 * s, x + sw * .72, top)
        c.curve_to(x + 30 * s, top + 22 * s, x - 30 * s, top + 22 * s, x - sw * .72, top); c.close_path(); fs(c, L['dress'], max(3, 7 * s))
        for q in (-1, 1): c.move_to(x + q * sw * .6, top + 4 * s); c.line_to(x + q * sw * .5, sh_y + 6 * s); c.set_source_rgb(*INK); c.set_line_width(7 * s); c.stroke()
        c.move_to(x + 20 * s, waist_y + 40 * s); c.curve_to(x + 24 * s, waist_y + 120 * s, x + 30 * s, hem_y - 60 * s, x + 34 * s, hem_y - 4 * s)
        c.set_source_rgb(*L['dress_d']); c.set_line_width(5 * s); c.stroke()
    else:                                                    # a straight column dress: a wide boat neck, below the knee, no waist seam
        hem_y, top = gy - 168 * s, sh_y + 8 * s                                                     # v6.1: sleeveless, a high round neck; the shoulders show
        c.move_to(x - sw * .62, top + 6 * s); c.curve_to(x - sw * .7, top + 60 * s, x - sw * .76, top + 100 * s, x - ww * .92, waist_y)
        c.curve_to(x - ww * 1.28, waist_y + 56 * s, x - ww * 1.24, hem_y - 100 * s, x - ww * 1.12, hem_y)          # v6.1 the waist in, a hip line; R3 the curve softer
        c.line_to(x + ww * 1.12, hem_y)
        c.curve_to(x + ww * 1.24, hem_y - 100 * s, x + ww * 1.28, waist_y + 56 * s, x + ww * .92, waist_y)
        c.curve_to(x + sw * .76, top + 100 * s, x + sw * .7, top + 60 * s, x + sw * .62, top + 6 * s)
        c.curve_to(x + 30 * s, top + 30 * s, x - 30 * s, top + 30 * s, x - sw * .62, top + 6 * s); c.close_path(); fs(c, L['dress'], max(3, 7 * s))
        c.move_to(x - 10 * s, waist_y + 60 * s); c.line_to(x - 12 * s, hem_y - 6 * s); c.set_source_rgb(*L['dress_d']); c.set_line_width(5 * s); c.stroke()
    head(c, x, hy, .74 * s, key, expr, gaze, tilt=(.07 if key == 'A' else -.05))
