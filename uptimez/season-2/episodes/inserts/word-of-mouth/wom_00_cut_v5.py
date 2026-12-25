"""Word of Mouth #0 "Get me this client": v5: Don finishes, a silence, Vale gets the idea, and only then the wall breaks (his note 23 Dec, 13:16): it opens on the TV (E02's fallen window, his ask 23 Dec); code only, no credits. 1080x1920, 30 fps, a loop.
    python3 wom_00_cut_v5.py [A|B]  (his answer to "Dinner?": A "Obviously.", B "Yes, Ruby.")  -> board/wom_00_v5_<A|B>.mp4 + the checks (exit 1 on a fault)"""
import os, sys, json, subprocess, cairo, cv2, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); S2 = os.path.join(UZ, "season-2"); VD = os.path.join(S2, "location-pack", "vale"); ARG = "bm_george"; ANS = sys.argv[1] if len(sys.argv) > 1 else "A"; sys.argv = sys.argv[:1]
sys.path[:0] = [VD, H, os.path.join(UZ, "src")]
import vale_people_v1 as P, vale_plates_v1 as R, vale_set_v2 as V, vale_sting_phone_v1 as PH, speech, speech_gate
from vale_people_v1 import surf, over, C
speech.series_look(); FPS, SR, W, HH = 30, 48000, 1080, 1920; C2 = 48; HOLD = 48; SAID = C2 + 60; TH = C2 + 69 + HOLD; IDEA = SAID + 9; E = R.EDGE["living"] + 1; X, K = 292, .78
VO = lambda n: sf.read(os.path.join(H, "voices00", n + ".wav"))


def up(a, sr):
    import scipy.signal as s; return s.resample_poly(a, SR, sr).astype(np.float32)


def tight(a, sr):
    e = np.array([np.abs(a[i:i + sr // 100]).max() for i in range(0, len(a), sr // 100)]); on = np.nonzero(e > .02)[0]; return a[max(0, on[0] * (sr // 100) - sr // 50):(on[-1] + 4) * (sr // 100)]


v, sr = VO("vale_" + ARG); q = np.abs(v) < 1e-4; run = 0; cutp = None                                            # the audition file holds both lines with 0.35 s between
for i in range(len(v)):
    run = run + 1 if q[i] else 0
    if run == int(.3 * sr):
        cutp = i; break
ANSWER = {"A": ("vale_obviously", "Obviously."), "B": ("vale_yes_ruby", "Yes, Ruby.")}[ANS]
LINES = {"vale4": up(tight(*VO(ANSWER[0])), 24000), "vale1": up(tight(v[:cutp], sr), sr), "vale2": up(tight(v[cutp:], sr), sr), "ruby1": up(tight(*VO("ruby_the_bald_one")), 24000), "dinner": up(tight(*VO("ruby_dinner_q")), 24000), "ruby2": up(tight(*VO("ruby_wear_something")), 24000), "vale3": up(tight(*VO("vale_whos_paying")), 24000), "ruby3": up(tight(*VO("ruby_he_is")), 24000), "don1": VO("don_uptimez_found_me")[0].astype(np.float32), "don2": VO("don_if_it_found_me")[0].astype(np.float32)}
LEN = {k: len(a) / SR for k, a in LINES.items()}
#        id, start pad, line, tail
SHOTS = [("s1", (TH + 80) / 30, None, 0), ("s3", .20, "vale1", .06), ("s4", .14, "ruby1", .08), ("s5", .12, "vale2", .08), ("s6a", .14, "dinner", .12), ("sv", .52, "vale4", .10), ("s6", .40, "ruby2", .24), ("s8", .22, "vale3", .10), ("s9", .18, "ruby3", .60), ("s7", 1.4, None, 0)]
T, t = {}, 0
for n, pad, line, tail in SHOTS:
    d = round((pad + (LEN[line] if line else 0) + tail) * FPS); T[n] = (t, d, line, t + round(pad * FPS)); t += d
N = t; DIN = T["s6a"][3]; ON = T["s6"][0] + 6                                        # the on-air smile goes on


LIPS = json.load(open(os.path.join(H, "voices00", "lips.json"))) if os.path.exists(os.path.join(H, "voices00", "lips.json")) else {}


def lips(line, f0, f):
    """the mouth shape at film frame f, from the phonemes (wom_00_lips.py): "" at rest."""
    t = (f - f0) / FPS; return next((c for a, b, c in LIPS[line] if a <= t < b), "")


# ------------------------------------------------------------------ the room
TV, _c = [], cv2.VideoCapture(os.path.join(H, "board", "wom_00_tv.mp4"))                                           # wom_00_tv_v1.py; its last frame = its frame 0
while True:
    _ok, _f = _c.read()
    if not _ok:
        break
    TV.append(_f)
END = len(TV) - 1; TIGHT = (116, 150, 850)                                                                      # the TV whole and his face under it


base = R.load(("living", 1)); _z = base[690:960, 590:730].copy(); _g = cv2.cvtColor(_z, cv2.COLOR_BGR2GRAY); _m = ((cv2.GaussianBlur(_g, (0, 0), 14).astype(int) - _g) > 9).astype(np.uint8); _m[:34] = 0      # the painted crack is filled in: the wall is whole until the crash
base[690:960, 590:730] = cv2.inpaint(_z, cv2.dilate(_m, np.ones((7, 7), np.uint8)), 7, cv2.INPAINT_TELEA)
CRK = [(0, .75, ((652, 700), (640, 752), (690, 806), (662, 868), (722, 936), (698, 1000), (742, 1076))), (.25, .8, ((690, 806), (748, 826), (764, 880), (806, 904))), (.45, 1, ((722, 936), (664, 962), (652, 1012))), (.55, 1, ((698, 1000), (770, 1022), (790, 1062))), (.3, .9, ((640, 752), (596, 782), (572, 764), (534, 822), (548, 872), (516, 912)))]                      # the last one reaches the close shots


def crackle(img, u):
    """the wall gives with the TV's window: from under the TV down, with branches (u 0..1)."""
    b, s, c = surf(); c.set_line_join(0); c.set_line_cap(1)
    for a0, a1, P_ in CRK:
        q = min(1, max(0, (u - a0) / (a1 - a0)))
        if q <= 0:
            continue
        L_ = [np.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(P_, P_[1:])]; left = q * sum(L_); pts = [P_[0]]
        for (p0, p1), l in zip(zip(P_, P_[1:]), L_):
            k = min(1, left / l); pts.append((p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k)); left -= l
            if left <= 0:
                break
        for w, col, dx in ((5, (.80, .77, .71), 3), (6 if a0 == 0 else 4.5, (.20, .16, .14), 0)):
            c.set_line_width(w); c.set_source_rgb(*col); c.move_to(pts[0][0] + dx, pts[0][1] + dx); [c.line_to(x + dx, y + dx) for x, y in pts[1:]]; c.stroke()
    s.flush(); return over(img, b)


_room = {}


def room(k, ck):
    if (k, ck) not in _room:
        _room.clear(); _room[(k, ck)] = V.s2_tv.on_plate(crackle(base.copy(), ck) if ck else base.copy(), TV[k], hang=True, std=V.s2_tv.STD)
    return _room[(k, ck)].copy()


def sit(body, hand, line_y, k=END, x=X, dy=0, ck=1):
    img = room(k, ck); r = cv2.resize(body, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); V.blit(img, r[: int(line_y * K) + 6], int(x - C / 2 * K), E - int(round(line_y * K)) + dy); img[E:] = base[E:]
    h = cv2.resize(hand, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); V.blit(img, h, int(x - C / 2 * K), E - int(round(line_y * K))); return img


P.CAST["dust_out"] = ("31b_vale_moves_A.jpg", 1); flat, d_in, d_out = P.who("vale"), P.who("vale_dust"), P.who("dust_out")


def head(onto, frm):
    """the turned head of the dust cell on another body: the cells share the neck and the scarf; the hands beside the jaw stay with their body."""
    o = onto.copy(); o[60:395, 280:712] = frm[60:395, 280:712]; o[395:428, 290:690] = frm[395:428, 290:690]; o[428:500, 290:628] = frm[428:500, 290:628]; return o


def smirk(u):
    """one corner goes up (u 0..1): the line redrawn on his own face, with the crease in the cheek."""
    o = flat[0].copy(); x0, y0, x1, y1 = 452, 392, 588, 462; q = o[372:386, 470:500, :3].reshape(-1, 3); r_ = o[y0:y1, x0:x1]; m = cv2.dilate((r_[..., :3].sum(2) < 400).astype(np.uint8), np.ones((7, 7), np.uint8)); m[52:] = 0; r_[m > 0, :3] = np.median(q, 0)
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, o.shape[1], o.shape[0]); c = cairo.Context(s_); c.set_line_cap(1); c.set_source_rgb(.16, .09, .06); c.set_line_width(5.5)
    c.move_to(468, 425 + 3 * u); c.curve_to(495, 430 + 5 * u, 535, 428 + 3 * u, 562 + 10 * u, 419 - 17 * u); c.stroke(); c.set_line_width(4); c.move_to(558 + 10 * u, 411 - 18 * u); c.curve_to(565 + 10 * u, 413 - 18 * u, 567 + 10 * u, 420 - 17 * u, 564 + 10 * u, 428 - 16 * u); c.stroke()
    s_.flush(); a = np.ndarray((o.shape[0], o.shape[1], 4), np.uint8, s_.get_data()).astype(np.float32); al = a[..., 3:] / 255; o[..., :3] = (o[..., :3] * (1 - al) + a[..., :3]).astype(np.uint8); return o


SMIRK = [flat[0]] + [smirk(u) for u in (.35, .75, 1.0)]; BLINK = PH.patch(flat[0], PH.src["shut"], (398, 306, 632, 372))
def idea(u, look=1):
    """it hits him: the lids fly up, the eyes go to the TV's side, the brow with them, and the corner of the mouth starts (u 0..1)."""
    o = SMIRK[1 if u < 1 else 2].copy(); sk = np.median(o[372:386, 470:500, :3].reshape(-1, 3), 0); y0, y1 = 240, 372
    m = np.zeros(o.shape[:2], np.uint8); z = o[y0:y1, 398:636, :3]; m[y0:y1, 398:636] = (np.abs(z.astype(int) - sk).max(2) > 26); m[:, 497:532] = 0; m[y0:256, 398:500] = 0; m = cv2.dilate(m, np.ones((5, 5), np.uint8)); m[312:, 494:535] = 0; o[m > 0, :3] = sk
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, o.shape[1], o.shape[0]); c = cairo.Context(s_); ink = (.13, .08, .06)
    for ex, ey in ((456, 324), (567, 321)):
        c.save(); c.translate(ex, ey); c.scale(33, 33 + 4 * u); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(6); c.stroke(); c.arc(ex + 9 * look, ey - 12 * u, 14, 0, 7); c.fill()
    c.set_source_rgb(.03, .03, .03)
    for P_ in (((405, 276), (418, 262), (482, 256), (484, 270)), ((536, 262), (594, 238), (618, 254), (594, 254), (540, 277))):
        c.move_to(P_[0][0], P_[0][1] - 12 * u); [c.line_to(x, y - 12 * u) for x, y in P_[1:]]; c.close_path(); c.fill()
    s_.flush(); a = np.ndarray((o.shape[0], o.shape[1], 4), np.uint8, s_.get_data()).astype(np.float32); al = a[..., 3:] / 255; o[..., :3] = (o[..., :3] * (1 - al) + a[..., :3]).astype(np.uint8); return o


THINK = [idea(.5), idea(1.)]
turned = head(flat[0], d_in[0]); out_turned = head(d_out[0], d_in[0])
SH = (int(X + (652 - 512) * K), E - int((847 - 462) * K))                                                         # his shoulder in the room


def bits(img, L):
    if not L:
        return img
    b, s, c = surf()
    for x, y, k, a, dust in L:
        if dust:
            c.arc(x, y, k, 0, 7); c.set_source_rgba(*CHIP, a); c.fill(); continue
        c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.move_to(-24, 5)
        for p in ((-11, -17), (12, -15), (25, 2), (10, 15), (-12, 14)):
            c.line_to(*p)
        c.close_path(); pth = c.copy_path(); c.restore(); V.fs(c, CHIP, 4)
        if k > 1.2:                                                                                                    # the big piece: a lump of plaster with a broken grey edge and grit, not a slip of paper
            c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.move_to(-23, 5); [c.line_to(*p) for p in ((-11, 13), (10, 14), (24, 2), (12, 5), (-6, 4))]; c.close_path(); c.set_source_rgb(.62, .58, .52); c.fill()
            c.set_source_rgb(.45, .41, .37); [(c.arc(px_, py_, r_, 0, 7), c.fill()) for px_, py_, r_ in ((-8, -8, 1.7), (4, -9, 1.2), (11, -3, 1.6), (-2, -2, 1.1), (-13, -1, 1.2))]; c.set_line_width(1.1); c.move_to(-4, -16); c.line_to(0, -8); c.line_to(-3, -3); c.stroke(); c.restore()
    s.flush(); return over(img, b)


rng = np.random.default_rng(5); PUFF = rng.uniform(-1, 1, (9, 2)); LAND, F1, F2 = 11, 33, 39; BIG = 2.1; CHIP = (.95, .93, .88); PX, PY = SH[0] + 48, SH[1] - 36


def s1(f0):
    f = f0 - TH - 2                                                                                                # the TV's crash shakes his ceiling too
    b, h, ln = flat; dy = 0; L = []
    if 3 <= f < LAND:
        u = (f - 3) / (LAND - 3); L.append((PX, -40 + (PY + 40) * u * u, BIG, u * 3, 0))
    elif LAND <= f < F1:
        L.append((PX, PY + (5 if f < LAND + 2 else 0), BIG, 3.0, 0))
    if LAND <= f < LAND + 20:
        u = (f - LAND) / 20; dy = 8 if f < LAND + 2 else 4 if f < LAND + 4 else 0
        L += [(PX + (.15 + abs(p[0])) * 190 * u ** .5, PY - 30 - (1 + p[1]) * 85 * u ** .5, 34 * (1 - u) + 8, .62 * (1 - u), 1) for p in PUFF]
        L += [(PX + sx * 190 * u, PY - v_ * u + 640 * u * u, k_, sp * u, 0) for sx, v_, k_, sp in ((.2, 180, .8, 6), (.7, 330, .45, -9), (1.0, 150, .6, 4), (1.7, 260, .35, 11))]
    if any(q <= f0 < q + (5 if q > 60 else 3) for q in (22, SAID + 1)):                                                                          # he blinks at Don, and slowly at "it can find you", said to the end
        b = BLINK
    if IDEA <= f0 < TH - 1:                                                                                          # ...and it hits him
        b = THINK[0 if f0 < IDEA + 2 else 1]
    if f >= 53:                                                                                                    # the idea: one corner goes up, and he reaches for the phone
        b = SMIRK[min(3, (f - 53) // 2 + 1)]
    dy += 7 if 24 <= f < 27 else 0                                                                                 # he gathers himself before the hand comes up
    if 17 <= f < 27:
        b = turned
    elif 27 <= f < F1 or F1 + 3 <= f < F2 or F2 + 3 <= f < 49:
        b, h, ln = d_in
    elif F1 <= f < F1 + 3 or F2 <= f < F2 + 3:
        b, h, ln = out_turned, d_out[1], d_out[2]
    if F1 <= f < F1 + 13:
        u = (f - F1) / 13; L.append((PX + 60 + 800 * u, PY - 20 - 300 * u + 380 * u * u, BIG, 3 + 9 * u, 0))
    if F2 <= f < F2 + 10:
        u = (f - F2) / 10; L += [(PX + 40 + s_ * 320 * u, PY - 100 * u + 160 * u * u, .7, 6 * u, 0) for s_ in (.5, 1)]
    e_ = lambda q: q * q * (3 - 2 * q); u = e_(min(1, f0 / 60)) * (1 - e_(min(1, max(0, (f0 - TH + 1) / 9)))); im = bits(sit(b, h, ln, f0, dy=dy, ck=min(1, max(0, (f0 - TH + 1) / 7))), L); j = [0, 9, -7, 4, -2][f0 - TH] if 0 <= f0 - TH < 5 else 0
    z = min(1, max(0, (f - 26) / 10)); z = z * z * (3 - 2 * z)                                                         # in to his face: the camera is his, not the TV's; it lands on the phone shot's frame
    if z:
        return crop(im, -8 * z, 700 * z, 1080 - 440 * z)
    return crop(im, TIGHT[0] * u, TIGHT[1] * u + j, 1080 - (1080 - TIGHT[2]) * u) if u or j else im


def crop(im, x, y, w):
    return cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, W / w, -y * W / w]]), (W, HH), borderMode=cv2.BORDER_REPLICATE, flags=cv2.INTER_CUBIC if w < W else cv2.INTER_AREA)


# ------------------------------------------------------------------ lines
BUB = {}


def bubble(shot, img, text, face, mouth, chin):
    if shot not in BUB:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c = cairo.Context(s); c.scale(2, 2); box, tip = speech.draw(c, text, face, mouth=mouth, chin=chin, below=True); s.flush()
        a = np.ndarray((HH, W, 4), np.uint8, s.get_data()).copy(); BUB[shot] = (a, box, tip)
    a = BUB[shot][0].astype(np.float32); return (img * (1 - a[..., 3:] / 255) + a[..., :3]).astype(np.uint8)


VF, VM, VC = (257, 275, 115), (257, 364), (258, 384); RF, RM, RC = (232, 227, 130), (240, 310), (238, 345)
ART = {n: cv2.imread(os.path.join(H, "board", "ruby", n + ".png")) for n in ("base_X", "base_blink", "base_C", "base_A", "base_E", "base_O", "base_M", "base_U", "base_F", "onair_U", "onair_F", "onair_X", "onair_A", "onair_E", "onair_O", "onair_C", "onair_M")}
_w = (ART["base_X"].max(2) < 95).astype(np.uint8); _w = cv2.morphologyEx(_w, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); _n, _l, _st, _ = cv2.connectedComponentsWithStats(1 - _w, connectivity=4)
_bg = np.zeros(_l.shape, np.uint8)
for _p in ((10, 10), (1070, 10), (1070, 700), (900, 640), (20, 400), (1000, 900)):                                    # what is round her: the studio, up to her ink line
    _bg |= (_l == _l[_p[1], _p[0]]).astype(np.uint8)
FIG = 1 - _bg; _n, _l, _st, _ = cv2.connectedComponentsWithStats(FIG); FIG = (_l == _l[430, 480]).astype(np.uint8); FIG[1000:] = 0; _o = cv2.morphologyEx(FIG, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); FIG = FIG & cv2.dilate(_o, np.ones((5, 5), np.uint8))        # the thin lines of the wall behind her are not hers
BACK = cv2.inpaint(ART["base_X"], cv2.dilate(FIG, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA) if 1 else 0; FA = cv2.GaussianBlur(FIG.astype(np.float32), (0, 0), .8)
_yy, _xx = np.mgrid[0:1920, 0:1080].astype(np.float32); _ws = np.clip((800 - _yy) / 190, 0, 1); _ws = _ws * _ws * (3 - 2 * _ws)
_rc = {}


def ruby(n, deg=0.):
    """her painted figure with the head tipped by deg about the neck (hair, phone and hand go with it), the studio behind her still."""
    deg = round(deg * 4) / 4
    if (n, deg) not in _rc:
        im = ART[n]
        if deg:
            a = np.deg2rad(deg) * _ws; dx, dy = _xx - 480, _yy - 700; mx, my = 480 + dx * np.cos(a) + dy * np.sin(a), 700 - dx * np.sin(a) + dy * np.cos(a); mx, my = mx.astype(np.float32), my.astype(np.float32); fg = cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = cv2.remap(FA, mx, my, cv2.INTER_LINEAR)[..., None]
            o = np.where(_yy[..., None] < 1000, BACK * (1 - al) + fg * al, im); o = o * 1.; b_ = np.clip((_yy - 960) / 38, 0, 1)[..., None]; im = (o * (1 - b_) + ART[n] * b_).astype(np.uint8)
        _rc[(n, deg)] = crop(im, 40, 0, 1000)
    return _rc[(n, deg)]


ease = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))
cache = {}


def cross(im):
    """he can't believe she had to ask: the brows down to the nose (over the close shot, px)."""
    im = im.copy(); q = im[500:516, 480:512].reshape(-1, 3); sk = np.median(q, 0)
    for x0, y0, x1, y1 in ((364, 516, 476, 558), (532, 526, 646, 558)):
        r = im[y0:y1, x0:x1]; m = (r.sum(2) < 330).astype(np.uint8); m = cv2.dilate(m, np.ones((9, 9), np.uint8)); r[m > 0] = sk; im[y0:y1, x0:x1] = r
    b, s, c = surf(); c.set_source_rgb(.05, .04, .04)
    for P_ in (((366, 520), (376, 536), (484, 578), (486, 560)), ((644, 526), (634, 541), (528, 580), (527, 562))):
        c.move_to(*P_[0]); [c.line_to(*p_) for p_ in P_[1:]]; c.close_path(); c.fill()
    s.flush(); return over(im, b)


NEAR = {"s3": 600, "s5": 560, "sv": 480, "s8": 530}                                                                # each time a little nearer; the face keeps its place on screen


def vale_close(mouth, shut, angry=0, w=640):
    k = (mouth, shut, angry, w)
    if k not in cache:
        b = PH.patch(PH.body, PH.src[mouth], PH.MOUTH); b = PH.patch(b, PH.src["shut"], PH.EYES) if shut else b; r_ = sit(b, PH.hand, PH.T, x=300)
        if angry:                                                                                                       # drawn on the 640 crop, and taken back into the room
            z = cross(crop(r_, 0, 700, 640)); q = cv2.resize(z[460:600, 340:680], None, fx=640 / 1080, fy=640 / 1080, interpolation=cv2.INTER_AREA); y_, x_ = 700 + round(460 * 640 / 1080), round(340 * 640 / 1080); r_[y_:y_ + q.shape[0], x_:x_ + q.shape[1]] = q
        cache[k] = crop(r_, 305 - 514 * w / 1080, 1026 - 550 * w / 1080, w)
    return cache[k]


def frame(f):
    n = [s for s in T if T[s][0] <= f < T[s][0] + T[s][1]][0]; t0, d, line, l0 = T[n]; g = f - t0; said = line and l0 - 2 <= f < l0 + round(LEN[line] * FPS) + 8
    if n == "s1":
        return s1(g)
    if n == "s7":
        L = [(PX + x, (g - s_) ** 2 * 5.2 - 40, .5, g * .5, 0) for x, s_ in ((-26, 4), (34, 8), (6, 11)) if 0 <= g - s_ < 24 and (g - s_) ** 2 * 5.2 - 40 < PY + 10 and g < d - 1]                # crumbs: the next piece is coming (= frame 0)
        im = bits(sit(SMIRK[3] if g < 17 else SMIRK[1] if g < 19 else flat[0], flat[1], flat[2], C2 + 127 + HOLD + g if g < 32 else END, ck=min(1, max(0, (18 - g) / 7))), L)      # still pleased, until the crumb goes past; the signal breaks, the show is back as if nothing, and round it goes
        return im
    if n in ("s3", "s5", "s8", "sv"):
        m = {"": "closed", "M": "closed", "A": "open", "O": "open", "E": "mid"}.get(lips(line, l0, f), "mid"); im = vale_close(m, 1 <= g < l0 - t0 + 10 if n == "s5" else 6 <= g < 9 if n == "sv" else 0, n == "sv" and g >= 4, NEAR[n]); k = 640 / NEAR[n]; at_ = lambda y: 275 + (y - 275) * k; return bubble(n, im, {"s3": "Ruby. Get me this client.", "s5": "The one who pays him.", "s8": "Who's paying?", "sv": ANSWER[1]}[n], (257, 275, 115 * k), (257, at_(364)), (258, at_(384))) if said else im
    c = lips(line, l0, f); c = c or "X"
    if n == "s4":                                                                                                  # her head tips: which one?
        return (lambda im: bubble(n, im, "The bald one?", RF, RM, RC) if said else im)(ruby("base_" + c if c != "X" or g not in (2, 3, 4) else "base_blink", 3 * ease((g - 3) / 7)))
    if n == "s6a":                                                                                                # a flat "Dinner?", tipped the other way
        return (lambda im: bubble(n, im, "Dinner?", RF, RM, RC) if said else im)(ruby("base_" + c, 3 - 5.5 * ease((g - 1) / 7)))
    if n == "s6":                                                                                                  # a blink, the head comes up straight, and the on-air smile
        d_ = -2.5 * (1 - ease(g / 6)) + 1.5 * np.sin(np.pi * min(1, max(0, (g - 5) / 7))) - 2 * ease((f - l0 - 18) / 12); im = ruby(("onair_" + c) if f >= ON else "base_blink" if 1 <= g else "base_X", d_)
        return bubble(n, im, "I'll wear something expensive.", RF, RM, RC) if said else im
    off = t0 + d - 9; im = ruby("onair_" + c if f < off else "base_X", -2 + 2 * ease((f - off + 1) / 4)); return bubble(n, im, "He is.", RF, RM, RC) if said and f < off else im      # s9: still smiling; it goes off with the click


# ------------------------------------------------------------------ sound
def mix():
    a = np.zeros(int(N / FPS * SR) + SR // 2, np.float32); r = np.random.default_rng(1); at = lambda f, x, g=1.0: a.__setitem__(slice(int(f / FPS * SR), int(f / FPS * SR) + len(x)), a[int(f / FPS * SR):int(f / FPS * SR) + len(x)] + g * x[: len(a) - int(f / FPS * SR)])
    tt = lambda d: np.arange(int(d * SR)) / SR; import scipy.signal as s; bp = lambda x, lo, hi: s.sosfilt(s.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32)
    a += bp(r.normal(0, 1, len(a)), 60, 500) * .004
    x = tt(.09); at(TH + 3, bp(r.normal(0, 1, len(x)), 1500, 6000) * np.exp(-x * 60), .5)                                       # the ceiling cracks
    x = tt(.25); at(TH + 2 + LAND, np.sin(2 * np.pi * 95 * x * np.exp(-x * 3)) * np.exp(-x * 22) + .5 * bp(r.normal(0, 1, len(x)), 300, 3000) * np.exp(-x * 30), .55)
    x = tt(.4); at(TH + 4 + LAND, bp(r.normal(0, 1, len(x)) * (r.random(len(x)) > .985), 1500, 7000) * np.exp(-x * 8), .8)          # crumbs
    for f, g in ((TH + 2 + F1, .5), (TH + 2 + F2, .32)):
        x = tt(.10); at(f, bp(r.normal(0, 1, len(x)), 900, 5000) * np.sin(np.pi * x / .10) ** 2, g); y = tt(.02); at(f, bp(r.normal(0, 1, len(y)), 1800, 6000) * np.exp(-y * 250), g)
    at(TH + 18 + F1, bp(r.normal(0, 1, SR // 8), 200, 1500) * np.exp(-tt(.125) * 40), .22)
    x = tt(.24); at(T["s3"][0], np.sin(2 * np.pi * 425 * x) * np.minimum(1, np.minimum(x, .24 - x) * 60), .09)                   # the line rings once
    x = tt(.03); at(T["s4"][0], bp(r.normal(0, 1, len(x)), 1000, 5000) * np.exp(-x * 160), .35)
    x = tt(.7); at(ON, (np.sin(2 * np.pi * 2093 * x) + .5 * np.sin(2 * np.pi * 3136 * x)) * np.exp(-x * 7), .07)              # the smile goes on
    x = tt(.05); at(T["s9"][0] + T["s9"][1] - 9, np.sin(2 * np.pi * 170 * x) * np.exp(-x * 90) + bp(r.normal(0, 1, len(x)), 800, 4000) * np.exp(-x * 200), .35)
    for g_ in (2, 7, 10, 17, 21):
        x = tt(.05); at(T["s7"][0] + g_, bp(r.normal(0, 1, len(x)), 1500, 6000) * np.exp(-x * 90), .22)                      # the ceiling again
    for n in T:
        if T[n][2]:
            y = LINES[T[n][2]]; y = y / np.sqrt((y ** 2).mean()) * .11; at(T[n][3], y)
    x = tt(.32); at(TH, bp(r.normal(0, 1, len(x)) * (r.random(len(x)) > .97), 700, 6500) * np.exp(-x * 7), 1.6)                             # his wall cracks with it
    x = tt(.24); at(T["s7"][0] + 11, (bp(r.normal(0, 1, len(x)) * (r.random(len(x)) > .97), 900, 6500) * np.exp(-x * 9))[::-1], .8)             # and shuts when the show is back
    x = tt(.42); at(T["sv"][0] + 4, bp(r.normal(0, 1, len(x)), 500, 2600) * np.sin(np.pi * x / .42) ** 1.5, .16)                      # he breathes out through the nose
    for k, f in (("don1", 3.6), ("don2", C2 + 1.8)):
        y = LINES[k]; at(f, bp(y / np.sqrt((y ** 2).mean()) * .13, 200, 7000))
    e = sf.read(os.path.join(H, "board", "wom_00_tv.wav"))[0].astype(np.float32); x = bp(e[int(1.42 * SR): int(((T["s1"][1] - C2 - HOLD) / FPS) * SR)], 90, 5500); x[-2400:] *= np.linspace(1, 0, 2400); at(C2 + HOLD + 1.42 * FPS, x, .8)       # after the silence: E02's own CRACK, crash and Ruby's line, through the TV
    for a0, f in ((.48, C2 + 21), (.98, C2 + 42)):
        x = bp(e[int(a0 * SR):int((a0 + .2) * SR)], 300, 5500) * np.linspace(1, 0, int((a0 + .2) * SR) - int(a0 * SR)); at(f, x, .22)                                                                  # two small ticks under the line
    m = subprocess.run(["ffmpeg", "-v", "error", "-ss", "4", "-t", "5", "-i", os.path.join(S2, "music-bank", "ruby", "good-morning-ruby-theme-a.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = bp(np.frombuffer(m, np.float32)[: int(SAID / FPS * SR)], 350, 3200)
    m = m / np.sqrt((m ** 2).mean()) * .017; m[:1200] *= np.linspace(0, 1, 1200); m[-1500:] *= np.linspace(1, 0, 1500); at(0, m)                                                                        # the show's theme, thin, until he has said it; then nothing
    x = tt(.9); at(IDEA, (np.sin(2 * np.pi * 1568 * x) + .4 * np.sin(2 * np.pi * 3140 * x) + .2 * np.sin(2 * np.pi * 4704 * x)) * np.exp(-x * 6), .075)                                                      # ting
    x = bp(e[int(4.25 * SR):int(4.95 * SR)], 200, 5500); x[-1200:] *= np.linspace(1, 0, 1200); at(T["s7"][0], x, .5)
    return a[: int(N / FPS * SR)]


if __name__ == "__main__":
    OUT = os.path.join(H, "board"); wav, mp4 = os.path.join(OUT, "wom_00_v5.wav"), os.path.join(OUT, "wom_00_v5_%s.mp4" % ANS); sf.write(wav, mix(), SR); bad = []
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", wav, "-af", "loudnorm=I=-13:TP=-2:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    keep, pick = {}, [0, 20, SAID - 4, SAID + 3, IDEA + 10, SAID + 32, C2 + 10, C2 + 45, TH - 7, TH + 1, TH + 6, TH + 10, TH + 16, TH + 26, TH + 36, TH + 42, TH + 57, TH + 70, 23, T["s3"][3] + 14, T["s4"][3] + 10, T["s5"][3] + 6, DIN + 8, T["sv"][0] + 3, T["sv"][0] + 13, T["sv"][3] + 8, ON - 3, ON + 3, T["s6"][3] + 12, T["s6"][3] + 40, T["s8"][3] + 8, T["s9"][3] + 8, T["s9"][0] + T["s9"][1] - 4, T["s7"][0] + 6, T["s7"][0] + 24, T["s7"][0] + 36, N - 1]; first = last = None
    for f in range(N):
        i = frame(f); p.stdin.write(i.tobytes()); first = i if f == 0 else first; last = i
        if f in pick:
            keep[f] = cv2.resize(i, (324, 576), interpolation=cv2.INTER_AREA)
    p.stdin.close(); p.wait(); d = np.abs(first.astype(int) - last).mean(); bad += ["seam %.2f" % d] if d > .5 else []
    for s, (_, box, tip) in BUB.items():
        print("bubble", s, [round(v) for v in box], "tip", [round(v) for v in tip]); bad += [s + " bubble off the safe area"] if box[0] < 18 or box[2] > 522 or box[3] > 720 else []
    print("length %.2f s" % (N / FPS), {k: (round(v[0] / FPS, 2), round(v[1] / FPS, 2)) for k, v in T.items()}, "| faults:", bad or 0); r = [keep[k] for k in pick]; r += [np.full_like(r[0], 255)] * (-len(r) % 8); cv2.imwrite("/tmp/g.png", np.vstack([np.hstack(r[k:k + 8]) for k in range(0, len(r), 8)])); sys.exit(bool(bad))
