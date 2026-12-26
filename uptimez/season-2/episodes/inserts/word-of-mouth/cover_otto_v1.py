"""Word of Mouth #1 "Dr. Otto": three covers (Tomas, 26 Dec 07:11), each its own emotion / conflict / object. Drawn from the film's own figures on plain walls, no film frame.
  A "OPEN WIDE."             dread: he is far too happy; the drill, and you are the mouth
  B "HE CHANGED MY LIFE!"    pain against the smile behind him; the cheek
  C "IS THIS MINE?"          clueless; the tooth in the bagel
    RW=/tmp/rw E02_CUT=... python3 cover_otto_v1.py -> covers/cover_otto_{A,B,C}_v1.png + the checks, /tmp/Dr_Otto_virseliai.png"""
import os, sys
import cv2, numpy as np
import cover_guest_v1 as C, wom_01_board_v5 as E
W, HH, OUT = C.W, C.HH, C.OUT; T = C.HC.title; SHELF = os.path.join(E.S2, "runway", "reusable", "otto-mouth"); OTTO = E.cell("39a_otto_2b_drill_teal", 2)
def smooth(c, k=3):
    """the cell at three times its size with a clean edge: the cut's steps show on a cover."""
    c = np.pad(c, ((8, 8), (8, 8), (0, 0))); a = cv2.resize(c[..., 3].astype(np.float32) / 255, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); a = np.clip((cv2.GaussianBlur(a, (0, 0), 5.5) - .5) * 3.2 + .5, 0, 1); in_ = cv2.erode((c[..., 3] > 200).astype(np.uint8), np.ones((3, 3), np.uint8)); f = cv2.inpaint(c[..., :3].copy(), ((in_ == 0) & (cv2.dilate(in_, np.ones((13, 13), np.uint8)) > 0)).astype(np.uint8), 4, cv2.INPAINT_NS); f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); d = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); e = np.clip((11 - d) / 3, 0, 1)[..., None]; f = f * (1 - e) + np.float32((22, 26, 36)) * e; return np.dstack([f, a * 255]).clip(0, 255).astype(np.uint8)
OTTO = smooth(OTTO)


def over(im, c, M):
    c = c.astype(np.float32); a = c[..., 3:] / 255; f = cv2.warpAffine(c[..., :3] * a, M, (W, HH), flags=cv2.INTER_CUBIC); q = np.clip(cv2.warpAffine(a[..., 0], M, (W, HH), flags=cv2.INTER_CUBIC), 0, 1)[..., None]; return np.clip(im * (1 - q) + np.clip(f, 0, 255), 0, 255).astype(np.uint8)
def at(z, x, y): return np.float32([[z, 0, x], [0, z, y]])


def cut(name, wall, seeds, keep_sat=False):
    """a figure off its background: the background is flooded up to the ink; thin lines that stay hanging are opened away."""
    i = cv2.resize(cv2.imread(os.path.join(E.BACK, name)), (W, HH), interpolation=cv2.INTER_AREA); ok = wall(i).astype(np.uint8); ok[0] = ok[0]; n, l = cv2.connectedComponents(ok, connectivity=4); bg = np.isin(l, [l[y, x] for x, y in seeds if l[y, x]]); f = (~bg).astype(np.uint8); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)); o = cv2.morphologyEx(f, cv2.MORPH_OPEN, k); n, l, st, _ = cv2.connectedComponentsWithStats(o); o = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); m = cv2.dilate(o, np.ones((5, 5), np.uint8)) & f
    if keep_sat: h = i.max(2).astype(int) - i.min(2); s = ((h > 110) & (f > 0)).astype(np.uint8); s[:, 210:] = 0; s[:560] = 0; s[1010:] = 0; m |= cv2.dilate(s, np.ones((9, 9), np.uint8)) & f
    n, l, st, _ = cv2.connectedComponentsWithStats(1 - m)
    for j in range(1, n):
        if st[j][4] < 900: m[l == j] = 1
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.1); return np.dstack([i, a * 255]).astype(np.uint8)


def a():
    im = C.wall((206, 214, 176), dark=.10); z = 2.12; im = over(im, OTTO, at(z / 3, 452 - z * (OTTO.shape[1] / 6 - 26), 640)); m = cv2.imread(os.path.join(SHELF, "mouth_client.png"), -1); im = over(im, m, at(1., 0, 0)); return T(T(im, "OPEN", size=215, y=440), "WIDE.", size=215, y=636)


def b():
    im = C.wall((104, 122, 232), dark=.10); o = OTTO; z = 1.22; M = cv2.getRotationMatrix2D((o.shape[1] / 2, 600), -7, z / 3); M[:, 2] += (912 - o.shape[1] / 2, 960 - 600); im = over(im, o, M)
    g = cut("39c_1_scream.jpg", lambda i: (i.min(2) > 95) & (i.min(2) < 226) & (i.max(2).astype(int) - i.min(2) < 52), [(20, 300), (1060, 300), (20, 800), (1060, 800), (1040, 1250), (30, 1380), (1040, 1700), (1040, 500), (1040, 560), (1040, 610), (1040, 690), (1040, 730), (20, 500), (20, 560), (20, 690)], True); im = over(im, g, at(1.0, -206, 400)); return T(T(im, "HE CHANGED", size=172, y=392), "MY LIFE!", size=196, y=580)


def c():
    im = C.wall((176, 150, 78), dark=.12); g = cut("39b_client_crack_B.jpg", lambda i: i.max(2) > 78, [(20, 300), (1060, 300), (20, 100), (1060, 700), (20, 1200), (1060, 1200), (1040, 1700), (20, 1700), (560, 230), (250, 520), (346, 840), (340, 800), (350, 870)]); im = over(im, g, at(1.30, -30, 268)); return T(T(im, "IS THIS", size=205, y=400), "MINE?", size=205, y=590)


if __name__ == "__main__":
    o = np.full((1080, 1980, 3), 255, np.uint8)
    for i, (n, f) in enumerate((("A", a), ("B", b), ("C", c))):
        im = f(); cv2.imwrite(os.path.join(OUT, "cover_otto_%s_v1.png" % n), im); C.HC.checks("otto_%s_v1" % n, im); o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 300:233 + i * 300, 1760:1880] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, n, (20 + i * 560, 1045), 0, 1.8, (0, 0, 0), 5); cv2.putText(o, n, (1900, 60 + i * 300), 0, 1.2, (0, 0, 0), 3)
    cv2.imwrite("/tmp/Dr_Otto_virseliai.png", o)
