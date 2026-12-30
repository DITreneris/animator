"""Zoe "Anonymous": cover A after Tomas's review (29 Dec 07:44): Zoe 15 % bigger, the pixels dark enough for 120 px, the gap under the title closed; her wave stays whole.
  D "ANONYMOUS." (no "100%": Tomas 07:44)
    env as wom_zoe_film_v1; python3 cover_zoe_v2.py -> covers/cover_zoe_D_v2.png + checks, /tmp/Zoe_virselis_A2.png"""
import os, cv2, numpy as np
import cover_zoe_v1 as V
O, C, T, W, HH, OUT = V.O, V.C, V.T, V.W, V.HH, V.OUT; _e = V.edge; got = []
V.edge = lambda i, f: got.append((i, f)) or _e(i, f); V.a(); V.edge = _e; Z = _e(*got[-1])


def zoe():
    z = Z.copy(); g = np.ascontiguousarray(z[..., :3]); x, y, w, h, s = 384, 346, 304, 129, 43
    q = [(j, k, g[j:min(j + s, y + h), k:min(k + s, x + w)].reshape(-1, 3).mean(0)) for j in range(y, y + h, s) for k in range(x, x + w, s)]; L = [c.mean() for *_, c in q]; lo, hi = min(L), max(L)
    for j, k, c in q: v = (c.mean() - lo) / (hi - lo); g[j:min(j + s, y + h), k:min(k + s, x + w)] = np.uint8(np.clip(np.float32((40, 34, 38)) * (1 - v) + (c * .35 + 45) * v, 0, 255))
    z[..., :3] = g; return z


def cover(): return T(O.over(C.wall(V.VIOLET, dark=.16), zoe(), O.at(1.633, -222, 236)), "ANONYMOUS.", size=152, y=410)


if __name__ == "__main__":
    S = lambda i, w, h: cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA); old = cv2.imread(os.path.join(OUT, "cover_zoe_A_v1.png")); im = np.ascontiguousarray(cover()[..., :3]); cv2.imwrite(os.path.join(OUT, "cover_zoe_D_v2.png"), im); C.HC.checks("zoe_D_v2", im)
    o = np.full((1000, 1420, 3), 255, np.uint8)
    for k, (n, p) in enumerate((("Buvo", old), ("Dabar", im))): o[20:980, 20 + k * 560:560 + k * 560] = S(p, 540, 960); o[70 + k * 330:283 + k * 330, 1200:1320] = S(p, 120, 213); cv2.putText(o, n, (1200, 55 + k * 330), 0, 1., (0, 0, 0), 2)
    cv2.imwrite("/tmp/Zoe_virselis_A2.png", o); cv2.imwrite("/tmp/Zoe Anonymous virselis.png", im)
