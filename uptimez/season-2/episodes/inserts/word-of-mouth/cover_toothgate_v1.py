"""Word of Mouth #2 "Toothgate": three covers (Tomas, 27 Dec 12:54), each its own emotion / conflict / object. Drawn from the film's own figures on plain walls, no film frame.
  A "MY TOOTH?"      shock: he sees his own tooth in the bagel, the gap in his teeth
  B "WHOSE TOOTH?"   guilt: Ruby asks, Benny holds his face, the evidence between them
  C "MY TOOTH!"      rage: he screams for it down the phone, through the gap
    RW=/tmp/rw E02_CUT=... KOKORO_DIR=... python3 cover_toothgate_v1.py -> covers/cover_toothgate_{A,B,C}_v1.png + the checks, /tmp/Toothgate_virseliai.png"""
import os, sys
import cv2, numpy as np
import wom_02_cut_v1 as F, wom_02_bite as BT
import cover_otto_v1 as O
C, T, W, HH, OUT = O.C, O.T, O.W, O.HH, O.OUT


def figure(i, keep, seeds, thr=78, thin=9):
    """a figure off its background: grown from the ink inwards; `keep` is a rough outline round the figure, `seeds` points of background."""
    ok = (i.max(2) > thr).astype(np.uint8); n, l = cv2.connectedComponents(ok, connectivity=4); bg = np.isin(l, [l[y, x] for x, y in seeds if l[y, x]]); k = np.zeros((HH, W), np.uint8); cv2.fillPoly(k, [np.int32(keep)], 1); f = ((~bg) & (k > 0)).astype(np.uint8)
    o = cv2.morphologyEx(f, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (thin, thin))); n, l, st, _ = cv2.connectedComponentsWithStats(o); m = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.1); return np.dstack([i, a * 255]).astype(np.uint8)


def client():
    return figure(BT.crack(1, True), [(0, 640), (262, 640), (330, 280), (560, 270), (800, 420), (800, 760), (940, 900), (940, 1919), (60, 1919), (30, 1100), (0, 900)], [(240, 660), (300, 480), (900, 700), (900, 760), (20, 1200), (300, 850), (320, 860), (255, 880), (60, 640), (30, 1500), (100, 600), (800, 700), (330, 440)])


def mad():
    i = F.gap_lying(F.same_man(F.D.lying(True)).copy(), F.D.CALL); return figure(i, [(40, 800), (100, 560), (330, 440), (560, 500), (600, 600), (760, 600), (904, 696), (1079, 736), (1079, 1452), (904, 1420), (520, 1282), (440, 1190), (400, 1150), (320, 1090), (160, 1080), (100, 940)], [(100, 500), (600, 540), (800, 862), (770, 850), (60, 1000), (130, 1060), (300, 1100), (420, 1150), (1000, 720), (600, 1330), (808, 640), (806, 600), (806, 690), (806, 850), (808, 870), (516, 1257), (491, 1228), (530, 1278), (547, 1293), (845, 844), (852, 833), (487, 1221)], 70, 15)


def a():
    im = C.wall((206, 150, 70), dark=.14); g = client(); z = 1.38; return T(T(O.over(im, g, O.at(z, 8, 690 - 300 * z)), "MY", size=225, y=410), "TOOTH?", size=225, y=612)


def b():
    im = C.wall((160, 78, 92), dark=.14); b = F.sprite(15); z = 2.0; bg = F.D.counter(im.copy(), 1560); im = F._put(im, b, z / 2, b.shape[1] / 2, 0, (775, 640)); im[1560:] = bg[1560:]; im = F.Q.bagel(im, 830, 1420, 215, deg=0, tag=False); im = F.ruby(im, (-850, 2215), 1.30, "guest", None); return T(T(im, "WHOSE", size=205, y=400), "TOOTH?", size=205, y=590)


def c():
    im = C.wall((62, 62, 214), dark=.14); g = mad(); M = cv2.getRotationMatrix2D((460, 800), -33, 1.42); M[:, 2] += (500 - 460, 1235 - 800); return T(T(O.over(im, g, M), "MY", size=225, y=410), "TOOTH!", size=225, y=612)


if __name__ == "__main__":
    o = np.full((1080, 1980, 3), 255, np.uint8)
    for i, (n, f) in enumerate((("A", a), ("B", b), ("C", c))):
        im = f(); cv2.imwrite(os.path.join(OUT, "cover_toothgate_%s_v1.png" % n), im); C.HC.checks("toothgate_%s_v1" % n, im); o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 300:233 + i * 300, 1760:1880] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, n, (20 + i * 560, 1045), 0, 1.8, (0, 0, 0), 5); cv2.putText(o, n, (1900, 60 + i * 300), 0, 1.2, (0, 0, 0), 3)
    cv2.imwrite("/tmp/Toothgate_virseliai.png", o)
