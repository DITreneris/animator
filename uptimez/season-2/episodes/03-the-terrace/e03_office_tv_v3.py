"""E03 5c, v3: Father sees it LIVE. The locked CEO office (split/office_s2_v2.py V1); the TV shows our painted Ruby; the camera stands close behind
the desk's end, so Father is large and stands at the desk (it hides his hands), the TV over his shoulder.
  python3 e03_office_tv_v3.py <dinner 1080x1920.png> <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC, DST = sys.argv[1:3]
sys.path.insert(0, os.path.join(HERE, "..", "..", "split")); sys.argv = ["x", SRC, "/tmp/e03"]
import office_s2_v2 as OF
import cairo, cv2, numpy as np, dh_cast
im = cv2.imread(SRC); pic = im[420:420 + 607].copy(); f = cv2.FONT_HERSHEY_DUPLEX
cv2.rectangle(pic, (44, 40), (246, 124), (26, 20, 230), -1); cv2.putText(pic, "LIVE", (64, 106), f, 2.2, (255, 255, 255), 6, cv2.LINE_AA)
pic = cv2.resize(pic, (960, 540), interpolation=cv2.INTER_AREA)
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); k = OF.Ctx(c, 0); c.scale(2, 2); S8 = OF.S8; c.save(); c.scale(1.32, 1.32); c.translate(-66, -36)
S8.office_wall(k); x, y, w, h = S8.G; c.save(); c.rectangle(x, y, w, h); c.clip(); OF.far_plane(k); c.restore(); keep = OF.soft_cords()
try: S8.glass(k, "tidy8")
finally: OF.pss._cord = keep
tx, ty, tw = OF.TV_OUT; OF.SP.tv(k, tx + 7, ty + 7, tw - 14, pic, hang=True); S8.chair(k, *OF.CHAIR, "D"); c.restore()
dh_cast.father(k, 172, 1312, 2.35, face="hard", look=(.55, -1)); c.save(); c.scale(1.32, 1.32); c.translate(-66, -36); S8.desk(k); c.restore(); s.write_to_png(DST)
