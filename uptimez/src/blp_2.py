"""Blooper 2, the carousel (Tomas 22 Dec: "Pam suka Dad"), 8.37 s, song C: Pam pushes, the throne with Father goes round, every push faster;
it stops, he looks at us. Runway take C: 19 drawings of one full turn, ours to time; Pam's push is its own layer. The hall and the robot are code.
python3 blp_2.py <canon> <takeC.mp4> <out.mp4 | still %s> [still times]"""
import sys
CAN, TK, DST, STILLS = *sys.argv[1:4], [float(v) for v in sys.argv[4:]]; sys.argv = ["x", CAN, "x", "none"]
import blp_carousel as C, blp_take as K, blp_board as B, blp_two as W, kit, cairo, cv2, math, subprocess, numpy as np
from scipy.interpolate import PchipInterpolator
FPS, END = 30, 251 / 30
S = .62; X, FEET, CROP = 420, 492, (250, 63, 650)                                          # world; the window is 366 wide
TURNS = PchipInterpolator([0, .08, .38, 2.3, 3.35, 4.1, 4.7, 5.25, 5.85, 7.1, 7.3, 7.52, 9], [0, 0, 0, 1, 2, 3, 4, 5, 6, 7.0, 7.055, 7, 7])
PUSH = (.04, 1.95, 3.02, 3.8)                                                            # her pushes begin; the hand lands .33 s later
BLINK = 7.8
v = cv2.VideoCapture(TK); RAW = []
while True:
    ok, f = v.read()
    if not ok: break
    RAW.append(f)
GX, GF = (1920 / 3.35 / 2 - 42), 1015 / 3.35                                              # the key's throne x and feet, units


def face():
    """our own tag's words, drawn by the set's code at the take's size."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(s); c.scale(3.35, 3.35); k = kit.Ctx(c, 0); B.throne(k, GX, GF, .60); s.flush()
    a = np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., :3]; x, y = int((GX - 57.5) * 3.35), int((GF - 222) * 3.35); return cv2.resize(a[y:y + 75, x:x + 175], (117, 50), interpolation=cv2.INTER_AREA)


TAG = face()


def card(im):
    """the blank card in a take frame: x, y, w, h."""
    i = im[60:260, 300:760].astype(int); m = ((i.min(2) > 212) & (i[..., 2] - i[..., 0] > 6)).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(m); j = 1 + int(np.argmax(st[1:, 4])); return st[j][0] + 300, st[j][1] + 60, st[j][2], st[j][3]


W0 = card(RAW[0]); CUTX = 696                                                             # take px: right of it Pam alone


def hand(im):
    """Pam's reaching hand left of CUTX: skin next to the armrest, with its outline."""
    i = im.astype(int); m = ((i[..., 2] > 215) & (i[..., 1] > 165) & (i[..., 1] < 240) & (i[..., 0] > 110) & (i[..., 0] < 215)); m |= (i[..., 0] > 115) & (i[..., 1] < 105) & (i[..., 2] > 75) & (i[..., 2] < 150) & (i[..., 0] - i[..., 1] > 45); m = m.astype(np.uint8);          # skin, or her purple sleeve
    m[:, :620] = 0; m[:, CUTX + 70:] = 0; m[:425] = 0; m[520:] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for j in range(1, n):
        if st[j][0] + st[j][2] > CUTX - 26 and st[j][4] > 60: keep[l == j] = 1
    return cv2.dilate(cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), np.ones((7, 7), np.uint8))


def layers():
    keyed = [K.key(f) for f in RAW]; seq = [0] + list(range(17, 88, 4)); thr, pam = [], []
    for n, i in enumerate(seq):
        a = keyed[i].copy(); nl, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 110).astype(np.uint8)); pj = l[420, 860]
        if (l[600:640, 470:520] == pj).any(): h = hand(RAW[i]); a[:, 745:] = 0; a[cv2.dilate(h, np.ones((9, 9), np.uint8)) > 0] = 0; print("touching", i)
        else: a[cv2.dilate((l == pj).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0; a[:, 790:] = 0
        if n < 6 or n > 13:
            x, y, w, q = card(RAW[i])
            if w > .93 * W0[2]:
                x0, y0 = x + (w - 117) // 2, y + (W0[3] - 50) // 2 + 5; z = a[y0:y0 + 50, x0:x0 + 117]; z[..., :3] = np.where(z[..., 3:] > 200, TAG, z[..., :3])
        thr.append(np.ascontiguousarray(a))
    for i in range(0, 23):
        a = keyed[i].copy(); h = hand(RAW[i]); m = np.zeros(a.shape[:2], bool); m[:, 745:] = True; m |= h > 0; a[~m] = 0
        a[540:, :790] = 0                                                                 # the throne's red knob is not hers
        pam.append(np.ascontiguousarray(a))
    return thr, pam


THR, PAM = layers(); KNOB = None


def blink(im):
    o = im.copy()
    for x, y in ((521, 325), (572, 325)):
        skin = o[y + 22, x].tolist(); cv2.ellipse(o, (x, y - 2), (18, 12), 0, 0, 360, skin, -1, cv2.LINE_AA); cv2.line(o, (x - 15, y + 2), (x + 15, y + 2), (22, 18, 20, 255), 3, cv2.LINE_AA)
    return np.ascontiguousarray(o)


def put(k, im, x, feet, s):
    f = s / .60; c = k.c; sf = cairo.ImageSurface.create_for_data(im, cairo.FORMAT_ARGB32, 1280, 720); c.save(); c.translate(x, feet); c.scale(f / K.ZT, f / K.ZT); c.translate(-GX * K.ZT, -GF * K.ZT)
    c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


BG = [None]


def frame(t):
    x0, y0, hh = CROP; Z = 1920 / hh
    if BG[0] is None:
        pl = W.floor_on(cv2.imread(B.PLATE), more=380); u = 960 / pl.shape[1]; bg = cv2.warpAffine(pl, np.float32([[Z * u, 0, -x0 * Z], [0, Z * u, -y0 * Z]]), (1080, 1920), flags=cv2.INTER_CUBIC)
        bg = cv2.addWeighted(bg, 1.6, cv2.GaussianBlur(bg, (0, 0), 2.2), -.6, 0); BG[0] = cv2.cvtColor(bg, cv2.COLOR_BGR2BGRA)
    buf = np.ascontiguousarray(BG[0].copy()); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); k = kit.Ctx(c, 0); c.scale(Z, Z); c.translate(-x0, -y0); f = S / .60
    tr = float(TURNS(t)); speed = float(TURNS(t + .02) - TURNS(t - .02)) / .04 if t > .02 else 0; fr = tr % 1; n = int(round(fr * len(THR))) % len(THR)
    a = 2 * math.pi * fr; rx = X - 128 * f; hop = -abs(math.sin(t * 13)) * 5 * min(1, speed / 1.6) - 1.6 * math.sin(2 * math.pi * 6 * t / END)
    B.shadow(k, rx, FEET - 6, 26 * f); B.robot(k, rx, FEET - 6 + hop, .50 * f, ((-30, -20), (30, 20)) if speed < .9 else ((-60, -128), (60, 128)), .05 * math.sin(t * 13) * min(1, speed), (math.sin(a) * .9 if speed > .1 else .8, -.1))
    B.shadow(k, X, FEET, 80 * f); im = THR[n]
    if n == 0 and BLINK <= t < BLINK + .17: im = blink(im)
    B.shadow(k, X + 141 * f, FEET + 4 * f, 34 * f); put(k, im, X, FEET, S)
    p = 0
    for b in PUSH:
        if b <= t < b + .75: p = min(22, int((t - b) * 30))
    put(k, PAM[p], X, FEET, S); s.flush(); return buf[..., :3].copy()


if __name__ == "__main__":
    if STILLS:
        for t in STILLS: cv2.imwrite(DST % ("%05.2f" % t), frame(t))
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
    for i in range(round(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
