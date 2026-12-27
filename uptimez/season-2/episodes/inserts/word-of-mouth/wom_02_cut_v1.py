"""Toothgate, rough cut v1 (Tomas 26 Dec 17:06 "darom"): board v4 moving, with voices, lips and sound. 30 fps.
    RW=.. E02_CUT=.. KOKORO_DIR=/tmp/kkm python3 wom_02_cut_v1.py out.mp4 | sheet f f f .. | sound"""
import os, sys, math, json, subprocess
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import cv2, numpy as np, soundfile as sf, scipy.signal as sg, cairo
import wom_02_board_v4 as D, wom_01_alive as AL, wom_02_ruby as RB, wom_02_bite as BT
sys.path.insert(0, os.path.join(D.S2, "episodes", "02-risen")); import e02_lips as LP
H = os.path.dirname(os.path.abspath(__file__)); W, HH, FPS, SR = 1080, 1920, 30, 48000
OLD, U, V, Q, B, TV, Rig = D.OLD, D.U, D.V, D.Q, D.B, D.TV, D.Rig
VO = {n[:-4]: sf.read(os.path.join(H, "voices02", n))[0].astype(np.float32) for n in os.listdir(os.path.join(H, "voices02")) if n.endswith(".wav")}; LIP = json.load(open(os.path.join(H, "voices02", "lips.json"))); LEN = {k: len(v) / SR for k, v in VO.items()}
eo = lambda x: 1 - (1 - min(1., max(0., x))) ** 3
sm = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., x)))

# ---- the timing: shot, frames; a line starts `at` frames into its shot
SH = [("1", 52), ("2", 55), ("3", 25), ("4", 20), ("5", 62), ("6", 85), ("7a", 33), ("7b", 36), ("8", 42), ("9", 97), ("10", 88), ("12", 22), ("13", 14 + math.ceil(LEN["client_back"] * 30) + 3), ("14", 4 + math.ceil(LEN["client_for_tooth"] * 30) + 3), ("15", 4 + math.ceil(LEN["benny_repeat"] * 30) + 31)]
T = {}; _f = 0
for n, d in SH: T[n] = (_f, d); _f += d
N = _f
SAY = {"ruby_whose": ("1", 7), "benny_soft": ("2", 5), "benny_sorry": ("6", 4), "benny_replace": ("6", 48), "client_my_tooth": ("7a", 5), "benny_bagel": ("7b", 7), "ruby_business": ("8", 6), "benny_fantastic": ("9", 4), "benny_one": ("10", 12), "benny_another": ("10", 48), "client_back": ("13", 12), "client_for_tooth": ("14", 3), "benny_repeat": ("15", 4)}
TEXT = {"ruby_whose": "Whose tooth is this?", "benny_soft": "It was soft yesterday!", "benny_sorry": "Sir, I'm SO sorry!", "benny_replace": "I'll replace it.", "client_my_tooth": "My tooth?", "benny_bagel": "The bagel.", "ruby_business": "And how's business?", "benny_fantastic": "Fantastic! I pay UptimeZ for FINDABILITY!", "benny_one": "There's one!", "benny_another": "And there goes another!", "client_back": "I'm coming back!", "client_for_tooth": "FOR MY TOOTH!", "benny_repeat": "MY FIRST..."}
P2 = 4 + int(LIP["_second"] * FPS)      # the frame of shot 15 where "Repeat customer!" starts
START = {k: T[s][0] + a for k, (s, a) in SAY.items()}


def lip(k, f):
    """(shape, loudness 0..1) of line k at film frame f."""
    t = (f - START[k]) / FPS + 1 / 30
    i = int(t * SR); a = VO[k][max(0, i - 700):i + 700] if 0 <= i < len(VO[k]) else np.zeros(1); l = min(1., float(np.sqrt((a ** 2).mean())) / .16) if len(a) else 0.
    return next((c for a_, b, c in LIP[k] if a_ <= t < b), ""), round(l * 4) / 4


# ---- Benny speaks: his own drawing, only the mouth under the moustache changes
_benny = OLD.benny; SPR = {}; _own = {}
own = lambda p: _own.setdefault(p, _benny(p) if p != "proud" else None)
#      middle of the mouth's top edge in the cut, tilt, the two eyes
FACE = {5: ((301, 194), -5, ((272, 143), (327, 137))), 6: ((277, 193), 5, ((258, 143), (312, 149))), 9: ((196, 191), 0, ((167, 141), (226, 141))), 7: ((241, 279), 8, ((221, 223), (278, 232))), 1: None, 13: None}
#        half width, opening, teeth, tongue
SHAPE = {"A": (27, 25, 7, 1), "E": (30, 16, 7, 1), "O": (15, 22, 0, 1), "U": (10, 12, 0, 0), "C": (25, 11, 6, 0), "F": (22, 6, 6, 0), "M": (20, 0, 0, 0)}


def mouthed(cut, face, code, loud):
    """twice the cut's size: skin over the old mouth, then the new one."""
    (x, y), tilt, _ = face; b = cv2.resize(cut, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    if not code: return b
    sk = [float(v) / 255 for v in np.median(cut[y + 25:y + 29, x - 26:x - 16, :3].reshape(-1, 3), 0)[::-1]]; w, h, te, to = SHAPE[code]; h *= .72 + .5 * loud
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]); c = cairo.Context(s); c.scale(2, 2); c.translate(x, y); c.rotate(math.radians(tilt))
    c.move_to(-37, 1); c.line_to(37, 1); c.curve_to(37, 18, 20, 29, 0, 29); c.curve_to(-20, 29, -37, 18, -37, 1); c.set_source_rgb(*sk); c.fill()
    if h < 1: c.move_to(-w, 5); c.curve_to(-w * .4, 9, w * .4, 9, w, 5); c.set_source_rgb(.17, .08, .07); c.set_line_width(3); c.set_line_cap(1); c.stroke()
    else:
        def D_(): c.move_to(-w, 1); c.line_to(w, 1); c.curve_to(w * .95, h * .8, w * .5, h, 0, h); c.curve_to(-w * .5, h, -w * .95, h * .8, -w, 1); c.close_path()
        D_(); c.save(); c.clip(); c.set_source_rgb(.33, .07, .09); c.paint()
        if to: c.save(); c.translate(0, h * 1.02); c.scale(w * .62, h * .42); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.87, .42, .42); c.fill()
        if te: c.rectangle(-w, 0, 2 * w, min(te, h * .5)); c.set_source_rgb(.99, .98, .96); c.fill()
        c.restore(); D_(); c.set_source_rgb(.17, .07, .06); c.set_line_width(3); c.stroke()
    s.flush(); a = np.ndarray((b.shape[0], b.shape[1], 4), np.uint8, s.get_data()).astype(np.float32); al = a[..., 3:] / 255.; b[..., :3] = np.clip(b[..., :3] * (1 - al) + a[..., :3], 0, 255); return b


def tear(im, x, y, k, u):
    """one tear, 0..1 down his cheek."""
    def fn(c):
        c.translate(x, y + 52 * k * sm(u)); z = k * (9 + 3 * min(1, u * 3)); c.move_to(0, -1.9 * z); c.curve_to(.5 * z, -.9 * z, z, -.3 * z, z, .25 * z); c.arc(0, .25 * z, z, 0, math.pi); c.curve_to(-z, -.3 * z, -.5 * z, -.9 * z, 0, -1.9 * z); c.close_path(); c.set_source_rgb(.62, .86, .98); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(2.2 * k); c.stroke(); c.arc(-.35 * z, .3 * z, .24 * z, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    return Q.ink(im, fn)


def shut(b, face):
    """a blink, at twice the size."""
    b = b.copy()
    for x, y in face[2]:
        sk = np.median(b[2 * y + 44:2 * y + 50, 2 * x - 8:2 * x + 8, :3].reshape(-1, 3), 0); sk = tuple(int(v) for v in sk) + (255,); cv2.ellipse(b, (2 * x, 2 * y), (37, 39), 0, 0, 360, sk, -1, cv2.LINE_AA); cv2.ellipse(b, (2 * x, 2 * y + 2), (30, 14), 0, 10, 170, (20, 18, 40, 255), 6, cv2.LINE_AA)
    return b


def wave(b, a):
    """pose 9: the forearm swings about the elbow."""
    q = b.astype(np.float32); q[..., :3] *= q[..., 3:] / 255.; r = cv2.getRotationMatrix2D((2 * 350, 2 * 228), a, 1); m = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(2 * x, 2 * y) for x, y in ((322, 226), (346, 160), (340, 30), (484, 30), (484, 150), (420, 236), (384, 262))])], 255); m = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32)[..., None] / 255.
    arm = cv2.warpAffine(q * m, r, (b.shape[1], b.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); rest = q * (1 - m); al = np.clip(arm[..., 3:] / 255., 0, 1); o = rest * (1 - al) + arm; A_ = np.clip(o[..., 3:], 1e-3, 255); return np.dstack([np.clip(o[..., :3] / (A_ / 255.), 0, 255), np.clip(o[..., 3], 0, 255)]).astype(np.uint8)


def sprite(pose, code="", loud=0., blink=False, arm=0.):
    k = (pose, code, loud, blink, arm)
    if k not in SPR:
        if pose == "proud":
            c = D.proud(); g = OLD.benny(9)[4:98, 110:285, :3]; _, _, (x, _), _ = cv2.minMaxLoc(cv2.matchTemplate(c[:140, 180:430, :3], g, cv2.TM_SQDIFF)); dx = x + 70; f9 = FACE[9]; fc = ((f9[0][0] + dx, f9[0][1]), 0, tuple((a + dx, b) for a, b in f9[2]))
        else: c = _benny(pose); fc = FACE.get(pose)
        b = mouthed(c, fc, code, loud) if fc else cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); b = shut(b, fc) if blink and fc else b; SPR[k] = wave(b, arm) if arm else b
    return SPR[k]


# ---- the board's own functions, without header and caption; Benny comes from `NOW`
NOW = {}; _put = OLD.put
def benny2(p): return NOW[p] if p in NOW else _benny(p)
class Two(np.ndarray): pass                                                 # a sprite at twice the size: placed at half the scale
def put(im, cell, z, cx, cy, at): return _put(im, np.asarray(cell), z / 2, cx, cy, at) if isinstance(cell, Two) else _put(im, cell, z, cx, cy, at)


LIVE = D._head; HEAD, REPL = V.head, B.replay; V.head = D.head = lambda im: im; CAP = D.cap; D.cap = TV.cap = lambda im, *a, **k: im; B.replay = lambda im: im
MEM = {}
def memo(k, fn):
    if k not in MEM:
        if len(MEM) > 260: MEM.pop(next(iter(MEM)))
        MEM[k] = fn()
    return MEM[k]


def cam(im, z, at=(660, 700), dx=0., dy=0.): return im if abs(z - 1) < 1e-4 and not dx and not dy else cv2.warpAffine(im, np.float32([[z, 0, at[0] * (1 - z) + dx], [0, z, at[1] * (1 - z) + dy]]), im.shape[1::-1], flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def shk(g, a, tau=5.): return a * math.exp(-g / tau) * math.cos(g * 2.4) if g >= 0 else 0.
def behind(bg, b, x, top, k, edge, dy=0.):
    """as the board's U.behind, for a sprite at twice the size."""
    im = _put(bg, b, k / 2, b.shape[1] / 2, 0, (x, top + dy)); im[edge:] = bg[edge:]; g = D.ONCE.get("g"); return D.lay(im, g) if g is not None else im


BG = {}
def bg(edge=1230, at=(150, 420, 760), case=True, bits=True):
    k = (edge, at, case, bits)
    if k not in BG: i = D.back(edge, at, case=case, bits=bits); BG[k] = (i, D.ONCE["g"])
    D.ONCE["g"] = BG[k][1]; return BG[k][0]


def say(f, k): return lip(k, f)
def nod(l): return -7. * l
BL = lambda f, *a: any(x <= f < x + 4 for x in a)
_rig = {}
def rig():
    if "r" not in _rig: D.mouth(); _rig["r"] = Rig(); t = open(os.path.join(D.S2, "ruby-tv", "01-otto", "film", "lips.py")).read(); d = {}; exec(t[t.index("POSE = {"):t.index("SND = dict")], d); _rig["P"] = d["POSE"]
    return _rig["r"]
def rpose(k, f):
    rig(); c, l = lip(k, f)
    if not c: return None
    p = list(_rig["P"][c]); p[3] *= .8 + .4 * l; return p


def ruby(im, at, k, gaze, p, blink=False):
    """library pose R01 whole, her right hand on the microphone (Tomas 27 Dec 09:17-09:23); the ruby-mic rig mirrored the hand when its arm folded."""
    rig(); return RB.place(im, at, k, gaze, p, blink)


def s1(g, f):
    """Tomas 26 Dec 18:05: the arm alone in the frame looked broken and nobody knew who asks. Ruby stands in the picture from frame 0, her own microphone at her own mouth, one arm that never travels; only the bagel moves."""
    hop = 30 * abs(math.sin(min(1., max(0., (g - 1) / 8.)) * math.pi)) * (g < 9); b = BL(g, 36); im = memo(("1", b), lambda: behind(bg(1290, case=False), sprite(15), 775, 380, 1.80, 1290)); u = g
    if u < 12:
        def burst(c):
            for a in np.linspace(-1.2, 1.2, 5): r = 185 + 9 * u; c.save(); c.translate(815, 1075); c.rotate(a); c.move_to(0, -r); c.line_to(-15, -r - 60); c.line_to(15, -r - 60); c.close_path(); c.set_source_rgb(1, .86, .25); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(6); c.stroke(); c.restore()
        im = Q.ink(im, burst)
    im = Q.bagel(im, 815, int(1075 - hop), 158, deg=9 * shk(g, 1., 6.), tag=True); p = rpose("ruby_whose", f)
    im = ruby(im, (-835, 1925), 1.25, "guest" if g < 40 else "camera", p, 40 <= g < 44); return cam(im, 1 + .035 * sm(g / 60.), (560, 800), dy=10 * shk(g, 1.))


def s2(g, f):
    c, l = say(f, "benny_soft"); tap = 0
    def mk():
        NOW[6] = sprite(6, c, l, BL(g, 30)).view(Two); bg()
        try: return B.b2()
        finally: NOW.clear()
    return cam(memo(("2", c, l, BL(g, 30)), mk), 1.15 + .04 * g / 54., dy=nod(l) * .7)


HIT = 5
def s3(g, f):
    im = bg(1130, case=False, bits=False); hop = 34 * abs(math.sin(min(1., max(0., (g - HIT) / 9.)) * math.pi)) if HIT <= g < HIT + 9 else 0; gd = memo("3g", lambda: D.goods(150, W / 760., 1130)); im = D.lay(im, np.roll(gd, -int(hop), 0)); y = 900 - 560 * (1 - (g / HIT) ** 2) if g < HIT else 900 - 60 * abs(math.sin(min(1., (g - HIT) / 8.) * math.pi)) * (g < HIT + 8); u = g - HIT; v = eo(u / 5.) if u >= 0 else 0
    if u >= 0:
        def burst(c):
            for a in np.linspace(-1.35, 1.35, 7): r = 300 + 40 * v; c.save(); c.translate(560, 1120); c.rotate(a); c.move_to(0, -r); c.line_to(-26, -r - 100 * v); c.line_to(26, -r - 100 * v); c.close_path(); c.set_source_rgb(1, .86, .25); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(8); c.stroke(); c.restore()
        im = Q.ink(im, burst) if u < 16 else im
    im = Q.bagel(im, 560, int(y), 235, deg=8 + (-22 * (1 - g / HIT) if u < 0 else 7 * shk(u, 1., 6.)), tag=True)
    if u >= 0:
        def word(c): z = 210 * (.6 + .4 * v + .12 * math.sin(math.pi * min(1, u / 7.))); c.select_font_face("Lilita One"); c.set_font_size(z); e = c.text_extents("TOK!"); c.move_to(560 - e.width / 2 - e.x_bearing, 535); c.text_path("TOK!"); c.set_source_rgb(*Q.INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(1, .86, .25); c.fill()
        im = Q.ink(im, word)
    return cam(im, 1.12, dy=34 * shk(u, 1., 4.))


ZM = []
def s4(g, f):
    if not ZM:
        c = cv2.VideoCapture(os.path.join(B.RB, "bagel_sale_zoom.webm"))
        while True:
            ok, q = c.read()
            if not ok: break
            ZM.append(q)
    return cv2.resize(ZM[min(len(ZM) - 1, int(g * .92))], (W, HH), interpolation=cv2.INTER_LINEAR)


CR = 30; TUG = (12, 17, 22)
def pull(g):
    """two short tugs that give nothing, a third that keeps growing."""
    if g < TUG[2]: return max([a * math.sin(math.pi * (g - t + 1) / 5.) for t, a in ((TUG[0], .55), (TUG[1], .75)) if 0 <= g - t < 4] + [0.])
    return .35 + 1.05 * sm((g - TUG[2] + 1) / 7.) + (.10 if g % 2 else -.10)
def s5(g, f):
    """the bite (Tomas 27 Dec 12:25 A, 12:29 proceed): he bites, the bagel holds, he pulls, CRACK: it comes away with the tooth in it and a gap in his teeth; then he sees it, in silence."""
    z = lambda i: cv2.warpAffine(i, np.float32([[1.42, 0, 0], [0, 1.42, 760 - 640 * 1.42]]), (W, HH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); u = g - CR
    if g < 7: return z(BT.pic("39g_1_open"))
    if u < 0: return cam(z(BT.clench(pull(g))), 1 + .05 * sm((g - 7) / 22.), (330, 800))
    im = z(BT.crack(1 - .55 * math.exp(-u / 1.4) * math.cos(u * 1.3), u >= 14)); im = cam(im, 1.05 + .05 * sm((u - 14) / 16.), (330, 830), dx=30 * shk(u, 1., 3.5), dy=-24 * shk(u, 1., 3.5))
    if 1 <= u < 14:
        def rays(c):
            for a in (-150, -118, -86, -54):
                a = math.radians(a); d = .1; q = 14 * eo(u / 5.); c.move_to(311 + (78 + q) * math.cos(a), 842 + (78 + q) * math.sin(a)); [c.line_to(311 + (135 + q) * math.cos(a + e), 842 + (135 + q) * math.sin(a + e)) for e in (-d, d)]; c.close_path(); c.set_source_rgb(1, .86, .1); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(7); c.stroke()
        im = Q.ink(im, rays)
    if u < 14:
        def word(c): v = eo(u / 4.); c.translate(560, 1400); c.rotate(-.07); c.select_font_face("Lilita One"); c.set_font_size(230 * (.6 + .4 * v)); e = c.text_extents("CRACK!"); c.move_to(-e.width / 2 - e.x_bearing, 0); c.text_path("CRACK!"); c.set_source_rgb(*Q.INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.fill()
        im = Q.ink(im, word)
    return im


LP.MOUTH.update(hope=(672, 1177, 6, 6, 5.4, .8, None), near=(150, 150, 6, 6, 4.1, .85, None))
def no_mouth(im, at, poly):
    """the face without its painted mouth: only the mouth's own lines go, the skin round them grows in (no patch of another colour)."""
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly)], 255); q = cv2.GaussianBlur(im, (0, 0), 1); b = np.median(im[m > 0].reshape(-1, 3), 0); d = (np.abs(q.astype(int) - b).max(2) > 42).astype(np.uint8) * 255; d = cv2.dilate(cv2.bitwise_and(d, m), np.ones((13, 13), np.uint8)); x0, y0 = at[0] - 220, at[1] - 200; o = im.copy(); o[y0:y0 + 400, x0:x0 + 440] = cv2.inpaint(im[y0:y0 + 400, x0:x0 + 440], d[y0:y0 + 400, x0:x0 + 440], 9, cv2.INPAINT_TELEA); return o

def near_talk(im, code, jaw, at=(546, 921), ang=-33.):
    """wom_01_cut_v2.near_talk: the mouth of the man lying down, drawn upright and turned back."""
    if not code: return im
    R = cv2.getRotationMatrix2D(at, ang, 1); R[:, 2] += (150 - at[0], 150 - at[1]); p = cv2.warpAffine(im, R, (300, 300), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = LP.say(p.copy(), "near", code, round(jaw * 8) / 8); m = np.zeros((300, 300), np.float32); cv2.ellipse(m, (146, 158), (128, 78), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 6); I = cv2.invertAffineTransform(R); q = cv2.warpAffine(q, I, (W, HH), flags=cv2.INTER_CUBIC); m = cv2.warpAffine(m, I, (W, HH))[..., None]; return (im * (1 - m) + q * m).astype(np.uint8)


def tv(key, pic, pose, c="", l=0., bl=False, on=1., jit=0.):
    """the corner with the television; `on` 0..1: the picture opening from a line."""
    base = memo("tvbg", lambda: D.counter(D.tvset(cv2.GaussianBlur(OLD.zoom(D.WALL, 700 - D.TVX / D.TVK, 392 - D.TVY / D.TVK, W / D.TVK), (0, 0), 3), D.TVX, D.TVY, int(240 * D.TVK), None, up=0), D.LOW)); w, h = int(240 * D.TVK), int(round(240 * D.TVK * 9 / 16)); im = base.copy()
    if on > 0:
        p = cv2.resize(pic(), (w, h), interpolation=cv2.INTER_AREA)
        if on < 1: k = max(3, int(h * on)); q = np.full_like(p, 26); y0 = (h - k) // 2; q[y0:y0 + k] = cv2.addWeighted(cv2.resize(p, (w, k)), on, np.full((k, w, 3), 255, np.uint8), 1 - on, 0); p = q
        im[D.TVY:D.TVY + h, D.TVX:D.TVX + w] = p; cv2.circle(im, (D.TVX + w - 23, D.TVY + h + 11), 7, (102, 230, 77), -1, cv2.LINE_AA)
    D.ONCE["g"] = None; return behind(im, sprite(pose, c, l, bl), 540, 862, 1.72, D.LOW, dy=nod(l))


GAPS = {"39c_3_teeth.jpg": [(606, 1131), (650, 1133), (652, 1160), (644, 1169), (614, 1169), (607, 1160)], "39c_4_one_eye.jpg": [(606, 1141), (650, 1143), (651, 1161), (643, 1169), (614, 1169), (607, 1161)]}
def gap(i, n):
    """the tooth is in the bagel, so it is not in his mouth (Tomas 27 Dec 12:35, A): his right side, the upper row, as in the bite."""
    if n in GAPS: cv2.fillPoly(i, [np.int32(GAPS[n])], (24, 26, 36), cv2.LINE_AA)
    return i
def gap_lying(i, y=505):
    q = lambda p: np.int32([(a, b + y) for a, b in p]); cv2.fillPoly(i, [q([(490, 420), (503, 411), (518, 402), (531, 429), (517, 438), (502, 446)])], (31, 29, 101), cv2.LINE_AA)
    for l in ([(490, 420), (496, 432), (501, 445)], [(518, 402), (524, 415), (530, 428)]): cv2.polylines(i, [q(l)], False, (10, 5, 38), 5, cv2.LINE_AA)
    return i
def sick(n, code="", l=0.):
    def mk(): i = gap(cv2.imread(os.path.join(D.BACK, n)), n); i = LP.say(no_mouth(i, (672, 1180), [(552, 1130), (760, 1124), (792, 1160), (788, 1250), (732, 1250), (695, 1218), (552, 1190)]), "hope", code, .8 + .3 * l) if code else i; return i[455:455 + int(i.shape[1] * 9 / 16)]
    return memo(("sick", n, code, l), mk)


def s6(g, f):
    k = "benny_sorry" if f < START["benny_replace"] - 2 else "benny_replace"; c, l = say(f, k); n = "39c_3_teeth.jpg" if g < 40 else "39c_4_one_eye.jpg" if g < 62 else "39c_5_hope.jpg"; im = tv("6", lambda: cam(sick(n), 1.04 + .012 * math.sin(g * .8), (720, 400)), 5, c, l, BL(g, 38)); return cam(im, 1 + .03 * g / 84., (540, 800))
def s7a(g, f): c, l = say(f, "client_my_tooth"); return cam(tv("7a", lambda: cam(sick("39c_5_hope.jpg", c, l), 1.05 + .05 * sm(g / 30.), (690, 500), dy=-8 * l), 13), 1.03 + .03 * sm(g / 20.), (540, 640))
def s7b(g, f):
    c, l = say(f, "benny_bagel"); n = "39c_5_hope.jpg" if f < START["benny_bagel"] + 22 else "39c_3_teeth.jpg"; return cam(tv("7b", lambda: cam(sick(n), 1.1, (690, 500)), 6, c, l, BL(g, 28)), 1.06, (540, 800))


def s8(g, f):
    c, l = say(f, "ruby_business"); im = memo(("8", BL(g, 30)), lambda: behind(bg(1290, case=False), sprite(1), 775, 380, 1.80, 1290)); p = rpose("ruby_business", f)
    return cam(ruby(im, (-835, 1925), 1.25, "camera" if g < 38 else "guest", p, 38 <= g < 41), 1 + .025 * g / 50., (400, 760))


def s9(g, f):
    c, l = say(f, "benny_fantastic"); point = f >= START["benny_fantastic"] + 26; pop = 1 + .5 * math.sin(math.pi * min(1., max(0., (g - 66) / 9.))) + (.06 * math.sin((g - 75) * .5) if g > 75 else 0)
    base = memo("9bg", lambda: D.counter(OLD.zoom(D.tvset(D.WALL, 700, 392, 240, up=286), *D.SIGNZ), D.LOW))
    def mk():
        b = sprite("proud", c, l, BL(g, 60)); i = _put(base, b, .9, b.shape[1] / 2, 0, (766, 500 + nod(l) * .6)); i[D.LOW:] = base[D.LOW:]; i = D.lay(i, memo("9g", lambda: D.goods(D.SIGNZ[0], W / D.SIGNZ[2], D.LOW, bits=False))); return i
    im = memo(("9", c, l, BL(g, 60)), mk); x, y = D.TIP; y = int(y + nod(l) * .6); im = im.copy(); e = im.copy(); s = tuple(int(v) for v in np.median(im[y - 4:y + 4, x + 14:x + 40].reshape(-1, 3), 0)); cv2.ellipse(e, (x, y), (24, 25), 0, 90, 270, (36, 30, 34), -1, cv2.LINE_AA); cv2.ellipse(e, (x + 2, y), (17, 18), 0, 90, 270, s, -1, cv2.LINE_AA); im[:, :x + 4] = e[:, :x + 4]
    im = U.sticker(im, D.STK[0], D.STK[1], D.STK[2] * pop); return cam(im, 1 + .04 * g / 72., (620, 760))


def street(c="", l=0., arm=0., wide=False, bl=False):
    def mk():
        e = OLD.EXT.copy(); b = sprite(9, c, l, bl, arm); k = D.BENNY / (b.shape[0] / 2 * .74); i = _put(e, b, k / 2, b.shape[1] / 2, b.shape[0] * .74, (560, 1118 + nod(l) * .4)); i[1118:] = e[1118:]; i = U.sticker(i, 440, 610, .42); x = 0 if wide else 118; return cv2.resize(i[260:1760, x:x + 844], (W, HH), interpolation=cv2.INTER_CUBIC)
    return memo(("st", c, l, arm, wide, bl), mk)


WK = {}
def walk(im, who, d, u, x):
    """u: frames since he came in; four drawings a step, four frames each."""
    n = "%s/walk_%s_%02d" % (who, d, 1 + int(u // 4) % 4)
    if n not in WK: c = OLD.rd("characters", "npc_walkers", "crowd", n + ".png"); a = np.nonzero(c[..., 3].max(1) > 128)[0]; WK[n] = (D.like_ours(c[a[0]:a[-1] + 1]), D.PASS / 600.)
    c, k = WK[n]; w, h = c.shape[1] * k / 2, c.shape[0] * k / 2; cv2.ellipse(sh := im.copy(), (int(x), 1588), (170, 20), 0, 0, 360, (70, 44, 34), -1, cv2.LINE_AA); im = cv2.addWeighted(sh, .45, im, .55, 0); return _put(im, c, k / 2, c.shape[1] / 2, c.shape[0], (x, 1590))


SP = 26.
def s10(g, f):
    k = "benny_one" if f < START["benny_another"] - 4 else "benny_another"; c, l = say(f, k); a = round(9 * math.sin(g * .42)) * 1.; im = street(c, l, a, bl=BL(g, 40))
    im = walk(im, "hipster", "L", g, 1230 - SP * g) if 1230 - SP * g > -300 else im; u = g - 30; im = walk(im, "pink_sweater_girl", "R", u, -250 + SP * u) if u > 0 and -250 + SP * u < 1350 else im; return im


def s12(g, f):
    a = round(9 * math.sin(g * .42) * max(0., 1 - g / 12.)) * 1.; im = street("", 0., a, wide=True, bl=False); D.mouth(); rig(); m = sm((g - 2) / 5.); flat = (84, 12, -7, 0, 20, 0, 0, 0, 8); p = None if m <= 0 else tuple(x * (1 - m) + y * m for x, y in zip((100, 17, 22, 0, 24, 0, 0, 0, 0), flat))
    return cam(ruby(im, D.RUBY, .86, "guest" if g < 8 else "camera", p, 5 <= g < 8), 1 + .03 * sm(g / 22.), (300, 1200))


def same_man(i):
    """audit 27 Dec: in the chair he looked younger than in the replay. The replay's loose locks over the forehead and its darker stubble, on 40c and 40d (one framing)."""
    P = lambda q: [(x + 80, y + 470) for x, y in q]; b, g, r_ = [i[..., n].astype(int) for n in range(3)]; skin = ((r_ > 185) & (g > 105) & (b > 70) & (r_ - b > 45) & (g < 215)).astype(np.float32); m = np.zeros(i.shape[:2], np.uint8); cv2.fillPoly(m, [cv2.approxPolyDP(np.int32(P([(505, 372), (560, 392), (632, 372), (632, 470), (585, 560), (500, 620), (400, 655), (300, 650), (225, 572), (330, 590), (420, 548), (440, 500), (470, 440)])), 1, True)], 255, cv2.LINE_AA); a = (cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32) / 255 * cv2.GaussianBlur(skin, (3, 3), 0))[..., None]; i = (i * (1 - a * np.float32((.17, .13, .09)))).astype(np.uint8)
    def fn(c):
        c.set_line_join(1); c.set_line_cap(1)
        for q in ([(272, 134), (318, 119), (366, 108), (383, 166), (352, 134), (336, 160), (322, 132)], [(352, 111), (384, 109), (404, 113), (432, 158), (396, 136)]):
            q = P(q); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.set_source_rgb(.235, .185, .15); c.fill()
            c.move_to(*q[2]); [c.line_to(*v) for v in q[3:]]; c.set_source_rgb(.13, .07, .06); c.set_line_width(5); c.stroke()
        c.set_source_rgb(.55, .33, .22); c.set_line_width(3.4)
        for x, y in P([(470, 560), (500, 585), (535, 552), (560, 520), (590, 500), (585, 455), (440, 600), (400, 618), (455, 635), (360, 625), (520, 520), (608, 430)]): c.move_to(x, y); c.line_to(x + 5, y + 10); c.stroke()
    return Q.ink(i, fn)


def lying(mad, code="", l=0.):
    def mk():
        i = D.lying(mad)
        i = same_man(i); i = gap_lying(i.copy(), D.CALL) if mad else i
        if mad: i = AL.move(i, [(("c", 590, 1075, 150, 80), 60, dict(dy=22 * l, dx=8 * l))]) if l else i
        elif code: i = near_talk(no_mouth(i, (540, 940), [(440, 902), (474, 902), (566, 897), (625, 866), (645, 898), (535, 965), (530, 1026), (486, 1028), (474, 962), (440, 926)]), code, .7 + .35 * l)
        return i[D.CALL:D.CALL + 608]
    return memo(("ly", mad, code, l), mk)


def s13(g, f):
    c, l = say(f, "client_back"); on = min(1., max(0., (g - 4) / 5.)); return cam(tv("13", lambda: lying(False, c, l), 12 if g >= 8 else 1, bl=False, on=on), 1 + .03 * g / 56., (540, 760))
def s14(g, f):
    c, l = say(f, "client_for_tooth"); j = 7 * l * (1 if g % 2 else -1); hap = f >= START["client_for_tooth"] + 24; return cam(tv("14", lambda: cam(lying(True, "", l), 1.08 + .10 * eo(g / 6.) + .03 * l, (560, 300), dx=j), 12 if g < 12 else 14), 1.03 + .05 * eo(g / 8.), (540, 640), dx=j * .6)


SLIP = T["15"][1] - 28; GRAB = T["15"][1] - 7
def home(g):
    """the loop (Tomas 27 Dec 12:45, A): while the bagel falls the camera goes back to the first frame's place, Ruby comes in with her microphone, Benny sees it fall and takes his face in his hands; the last frame is the one before frame 0."""
    u = g - SLIP; n = float(T["15"][1] - SLIP); t = sm(u / (n - 6)); mix_ = lambda a, b: a + (b - a) * t; edge = int(round(mix_(D.LOW, 1290))); at = tuple(int(round(mix_(a, b))) for a, b in zip((250, 380, 600), (150, 420, 760)))
    b0 = bg(edge, at, case=t < .97); gd = D.ONCE["g"]; k = mix_(1.78, 1.80); s7 = sprite(7); cx0 = 122 + s7.shape[1] / 2 * 1.78 / 2; cx = mix_(cx0, 775); y = mix_(440, 380); x = cx - s7.shape[1] / 2 * k / 2
    v = min(1., max(0., (u - 8) / (n - 8))); w = math.sin(u * .9) * min(1., u / 3.) * (v == 0); bx, by = x + 236 * k, y + 90 * k; X = bx + (815 - bx) * v + 10 * w; Y = by + (1075 - by) * (-.35 * v + 1.35 * v * v)
    bag = lambda i: Q.bagel(i, int(X), int(Y), int(176 * k + (158 - 176 * k) * sm(v)), deg=-4 * (1 - v) + 7 * w + 12 * math.sin(math.pi * v), tag=True); wall = b0 if v else bag(b0.copy())      # held: behind him; falling: in front
    if g < GRAB: im = _put(wall, s7, k / 2, 0, 0, (x, y)); im[edge:] = b0[edge:]; im = D.lay(im, gd) if gd is not None else im
    else: im = behind(b0, sprite(15), cx, y - 14 * math.exp(-(g - GRAB) / 1.5), 1.80, edge)
    im = bag(im) if v else im
    im = cam(im, 1 + .03 * (1 - t) * sm(SLIP / 60.), (540, 700)); e = eo((u - 5) / 15.); return ruby(im, (int(-835 - 640 * (1 - e)), 1925), 1.25, "guest", None) if u > 5 else im
def s15(g, f):
    if g >= SLIP: return home(g)
    c, l = say(f, "benny_repeat"); b0 = bg(D.LOW, (250, 380, 600)); gd = D.ONCE["g"]; k, x, y = 1.78, 122, 440 - 26 * abs(math.sin(g * .30)) * (P2 + 4 <= g < SLIP) + nod(l); up = eo((g - P2 + 4) / 8.); over = 1 + .10 * math.sin(math.pi * min(1., max(0., (g - P2 + 4) / 13.))); u = g - SLIP
    by = y + (90 + 700 * (1 - up)) * k; bx = x + 236 * k; deg = -4 + 5 * math.sin(g * .30)
    im = b0
    if u < 0: im = Q.bagel(b0, int(bx), int(by), int(176 * k * over), deg=deg, tag=True)
    b = sprite(7, c, l, BL(g, P2 - 7)); im = _put(im, b, k / 2, 0, 0, (x, y)); im[D.LOW:] = b0[D.LOW:]; im = D.lay(im, gd)
    if 4 <= g < SLIP: im = tear(im, x + 294 * k, y + 254 * k, k, (g - 4) / 30.) if g < P2 + 12 else im
    if u >= 0: v = (u + 1) / float(T["15"][1] - SLIP); im = Q.bagel(im, int(bx + (815 - bx) * v), int(by + (1075 - by) * (-.55 * v + 1.55 * v * v)), int(176 * k + (158 - 176 * k) * sm(v)), deg=deg * (1 - v) + 14 * math.sin(math.pi * v), tag=True)
    return cam(im, 1 + .03 * sm(g / 60.), (540, 700))


FN = {"1": s1, "2": s2, "3": s3, "4": s4, "5": s5, "6": s6, "7a": s7a, "7b": s7b, "8": s8, "9": s9, "10": s10, "12": s12, "13": s13, "14": s14, "15": s15}
OLD.benny, OLD.put = benny2, put
CAPS = {}
def caption(im, k, f=0):
    who, text = k.split("_")[0], "REPEAT CUSTOMER!" if k == "benny_repeat" and f - T["15"][0] >= P2 - 1 else TEXT[k]; k = text
    if k not in CAPS:
        a, b = CAP(np.zeros((HH, W, 3), np.uint8), who, text).astype(np.float32), CAP(np.full((HH, W, 3), 255, np.uint8), who, text).astype(np.float32); al = 1 - (b - a).mean(2) / 255.; ys = np.nonzero(al.max(1) > .01)[0]; CAPS[k] = (ys[0], ys[-1] + 1, a[ys[0]:ys[-1] + 1], al[ys[0]:ys[-1] + 1, :, None])
    y0, y1, a, al = CAPS[k]; im = im.copy(); im[y0:y1] = np.clip(im[y0:y1] * (1 - al) + a, 0, 255).astype(np.uint8); return im


def shot(f): return next(n for n, (a, d) in T.items() if a <= f < a + d)
def frame(f):
    n = shot(f); im = FN[n](f - T[n][0], f); im = (REPL if n in "45" else HEAD)(im)
    for k, (s, a) in SAY.items():
        if s == n:
            nxt = [START[q] - 1 for q in SAY if SAY[q][0] == n and START[q] > START[k]]; end = min([T[n][0] + T[n][1], int(START[k] + LEN[k] * FPS + 16)] + nxt)
            if START[k] - 1 <= f < end: im = caption(im, k, f)
    return im


def mix():
    a = np.zeros(int(N / FPS * SR) + 2 * SR, np.float32); r = np.random.default_rng(5); tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); nz = lambda x: r.normal(0, 1, len(x)); T0 = lambda k: T[k][0]
    def at(f, x, g=1.): i = int(f / FPS * SR); x = x[:len(a) - i]; a[i:i + len(x)] += (g * x).astype(np.float32)
    def ting(f, g, base=2093): x = tt(.9); at(f, (np.sin(2 * np.pi * base * x) + .5 * np.sin(2 * np.pi * base * 1.5 * x)) * np.exp(-x * 6), g)
    def swoosh(f, d, g, lo=500, hi=3500): x = tt(d); at(f, bp(nz(x), lo, hi) * np.sin(np.pi * x / d) ** 2, g)
    def tok(f, g):                                                               # a stone on wood: a click, two wooden tones, a short rattle
        x = tt(.30); at(f, (np.sin(2 * np.pi * 620 * x) * np.exp(-x * 42) + .8 * np.sin(2 * np.pi * 1180 * x) * np.exp(-x * 60) + .7 * np.sin(2 * np.pi * 170 * x) * np.exp(-x * 26) + .6 * bp(nz(x), 1500, 7000) * np.exp(-x * 160)), g)
    def creak(f, d, h0, h1, g):                                                  # dry wood under strain: clicks that come faster and faster, through two hollow tones
        x = tt(d); ph = np.cumsum(h0 + (h1 - h0) * x / d) / SR; e = np.diff(np.floor(ph), prepend=0) * r.uniform(.7, 1.3, len(x)); k = tt(.03); h = np.sin(2 * np.pi * 740 * k) * np.exp(-k * 170) + .7 * np.sin(2 * np.pi * 1650 * k) * np.exp(-k * 230); at(f, np.convolve(e, h)[:len(x)] * (.5 + .5 * x / d), g)
    a += bp(nz(a), 60, 420) * .003
    for k in VO:
        if k in START: at(START[k], VO[k])
    tok(0, .55); tok(7, .16); swoosh(T0("3") + 0, .16, .08); tok(T0("3") + HIT, .80); x = tt(.42); at(T0("3") + HIT, np.sin(2 * np.pi * np.cumsum(88 - 40 * x) / SR) * np.exp(-x * 9) + .5 * bp(nz(x), 90, 420) * np.exp(-x * 20), .62); tok(T0("3") + HIT + 8, .30); [ting(T0("3") + HIT + 9 + 2 * i, .03, 2800 + 500 * i) for i in range(3)]
    x = tt(.34); at(T0("4") - 2, bp(sg.sawtooth(2 * np.pi * np.cumsum(500 + 1500 * (x / .34)) / SR), 500, 5000) * np.sin(np.pi * x / .34) ** .5, .05); d = (T["4"][1] + CR) / FPS; x = tt(d); at(T0("4"), bp(nz(x), 250, 1200) * (.7 + .3 * np.sin(2 * np.pi * .7 * x)) * np.minimum(1, x * 6) * np.minimum(1, (d - x) * 12), .02)
    x = tt(.09); [at(T0("5") + q, bp(nz(x), 500, 3500) * np.exp(-x * 34), .16) for q in (1, 7)]; [creak(T0("5") + t, d, h0, h1, v) for t, d, h0, h1, v in ((TUG[0], .13, 34, 44, .09), (TUG[1], .13, 38, 50, .12), (TUG[2], .27, 38, 95, .19))]
    x = tt(.34); at(T0("5") + CR, bp(nz(x), 1200, 8000) * np.exp(-x * 42) * 1.5 + np.sin(2 * np.pi * 190 * x) * np.exp(-x * 26) + .7 * np.sin(2 * np.pi * 95 * x) * np.exp(-x * 12), 1.05); [at(T0("5") + CR + 2 + i, bp(nz(tt(.03)), 2500, 9000) * np.exp(-tt(.03) * 120), .14) for i in range(3)]; ting(T0("5") + CR + 17, .10, 2637)
    ting(T0("7b") + 3, .05, 2349); ting(T0("9") + 68, .10, 2093); swoosh(T0("9") + 3, .2, .05)
    p = os.path.join(D.S2, "music-bank", "ruby", "good-morning-ruby-theme-a.mp3"); m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); d = (T["9"][1] + T["10"][1] - 6) / FPS     # his success tune; it stops dead for the silence
    m = np.tile(m, 1 + int(d * SR) // max(1, len(m)))[: int(d * SR)].copy(); m[-900:] *= np.linspace(1, 0, 900); m[:3000] *= np.linspace(0, 1, 3000); m *= np.interp(np.arange(len(m)) / SR, [0, LEN["benny_fantastic"] + .1, LEN["benny_fantastic"] + .5], [.35, .35, 1.]).astype(np.float32); at(T0("9"), bp(m, 180, 7000), .10)
    x = tt(.10); [at(T0("10") + q, bp(nz(x), 300, 2600) * np.exp(-x * 55), .10) for q in range(4, 86, 16)]
    x = tt(.10); at(T0("13") + 4, (np.sign(np.sin(2 * np.pi * 100 * x)) * .3 + np.sin(2 * np.pi * (700 + 2600 * np.minimum(1, x / .08)) * x) * .4) * np.exp(-x * 14), .16); x = tt(.45); at(T0("13") + 6, bp(nz(x), 2000, 9000) * np.exp(-x * 14), .06)
    x = tt(.25); at(T0("14") + 3, np.sin(2 * np.pi * 70 * x) * np.exp(-x * 14), .35); swoosh(T0("15") + P2 - 5, .28, .12); [ting(T0("15") + P2 + 2 * i, .06, q) for i, q in enumerate((1047, 1319, 1568, 2093))]
    x = tt((T["15"][1] - SLIP - 8) / FPS); at(T0("15") + SLIP + 8, np.sin(2 * np.pi * np.cumsum(1500 - 1000 * x / x[-1]) / SR) * np.minimum(1, x * 40), .07)
    e = int(N / FPS * SR); t_ = a[e:].copy(); a = a[:e].copy(); a[:len(t_)] += t_[:e]; return a


if __name__ == "__main__":
    print(N, "frames", round(N / FPS, 2), "s", {k: v[0] for k, v in T.items()})
    if ARGS[:1] == ["sheet"]:
        G = []
        for q in ARGS[1:]: i = cv2.resize(frame(int(q)), (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(i, q, (6, 470), 0, .7, (255, 255, 255), 2); G.append(i)
        G += [np.full_like(G[0], 255)] * (-len(G) % 9); cv2.imwrite("/tmp/sheet.png", np.vstack([np.hstack(G[k:k + 9]) for k in range(0, len(G), 9)])); sys.exit()
    w = "/tmp/tooth1.wav"; sf.write(w, mix(), SR)
    if ARGS[:1] == ["sound"]: sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "volume=6dB,alimiter=limit=0.6:attack=2:release=60:level=false,loudnorm=I=-15:TP=-2:LRA=11,aresample=48000", "-vf", ("scale=1080:1920" if os.environ.get("FINAL") else "scale=720:1280") + ":flags=area:out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", ARGS[0]], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait()
