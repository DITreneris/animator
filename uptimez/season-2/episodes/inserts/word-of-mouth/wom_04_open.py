"""The Official Photo, the opening, in the same frame as the painting scene (29 Dec 20:46): the TV and the camera stay, the picture on air zooms in by itself."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np
import wom_04_scene as S, wom_04_board_v2 as V2
W, C, P, T, V, K = S.W, S.C, S.P, S.T, V2.V, V2.K; E = T.E; BAG = None
def bag(state="open"): return K.bag(state).copy()
def photo():
    """the picture on air, with the library's bag in place of the generated one."""
    i = V2.ST[0].copy(); x0, y0, x1, y1 = 855, 1840, 1155, 2130; m = np.zeros(i.shape[:2], np.uint8); g = i[y0:y1, x0:x1].astype(int); gr = np.uint8((g[..., 1] > g[..., 0] + 4) & (g[..., 1] > g[..., 2] + 14)); dk = np.uint8(g.max(2) < 62); z = cv2.morphologyEx(np.maximum(gr, dk), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); z[:, :14] = 0; n, l, s, _ = cv2.connectedComponentsWithStats(z); m[y0:y1, x0:x1] = cv2.dilate(np.uint8(l == 1 + s[1:, 4].argmax()), np.ones((15, 15), np.uint8)); m[1780:2130, 905:1150] |= cv2.dilate(m, np.ones((9, 9), np.uint8))[1780:2130, 905:1150]
    f = cv2.inpaint(cv2.resize(i, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.dilate(cv2.resize(m, None, fx=.5, fy=.5, interpolation=cv2.INTER_NEAREST), np.ones((5, 5), np.uint8)), 7, cv2.INPAINT_TELEA); f = cv2.resize(f, (i.shape[1], i.shape[0]), interpolation=cv2.INTER_CUBIC); q = cv2.GaussianBlur(np.float32(cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0), (0, 0), 1.5)[..., None]; i = np.uint8(i * (1 - q) + f * q)
    b = bag(); h, w = b.shape[:2]; k = 300 / w; return V.put(i, b, k, 1035, 2112, piv=(w / 2, h - 6))
def on_air(view, pic):
    """view = (scale, x0, y0): the photo's point x0,y0 is at the glass's top left."""
    o = T.wall.copy(); x0, y0, x1, y1 = P.TV
    for g, c in ((34, V.INK), (22, (44, 36, 40))): cv2.rectangle(o, (x0 - g, y0 - g), (x1 + g, y1 + g), c, -1)
    k, a, b = view; o[y0:y1, x0:x1] = cv2.warpAffine(pic, np.float32([[k, 0, -a * k], [0, k, -b * k]]), (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); o[E:] = T.room[E:]; return o
WIDE = (.62, 0, 560); CLOSE = (P.Zp, (P.TV[0] - P.Xp) / P.Zp, (P.TV[1] - P.Yp) / P.Zp)
def vale(o, n, ox, col=None, lean=0.):
    """lean: degrees he bends in from the right, turning about his hips behind the desk."""
    s = P.F.S * P.K; M = np.float64([[s, 0, ox * P.K + P.TX], [0, s, P.F.OY * P.K + P.TY], [0, 0, 1]]); Rm = np.vstack([cv2.getRotationMatrix2D((880 + (ox - W.RIGHT) * P.K, E + 160), lean, 1.), [0, 0, 1]]); g = cv2.warpAffine(T.vale(n, col), (Rm @ M)[:2], (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); d = o[E:].copy(); q = g[..., 3:] / 255.; o = np.uint8((o * (1 - q) + g[..., :3]).clip(0, 255)); o[E:] = d; return o
def desk_bag(o, x=610, k=.47):
    b = bag(); h, w = b.shape[:2]; return V.put(o, b, k, x, E + 34, piv=(w / 2, h - 8))
