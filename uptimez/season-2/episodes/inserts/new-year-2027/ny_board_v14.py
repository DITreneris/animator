"""Three stills, one idea (Tomas 28 Dec 10:03): the head is round at 0:00, every hit flattens it, the bar moves on and the number grows with it. Only his own whole drawings: Don_09 (round), don_hit 01, 04, 08.   python3 ny_board_v14.py <outdir>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x", "/dev/null"]
import ny_still_don09 as D, cv2, numpy as np, cairo, kit
S, V, F, CH = D.S, D.V, D.F, D.CH; G, SC, GX, GY = .92, .88, -6, 40; INK = (26, 30, 42)
over = lambda t, b: (t + b * (1 - t[..., 3:] / 255.)).clip(0, 255).astype(np.uint8)
def nomic(n):
    a = cv2.imread(f"don_hit_gemini/Don_{n:02d}.png"); H, W = a.shape[:2]; Y, X = np.mgrid[0:H, 0:W]
    if n == 1:
        cv2.fillPoly(a, [np.int32([(914, 566), (900, 470), (960, 470), (960, 612), (874, 646)])], (0, 255, 0)); cv2.polylines(a, [np.int32([(875, 551), (908, 570), (869, 640), (838, 624)])], True, INK, 7, cv2.LINE_AA)
    else:
        (x0, x1, y0, y1), eyes = {4: ((794, 861, 398, 596), ((769, 488, 51), (774, 579, 51))), 8: ((776, 830, 398, 566), ((756, 482, 55), (762, 582, 56)))}[n]
        m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
        for ex, ey, r in eyes: m &= (X - ex) ** 2 + (Y - ey) ** 2 > r * r
        a[m] = (0, 255, 0)
    return a
def swing(k, dl, dr, ex=900):
    """his legs swung at the hips, the same drawing"""
    H, W = k.shape[:2]; Y, X = np.mgrid[0:H, 0:W]; low = (Y > 1157) & (X > 625) & (X < 900) & ~((X > ex) & (Y < 1182)); up = k.copy(); up[low] = 0; legs = k * low[..., None].astype(np.uint8)
    def leg(m, hip, deg): M = cv2.getRotationMatrix2D(hip, deg, 1); M[:, 2] += (0, -10); return cv2.warpAffine(legs * m[..., None].astype(np.uint8), M, (W, H), flags=cv2.INTER_CUBIC)
    f = np.zeros_like(k); q = np.int32([(660, 1140), (872, 1140), (858, 1182), (800, 1190), (776, 1176), (762, 1163), (747, 1176), (680, 1160)]); cv2.fillPoly(f, [q], k[1300, 670].tolist(), cv2.LINE_AA); cv2.polylines(f, [q[4:7]], False, INK + (255,), 4, cv2.LINE_AA)
    return over(up, over(f, over(leg(X <= 762, (700, 1150), -dl), leg(X > 762, (826, 1150), dr))))
def scene(k, ax, ay, bx, by, x1, pc, size):
    b = S.room(V.CAM); c = cairo.Context(b); c.scale(2, 2); q = kit.Ctx(c, 0); S.soft(c, 370, 806 + CH, 104, .17); S.chair(q, 492, 782 + CH, V.s, "neutral", -1.50); c.save(); c.translate(GX / 2, GY / 2); c.scale(G, G)
    S.text(c, "2027 LOADING", (V.X0 + V.X1) / 2, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12); V.track(c); F.bar(c, x1); xm = (V.X0 + 6 + x1) / 2
    F.F1.word(c, pc, xm, V.TY + V.TH / 2 + size * .33, size, S.INK, 1, (1, .97, .88), 9, track_=.02); c.restore()
    s = SC * G; M = np.float32([[s, 0, GX + G * bx - s * ax], [0, s, GY + G * by - s * ay]]); D.paint(c, cv2.warpAffine(k, M, (1080, 1920), flags=cv2.INTER_AREA), 0, 0); b.flush(); return S.arr(b)[..., :3].copy()
def round_(): x = 892 - SC * (1014 - 713); return scene(D.whole(9), 1014, 430, 892, 412, x / 2 + 2, "67%", 78)
def hit(n, right, top, pc, size, dl, dr): w = SC * (right - 661); x = 892 - w; print(n, round((x - 68) / 824, 3)); return scene(swing(D.key(nomic(n)), dl, dr, 866 if n == 1 else 900), 661, 750, x, 722, x / 2 + 1, pc, size)
if __name__ == "__main__":
    T = [round_(), hit(1, 869, 411, "77%", 86, 14, 20), hit(4, 785, 363, "86%", 90, 24, 10), hit(8, 754, 350, "99.9%", 92, 30, 34)]
    for i, t in enumerate(T): cv2.imwrite(f"{OUT}/new_year_v14_{i}.png", t)
    cv2.imwrite(f"{OUT}/new_year_v14_seka.png", cv2.resize(np.hstack([np.pad(t, ((0, 0), (0, 24), (0, 0)), constant_values=255) for t in T]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
