"""Gate (Tomas 28 Dec 16:04: her spoon hand was cut by the frame for eight seconds): every drawing, how far Sofía's own pixels stay from the picture's edges.
  python3 spoon_edges.py <film module> <work dir>      margins in px of 1080; under 24 at the left, right or top = FAIL"""
import sys, importlib, itertools; name, W = sys.argv[1:3]; sys.argv = ["x", W, W + "/_.mp4"]; F = importlib.import_module(name); import numpy as np; O, M, SA = F.O, F.M, F.SA; B = {}
def box(p):
    if p not in B: yy, xx = np.nonzero(O.cut(p)[..., 3] > 60); B[p] = (*O.at(xx.min(), yy.min()), *O.at(xx.max(), yy.max()))
    return B[p]
bad = 0; rows = []
for d, q in enumerate(F.PLAN):
    if q[0] not in ("her", "rev"): continue
    p, cam = (q[2] if q[0] == "rev" else q[3]), q[1]; p = p if q[0] == "rev" or isinstance(p, int) else SA.act(*p[3]) if p[1] == "AIR" else 25 if p[1] == "JOLT" else SA.act(*p); x0, y0, x1, y1 = box(p); a, b = M.S.to540((x0, y0), cam), M.S.to540((x1, y1), cam); rows.append((d, cam, round(2 * a[0]), round(1080 - 2 * b[0]), round(2 * a[1]), round(1920 - 2 * b[1])))
for cam, g in itertools.groupby(rows, key=lambda r: r[1]): g = list(g); m = [min(r[i] for r in g) for i in (2, 3, 4, 5)]; ok = min(m[:3]) >= 24; bad += not ok; print("%5.2f-%5.2f s" % (g[0][0] / F.TF, (g[-1][0] + 1) / F.TF), "OK  " if ok else "FAIL", "left %d right %d top %d bottom %d" % tuple(m), cam)
D = F.DC_          # Father once he stands beside her: nothing of him is cut either
for n in range(62, 129, 6): xx = np.nonzero((D.cut(n)[..., 3] > 60).sum(0) > 6)[0]; r = M.S.to540((F.X0 + (xx.max() * 1.5 - 720) / 5.9, 0), F.CAM)[0]; bad += 1080 - 2 * r < 24; print("father", n, "right %d" % (1080 - 2 * r), end="; ")
print()
arms = [(q[2][2:5] + q[2][-1:] if q[2][0] == "turn" else (q[2][1], q[2][3], q[2][8])) if q[0] == "rev" else None if q[0] != "her" else (lambda p: (p, None, None) if isinstance(p, int) else (25, "heart", "down") if p[1] == "JOLT" else (lambda z: (z[0], z[2], z[7]))(p[3] if p[1] == "AIR" else p))(q[3]) for q in F.PLAN]          # and nobody stands in one pose (Tomas 16:07)
for k, g in itertools.groupby(enumerate(arms), key=lambda t: t[1]):
    g = list(g); t = len(g) / F.TF
    if k and t > 1.2: print("same arms %.1f s from %.2f" % (t, g[0][0] / F.TF), k)
print("FAIL" if bad else "PASS"); sys.exit(bool(bad))
