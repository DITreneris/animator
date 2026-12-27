"""E03 5c: Father sees the wine LIVE on the CEO office TV. The set is split/office_s2_v2.py (V1, LOCKED 20 Dec) with its own TV,
chair, desk and Father's mark 2; nothing of it is changed: the picture on the TV is ours, the chair is empty;
the locked frame is pushed in 1.7x: the TV runs out of the frame at the right, Ruby stands in its left half.
  python3 e03_office_tv_v1.py <dinner frame 1080x1920.png> <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC, DST = sys.argv[1:3]
sys.path.insert(0, os.path.join(HERE, "..", "..", "split")); sys.argv = ["x", SRC, "/tmp/e03"]
import office_s2_v2 as OF
import cairo, cv2, numpy as np
im = cv2.imread(SRC); pic = im[514:514 + 607].copy(); f = cv2.FONT_HERSHEY_DUPLEX
cv2.rectangle(pic, (44, 440), (246, 524), (26, 20, 230), -1); cv2.putText(pic, "LIVE", (64, 506), f, 2.2, (255, 255, 255), 6, cv2.LINE_AA)
pic = cv2.resize(pic, (960, 540), interpolation=cv2.INTER_AREA)
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); k = OF.Ctx(c, 0); c.scale(2, 2); c.scale(1.7, 1.7); c.translate(-46, -118); S8 = OF.S8
S8.office_wall(k); x, y, w, h = S8.G; c.save(); c.rectangle(x, y, w, h); c.clip(); OF.far_plane(k); c.restore(); keep = OF.soft_cords()
try: S8.glass(k, "tidy8")
finally: OF.pss._cord = keep
tx, ty, tw = OF.TV_OUT; OF.SP.tv(k, tx + 7, ty + 7, tw - 14, pic, hang=True); S8.chair(k, *OF.CHAIR, "D")
import dh_cast
S8.seated(k, lambda: dh_cast.father(k, *OF.MARKS["father"], .84, face="hard", look=(.4, -1)))
S8.desk(k); s.write_to_png(DST)
