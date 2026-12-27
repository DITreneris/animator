"""E03 5c, v4 (Tomas 26 Dec: Father counts money and says "I'm paying her."): the locked CEO office, the desk's end nearer the lens; his own
counting frames (bloopers/dad_money, blp_3_dad_money_key_v2.png), hands and bills above the caption zone.
  python3 e03_office_tv_v4.py <dinner.png> <out.png> count|look|say"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC, DST, MODE = sys.argv[1:4]
sys.path.insert(0, os.path.join(HERE, "..", "..", "split")); sys.argv = ["x", SRC, "/tmp/e03"]
import office_s2_v2 as OF
import cairo, cv2, numpy as np, dh_cast
im = cv2.imread(SRC); pic = im[420:420 + 607].copy(); f = cv2.FONT_HERSHEY_DUPLEX
cv2.rectangle(pic, (44, 40), (246, 124), (26, 20, 230), -1); cv2.putText(pic, "LIVE", (64, 106), f, 2.2, (255, 255, 255), 6, cv2.LINE_AA)
pic = cv2.resize(pic, (960, 540), interpolation=cv2.INTER_AREA)
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); k = OF.Ctx(c, 0); c.scale(2, 2); S8 = OF.S8
def cam(fn, dx=0, dy=0): c.save(); c.scale(1.32, 1.32); c.translate(-66 + dx, -36 + dy); fn(); c.restore()
def wall():
    S8.office_wall(k); x, y, w, h = S8.G; c.save(); c.rectangle(x, y, w, h); c.clip(); OF.far_plane(k); c.restore(); keep = OF.soft_cords()
    try: S8.glass(k, "tidy8")
    finally: OF.pss._cord = keep
    tx, ty, tw = OF.TV_OUT; OF.SP.tv(k, tx + 7, ty + 7, tw - 14, pic, hang=True)
cam(wall); cam(lambda: S8.chair(k, *OF.CHAIR, "D"), -72, 0)
Z, X, Y = 760 / 700, -20, 730                                                      # his key picture: 700 px grid -> frame
a = cv2.imread(os.path.join(HERE, "..", "..", "..", "bloopers", "blp_3_dad_money_key_v2.png")); a = cv2.resize(a, (760, 760), interpolation=cv2.INTER_AREA).astype(np.float32)
mg = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]; al = 1 - np.clip((mg - 70) / 185, 0, 1); al[al < .12] = 0; soft = al < .97; a[soft] = (23, 26, 38)
q = np.dstack([a * al[..., None], al * 255]).clip(0, 255).astype(np.uint8).copy(); dad = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, 760, 760)
c.save(); c.scale(.5, .5); c.set_source_surface(dad, X, Y); c.paint(); c.restore()
if MODE != "count":
    c.save(); c.new_path()
    for x, y in ((100, 0), (600, 0), (600, 305), (492, 300), (478, 335), (432, 362), (375, 377), (350, 379), (268, 354), (212, 302), (100, 302)): c.line_to((X + x * Z) / 2, (Y + y * Z) / 2)
    c.close_path(); c.clip(); dh_cast.father(k, (X + 349 * Z) / 2, 986, 1.655, face="hard", look=(.55, -1)); c.restore()
cam(lambda: S8.desk(k), 0, -56)
if MODE == "say":
    import speech, speech_gate; speech.series_look()
    mx, my = (X + 350 * Z) / 2, (Y + 320 * Z) / 2; print(speech.draw(k, "I'm paying her.", ((X + 349 * Z) / 2, (Y + 215 * Z) / 2, 86), mouth=(mx, my), avoid=[speech_gate.RAIL]))
s.write_to_png(DST)
