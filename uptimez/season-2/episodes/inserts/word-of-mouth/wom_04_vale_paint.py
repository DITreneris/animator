"""The Official Photo, the painting piece, layout 3: the whole TV frame is seen (left edge too), and paint appears only where the brush has been.
Everything (TV, photo, Vale) is the fixed layout of wom_04_vale_fixed seen from a little further away (K), standing on the same desk."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np
import wom_04_vale_fixed as F
T, Q = F.T, F.Q; K, TX, TY = .867, 128, 185; TV = (60, 262, 817, 1330)                    # left, top, right, bottom of the glass
LEFT, RIGHT = F.LEFT, F.RIGHT; Zp = F.Z * K; Xp, Yp = F.X0 * K + TX, F.Y0 * K + TY
def st(n, ox, dy=0.): t = T.tip(n); return (t[0] * F.S + ox - F.X0) / F.Z, (t[1] * F.S + F.OY + dy - F.Y0) / F.Z
def frame(n, pic, ox, dy=0., col=None):
    o = T.wall.copy(); x0, y0, x1, y1 = TV
    for g, c in ((34, Q.INK), (22, (44, 36, 40))): cv2.rectangle(o, (x0 - g, y0 - g), (x1 + g, y1 + g), c, -1)
    w = cv2.warpAffine(pic, np.float32([[Zp, 0, Xp], [0, Zp, Yp]]), (1080, 1920), flags=cv2.INTER_AREA); o[y0:y1, x0:x1] = w[y0:y1, x0:x1]
    s = F.S * K; g = cv2.warpAffine(T.vale(n, col), np.float32([[s, 0, ox * K + TX], [0, s, (F.OY + dy) * K + TY]]), (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); q = g[..., 3:] / 255.
    o = np.uint8((o * (1 - q) + g[..., :3]).clip(0, 255)); o[T.E:] = T.room[T.E:]; return o
rng = np.random.RandomState(4); _n = cv2.GaussianBlur(rng.rand(2576, 1449).astype(np.float32), (0, 0), 7); _n = (_n - _n.mean()) / _n.std()
def band(a, b, r):
    """the band of radius r the brush leaves between two tip positions, with a hand painted edge."""
    m = np.full((2576, 1449), 255, np.uint8); cv2.line(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 0, 3); return cv2.distanceTransform(m, cv2.DIST_L2, 5) + _n * 5 < r
def mix(a, b, m): m = cv2.GaussianBlur(np.float32(m), (0, 0), .8)[..., None]; return np.uint8(a * (1 - m) + b * m)
def under(n, ox, dy):
    """photo pixels hidden by his hand and forearm: what the hand wipes over."""
    s = F.S; g = cv2.warpAffine(T.vale(n)[..., 3], np.float32([[s / F.Z, 0, (ox - F.X0) / F.Z], [0, s / F.Z, (F.OY + dy - F.Y0) / F.Z]]), (1449, 2576)); return cv2.erode(np.uint8(g > 200), np.ones((9, 9), np.uint8)) > 0
def pics():
    S0, RED, S1, S2 = T.S0, F.specks(T.RED), F.specks(T.S1), F.specks(T.S2)
    a = S0[1240:1600, 820:1060].astype(np.float32); d = a[..., 0] - a[..., 2]; _, l = cv2.connectedComponents(np.uint8(d > 78)); m = cv2.dilate(cv2.morphologyEx(np.uint8(l == l[160, 80]), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), np.ones((7, 7), np.uint8)) > 0   # his right sleeve, from the clean blue picture:
    t = (np.clip((d - 8) / 34, 0, 1) * m)[..., None]; g = np.clip(53 + (a[..., :1] - 165) * .13, 34, 62) + np.float32([2, 0, 0]); n = np.uint8(a * (1 - t) + g * t); S1[1240:1520, 862:1060] = n[:280, 42:]; S1[1520:1600, 872:1060] = n[280:, 52:]                 # the blue turned to grey, its own outline and folds kept
    k = np.zeros(S1.shape[:2], bool); k[1215:1610, 675:865] = 1; S2 = np.where(k[..., None], S2, S1); return S0, RED, S1, S2
def plan():
    """[clip frame, ox, dy, from, to, radius or 0 (brush off), hand wipes, tip colour, own sound]"""
    S0, RED, S1, S2 = pics(); L = []; e = lambda t: t * t * (3 - 2 * t)
    def go(ns, ox, dy, a, b, r=0, hand=False, col=None, snd=False, bob=0.):
        """from where he is to (ox, dy) over the frames ns."""
        o0, d0 = (L[-1][1], L[-1][2]) if L else (ox, dy); ns = list(ns)
        for i, n in enumerate(ns): t = e((i + 1) / len(ns)); L.append([n, o0 + (ox - o0) * t, d0 + (dy - d0) * t - bob * np.sin(np.pi * t), a, b, r, hand, col, n if snd else None])
    R = RIGHT
    go(range(12, 23), LEFT + 18, 0, S0, RED, 66, snd=True); go(range(23, 29), LEFT - 18, 0, S0, RED, snd=True); go([36, 36], -72, 0, S0, RED)              # "Too red.": down, back up
    go(range(36, 44), -72, 150, S0, RED, 66); go(range(43, 36, -1), 22, 150, S0, RED, 66); go([36, 35], 22, 60, S0, RED)                                       # down to the hem behind the desk, and up
    go([35, 34, 34, 34, 34, 34, 35, 35], 128, 0, RED, S1, bob=16)                                                                                             # the step to the right
    go(range(35, 44), 128, 0, RED, S1, 66); go(range(43, 35, -1), 178, 0, RED, S1, 70, True); go(range(36, 44), 128, 150, RED, S1, 70, True); go([43, 42, 42, 43], 178, 158, RED, S1, 70, True)
    go(range(44, 54), 172, 0, RED, S1, 76, True, snd=True); go(range(54, 62), R - 9, 0, S1, S1, snd=True)                                                      # up over the sleeve to the hair: "Too blue."
    go([31] * 15, R - 9, 0, S1, S1); go([32, 33] + list(range(68, 82)), R, 0, S1, S1); go(range(112, 128), R, 0, S1, S1)                                      # stopped at the hair, hand down, his own scarf
    go(range(128, 149), 26, 8, S1, S2, 46, col=T.TEAL, snd=True); go(range(149, 161), 150, 42, S1, S2, 48, col=T.TEAL, snd=True)                               # "Something forgettable.": round the neck and back
    go([36], 112, 20, S1, S2, col=T.TEAL); go(range(36, 44), 104, 140, S1, S2, 50, col=T.TEAL); go(range(43, 35, -1), 142, 60, S1, S2, 50, col=T.TEAL)         # the tail, down and up
    go(range(169, 180), R, 0, S2, S2, col=T.TEAL); go([179] * 3, R, 0, S2, S2, col=T.YEL); go(range(178, 167, -1), R - 16, 0, S2, S2, col=T.YEL)
    p = st(168, R - 16); D = S2.copy(); cv2.circle(D, (int(p[0]) - 1, int(p[1]) + 1), 13, (62, 208, 250), -1, cv2.LINE_AA)
    go([168] * 3, R - 16, 0, D, D, col=T.YEL); go(range(169, 180), R, 0, D, D, col=T.YEL); go(range(204, 217), R, 0, D, D, col=T.YEL); return L
def states(L):
    """the photo at every frame: only what the brush (and the wiping hand) has passed is new."""
    M = None; key = None; last = None; out = []
    for n, ox, dy, a, b, r, hand, col, _ in L:
        if key != (id(a), id(b)):
            if M is not None and key[0] != key[1]: print("left unpainted", int((np.abs(A.astype(int) - B.astype(int)).max(2) > 40)[1200:1600][~M[1200:1600]].sum()))
            key = (id(a), id(b)); A, B = a, b; M = np.zeros(a.shape[:2], bool); last = None
        p = st(n, ox, dy)
        if r: M |= band(last or p, p, r); last = p
        else: last = None
        if r and hand: M[:, 825:] |= under(n, ox, dy)[:, 825:]
        out.append(b if a is b else mix(a, b, M))
    return out
if __name__ == "__main__":
    import glob, subprocess, soundfile as sf
    L = plan(); P = states(L); print(len(L), round(len(L) / 24, 2))
    if "--check" in sys.argv: sys.exit()
    O = "/tmp/v54/all"; os.makedirs(O, exist_ok=True); [os.remove(x) for x in glob.glob(O + "/*")]
    for i, (l, p) in enumerate(zip(L, P)): cv2.imwrite("%s/%04d.png" % (O, i), frame(l[0], p, l[1], l[2], l[7]), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    a, r = sf.read("/tmp/v54/a48.wav"); w = np.zeros(len(L) * 2000); s = 0
    for i in range(1, len(L) + 1):
        if i == len(L) or L[i][8] is None or L[i - 1][8] is None or L[i][8] != L[i - 1][8] + 1:
            if L[s][8] is not None: x = a[(L[s][8] - 1) * 2000:(L[s][8] - 1 + i - s) * 2000].copy(); w[s * 2000:s * 2000 + len(x)] = x * np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 400.)
            s = i
    sf.write("/tmp/v54/cut.wav", w, r); subprocess.run('ffmpeg -v error -y -framerate 24 -i %s/%%04d.png -i /tmp/v54/cut.wav -vf scale=720:-2 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac "/tmp/v54/new.mp4"' % O, shell=True, check=True)
