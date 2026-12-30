"""The opening shake: Tomas's clip on green (30 Dec, 32 drawings, 24 a second; the men stand, the armchair jumps in their hands). Drawings 8..32 are used: the first and the last meet the walk's first drawing.
Two repairs: her pointing finger (it folds in the upper drawings) is one hard piece, and her mouth speaks: three mouths of the same face."""
import cv2, numpy as np, functools
A, B = 8, 32; MOUTH = (908, 288)
class Shake:
    def __init__(s, frames, clench):
        s.F = {i: cv2.imread(frames[i - 1]) for i in range(1, B + 1)}; s.ref = s.F[8]
        t = cv2.cvtColor(s.ref[205:255, 815:975], cv2.COLOR_BGR2GRAY)                       # her glasses: where the head is in every drawing
        def find(im): r = cv2.matchTemplate(cv2.cvtColor(im[110:360, 740:1050], cv2.COLOR_BGR2GRAY), t, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); return p[0] + 740 - 815, p[1] + 110 - 205, v
        s.find = {i: find(f) for i, f in s.F.items()}; c = cv2.imread(clench); s.src = {"shout": (s.ref, (0, 0)), "o": (s.F[1], s.find[1][:2]), "clench": (c, find(c)[:2])}
        # her pointing hand: whole, from drawing 6 (nothing touches it there); the man's ear behind it from drawing 3
        G = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); th = G(s.ref)[318:374, 694:754]; s.fist = {}
        for i, f in s.F.items(): r = cv2.matchTemplate(G(f)[236:432, 660:800], th, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); s.fist[i] = (p[0] + 660 - 694, p[1] + 236 - 318, v)
        f = s.F[6]; dx, dy, _ = s.fist[6]; m = np.zeros(f.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(676, 206), (700, 200), (756, 240), (768, 272), (765, 292), (729, 325), (700, 316), (682, 292), (684, 262), (690, 250)])], 255)
        d = f[..., 1].astype(int) - np.maximum(f[..., 0], f[..., 2]); al = np.clip((118 - cv2.GaussianBlur(d.astype(np.float32), (0, 0), 1.)) / 70, 0, 1) * (cv2.GaussianBlur(m, (0, 0), .8) / 255.); s.hand = (f, al.astype(np.float32), dx, dy)
        s.man = cv2.warpAffine(s.F[3], np.float32([[1, 0, 3], [0, 1, -7]]), (f.shape[1], f.shape[0])); s.man[:, 676:] = (0, 255, 0)
    @functools.lru_cache(None)
    def get(s, i, mouth):
        f = s.F[i].copy(); fx, fy, _ = s.find[i]
        src, (sx, sy) = s.src[mouth]; m = np.zeros(f.shape[:2], np.uint8); cv2.ellipse(m, (MOUTH[0] + fx, MOUTH[1] + fy), (56, 34), -4, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 2)[..., None] / 255.; p = cv2.warpAffine(src, np.float32([[1, 0, fx - sx], [0, 1, fy - sy]]), (f.shape[1], f.shape[0]))
        f = (f * (1 - m) + p * m).astype(np.uint8); hx, hy, _ = s.fist[i]; y1 = 340 + hy; f[190:300, 640:738 + hx] = s.man[190:300, 640:738 + hx]; f[190:300 + hy, 730:756 + hx] = (0, 255, 0); f[300:y1, 674:738 + hx] = (0, 255, 0)
        h, al, dx, dy = s.hand; M = np.float32([[1, 0, hx - dx], [0, 1, hy - dy]]); al = cv2.warpAffine(al, M, (f.shape[1], f.shape[0]))[..., None]; return (f * (1 - al) + cv2.warpAffine(h, M, (f.shape[1], f.shape[0])) * al).astype(np.uint8)
    def frames(s, u): return min(B, A + int(u * 24 + 1e-6))
LAST = (B - A + 1) / 24
