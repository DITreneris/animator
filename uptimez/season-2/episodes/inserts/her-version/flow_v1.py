"""The two terrace scenes off Tomas's drawings (terrace_v1). Between two drawings each head and hand sets out for its next place and arrives from the last one; nothing is painted new."""
import cv2, numpy as np
from functools import lru_cache
import terrace_v1 as T
from terrace_v1 import W, H, mix, EL
PT = {"p1": {"S": (311, 605), "R": (818, 474), "C": (867, 916), "h": (769, 949)}, "p2": {"S": (311, 605), "R": (795, 540), "C": (883, 932), "h": (769, 949)}, "p3": {"S": (311, 605), "R": (811, 523), "C": (867, 916), "h": (670, 834)}, "p4": {"S": (294, 605), "R": (785, 474), "C": (857, 900), "h": (409, 785)}, "p5": {"S": (311, 621), "R": (785, 474), "C": (857, 916), "h": (670, 867)}, "p6": {"S": (278, 638), "R": (801, 474), "C": (857, 916), "h": (425, 1046)},
      "s1": {"R": (213, 590), "M": (779, 640), "h": (470, 716)}, "s2": {"R": (314, 628), "M": (666, 804), "h": (515, 1055)}, "s3": {"R": (254, 615), "M": (663, 716), "h": (530, 1055)}, "s4": {"R": (244, 615), "M": (570, 590), "h": (1010, 648)}, "s5": {"R": (246, 615), "M": (779, 615), "h": (460, 791)}, "s6": {"R": (274, 603), "M": (731, 665), "h": (640, 850)}}
FIX = {"p": ((60, 1240), (300, 1240), (520, 1260), (760, 1240), (980, 1240), (500, 1420), (900, 1440)), "s": ((60, 1130), (240, 1150), (530, 1230), (690, 1230), (860, 1230), (1000, 1230), (200, 1330), (600, 1330), (700, 1130))}
def field(src, mv, fix, s=125.):
    """smooth displacement: the points in src go by mv, the points in fix stay"""
    P = np.float32(list(src) + list(fix)); D = np.zeros_like(P); D[:len(src)] = mv; g = lambda a, b: np.exp(-((a[:, None] - b[None]) ** 2).sum(2) / 2 / s ** 2); w = np.linalg.solve(g(P, P) + .02 * np.eye(len(P)), D); y, x = np.mgrid[0:H:4, 0:W:4].astype(np.float32); f = (g(np.stack([x.ravel(), y.ravel()], 1), P) @ w).reshape(*x.shape, 2).astype(np.float32); return cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)
def warp(im, f, inter=cv2.INTER_CUBIC): y, x = np.mgrid[0:H, 0:W].astype(np.float32); return cv2.remap(im, x - f[..., 0], y - f[..., 1], inter, borderMode=cv2.BORDER_REPLICATE)
def lim(v, m): v = np.float32(v); n = np.hypot(*v); return v * min(1, m / (n + 1e-6))
SPLIT = {"p": 610, "s": 420}
def go(a, b, t, pic=None, no=""):
    """t < .5: drawing a on its way; else drawing b arriving"""
    return (pic or get)(a if t < .5 else b)                                               # 29 Dec: no stretching, one drawing and then the next
NAP3 = ((705, 1010), (735, 1040), (775, 1090), (850, 1120), (850, 1160), (885, 1190), (850, 1240), (845, 1300), (845, 1350), (800, 1345), (760, 1310), (700, 1310), (688, 1200), (668, 1060), (690, 1015))
@lru_cache(None)
def get(n):
    if n == "p3":                                                                          # Gemini's stroke of light on her arm goes
        a = T.frame("p3").copy(); r = a[950:1012, 700:738]; q = np.uint8(r.min(2) > 205); a[950:1012, 700:738] = cv2.inpaint(r, cv2.dilate(q, EL(5)), 3, cv2.INPAINT_TELEA); return a
    if n == "p3L":                                                                         # the napkin has landed, her face has not heard yet
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(NAP3)], 1); m = cv2.dilate(m, EL(11)); l = cv2.dilate(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32(T.NAP4)], 1), EL(15)); hand = np.zeros((H, W), np.uint8); hand[1000:1175, :694] = 1; w = cv2.dilate(np.uint8(get('p3').min(2) > 140), EL(19)); w[:, :656] = 0; sk = get('p3').astype(int); w &= 1 - cv2.dilate(np.uint8((sk[..., 2] - sk[..., 0] > 55) & (sk[..., 2] > 150)), EL(7)); w[:1010] = 0; m = (m & ((1 - hand) | w)) | l; return mix(get("p3"), T.frame("p4"), cv2.GaussianBlur(np.float32(m), (0, 0), .8))
    if n == "p4":                                                                          # the napkin stays as stained as it was a moment ago
        m = cv2.dilate(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32(T.NAP4)], 1), EL(21)); m[1168:1306, 540:1010] = 1; return mix(T.frame("p4"), T.frame("x6"), cv2.GaussianBlur(np.float32(m), (0, 0), 1))
    return T.frame(n)
def seq(d, k, pic=None):
    """(arrives at, drawing, drawings on the way)"""
    for i, (t, n, w) in enumerate(k):
        if d < t: return get(k[i - 1][1]) if d < t - w else go(k[i - 1][1], n, (d - (t - w) + 1) / (w + 1), pic)
    return get(k[-1][1])
def oops(d): return seq(d, ((0, "p1", 0), (3, "x1", 0), (5, "x2", 0), (7, "p2", 0), (11, "x3", 0), (13, "x4", 0), (15, "x5", 0), (18, "x6", 0), (20, "p4", 0), (27, "x7", 0), (29, "p5", 0), (35, "x8", 0), (37, "p6", 0)))
BOX = (500, 1030, 760, 1180)
def write(n, dx, dy, x):
    """his hand with the pen goes over the sheet, the sheet stays; x: how far the name has come"""
    a, c = T.paper(n) if n == "s2" else None, T.frame("s1"); a = T.frame("s2") if n == "s2" else bare3(); x0, y0, x1, y1 = BOX; m = np.zeros((H, W), np.float32); q = cv2.absdiff(a, c).max(2); q = cv2.morphologyEx(np.uint8(q > 34), cv2.MORPH_OPEN, EL(3)); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, EL(15)); k, L, S, _ = cv2.connectedComponentsWithStats(q[y0:y1, x0 - 80:690]); q = np.uint8(L == 1 + S[1:, 4].argmax()); m[y0:y1, x0 - 80:690] = q; m = cv2.GaussianBlur(m, (0, 0), .8)
    f = field([PT[n]["h"], (np.float32(PT[n]["h"]) + (55, 60))], [(dx, dy), (dx, dy)], ((300, 1080), (860, 1070), PT[n]["M"], PT[n]["R"], (430, 900), (640, 940), (560, 1260), (760, 1200)), 85.); o = warp(a, f); m = warp(m, f); base = T.name(c, "s4", x); b = np.zeros((H, W), np.float32); b[1052:1262, 552:745] = 1; b[1076:1262, 440:745] = 1; r = mix(base, o, m); return mix(o, r, b)
@lru_cache(None)
def bare3(): return T.sign("s3")
def sign(d):
    if d < 8: return seq(d, ((0, "s1", 0), (4, "v1", 0), (6, "v2", 0)))
    if d < 17: u = (d - 8) / 8.; return write("s2", 70 - 55 * u, -7 * (d % 2), 752 - 128 * u)
    if d < 25: u = (d - 17) / 7.; return write("s3", 6 - 48 * u, -7 * (d % 2), 624 - 70 * u)
    return seq(d, ((25, "v3", 0), (27, "s4", 0), (32, "v4", 0), (34, "v5", 0), (37, "v6", 0), (39, "v7", 0), (41, "v8", 0)))
# ---------------------------------------------------------------- 29 Dec, 15:58: "the signing still sways". One set, s1's, for the whole shot; only who acts is laid on it
RUBY = np.zeros((H, W), np.uint8); cv2.fillPoly(RUBY, [np.int32([(0, 400), (396, 400), (394, 770), (386, 850), (374, 890), (356, 960), (344, 1050), (330, 1130), (0, 1130)])], 1)
STILL = ("v1", "v2", "s3", "v3", "s4", "v4", "v5")                                                 # in these she only sits: she is s1's Ruby, to the pixel
FREE = np.zeros((H, W), np.uint8); cv2.fillPoly(FREE, [np.int32([(0, 400), (396, 400), (394, 770), (390, 850), (384, 890), (382, 1040), (330, 1130), (0, 1130)])], 1)          # his sleeve lies over her arm only in s3
@lru_cache(None)
def whole(n):
    """his whole drawing, laid on s1 at four heights (terrace_v1.frame); where Ruby only sits she is s1's, the seam runs between the two of them"""
    a = T.frame(n)
    if n not in STILL: return a
    if n in ("s3", "s4"):                                                                             # their sky ends elsewhere: the sky of s2, where he is bent low and nobody stands before it
        a = a.copy(); g = T.frame("s2")
        if n == "s3": a[:425, 390:] = g[:425, 390:]; a[425:546, 390:] = np.median(g[425:546, 600:1060], 1).astype(np.uint8)[:, None]          # flat bands there
        else: a[:480, 720:] = g[:480, 720:]; a[:480, 390:412] = g[:480, 390:412]
    m = (RUBY if n == "s3" else FREE); m = cv2.GaussianBlur(np.float32(m), (0, 0), 1.2)[..., None]; return (T.frame("s1") * m + a * (1 - m)).astype(np.uint8)
HAND = np.float32([(470, 994), (440, 990), (410, 1006), (389, 1036), (384, 1070), (392, 1092), (420, 1101), (450, 1124), (497, 1129), (524, 1112), (552, 1102), (596, 1146), (582, 1066), (584, 1040), (566, 1008), (547, 985), (541, 968), (512, 912), (490, 896), (470, 900), (464, 920), (482, 962), (498, 990)])
@lru_cache(None)
def under(n):
    """(his writing hand with the pen, cut inside the white of the cuff; the drawing without it)"""
    p = HAND if n == "s2" else (HAND + (22, 11) - (522, 1032)) * 1.02 + (522, 1032); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(p)], 1); m = cv2.dilate(m, EL(9)) if n == "s3" else m; m[1147:] = 0; a = whole(n); x0, y0, x1, y1 = 340, 860, 680, 1200; b = a.copy(); b[y0:y1, x0:x1] = cv2.inpaint(a[y0:y1, x0:x1], cv2.dilate(m, EL(5))[y0:y1, x0:x1], 4, cv2.INPAINT_TELEA); return cv2.GaussianBlur(np.float32(m), (0, 0), .8), b
def pen(n, dx, dy):
    """the hand scribbles: moved as one stiff piece, nothing bends"""
    if not (dx or dy): return whole(n)
    m, b = under(n); A = np.float32([[1, 0, dx], [0, 1, dy]]); q = cv2.warpAffine(whole(n), A, (W, H)); k = cv2.warpAffine(m, A, (W, H))[..., None]; return (q * k + b * (1 - k)).astype(np.uint8)
STROKE = ((0, 0), (5, -4), (2, 3), (-3, -3), (3, 2), (0, 0), (5, -3), (-2, 2), (0, 0))                 # on twos
def sign(d):
    if d < 8: return whole([q for t, q in ((0, "s1"), (4, "v1"), (6, "v2")) if d >= t][-1])
    if d < 25: return pen("s2" if d < 17 else "s3", *STROKE[(d - 8) // 2])
    return whole([q for t, q in ((25, "v3"), (27, "s4"), (32, "v4"), (34, "v5"), (37, "v6"), (39, "v7"), (41, "v8")) if d >= t][-1])
if __name__ == "__main__":
    import sys
    f, ds = {"o": (oops, range(0, 40)), "s": (sign, range(0, 44))}[sys.argv[1]]; r = [cv2.resize(f(d)[330:1400], (252, 250), interpolation=3) for d in ds]
    for d, x in zip(ds, r): cv2.putText(x, str(d), (4, 18), 0, .6, (255, 255, 255), 2)
    r += [r[0] * 0] * (-len(r) % 8); cv2.imwrite("/tmp/cv/tv/%st.jpg" % sys.argv[1], np.vstack([np.hstack(r[i:i + 8]) for i in range(0, len(r), 8)]))
