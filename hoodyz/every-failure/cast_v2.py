"""Every Failure - cast redesign proposals (28 Nov; Tomas: Eva's dress figure + Hoody full redesign, after the story was approved).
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

def hoody2(c, x, gy, s, expr='calm', variant='full', gaze=0, arms=('rest', 'rest')):
    """Hoody, standing. variant 'light' (shoes, pocket, cuffs) or 'full' (the audit's proportions too)."""
    full = variant == 'full'
    head_k = .9 if full else 1.0; tw = .88 if full else 1.0
    waist = gy - 300 * s; hy = waist - (326 + (6 if full else 0)) * s
    neck = hy + (150 + (14 if full else 0)) * s
    # legs: thigh, knee, calf, ankle - wider at the top, a real knee; weight on his left leg (screen-left), right knee eased
    for q, kx, fx, ease in ((-1, -46, -50, 0), (1, 52, 56, 10)):
        hip = (x + q * 38 * s * tw, waist - 6 * s); knee = (x + kx * s, waist + 140 * s - ease * s); ank = (x + fx * s, gy - 22 * s)
        if full: taper(c, [hip, knee, ank], [52 * s, 40 * s, 30 * s], JEANS)
        else: taper(c, [hip, knee, ank], [44 * s, 40 * s, 38 * s], JEANS)
        shoe(c, ank[0] + q * 2 * s, gy - 10 * s, s, q, k=1.2 if full else 1.1)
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
    # arms: shoulder, elbow, wrist - tapering, a cuff, then the hand
    for q, a in zip((-1, 1), arms):
        sh = (x + q * (W_ - 14 * s), neck + 18 * s)
        if a == 'rest': el = (sh[0] + q * 28 * s, sh[1] + 112 * s); wr = (x + q * 74 * s, waist + 22 * s)
        elif a == 'pocket': el = (sh[0] + q * 40 * s, sh[1] + 100 * s); wr = (x + q * 30 * s, waist - 50 * s)    # the hand goes into the pocket
        elif a == 'fist': el = (sh[0] + q * 96 * s, sh[1] - 30 * s); wr = (sh[0] + q * 120 * s, sh[1] - 160 * s)  # fist up, out to the side
        else: el = (sh[0] + q * 100 * s, sh[1] - 60 * s); wr = (sh[0] + q * 160 * s, sh[1] - 140 * s)
        ws = [42 * s, 36 * s, 30 * s] if full else [44 * s, 44 * s, 44 * s]
        taper(c, [sh, el, wr], ws, NAVY, cap0=False)
        cf = (el[0] + (wr[0] - el[0]) * .86, el[1] + (wr[1] - el[1]) * .86)
        taper(c, [cf, wr], [ws[2] + 6 * s, ws[2] + 4 * s], hx('15203a'))
        if a == 'pocket':                                                            # the hand is inside: the pocket is drawn over the forearm, its slanted mouth on that side
            by = waist - 18 * s - neck
            c.save(); c.translate(x, neck)
            c.move_to(-50 * s, by); c.line_to(-36 * s, by - 66 * s); c.line_to(36 * s, by - 66 * s); c.line_to(50 * s, by); c.close_path()
            c.set_source_rgb(*NAVY); c.fill_preserve(); c.set_source_rgb(*hx('0b1226')); c.set_line_width(5 * s); c.stroke()
            c.move_to(q * 49 * s, by - 4 * s); c.line_to(q * 37 * s, by - 62 * s); c.set_source_rgb(*INK); c.set_line_width(8 * s); c.stroke()   # the mouth he reaches into
            c.restore(); continue
        ell(c, wr[0] + (wr[0] - el[0]) * .14, wr[1] + (wr[1] - el[1]) * .14, 24 * s, 24 * s); fs(c, SKIN_H, max(3, 6 * s))
    K.hoodyz_head(c, x, hy, s * head_k, era='young', expr=expr, gaze=gaze)

def eva2(c, x, gy, s, expr='evacalm', neck=True, pose='hip', cup=True, gaze=0, head_tilt=0):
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
    # arms: shoulder, elbow, wrist - slim and tapering; left on the hip, right holding the drink
    for q in (-1, 1):
        sh = (x + q * sw * .8, sh_y + 30 * s)
        if q < 0 and pose == 'hip': el = (x - 150 * s, sh_y + 160 * s); wr = (x - ww - 8 * s, waist_y + 10 * s)
        elif q > 0 and cup: el = (x + 100 * s, sh_y + 168 * s); wr = (x + 124 * s, sh_y + 104 * s)   # forearm up, the wrist to the cup's side
        else: el = (sh[0] + q * 26 * s, sh[1] + 130 * s); wr = (sh[0] + q * 34 * s, sh[1] + 250 * s)
        taper(c, [sh, el, wr], [28 * s, 22 * s, 16 * s], SKIN_E, lw=5, cap0=False)       # no cap at the shoulder: it grows out of the dress
        if q > 0 and cup:
            import frame0_v4 as F4; cx_, cy_ = wr[0] + 8 * s, wr[1] - 4 * s
            ell(c, wr[0] + 2 * s, wr[1] - 12 * s, 17 * s, 20 * s); fs(c, SKIN_E, max(3, 5 * s))                 # the palm, behind the cup
            F4.iced(c, cx_, cy_, s * 1.1)
            for st, col in ((11, INK), (6, SKIN_E)):                                                            # the thumb across the cup's near side
                c.move_to(cx_ - 26 * s, cy_ - 34 * s); c.curve_to(cx_ - 8 * s, cy_ - 40 * s, cx_ + 2 * s, cy_ - 34 * s, cx_ + 4 * s, cy_ - 26 * s)
                c.set_source_rgb(*col); c.set_line_width(st * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            continue
        ell(c, wr[0], wr[1], 14 * s, 14 * s); fs(c, SKIN_E, max(3, 5 * s))
    EVA.eva_head(c, x, hy, .74 * s, expr, gaze, head_tilt)

if __name__ == '__main__':
    import frame0_v4 as F4, keyposes_v5 as V5
    Wc, Hc, s = 420, 1200, .85; gy = 1120
    cols = [('HOODY  dabar', lambda c, x: R.hoody(c, x, gy, s, expr='calm', arms=('rest', 'rest'))),
            ('HOODY v1 + kisene', lambda c, x: hoody2(c, x, gy, s, 'calm', 'light', arms=('pocket', 'rest'))),
            ('HOODY v1 herojus', lambda c, x: hoody2(c, x, gy, s, 'happy', 'light', arms=('pocket', 'fist'))),
            ('EVA  dabar', lambda c, x: F4.eva_dress(c, x, gy, s, 'evacalm', sip=.3, pose='hip')),
            ('EVA v2a (buvo)', lambda c, x: __import__('cast_v2a').eva2(c, x, gy, s, 'evacalm', neck=True)),
            ('EVA v2 pataisyta', lambda c, x: eva2(c, x, gy, s, 'evacalm', neck=True))]
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, Wc * 6, Hc + 520); c = cairo.Context(S); c.set_source_rgb(*hx('f6ead2')); c.paint()
    for i, (t, fn) in enumerate(cols):
        x = Wc * i + Wc / 2
        c.save(); c.rectangle(Wc * i, 0, Wc, Hc); c.clip(); F.shadow(c, x, 80, gy); fn(c, x); c.restore()
        c.move_to(Wc * i, gy); c.line_to(Wc * (i + 1), gy); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        txt(c, t, x, 50, 38, INK, lw=0)
        # silhouette at phone size (270 px tile ~ 0.25): the shape alone
        T = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wc, Hc); tc = cairo.Context(T); tc.translate(-Wc * i, 0); fn(tc, x)
        M = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wc, Hc); mc = cairo.Context(M); mc.set_source_rgb(.1, .1, .12); mc.mask_surface(T, 0, 0)
        c.save(); c.translate(Wc * i + Wc * .3, Hc + 40); c.scale(.4, .4); c.set_source_surface(M, 0, 0); c.paint(); c.restore()
    txt(c, 'SILUETAI (telefono dydis)', Wc * 3, Hc + 20, 30, INK, lw=0)
    S.write_to_png(os.path.join(HERE, 'cast_v2_sheet.png')); print('ok')
