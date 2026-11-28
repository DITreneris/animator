"""Every Failure - the pit's logic v2 (28 Nov, after the physics audit; Tomas: all a).
Cause: HIS foot. The robot pulls BROKE out ("You dropped this!"); nothing happens; Hoody relaxes and steps onto the gap; the pile tips
towards him; one pebble drops (tik); the RIGHT wall's ledge under FAIL cracks and breaks off (KRRK, sand); FAIL loses that support,
turns edge-down (60-80 deg) and slips through the narrowing crevasse - everything goes. FAIL never shrinks, the crevasse never widens.
Six states. Writes pit_v2.png. pit_v1.py is untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, pit_v1 as P1
from pit_v1 import L, Rr, wall_x, bite, FAILS, REJ, DECKS, SM
from keyposes import slab, step_hoody, HX, HS
from frame0 import W, H, GL, rock, INK, WHITE, hx, ell, fs, txt

LEDGE = [(700, GL + 292), (668, GL + 300), (650, GL + 316), (660, GL + 352), (706, GL + 362)]      # the right wall's shelf FAIL rests on

def crevasse(c, ledge='whole', crack=0.0):
    P1.crevasse(c)
    if crack > 0:                                                                      # the crack running up the right wall from the ledge
        pts = [(652, GL + 330), (672, GL + 300), (690, GL + 262), (700, GL + 222), (716, GL + 200)][:2 + int(crack * 3)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def shelf(c, ledge):
    if ledge == 'whole':                                                               # the right wall's shelf: drawn over FAIL's corner, so the support shows
        c.move_to(*LEDGE[0]); [c.line_to(*p) for p in LEDGE[1:]]; c.close_path(); fs(c, hx('c29a62'), 6)

def sand(c, x, y, n=10, spread=40, fall=120, a=.85):
    for i in range(n):
        xx = x + (i % 5 - 2) * spread / 5 + (i * 37 % 11 - 5); yy = y + (i * 53 % fall)
        ell(c, xx, yy, 5, 5); c.set_source_rgba(*hx('e9c98f'), a); c.fill()

def pile(c, dx=0, dy=0, rot=0, broke=True, fail_rot=0.0, fail_drop=0, rest=True):
    """The bridge. dx, dy, rot: the whole top tipping towards his foot (left). fail_rot / fail_drop: the cork turning and slipping."""
    w, x, y, sx, sy, r = FAILS
    slab(c, x + fail_drop * .15, y + fail_drop, sx, sy, w, r + fail_rot)
    if fail_rot == 0: bite(c, x, y, sx, sy); shelf(c, 'whole')
    if not rest: return
    c.save(); c.translate(560, GL + 240); c.rotate(rot); c.translate(-560 + dx, -GL - 240 + dy)
    for w, x, y, s_ in SM[2:]: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    w, x, y, sx, sy, r = REJ; slab(c, x, y, sx, sy, w, r)
    for w, x, y, s_ in SM[:2]: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    for d in DECKS:
        if d[0] == 'BROKE' and not broke: continue
        slab(c, *d[1:3], *d[3:5], d[0], d[5])
    c.restore()

def foot(c, k):                                                                     # Hoody's leg and shoe coming in from the left edge onto the gap
    from keyposes import JEANS, R
    from kit import limb
    hip = (300, GL - 260); fx, fy = 300 + 170 * k, GL - 40 + 50 * k
    limb(c, [hip, ((hip[0] + fx) / 2 + 20, (hip[1] + fy) / 2 - 20), (fx, fy)], 34, JEANS)
    c.save(); c.translate(fx + 10, fy + 8); c.rotate(.2); ell(c, 0, 0, 30, 14); fs(c, R._shoe(1), 5); c.restore()

def s1(c):                                                                          # BROKE is out - nothing happens
    crevasse(c); pile(c, broke=False); foot(c, 0)
def s2(c):                                                                          # he steps on the gap: the top tips towards him
    crevasse(c); pile(c, broke=False, rot=-.05, dy=6); foot(c, 1)
def s3(c):                                                                          # one pebble drops - tik
    crevasse(c); pile(c, broke=False, rot=-.05, dy=6); foot(c, 1)
    rock(c, 506, GL + 420, .16, '', rot=.6); c.move_to(506, GL + 330); c.line_to(506, GL + 390); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5); c.stroke()
    txt(c, 'tik', 430, GL + 440, 44, WHITE, lw=0)
def s4(c):                                                                          # the right ledge cracks and breaks off: KRRK, sand
    crevasse(c, ledge='gone', crack=1.0); pile(c, broke=False, rot=-.07, dy=10); c.save(); c.rectangle(640, GL + 280, 100, 100); c.clip(); P1.crevasse(c); c.restore(); foot(c, 1)
    c.save(); c.translate(690, GL + 460); c.rotate(.8); c.translate(-680, -GL - 326)
    c.move_to(*LEDGE[0]); [c.line_to(*p) for p in LEDGE[1:]]; c.close_path(); fs(c, hx('c29a62'), 6); c.restore()
    sand(c, 650, GL + 320, n=14, spread=50, fall=160)
    txt(c, 'KRRK', 860, GL + 330, 52, WHITE, lw=0)
def s5(c):                                                                          # FAIL turns edge-down and slips through
    crevasse(c, ledge='gone', crack=1.0)
    pile(c, broke=False, rest=False, fail_rot=1.25, fail_drop=150)
    c.save(); c.translate(0, 70); pile(c, broke=False, rot=-.16, dy=20, rest=True, fail_rot=99) if False else None; c.restore()
    for w, x, y, s_, ro in (('OOPS', 500, GL + 250, .26, .7), ('NOPE', 660, GL + 240, .26, -.6)): rock(c, x, y, s_, w, rot=ro)
    w, x, y, sx, sy, r = REJ; slab(c, x - 8, y + 60, sx, sy, w, -.25)
    for d, ro in zip(DECKS[1:], (.4,)): slab(c, d[1] - 30, d[2] + 40, *d[3:5], d[0], ro)
    sand(c, 600, GL + 120, n=12, spread=200, fall=200, a=.7); foot(c, 1)
def s6(c):                                                                          # gone: his foot over nothing
    crevasse(c, ledge='gone', crack=1.0)
    for w, x, y, sx, sy, ro in (('FAIL', 576, GL + 560, 1.02, .66, 1.3), ('REJECTED', 560, GL + 440, 1.08, .52, -.9)): slab(c, x, y, sx, sy, w, ro)
    slab(c, 600, GL + 330, .64, .42, 'FIRED', .9)
    for xx in (520, 580, 640): c.move_to(xx, GL + 120); c.line_to(xx, GL + 240); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(6); c.stroke()
    for k in range(6): ell(c, 410 + k * 62, GL + 14 + (k % 2) * 10, 32, 18); c.set_source_rgba(*hx('e9c98f'), .85); c.fill()
    foot(c, 1)

CAP = [('1  0.0 s', 'BROKE istrauktas. Nieko. (atrama - sviesi)'), ('2  0.7 s', 'Hoody uzlipa: kruva pasvyra'), ('3  0.9 s', 'vienas akmenukas: tik'),
       ('4  1.1 s', 'desine atrama luzta: KRRK'), ('5  1.3 s', 'FAIL briauna zemyn, praslysta'), ('6  1.6 s', 'viskas nukrito, koja ore')]
if __name__ == '__main__':
    y0, y1 = GL - 330, GL + 640; ph = y1 - y0; k = .5; tw = int(W * k)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * 3 + 40, (int(ph * k) + 110) * 2 + 10); c = cairo.Context(S); c.set_source_rgb(.16, .16, .16); c.paint()
    for i, fn in enumerate((s1, s2, s3, s4, s5, s6)):
        Pn = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); pc = cairo.Context(Pn); F4.backdrop(pc); fn(pc)
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (int(ph * k) + 110)
        c.save(); c.rectangle(x, y, tw, int(ph * k)); c.clip(); c.translate(x, y); c.scale(k, k); c.translate(0, -y0); c.set_source_surface(Pn, 0, 0); c.paint(); c.restore()
        for j, t in enumerate(CAP[i]): txt(c, t, x + tw / 2, y + int(ph * k) + 30 + j * 38, 28, WHITE, lw=0)
    S.write_to_png(os.path.join(HERE, 'pit_v2.png')); print('ok')
