"""Blooper 3 v2, the replay (Tomas 22 Dec, grill: one break, Father rewinds it). Live: Pam breaks the armrest off, the throne fits. Office: "Is this a joke?"; Father
presses the season 2 remote, the TV goes back; the break again, near and slow, full screen; "Good hands."; he presses again, the camera goes into the TV while it
runs back to the first frame.   python3 blp_3r.py <canon> <T1> <T2> <T3> <out %s.png | out.mp4> [still times | from to frames]"""
import sys
import blp_3 as P
from blp_3 import L, W, B, kit, speech, cairo, cv2, np, dh_cast, client_ps, sf, subprocess
import of_cast, ctm_big_hands as BH
FPS, BAR = 30, P.BAR; END = round(6 * BAR * FPS) / FPS
F1, V1 = 74, 25.5                                                                           # T1 to her standing still; frames a second
FIT, OFFICE, SAY1, UP1, REW1, REPLAY, BACK, SAY2, UP2, REW2, PUSH = 2.9, 3.75, 4.1, 5.35, 5.95, 7.55, 11.3, 11.95, 13.45, 13.95, 14.2
SNAP = 43 / V1; V2 = 50 / (OFFICE + .35 - FIT)
W1, W2 = "cs_voices/film_v11/3.5", "rv_voices/takes/4.2_B"; LINE1, LINE2 = "Is this a joke?", "Good hands."
for w in (W1, W2):
    x, r = sf.read(w + ".wav"); x = x if x.ndim == 1 else x.mean(1); P.VO[w] = (x, r); P.PK[w] = max(np.sqrt(np.mean(x[i:i + r // 30] ** 2)) for i in range(0, len(x) - r // 30, r // 60))
LEN = lambda w: len(P.VO[w][0]) / P.VO[w][1]
lin = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1)); ease = P.ease


def at(m):
    """the lobby m seconds after the start of the story: which take, which frame, the age of the pieces. Backwards is the same function."""
    return (0, m * V1, m - SNAP) if m < FIT else (1, min(96, (m - FIT) * V2), m - SNAP)


def tape(t):
    """the story time the TV shows, and the sign on it."""
    if t < REW1: return t, None
    if t < REPLAY: u = lin(t, REW1 + .1, REPLAY - .1); return REW1 + (SNAP - .75 - REW1) * u, "rew"
    if t < REW2: return FIT - .02, "play"
    u = lin(t, REW2 + .1, END - 1 / FPS); return (FIT - .02 + (SNAP - .1 - FIT + .02) * lin(u, 0, .66)) if u < .66 else (SNAP - .1) * (1 - lin(u, .66, 1)), "rew"


_lm = {}
def lens(im, k, v):
    """a security camera's glass: the middle bulges, the corners bend in and go dark. k, v: how much (0 = the film's own picture)."""
    if k <= .001 and v <= .001: return im
    h, w = im.shape[:2]; key = (h, w, round(k, 3), round(v, 3))
    if key not in _lm:
        if len(_lm) > 3: _lm.clear()
        X, Y = np.meshgrid(np.linspace(-1, 1, w, dtype=np.float32), np.linspace(-1, 1, h, dtype=np.float32)); asp = h / w; r2 = (X * X + Y * Y * asp * asp) / (1 + asp * asp); s = 1 - k + k * r2
        _lm[key] = ((X * s + 1) * (w - 1) / 2, (Y * s + 1) * (h - 1) / 2, cv2.merge([1 - v * np.clip((r2 - .32) / .68, 0, 1) ** 1.5] * 3))
    mx, my, dk = _lm[key]; return cv2.multiply(cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), dk, dtype=cv2.CV_8U)


def clock(c, x, y, size, m, a=1.0):
    """the recorder's time, the story's own: it runs back when the tape does. Each digit in its own place, so it does not shake."""
    s = 41 * 60 + 7 + max(0, m); txt = "09:%02d:%04.1f" % (int(s // 60), int(s % 60 * 10) / 10); c.select_font_face("Inter", 0, 1); c.set_font_size(size); c.set_line_join(1); c.new_path()
    for ch in txt: d = size * (.32 if ch in ":." else .66); e = c.text_extents(ch); c.move_to(x + d / 2 - e.width / 2 - e.x_bearing, y); c.text_path(ch); x += d
    c.set_source_rgba(0, 0, 0, .75 * a); c.set_line_width(size * .16); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, a); c.fill()


def sign(im, kind, a, t, m=0.0):
    """what the recorder writes on its picture: the two arrows, and the lines of a tape running back."""
    if a <= 0: return im
    h, w = im.shape[:2]; z = w / 1672; o = np.dstack([im, np.full((h, w), 255, np.uint8)])
    if kind == "rew":
        g = np.random.default_rng(int(t * FPS))
        for y in g.integers(0, h - 30, 4): d = int(g.integers(10, 42) * z * a) * (1 if g.random() < .5 else -1); n = int(g.integers(8, 26) * z) + 2; o[y:y + n] = np.roll(o[y:y + n], d, 1)
    s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(z, z); c.set_line_join(1)
    if kind == "rew":
        c.translate(1330, 640)
        for dx in (0, 118): c.move_to(dx, 0); c.line_to(dx + 108, -78); c.line_to(dx + 108, 78); c.close_path()
        c.set_source_rgba(0, 0, 0, .8 * a); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.identity_matrix(); c.scale(z, z); clock(c, 1180, 112, 74, m, a); s.flush(); return o[..., :3].copy()


def remote(c, x, y, s, ang, press):
    """season 2's remote (E01, the one the Client opens with his screwdriver): a black stick, one green button at its end."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); r = 5; w, y0, y1 = 16, -74, 30
    c.new_sub_path(); c.arc(-w + r, y0 + r, r, 3.14, 4.71); c.arc(w - r, y0 + r, r, 4.71, 0); c.arc(w - r, y1 - r, r, 0, 1.57); c.arc(-w + r, y1 - r, r, 1.57, 3.14); c.close_path()
    c.set_source_rgb(.10, .11, .13); c.fill_preserve(); c.set_source_rgb(.05, .04, .04); c.set_line_width(2.4); c.stroke()
    c.rectangle(-w + 4.5, y0 + 8, 2.4, 70); c.set_source_rgb(.30, .31, .35); c.fill()
    c.arc(0, -27, 8.6, 0, 7); c.set_source_rgb(*((.45, 1, .55) if press else (.20, .72, .33))); c.fill_preserve(); c.set_source_rgb(.05, .04, .04); c.set_line_width(1.8); c.stroke()
    for q, yy in enumerate((-62, -49)): [(c.arc(xx, yy, 2.6, 0, 7), c.set_source_rgb(.55, .56, .60), c.fill()) for xx in (-6, 6)]
    c.restore()


# Tomas 22 Dec (board v5): Father counts money (Gemini's cell A5 of his approved library, seated), the Client has the remote. The counting itself: Tomas's 16 frames (bloopers/dad_money/sheet_v1.jpg). The Client's fist: cell FX3's fist with the
# thumb up, in the Client's skin (his own library has it at 84 px a head only)
P.FA = (134, 774, .86); LIB = P.CAN + "/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/"
CPS = 12                                                                                     # his cells a second
HAND, COUNT = [False], [0.0]                                                                 # the Client presses; how far Father's hand is with the next note
CHINY, GZ, CHIN, HX = P.FA[1] - 252 * P.FA[2], 97 / 249., 270, 260                       # a cell of his sheet (512 px): to frame units, the chin, the middle


def skin_of(g): b = g.astype(int); return ((b[..., 2] > 190) & (b[..., 2] - b[..., 0] > 50) & (b[..., 1] > 130)).astype(np.uint8)


def surf(g, q):
    q = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.0); o = np.ascontiguousarray(np.dstack([(g * q[..., None]).astype(np.uint8), (q * 255).astype(np.uint8)])); return cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, g.shape[1], g.shape[0]), o


def blob(skin, x0, y0, x1, y1, k):
    q = np.zeros_like(skin); q[y0:y1, x0:x1] = skin[y0:y1, x0:x1]; c, _ = cv2.findContours(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    q[:] = 0; cv2.drawContours(q, [max(c, key=cv2.contourArea)], -1, 1, -1); return cv2.dilate(q, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))


def _money():
    """the 16 cells, the magenta out of them: (the body without the head, the note where it passes in front of the head) each."""
    S = cv2.imread("../bloopers/dad_money/sheet_v1.jpg"); out = []; head = np.array([(120, 0), (120, 215), (168, 222), (205, 252), (258, 272), (315, 254), (352, 222), (400, 215), (400, 0)], np.int32)
    for i in range(16):
        g = S[i // 4 * 512:i // 4 * 512 + 512, i % 4 * 512:i % 4 * 512 + 512].astype(np.float32); m = np.minimum(g[..., 0], g[..., 2]) - g[..., 1]; a = 1 - np.clip((m - 45) / 130, 0, 1)
        f = np.clip(g - (1 - a[..., None]) * np.array([255, 0, 255], np.float32), 0, 255); a[508:] = 0; h = np.zeros((512, 512), np.uint8); cv2.fillPoly(h, [head], 1)
        gr = ((g[..., 1] - g[..., 2] > 12) & (g[..., 1] - g[..., 0] > 25)).astype(np.uint8); gr = cv2.morphologyEx(gr, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); note = cv2.dilate(cv2.morphologyEx(gr, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) * h
        def sf_(q): q = q.astype(np.float32); o = np.ascontiguousarray(np.dstack([np.minimum(f * (q * (a > 0))[..., None], 255), q * a * 255]).astype(np.uint8)); return cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 512, 512), o
        out.append((sf_(1 - h), sf_(note) if note.any() else None))
    return out


def _fist():
    g = cv2.imread(LIB + "father_library_fix_v1.png")[630:1252, 4:622]; q = blob(skin_of(g), 82, 310, 203, 510, 9); g = np.clip(g * np.array([.55 / .65, .69 / .76, .90 / .93]), 0, 255).astype(np.uint8); return surf(g, q)


CELLS = _money(); FIST = _fist()
def lay(c, s, dx=0, dy=0): c.save(); c.translate(P.FA[0] + (dx - HX) * GZ, CHINY + (dy - CHIN) * GZ); c.scale(GZ, GZ); c.set_source_surface(s[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


_F, _D, _C = dh_cast.father, W.S8.desk, client_ps.client
def father(k, x, feet, s, face="hard", look=(0, 0), **q): o = _F(k, x, feet, s, face=face, look=look, **q); b, n = CELLS[int(COUNT[0]) % 16]; lay(k.c, b); n and lay(k.c, n); return o


GRIP = (450, 616)                                                                            # the middle of the Client's fist
def client(k, x, feet, s, pose="open", face="bored", look=(0, 0), **q):
    with BH.no_hands(): o = _C(k, x, feet, s, of_cast.arms_to(x, feet, s, False, ((GRIP[0] + 3, GRIP[1] + 13),)), face, look=look, **q); c = k.c; X, Y = GRIP; z = .2276 * 1066 / 627
    remote(c, X - 1, Y - 42 + (3.2 if HAND[0] else 0), .64, -.05, HAND[0]); c.save(); c.translate(X, Y); c.scale(-z, z); c.translate(-140, -425); c.set_source_surface(FIST[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore(); return o


dh_cast.father = father; client_ps.client = client
for w in ("father", "client"): P.OPT[w] = dict(below=False); P.MAXW[w] = 118


def office(t):
    m, kind = tape(t); n, f, q = at(max(0, m)); u = lin(t, PUSH, END - 1 / FPS); e = ease(u); full = 1706 / P.TV[2]
    z = full ** e; tx, ty = P.TV[0] + P.TV[2] / 2, P.TV[1] + P.TV[2] * 9 / 32; qz = (z - 1) / (full - 1); g = (tx + (270 - tx) * qz, ty + (480 - ty) * qz)
    pw = 1920 * 1.40 + (3412 - 1920 * 1.40) * e; ph = pw * 9 / 16; X0, Y0 = P.X0, P.Y0; cx = X0 + 960 + (1706 - X0 - 960) * e; cy = Y0 + 540 + (960 - Y0 - 540) * e
    x0 = int(np.clip(cx - pw / 2, 0, 3412 - pw)); y0 = int(np.clip(cy - ph / 2, 0, max(0, 1920 - ph)))
    pic = P.bits(P.wide(n, f), q)[y0:y0 + int(ph), x0:x0 + int(pw)]; pic = cv2.resize(pic, (1706, 960), interpolation=cv2.INTER_AREA) if z < 2 else pic
    a = 1 - lin(e, .45, .9); pic = sign(P.cctv(lens(pic, .30 * a, .62 * a), a), kind, a, t, m)
    HAND[0] = REW1 - .03 <= t < REW1 + .3 or REW2 - .03 <= t < REW2 + .3
    a2 = SAY2 + LEN(W2); UP = BACK + 4 / CPS; up = UP <= t < a2 + .1; COUNT[0] = (t - OFFICE) * CPS if t < REPLAY else 12 + min(4, (t - BACK) * CPS) if t < a2 + .1 else (t - a2 - .1) * CPS      # he counts; once he stops and looks up at the TV
    P.CM[0] = P.flap(W1, SAY1, t); dh_cast.MOUTH_CODE[0] = P.flap(W2, SAY2, t); a2 = SAY2 + LEN(W2)
    client_ps.cof.FACES["bored"]["lid"] = .46 + .5 * float(np.interp(t - a2 - .1, (0, .22, .36, .56), (0, 1, 1, 0)))
    say = ("client", LINE1) if SAY1 <= t < SAY1 + LEN(W1) + .15 else ("father", LINE2) if SAY2 <= t < a2 + .15 else None
    return P.office(pic, faceF="hard", say=say, cam=(z, (tx, ty), g) if u > 0 else None, lookC=(-.25, -1), lookF=(.25, -1) if up else (.25, 1), clear=lin(e, .45, .9))


TILT = -.122                                                                                 # the replay's dutch angle, 7 degrees (Tomas 22 Dec: here only)
CRACK = .95                                                                                  # seconds into the replay when it gives
def replay(u):
    """the break again: the camera at the armrest, drawn at this size, the pieces at a ninth of their speed."""
    Z = 1.98 + .07 * u; fx, fy = 169, 535; kb = L.base; off = u - CRACK; pull = ease(lin(u, 0, CRACK)); go = 1 - (1 - lin(off, 0, 2.2)) ** 3 if off > 0 else 0; slow = off * .115 + .012
    def M(c): c.identity_matrix(); c.scale(2, 2); c.translate(270, 470); c.rotate(TILT); c.scale(Z, Z); c.translate(-fx, -fy)
    def base(c, wide): M(c); c.translate(0, L.SH)
    L.base = base
    try:
        s, c = L.lobby(); base(c, False); k = kit.Ctx(c, 0); S, X, FE = L.S, L.X, L.FEET; f = S / .60; hx = X - 91 * S - (L.GRIP[0] - L.BODY) * 212 * .62 * f / (L.HEM - L.TOP); B.shadow(k, X, FE, 78 * f)
        L.throne(k, X, FE, S, arms=(1,) if off > 0 else (-1, 1), ang=.05 * pull + (.22 * np.exp(-off * .7) * np.cos(off * 3.2) - .02 if off > 0 else 0)); wob = 1.3 * np.sin(u * 46) * pull if off <= 0 else 0
        L.bot(k, X, FE, S, look=(-1, .3), tilt=.02 * pull)
        if off > 0: P.torn(k, X - 90 * S, FE - 112 * S, -1, S * 1.15)
        def piece(kk):
            if off > 0: L.armrest(kk, S, -.16 * go); P.torn(kk, S, 17 * S, 1, S * 1.15)
        L.pam(k, hx - 13 - 3 * pull + wob - 30 * go, FE + 15, f, lean=.12 - .05 * pull - .07 * go, held=piece)
        if off <= 0 and pull > .25:                                                          # the post is going: a crack runs across it
            c.set_source_rgb(.10, .06, .05); c.set_line_width(1.5); c.set_line_join(1); n = 1 + int(4 * lin(pull, .25, .95)); x, y = X - 98 * S, FE - 122 * S; c.move_to(x, y)
            for i in range(n): c.line_to(x + (i + 1) * 3.4 * S, y + (5 if i % 2 else -5) * S)
            c.stroke()
        im = L.finish(s, c, False)
    finally: L.base = kb
    if off > 0:
        o = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); M(c)
        for b in P.BITS: x, y, a = P.fall(b, slow); P.bit(c, b, x, y, a)
        s.flush(); im = o[..., :3].copy()
    im = lens(im, .12, .50); q = im.astype(np.float32); g = q.mean(2, keepdims=True); q = (q * .84 + g * .16) * np.array([.97, 1., .96]); q[::8] *= .95; q[1::8] *= .95; o = np.dstack([np.clip(q, 0, 255).astype(np.uint8), np.full(im.shape[:2], 255, np.uint8)])
    s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.select_font_face("Inter", 0, 1); c.set_font_size(58); c.set_line_join(1)      # the recorder's words, clear of the phone's own (y > 240, x < 940)
    c.move_to(646, 336); c.text_path("REPLAY"); c.set_source_rgba(0, 0, 0, .75); c.set_line_width(11); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.fill()
    c.move_to(580, 288); c.line_to(626, 315); c.line_to(580, 342); c.close_path(); c.set_source_rgba(0, 0, 0, .75); c.set_line_width(11); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.fill()
    clock(c, 580, 408, 50, SNAP + off * .115); s.flush(); return o[..., :3].copy()


def frame(t):
    if t < OFFICE: n, f, q = at(t); return P.live(n, f, q)
    if REPLAY <= t < BACK: return replay(t - REPLAY)
    return office(t)


if __name__ == "__main__":
    A = P.STILLS; print("end", END)
    if not P.DST.endswith("mp4"):
        for t in A: cv2.imwrite(P.DST % f"{t:05.2f}", frame(t))
        sys.exit()
    a, b = [round(v) for v in A] if A else (0, round(END * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-movflags", "+faststart", P.DST], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait()
