"""Ruby's studio without Ruby: every pixel from the library poses where she does not stand on it.  -> wom_zoe/ruby_studio_plate.png"""
import os, glob, cv2, numpy as np, wom_zoe_board_v1 as Z
R = Z.host("R01"); G = lambda i: cv2.resize(i, (270, 480), interpolation=cv2.INTER_AREA).astype(int); I = []; M = []
for p in sorted(glob.glob(os.path.join(Z.S2, "characters/ruby_library/ruby_R*.png"))):
    n = os.path.basename(p)[5:-4]; h = Z.host(n)
    if h.shape != R.shape: continue
    d = np.abs(h[:300, 900:].astype(int) - R[:300, 900:]).mean()
    if d > 6: print("other studio", n, round(d, 1)); continue
    m = cv2.dilate(np.uint8(Z.ruby(n)[..., 3] > 0), np.ones((17, 17), np.uint8)); I.append(h); M.append(m > 0)
I = np.stack(I); M = np.stack(M); n = (~M).sum(0); print(len(I), "poses; never seen: %.1f %%" % (100 * (n == 0).mean())); o = np.zeros_like(R)
for y in range(0, 1920, 120): a = np.ma.array(I[:, y:y + 120], mask=np.repeat(M[:, y:y + 120, :, None], 3, 3)); o[y:y + 120] = np.ma.median(a, 0).filled(0).astype(np.uint8)
K = n == 0; K[:, 300:760] = True      # what the head hides in every pose: the row's own colour from the nearest seen side
for y in range(1920):
    k = np.flatnonzero(K[y]); a, b = k.min(), k.max() + 1; l = o[y, max(0, a - 60):max(a - 2, 1)]; r = o[y, b + 2:b + 62]; m = (a + b) // 2
    if y > 606: o[y, a:b] = np.median(r, 0); continue
    o[y, a:m] = l[np.argsort(l.sum(1))[len(l) // 8]]; o[y, m:b] = r[np.argsort(r.sum(1))[len(r) // 8]]
cv2.imwrite(os.path.join(Z.F.H, "wom_zoe/ruby_studio_plate.png"), o); cv2.imwrite("/tmp/a.png", cv2.resize(o, (540, 960)))
