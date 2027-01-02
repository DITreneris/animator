"""Father alone, see-through, large: python3 dad_rig.py <name> <face> <lookx> <looky> <lid> [mouth]  ->  dadp/<name>.png (from blp_two, as on the TV). Several jobs: separate with ','"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import where as WH
import sys; JOBS = [j.split() for j in " ".join(sys.argv[1:]).split(",")]; sys.argv = ["x", WH.UZ]; sys.path.insert(0, (WH.REPO + "uptimez/src"))
import blp_two as W, dh_cast, kit, cairo, cv2, numpy as np
W.S8.chair = W.S8.desk = lambda *a, **kw: None; F0 = dh_cast.father; STAND = False
def pic(face, look, lid, code):
    def g(*a, **kw): dh_cast.FATHER_LID[0] = lid; kw["face"] = face; return F0(*a, **kw)
    dh_cast.father = g; z = np.zeros((1700, 1500, 4), np.uint8); f = cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, 1500, 1700); c = cairo.Context(f); k = kit.Ctx(c, 0); c.scale(6, 6); c.translate(-(278 - 125), -(537 - 112 - 20)); dh_cast.MOUTH_CODE[0] = code
    try: dh_cast.LOOK_GAIN[0] = 6.5; (c.scale(.5, .5), c.translate(0, 0), dh_cast.father(k, 556, 1363, 1.5, face=face, look=look)) if STAND else W.father(k, look, face)
    finally: dh_cast.father = F0
    f.flush(); a = z[..., 3:] / 255.; return np.uint8(np.dstack([np.clip(z[..., :3] / np.maximum(a, 1e-3), 0, 255), z[..., 3:]]))
for j in JOBS:
    STAND = j[0].startswith("st_")
    cv2.imwrite((WH.E + "dadp/%s.png") % j[0], pic(j[1], (float(j[2]), float(j[3])), float(j[4]), j[5] if len(j) > 5 else None))
