"""Don, season 2 (the season looks grill of 21 Dec: A hybrid; D79: his faces from the Gemini library v2 on every
shot). The code rig `don_ps.don` as ever (vest, ketchup, headset, the one hair) with **no badge** (season 2 has
none: Tomas 21 Dec), and a library face laid on his head by its measured width. The lay-on is a stand-in for E16's
rv_don_faces (not pushed on 21 Dec): films use rv_don_faces once it is in the repo.
  don(k, x, feet, s, pose, face_no, cut_dir) -> the rig's {"head", "hands"}; draws into k (cairo)"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo
import kit
import don_v4 as dv
import don_ps as D

SKIN = kit.PEOPLE["DON"]["skin"]
HEAD_R = 40.25                       # his head's half width at its centre row, rig units (measured, look sheet v1)


def don(k, x, feet, s, pose, face_no, cut_dir):
    keep = dv.staff_badge
    dv.staff_badge = lambda *a, **kw: None
    try:
        o = D.don(k, x, feet, s, pose, "neutral")
    finally:
        dv.staff_badge = keep
    if face_no is None:
        return o
    c = k.c
    hx, hy = o["head"]
    c.set_source_rgb(*SKIN)                            # the rig's own features cleared
    c.save(); c.translate(hx, hy + 6 * s); c.scale(1.0, 0.82); c.arc(0, 0, HEAD_R * s * 0.80, 0, 2 * math.pi)
    c.restore(); c.fill()
    box = json.load(open(os.path.join(cut_dir, "faces.json")))[str(face_no)]["box"]
    img = cairo.ImageSurface.create_from_png(os.path.join(cut_dir, "%d.png" % face_no))
    sc = (2 * HEAD_R * s) / box["w"]
    c.save(); c.translate(hx - box["cx"] * sc, hy - box["cy"] * sc); c.scale(sc, sc)
    c.set_source_surface(img, 0, 0); c.paint(); c.restore()
    return o
