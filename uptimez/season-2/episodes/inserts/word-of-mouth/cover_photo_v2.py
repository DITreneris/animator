"""The Official Photo: cover A2 (after an outside audit, 30 Dec): the wig is off. The artist holds it on his brush, the bald politician looks up at it. Drawings of clips 54b (Vale 54) and 54c (Mike 192, his own flying wig 184).
    CLIP=/tmp/g python3 cover_photo_v2.py -> covers/cover_photo_A_v2.png + checks"""
import os, cv2, numpy as np
import cover_photo_v1 as A
O, C, K, lay, T3 = A.O, A.C, A.K, A.lay, A.T3; W, HH, WALL = A.W, A.HH, (120, 40, 84)
pm = lambda c: np.dstack([c[..., :3] * c[..., 3:] / 255., c[..., 3:]]).astype(np.float32)
def at(s, sx, sy, x, y): return np.float64([[s, 0, x - s * sx], [0, s, y - s * sy], [0, 0, 1]])
def desk(o, y, z):
    ix = np.arange(-200, W + 200); [np.putmask(ix, ix < 110, ix + 271) for _ in range(3)]; [np.putmask(ix, ix > 970, ix - 271) for _ in range(3)]; E = O.E; d = np.zeros((HH, W + 400, 4), np.float32); d[E:, :, :3] = O.T.room[E:][:, ix]; d[E:, :, 3] = 255; return lay(o, d, at(z, 740, E, 540, y))
def cover(cx=232, cs=1.47, dy=1650, tip=(392, 824), vs=1.18, wig=(262, 754), ws=1.42, wr=6, bag=(768, .74), n=192, title=(172, 386, 538)):
    o = K.C.wall(WALL, dark=.16); w = C.cut(184).copy(); w[430:] = 0; w = pm(w); M = np.vstack([cv2.getRotationMatrix2D((388, 190), wr, ws), [0, 0, 1]]); M[:2, 2] += (wig[0] - 388, wig[1] - 190)
    o = lay(o, w, M); o = lay(o, O.T.vale(54, None), at(vs, 182, 541, *tip)); o = desk(o, dy, 1.2); b = A.BAG; o = O.V.put(o, b, bag[1], bag[0], dy + 44, piv=(b.shape[1] / 2, b.shape[0] - 8)); c = C.cut(n).copy(); c[:430] = 0; o = lay(o, pm(c), at(cs, 356, C.DESK, cx, dy))
    return K.T(K.T(o, "NOT", size=title[0], y=title[1]), "THE HAIR!", size=title[0], y=title[2])
if __name__ == "__main__":
    im = np.ascontiguousarray(cover()[..., :3]); cv2.imwrite(os.path.join(K.OUT, "cover_photo_A_v2.png"), im); K.C.HC.checks("photo_A_v2", im)
