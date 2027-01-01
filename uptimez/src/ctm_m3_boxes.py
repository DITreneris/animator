"""CtM polish 1 (1 Jan 2027): the mouth gate's voice boxes re-found on the film's own pixels, where the drawn open mouth's dark
red (ctm_lips) comes and goes during each line, starting from the v49 boxes. Usage:
python3 ctm_m3_boxes.py <film.mp4> <old boxes.txt> <new boxes.txt>. Fixes after looking (FIX below): 13.21 s Father
(the red was found on a neighbour), 30.61 s Sofía (her mouth is off the left edge: not measurable, dropped)."""
import sys, cv2, numpy as np
mp4, vtxt = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(mp4); fr = []
while True:
    ok, im = cap.read()
    if not ok: break
    fr.append(im)
out = []
for i, b in enumerate(open(vtxt).read().split()):
    t0, t1, x, y, w, h = b.split(","); t0, t1 = float(t0), float(t1); x, y, w, h = map(int, (x, y, w, h))
    X0, Y0, X1, Y1 = max(0, x - 90), max(0, y - 90), min(540, x + w + 90), min(960, y + h + 90)
    fs = range(int(t0 * 30), int(t1 * 30)); acc = np.zeros((Y1 - Y0, X1 - X0)); ms = []
    for f in fs:
        s = fr[f][Y0:Y1, X0:X1].astype(int); B, G, R = s[..., 0], s[..., 1], s[..., 2]
        m = (R > 60) & (R - G > 45) & (R - B > 40) & (G < 70)
        ms.append(m); acc += m
    q = acc / len(fs)
    cand = (q > 0.08) & (q < 0.92)
    cand = cv2.morphologyEx(cand.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(cand)
    if n < 2:
        out.append(b); print("%2d %5.2f kept: no mouth found" % (i, t0)); continue
    # the component with the most come-and-go (sum of q*(1-q)) nearest the old box
    score = [((q * (1 - q))[lab == k].sum() / (1 + np.hypot(cen[k][0] + X0 - x - w / 2, cen[k][1] + Y0 - y - h / 2) / 60), k) for k in range(1, n)]
    k = max(score)[1]
    bx, by, bw, bh = st[k, :4]
    nx, ny = (X0 + bx - 4) // 2 * 2, (Y0 + by - 4) // 2 * 2; W_ = (bw + 8 + 1) // 2 * 2; H_ = (bh + 8 + 1) // 2 * 2
    nb = "%.2f,%.2f,%d,%d,%d,%d" % (t0, t1, nx, ny, W_, H_); out.append(nb)
    print("%2d %5.2f old %d,%d %dx%d  new %d,%d %dx%d" % (i, t0, x, y, w, h, nx, ny, W_, H_))
FIX = {"13.21": "13.21,14.92,158,558,36,36", "30.61": None}
out = [FIX.get(o.split(",")[0], o) for o in out]
out = [o for o in out if o]
open(sys.argv[3], "w").write(" ".join(out))
