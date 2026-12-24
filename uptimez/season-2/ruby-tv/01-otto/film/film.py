"""Ruby TV 1, Dr. Otto: the smile that won't turn off. About 21 s, a loop.
python3 film.py <season-2> <uptimez repo> <work dir> [stills t1 t2 ... | sound | i n]"""
import subprocess, scipy.signal as sg
from moves import *
D_ = OUT + '/'; T = lambda x, y: np.float32([[1, 0, x], [0, 1, y]])


def cairo_layer(f):
    """what f draws, on clear ground, as a straight RGBA picture."""
    b = np.zeros((H, W, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H); f(cairo.Context(s)); s.flush(); a = b[..., 3:].astype(np.float32); return np.dstack([np.clip(b[..., :3] * 255. / np.maximum(a, 1), 0, 255).astype(np.uint8), b[..., 3]])
def peel(r, n=4):
    """the pale fringe outside the ink line goes; what the picture's own lower and side borders cut stays."""
    p = r[..., :3].astype(int); a = r[..., 3].copy(); lt = p.sum(2) > 300
    for _ in range(n): e = cv2.dilate((a < 40).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; a[e & lt] = 0
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); return np.dstack([r[..., :3], cv2.GaussianBlur(a, (3, 3), 0)])
_otto = otto
def otto(n):
    """his cell without the pale fringe and without the sheet's grey between the arm and the coat."""
    r = peel(_otto(n)); q = r[..., :3].astype(int); m = ((q.max(2) - q.min(2) < 26) & (q.mean(2) > 190) & (q.mean(2) < 238)).astype(np.uint8); m[:int(r.shape[0] * .55)] = 0; k, lab, z, _ = cv2.connectedComponentsWithStats(m)
    for i in range(1, k):
        if z[i, 4] > 40: r[..., 3][cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0
    return r
import otto_props; otto_props.otto = otto
def warpfig(q, w): return cv2.remap(q, w.x, w.y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def aff(q, M): return cv2.warpAffine(q, np.float32(M), (W, H), flags=cv2.INTER_LINEAR)
def rot(px, py, deg, dx=0, dy=0, sx=1., sy=1.):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return [[c * sx, -s * sy, px - c * sx * px + s * sy * py + dx], [s * sx, c * sy, py - s * sx * px - c * sy * py + dy]]
shake = lambda u, k=1.: (k * 14 * math.exp(-u * 11) * math.sin(u * 85), k * 16 * math.exp(-u * 11) * math.cos(u * 70)) if u >= 0 else (0, 0)
def star(im, x, y, s, u, life=.6): return sparkle.draw(im, x, y, s, clip01(u / life)) if 0 <= u < life else im
live_ = lambda im, on=True: lampb(head(np.ascontiguousarray(im[..., :3])), on)

# ---------------------------------------------------------------- Ruby, whole
full_ = lambda im: cv2.warpAffine(im, T(0, 236), (W, H), borderMode=cv2.BORDER_REPLICATE)[..., :3]
R24 = full_(lib('R24')); R1, R25, HU = full_(lib('R01')), full_(lib('R25')), full_(hurt()); LIP = Mouth(R1, (345, 733, 582, 853), (330, 745)); LIP24 = Mouth(R24, (345, 733, 582, 853), (330, 745)); LIPH = Mouth(HU, (292, 733, 640, 856), (330, 745))
GH = gauss(460, 560, 290, 290); G_EAR = gauss(738, 780, 26, 62); EY = [(367, 626), (554, 626)]; EYH = [(373, 619), (552, 619)]
def bulge(im, k, x=735, y=935, r=430.): X, Y = xx - x, yy - y; q = 1 - k * np.exp(-(X * X + Y * Y) / (2 * (r * .45) ** 2)); return cv2.remap(im, x + X * q, y + Y * q, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def brows(f, k):
    """R25's own brows as their own pieces, the inner ends pulled up and tight; the lids under them stay as drawn."""
    sk = [v / 255 for v in np.median(f[570:580, 455:468, :3].reshape(-1, 3), 0)[::-1]]
    def g(c):
        for d in (-1, 1):
            c.save(); c.translate(462, 0); c.scale(d, 1); c.rectangle(22, 492, 146, 58); c.set_source_rgb(*sk); c.fill(); c.move_to(156, 538 + 10 * k); c.curve_to(124, 520 + 3 * k, 74, 520 - 9 * k, 38, 524 - 14 * k); c.restore(); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    return ink(np.ascontiguousarray(f[..., :3]), g)[..., :3]
def ruby(im, lip, t, line=None, tt=0., wide=1., tall=None, worry=0., nod=0., tilt=0., ear=0., eyes=1., dart=0., grip=False, ey=EY, push=1.):
    code, jaw = line.at(tt) if line else ('', 1.); k, wd = OPEN[code]
    if grip and code: k = {'A': 1.06, 'E': 1., 'O': .9, 'U': .84, 'C': .92, 'F': .86, 'M': .8}[code]; wd = {'O': .95, 'U': .93}.get(code, 1.)      # through her teeth: the grin cannot close
    elif code: k = max(.24, k * (.72 + .33 * jaw))
    if tall is not None: k = tall
    f = lip.set(im, k, wd * wide) if lip and (code or wide != 1 or tall is not None) else im
    if eyes < .3: f = shut(f, ey, 60, 38, 8, (460, 560))
    w = Warp(); w.shift(0, nod, GH); w.turn(math.radians(tilt), 460, 900, GH); w.shift(ear, -abs(ear) * .15, G_EAR)
    if .3 <= eyes < 1: [w.squeeze(x, y - 46, y + 44, 84, eyes, anchor=.6, give=.2) for x, y in ey]
    if worry: f = brows(f, worry)
    if dart: [w.shift(dart, 0, gauss(x + 6, y + 4, 26, 24)) for x, y in ey]
    return cam(w.do(f), push, 460, 780)

# ---------------------------------------------------------------- Otto
def olay(n, k, cx, over=0): return layer(otto(n), k, cx, over)
O12, O9, O1 = olay(12, 2.35, 815, 0), olay(9, 2.52, 545, 90), olay(1, 2.52, 579, 90); RU4 = peel(rub("R04"), 2); RUL = cv2.warpAffine(RU4, np.float32([[.88, 0, 330 - RU4.shape[1] * .44], [0, .88, 330]]), (W, H), flags=cv2.INTER_AREA)
_o9 = over_(np.full((H, W, 3), 128, np.uint8), O9)
LIP4 = Mouth(RUL, (170, 728, 372, 842), (160, 740)); LIP9, LIP1 = Mouth(O9, (434, 822, 700, 948), (420, 820), 60), Mouth(O1, (434, 822, 700, 948), (420, 820), 60)
def two(t, line, tt):
    code, jaw = line.at(tt); k, wd = OPEN[code]; r = LIP4.set(RUL, max(.24, k * (.72 + .33 * jaw)) if code else 1., wd); e = lid(t, 1.75)
    if e < .3: r = np.dstack([shut(r[..., :3].copy(), [(202, 637), (354, 637)], 50, 32, 7, (278, 580)), r[..., 3]])
    g = gauss(275, 590, 250, 260); w = Warp(); w.shift(0, 7 * spring(t - .1, 2.4, 4) + 8 * spring(t - .62, 2.4, 4), g); w.turn(math.radians(3.2 * sm((t - .5) / .18) - 1.2 * sm((t - 1.6) / .3)), 278, 850, g); hand = gauss(700, 1010, 90, 90); w.turn(math.radians(-7 * spring(t - .5, 2.2, 3)), 470, 1180, hand)
    b = 1 + .045 * spring(t - .55, 2.6, 4); o = aff(O12, rot(815, 1920, 0, sx=2 - b, sy=b)); im = over_(over_(SUR, o), warpfig(r, w)); return cam(im, 1 + .03 * sm(t / 2.6), 640, 800)
MASKV = S2 + '/runway/reusable/otto-mask/otto_mask_full.webm'; TK = {}; PULL, SKIP, THUMB = .92, 1.65, 2.12
def take(i):
    """frame i of Otto's reusable mask clip (Runway, 24 Dec), read once."""
    if not TK:
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', MASKV, '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
        for n in range(82):
            b = p.stdout.read(W * H * 4)
            if n == 0 or n >= 19: TK[n] = np.frombuffer(b, np.uint8).reshape(H, W, 4)
        p.kill()
    return TK[i]
def one(t, line, tt):
    """the question hangs over a masked face: a blink, one brow up. Down comes the mask, the grin was there all along: 'I am.' The thumb."""
    n = 0 if t < PULL else min(41, 19 + int((t - PULL) * 30 + 1e-6)) if t < SKIP else min(80, 46 + int((t - SKIP) * 30 + 1e-6)); f = take(n); br = sm((t - .52) / .1) if n == 0 else 1 - sm((t - PULL) / .12); shut_ = lid(t, .28) < .5
    if (br > .01 or shut_) and n < 28:
        sk = [v / 255 for v in np.median(f[770:790, 535:546, :3].reshape(-1, 3), 0)[::-1]]
        def g(c):
            if shut_:
                for x in (448, 633): c.arc(x, 818, 67, 0, 7); c.set_source_rgb(*sk); c.fill(); c.arc(x, 800, 47, .25, math.pi - .25); c.set_source_rgb(*INK); c.set_line_width(14); c.set_line_cap(1); c.stroke()
            if br > .01: c.rectangle(566, 700, 146, 48); c.set_source_rgb(*sk); c.fill(); c.move_to(588, 727 + 8 * br); c.curve_to(615, 727 - 18 * br, 660, 727 - 24 * br, 690, 727 - 13 * br); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(31); c.stroke()
        q = np.dstack([ink(f[..., :3].copy(), g)[..., :3], f[..., 3]]); m = yy > 848 + 45 * ((xx - 541) / 189) ** 2 - 9; q[m] = f[m]; f = q
    u = tt - line.t0; hd = 2. * sm((t - .5) / .12) - 2. * sm((t - PULL) / .14); k = 1.0588 * (1 + .035 * spring(t - 1.52, 2.6, 5) + .05 * sm((u + .02) / .1) + .03 * spring(t - THUMB, 3, 5)); im = over_(SUR, aff(f, rot(541, 1121, hd, dx=20 - 14 * (n == 0), dy=-36, sx=k, sy=k)))
    return star(cam(im, 1 + .03 * t / 2.7, 545, 850), 716, 895, 105, t - THUMB - .1, .6)

# ---------------------------------------------------------------- the side effects
def fig(r, k, cx, top, deg=0): r = tilt(r, deg) if deg else r; return cv2.warpAffine(r, np.float32([[k, 0, cx - r.shape[1] * k / 2], [0, k, top]]), (W, H), flags=cv2.INTER_CUBIC)
be = lambda n: clean(nf("benny_09-16.jpg", n - 8)); MB, MF_ = fig(be(14), 1.55, 262, 560, 5), fig(peel(nf("flora_09-16.jpg", 6), 2), 1.75, 800, 520, -4)
GRASS = cairo_layer(lambda c: grass(c, 1200))
RAIN = cairo_layer(lambda c: ([(c.arc(540, 1120, 760 - i * 36, math.pi, 0), c.set_source_rgb(*k), c.set_line_width(37), c.stroke()) for i, k in enumerate(((.93, .3, .32), (1, .62, .25), (1, .88, .35), (.45, .78, .42), (.35, .6, .92), (.6, .42, .82)))], [B.cloud(c, x, y, z, (1, 1, 1)) for x, y, z in ((150, 1010, 2.6), (940, 1010, 2.6))]))
def heart(c, x, y, z): c.save(); c.translate(x, y); c.scale(z, z); c.move_to(0, 26); c.curve_to(-60, -14, -26, -58, 0, -24); c.curve_to(26, -58, 60, -14, 0, 26); c.set_source_rgb(1, .45, .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
BONK = .52
def meadow(t):
    """they lean in for the ad's hug: BONK. They beam on."""
    u = t - BONK; lean = sm(t / BONK) ** 2 if u < 0 else -.55 * math.exp(-u * 5) * math.cos(u * 11) + .35 * (1 - math.exp(-u * 5)); im = np.empty((H, W, 3), np.uint8); im[:] = (150, 214, 250)
    def rays(c):
        for i in range(18): a = i * math.pi / 9 + t * .22; c.move_to(540, 640); c.line_to(540 + 1800 * math.cos(a), 640 + 1800 * math.sin(a)); c.line_to(540 + 1800 * math.cos(a + .175), 640 + 1800 * math.sin(a + .175)); c.close_path(); c.set_source_rgba(1, .96, .72, .75); c.fill()
    im = over_(ink(im, rays), RAIN); im = over_(im, aff(MF_, rot(800, 1500, -10 * lean, dx=-6 * lean))); im = over_(im, aff(MB, rot(262, 1450, 11 * lean, dx=8 * lean))); im = over_(im, GRASS)
    def f(c):
        if 0 <= u < .34: burst(c, 545, 650, 90 + 120 * min(1, u / .08)); [(c.move_to(545 + 190 * math.cos(a), 650 + 190 * math.sin(a)), c.line_to(545 + (230 + 260 * u) * math.cos(a), 650 + (230 + 260 * u) * math.sin(a)), c.set_source_rgb(*INK), c.set_line_width(13), c.stroke()) for a in (4.0, 4.7, 5.4)]
        if u > .1:
            for i, (x, y, z) in enumerate(((120, 640, 1.1), (960, 600, 1.3), (850, 400, .9), (330, 420, 1.), (560, 360, 1.2))): v = u - .1 - i * .05; heart(c, x + 10 * math.sin(v * 7 + i), y - 150 * v, z * (1.2 * sm(v / .12) - .2 * sm((v - .1) / .1))) if v > 0 else None
    return cam(ink(im, f), 1.02, 540, 800, *shake(u, .7))
FBG = np.zeros((H, W, 3), np.uint8); FBG[:] = (104, 92, 88); FBG = ink(FBG, lambda c: [(c.rectangle(x, 238, 150, 924), c.set_source_rgb(.45, .47, .52), c.fill()) for x in (60, 470, 880)])
FB, FR, FC = fig(be(13), 1.55, 830, 560), fig(peel(cutout(hurt()), 2), .86, 340, 290), cairo_layer(lambda c: (coffin2(c, 1030), flowers(c, 700, 1040, .92)))
def gray(im, k): g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); return cv2.addWeighted(im, 1 - k, g, k, 0)
TG = .58
def funeral(t):
    """everybody weeps; her teeth go TING."""
    sob = abs(math.sin(t * 13)) * 9; im = over_(FBG, aff(FB, rot(830, 1300, 1.2 * math.sin(t * 6.5), dy=-sob))); w = Warp(); g = gauss(330, 560, 250, 250); w.turn(math.radians(-2.5 + 4.5 * sm((t - .42) / .14)), 340, 900, g); d = 9 * sm((t - .75) / .08) - 18 * sm((t - 1.05) / .08); [w.shift(d, 0, gauss(x, y, 24, 22)) for x, y in ((294, 614), (450, 614))]
    im = over_(over_(im, warpfig(FR, w)), FC)
    def tr(c):
        for i, (x, y) in enumerate(((775, 775), (895, 805))):
            for j in range(3): v = (t * 1.5 + j / 3 + i * .17) % 1; tears(c, ((x + (6 if i else -6) * v, y + 210 * v * v - sob),)) if v < .9 else None
    im = gray(ink(im, tr), .5); u = t - TG
    if 0 <= u < .5: fl = .55 * math.exp(-u * 9); m = np.exp(-((xx - 455) ** 2 + (yy - 775) ** 2) / (2 * 520. ** 2)) * fl; im = cv2.convertScaleAbs(im * (1 - m[..., None]) + np.float32((225, 250, 255)) * m[..., None])
    return star(cam(im, 1 + .04 * sm(t / 1.5), 540, 900), 452, 770, 135, u, .85)
HIT = .50
SURH = ink(SUR, lambda c: hole(c))[..., :3]
def piece(c, u, x, y, vx, vy, k, r0, vr, w): X, Y = x + vx * u, y + vy * u + 1500 * u * u; slab2(c, X, Y, k, r0 + vr * u, w) if Y < 2200 else None
_ob = {}
_r = np.random.default_rng(7); GRIT = [(float(x), float(d), float(v), float(q)) for x, d, v, q in zip(_r.uniform(250, 860, 70), _r.uniform(0, .75, 70), _r.uniform(0, 420, 70), _r.uniform(3, 9, 70))]
def ohit(*a):
    if a not in _ob: _ob[a] = otto_hit(*a)
    return _ob[a]
def rebound(c, v):
    """the right half hops off his head, lands on his shoulder, hops again and drops out."""
    a = .34
    if v < a: slab2(c, 742 + 150 * v / a, 620 + (-900 * v + 2647 * v * v), .86, 15 + 150 * v, 'R')
    elif v < a + .9: z = v - a; slab2(c, 892 + 330 * z, 1090 - 170 - 640 * z + 1900 * z * z, .74, 66 + 260 * z, 'R')
def ceil(t):
    """loose ceilings: crack, he looks up, it lands, his head goes down into the collar, up again, crumbs, TING. The grin holds."""
    u = t - HIT
    if t < .30:
        im = SUR.copy(); g = min(1, t / .16)
        def cr(c):
            for Z in (((545, 330), (430, 300), (330, 330), (240, 300)), ((545, 330), (640, 372), (760, 345), (870, 380)), ((545, 330), (560, 290), (640, 262))): n = max(2, round(len(Z) * g)); c.new_path(); [c.line_to(*p) for p in Z[:n]]; c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(1); c.stroke()
            for i, (x, v) in enumerate(((430, 0), (640, .04), (560, .08))): d = t - .05 - v; crumbs(c, ((x, 330 + 1500 * d * d, 12 + 2 * i, i),)) if d > 0 else None
        im = ink(im, cr); b, h_ = ohit(1., 0., 0, 0., t > .16); im = over_(over_(im, b), h_); return cam(im, 1.02, 545, 700, 3 * math.sin(t * 90), 0)
    sq, sink, sh, tl = 1., 0., 0, 0.
    if u >= 0:
        q = u / (2 / 30); p = u - .26
        if u < .26: sq, sink, sh = 1 - .30 * min(1, q), 62 * min(1, q), 1
        elif p < .42: j = 1 - math.exp(-p * 26); s_ = math.exp(-p * 5) * math.cos(p * 17); sq = round(1 - .30 * s_ * (1 if p < .02 else .55), 2); sink = round(62 * max(0, s_) * .4); sh = 1; tl = round(5 * sm(p / .1) * (1 - sm((p - .28) / .12)), 1)
    hy = 1121 - (1121 - 505) * sq + sink; b, h_ = ohit(sq, sink, sh, tl, 1 if u < 0 else 0); dip = 46 * math.exp(-max(0, u) * 9) * math.cos(max(0, u) * 19) if u >= 0 else 0; b = aff(b, rot(545, 1920, 0, dy=dip, sx=1 + dip / 1400, sy=1 - dip / 1400)); h_ = aff(h_, rot(545, 1100, 0, dy=dip)) if dip else h_; im = over_(over_(SURH, b), h_)      # the whole man gives, not only the head
    def f(c):
        if u >= 0:                                                                       # grit pours from the hole, each grain at its own speed
            for x, d, v, q in GRIT:
                z = u - d
                if z > 0: Y = 330 + v * z + 1300 * z * z; (c.arc(x + 20 * math.sin(x) * z, Y, q, 0, 7), c.set_source_rgba(.96, .95, .92, .9), c.fill()) if Y < 1900 else None
        if u < 0: y = 372 + (hy - 2 - 372) * ((t - .30) / (HIT - .30)) ** 2; slab2(c, 545, y, .84 + .08 * (y - 372) / 131, -9 + 12 * (t - .30) / .2); crumbs(c, ((230, y - 20, 15, .3), (880, y - 60, 18, 1.)))
        elif u < .26:
            a = 1 - math.exp(-u * 20); dust(c, 330, hy + 60, 1., -1, .3 + .8 * a); dust(c, 770, hy + 60, 1., 1, .3 + .8 * a); slab2(c, 330 - 26 * a, hy + 6, .95, -17 * a, 'L'); slab2(c, 742 + 26 * a, hy - 2, .95, 15 * a, 'R')
            if u < .16: [(c.move_to(545 + 330 * math.cos(a_), hy - 20 + 215 * math.sin(a_)), c.line_to(545 + (380 + 500 * u) * math.cos(a_), hy - 20 + (255 + 450 * u) * math.sin(a_)), c.set_source_rgb(*INK), c.set_line_width(13), c.set_line_cap(1), c.stroke()) for a_ in (3.5, 3.95, 4.45, 4.98, 5.45, 5.9)]
        else:
            v = u - .26; k = max(0, 1 - v / .42)
            if k > 0: c.push_group(); dust(c, 330, 560, 1.15, -1, .9 + .5 * v); dust(c, 770, 540, 1.1, 1, .9 + .5 * v); c.pop_group_to_source(); c.paint_with_alpha(k)
            piece(c, v, 300, 690, -760, -520, .9, -17, -190, 'L'); piece(c, v, 770, 680, 640, -760, .86, 15, 230, 'R') if v < .0 else rebound(c, v)
            for i, (x, vx, vy, r) in enumerate(((430, -160, -700, 32), (650, 150, -820, 26), (330, -330, -560, 18), (760, 330, -640, 20), (545, 20, -900, 15), (240, -260, -300, 26), (860, 260, -360, 28))): crumbs(c, ((x + vx * v, 560 + vy * v + 1500 * v * v, r, i + 6 * v),))
            if v > .45: crumbs(c, ((470, 512, 30, .6), (536, 500, 20, 1.9), (628, 520, 24, .2), (250, 1236, 22, .4), (292, 1226, 13, 1.), (835, 1232, 19, 2.)))
            z = v - .80
            if 0 < z: y = 300 + 1500 * z * z; b_ = z - .365; crumbs(c, ((560 if b_ < 0 else 560 + 330 * b_, y if b_ < 0 else 500 - 420 * b_ + 1500 * b_ * b_, 21, 1 + 5 * z),))                # one last crumb: tk
    im = ink(im, f); im = cam(im, 1.02, 545, 700, *(shake(u, 2.1) if u >= 0 else (0, 0))); return star(im, 690, 905, 125, t - 1.62, .7)
JAR = cv2.imread(S2 + "/location-pack/dentist/props/jar_half.png", -1); CB14, CB15, CO = fig(be(14), 2.45, 300, H - be(14).shape[0] * 2.45), fig(be(15), 2.45, 300, H - be(15).shape[0] * 2.45), olay(9, 2.2, 790, 0); CRK = .98
JARL = cv2.warpAffine(JAR, np.float32([[.55, 0, 640 - JAR.shape[1] * .275], [0, .55, 1010]]), (W, H), flags=cv2.INTER_AREA)
def counter(c):
    """the surgery's own worktop, close to us: the jar stands on it."""
    c.rectangle(-20, 1352, W + 40, 600); c.set_source_rgb(.13, .52, .50); c.fill(); c.rectangle(-20, 1352, W + 40, 26); c.set_source_rgb(.09, .40, .39); c.fill()
    for x in (330, 750): c.move_to(x, 1378); c.line_to(x, H); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.rectangle(-20, 1300, W + 40, 52); c.set_source_rgb(.93, .94, .93); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
COUNT = cairo_layer(counter); _j = np.nonzero(JARL[..., 3].max(1) > 60)[0][-1]; JARL = cv2.warpAffine(JARL, T(30, 1322 - _j), (W, H))
_t = np.nonzero(JARL[..., 3].max(1) > 60)[0][0]; LIDY = _t + 62; LID, GLASS = JARL.copy(), JARL.copy(); LID[LIDY:] = 0; GLASS[:LIDY] = 0
def sweet(c, x, y, k, a):
    """one of the jar's own sweets, big: a striped ball in a twist of paper."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k)
    for d in (-1, 1): poly(c, [(d * 34, 0), (d * 78, -34), (d * 70, -8), (d * 86, 6), (d * 72, 32)], (1, .55, .66), 7)
    c.arc(0, 0, 40, 0, 7); c.set_source_rgb(.93, .17, .28); c.fill_preserve(); c.save(); c.clip(); [(c.move_to(x_, -50), c.curve_to(x_ + 22, -16, x_ - 6, 16, x_ + 18, 50), c.set_source_rgb(1, .95, .93), c.set_line_width(12), c.stroke()) for x_ in (-34, -4, 26)]; c.restore(); c.arc(0, 0, 40, 0, 7); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.restore()
IN = .52; LAND = .52
def candy(t):
    """free candy: the lid lifts, a sweet hops into Benny's mouth; CRACK; his tooth comes out and lands on the counter. Otto beams."""
    u = t - CRK; ot = aff(CO, rot(790, 1920, 0, sx=1 - .03 * spring(u - .1, 2.6, 4), sy=1 + .05 * spring(u - .1, 2.6, 4))) if u > 0 else CO; im = over_(SUR, ot)
    if u < 0: z = max(0, t - IN); gulp = spring(z, 5, 9) if t > IN else 0; be_ = aff(CB14, rot(300, 1500, 1.8 * math.sin(z * 21) * (z > .06), dy=9 * abs(math.sin(z * 21)) + 16 * gulp))
    else: s_ = 1 + .10 * math.exp(-u * 9) * math.cos(u * 26); be_ = aff(CB15, rot(300, 1920, 0, sx=2 - s_, sy=s_))
    im = over_(over_(im, be_), COUNT); lift = sm((t - .05) / .1) * (1 - sm((t - .42) / .12)); im = over_(im, GLASS); im = over_(im, aff(LID, rot(590, LIDY, -38 * lift, dy=-16 * lift)))
    def f(c):
        if .10 < t < IN: q = (t - .10) / (IN - .10); sweet(c, 650 + (318 - 650) * q, 1030 + (1128 - 1030) * q - 330 * 4 * q * (1 - q) * .8, 1.15 - .35 * max(0, q - .75) / .25, -7 * q)
        if u >= 0:
            if u < .13: burst(c, 300, 1150, 40 + 80 * min(1, u / .06))
            z = 1.25 * sm(u / .08) - .25 * sm((u - .08) / .1); c.save(); c.translate(300, 500); c.rotate(-.10); c.scale(z, z); text(c, "CRACK!", 0, 30, 132, (1, .85, .25), line=18); c.restore()
            q = u / LAND; x, y, a = (300 + 190 * q, 1150 + (1246 - 1150) * q - 4 * 330 * q * (1 - q), 9 * q) if q < 1 else (490 + 26 * sm((q - 1) / .5), 1246 - 46 * abs(math.sin(min(1, (q - 1) / .42) * math.pi)) * (q < 1.42), 9 + .35 * sm((q - 1) / .4))
            c.save(); c.translate(x, y); c.rotate(a - 9); tooth(c, 0, 0, 1.25); c.new_path(); [c.line_to(*p) for p in ((-10, -40), (6, -18), (-8, -2), (8, 16))]; c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
    return star(cam(ink(im, f), 1.01, 540, 900, *shake(u, 1.3)), 950, 905, 95, u - .62, .55)

# ---------------------------------------------------------------- the cut
T0 = 0.; SH = []; L = {}
def shot(name, d): global T0; SH.append((name, T0, d)); T0 = round(T0 + round(d * FPS) / FPS, 5); return SH[-1][1]
CR = .60
a = shot('flash', 1.05); a = shot('star', 1.35); L['star'] = Line('star', a + .05); a = shot('trust', 1.75); L['trust'] = Line('trust', a + .08); a = shot('two', 2.6); L['life'] = Line('life', a + .08); a = shot('one', 2.8); L['right'] = Line('right', a + .05); L['am'] = Line('am', L['right'].end + .06)
a = shot('meadow', 1.6); L['smile_B'] = Line('smile_B', a + .04); a = shot('funeral', 1.6); L['fun_B'] = Line('fun_B', a + .04); a = shot('ceil', 2.4); L['ceil_B'] = Line('ceil_B', a + .02); a = shot('candy', 2.2); L['candy_B'] = Line('candy_B', a + .04); a = shot('off', .95); a = shot('wont', 1.95); L['off'] = Line('off', a + .42); END = T0


def frame(g):
    t_ = g / FPS; name, a, d = next(s for s in SH[::-1] if t_ >= s[1] - 1e-6); t = t_ - a; C = lambda im, who, s: cap(im, who, s)
    if name == 'flash':
        u = t - CR; im = ruby(R1, LIP, t, tilt=1.2 * sm(t / .5), ear=10 * spring(t, 2.2, 2.4), nod=-7 * spring(t, 2.4, 5), push=1.02)
        if u < 0: im = star(im, 520, 790, 70 + 150 * sm(t / .5), .10 + t, .85)
        else: im = glass2(im, stage=1 if u < .07 else 2 if u < .14 else 3); im = bulge(im, .34 * math.exp(-u * 16) * math.cos(u * 60)); im = cam(im, 1.02, 540, 900, *shake(u, 1.6)); fl = max(0, 1 - u / .16); im = cv2.addWeighted(im, 1 - fl, np.full_like(im, 255), fl, 0)
        if -.10 <= u < 0: k = 1 + u / .10; m = np.exp(-((xx - 520) ** 2 + (yy - 790) ** 2) / (2 * (120 + 500 * k) ** 2)) * k; im = cv2.convertScaleAbs(im * (1 - m[..., None]) + 255 * m[..., None])
        return live_(im)
    if name == 'star': return C(live_(glass2(ruby(R1, LIP, t, L['star'], t_, tilt=1.2 - 3.4 * sm(t / .2), nod=7 * spring(t, 2.4, 4), eyes=lid(t, 1.0), push=1.02 + .02 * sm(t / 1.3)))), None, "I'm a TV star.")
    if name == 'trust': return C(live_(ruby(R24, LIP24, t, L['trust'], t_, tilt=-1.6 + 3.6 * sm((t - .62) / .16), nod=8 * spring(t, 2.4, 4) + 7 * spring(t - .62, 2.4, 4), ear=12 * spring(t, 2.2, 2.2), eyes=lid(t, 1.38), push=1.2 + .04 * sm(t / 1.7))), None, "And I trust my dentist.")          # another camera: whole glass
    if name == 'two':
        im = two(t, L['life'], t_); im = star(im, 962, 838, 78, t - 1.65, .7); im = live_(im); return C(im, None, "This man|changed my life!") if t_ < L['life'].end + .12 else fine(im, "Two teeth.")
    if name == 'one':
        im = live_(one(t, L['am'], t_)); q = 190                                               # his answer stands clear of the thumb
        if t_ < L['am'].t0 - .12: return C(im, None, "Is Dr. Otto right for you?")
        return np.roll(C(np.ascontiguousarray(np.roll(im, -q, 1)), None, "I am.")[..., :3], q, 1)
    if name == 'meadow': return C(live_(meadow(t)), None, "Side effects may|include smiling,")
    if name == 'funeral': return C(live_(funeral(t)), None, "smiling at funerals,")
    if name == 'ceil': im = live_(ceil(t)); return C(im, None, "loose ceilings,") if t < 1.62 else im
    if name == 'candy': im = live_(candy(t)); return C(im, None, "and free candy!")
    if name == 'off':                                          # she presses it shut with both hands; it fights back
        p = sm((t - .16) / .1); w = Warp(); w.squeeze(462, 780, 1010, 190, 1 - .055 * p - .03 * p * math.sin(t * 46), anchor=.5, give=.5); im = w.do(ruby(R25, None, t, nod=16 * spring(t, 2.4, 5) + 3 * p * math.sin(t * 52), tilt=1.1 * p * math.sin(t * 40), dart=-9 * sm((t - .3) / .07) + 18 * sm((t - .6) / .07), ear=16 * spring(t, 2.4, 2.4), ey=EYH, worry=1.2 * p, push=1.03 + .05 * sm(t))); return live_(im, False)
    if name == 'wont':                                         # the hands go: the smile springs back, wider than before
        v = t_ - L['off'].t0; q = 1 - math.exp(-t * 7) * math.cos(t * 34); im = ruby(HU, LIPH, t, L['off'], t_, grip=True, wide=.62 + .56 * q, tall=None if L['off'].at(t_)[0] else min(1.04, .55 + .49 * q), worry=1.2, nod=10 * spring(t, 2.6, 4) + 5 * spring(v - .4, 2.6, 4), tilt=-1.5 * sm((v + .05) / .15) + 2.7 * sm((t - 1.55) / .15), ear=14 * spring(t, 2.2, 2.2), dart=-9 + 18 * sm((t - .2) / .07) - 18 * sm((t - 1.42) / .07) + 9 * sm((t - 1.75) / .07), ey=EYH, push=1.03)
        def sweat(c): z = (t - .35) / 1.5; tears(c, ((655, 560 + 190 * z * z),)) if 0 < z < 1 else None
        im = ink(im, sweat); im = star(im, 520, 790, 62, t - (END - SH[-1][1] - .1), .85); im = live_(im, False); return C(im, None, "It won't turn off.") if L['off'].t0 - .05 <= t_ < END - .12 else im


def sound():
    SR = 48000; n = int(END * SR); au = np.zeros(n + SR); vo = np.zeros(n + SR); rng = np.random.default_rng(2); A = {s[0]: (s[1], s[1] + s[2]) for s in SH}
    def add(b, t, s): i = max(0, int(t * SR)); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def tone(f, d, dec, f2=None): z = np.arange(int(d * SR)) / SR; f_ = f if f2 is None else f + (f2 - f) * z / d; return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f_, z.shape)) / SR) * np.exp(-z * dec)
    def noise(d, dec, lo, hi): z = np.arange(int(d * SR)) / SR; return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), rng.normal(size=len(z))) * np.exp(-z * dec)
    for k, l in L.items(): add(vo, l.t0, sg.resample_poly(l.a, 2, 1) * {"am": 1.1, "ceil_B": 1.25}.get(k, 1.))
    m = subprocess.run(['ffmpeg', '-v', 'error', '-i', S2 + '/music-bank/ruby/good-morning-ruby-theme-a.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout; m = np.frombuffer(m, np.float32).astype(float); m = np.tile(m, int(np.ceil((n + SR) / len(m))))[:n + SR]; m /= np.sqrt((m ** 2).mean()); low = sg.sosfilt(sg.butter(2, 420, 'low', fs=SR, output='sos'), m)
    on = np.ones(n + SR); on[int(A['off'][0] * SR):] = 0; on[n:] = 1; fu = np.zeros(n + SR); fu[int(A['funeral'][0] * SR):int(A['funeral'][1] * SR)] = 1; k = np.ones(1200) / 1200; on, fu = np.convolve(on, k, 'same'), np.convolve(fu, k, 'same'); env = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same'); duck = 1 - .55 * np.clip(env * 1.6, 0, 1)
    music = (m * on * (1 - fu) * .032 + low * (1 - on) * .016) * duck; ting_ = lambda g=1.: g * (tone(2637, .7, 7) + .6 * tone(3951, .7, 9) + .3 * tone(5274, .7, 12)); add(music, 0, np.zeros(1))
    z = np.arange(int(1.6 * SR)) / SR; org = sum(np.sin(2 * np.pi * f * z) + .4 * np.sin(4 * np.pi * f * z) for f in (146.8, 174.6, 220.)) * np.minimum(1, z * 12) * np.minimum(1, (1.6 - z) * 12); add(au, A['funeral'][0], .022 * org)
    click = lambda up: np.concatenate([.5 * tone(2300 if up else 1500, .02, 160), .35 * tone(900 if up else 520, .05, 70)]); add(au, 0, .4 * click(1)); add(au, A['off'][0], .6 * click(0)); add(au, A['off'][0] + .03, .10 * noise(.12, 40, 300, 2500))
    add(au, .04, ting_(.10)); add(au, .30, .05 * tone(1800, .3, 1, 4200)); [add(au, CR + d, g * noise(.16, 34, 1800, 9000)) for d, g in ((0, .55), (.07, .4), (.14, .35))]; add(au, CR, .35 * tone(190, .1, 40)); [add(au, CR + .2 + i * .06, .05 * tone(f, .12, 40)) for i, f in enumerate((4100, 5200, 3700, 4600))]
    add(au, A['two'][0] + 1.65, ting_(.05)); o_ = A['one'][0]; add(au, o_ + 1.50, .20 * noise(.14, 20, 900, 6000)); add(au, o_ + 1.62, .14 * tone(300, .08, 40, 150)); add(au, o_ + THUMB, .13 * tone(520, .1, 28, 980)); add(au, o_ + THUMB + .12, ting_(.09)); b = A['meadow'][0] + BONK; add(au, b, .6 * tone(210, .16, 26, 120) + .28 * tone(640, .16, 40)); [add(au, b + .15 + i * .05, .05 * tone(f, .3, 12)) for i, f in enumerate((1047, 1319, 1568, 2093))]; add(au, A['funeral'][0] + TG, ting_(.14))
    c = A['ceil'][0]; add(au, c + .02, .07 * noise(.12, 30, 500, 2500)); h = c + HIT; add(au, h, .85 * tone(120, .3, 14, 60) + .0); add(au, h, .55 * noise(.3, 16, 200, 3500)); add(au, h, .35 * tone(420, .12, 34, 260)); [add(au, h + .26 + d, g * noise(.08, 40, 400, 5000)) for d, g in ((0, .2), (.35, .12), (.42, .09), (.5, .12), (.58, .07))]; add(au, h + .26 + .80 + .365, .3 * tone(980, .08, 60)); add(au, c + 1.62, ting_(.13)); add(au, h + .26 + .34, .4 * tone(170, .14, 26, 100)); add(au, h + .26 + .34, .16 * noise(.1, 34, 300, 3000)); add(au, h + .1, .05 * noise(1.2, 2.2, 2500, 9000))
    d = A['candy'][0]; add(au, d + .10, .07 * tone(600, .22, 6, 1300)); add(au, d + IN, .22 * tone(420, .08, 40, 220)); [add(au, d + IN + .12 + i * .15, .12 * noise(.07, 45, 700, 4000)) for i in range(2)]; add(au, d + CRK + LAND, .3 * tone(1700, .06, 60)); add(au, d + CRK + LAND + .2, .14 * tone(1900, .05, 70)); add(au, d + CRK, .7 * noise(.07, 50, 900, 8000)); add(au, d + CRK + .02, .5 * tone(1500, .06, 60, 700)); add(au, d + CRK + .62, ting_(.08)); w_ = A['wont'][0]; add(au, w_, .22 * tone(180, .45, 6, 420) * (1 + .6 * np.sin(np.arange(int(.45 * SR)) / SR * 2 * np.pi * 17))); [add(au, A['off'][0] + .2 + i * .13, .05 * noise(.09, 24, 900, 3500)) for i in range(5)]
    x = (au + music) + vo * 1.45; x[:SR // 2] += 0; x = np.tanh(x[:n] * 1.15); x *= .84 / np.abs(x).max(); x[:240] *= np.linspace(0, 1, 240); x[-240:] *= np.linspace(1, 0, 240); sf.write(D_ + 'mix.wav', x, SR, subtype='PCM_16')


if __name__ == '__main__':
    print('length %.2f' % END, [(s[0], round(s[1], 2)) for s in SH], {k: round(l.t0, 2) for k, l in L.items()}); a = sys.argv[4:]
    if a and a[0] == 'sound': sound()
    elif a and a[0] == 'stills':
        r = []
        for t in a[1:]: f = frame(round(float(t) * FPS))[..., :3]; cv2.imwrite(D_ + 'f%s.jpg' % t, f); q = cv2.resize(f, (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(q, t, (6, 566), 0, .7, (0, 255, 255), 2); r.append(q)
        while len(r) % 6: r.append(r[0] * 0)
        cv2.imwrite(D_ + 'sheet.jpg', np.vstack([np.hstack(r[i:i + 6]) for i in range(0, len(r), 6)]))
    else:
        i, n = int(a[0]), int(a[1]); N = round(END * FPS); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', D_ + 'part%d.mp4' % i], stdin=subprocess.PIPE)
        for g in range(N * i // n, N * (i + 1) // n): p.stdin.write(cv2.cvtColor(frame(g)[..., :3], cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait(); sound() if i == 0 else None
    print('faults', B.FAULTS or 'none')
