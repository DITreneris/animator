"""DADDY'S HOME loop 1: the cast's Gemini hands on every rig of the film (plan step 3; Tomas 22 Dec: "zmones statyk su
naujomis rankomis is gemini"). A painted hand is known in the frame of the rig hand it was painted over: the point, the
forearm's direction and the width the rig gave kit.HAND in the work frame. Here that frame is measured by drawing the same
rig in the same pose, so the paint goes back on any arm of that rig at the same place on the wrist, turned with the
forearm. One hand per wrist: hands_ps.draw draws the paint instead of its shape (its redraw over a held prop too).
  build()   -> ../daddys-home/gem_hands/<name>.png + bank.json      (from the sources below)
  install() -> hands_ps.draw wrapped; MISSING logs (who, shape) that has no paint and is drawn by the canon"""
import json
import math
import os

import cairo
import numpy as np

import hands_ps as hp
import kit
from kit import Ctx

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "daddys-home", "gem_hands")
RV = os.path.join(HERE, "..", "the-review", "gemini_hands")
CTM = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
LIB = os.environ.get("UPTIMEZ_LIB", os.path.join(HERE, "..", "..", "..", "uptimez", "the-blueprint", "rough_work", "pic_hands"))   # the canon repo beside this one; build() only
DON = {"rest": ("D-stand", (-8, 0, 8, 0), "LR"), "palm": ("D-palms", (-18, 40, 18, -40), "LR"), "fist": ("D-fists", (-62, 105, 62, -105), "LR"),
       "open": ("D-52", (-24, -22, 8, 0), "L"), "point": ("D-point3", (-8, 0, 84, 75), "R")}
PAM = {"rest": (0, (-8, 0, 8, 0), "LR"), "point": (5, (-95, 0, 8, 0), "L"), "mug": (13, (-20, 110, 8, 0), "L")}
USE = {"don": {"grab": "fist", "relax": "rest", "quiet": "rest", "palm": "palm", "fist": "fist", "point": "point", "point_t": "point", "point_s": "point"},
       "repair": {"relax": "rest", "quiet": "rest", "grab": "rest"},
       "pam": {"relax": "rest", "quiet": "rest", "point": "point", "point_t": "point", "grab": "mug"},
       "sofia": {"relax": "rest", "quiet": "rest", "palm": "rest"}}
WHO = [None]
MISSING = {}
_BANK = {}
_SF = {}
_AT = {}
_SKIN = [None]


def _frames(draw, w, h, mat):
    """the rig drawn once under mat: its hands' (point, direction, width) in px, screen-left first"""
    got = []; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); k = Ctx(c, 0); c.set_matrix(cairo.Matrix(*mat))
    keep, kd = kit.HAND[0], hp.draw

    def rec(k_, g, hx, hy, w_, skin, d, arm):
        m = k_.c.get_matrix(); p = m.transform_point(hx, hy); v = m.transform_distance(*d); L = math.hypot(*v)
        got.append((p, (v[0] / L, v[1] / L), w_ * L)); _SKIN[0] = skin
    hp.draw = rec; kit.HAND[0] = hp.hand; hp.reset("quiet", "quiet")
    try:
        draw(k)
    finally:
        kit.HAND[0], hp.draw = keep, kd
    return got


def ndimage_erode(m, n):
    from scipy import ndimage
    return ndimage.binary_erosion(m, iterations=n)


def _pick(a, p, w, far=2.4):
    """the painted hand nearest the rig's hand at p: its connected pieces within far widths"""
    from scipy import ndimage
    lab, n = ndimage.label(a[..., 3] > 40); best = None
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(xs) < 60:
            continue
        d = np.hypot(xs.mean() - p[0], ys.mean() - p[1])
        if best is None or d < best[0]:
            best = (d, i)
    if best is None or best[0] > far * w:
        return None
    m = ndimage.binary_dilation(lab == best[1], iterations=1); ys, xs = np.nonzero(m); b = a.copy(); b[~m] = 0
    return b[ys.min():ys.max() + 1, xs.min():xs.max() + 1], (int(xs.min()), int(ys.min()))


def build():
    import cv2
    import fs_storyboard as sb
    import client_ob as co
    import pam_mf as pm
    import sofia_da as sd
    os.makedirs(OUT, exist_ok=True); bank = {}
    P = json.load(open(os.path.join(RV, "poses.json")))

    def put(who, name, side, a, fr):
        r = _pick(a, fr[0], fr[2])
        if r is None:
            print("none", who, name, side, fr); return
        crop, at = r
        if who != "pam":                                    # the rig's own skin, no scraps of the old sleeve, no paper round the ink
            crop = crop.copy(); v = crop[..., :3].astype(int); B, G, R_ = v[..., 0], v[..., 1], v[..., 2]; mx = v.max(2); al = crop[..., 3]
            scrap = (mx > 62) & ((G >= R_ - 4) | (B >= R_ - 4)) & (v.min(2) < 225) & (al > 0) if who != "sofia" else np.zeros(al.shape, bool)
            al = np.where(cv2.dilate(scrap.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0, 0, al).astype(np.uint8)
            lab, n = cv2.connectedComponents((al > 40).astype(np.uint8))[::-1]
            big = 1 + int(np.argmax([(lab == i).sum() for i in range(1, n)])); al[lab != big] = 0
            solid = al > 40; body = solid & (R_ > 170) & (R_ > B + 25); med = np.median(v[body], 0); tgt = np.array([_SKIN[0][2], _SKIN[0][1], _SKIN[0][0]]) * 255
            g = np.clip((v.mean(2) - 60) / 90.0, 0, 1)[..., None]; v = v + (tgt - med) * g
            band = solid & ~ndimage_erode(solid, 5); off = band & (np.abs(v - tgt).max(2) > 40); v[off] = (20, 26, 38)
            pd = 14; v = np.pad(v, ((pd, pd), (pd, pd), (0, 0))); solid = cv2.medianBlur(np.pad(solid, pd).astype(np.uint8), 7) > 0; at = (at[0] - pd, at[1] - pd)
            n_ = max(1, int(round(0.028 * fr[2]))); core = ndimage_erode(solid, n_); el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n_ + 1, 2 * n_ + 1))
            ring = (cv2.dilate(solid.astype(np.uint8), el) > 0) & ~core; v[ring] = (20, 26, 38); solid = solid | ring      # one even ink line, the rig's weight
            col = cv2.GaussianBlur(cv2.medianBlur(v.clip(0, 255).astype(np.uint8), 5), (0, 0), 0.9)
            al = cv2.GaussianBlur((solid * 255).astype(np.uint8), (0, 0), 1.2); crop = np.dstack([col, al])
        key = "%s_%s_%s" % (who, name, side)
        cv2.imwrite(os.path.join(OUT, key + ".png"), crop); bank[key] = dict(at=at, p=fr[0], d=fr[1], w=fr[2]); print(key, crop.shape, [round(v) for v in fr[0]], round(fr[2], 1))
    for name, (pid, pose, sides) in DON.items():
        m = P[pid]; an = m["anchor"]; cx, cy, z = m["cam"]; a = cv2.imread(os.path.join(RV, pid + "_cut.png"), -1)
        mat = (2 * z, 0, 0, 2 * z, 540 - 2 * z * cx, 960 - 2 * z * cy)

        def dr(k):
            c = k.c; c.translate(an["x"], an["feet"]); c.rotate(an.get("lean") or 0.0); c.translate(-an["x"], -an["feet"])
            sb.don(k, an["x"], an["feet"], an["s"], pose, "neutral")
        f = _frames(dr, 1080, 1920, mat)
        for sd_ in sides:
            put("don", name, sd_, a, f["LR".index(sd_)])
    a = cv2.imread(os.path.join(CTM, "client_hands_cut.png"), -1)
    f = _frames(lambda k: co.client(k, 560, 1990, 2.9, "open"), 1080, 1920, (1, 0, 0, 1, 0, 0)); put("repair", "rest", "L", a, f[0])
    a = cv2.imread(os.path.join(CTM, "sofia_hands_cut.png"), -1)
    f = _frames(lambda k: sd.sofia(k, 540, 2050, 4.0, "stand", tablet_kind="none"), 1080, 1920, (1, 0, 0, 1, 0, 0))
    print("sofia frames", len(f))
    for i, s_ in enumerate("LR"):
        if len(f) > i:
            put("sofia", "rest", s_, a, f[i])
    U = 4; sh = cv2.imread(os.path.join(LIB, "pam_gemini/library_v1/pam_library_D_basic.png")); q = sh.shape[0] / 2048.0 * U
    sh = cv2.resize(sh, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC)
    for name, (i, pose, sides) in PAM.items():
        x, y = (i % 4) * 512 + 256, (i // 4) * 512 + 512 + 170
        f = _frames(lambda k: pm.pam(k, x, y, 2.05, pose=pose), 8, 8, (q, 0, 0, q, 0, 0))
        for s_ in sides:
            fr = f["LR".index(s_)]; w = fr[2]; x0, y0 = [int(max(0, v - 2.6 * w)) for v in fr[0]]; b = sh[y0:y0 + int(5.2 * w), x0:x0 + int(5.2 * w)].astype(int)
            put("pam", name, s_, _key(b, x0, y0, sh.shape, name), fr)
    json.dump(bank, open(os.path.join(OUT, "bank.json"), "w"), indent=1)


class _Off(np.ndarray):
    pass


def _key(b, x0, y0, shape, name):
    """Pam's hand out of her library cell: skin (and the mug's white) with the ink round it; full-size RGBA"""
    import cv2
    from scipy import ndimage
    skin = np.array([150, 215, 250])                         # BGR
    m = (np.abs(b - np.median(b[(b[..., 2] > 225) & (b[..., 0] < 190) & (b[..., 1] > 180)], 0)).max(2) < 34)
    if name == "mug":
        m |= b.min(2) > 226
    lab, n = ndimage.label(ndimage.binary_closing(m, iterations=3)); c = np.array(b.shape[:2]) / 2.0
    big = [i for i in range(1, n + 1) if (lab == i).sum() > 400]
    keep = np.zeros(m.shape, bool)
    for i in big:
        ys, xs = np.nonzero(lab == i)
        if np.hypot(xs - c[1], ys - c[0]).min() < 0.45 * c[0]:
            keep |= lab == i
    keep = ndimage.binary_fill_holes(ndimage.binary_closing(keep, iterations=6))
    out = ndimage.binary_dilation(keep, iterations=9) & ((b.max(2) < 120) | keep)
    al = cv2.GaussianBlur((ndimage.binary_opening(out, iterations=2) * 255).astype(np.uint8), (0, 0), 1.6)
    lum = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 2.0).mean(2); sk = np.median(b[(b[..., 2] > 225) & (b[..., 0] < 190) & (b[..., 1] > 180)], 0)
    t_ = np.clip((lum - 128) / 34.0, 0, 1)[..., None]; b = np.array([20, 26, 38]) * (1 - t_) + sk * t_      # a small cell drawn big: flat skin, crisp ink
    r = np.zeros((shape[0], shape[1], 4), np.uint8); r[y0:y0 + b.shape[0], x0:x0 + b.shape[1], :3] = b.clip(0, 255); r[y0:y0 + b.shape[0], x0:x0 + b.shape[1], 3] = al
    return r


# ---- in the film
def lay(k, who, name, hx, hy, w, d, arm):
    side = "L" if arm < 0 else "R"; key = "%s_%s_%s" % (who, name, side); flip = key not in _BANK
    if flip:
        key = "%s_%s_%s" % (who, name, "R" if side == "L" else "L")
    e = _BANK[key]
    if key not in _SF:
        _SF[key] = cairo.ImageSurface.create_from_png(os.path.join(OUT, e.get("file", key) + ".png"))
    c = k.c; L = math.hypot(*d); a1 = math.atan2(d[1], d[0]); a0 = math.atan2(e["d"][1], e["d"][0]); q = w / e["w"] * SIZE.get(who, 1.0)
    m = c.get_matrix(); mir = m.xx * m.yy - m.xy * m.yx < 0
    c.save(); c.translate(hx, hy); c.rotate(a1); c.translate(FWD.get((who, name), FWD.get(who, 0.0)) * w, 0)
    if flip:
        c.scale(1, -1)
    c.scale(q, q); c.rotate(-a0); c.translate(e["at"][0] - e["p"][0], e["at"][1] - e["p"][1])
    c.set_source_surface(_SF[key], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


SIZE = {}
FWD = {"pam": 1.65, ("pam", "mug"): 0.75}                                        # hand widths along the forearm: her film rig's sleeve runs to the hand's point
CASE_DY = [38]
FORCE = {}                                                  # (shot, who, shape) -> paint; set by the shot
SHOT = [None]


def install():
    import dh_cast as dc
    import dh_scenes as ds
    if getattr(hp.draw, "_gem", False):
        return
    _BANK.update(json.load(open(os.path.join(OUT, "bank.json"))))
    draw0 = hp.draw

    def draw(k, g, hx, hy, w, skin, d, arm):
        key = (round(hx, 1), round(hy, 1), round(w, 1)); who = WHO[0] or _AT.get(key)
        if WHO[0]:
            _AT[key] = who
        name = FORCE.get((SHOT[0], who, g)) or USE.get(who, {}).get(g)
        if name is None:
            if who != "mom":
                MISSING[(SHOT[0], who, g)] = MISSING.get((SHOT[0], who, g), 0) + 1
            return draw0(k, g, hx, hy, w, skin, d, arm)
        lay(k, who, name, hx, hy, w, d, arm)
    draw._gem = True; hp.draw = draw

    def tag(mod, fn, who):
        f = getattr(mod, fn)

        def g(*a, **kw):
            keep = WHO[0]; WHO[0] = who
            try:
                case = who == "repair" and kw.get("case", True) and kit.HAND[0]
                if case:
                    kw["case"] = False
                r = f(*a, **kw)
                if case:                                    # the handle at his fingers, not at his wrist; the fingers over it
                    s_ = a[3] if len(a) > 3 else kw.get("s", 1.0); hx, hy = r["hands"][0]
                    dc.tool_case(a[0], hx, hy + CASE_DY[0] * s_, s_, 1710); hp.redraw_at(a[0], hx, hy)
                return r
            finally:
                WHO[0] = keep
        for at in ("_real", "_mh", "_mf"):
            if hasattr(f, at):
                setattr(g, at, getattr(f, at))
        setattr(mod, fn, g)
    tag(ds.sb, "don", "don"); tag(dc, "repairman", "repair"); tag(ds.pb, "pam", "pam"); tag(ds.scs, "sofia", "sofia"); tag(ds.sb.mfs, "mom", "mom"); tag(dc, "father", "father")


if __name__ == "__main__":
    build()
