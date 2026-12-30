"""The Official Photo, the whole painting scene in one shot (grill of 29 Dec): one line to the hair, Cain leans in, the scarf, tap tap tap ... tap, "Nice wig.", "It's REAL!", the wig flies onto Vale, two of the same.
CLIP=/tmp/g python3 wom_04_scene.py [--check]      Vale: clip 54b in /tmp/v54/f, Cain: clip 54c in /tmp/v54c/f, 24 fps"""
import sys, os, functools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np
ARG = sys.argv[1:]
import wom_04_vale_line as W, wom_04_cain_clip as C
P, T = W.P, W.T; R = W.RIGHT; e = lambda t: t * t * (3 - 2 * np.clip(t, 0, 1)) if 0 <= t <= 1 else float(t > 1)
for n in range(217, 241): T.FIT[n] = T.FIT[216]                                                             # the brush rests there
_v = T.vale
def vale(n, col=None):
    """the blink (217-227) on the body and brush of 216: only the face changes."""
    if n < 217: return _v(n, col)
    f = _v(216, col).copy(); g = _v(n); y0, y1, x0, x1 = EYES; f[y0:y1, x0:x1] = g[y0:y1, x0:x1]; return f
T.vale = vale; EYES = (567, 662, 440, 640); WS = C.S; VX, CX = R - 70, -300                                             # the wig keeps its size; from the last tap on Vale stands a little to the left, so that all of it fits
def head(n):
    """how far his head is from where it is in frame 170, in the clip's px."""
    g = lambda m: cv2.cvtColor(np.uint8(T.vale(m)[..., :3].clip(0, 255)), cv2.COLOR_BGR2GRAY); a = g(170); x, y, w, h = BOX; r = cv2.matchTemplate(g(n)[y - 50:y + h + 50, x - 60:x + w + 60], a[y:y + h, x:x + w], cv2.TM_CCOEFF_NORMED); q = cv2.minMaxLoc(r)[3]; return q[0] - 60, q[1] - 50
def hat(img, M, src):
    q = cv2.warpAffine(src, M, (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); return np.uint8((img * (1 - q[..., 3:] / 255.) + q[..., :3]).clip(0, 255))
def mat(s, cx, hy, rot=0): M = cv2.getRotationMatrix2D((350, 530), rot, s); M[0, 2] += cx - 350; M[1, 2] += hy - 530; return M
FR, FX = (118, 121, 122, 123, 124, 125, 126, 128, 140, 145, 150), (350, 342, 329, 316, 306, 298, 294, 292, 294, 324, 353)
STILL = 9
def timeline():
    L = W.plan(); i = next(k for k, l in enumerate(L) if l[0] == 31); j = i + 18; hold = [list(L[i]) for _ in range(48 + STILL)]; L = L[:i] + hold + L[j:]; cain = {}
    a = i + 2 + STILL                                                                                 # the brush stops at the hair; nothing; then Cain
    for k, n in enumerate(range(24, 81)): cain[a + k] = (n, -900 + 508 * e((k + 1) / 8.) - 560 * e((n - 66) / 14.))   # leans in from the left: "Not the hair!", and back out
    q = L[-1][3]; go = lambda ns, col=T.YEL, ox=VX: [L.append([n, ox if np.isscalar(ox) else ox(k), 0, q, q, 0, False, col, None]) for k, n in enumerate(ns)]
    L = L[:-13]; k0 = next(k for k in range(i + 48 + STILL, len(L)) if L[k][0] == 68); L = [l for k, l in enumerate(L) if not (k0 <= k < k0 + 14 and (k - k0) % 2) and not (l[0] in (113, 115, 117, 119) and k < k0 + 40)]; t = [k for k, l in enumerate(L) if l[0] == 179 and l[7] == T.YEL]; L = [l for k, l in enumerate(L) if k not in t[4:7]]
    for k in range(11): L[k - 11][1] += (VX - R) * e((k + 1) / 11.)
    b = len(L) - 5
    for k in range(26): cain[b + k] = (88 + k, CX - 710 + 710 * e((k + 1) / 9.))                              # he is back, flattered, looking at the work
    go([179] * 7); go([66, 63, 60]); nice = len(L); go([57, 55, 54, 55, 56, 57, 58, 59, 60, 60, 59, 58, 57, 58, 59, 60, 61, 61]); go([62, 64, 66, 68, 72, 76, 80]); c = b + 26
    m = max(c, nice + 29) - c
    for k in range(m): cain[c + k] = (114 + (k // 3) % 3, CX)
    c += m
    H1 = list(range(118, 130)) + list(range(137, 184))
    for k, n in enumerate(H1): cain[c + k] = (n, CX + max(0., 351 - np.interp(n, FR, FX)))   # turned away he comes a little further in: the wig stays in the frame, the face clear of the brush
    off = c + len(H1); go([204 + k % 13 if k < 13 else 216 for k in range(off - len(L))])                          # he waits, the same face
    fly = 13
    for k in range(fly): cain[off + k] = (184 + min(k, 8), CX)
    land = off + fly; go([216] * (land - 2 - len(L))); go([217, 219, 221, 224, 227, 227, 227, 224, 221, 219, 217])
    for k in range(34): cain[land + k] = (193 + k, CX - 610 * e((k - 14) / 18.))                             # bald, looks up, slides out
    s = land + 16; go([216] * (s - len(L))); go(list(range(179, 167, -1))); go([168] * 24)
    return L, cain, off, land, nice
def fit():
    s = P.F.S * P.K; return s, int((752 - P.TX - (R - 105) * P.K) / s), int((772 - P.TY - P.F.OY * P.K) / s)
if __name__ == "__main__":
    L, cain, off, land, nice = timeline(); print(len(L), round(len(L) / 24, 2), "nice", nice, "off", off, "land", land); V = P.states(L)
    f = T.vale(170); ys, xs = np.nonzero(f[..., 3] > 200); top = ys.min(); BOX = None
    s = W.F.S * P.K if hasattr(W, "F") else P.F.S * P.K
    X = lambda x, ox: x * s + ox * P.K + P.TX; Y = lambda y: y * s + P.F.OY * P.K + P.TY
    fx = int((752 - P.TX - (R - 105) * P.K) / s); fy = int((772 - P.TY - P.F.OY * P.K) / s); BOX = (fx - 75, fy + 5, 150, 130)
    on = C.worn(); on[..., :3] *= on[..., 3:] / 255.; w0 = C.cut(184); w0[430:] = 0; w0[..., :3] *= w0[..., 3:] / 255.
    ys, xs = np.nonzero(w0[..., 3] > 128); wc = ((xs.min() + xs.max()) / 2., (ys.min() + ys.max()) / 2.); ys, xs = np.nonzero(on[..., 3] > 128); oc = ((xs.min() + xs.max()) / 2., (ys.min() + ys.max()) / 2.); print("wig", wc, "worn", oc, "box", BOX)
    H = {}; O = "/tmp/v54/all"; import glob, subprocess, soundfile as sf; [os.remove(x) for x in glob.glob(O + "/*")]; ks = range(len(L)) if "--check" not in ARG else [int(x) for x in ARG[1].split(",")]
    for i in ks:
        l = L[i]; o = P.frame(l[0], V[i], l[1], l[2], l[7])
        if i in cain:
            n, ox = cain[i]; c = C.cut(n)
            if i >= off: _, lb, sc, _ = cv2.connectedComponentsWithStats(np.uint8(c[..., 3] > 40)); c[lb != 1 + sc[1:, 4].argmax()] = 0
            o = C.put(o, c, ox)
        if off <= i < land:                                                                                     # from above Cain's head to Vale's
            k = (i - off) / float(land - off); z = C.S + (WS - C.S) * k; x0, y0 = wc[0] * C.S + CX, 1445 + (wc[1] - C.DESK) * C.S; hx, hy = head(l[0]) if 0 else (0, 0); x1, y1 = X(fx, l[1]) + (oc[0] - 350) * WS, Y(fy) + (oc[1] - 530) * WS
            x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k - 250 * 4 * k * (1 - k) * (.6 if y1 > y0 else 1.); M = cv2.getRotationMatrix2D(wc, -200 * 0 - 26 * np.sin(np.pi * k), z); M[0, 2] += x - wc[0]; M[1, 2] += y - wc[1]; o = hat(o, M, w0)
        elif i >= land:
            if l[0] not in H: H[l[0]] = head(l[0])
            hx, hy = H[l[0]]; k = i - land; b = {0: 10, 1: 4, 2: -9, 3: -6, 4: 3, 5: 1}.get(k, 0); o = hat(o, mat(WS, X(fx, l[1]) + hx * s, Y(fy) + hy * s + b), on)
        cv2.imwrite("%s/%04d.png" % (O, i), o, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    if "--check" in ARG: sys.exit()
    w = np.zeros(len(L) * 2000 + 4000)
    def seg(src, runs):
        for a, n, m in runs: x = src[(n - 1) * 2000:(n - 1 + m) * 2000].copy(); x *= np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 400.); w[a * 2000:a * 2000 + len(x)] += x
    def runs(g):
        r = []
        for i, n in sorted(g.items()):
            if r and i == r[-1][0] + r[-1][2] and n == r[-1][1] + r[-1][2]: r[-1][2] += 1
            else: r.append([i, n, 1])
        return [q for q in r if q[2] > 3]
    seg(sf.read("/tmp/v54/a48.wav")[0], runs({i: l[8] for i, l in enumerate(L) if l[8]})); seg(sf.read("/tmp/v54c/a48.wav")[0], runs({i: n for i, (n, _) in cain.items() if 27 < n < 66 or 122 < n < 170}))
    if os.path.exists("/tmp/v54/nice.wav"): x = sf.read("/tmp/v54/nice.wav")[0]; w[nice * 2000:nice * 2000 + len(x)] += x
    sf.write("/tmp/v54/cut.wav", w[:len(L) * 2000].clip(-.98, .98), 48000); subprocess.run('ffmpeg -v error -y -framerate 24 -i %s/%%04d.png -i /tmp/v54/cut.wav -vf scale=720:-2 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac /tmp/v54/new.mp4' % O, shell=True, check=True)
