"""The Official Photo: cover A "NOT THE HAIR!": the artist's brush lifts the politician's wig, the bald head is under it, the money is on the desk. The film's own drawings (clips 54b and 54c) on a plain wall, no film frame.
    CLIP=/tmp/g python3 cover_photo_v1.py -> covers/cover_photo_A_v1.png + checks"""
import os, sys, cv2, numpy as np
A2 = sys.argv[1:]; sys.argv = sys.argv[:1]
import wom_04_open as O, wom_04_scene as S, wom_04_hop as HP, wom_04_cain_clip as C          # first: its rigs set themselves up before the hands
BAG = O.bag()                                   # before the other cover tools: their hands block its rig
import cover_otto_v1 as K
W, HH, OUT = 1080, 1920, K.OUT
def lay(o, g, M):
    """g premultiplied."""
    w = cv2.warpAffine(g, np.float32(M[:2]), (W, HH), flags=cv2.INTER_CUBIC if M[0, 0] > .8 else cv2.INTER_AREA).clip(0, 255); return np.uint8((o * (1 - w[..., 3:] / 255.) + w[..., :3]).clip(0, 255))
T3 = lambda x, y: np.float64([[1, 0, x], [0, 1, y], [0, 0, 1]])
def cover(z=1.10, cx=480, dy=62, up=62, rot=12, cn=49, vn=31, vx=-108, vy=-50, wall=(120, 40, 84), title=("NOT", "THE HAIR!"), dx=0):
    P, E, V = O.P, O.E, O.V; Z = np.float64([[z, 0, 540 - z * cx], [0, z, 1500 - z * 1445 + dy], [0, 0, 1]]); o = K.C.wall(wall, dark=.16)
    s = P.F.S * P.K; M = np.float64([[s, 0, 155 * P.K + P.TX + vx], [0, s, P.F.OY * P.K + P.TY + vy], [0, 0, 1]]); v = O.T.vale(vn, None)
    c = HP.hop(cn, up, rot, dx); c[..., :3] *= c[..., 3:] / 255.; Mc = np.float64([[C.S, 0, -392], [0, C.S, 1445 - C.DESK * C.S], [0, 0, 1]])
    o = lay(o, v, Z @ M); ix = np.arange(-200, W + 200); [np.putmask(ix, ix < 110, ix + 271) for _ in range(3)]; [np.putmask(ix, ix > 970, ix - 271) for _ in range(3)]; d = np.zeros((HH, W + 400, 4), np.float32); d[E:, :, :3] = O.T.room[E:][:, ix]; d[E:, :, 3] = 255; D = Z @ T3(-200, 0)
    a = lay(o, d, D); a = O.V.put(a, BAG, .47 * z, z * 650 + Z[0, 2], z * (E + 34) + Z[1, 2], piv=(BAG.shape[1] / 2, BAG.shape[0] - 8)); a = lay(a, c, Z @ Mc)
    q = np.int32(np.float32([(76, 190), (150, 232), (158, 262), (167, 332), (150, 322), (108, 284)]) / 3 * 16) + np.int32((341 * 16, 770 * 16)); m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4); m = m[..., None] / 255.; a = np.uint8(a * (1 - m) + K.C.wall(wall, dark=.16) * m)          # a splinter of outline left at his temple
    return K.T(K.T(a, title[0], size=176, y=392), title[1], size=176, y=548)
if __name__ == "__main__":
    im = np.ascontiguousarray(cover()[..., :3]); cv2.imwrite(os.path.join(OUT, "cover_photo_A_v1.png"), im); K.C.HC.checks("photo_A_v1", im)
