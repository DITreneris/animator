"""DADDY'S HOME loop 2: Mom's acting (Tomas, 23 Dec: "mamos rankos dar nesutvarkytos ir veido israiskos, mes gi turime sociai"): her one-hand
cuts from the two clean sheets of her library (E basic, F moods: one line, one size; the D7 fist is marked FAIL there and is not used),
and a face of her 80 for every beat instead of one smile.
  build()    -> daddys-home/mom_hands/mom_e_<name>_cut.png + mom_e.json       UPTIMEZ_LIB = the canon's pic_hands
  install()  after dh_mom_hands.no_filter(); face(sid, t) before each drawing"""
import json
import math
import os

import cv2
import numpy as np

import dh_gem_hands as GH
import dh_gem_hands2 as G2
import dh_mom_faces as MF
import dh_mom_hands as MH
import kit
import mom_bc as mb
import mom_on as mo

U = 6
LIB = "mom_gemini/library_v1/"
SHEET = {"E": (LIB + "mom_library_E_basic.png", 0.86), "F": (LIB + "mom_library_F_moods.png", 0.78)}        # body units a pixel
# name: sheet, window, a point on the hand, the way it runs from the wrist (x right, y down), the arm it was painted on
CUTS = {"rest": ("E", (84, 322, 150, 396), (115, 360), (-0.05, 1.0), "L"), "hip": ("E", (92, 768, 172, 852), (130, 805), (0.72, 0.69), "L"),
        "flat": ("E", (528, 696, 604, 774), (560, 738), (0.93, -0.36), "L"), "open": ("E", (1008, 664, 1096, 742), (1050, 705), (0.95, -0.30), "R"),
        "point": ("F", (1036, 672, 1120, 736), (1068, 706), (1.0, -0.06), "R")}


def build():
    out = {}; sh = {}
    for n, (s, (x0, y0, x1, y1), (px, py), d, side) in CUTS.items():
        f, upx = SHEET[s]
        if s not in sh:
            sh[s] = cv2.imread(os.path.join(GH.LIB, f))
        b = sh[s][y0:y1, x0:x1].astype(int); yel = (b[..., 2] > 170) & (b[..., 0] < 120); b[yel] = (112, 116, 18)      # her lapel and rosette are no skin
        b = cv2.resize(b.astype(np.uint8), None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); b = cv2.GaussianBlur(cv2.medianBlur(b, 11), (0, 0), 3.0); w = 2.0 / upx * U / 0.047; im = G2.key(b, ((px - x0) * U, (py - y0) * U), np.array([165, 196, 245.0]), w=w)
        ys, xs = np.nonzero(im[..., 3]); a, e = ys.min(), xs.min(); im = im[a:ys.max() + 1, e:xs.max() + 1]; wx, wy = G2.wrist(im, 0, 0, d, w * 0.6)
        cv2.imwrite(os.path.join(MH.DIR, "mom_e_%s_cut.png" % n), im); out[n] = dict(sc=U / upx / MH.PX, wx=wx, wy=wy, nat=math.degrees(math.atan2(d[0], d[1])), side=side); print(n, im.shape)
    json.dump(out, open(os.path.join(MH.DIR, "mom_e.json"), "w"), indent=1)


WAIST, BT = mo.SASH, mo.BT


def towel(k, x, y, s=1.0, ang=0.0):
    """her cloth: soft, with folds and a blue stripe (the film's white five-sided scrap read as a card)"""
    c = k.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.new_path(); c.move_to(-15, -17); c.curve_to(-6, -22, 6, -13, 17, -18); c.curve_to(23, -9, 17, 0, 23, 9)
    c.curve_to(17, 12, 18, 19, 10, 20); c.curve_to(4, 15, -2, 24, -8, 18); c.curve_to(-13, 22, -20, 17, -19, 10); c.curve_to(-14, 2, -21, -7, -15, -17); c.close_path()
    p = c.copy_path(); c.set_source_rgb(0.97, 0.98, 0.98); c.fill(); c.save(); c.append_path(p); c.clip(); c.set_source_rgb(0.36, 0.62, 0.80); c.set_line_width(3.2)
    for q in (10.5, 15.5):
        c.move_to(-24, q - 1); c.curve_to(-8, q + 5, 6, q - 5, 26, q + 1); c.stroke()
    c.set_source_rgb(0.66, 0.72, 0.78); c.set_line_width(1.5); c.move_to(-3, -14); c.curve_to(3, -7, 1, -1, 6, 4); c.stroke(); c.move_to(9, -12); c.curve_to(12, -6, 11, -2, 14, 2); c.stroke(); c.restore()
    c.append_path(p); c.set_source_rgb(0.13, 0.10, 0.08); c.set_line_width(2.2); c.set_line_join(1); c.stroke(); c.restore()


def low(side, x, y):
    """her arm to a body point with the elbow DOWN, as on every pose of her sheets (the film's IK put it over the shoulder)"""
    return mb._ik_low(side, x, y)


HIP_L, HIP_R = mo.ik(-1, -58, WAIST - 2), mo.ik(1, 58, WAIST - 2)
def lick(tip=(36, mo.HY + 22), reach=50.0):
    """the forearm up in front of her shoulder, the hand running on along it, the thumb's tip at her tongue"""
    x, y = 26.0, -210.0
    for _ in range(60):
        a = low(1, x, y); q = math.radians(a[0] + a[1]); x += 0.4 * (tip[0] - math.sin(q) * reach - x); y += 0.4 * (tip[1] - math.cos(q) * reach - y)
    return low(1, x, y)


SHOTS = {"4.1 rest": dict(L="rest", R="flat", over=True), "4.1": dict(L="point", R="flat", over=True),
         "4.1'": dict(two=("heart", 2, WAIST - 20), cloth=True), "4.2": dict(two=("heart", 2, WAIST - 20), cloth=True),
         "4.3": dict(Larm=HIP_L, name="wipe", L="hip", R="flat", over=True), "8.2'": dict(L="rest", Rarm=lick(), name="lick", R="thumb_in", over=True, tongue=True), "8.2'''": dict(Larm=HIP_L, name="wipe", L="hip", R="flat", over=True),
         "8.3": dict(L="rest", R="hip", free=True), "8.4b": dict(Rarm=(10, -4), L="flat", R="rest"), "9.1r": dict(two=("heart", 0, BT + 58)),
         "11.3": dict(pose=HIP_L + HIP_R, L="hip", R="hip")}
# shot -> [(from second, (brows, eyes, mouth))]
FACES = {"4.1": [(0, (37, 9, 37)), (0.35, (32, 2, 32))], "4.1'": [(0, (49, 3, 17))], "4.2": [(0, (49, 3, 51)), (0.34, (30, 30, 30))], "4.3": [(0, (49, 3, 66)), (0.05, (16, 16, 16))],
         "8.2'": [(0, (21, 3, 20))], "8.2''": [(0, (34, 7, 70))], "8.2'''": [(0, (40, 9, 43))], "8.3": [(0, (34, 7, 66)), (1.16, (48, 48, 48))],
         "8.4b": [(0, (22, 2, 22))], "9.1r": [(0, (51, 2, 28))], "11.3": [(0, (39, 2, 40))]}
SWEET = dict(MF.TALK)
FIRM = {"C": 67, "F": 71, "E": 70, "U": 77, "O": 76, "A": 75}
STERN = {"8.2'''", "11.3"}


def face(sid, t):
    r = None
    for t0, f in FACES.get(sid, ()):
        if t >= t0 - 1e-6:
            r = f
    MF.FACE[0] = r; MF.TALK.clear(); MF.TALK.update(FIRM if sid in ("8.3", "4.3") else SWEET); MF.BLUSH_ON[0] = sid not in STERN


def install():
    import dh_scenes as ds
    MH.TOWEL[0] = towel; t0 = mb._tissue
    mb._tissue = lambda *a, **kw: None if MH.CUR[0] == "8.2'" else t0(*a, **kw)      # she licks her thumb: it is what rubs his brow next
    scrub0 = ds.s6_scrub

    def s6_scrub(k, o):
        cut0 = kit.cut

        def cut(k_, pts, fill, *a, **kw):
            if fill == (0.99, 0.99, 0.97):
                xs, ys = zip(*pts); return towel(k_, sum(xs) / 5 + 3, sum(ys) / 5 + 2, 0.98, -0.1)
            return cut0(k_, pts, fill, *a, **kw)
        kit.cut = cut
        try:
            return scrub0(k, o)
        finally:
            kit.cut = cut0
    ds.s6_scrub = s6_scrub
    for n, q in json.load(open(os.path.join(MH.DIR, "mom_e.json"))).items():
        for sd in "LR":
            MH.FILE.pop((n, sd), None)
        MH.CUTS[n] = (q["sc"], q["wx"], q["wy"], q["nat"]); MH.FILE[(n, q["side"])] = "e_" + n
    c = MH.CUTS["thumb"]; MH.CUTS["thumb_in"] = c[:3] + (c[3] + 25,); MH.FILE[("thumb_in", "L")] = "thumbs_up_L"; MH.FILE[("thumb_in", "R")] = "thumbs_up_R"      # the wrist bent in: the thumb on her tongue
    for s in ("4.1 rest", "4.1", "4.1'", "4.2", "4.3", "8.2'", "8.2'''", "8.3", "8.4b", "9.1r", "11.3"):
        MH.SHOTS[s] = SHOTS[s]


if __name__ == "__main__":
    build()
