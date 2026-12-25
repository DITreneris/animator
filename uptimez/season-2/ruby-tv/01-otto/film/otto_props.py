"""Ruby TV 1, Dr. Otto: the three props the libraries do not have (searched 24 Dec: none in the dentist pack, the gag library or the episodes).
coffin (closed, front on), glass (the lens cracks; the picture itself breaks along the shards), slab (a piece of the surgery's ceiling, the hole it leaves, its two halves).
python3 otto_props.py <season-2> <uptimez repo> <work dir>   -> <work dir>/Ruby_TV_1_Otto_props.png"""
import sys, os
HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE_, '..', '..', '02-suzan', 'film')]
from ruby_tv_1_2_boards_v5 import *
import random
WOOD, WOODL, WOODD = (.47, .27, .16), (.60, .37, .22), (.33, .18, .11)


def poly(c, P, fill, lw=9, line=INK):
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*fill); c.fill_preserve() if lw else c.fill()
    if lw: c.set_line_join(1); c.set_source_rgb(*line); c.set_line_width(lw); c.stroke()


def rose(c, x, y, r):
    c.arc(x, y, r, 0, 7); c.set_source_rgb(.98, .96, .92); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for k, a in ((.66, .4), (.36, 2.6)): c.arc(x, y, r * k, a, a + 4.2); c.set_source_rgb(.72, .64, .58); c.set_line_width(4.5); c.stroke()


def flowers(c, x, y, k=1.):
    """a spray laid by hand: no two heads alike, heavier on one side."""
    for dx, dy, a, l in ((-232, 2, -1.35, 1.2), (-190, -34, -.95, 1.), (-120, -70, -.5, 1.1), (-30, -92, -.12, .9), (62, -78, .35, 1.25), (140, -44, .8, .9), (196, -8, 1.25, 1.15), (250, 14, 1.5, .8)): c.save(); c.translate(x + dx * k, y + dy * k); c.rotate(a); c.scale(k * l, k * l); c.move_to(0, 30); c.curve_to(-26, 4, -14, -34, 0, -52); c.curve_to(14, -34, 26, 4, 0, 30); c.set_source_rgb(.30, .50, .30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
    for dx, dy, r in ((-172, -2, 30), (128, -26, 34), (-52, -66, 38), (-116, -34, 46), (52, -52, 50), (182, 0, 26), (-34, -4, 44), (88, 0, 36)): rose(c, x + dx * k, y + dy * k, r * k)


def tooth(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-30, -26); c.curve_to(-20, -44, -8, -30, 0, -30); c.curve_to(8, -30, 20, -44, 30, -26); c.curve_to(40, 0, 22, 14, 20, 40); c.curve_to(16, 54, 8, 40, 0, 16); c.curve_to(-8, 40, -16, 54, -20, 40); c.curve_to(-22, 14, -40, 0, -30, -26); c.close_path(); c.set_source_rgb(1, .99, .94); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()


def coffin2(c, y=1030):
    """front on, 1000 wide, its lid's top at y. Plain wood, steep sides, one big badge (Tomas's audit, 24 Dec); it stands on black cloth down to the floor."""
    poly(c, [(20, y + 340), (1060, y + 340), (1100, H + 20), (-20, H + 20)], (.17, .16, .19))
    for x0, x1, w in ((120, 60, 26), (250, 215, 16), (400, 395, 30), (560, 572, 18), (700, 735, 28), (850, 910, 18), (965, 1035, 26)): poly(c, [(x0, y + 372), (x1 - w, H + 20), (x1 + w, H + 20)], (.235, .22, .26), 0)
    poly(c, [(10, y + 340), (1070, y + 340), (1070, y + 372), (10, y + 372)], (.25, .23, .28))
    poly(c, [(62, y + 118), (1018, y + 118), (918, y + 346), (162, y + 346)], WOOD)
    poly(c, [(128, y + 150), (952, y + 150), (892, y + 316), (188, y + 316)], WOODD, 0); poly(c, [(150, y + 164), (930, y + 164), (880, y + 304), (200, y + 304)], WOOD, 0)
    poly(c, [(170, y), (910, y), (1018, y + 74), (62, y + 74)], WOODL); poly(c, [(212, y + 16), (868, y + 16), (926, y + 56), (154, y + 56)], (.68, .44, .27), 0)
    poly(c, [(40, y + 74), (1040, y + 74), (1040, y + 118), (40, y + 118)], WOOD); c.rectangle(50, y + 80, 980, 9); c.set_source_rgb(*WOODL); c.fill()
    for x0, x1 in ((222, 416), (664, 858)):                                              # the rails the bearers hold
        for x in (x0 + 26, x1 - 26): poly(c, [(x - 15, y + 184), (x + 15, y + 184), (x + 11, y + 234), (x - 11, y + 234)], GOLD, 5)
        c.set_line_cap(1); c.move_to(x0, y + 238); c.line_to(x1, y + 238); c.set_source_rgb(*INK); c.set_line_width(31); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(19); c.stroke()
    c.arc(540, y + 220, 82, 0, 7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.arc(540, y + 220, 66, 0, 7); c.set_source_rgb(.98, .90, .62); c.set_line_width(4); c.stroke(); tooth(c, 540, y + 216, 1.12)


# the lens, drawn by hand round the hit (0, 0): one crushed chip, three closed shards, five long cracks, two forks. Nothing white in the middle: white there read as a magic star
CHIP = [(-38, -22), (12, -46), (46, -8), (22, 40), (-28, 34)]
ARMS = [[(12, -46), (34, -158), (-4, -290), (58, -452), (36, -700)], [(46, -8), (176, -78), (292, -126), (470, -92)], [(22, 40), (92, 188), (58, 346), (128, 560)], [(-28, 34), (-128, 126), (-206, 262), (-330, 340), (-404, 540)], [(-38, -22), (-168, -14), (-318, 42), (-486, 16), (-800, 104)]]
FORK = [[(-4, -290), (-96, -392), (-116, -520)], [(92, 188), (214, 288), (420, 312)]]
SHARD = [([(12, -46), (34, -158), (176, -78), (46, -8)], (5, -4), 34), ([(22, 40), (92, 188), (-128, 126), (-28, 34)], (-3, 6), -30), ([(-28, 34), (-128, 126), (-168, -14), (-38, -22)], (-6, -3), 22), (CHIP, (3, 3), -70)]


def glass2(im, x=735, y=935, s=1., stage=3):
    """a broken lens: stage 1 the chip and its shards, 2 the cracks half way, 3 whole. x, y are the frame's own: it never follows Ruby. Each shard shows the picture shifted 4-7 px."""
    top = (0, 300, 2000)[stage - 1]; mx = np.tile(np.arange(W, dtype=np.float32), (H, 1)); my = np.tile(np.arange(H, dtype=np.float32)[:, None], (1, W)); lit = np.zeros((H, W), np.int16); at = lambda p: (x + p[0] * s, y + p[1] * s)
    for P, (dx, dy), l in SHARD: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([at(p) for p in P])], 1); m = m > 0; mx[m] += dx; my[m] += dy; lit[m] = l
    o = cv2.remap(im[..., :3], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o = np.clip(o.astype(np.int16) + lit[..., None], 0, 255).astype(np.uint8)
    def f(c):
        c.set_line_join(0); c.set_line_cap(0)
        def line(P, w, close=False):
            for d, col, k in ((0, (.10, .08, .12, .8), 1.75), (0, (1, 1, 1, .97), 1.)):
                c.new_path(); [c.line_to(at(p)[0] + d, at(p)[1] + d) for p in P]; c.close_path() if close else None; c.set_source_rgba(*col); c.set_line_width(w * k); c.stroke()
        poly(c, [at(q) for q in CHIP], (.10, .08, .10), 0)                                   # the chip is gone: a dark hole says where it hit
        for P in ARMS + FORK:
            Q = [P[0]]
            for a, b in zip(P, P[1:]):
                ra, rb = math.hypot(*a), math.hypot(*b)
                if ra >= top: break
                t = min(1, (top - ra) / max(1, rb - ra)); Q.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            for i in range(len(Q) - 1): line(Q[i:i + 2], max(6., 14.5 - 2.6 * i))
        for P, _, _ in SHARD: line(P, 10.5, True)
    return ink(o, f)[..., :3]


# the slab: a broken board of ceiling. The painted face (the ceiling's own grey) looks down at us; the broken edge shows the plaster and the wooden laths
EDGE = [(-292, -40), (-214, -104), (-30, -92), (16, -120), (214, -98), (300, -28), (236, 8), (262, 84), (70, 74), (34, 108), (-150, 88), (-196, 52), (-262, 60)]
SPLIT = [(-30, -92), (-8, -40), (-62, -8), (-26, 34), (-52, 60), (34, 108)]
FACE, PLAS = (.80, .80, .81), (.97, .96, .93)


def slabs(which='whole'):
    if which == 'whole': return EDGE
    i, j = EDGE.index(SPLIT[0]), EDGE.index(SPLIT[-1]); return (EDGE[:i + 1] + SPLIT[1:-1] + EDGE[j:]) if which == 'L' else (EDGE[i:j + 1] + SPLIT[1:-1][::-1])


def slab2(c, x, y, k=1., rot=0., which='whole', crack_=False, thick=62):
    P = slabs(which); cx = {'whole': 0, 'L': -140, 'R': 130}[which]; ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot)); T = lambda p, d=0: (x + k * ((p[0] - cx) * ca - p[1] * sa), y + k * ((p[0] - cx) * sa + p[1] * ca) - d * k); n = len(P); lw = 9 * k + 1
    top, bot = [T(p, thick) for p in P], [T(p) for p in P]; seen = [i for i in range(n) if bot[i][0] < bot[(i + 1) % n][0]]
    for i in seen:                                                                       # laths stick out of the broken back edge
        a, b = P[i], P[(i + 1) % n]
        if math.dist(a, b) > 120:
            for t, l in ((.3, 34), (.68, 22)): p = T((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), thick * .5); poly(c, [(p[0] - 13 * k, p[1]), (p[0] - 10 * k, p[1] - (thick * .5 + l) * k), (p[0] + 4 * k, p[1] - (thick * .5 + l - 12) * k), (p[0] + 14 * k, p[1] - (thick * .5 + l + 4) * k), (p[0] + 13 * k, p[1])], WOODL, 6 * k + 1)
    Q = [np.array([bot[i], bot[(i + 1) % n], top[(i + 1) % n], top[i]]) for i in range(n)]
    for z, col in ((lw * 2, INK), (0, PLAS)):
        for p in Q + [np.array(top)]: c.new_path(); [c.line_to(*v) for v in p]; c.close_path(); c.set_line_join(1); c.set_source_rgb(*col); c.set_line_width(z or 1.5); c.fill_preserve(); c.stroke()
    for i in seen: a, b = [T(p, thick * .42) for p in (P[i], P[(i + 1) % n])]; c.move_to(*a); c.line_to(*b); c.set_source_rgb(.74, .70, .66); c.set_line_width(5 * k + 1); c.stroke()
    c.new_path(); [c.line_to(*p) for p in bot]; c.close_path(); c.set_line_join(1); c.set_source_rgb(*FACE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if crack_: c.new_path(); [c.line_to(*T(p)) for p in SPLIT]; c.set_source_rgb(*INK); c.set_line_width(9 * k); c.stroke()


def hole(c, x=545, y=345, k=1.):
    """the hole in the ceiling's own plane: wider towards us (up the frame), narrower away; past its far edge we see the thickness of the ceiling, above that the dark and two beams."""
    G = lambda p, d=0: (x + p[0] * k * (1 - .0026 * p[1]), y + p[1] * k * .62 - d); P = [G(p) for p in EDGE]; c.save(); c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.clip(); c.set_source_rgb(.13, .11, .13); c.paint()
    for a in (-150, 40): poly(c, [G((a, -130)), G((a + 62, -130)), G((a + 62, 130)), G((a, 130))], WOODD, 6)
    n = len(P)
    for i in range(n):
        a, b = EDGE[i], EDGE[(i + 1) % n]
        if a[0] > b[0]: poly(c, [G(a), G(b), G(b, 26 * k), G(a, 26 * k)], PLAS, 5)
    c.restore(); c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_line_join(0); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for Z in (((-292, -40), (-372, -66), (-420, -30)), ((300, -28), (384, -8), (430, -44)), ((262, 84), (330, 132), (322, 168)), ((-150, 88), (-196, 142), (-262, 156))): c.new_path(); [c.line_to(*G(p)) for p in Z]; c.set_line_width(5.5); c.stroke()


def dust(c, x, y, k=1., side=1, grow=1.):
    """thrown dust, not wool: flat fans that shoot out sideways, thin at the hit, ragged at the end; no outline, two tones."""
    for a, l, w, col in ((-.42, 250, 62, (.80, .78, .75, .75)), (.02, 310, 78, (.88, .86, .83, .85)), (.40, 230, 56, (.80, .78, .75, .75)), (-.18, 220, 46, (.97, .96, .93, .95)), (.2, 200, 40, (.97, .96, .93, .95))):
        l *= grow; c.save(); c.translate(x, y); c.scale(side * k, k); c.rotate(a); c.move_to(0, 0); c.curve_to(l * .4, -w * .4, l * .7, -w * .75, l * .9, -w * .7); c.line_to(l * .84, -w * .3); c.line_to(l * 1.04, -w * .16); c.line_to(l * .9, w * .16); c.line_to(l * .98, w * .55); c.curve_to(l * .7, w * .6, l * .4, w * .35, 0, 0); c.set_source_rgba(*col); c.fill(); c.restore()


def crumbs(c, pts):
    for x, y, r, a in pts: poly(c, [(x + r * q * math.cos(a + t), y + r * q * math.sin(a + t) * .8) for t, q in ((0, 1.1), (1.3, .8), (2.2, 1.15), (3.7, .85), (4.6, 1.1))], FACE if r > 24 else PLAS, 6 if r > 20 else 4.5)


def layer(r, k, cx, over): return cv2.warpAffine(r, np.float32([[k, 0, cx - r.shape[1] * k / 2], [0, k, H + over - r.shape[0] * k]]), (W, H), flags=cv2.INTER_CUBIC)


def otto_hit(sq=1., sink=0., shut=0, tilt_=0., up=0):
    """Otto from the shoulders; the head is its own layer: squashed (sq), pushed down into the collar (sink), eyes squeezed (shut). The grin never changes: that is the joke."""
    L = layer(otto(1), 2.38, 545, 110); N = 1121
    if shut or up:
        sk = [v / 255 for v in L[905, 440, 2::-1]]
        def f(c):
            for x, d in ((448, 1), (633, -1)):
                if up: c.arc(x, 818, 49, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(x, 793, 23, 0, 7); c.set_source_rgb(*INK); c.fill(); continue
                c.arc(x, 818, 64, 0, 7); c.set_source_rgb(*sk); c.fill(); c.move_to(x - 40 * d, 782); c.line_to(x + 36 * d, 818); c.line_to(x - 40 * d, 854); c.set_line_join(1); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
        L = np.dstack([ink(L[..., :3].copy(), f)[..., :3], L[..., 3]])
    MK = np.int32([(0, 0), (W, 0), (W, 1010), (738, 1010), (706, N), (381, N), (346, 1010), (0, 1010)]); k_ = np.zeros((H, W), np.uint8); cv2.fillPoly(k_, [MK], 1); body, hd = L.copy(), L.copy(); hd[k_ == 0] = 0; body[cv2.dilate(k_, np.ones((15, 15), np.uint8)) > 0] = 0; blue = [v / 255 for v in L[1150, 440, 2::-1]]
    def under(c):                                                                        # the neck and the collar behind the mask, for when the head lifts
        poly(c, [(352, 1080), (440, 1046), (655, 1046), (735, 1080), (712, N + 16), (376, N + 16)], blue, 0); poly(c, [(462, 1040), (628, 1040), (602, N + 16), (486, N + 16)], [v / 255 for v in L[905, 440, 2::-1]], 0)
        for a, b in (((352, 1080), (440, 1046)), ((735, 1080), (655, 1046)), ((462, 1040), (486, N + 16)), ((628, 1040), (602, N + 16))): c.move_to(*a); c.line_to(*b); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    z_ = np.zeros((H, W, 4), np.uint8); s_ = cairo.ImageSurface.create_for_data(z_, cairo.FORMAT_ARGB32, W, H); under(cairo.Context(s_)); s_.flush(); m = (z_[..., 3] > 250) & (body[..., 3] < 250); body[m] = z_[m]
    kx = 1 / math.sqrt(sq); M = np.float32([[kx, 0, 549 * (1 - kx)], [0, sq, N * (1 - sq) + sink]])
    if tilt_: Rm = np.vstack([cv2.getRotationMatrix2D((549, N), tilt_, 1), [0, 0, 1]]); M = (Rm @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
    return body, cv2.warpAffine(hd, M, (W, H), flags=cv2.INTER_CUBIC)


def over_(im, q): a = cv2.merge([q[..., 3]] * 3); return cv2.add(cv2.multiply(q[..., :3], a, scale=1 / 255), cv2.multiply(im[..., :3], 255 - a, scale=1 / 255))


def rush(c, x0, x1, y, l):
    for i, x in enumerate(np.linspace(x0, x1, 5)): c.move_to(x, y + (i % 2) * 22); c.line_to(x, y + l * (.7 + .3 * (i % 2))); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke()


def ceiling(step):
    """the slab gag's five keys: fall, contact, smash, crumble, smile."""
    im = ink(SUR, lambda c: hole(c))[..., :3]; sq, sink, shut, t = dict(fall=(1, 0, 0, 0), contact=(.94, 14, 0, 0), smash=(.70, 62, 1, 0), crumble=(1.07, -14, 1, 5), smile=(1, 0, 0, 0))[step]; b, h_ = otto_hit(sq, sink, shut, t, step == 'fall')
    im = over_(over_(im, b), h_); head_y = 1118 - (1118 - 505) * sq + sink
    def f(c):
        if step == 'fall': slab2(c, 545, 428, .84, -9); rush(c, 390, 700, 262, 44); crumbs(c, ((230, 420, 15, .3), (880, 380, 18, 1.)))
        if step == 'contact': slab2(c, 545, head_y - 2, .92, 3); crumbs(c, ((200, 460, 16, .3), (905, 500, 19, 1.)))
        if step == 'smash':
            dust(c, 330, head_y + 60, 1., -1, .8); dust(c, 770, head_y + 60, 1., 1, .8); slab2(c, 330, head_y + 6, .95, -17, 'L'); slab2(c, 742, head_y - 2, .95, 15, 'R')
            for a in (3.5, 3.95, 4.45, 4.98, 5.45, 5.9): c.move_to(545 + 330 * math.cos(a), head_y - 20 + 215 * math.sin(a)); c.line_to(545 + 420 * math.cos(a), head_y - 20 + 290 * math.sin(a)); c.set_source_rgb(*INK); c.set_line_width(13); c.set_line_cap(1); c.stroke()
        if step == 'crumble':
            dust(c, 330, 560, 1.1, -1); dust(c, 770, 540, 1.05, 1); slab2(c, 178, 640, .74, -58, 'L'); slab2(c, 930, 500, .6, 48, 'R'); crumbs(c, ((400, 380, 34, .5), (668, 330, 26, 2.), (300, 420, 16, 1.), (790, 390, 20, .2), (95, 860, 28, 1.4), (985, 800, 30, .8), (540, 420, 14, 1.)))
        if step == 'smile': crumbs(c, ((470, 512, 30, .6), (536, 500, 20, 1.9), (628, 520, 24, .2), (250, 1236, 22, .4), (292, 1226, 13, 1.), (835, 1232, 19, 2.)))
    im = ink(im, f)[..., :3]; return ting(im, 684, 907, 90)[..., :3] if step == 'smile' else im


def clean(r):
    """Benny's cell keeps shreds of its grey-blue sheet round the outline: they go, also between the arm and the head. His sweat drops stay (small, inside)."""
    p = r[..., :3].astype(int); m = ((p[..., 0] - p[..., 2] > 3) & (p.sum(2) > 420) & (r[..., 3] > 0)).astype(np.uint8); out_ = cv2.dilate((r[..., 3] < 20).astype(np.uint8), np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); a = r[..., 3].copy()
    for i in range(1, n):
        if st[i, 4] > 260 or out_[lab == i].any(): a[lab == i] = 0
    ink_ = p.sum(2) < 330
    for _ in range(3): e = cv2.dilate((a < 20).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; a[e & ~ink_ & (p.sum(2) > 480) & (np.abs(p[..., 0] - p[..., 2]) < 26)] = 0
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); return np.dstack([r[..., :3], cv2.GaussianBlur(a, (3, 3), 0)])
