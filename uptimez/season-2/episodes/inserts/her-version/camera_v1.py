"""Does the camera stand? (Tomas, 29 Dec, 09:30: a static frame.) python3 camera_v1.py FILM.mp4 cuts.json
Per shot, each drawing against the first: the picture in small squares, and where each square went. A camera carries most of them (the median), or spreads them from a middle (the growth);
a figure carries only its own. FAIL when the median is 2 px or more (of 1080) while under 15 % of the squares have stayed where they were (a figure leaves the set still, a camera leaves nothing), or from 2 % growth. It says nothing of a drawing with under 25 squares found again: those are counted as "blind"."""
import sys, json, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []; S, R = 44, 20
while 1:
    ok, f = c.read()
    if not ok: break
    F.append(cv2.cvtColor(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA), 6)); c.grab()
TV = ('hit', 'attacked', 'calm', 'saved', 'forgive')                                 # these carry the show's caption, laid over the picture: it stands whatever the camera does
bad = 0; q = lambda l, m, h: (l - h) / (2 * (l - 2 * m + h)) if abs(l - 2 * m + h) > 1e-6 else 0.
for n, a, b in json.load(open(sys.argv[2])):
    i, j = round(a * 15), round(b * 15); P = [(x, y) for y in range(130, 960 - S - R, 30) for x in range(R, 540 - S - R, 30) if F[i][y:y + S, x:x + S].std() > 6 and not (n in TV and 500 < y + S and y < 725)]; worst = (0., 0); grow = (0., 0); blind = 0
    for k in range(i + 1, j):
        d = []
        for x, y in P:
            r = cv2.matchTemplate(F[k][y - R:y + S + R, x - R:x + S + R], F[i][y:y + S, x:x + S], cv2.TM_CCOEFF_NORMED); _, v, _, (u, w) = cv2.minMaxLoc(r)
            if v > .95 and 0 < u < 2 * R and 0 < w < 2 * R: d.append((x, y, 2 * (u - R + q(r[w, u - 1], v, r[w, u + 1])), 2 * (w - R + q(r[w - 1, u], v, r[w + 1, u]))))
        if len(d) < 25: blind += 1; continue
        d = np.array(d); m = np.median(d[:, 2:], 0); still = float(np.mean(np.hypot(d[:, 2], d[:, 3]) < 1.2)); worst = max(worst, (float(np.hypot(*m)) if still < .15 else 0., k - i)); ok = np.hypot(*(d[:, 2:] - m).T) < 12
        if ok.sum() > 25 and np.ptp(d[ok, 1]) > 300:
            A, _ = cv2.estimateAffinePartial2D(np.float32(d[ok, :2] * 2), np.float32(d[ok, :2] * 2 + d[ok, 2:]), ransacReprojThreshold=1.5); grow = max(grow, (abs(float(np.hypot(A[0, 0], A[1, 0])) - 1) * 100, k - i)) if A is not None else grow
    f = worst[0] >= 2 or grow[0] >= 2; bad += f; print("%-9s %5.2f-%5.2f  moves %5.1f px (drawing %2d)  grows %4.1f %% (%2d)  blind %d of %d  %s" % (n, a, b, *worst, *grow, blind, j - i, "FAIL" if f else "ok"))
print("CAMERA GATE:", "FAIL, %d shots" % bad if bad else "PASS")
