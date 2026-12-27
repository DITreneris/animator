"""Word of Mouth #3 "Crisis Management": the prop sheet (plan: next/3-crisis-management-v3.md). Every prop big, as a black shape, in the shot and at 270 px.
    python3 wom_03_props_v1.py -> /tmp/crisis_rekvizitai.png and the shots /tmp/cr_*.png
Used from the library: Vale's studio and people (location-pack/vale), Benny's bow, the flat, Cain's bow, the bag (props/bag_sheet_v3), lumps (wom_00 style)."""
import os, sys, math, cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "..", "..", "..")
for p in ("location-pack/vale", "props"): sys.path.insert(0, os.path.join(S2, p))
import vale_people_v1 as P, vale_plates_v1 as R, vale_set_v2 as V
W, HH, INK = 1080, 1920, (.13, .10, .11); PL, PLD, PLX = (.97, .96, .93), (.80, .78, .75), (.62, .58, .53)
L = lambda *a: os.path.join(S2, *a); C = 1024
P.CAST.update({"vale_phone": ("31b_vale_moves_B.jpg", 2), "benny_half": (L("characters/new_faces_library/benny_bow/keys_A.jpg"), 1), "benny_glad": (L("characters/new_faces_library/benny_bow/keys_A.jpg"), 0), "benny_dazed": (L("characters/new_faces_library/benny_bow/keys_A.jpg"), 3)})


_who = P.who
def who(n):
    """Benny's shaded folds are close to the ground's grey and came out as slits: he has no real holes, so they are filled."""
    b, h, T = _who(n)
    if not n.startswith("benny"): return b, h, T
    b = b.copy(); a = np.uint8(b[..., 3] > 100); f, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(a); cv2.drawContours(m, f, -1, 1, -1); src = cv2.resize(cv2.imread(P.CAST[n][0]), (2 * C, 2 * C), interpolation=cv2.INTER_AREA); y, x = divmod(P.CAST[n][1], 2); src = src[y * C:(y + 1) * C, x * C:(x + 1) * C]; q = (cv2.erode(m, P.EL(9)) > 0); b[q, :3] = src[q]; b[q, 3] = 255; return b, h, T
import wom_03_life_v1 as LF
P.who = who


def cv(img, fn, k=1):
    b, s, c = V.surf(); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); return V.over(img, b)


def path(c, Q):
    c.new_path(); c.move_to(*Q[0]); [c.line_to(*q) if len(q) == 2 else c.curve_to(*q) for q in Q[1:]]; c.close_path()


def shape(c, Q, col, lw=8): path(c, Q); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


# ---- 1 the hill and the wave: drawn in the 1024 cell of his head (hair: x 345-665, top y 107)
HILL = [(392, 172), (404, 128, 436, 120, 452, 84), (466, 44, 500, 18, 524, 22), (556, 26, 566, 62, 588, 88), (612, 118, 634, 134, 640, 178), (600, 160, 440, 158, 392, 172)]
def cain_wave():
    """the outline of Cain's hair (characters/politician/turn_03.png), cut at his hairline, laid on Vale's head."""
    f = cv2.imread(L("characters/politician/turn_03.png"), -1)[55:300, 190:450]; f = cv2.resize(f, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); v = f[..., :3].astype(int); m = np.uint8((f[..., 3] > 128) & (v.min(2) > 95) & (v.max(2) - v.min(2) < 60) & (v[..., 0] >= v[..., 2])); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, P.EL(21)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + st[1:, 4].argmax()); x, y, w, h = st[1 + st[1:, 4].argmax()][:4]
    skin = np.uint8((v[..., 2] > 200) & (v[..., 2] - v[..., 0] > 50)); mid = x + int(w * .42); line = int(np.where(skin[:, mid])[0][0]); m[line + 14:, :] = 0; m = cv2.dilate(m, P.EL(13)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, P.EL(45)); m = np.uint8(cv2.GaussianBlur(m * 255, (0, 0), 9) > 127); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = max(c, key=cv2.contourArea)[:, 0].astype(float); g = np.exp(-np.linspace(-2, 2, 41) ** 2); g /= g.sum(); q = np.stack([np.convolve(np.r_[q[-20:, i], q[:, i], q[:20, i]], g, "valid") for i in (0, 1)], 1); q = q[::9]; k = 440. / (q[:, 0].max() - q[:, 0].min())
    q = (q - [q[:, 0].min(), q[:, 1].max()]) * k + [340, 222]; return [tuple(z) for z in q]


WAVE = cain_wave()


DUST = [0., 9.]                                                                      # seconds (0 = the first frame of the film; it runs on through the seam), and how long the crumbs have been falling
#                                                                         # seconds: where the crumbs are
def plaster(c, state):
    if isinstance(state, tuple) or state == "slide":                                  # the wave on its way down: right, down, turn
        x_, y_, a_ = state if state != "slide" else (230, 250, .62); c.save(); c.translate(x_, y_); c.translate(560, 140); c.rotate(a_); c.translate(-560, -140); shape(c, WAVE, PL, 9); path(c, WAVE); c.clip(); c.set_source_rgb(*PLD); c.set_line_width(7); [(c.move_to(*q[0]), c.curve_to(*q[1]), c.stroke()) for q in (((372, 196), (410, 110, 500, 66, 610, 62)), ((420, 196), (480, 130, 580, 100, 700, 104)), ((500, 192), (570, 150, 660, 138, 752, 146)))]; [(c.new_path(), c.arc(a, b, 5, 0, 7), c.fill()) for a, b in ((400, 170), (560, 84), (690, 84))]; c.restore(); return
    if state == "clump": shape(c, HILL, PL, 9); path(c, HILL); c.save(); c.clip(); c.set_source_rgb(*PLD); c.set_line_width(7); [(c.move_to(*q[0]), c.curve_to(*q[1]), c.stroke()) for q in (((430, 150), (470, 120, 480, 70, 520, 50)), ((500, 156), (540, 130, 556, 110, 560, 80)))]; c.restore(); return
    call = state == "wave_call"; state = "wave" if call else state             # with the phone at his ear his hand is where the second pile would lie
    if state == "thread":                                                              # crumbs in the air, never a line: three viewers took the line for a rod in his head (27 Dec)
        g = np.random.default_rng(12); c.set_source_rgb(*PL)
        for n in range(44):
            v = g.uniform(900, 1250); y0 = g.uniform(0, 520); go = (y0 + v * DUST[0]) % 520; y = -400 + go; r = g.uniform(3, 11) if n % 4 else g.uniform(12, 17); x = 524 + g.normal(0, 30) * (1 + .25 * (y + 400) / 520); a = g.uniform(0, 6) + 5 * DUST[0]
            if go / v > DUST[1] or DUST[0] - go / v > .25 + 1.9 * g.uniform(0, 1) ** 1.5: continue      # a handful at the start; it thins out and is over before "Be on my show"
            c.new_path(); [(c.line_to if k else c.move_to)(x + r * math.cos(a + k * 1.26) * (1 if k % 2 else .75), y + r * math.sin(a + k * 1.26)) for k in range(5)]; c.close_path(); c.set_source_rgb(*PL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3 if r > 8 else 1.6); c.stroke()
        for x, y, r in () if DUST[1] < .42 else ((500, 116, 9), (528, 109, 12), (553, 115, 8), (478, 124, 6)): c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*PL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if state == "hill": state = "clump"
    if state == "wave":                                                              # it came off somewhere: crumbs on his shoulders
        for a, b, w_ in ((352, 462, 40), (676, 470, 34))[:1 if call else 2]: shape(c, [(a - w_, b + 8), (a - w_ * .5, b - 12, a - 4, b - 20, a + 4, b - 18), (a + w_ * .5, b - 12, a + w_ * .7, b, a + w_, b + 10)], PL, 6)
        for a, b, z in ((304, 520, 9), (400, 500, 6), (640, 510, 6), (722, 528, 8))[:2 if call else 4]: (c.new_path(), path(c, [(a - z, b), (a - 2, b - z * .7), (a + z, b - 1), (a + 1, b + z * .6)]), c.set_source_rgb(*PL), c.fill())
    if state in ("hill", "wave"):
        Q = HILL if state == "hill" else WAVE; shape(c, Q, PL, 9); path(c, Q); c.save(); c.clip(); c.set_source_rgb(*PLD); c.set_line_width(7)
        for q in (((430, 150), (470, 120, 480, 70, 520, 50)), ((500, 156), (540, 130, 556, 110, 560, 80))) if state == "hill" else (((372, 196), (410, 110, 500, 66, 610, 62)), ((420, 196), (480, 130, 580, 100, 700, 104)), ((500, 192), (570, 150, 660, 138, 752, 146))): c.move_to(*q[0]); c.curve_to(*q[1]); c.stroke()
        [(c.arc(a, b, 5, 0, 7), c.fill()) for a, b in (((470, 140), (540, 104), (590, 140)) if state == "hill" else ((400, 170), (560, 84), (690, 84)))]; c.restore()


def cells(img, who, x, k, hill=None, E=1439, hands=True, base=None):
    b, h, T = P.who(who); b = LF.body(who, b); r = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); x0, y0 = int(x - C / 2 * k), E - int(round(T * k)); V.blit(img, r[:int(T * k) + 6], x0, y0)
    if hill: img[:] = cv(img, lambda c: (c.translate(x0, y0), c.scale(k, k), LF.head(c, who), plaster(c, hill)))
    if base is not None: img[E:] = base[E:]
    if hands: V.blit(img, cv2.resize(h, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), x0, y0)
    return img


# ---- 2 the neon on one hook
def sign(img, deg=0., air=True, plate=True, glow=True):
    def f(c):
        if deg:                                                                      # the torn cable and its sparks
            c.new_path(); c.move_to(884, 186); c.curve_to(884, 226, 930, 220, 922, 262); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.set_line_width(5); c.set_source_rgb(1., .86, .35)
            for a in (.5, 1.2, 1.9, 2.7): c.move_to(922 + 14 * math.cos(a), 266 + 14 * math.sin(a)); c.line_to(922 + 40 * math.cos(a), 266 + 40 * math.sin(a)); c.stroke()
        c.save(); c.translate(152, 262); c.rotate(math.radians(deg)); c.translate(-152, -262); glow and V.glow(c, 540, 270, 470, (1., .36, .58), .26)
        for x in (190, 880): c.move_to(x, 246); c.line_to(x, 196 if x < 500 or not deg else 218); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        V.neon(c, "WORD OF MOUTH", 152, 322, 101); c.restore()
        if deg: [shape(c, [(x, 190), (x + 14, 190), (x + 14, 208), (x, 208)], (.62, .47, .2), 4) for x in (872,)]
        if plate:
            V.rr(c, 440, 712, 200, 66, 12); V.fs(c, (.86, .11, .14) if air else (.24, .10, .12), 6); c.select_font_face("Lilita One"); c.set_font_size(48); e = c.text_extents("ON AIR"); c.move_to(540 - e.width / 2 - e.x_bearing, 762); c.set_source_rgb(1, .95, .9); c.show_text("ON AIR")
    return cv(img, f)


TIPS = {"0": ("TONIGHT", ("CLIENT LOST", "HIS TOOTH"), 98), "1": ("TIP 1", ("SAY SORRY",), 118), "2": ("TIP 2", ("STAY CALM",), 118), "3": ("TIP 3", ("LAUGH", "IT OFF"), 118)}
def number(n):
    """the board of a programme that teaches (Tomas 27 Dec 15:51): what it is about, then each tip in words."""
    head, rows, size = TIPS[n]; s = cairo.ImageSurface(cairo.FORMAT_RGB24, 640, 360); c = cairo.Context(s); c.set_source_rgb(.98, .95, .88); c.paint(); c.rectangle(0, 0, 640, 112); c.set_source_rgb(.80, .12, .18); c.fill(); c.select_font_face("Lilita One")
    def t(x, z, y, col): c.set_font_size(z); e = c.text_extents(x); c.move_to(320 - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing); c.set_source_rgb(*col); c.show_text(x)
    t(head, 84, 57, (1, .97, .9)); [t(r, size, 236 + (i - (len(rows) - 1) / 2) * size * 1.02, (.11, .08, .10)) for i, r in enumerate(rows)]; s.flush(); return np.ndarray((360, 640, 4), np.uint8, s.get_data())[..., :3].copy()


def studio(n=None, deg=0.):
    base = R.load(("podcast", 1)); img = base.copy(); img = P.s2_tv.on_plate(img, number(n), hang=False, std=V.POD_TV) if n else img
    return sign(img, deg), base                                                       # the sign hangs in front of the screen


# ---- 3 the microphone: whole, and under a lump
LUMP = [(-120, 6), (-92, -74), (-30, -104), (52, -92), (112, -40), (122, 10), (70, 34), (-60, 36)]


def lump(c, x, y, k, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); shape(c, LUMP, PL, 9); path(c, [(-120, 6), (122, 10), (70, 34), (-60, 36)]); c.set_source_rgb(*PLX); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.set_source_rgb(*PLD); [(c.arc(p, q, 6, 0, 7), c.fill()) for p, q in ((-50, -50), (20, -60), (60, -26), (-8, -22))]; c.restore()


def flat_mic(img, x, y, k):
    """the head stays readable: pressed to an egg, squeezed out from under the lump."""
    m = P.prop("mic").copy(); m[:, :int(m.shape[1] * .47), 3] = 0; r = cv2.resize(m, None, fx=k * 1.25, fy=k * .42, interpolation=cv2.INTER_AREA); V.blit(img, r, int(x - r.shape[1] / 2), int(y - r.shape[0]))
    def f(c):
        q = k / .6; hx, hy = x - 74 * q, y - 34 * q; c.save(); c.translate(hx, hy); c.scale(q * .74, q * .8); c.rotate(-.06); shape(c, [(-92, 2), (-96, -34, -52, -52, 0, -50), (56, -48, 84, -34, 86, 0), (84, 30, 40, 40, -6, 40), (-54, 40, -88, 28, -92, 2)], (.30, .30, .33), 8); path(c, [(-92, 2), (-96, -34, -52, -52, 0, -50), (56, -48, 84, -34, 86, 0), (84, 30, 40, 40, -6, 40), (-54, 40, -88, 28, -92, 2)]); c.save(); c.clip(); c.set_source_rgb(.55, .55, .60); c.set_line_width(4)
        for t in range(-140, 160, 20): c.move_to(t, -60); c.line_to(t + 56, 50); c.move_to(t + 56, -60); c.line_to(t, 50)
        c.stroke(); c.restore(); shape(c, [(30, -56), (50, -56), (56, 42), (36, 44)], (.86, .68, .30), 6); c.restore()
        lump(c, x + 34 * q, y - 62 * q, .52 * q, .10); c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(1)
        for a, b, p, t in ((-150, -62, -172, -82), (-156, -34, -182, -34), (-128, -86, -140, -110)): c.move_to(x + a * q, y + b * q); c.line_to(x + p * q, y + t * q); c.stroke()
    return cv(img, f)


# ---- 4 the ceiling with a hole that is exactly him
def ragged(n=11, d=.055, seed=4):
    """a broken edge: teeth of different size, never a zigzag."""
    g = np.random.default_rng(seed); o = []
    for (x0, y0), (x1, y1) in zip(((0, 0), (1, 0), (1, 1), (0, 1)), ((1, 0), (1, 1), (0, 1), (0, 0))):
        m = n if x0 != x1 else n // 2; t = np.sort(np.r_[0, np.cumsum(g.uniform(.4, 1.6, m))]); t = t / t[-1]
        for a in t[:-1]: z = g.uniform(0, d) * (1 if x0 != x1 else .5); o.append((x0 + (x1 - x0) * a + (z if x0 == x1 and x0 == 0 else -z if x0 == x1 else 0), y0 + (y1 - y0) * a + (z * 1.6 if y0 == y1 and y0 == 0 else -z * 1.6 if y0 == y1 else 0)))
    return o


RAG = ragged()


def silhouette():
    """Vale to the elbows with the wave on his head: his own cut, filled."""
    b, _, T = P.who("vale"); a = (b[:660, :, 3] > 128).astype(np.uint8); y0 = int(np.where(a.any(1))[0][0])
    for y in range(y0, 660): x = np.where(a[y])[0]; a[y, x[0]:x[-1] + 1] = 1
    q = np.int32(WAVE); a = cv2.copyMakeBorder(a, 60, 0, 0, 0, cv2.BORDER_CONSTANT); cv2.fillPoly(a, [q + [0, 60]], 1); f, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = max(f, key=cv2.contourArea)[:, 0].astype(np.float32); return cv2.approxPolyDP(q, 4, True)[:, 0] - [0, 60]


def slab(img, quad, up, thick, shade=1., k=.62, at=.27, holes=None):
    """quad: far-left, far-right, near-right, near-left. up: his head points away from us (in the air) or to us (on the table)."""
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (1000, 0), (1000, 620), (0, 620)]), np.float32(quad)); T = lambda q: cv2.perspectiveTransform(np.float32(q)[None], M)[0]
    rag = T([(x * 1000, y * 620) for x, y in RAG]); s = silhouette(); s = (s - [512, 30]) * k; s = s + [at * 1000, 60] if up else np.c_[s[:, 0] + at * 1000, 34 + s[:, 1].max() - s[:, 1]]; s = s[(s[:, 1] > 20) & (s[:, 1] < 604)]; hole = T(s) if holes is None else np.float32(holes[0])
    lay = np.zeros((HH, W, 4), np.uint8); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c = cairo.Context(surf); c.set_line_join(1)
    shape(c, [tuple(p + [0, thick]) for p in rag], tuple(v * .8 for v in PLX), 9)
    for i in range(len(rag)):
        a, b = rag[i], rag[(i + 1) % len(rag)]
        if a[0] > b[0]: shape(c, [tuple(a), tuple(b), tuple(b + [0, thick]), tuple(a + [0, thick])], PLX, 5)
    shape(c, [tuple(p) for p in rag], tuple(v * shade for v in PL), 9); c.set_source_rgb(*[v * shade for v in PLD]); c.set_line_width(5)
    g = np.random.default_rng(3)
    for _ in range(26): a = T([(g.uniform(40, 960), g.uniform(90, 540))])[0]; c.new_path(); c.arc(a[0], a[1], g.uniform(2, 6), 0, 7); c.fill()      # the grain of plaster
    c.set_source_rgb(*[v * .55 for v in PLD]); c.set_line_width(5)
    for q in (((560, 40), (600, 130), (575, 190), (640, 270)), ((600, 130), (680, 160)), ((700, 380), (790, 440), (900, 420), (985, 470)), ((790, 440), (800, 520)), ((20, 400), (90, 450), (110, 540), (170, 600))): q = T(q); c.new_path(); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.stroke()
    if not up and holes is None:                                                     # the thickness of the ceiling inside the hole, at its far side
        c.save(); path(c, [tuple(p) for p in hole]); c.clip(); c.set_source_rgb(*PLX); c.paint(); c.restore()
    if holes is not None: surf.flush(); return V.over(img, np.ndarray((HH, W, 4), np.uint8, surf.get_data()).copy()), hole, T
    c.save(); path(c, [tuple(p) for p in hole]); c.clip(); path(c, [tuple(p + [0, 0 if up else thick * .35]) for p in hole]); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.restore(); path(c, [tuple(p) for p in hole]); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); surf.flush()
    a = np.ndarray((HH, W, 4), np.uint8, surf.get_data()).copy(); return V.over(img, a), hole, T


def dustcloud(img, L_):
    def f(c):
        for x, y, r, a in L_: c.arc(x, y, r, 0, 7); c.set_source_rgba(.93, .91, .88, a); c.fill()
    return cv(img, f)


# ---- 5 the hundred and the phone
def note(c, x, y, a, k=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); shape(c, [(-210, -88), (-70, -104, 60, -70, 212, -90), (214, 88), (70, 104, -70, 72, -212, 92)], (.56, .74, .52), 8); c.set_source_rgb(.33, .52, .33); c.set_line_width(6); c.move_to(-184, -66); c.curve_to(-60, -82, 60, -48, 186, -68); c.line_to(188, 66); c.curve_to(60, 80, -60, 50, -186, 68); c.close_path(); c.stroke()
    c.new_path(); c.arc(0, 0, 50, 0, 7); c.set_source_rgb(.74, .86, .68); c.fill_preserve(); c.set_source_rgb(.33, .52, .33); c.stroke(); c.select_font_face("Lilita One"); c.set_font_size(54); c.set_source_rgb(.18, .30, .18)
    for q in (-128, 128): e = c.text_extents("100"); c.move_to(q - e.width / 2 - e.x_bearing, 19); c.show_text("100")
    c.restore()


def caller():
    """the caller's picture: Cain on half blue, half red."""
    p = np.zeros((556, 260, 4), np.uint8); p[:, :130] = (176, 108, 62, 255); p[:, 130:] = (69, 68, 194, 255); m, ln = cain(1, 1.55); m = m[:int(ln)]; x = 130 - int(150 * 1.55); a = m[:, max(0, -x):max(0, -x) + 260]; a = a[:414]; q = p[142:142 + a.shape[0], :a.shape[1]]; al = a[..., 3:] / 255.; q[..., :3] = q[..., :3] * (1 - al) + a[..., :3] * al; p[142 + a.shape[0]:, :, :3] = (40, 32, 30); caller.keep = np.ascontiguousarray(p); return cairo.ImageSurface.create_for_data(caller.keep, cairo.FORMAT_ARGB32, 260, 556)


def phone(c, x, y, k, on=True):
    c.save(); c.translate(x, y); c.scale(k, k); V.rr(c, -150, -300, 300, 600, 46); c.set_source_rgb(.12, .12, .15); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); V.rr(c, -130, -278, 260, 556, 30); c.set_source_rgb(*((.95, .97, 1.) if on else (.06, .06, .08))); c.fill()
    if on:
        c.save(); V.rr(c, -130, -278, 260, 556, 30); c.clip(); f_ = caller(); c.set_source_surface(f_, -130, -278); c.paint(); c.restore(); c.rectangle(-130, -278, 260, 132); c.set_source_rgb(.10, .10, .14); c.fill(); c.select_font_face("Lilita One")
        for t_, z_, y_ in (("CAIN", 74, -206), ("(UPSTAIRS)", 42, -160)): c.set_font_size(z_); e = c.text_extents(t_); c.move_to(-e.width / 2 - e.x_bearing, y_); c.set_source_rgb(1, 1, 1); c.show_text(t_)
        for q, col in ((-66, (.86, .2, .2)), (66, (.2, .7, .35))): c.new_path(); c.arc(q, 190, 44, 0, 7); c.set_source_rgb(*col); c.fill()
    c.restore()


def insert(on=True, money=(300, 1400, .30), buzz=0.):
    img = np.zeros((HH, W, 3), np.uint8)
    def f(c):
        c.set_source_rgb(.36, .21, .14); c.paint(); c.set_source_rgb(.29, .16, .11); c.set_line_width(6)
        for y in range(120, HH, 236): c.move_to(0, y); c.curve_to(300, y + 14, 700, y - 16, W, y + 6); c.stroke()
        if on: V.glow(c, 540, 900, 620, (.8, .9, 1.), .5)
        phone(c, 540 + buzz, 900, 1.35, on)
        c.save(); c.new_path(); c.rectangle(-20, -20, W + 40, HH + 40); G_ = ring(540, 900, 430, 600, 12, 26, .045); c.move_to(*G_[0]); [c.line_to(*q) for q in G_[1:]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*PL); c.fill(); c.restore()      # the phone lies on the desk; we see it through a break in the fallen ceiling
        path(c, G_); c.set_source_rgb(*PLX); c.set_line_width(44); c.stroke(); path(c, G_); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); path(c, [(540 + (x - 540) * 1.075, 900 + (y - 900) * 1.045) for x, y in G_]); c.stroke()
        c.set_source_rgb(*[v * .6 for v in PLD]); c.set_line_width(6)
        for q in (((160, 560), (70, 470), (-10, 480)), ((930, 700), (1010, 610), (1090, 620)), ((880, 1300), (980, 1420), (960, 1560)), ((330, 1490), (300, 1620), (360, 1760)), ((640, 260), (700, 150), (660, 40))): c.new_path(); c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.stroke()
        if money: note(c, *money, 1.38)
    return cv(img, f)


# ---- 6 the bag, no lion
def bag(state="open", w=520):
    import bag_sheet_v3 as B
    B.club_mark = lambda *a, **k: None; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 700); c = cairo.Context(s); K = type("K", (), {})(); K.c = c; B.bag(K, 450, 640, 3.4, state, lit=1.16); s.flush(); a = np.ndarray((700, 900, 4), np.uint8, s.get_data()).copy(); ys, xs = np.where(a[..., 3] > 20); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; k = w / a.shape[1]; return cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)


def cain(i, k):
    f = cv2.imread(L("characters/politician/bow/%02d.png" % i)); f = cv2.resize(f, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); h, w = f.shape[:2]; line = int(276 / 309 * h); m = np.zeros((h + 2, w + 2), np.uint8)
    for s in ((6, 6), (w - 7, 6), (6, line - 30), (w - 7, line - 30)): cv2.floodFill(f.copy(), m, s, 0, (9,) * 3, (9,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = np.uint8(m[1:-1, 1:-1] == 0); a[line:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(a); a = np.uint8(l == 1 + st[1:, 4].argmax()); v = f.astype(int); skin = np.uint8((v[..., 2] > 200) & (v[..., 2] - v[..., 0] > 45)); skin[:line - 60] = 0; skin = cv2.dilate(cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), P.EL(27)); a[line - 4:] = 0; a = np.maximum(a, skin)
    a = cv2.erode(a, P.EL(15)); a = cv2.GaussianBlur(a * 255, (7, 7), 0); a = np.clip((a.astype(float) - 128) * 3, 0, 255).astype(np.uint8); r = np.dstack([f, a]); return cv2.resize(r, None, fx=k / 4, fy=k / 4, interpolation=cv2.INTER_AREA), line * k / 4


# ---- the shots
def crop(im, x, y, w): h = int(w * 16 / 9); return cv2.resize(im[y:y + h, x:x + w], (W, HH), interpolation=cv2.INTER_CUBIC)


def shot1(state="hill"): img = R.load(("podcast", 1)); base = img.copy(); return crop(cells(img, "vale_phone", 300, .84, state, base=base), 30, 700, 540)
def shot5(): img, base = studio("2", 10.); cells(img, "vale", 285, .84, "wave", base=base); cells(img, "benny_dazed", 800, .80, base=base); return mics(img, False)
def mics(img, whole=True):
    """one microphone in the whole film, the guest's: a second one hid their hands."""
    if whole: P.lay(img, P.prop("mic"), 800, 1486, .6); return img
    return flat_mic(img, 806, 1500, .72)
def dark(): g = cairo.LinearGradient(0, 1300, 0, 1400); g.add_color_stop_rgba(0, .10, .08, .10, 0); g.add_color_stop_rgba(1, .10, .08, .10, 1); return g
def shot7a():
    img, base = studio("3", 10.); cells(img, "vale", 285, .84, None, base=base); cells(img, "benny_half", 800, .80, base=base); return slab(mics(img, False), [(-40, 40), (1120, 20), (1190, 800), (-110, 830)], True, 48, .9, .78, .33)[0]
def ring(cx, cy, a, b, seed, n=22, j=.13):
    g = np.random.default_rng(seed); return [(cx + a * (1 + g.uniform(-j, j)) * math.cos(t), cy + b * (1 + g.uniform(-j, j)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def shards(c, L_):
    for x, y, k, a in L_: lump(c, x, y, k, a)


def baker_cap(k=.8, deg=14.):
    """his own cap, crumpled and knocked over."""
    b, _, _t = P.who("benny_glad"); a = b[int(.15 * C):int(.335 * C), 300:700].copy(); h, w = a.shape[:2]; a = cv2.copyMakeBorder(a, 60, 60, 60, 60, cv2.BORDER_CONSTANT); H2, W2 = a.shape[:2]; Y, X = np.mgrid[0:H2, 0:W2].astype(np.float32); u = np.clip((H2 - 60 - Y) / h, 0, 1); a = cv2.remap(a, X + 26 * np.sin(u * 3.0) * u - 14 * u, Y - 16 * u * np.cos((X - 60) / w * 5), cv2.INTER_LINEAR)
    n, lb, st, _ = cv2.connectedComponentsWithStats(np.uint8(a[..., 3] > 60)); a[lb != 1 + st[1:, 4].argmax()] = 0
    s = cairo.ImageSurface.create_for_data(a := np.ascontiguousarray(np.dstack([(a[..., :3] * (a[..., 3:] / 255.)).astype(np.uint8), a[..., 3]])), cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgb(.66, .62, .56); c.set_line_width(7); c.set_line_cap(1)
    for q in (((150, 96), (200, 130, 250, 128, 300, 104)), ((170, 150), (220, 172, 250, 168, 276, 150))): c.move_to(*q[0]); c.curve_to(*q[1]); c.stroke()
    s.flush(); M = cv2.getRotationMatrix2D((W2 / 2, H2 / 2), deg, k); return cv2.warpAffine(a, M, (W2, H2), flags=cv2.INTER_AREA)


def shot7b(who_="vale", lift=0, wave="wave", cap=800):
    """order of depth: the slab, the dark gap round him, Vale out of it, the near rim in front of him."""
    img, base = studio("3", 10.); Q = [(10, 1216), (1070, 1200), (1190, 1600), (-130, 1625)]; vx, cy = 285, 1352; H1, H2_ = ring(vx, cy, 214, 50, 7), ring(cap, 1404, 158, 38, 9)
    img[1439:] = base[1439:]; img = cv(img, lambda c: (c.rectangle(-10, 1560, 1100, 150), c.set_source_rgba(.05, .03, .05, .45), c.fill()))            # its shadow on the desk
    im = slab(img, (Q), False, 64, 1., .6, .3, holes=[H1])[0]
    def gaps(c):
        for q, (x, y) in ((H1, (vx, cy)), (H2_, (cap, 1400))):
            c.set_source_rgba(.45, .42, .40, .35); path(c, [(x + (a - x) * 1.13, y + (b - y) * 1.3 + 8) for a, b in q]); c.fill(); shape(c, q, (.12, .09, .11), 8)
            path(c, q); c.save(); c.clip(); c.set_source_rgb(*PLX); path(c, [(-50, 1000), (1200, 1000)] + [(a, b + 20) for a, b in sorted([z for z in q if z[1] < y + 4], reverse=True)]); c.fill(); c.restore(); path(c, q); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.set_source_rgb(*[v * .5 for v in PLD]); c.set_line_width(6)
        for q in (((500, 1340), (560, 1310), (600, 1330)), ((90, 1390), (30, 1430), (0, 1420)), ((300, 1408), (330, 1470), (290, 1530)), ((980, 1430), (1040, 1470))): c.new_path(); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.stroke()
    im = cv(im, gaps); body = cells(im.copy(), who_, vx, .84, wave, hands=who_.startswith("vale_phone")); see = np.zeros((HH, W), np.uint8); see[:cy] = 1; cv2.fillPoly(see, [np.int32([(vx + (a - vx) * .985, cy + (b - cy) * .74) for a, b in H1])], 1); im[see > 0] = body[see > 0]
    im = cv(im, lambda c: (path(c, [(vx + 196 * math.cos(t), cy + 37 * math.sin(t)) for t in np.linspace(0, math.pi, 20)] + [(vx - 196, cy + 60), (vx + 196, cy + 60)][::1]), None)) if 0 else im
    cp = baker_cap(); V.blit(im, cp, cap - cp.shape[1] // 2, 1446 - cp.shape[0] + 40 - lift)
    return cv(im, lambda c: shards(c, ((610, 1500, .34, .3), (960, 1510, .26, -.4), (690, 1462, .15, .8), (930, 1448, .13, .2), (470, 1560, .20, -.2), (120, 1560, .24, .5), (560, 1268, .16, .1))))
SHOW = None                                                                             # Vale's show as it is at this moment, on the TV over Cain's head (Tomas 27 Dec 18:35; 18:37: a TV, not a picture in the portrait's frame)
FLAT_TV = (.2602, .2300, .4796); _wall = {}
def bare():
    """Cain's flat without the gold frame: the wallpaper goes on behind it (its pattern repeats every 168 px down), the crack stays."""
    if "w" not in _wall:
        img = cv2.resize(cv2.imread(L("location-pack/politician-flat/gemini/42a_flat_4.jpg")), (W, HH), interpolation=cv2.INTER_AREA); m = np.zeros((HH, W), np.uint8); m[252:832, 308:774] = 255; y = np.arange(HH); y[252:832] = 832 + (np.arange(252, 832) - 832) % 168; f = img[y]
        t = lambda q: cv2.GaussianBlur(np.median(q.reshape(q.shape[0], W, 3), 0)[None].astype(np.float32), (0, 0), 25)
        r = t(img[241:252]) / np.maximum(t(f[252:264]), 1); u = np.clip((np.arange(HH) - 252) / 200., 0, 1)[:, None, None]; u = u * u * (3 - 2 * u); f = np.where(np.arange(HH)[:, None, None] < 252, img, np.clip(f * (r * (1 - u) + u), 0, 255))      # the candles' light fades down the wall
        m = cv2.GaussianBlur(m, (0, 0), 2.)[..., None] / 255.; w = np.uint8(img * (1 - m) + f * m); cv2.polylines(w, [np.int32([(744, 241), (764, 268), (787, 301)])], False, (38, 34, 48), 7, cv2.LINE_AA); _wall["w"] = w
    return _wall["w"].copy()


def broadcast(im):
    """what the viewer at home sees: Vale, ON AIR, and the tip as a caption."""
    a = cv2.resize(im[700:1139, 40:820, :3], (640, 360), interpolation=cv2.INTER_AREA)
    def f(c):
        c.select_font_face("Lilita One"); x, y, w = 424, 104, 204; c.rectangle(x, y, w, 176); c.set_source_rgb(.98, .95, .88); c.fill(); c.rectangle(x, y, w, 50); c.set_source_rgb(.80, .12, .18); c.fill()
        for t, z, yy, col in (("TIP 3", 38, y + 39, (1, .97, .9)), ("LAUGH", 54, y + 106, (.11, .08, .10)), ("IT OFF", 54, y + 160, (.11, .08, .10))): c.set_font_size(z); e = c.text_extents(t); c.move_to(x + w / 2 - e.width / 2 - e.x_bearing, yy); c.set_source_rgb(*col); c.show_text(t)
    big = np.zeros((HH, W, 3), np.uint8); big[:360, :640] = a; return cv(big, f)[:360, :640, :3].copy()


def shot9(i=4, notes=(), sway=0.):
    img = bare(); q = broadcast(SHOW) if SHOW is not None else np.full((360, 640, 3), (34, 26, 26), np.uint8); on = P.s2_tv.on_plate(img, q, hang=False, std=FLAT_TV)
    if sway:                                                                         # the blow makes the TV rock on its bracket; it comes back straight
        (ox, oy, ow, oh), _ = P.s2_tv.frame_box(W, HH, FLAT_TV); M = cv2.getRotationMatrix2D((ox + ow / 2, oy + 20), sway, 1.); m = np.zeros((HH, W), np.uint8); m[int(oy) - 3:int(oy + oh) + 4, int(ox) - 3:int(ox + ow) + 4] = 255; al = cv2.warpAffine(m, M, (W, HH), flags=cv2.INTER_LINEAR)[..., None] / 255.; img = np.uint8(img * (1 - al) + cv2.warpAffine(on, M, (W, HH), flags=cv2.INTER_LINEAR) * al)
    else: img = on
    m, ln = cain(i, 2.25); V.blit(img, m, int(600 - m.shape[1] / 2), int(1438 - ln)); g = bag(w=460); V.blit(img, g, -22, 1500 - g.shape[0]); img = cv(img, lambda c: [note(c, x + 200, y + 1240, a, .42) for x, y, a in notes]); return cv(img, lambda c: [(V.glow(c, 930, 1468, 90, (.75, .9, 1.), .8), shape(c, [(868, 1462), (988, 1460), (1000, 1484), (856, 1486)], (.85, .95, 1.), 6), shape(c, [(856, 1486), (1000, 1484), (1000, 1494), (856, 1496)], (.08, .08, .10), 5))] + [lump(c, x, y, k_, a) for x, y, k_, a in ((112, 1236, .16, .2), (272, 1214, .20, -.3))])


def alone(fn, w=480, h=330, cut=None):
    img = np.full((HH, W, 3), (226, 238, 244), np.uint8); bg = img.copy(); out = fn(img); out = img if out is None else out; d = np.uint8(np.abs(out.astype(int) - bg).max(2) > 14); f, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); m = np.zeros_like(d); cv2.drawContours(m, f, -1, 1, -1); m = m if cut is None else cv2.fillPoly(m, [np.int32(cut)], 0); ys, xs = np.where(m); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    k = min((w - 40) / (x1 - x0), (h - 30) / (y1 - y0)); A = cv2.resize(out[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_AREA); B = cv2.resize(np.where(m[y0:y1, x0:x1, None] > 0, np.uint8(24), np.uint8(244)).repeat(3, 2), (A.shape[1] // 2, A.shape[0] // 2), interpolation=cv2.INTER_AREA)
    a = np.full((h, w, 3), (226, 238, 244), np.uint8); b = np.full((h // 2 + 10, w, 3), 244, np.uint8); y, x = (h - A.shape[0]) // 2, (w - A.shape[1]) // 2; a[y:y + A.shape[0], x:x + A.shape[1]] = A; y, x = (b.shape[0] - B.shape[0]) // 2, (w - B.shape[1]) // 2; b[y:y + B.shape[0], x:x + B.shape[1]] = B; return np.vstack([a, b])


def both(img): return cv(img, lambda c: ([(c.save(), c.translate(x, 200), plaster(c, q), c.restore()) for x, q in ((-330, "hill"), (70, "wave"))]))
def clip_top(img): o = both(img); o[:190] = (226, 238, 244); return o


if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    S = {"1a": shot1("thread"), "1b": shot1("hill"), "1c": shot1("wave_call"), "5": shot5(), "7a": shot7a(), "7b": shot7b(), "8": insert(), "9": shot9()}
    for n, i in S.items(): cv2.imwrite("/tmp/cr_%s.png" % n, i)
    def bg_(img): g = bag(w=700); V.blit(img, g, 150, 600); return img
    C6 = [("1. Tinko krūva → banga", clip_top, "1c"), ("2. Neonas ant vieno kablio", lambda i: sign(i, 10., plate=False, glow=False), "5"), ("3. Suplotas mikrofonas", lambda i: flat_mic(i, 540, 900, 1.6), "5"), ("4. Lubos su Vale skyle", lambda i: slab(i, [(60, 300), (1020, 300), (1040, 900), (40, 900)], True, 44, .97, .78, .42)[0], "7b"),
          ("5. Šimtinė ir telefonas", lambda i: cv(i, lambda c: (phone(c, 420, 800, 1.), note(c, 250, 1090, .3, 1.2))), "8"), ("6. Krepšys be liūto", bg_, "9")]
    F = lambda z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", z); cols = []
    for t, fn, sh in C6:
        im = S[sh] if t[0] != "3" else crop(S["5"], 480, 800, 600); head = np.full((56, 480, 3), 255, np.uint8); i = Image.fromarray(head); ImageDraw.Draw(i).text((14, 14), t, fill=(30, 26, 28), font=F(24)); big = cv2.resize(im, (480, 853), interpolation=cv2.INTER_AREA); sm = np.full((500, 480, 3), 255, np.uint8); sm[10:490, 105:375] = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
        cols.append(cv2.copyMakeBorder(np.vstack([np.array(i), alone(fn, cut=slab(np.zeros((HH, W, 3), np.uint8), [(60, 300), (1020, 300), (1040, 900), (40, 900)], True, 44, .97, .78, .42)[1] if t[0] == "4" else None), big, sm]), 0, 0, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)))
    cv2.imwrite("/tmp/crisis_rekvizitai.png", np.hstack(cols)); cv2.imwrite("/tmp/cr_look.png", np.hstack([crop(S["9"], 420, 1000, 480)[:960], S["7b"][700:1660], S["5"][900:1860]]))
