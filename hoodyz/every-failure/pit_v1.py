"""Every Failure - the pit's logic, one sheet for approval (28 Nov; Tomas: "the hole is not believable, FAIL hangs in the air").
One physical rule for the whole film: the crevasse NARROWS downward; FAIL is wider than the crevasse at that depth, so it drops in
and jams like a cork (corners bitten into the walls); every other stone lies on it; pull one top stone, step on the hole, the pile
shifts and the cork slides out - everything goes. Three states side by side. Writes pit_v1.png. Nothing else is touched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4
from keyposes import slab
from frame0 import W, H, GL, rock, INK, WHITE, hx, ell, fs, txt

L = [(380, GL), (402, GL + 90), (426, GL + 200), (470, GL + 300), (492, GL + 430), (520, H + 10)]      # left wall, leaning in; a ledge near GL+250
Rr = [(760, GL), (740, GL + 100), (716, GL + 200), (672, GL + 300), (652, GL + 430), (622, H + 10)]
def wall_x(side, y):
    P = L if side < 0 else Rr
    for a, b in zip(P, P[1:]):
        if a[1] <= y <= b[1]: return a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])
    return P[-1][0]

def crevasse(c):
    c.move_to(*L[0]); [c.line_to(*p) for p in L[1:]]; [c.line_to(*p) for p in reversed(Rr)]; c.close_path()
    g = cairo.LinearGradient(0, GL, 0, H); g.add_color_stop_rgb(0, *hx('5a3a26')); g.add_color_stop_rgb(.4, *hx('2a1a12')); g.add_color_stop_rgb(1, *hx('0a0706'))
    c.set_source(g); c.fill()
    for P, q in ((L, 1), (Rr, -1)):                                                 # the two wall faces we see into: lit bands that follow the lean
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]
        for p in reversed(P): c.line_to(p[0] + q * 40, p[1] + 26)
        c.close_path(); c.set_source_rgb(*(hx('b98a52') if q > 0 else hx('8f6338'))); c.fill()
        for k in range(1, 6):
            y = GL + k * 100; x = wall_x(-q, y); c.move_to(x + q * 5, y); c.line_to(x + q * 36, y + 16); c.set_source_rgb(*hx('7a5530')); c.set_line_width(5); c.stroke()
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for q, x0 in ((1, 380), (-1, 760)):                                             # broken lips: the edge is not a ruler line
        for i, (dx, r) in enumerate(((-34, 15), (-70, 10), (-12, 9))): ell(c, x0 - q * dx * -1 * 0 + (-q) * abs(dx), GL - r * .5, r, r * .7); fs(c, hx('d8ad72'), 4)

def bite(c, x, y, sx, sy, k=1.0):
    """Where a stone's corners dig into the walls: cracks and chips."""
    for q in (-1, 1):
        cx = x + q * 150 * sx
        for dx, dy in ((26, -34), (34, 4), (22, 34)):
            c.move_to(cx - q * 4, y + dy * .4); c.line_to(cx + q * dx * k, y + dy); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        for dx, dy, r in ((6, -sy * 78, 13), (10, sy * 70, 11), (-14, sy * 96, 8)): ell(c, cx + q * dx, y + dy, r, r * .75); fs(c, hx('8c8c88'), 4)

FAILS = ('FAIL', 573, GL + 262, 1.02, .66, .03)       # 306 wide where the crevasse is ~270: it cannot pass
REJ = ('REJECTED', 572, GL + 142, 1.08, .52, -.03)
DECKS = [('BROKE', 478, GL + 36, .64, .42, 0), ('FIRED', 668, GL + 36, .64, .42, 0)]
SM = [('NO', 440, GL + 96, .3), ('LATE', 706, GL + 100, .3), ('OOPS', 470, GL + 204, .26), ('NOPE', 676, GL + 206, .26)]

def state1(c):
    w, x, y, sx, sy, r = FAILS
    slab(c, x, y, sx, sy, w, r); bite(c, x, y, sx, sy)
    for q in (-1, 1):                                                                # the drop it just made
        for k in range(2): c.move_to(x + q * (70 + k * 50), y - 130); c.line_to(x + q * (70 + k * 50), y - 230 - k * 30); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(6); c.stroke()
    for k in range(5): ell(c, x - 130 + k * 65, y - 66 - (k % 2) * 12, 30, 17); c.set_source_rgba(*hx('e9c98f'), .85); c.fill()
    txt(c, 'KRRK!', 250, GL + 250, 60, WHITE, lw=0)

def state2(c):
    w, x, y, sx, sy, r = FAILS; slab(c, x, y, sx, sy, w, r); bite(c, x, y, sx, sy)
    for w, x, y, s_ in SM[2:]: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    w, x, y, sx, sy, r = REJ; slab(c, x, y, sx, sy, w, r)
    for w, x, y, s_ in SM[:2]: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    for w, x, y, sx, sy, r in DECKS: slab(c, x, y, sx, sy, w, r)

def state3(c):
    w, x, y, sx, sy, r = FAILS; d = 210                                              # the cork has slid: scrape marks where it was
    for q in (-1, 1):
        for k in range(3): xx = wall_x(q, y + k * 60) - q * 8; c.move_to(xx, y - 30 + k * 60); c.line_to(wall_x(q, y + 70 + k * 60) - q * 8, y + 40 + k * 60); c.set_source_rgb(*hx('e9c98f')); c.set_line_width(9); c.stroke()
    slab(c, x + 6, y + d, sx * .86, sy, w, .32)
    for w_, x_, y_, s_, ro in (('OOPS', 500, GL + 330, .26, .9), ('NOPE', 650, GL + 300, .26, -.7)): rock(c, x_, y_, s_, w_, rot=ro)
    w, x, y, sx, sy, r = REJ; slab(c, x - 10, y + 120, sx * .92, sy, w, -.42)
    w, x, y, sx, sy, r = DECKS[1]; slab(c, x - 60, y + 90, sx, sy, w, .75)
    for xx, yy in ((470, GL + 60), (560, GL + 40), (650, GL + 70), (520, GL + 200), (620, GL + 220)):
        c.move_to(xx, yy); c.line_to(xx, yy + 90); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(6); c.stroke()
    for k in range(6): ell(c, 410 + k * 62, GL + 14 + (k % 2) * 10, 32, 18); c.set_source_rgba(*hx('e9c98f'), .85); c.fill()
    slab(c, 250, GL - 150, .64, .42, 'BROKE', .08)                                   # the one that was taken out
    c.move_to(330, GL - 110); c.curve_to(400, GL - 80, 440, GL - 40, 470, GL + 10); c.set_source_rgb(*INK); c.set_line_width(6); c.set_dash([16, 12]); c.stroke(); c.set_dash([])

CAP = [('1. FAIL platesnis uz plysi:', 'ikrenta ir uzstringa kaip kamstis'), ('2. Visi kiti gula ant jo', 'iki pat krasto: tiltas'), ('3. Istraukus BROKE kruva pajuda,', 'kamstis isslysta - viskas krenta')]
if __name__ == '__main__':
    y0, y1 = GL - 330, H - 60; ph = y1 - y0; k = .62
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, int(W * k) * 3 + 40, int(ph * k) + 150); c = cairo.Context(S); c.set_source_rgb(.16, .16, .16); c.paint()
    for i, fn in enumerate((state1, state2, state3)):
        P = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); pc = cairo.Context(P)
        F4.backdrop(pc); crevasse(pc); fn(pc)
        x = 10 + i * (int(W * k) + 10)
        c.save(); c.rectangle(x, 10, int(W * k), int(ph * k)); c.clip(); c.translate(x, 10); c.scale(k, k); c.translate(0, -y0); c.set_source_surface(P, 0, 0); c.paint(); c.restore()
        for j, t in enumerate(CAP[i]): txt(c, t, x + W * k / 2, int(ph * k) + 50 + j * 44, 32, WHITE, lw=0)
    S.write_to_png(os.path.join(HERE, 'pit_v1.png')); print('ok')
