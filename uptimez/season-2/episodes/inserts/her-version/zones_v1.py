"""Is the acting where a phone shows it? python3 zones_v1.py FILM.mp4 cuts.json
Per shot, off what moves in the picture (the camera's move taken out): TOP = where the acting starts (rows of 1920), HIDDEN = how much of it the app's own things cover
(top 240, bottom from 1440, the buttons x > 940 from 760). FAIL: TOP under 620 (a third of the picture stands empty), or HIDDEN over 25 %."""
import sys, json, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while 1:
    ok, f = c.read()
    if not ok: break
    F.append(cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA).astype(np.int16)); c.grab()
def moved(p, q):
    """what acts between two drawings: the camera's own move is taken out first"""
    a, b = [cv2.cvtColor(z.astype(np.uint8), 6) for z in (p, q)]; P = cv2.goodFeaturesToTrack(a, 250, .01, 6); A = None
    if P is not None and len(P) > 20: Q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, P, None); ok = ok[:, 0] > 0; A = cv2.estimateAffinePartial2D(P[ok], Q[ok], ransacReprojThreshold=.7)[0] if ok.sum() > 20 else None
    w = p.astype(np.uint8) if A is None else cv2.warpAffine(p.astype(np.uint8), A, (270, 480), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return cv2.morphologyEx(np.uint8(np.abs(q - w.astype(np.int16)).max(2) > 30), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
D = np.zeros((480, 270), bool); D[:60] = D[360:] = True; D[190:360, 235:] = True; bad = 0
for n, a, b in json.load(open(sys.argv[2])):
    i, j = round(a * 15), round(b * 15); m = np.zeros((480, 270), np.float32)
    for k in range(i + 1, j): m += moved(F[k - 1], F[k])
    s = m.sum(); r = np.cumsum(m.sum(1)) / s; top = 4 * int(np.argmax(r > .04)); hid = m[D].sum() / s; f = top > 620 or hid > .25; bad += f
    print("%-9s %5.2f-%5.2f  acting starts at %4d  hidden %3.0f %%  %s" % (n, a, b, top, 100 * hid, "FAIL" if f else "ok"))
print("ZONE GATE:", "FAIL, %d shots" % bad if bad else "PASS")
