"""Blooper 3, the armrest (Tomas 22 Dec). Live by the lift: Pam takes the armrest off, the throne fits. Cut: Father and the Client under the office TV watch it (CCTV) and say
two lines; on the TV she puts it back, it is stuck again; the camera goes into the TV: its picture is the lobby, the wide one, whose middle is the 9:16 frame: no cut at the loop.
Takes (Runway, 16:9, first and last frame ours): T1 P1->P2, T2 P2->P3, T3 P3->P1.   python3 blp_3.py <canon> <T1> <T2> <T3> <out %s.png | out.mp4> [still times]"""
import sys
CAN, TK, DST, STILLS = sys.argv[1], sys.argv[2:5], sys.argv[5], [float(v) for v in sys.argv[6:]]
sys.argv = [sys.argv[0], CAN, "lib", ""]
import collections, subprocess, soundfile as sf
import blp_lift as L, blp_two as W, blp_board as B, dh_cast, client_ps, kit, speech, cairo, cv2, numpy as np
FPS = 30
T = []
for p in TK:
    c = cv2.VideoCapture(p); V = []
    while (r := c.read())[0]: V.append(r[1])
    T.append(V)
BAR = 334 / 30 / 4                                                                          # his song, 86.1 BPM
# three days, one lobby (Tomas 22 Dec: "2-3 replikas idedam, kad loop galetu suktis kelis kartus"). Per day, seconds from its start:
# bars · T1 from frame, fps · T2 starts, fps · cut to the office · the Client · T3 starts, fps · Father · quiet · the camera goes in
# close-ups (his audit and his "kad matytusi jog nuluzo"): (from, to, which) in the day's live part
Day = collections.namedtuple("Day", "bars f1 v1 t2 v2 office say1 t3 v3 say2 hush push close client father w1 w2")
DAYS = (Day(4, 13, 24, 2.4, 36, 3.5, 4.0, 5.15, 40, 6.75, 8.85, 9.35, ((1.6, 2.4, "break"),), "Is this a joke?", "I paid for it.", "cs_voices/film_v11/3.5", "da_voices/takes/2.2_A"),
        Day(3, 18, 28, 1.55, 48, 1.85, 2.05, 3.5, 46, 4.75, 6.85, 6.8, (), "Friday. Or\u00a0I\u00a0sue.", "Put it in the calendar.", "fs_voices/film_v13/t1", "of_voices/takes/2.9"),
        Day(4, 18, 28, 3.0, 48, 3.2, 4.2, 5.2, 42, 7.1, 8.85, 9.5, ((1.3, 2.0, "tag"), (2.0, 2.5, "pam"), (2.5, 3.0, "robot")), "That worked.", "Yesterday too.", "ob_voices/film_v10/6.5", "rv_voices/takes7/1.4b_father_C"))
SNAP = lambda d: (43 - d.f1) / d.v1                                                          # when the armrest comes off
START = [round(sum(d.bars for d in DAYS[:i]) * BAR * FPS) / FPS for i in range(len(DAYS) + 1)]; END = START[-1]
WX = 583                                                                                    # the wide lobby's 9:16 window: x of its left edge (logical), 1706 wide


def lobby_wide():
    """the empty lobby 16:9 at the 9:16 frame's full height; its middle 540 is the live frame."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 3412, 1920); c = cairo.Context(s); c.scale(2, 2); c.translate(0, L.SH); R = L.R; keep = R.HF, R.WF, R.plant; R.LIFT_LIT[0] = 1; R.HF -= L.SH; R.WF = 1706; R.plant = lambda *a, **q: None
    try: R.lobby(c, L.CAM, open_frac=1.0, outside=False)
    finally: R.HF, R.WF, R.plant = keep
    c.identity_matrix(); c.scale(2, 2); keep = R.HF, R.WF; R.HF, R.WF = 960, 1706; R.mood(c, *R.WARM_M); R.HF, R.WF = keep; kit.grain(kit.Ctx(c, 0), .05); s.flush()
    return np.ndarray((1920, 3412, 4), np.uint8, s.get_data())[..., :3].copy()


BASE = lobby_wide(); Y0 = L.Y0 * 2; X0 = (WX - 210) * 2
ft = np.minimum(1, np.minimum(np.arange(1080), np.arange(1080)[::-1]) / 26.)[:, None]; fx = np.minimum(1, np.minimum(np.arange(1920), np.arange(1920)[::-1]) / 60.)[None]; MASK = (ft * fx)[..., None].astype(np.float32)
_e = (MASK[..., 0] > .02) & (MASK[..., 0] < .95); _b = BASE[Y0:Y0 + 1080, X0:X0 + 1920]
OFFS = [np.median((_b.astype(int) - cv2.resize(V[0], (1920, 1080)).astype(int))[_e], axis=0) for V in T]; print("take colour off by", OFFS)
_c = {}


def wide(n, f):
    """the take's frame laid in the wide lobby at its own place (the key was drawn there)."""
    f = int(np.clip(round(f), 0, len(T[n]) - 1))
    if (n, f) not in _c:
        _c.clear(); im = cv2.resize(T[n][f], (1920, 1080), interpolation=cv2.INTER_CUBIC); im = cv2.addWeighted(im, 1.45, cv2.GaussianBlur(im, (0, 0), 1.6), -.45, 0) + OFFS[n].astype(np.float32); im = np.clip(im, 0, 255)
        o = BASE.copy(); q = o[Y0:Y0 + 1080, X0:X0 + 1920]; q[:] = (im * MASK + q * (1 - MASK)).round().astype(np.uint8); _c[n, f] = o
    return _c[n, f]


live = lambda n, f, q=None: bits(wide(n, f), q)[:, WX * 2:WX * 2 + 1080].copy()
GOLD, LEA, FOAM, STEEL = (.86, .66, .20), (.15, .11, .10), (.96, .92, .80), (.72, .74, .78)
_r = np.random.default_rng(11); HOLE = (213, 548)                                             # where it breaks (frame units)
BITS = [dict(kind=k, x=HOLE[0] + _r.uniform(-8, 10), y=HOLE[1] + _r.uniform(-14, 14), vx=_r.uniform(*vx), vy=-_r.uniform(190, 560), fl=_r.uniform(690, 742), r=_r.uniform(*sz), sp=_r.uniform(-14, 14), sh=_r.uniform(.65, 1.3, 5))
        for k, m, vx, sz in (("gold", 9, (-230, 300), (7, 13)), ("lea", 4, (-200, 260), (6, 10)), ("foam", 5, (-170, 230), (7, 11)), ("bolt", 3, (-160, 300), (8.5, 10))) for _ in range(m)]


def bit(c, b, x, y, a, z=1.0):
    """one piece: a gold splinter, a scrap of leather, a tuft of the padding, a bolt; the set's ink line round it."""
    c.save(); c.translate(x, y); c.rotate(a); r = b["r"] * z; h = b["sh"]; c.set_line_join(1); c.new_path()
    if b["kind"] == "bolt":
        c.rectangle(-r * .28, -r * .2, r * .56, r * 1.5); c.set_source_rgb(*STEEL); c.fill_preserve(); c.set_source_rgb(.12, .08, .07); c.set_line_width(1.7 * z); c.stroke()
        for u in (.35, .7, 1.05): c.move_to(-r * .28, r * u); c.line_to(r * .28, r * (u - .16)); c.set_line_width(1.1 * z); c.stroke()
        c.rectangle(-r * .62, -r * .62, r * 1.24, r * .5)
    elif b["kind"] == "foam":
        for q in range(5): c.new_sub_path(); c.arc(r * .5 * np.cos(q * 1.257), r * .5 * np.sin(q * 1.257), r * .5 * h[q], 0, 7)
        c.set_source_rgb(.12, .08, .07); c.set_line_width(3.2 * z); c.stroke_preserve(); c.set_source_rgb(*FOAM); c.fill(); c.restore(); return
    else:
        P = ((-1.1, .15), (-.2, -.55), (1.25, -.25), (.35, .15), (.5, .6)) if b["kind"] == "gold" else ((-.8, -.5), (.6, -.7), (.9, .3), (.1, .75), (-.7, .4))
        for q, (u, v) in enumerate(P): (c.line_to if q else c.move_to)(u * r * h[q], v * r * h[(q + 2) % 5])
        c.close_path()
    c.set_source_rgb(*{"gold": GOLD, "lea": LEA, "bolt": STEEL}[b["kind"]]); c.fill_preserve(); c.set_source_rgb(.12, .08, .07); c.set_line_width(1.8 * z); c.stroke(); c.restore()


def fall(b, q, g=1500.):
    """where it is q seconds after the break: up, down, one small bounce, still."""
    d = b["fl"] - b["y"]; t1 = (-b["vy"] + np.sqrt(b["vy"] ** 2 + 2 * g * d)) / g
    if q < t1: return b["x"] + b["vx"] * q, b["y"] + b["vy"] * q + g * q * q / 2, b["sp"] * q
    v = (b["vy"] + g * t1) * -.28; u = min(q - t1, -2 * v / g); return b["x"] + b["vx"] * (t1 + u * .5), b["fl"] + v * u + g * u * u / 2, b["sp"] * (t1 + u * .4)


def bits(im, q):
    if q is None or q < 0: return im
    o = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, 3412, 1920); c = cairo.Context(s); c.scale(2, 2); c.translate(WX, 0)
    if q < .24:                                                                                # the break itself: four short strokes and a puff
        u = q / .24; c.set_line_cap(1)
        for a in (-2.5, -1.9, -1.2, .5):
            for col, w in (((.12, .08, .07), 6.5), ((1, .97, .88), 3.2)): c.set_source_rgba(*col, 1 if u < .7 else (1 - u) / .3); c.set_line_width(w); r0, r1 = 22 + 18 * u, 40 + 20 * u; c.move_to(HOLE[0] + r0 * np.cos(a), HOLE[1] + r0 * np.sin(a)); c.line_to(HOLE[0] + r1 * np.cos(a), HOLE[1] + r1 * np.sin(a)); c.stroke()
    for b in BITS:
        x, y, a = fall(b, q)
        if y > b["fl"] - 60: c.save(); c.translate(x, b["fl"] + 4); c.scale(1, .28); c.arc(0, 0, b["r"] * 1.1, 0, 7); c.set_source_rgba(.1, .07, .1, .28); c.fill(); c.restore()
        bit(c, b, x, y, a)
    s.flush(); return o[..., :3]


def torn(k, x, y, d, z):
    """the broken end of the post: gold splinters standing out of it, a bent bolt, the padding coming out. d: -1 up, 1 down."""
    c = k.c
    for q, (u, l) in enumerate(((-8, 13), (-3, 20), (3, 12), (8, 18))): c.move_to(x + (u - 3) * z, y); c.line_to(x + (u + (q % 2 * 4 - 2)) * z, y + d * l * z); c.line_to(x + (u + 3.4) * z, y); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(.12, .08, .07); c.set_line_join(1); c.set_line_width(1.7 * z); c.stroke()
    bit(c, BITS[15], x + 13 * z, y + d * 2 * z, .6, .6 * z); bit(c, BITS[18], x - 12 * z, y + d * 7 * z, .9 if d > 0 else 2.6, .62 * z)


FOC = {"break": (3.4, 196, 578), "tag": (3.3, 268, 338), "pam": (2.7, 98, 425), "robot": (3.1, 316, 455)}


def _clean():
    """Pam's cut-out, seen this near: bits of the sheet's white under her hair and arm, an orange crumb, green at the collar."""
    f = L.S / .60; z = 212 * .62 * f / (L.HEM - L.TOP); x = L.X - 91 * L.S - (L.GRIP[0] - L.BODY) * z - 52; hem = L.FEET + 15 - 70 * f + L.SH; Z, fx, fy = FOC["pam"]
    cu = lambda px, py: (int(((px / 2 - 270) / Z + fx - x) / z + L.BODY), int(((py / 2 - 440) / Z + fy - hem) / z + L.HEM)); im = L.CUT
    def box(a, b, c, d): (u0, v0), (u1, v1) = cu(a, b), cu(c, d); return im[v0:v1, u0:u1]
    for b in ((196, 1078, 292, 1168), (238, 1500, 262, 1560), (606, 1096, 680, 1136)):
        q = box(*b); i = q[..., :3].astype(int); q[(i[..., 0] > 135) & (abs(i[..., 2] - i[..., 0]) < 48) & (i[..., 1] > 135)] = 0
    q = box(190, 1094, 214, 1168); i = q[..., :3].astype(int); q[(i[..., 2] - i[..., 0] > 45)] = 0
    q = box(480, 1130, 600, 1190); i = q[..., :3].astype(int); q[(i[..., 1] > i[..., 2] - 4) & (i[..., 1] > 50) & (i.max(-1) < 235)] = (152, 78, 122, 255)


_clean(); _cl = {}
def closeup(w, u):
    if w in ("pam", "robot"):
        if w not in _cl: _cl[w] = _closeup(w, u)
        return _cl[w]
    return _closeup(w, u)


def _closeup(w, u):
    """the same drawn key, nearer (drawn again at that size: sharp). u: seconds into it."""
    Z, fx, fy = FOC[w]; kb, kt, ka = L.base, L.throne, L.armrest
    def base(c, wide): c.identity_matrix(); c.scale(2, 2); c.translate(270, 440); c.scale(Z, Z); c.translate(-fx, -fy); c.translate(0, L.SH)
    def throne(k, x, feet, s, arms=(-1, 1), word="TOMORROW", ang=0.0):
        kt(k, x, feet, s, arms, word, .30 * np.exp(-u * 1.1) * np.cos(u * 9.5) if w == "tag" else 0.0)
        if w == "break": torn(k, x - 90 * s, feet - 112 * s, -1, s * 1.15)
    def arm(k, s, ang=0.0, side=-1): ka(k, s, ang, side); torn(k, 1 * s, 17 * s, 1, s * 1.15)
    L.base, L.throne, L.armrest = base, throne, (arm if w == "break" else ka)
    try: im = L.still(2)
    finally: L.base, L.throne, L.armrest = kb, kt, ka
    if w == "break":                                                                        # the last crumbs still coming down
        o = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); c.translate(270, 440); c.scale(Z, Z); c.translate(-fx, -fy)
        for b, x0, y0, t0 in ((BITS[1], 196, 548, .02), (BITS[14], 208, 552, .12), (BITS[4], 188, 550, .3), (BITS[19], 202, 548, .44)):
            if u > t0: bit(c, b, x0, y0 + 420 * (u - t0) ** 2, b["sp"] * .4 * (u - t0), .55)
        s.flush(); im = o[..., :3].copy()
    return im



def cctv(im, a):
    """the camera's look, a = how much of it (gone by the time the picture is the film again)."""
    if a <= 0: return im
    q = im.astype(np.float32); g = q.mean(2, keepdims=True); r = (q * .74 + g * .26) * np.array([.94, 1.0, .93]); r[::8] *= .93; r[1::8] *= .93; r = q * (1 - a) + r * a
    b = np.ascontiguousarray(cv2.cvtColor(np.clip(r, 0, 255).astype(np.uint8), cv2.COLOR_BGR2BGRA)); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, b.shape[1], b.shape[0]); c = cairo.Context(s); z = b.shape[1] / 1672
    c.select_font_face("Inter", 0, 1); c.set_font_size(74 * z); c.set_line_join(1); c.move_to(140 * z, 112 * z); c.text_path("CAM 3 · LOBBY"); c.set_source_rgba(0, 0, 0, .75 * a); c.set_line_width(10 * z); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.set_source_rgba(.9, .12, .12, a); c.arc(90 * z, 86 * z, 26 * z, 0, 7); c.fill(); s.flush(); return b[..., :3].copy()


FA, CL = (142, 822, .94), (384, 818, .80)                                                   # Father at the desk's left, the Client in the CEO chair
SEAT = [None]; OPT, MAXW = {}, {}                                                          # blp_3r: a bubble beside the face


def office(pic, lookF=(.25, -1), lookC=(-.25, -1), faceF="hard", faceC="bored", say=None, cam=None, clear=0):
    s, c, k = W.surf(); O, S8 = W.O, W.S8
    if cam: z, (hx, hy), (gx, gy) = cam; c.translate(gx, gy); c.scale(z, z); c.translate(-hx, -hy)
    S8.office_wall(k); x, y, w, h = S8.G; c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, h); c.fill(); keep = O.soft_cords()
    try: S8.glass(k, "none"); O.closed_blinds(k)
    finally: O.pss._cord = keep
    c.set_source_rgba(.45, .38, .28, .16); c.rectangle(x, y, w, h); c.fill()
    W.SP.tv(k, *TV, pic, hang=True)
    if clear > 0:                                                                            # the glass' sheen goes as we go in
        q = np.ascontiguousarray(cv2.cvtColor(pic, cv2.COLOR_BGR2BGRA)); m = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_RGB24, q.shape[1], q.shape[0])
        c.save(); c.rectangle(TV[0], TV[1], TV[2], TV[2] * 9 / 16); c.clip(); c.translate(TV[0], TV[1]); c.scale(TV[2] / q.shape[1], TV[2] * 9 / 16 / q.shape[0]); c.set_source_surface(m, 0, 0); c.paint_with_alpha(clear); c.restore()
    S8.chair(k, CL[0], O.CHAIR[1] + 40, O.CHAIR[2], "D"); dh_cast.LOOK_GAIN[0] = 6.5; dh_cast.FATHER_LID[0] = 6.5
    oc = S8.seated(k, lambda: client_ps.client(k, *CL, "open", faceC, look=lookC)); of = S8.seated(k, lambda: dh_cast.father(k, *FA, face=faceF, look=lookF)); S8.desk(k); SEAT[0] = (oc, of)
    if say:
        speech.series_look(); who, txt = say; speech.MAX_W[0] = 120 if txt.startswith("Friday") else MAXW.get(who, 190); H = heads(oc, of); hx, hy, r = H[who]; ot = [H[q] for q in H if q != who]
        box, tip = speech.draw(k, txt, (hx, hy, r), mouth=(hx, hy + MOUTH[who] * r), others=ot, **OPT.get(who, dict(below=True))); print(who, "box", box, "tip", tip)
    return W.arr(s)


TV = (66, 118, 408); MOUTH = {"client": .45, "father": .52}
def heads(oc, of): return {"client": tuple(oc["head"][:2]) + (62,), "father": tuple(of["head"][:2]) + (55,)}


ease = lambda u: u * u * (3 - 2 * u)
def flap(w, a, t):
    """mouth code from the take's loudness"""
    x, r = VO[w]; i = int((t - a) * r)
    if not 0 <= i < len(x): return None
    v = np.sqrt(np.mean(x[max(0, i - r // 60):i + r // 60] ** 2)) / PK[w]
    return None if v < .10 else "C" if v < .35 else "E" if v < .88 else "A"


VO = {w: sf.read(w + ".wav") for d in DAYS for w in (d.w1, d.w2)}; VO = {w: (x if x.ndim == 1 else x.mean(1), r) for w, (x, r) in VO.items()}
PK = {w: max(np.sqrt(np.mean(x[i:i + r // 30] ** 2)) for i in range(0, len(x) - r // 30, r // 60)) for w, (x, r) in VO.items()}
import client_ob; _f = client_ob._face; CM = [None]; client_ob._face = lambda k, y, face, look, mouth, seed, chin: _f(k, y, face, look, CM[0] or mouth, seed, chin)


def tvshot(t, d):
    a2 = d.say2 + len(VO[d.w2][0]) / VO[d.w2][1]; client_ps.cof.FACES["bored"]["lid"] = .46 + .5 * float(np.interp(t - a2 - .12, (0, .22, .36, .56), (0, 1, 1, 0))) * (d.push > a2 + .5)      # his slow blink in the quiet
    ln = d.bars * BAR; n, f = (1, (t - d.t2) * d.v2) if t < d.t3 else (2, (t - d.t3) * d.v3)
    CM[0] = flap(d.w1, d.say1, t); dh_cast.MOUTH_CODE[0] = flap(d.w2, d.say2, t); s1 = d.say1 + len(VO[d.w1][0]) / VO[d.w1][1] + .12
    u = float(np.clip((t - d.push) / (ln - 1 / FPS - d.push), 0, 1)); e = ease(u); full = 1706 / TV[2]                       # at the end the screen's middle 540 is the frame
    z = full ** e; tx, ty = TV[0] + TV[2] / 2, TV[1] + TV[2] * 9 / 32; q = (z - 1) / (full - 1); g = (tx + (270 - tx) * q, ty + (480 - ty) * q)
    w0 = 1920 * 1.06; pw = w0 + (3412 - w0) * e                       # the camera on the wall is close at first and widens to the lobby as we go in
    pw = min(3412., pw); ph = pw * 9 / 16; cx = X0 + 960 + (1706 - X0 - 960) * e; cy = Y0 + 540 + (960 - Y0 - 540) * e; x0 = int(np.clip(cx - pw / 2, 0, 3412 - pw)); y0 = int(np.clip(cy - ph / 2, 0, max(0, 1920 - ph)))
    pic = bits(wide(n, f), t - SNAP(d) if n == 1 or f < 30 else None)[y0:y0 + int(ph), x0:x0 + int(pw)]; pic = cv2.resize(pic, (1706, 960), interpolation=cv2.INTER_AREA) if z < 2 else pic
    pic = cctv(pic, 1 - float(np.clip((e - .45) / .45, 0, 1)))
    say = ("client", d.client) if d.say1 <= t < max(s1, d.say1 + 1.0) else ("father", d.father) if d.say2 <= t < d.hush else None
    side = d.say2 - .35 <= t < d.say2 + .15                                                  # Father's eyes go to him before he answers, and back
    return office(pic, faceF="hard", say=say, cam=(z, (tx, ty), g) if u > 0 else None, lookC=(-.25, -1), lookF=(1, -.1) if side else (.25, -1), clear=float(np.clip((e - .45) / .45, 0, 1)))


def frame(t):
    i = max(j for j in range(len(DAYS)) if START[j] <= t + 1e-6); d = DAYS[i]; t -= START[i]
    for a, b, w in d.close:
        if a <= t < b: return closeup(w, t - a)
    if t < d.t2: return live(0, d.f1 * min(1, t / .25) + t * d.v1, t - SNAP(d))
    if t < d.office: return live(1, (t - d.t2) * d.v2, t - SNAP(d))
    return tvshot(t, d)


if __name__ == "__main__":
    print("days", START)
    if STILLS and not DST.endswith("mp4"):
        for t in STILLS: cv2.imwrite(DST % f"{t:05.2f}", frame(t))
        sys.exit()
    a, b = [round(v) for v in STILLS] if STILLS else (0, round(END * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait()
