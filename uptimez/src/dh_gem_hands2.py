"""DADDY'S HOME loop 2: the hands loop 1 had no use for, out of Tomas's own Gemini library sheets (canon: uptimez pic_hands/*/library_v1),
so nothing is painted twice (plan step 3). The sheets were painted over the rigs in known poses at a known scale (found by matching
the work sheet's cell: SHEETS), so a hand's wrist, direction and width are measured by drawing that rig again, as in dh_gem_hands.
  build()   -> daddys-home/gem_hands/<who>_<name>_<side>.png + bank2.json      UPTIMEZ_LIB = the canon's pic_hands
  install() -> the bank joined, FORCE per shot, the hands the film draws without an owner given one (OWNER)"""
import json
import math
import os

import cv2
import numpy as np
from scipy import ndimage

import dh_cast as dc
import dh_gem_hands as GH
import hands_ps as hp

U = 4                                                       # the sheet's enlargement on the 2048 grid
SHEETS = {"father": ("father_gemini/library_v1/father_library_D_basic.png", 1.95, 175), "don": ("don_gemini/library_v1/don_library_D_basic.png", 1.95, 175),
          "guard": ("big_men_gemini/library_v1/guard_library_D_basic.png", 1.2, 150), "pam": ("pam_gemini/library_v1/pam_library_D_basic.png", 2.05, 170)}
CUTS = [("don", "hang", 0, (-8, 0, 8, 0), "LR"), ("don", "give", 7, (-35, -25, 8, 0), "L"), ("don", "clench", 3, (-62, 95, 8, 0), "L"),
        ("father", "rest", 0, (-8, 0, 8, 0), "LR"), ("father", "press", 12, (-8, 0, 45, 30), "R"), ("don", "chest", 8, (-20, 125, 8, 0), "L"), ("don", "up", 9, (-40, -120, 8, 0), "L"), ("don", "aim", 5, (-95, 0, 8, 0), "L"),
        ("guard", "rest", 0, (-8, 0, 8, 0), "LR"), ("guard", "chest", 8, (-8, 0, 20, -125), "R"), ("pam", "hip", 4, (-62, 95, 62, -95), "LR")]
WRIST = ("up", "give", "clench", "aim", "press")                # Gemini moved the wrist off the rig's: measured on the paint
INK_ = np.array([20, 26, 38.0])


def rig(who):
    import dh_scenes as ds
    import pam_mf as pm
    return {"father": lambda k, x, y, s, p: dc.father(k, x, y, s, pose=p), "don": lambda k, x, y, s, p: ds.sb.don(k, x, y, s, p, "neutral"),
            "guard": lambda k, x, y, s, p: dc.guard(k, x, y, s, pose=p), "pam": lambda k, x, y, s, p: pm.pam(k, x, y, s, pose=p)}[who]


def key(b, near, tone=None, keep=None, w=191, nails=False):
    """the hand in the window b (BGR, enlarged): the skin piece nearest `near` with what it encloses and the ink round it; flat skin,
    crisp ink, the ring and nails in their own colours"""
    b = b.astype(np.float32); B, G, R = b[..., 0], b[..., 1], b[..., 2]
    skin = (R > 165) & (R - B > 38) & (R - G > 14) & (G > 105) & (R - G < 95)
    if nails:
        skin |= (R > 105) & (R - G > 62) & (R - B > 40)
    if keep is not None:
        skin &= keep
    lab, n = ndimage.label(ndimage.binary_opening(skin, iterations=2)); ids = [i for i in range(1, n + 1) if (lab == i).sum() > 300]
    d = {i: np.hypot(*(np.argwhere(lab == i) - np.array(near)[::-1]).T).min() for i in ids}; m = np.zeros(skin.shape, bool); lim = min(d.values()) + 0.16 * b.shape[0]
    for i in ids:
        if d[i] <= lim:
            m |= lab == i
    red = (R - G > 70) & (R > 90) & (B < 110) | (R > 190) & (G > 130) & (B < 90)
    m = ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(m, 20), iterations=11))[20:-20, 20:-20] | m
    m = cv2.GaussianBlur(np.pad(m, 20).astype(np.float32), (0, 0), 0.022 * w)[20:-20, 20:-20] > 0.5      # no steps along the edge
    ink = max(4, int(round(0.047 * w))); med = np.median(b[skin & m], 0); lum = cv2.GaussianBlur(b, (0, 0), 1.6).mean(2); t = np.clip((lum - 112) / 40.0, 0, 1)[..., None]
    if nails:
        m_ = m & (np.arange(m.shape[1])[None] < np.nonzero(m)[1].min() + 0.24 * np.ptp(np.nonzero(m)[1]))      # the fingertips only
        nl = cv2.GaussianBlur(((R > 105) & (R - G > 62) & (R - B > 40) & m_).astype(np.float32), (0, 0), 0.02 * w)[..., None]; b = np.where(nl > 0.4, np.array([38, 30, 214.0]), b); red = red | (nl[..., 0] > 0.4)
    rr = cv2.GaussianBlur((red & ndimage.binary_erosion(m, iterations=3) & (np.abs(b - med).max(2) > 55) & (b.max(2) > 120)).astype(np.float32), (0, 0), 1.5)[..., None]
    col = INK_ * (1 - t) + (med if tone is None else tone) * t; col = col * (1 - rr) + b * rr
    el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ink + 1, 2 * ink + 1)); mb = np.pad(m, 0).astype(np.uint8); out = cv2.dilate(mb, el) > 0
    edge = out & ~m; col[edge] = INK_
    al = cv2.GaussianBlur((out * 255).astype(np.uint8), (0, 0), 0.008 * w)
    return np.dstack([col.clip(0, 255).astype(np.uint8), al])


def wrist(im, x0, y0, d, w):
    """where the painted hand is cut off: the middle of its end nearest the sleeve, a little inside"""
    ys, xs = np.nonzero(im[..., 3] > 128); L = math.hypot(*d); u = (xs * d[0] + ys * d[1]) / L; e = u.min(); q = u < e + 0.10 * w
    return float(xs[q].mean() + x0 + d[0] / L * 0.10 * w), float(ys[q].mean() + y0 + d[1] / L * 0.10 * w)


def build():
    bank = {}; sheets = {}
    for who, name, cell, pose, sides in CUTS:
        f, s, dy = SHEETS[who]
        if who not in sheets:
            sheets[who] = cv2.resize(cv2.imread(os.path.join(GH.LIB, f)), (2048 * U, 2048 * U), interpolation=cv2.INTER_CUBIC)
        x, y = (cell % 4) * 512 + 256, (cell // 4) * 512 + 512 + dy; dr = rig(who); fr = GH._frames(lambda k: dr(k, x, y, s, pose), 8, 8, (U, 0, 0, U, 0, 0))
        for sd in sides:
            p, d, w = fr["LR".index(sd)]; r = int(1.7 * w); cx, cy = p[0] + d[0] * 0.7 * w, p[1] + d[1] * 0.7 * w
            if name == "press":                             # Gemini put the pointing hand nearer the body than the rig: its own wrist
                p, d = (385 * U, (1700 + 125) * U), (0.97, 0.22); cx, cy = 425 * U, 1825 * U
            if name == "give":
                d = (-0.96, 0.10)
            if name == "aim":
                p, d = (612 * U, 727 * U), (-1.0, 0.03); cx, cy = 572 * U, 727 * U
            bx = [((cell % 4) * 512 + 5) * U, ((cell // 4) * 512 + 5) * U]
            x0, y0 = max(bx[0], int(cx - r)), max(bx[1], int(cy - r)); x1, y1 = min(bx[0] + 507 * U, int(cx + r)), min(bx[1] + 507 * U, int(cy + r)); b = sheets[who][y0:y1, x0:x1]
            tone = np.array(GH._SKIN[0][::-1]) * 255 if who != "guard" else None
            im = key(b, (cx - x0, cy - y0), tone, w=w); ys, xs = np.nonzero(im[..., 3]); q = "%s_%s_%s" % (who, name, sd)
            if name in WRIST:
                p = wrist(im, x0, y0, d, w)
            a, e = ys.min(), xs.min()
            cv2.imwrite(os.path.join(GH.OUT, q + ".png"), im[a:ys.max() + 1, e:xs.max() + 1]); bank[q] = dict(at=(int(x0 + e), int(y0 + a)), p=p, d=d, w=w); print(q, im.shape, round(w))
    a = cv2.resize(cv2.imread(os.path.join(GH.LIB, "sofia_gemini/library_v1/sofia_library_A_phone_docs.png")), (2048 * U, 2048 * U), interpolation=cv2.INTER_CUBIC)
    x0, y0, x1, y1 = [v * U for v in (786, 1341, 868, 1398)]; b = a[y0:y1, x0:x1]; im = key(b, (45 * U, 25 * U), w=30 * U * 1.25, nails=True); ys, xs = np.nonzero(im[..., 3]); e, q = xs.min(), ys.min()
    cv2.imwrite(os.path.join(GH.OUT, "sofia_grip_R.png"), im[q:ys.max() + 1, e:xs.max() + 1]); bank["sofia_grip_R"] = dict(at=(int(x0 + e), int(y0 + q)), p=(852 * U, 1370 * U), d=(-1.0, 0.0), w=30.0 * U)
    json.dump(bank, open(os.path.join(GH.OUT, "bank2.json"), "w"), indent=1)


def grip(k, hx, hy, w, d):
    """a sheet's edge in her fingers: her painted hand, the wrist at (hx, hy), the fingers running along d over the sheet's front"""
    GH.lay(k, "sofia", "grip", hx, hy, w, d, 1 if d[0] < 0 else -1)


CUFF = {"don": (0.98, 0.98, 0.95), "father": (0.44, 0.07, 0.14), "mom": None}
CUFF_AT = {"don": (-0.34, 0.06, 0.37), "father": (-0.30, 0.08, 0.36)}      # along the forearm from the wrist, half its width, in hand widths


def cuff(k, who, hx, hy, w, d):
    """the sleeve's end over the wrist: the hand comes out of it, not stuck on it"""
    if who not in CUFF_AT:
        return
    a, b, h = CUFF_AT[who]; L = math.hypot(*d); dx, dy = d[0] / L, d[1] / L; c = k.c; c.save(); c.translate(hx, hy); c.transform(__import__("cairo").Matrix(dx * w, dy * w, -dy * w, dx * w, 0, 0))
    c.move_to(a, -h); c.line_to(b, -h * 1.06); c.curve_to(b + 0.06, -h * 0.4, b + 0.06, h * 0.4, b, h * 1.06); c.line_to(a, h); c.set_source_rgb(*CUFF[who]); c.fill_preserve(); c.set_source_rgb(0.15, 0.10, 0.08)
    c.set_line_width(0.075); c.set_line_join(1); c.set_line_cap(1); c.new_path(); c.move_to(a, -h); c.line_to(b, -h * 1.06); c.curve_to(b + 0.06, -h * 0.4, b + 0.06, h * 0.4, b, h * 1.06); c.line_to(a, h); c.stroke(); c.restore()


LAST = [None]
SKIP = [None]                                              # 9.6': the arm whose hand the shot lays itself, over the CV


def brow(k):
    """1.3b': he wipes his brow: the hand over his head, not behind it"""
    if LAST[0]:
        m, hx, hy, w = LAST[0]; k.c.save(); k.c.set_matrix(m); GH.lay(k, "don", "chest", hx + 0.35 * w, hy - 0.3 * w, w, (-0.92, -0.38), 1); k.c.restore(); LAST[0] = None


RAISED = ("9.4", "9.5''", "10.2", "10.3", "10.4a", "10.4a'", "11.1")
OWNER = {("3.1", "point_s"): ("don", 0.72)}     # (shot, shape) -> (who, times its width)


def install():
    GH._BANK.update(json.load(open(os.path.join(GH.OUT, "bank2.json"))))
    GH.FWD.update({("pam", "hip"): -0.45, ("pam", "hang"): 0.45, ("don", "aim"): 0.0}); GH._BANK.update({"pam_hang_" + q: dict(GH._BANK["pam_rest_" + q], file="pam_rest_" + q) for q in "LR"})
    GH.USE.update(father={"relax": "rest", "quiet": "rest", "point": "press"}, guard={"relax": "rest", "quiet": "rest"})
    F = GH.FORCE; F.update({(q, "don", "palm"): "up" for q in RAISED}); F.update({(q, "don", g): "up" for q in ("10.5b", "10.6b", "10.6d", "11.1", "11.2") for g in ("relax", "quiet")})
    F.update({("9.1r", "pam", g): "hang" for g in ("relax", "quiet")})
    F[("3.1", "don", "point_s")] = "aim"; dc.RING_ON[0] = False     # the ring is in the paint
    F.update({("2.2", "don", "palm"): "chest", ("2.3a", "don", "palm"): "chest", ("1.2", "don", "quiet"): "give", ("1.3b", "don", "quiet"): "give"})
    F.update({(q, "pam", g): "hip" for q in ("8.4b", "11.4") for g in ("relax", "quiet")})
    GH.USE["don"] = {"grab": "clench", "relax": "hang", "quiet": "hang", "palm": "give", "fist": "clench", "point": "aim", "point_t": "aim", "point_s": "aim"}      # one sheet, one line weight for all his hands
    lay0 = GH.lay

    def lay(k, who, name, hx, hy, w, d, arm):
        big = 0.80 if who == "don" and name == "up" and GH.SHOT[0] in RAISED else 1.0; lay0(k, who, name, hx, hy, w * big, d, arm); cuff(k, who, hx, hy, w, d)
    GH.lay = lay; d0 = hp.draw

    def draw(k, g, hx, hy, w, skin, d, arm):
        if SKIP[0] is not None and arm == SKIP[0]:
            return
        o = OWNER.get((GH.SHOT[0], g)); keep = GH.WHO[0]; sid = GH.SHOT[0]
        if keep is None and o and w * math.hypot(*k.c.get_matrix().transform_distance(1, 0)) > 40:
            if GH._AT.get((round(hx, 1), round(hy, 1), round(w, 1))) in (None, o[0]):
                GH.WHO[0] = o[0]; w *= o[1]
                if o[0] == "guard" and sid == "9.6'" and d[1] < 0:
                    GH.FORCE[(sid, "guard", g)] = "chest"
        if sid == "1.3b'" and keep == "don" and d[1] < -0.3:
            LAST[0] = (k.c.get_matrix(), hx, hy, w); return
        if sid == "2.5'" and keep == "don" and d[0] * arm > 0.6:
            GH.FORCE[(sid, "don", g)] = "give"                # arms out in front of the throne: open palms
        if keep == "don" and (sid == "8.2'" or sid == "1.3b'") and d[1] < -0.3:
            GH.FORCE[(sid, "don", g)] = "up" if sid == "8.2'" else "rest"
        try:
            return d0(k, g, hx, hy, w, skin, d, arm)
        finally:
            GH.WHO[0] = keep
            for q in ((sid, "guard", g), (sid, "don", g)):
                if sid in ("9.6'", "8.2'", "1.3b'", "2.5'"):
                    GH.FORCE.pop(q, None)
    draw._gem = True; hp.draw = draw


if __name__ == "__main__":
    build()
