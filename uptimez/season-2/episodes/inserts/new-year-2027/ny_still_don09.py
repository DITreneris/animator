"""0:00 from Tomas's own drawing Don_09 (one whole Don: head, collar, body, arms, legs). Only: the microphone off, the legs swung at the hips (he hangs), the bar's gap as wide as his head.   python3 ny_still_don09.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x"]
import ny_film_v12 as F, cv2, numpy as np, cairo, kit
S, V, CH = F.S, F.V, F.CH; DX, DY = -121, -18; X1 = 296
def key(a):
    a = a.astype(np.float32); lg = a[790:850, 700:750].copy(); g = np.clip(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), 0, 255); g[790:850, 700:750] = 0
    q = np.clip((1 - np.clip(g / 200, 0, 1)) * 1.4 - .4, 0, 1); a[..., 1] = np.where(g > 0, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1])
    return np.dstack([a * q[..., None], 255 * q]).clip(0, 255).astype(np.uint8)
def whole(n=9):
    a = cv2.imread(f"don_round_gemini/Don_{n:02d}.png"); P = lambda *z: np.int32([[(560 + x / 2) * 16, (360 + y / 2) * 16] for x, y in z])
    cv2.fillPoly(a, [P((908, 250), (1040, 250), (1040, 560), (900, 640), (906, 500))], (0, 255, 0), cv2.LINE_AA, 4)              # the microphone off
    t = P((862, 494), (888, 494), (907, 514), (900, 600), (868, 660), (800, 647), (828, 566)); cv2.fillPoly(a, [t], tuple(int(v) for v in a[360 + 215, 560 + 160]), cv2.LINE_AA, 4); cv2.polylines(a, [t], True, (26, 30, 42), 6, cv2.LINE_AA, 4)
    k = key(a); H, W = k.shape[:2]; Y, X = np.mgrid[0:H, 0:W]; hem = 1138 + (X - 636) * (1168 - 1138) / (905 - 636) + 3
    low = (Y > hem) & (X > 636) & (X < 906) & (Y > 1130); up = k.copy(); up[low] = 0; legs = k * low[..., None].astype(np.uint8)
    def leg(m, hip, deg, sh):
        l = legs * m[..., None].astype(np.uint8); M = cv2.getRotationMatrix2D(hip, deg, 1); M[:, 2] += sh; return cv2.warpAffine(l, M, (W, H), flags=cv2.INTER_CUBIC)
    over = lambda t, b: (t + b * (1 - t[..., 3:] / 255.)).clip(0, 255).astype(np.uint8)
    cr = 768; L = leg(X <= cr, (716, 1150), -15, (-2, -8)); R = leg(X > cr, (836, 1160), 21, (2, -8))
    f = np.zeros((H, W, 4), np.uint8); q = np.int32([(712, 1128), (842, 1140), (822, 1166), (779, 1183), (765, 1171), (750, 1181), (716, 1160)]); col = k[1230, 700].tolist()
    cv2.fillPoly(f, [q], col, cv2.LINE_AA); cv2.polylines(f, [q[3:6]], False, (26, 30, 42, 255), 4, cv2.LINE_AA)
    return over(up, over(f, over(L, R)))
def paint(c, a, x, y): a = np.ascontiguousarray(a); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.identity_matrix(); c.set_source_surface(s, x, y); c.paint(); c.restore()
def still():
    b = S.room(V.CAM); c = cairo.Context(b); c.scale(2, 2); k = kit.Ctx(c, 0); S.soft(c, 322, 806 + CH, 104, .17); S.chair(k, 492, 782 + CH, V.s, "neutral", -1.50)
    S.text(c, "2027 LOADING", (V.X0 + V.X1) / 2, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12); V.track(c); F.bar(c, X1)
    F.F1.word(c, "99.9%", 156, V.TY + V.TH / 2 + 22, 66, S.INK, 1, (1, .97, .88), 8, track_=.02)
    paint(c, whole(), DX, DY); b.flush(); return S.arr(b)[..., :3].copy()
if __name__ == "__main__": cv2.imwrite(OUT, still())
