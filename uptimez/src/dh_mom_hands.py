"""DADDY'S HOME: Mom's hands and poses (22 Dec, Tomas: "nuimk mamos kamuoliukus ir uzdek jai normalias rankas, gal kokia
poza"). mom_bc draws a ball over the hand the arm already has: off (one hand per wrist). Her free hands are the painted
ones of her library (canon: uptimez pic_hands/mom_gemini/library_v1/cuts); a hand that holds a thing stays the canon row.
  SHOTS   shot -> dict(pose=..., L=cut, R=cut, two=(cut, x, y)): the pose in place of the film's, the painted hand per side
  use(sid) before each drawing; an unlisted shot only loses the ball."""
import json
import math
import os

import cairo

import dh_props as dp
import dh_scenes as ds
import hands_ps as hp
import kit
import mom_bc as mb
import mom_on as mo

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "daddys-home", "mom_hands")
BT, SH_X, WAIST = mo.BT, mo.SH_X, mo.SASH
PX = 4.33                                                   # px of the work frame (the shot at hi 4, zoom 2) per body unit
# cut: (scale of its paint, wrist x, wrist y in its px, the way the hand runs from the wrist: degrees, 0 = down, 90 = right)
CUTS = {"rest": (1.2, 88, 34, 0), "up": (1.26, 118, 246, 180), "point": (1.2, 98, 292, 180), "thumb": (1.32, 100, 288, 180), "open": (1.19, 222, 160, -80)}
FILE = {("rest", "L"): "rest_L", ("up", "L"): "hands_up_L", ("up", "R"): "hands_up_R", ("point", "R"): "point_up_R",
        ("thumb", "L"): "thumbs_up_L", ("thumb", "R"): "thumbs_up_R", ("open", "L"): "open_arms_L", ("open", "R"): "open_arms_R"}
TWO = {"heart": ("hands_heart", 1.23, (24, 160), (345, 160)), "clap": ("clap", 1.40, (34, 262), (292, 270))}
REST = (-10, 4, 10, -4)
SHOTS = {}
CUR = [None]
SPEC = [None]
_S = {}
HANDS = []
LIFT = (2, 22)


LAID = {}


def again(k, side="R"):
    """her painted hand once more, over what the film drew on it (8.2''': the tissue)"""
    if side in LAID:
        m, a = LAID[side]; k.c.save(); k.c.set_matrix(m); lay(k, *a); k.c.restore()


def _thick(p, n=3):
    """loop 2: her painted lines as heavy as her jacket's"""
    import cv2
    import numpy as np
    a = cv2.imread(p, -1); q = np.pad(a, ((0, 0), (0, 0), (0, 0))); al = q[..., 3:] / 255.0; ink = np.array([20, 26, 38.0]); rgb = (q[..., :3] * al + ink * (1 - al)).astype(np.uint8)
    el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1, 2 * n + 1)); rgb = cv2.erode(rgb, el); al = al[..., :]; pre = np.dstack([(rgb * al).astype(np.uint8), q[..., 3]]).copy()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); np.ndarray((a.shape[0], s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :a.shape[1]] = pre; s.mark_dirty(); return s


THICK = [False]
TOWEL = [None]


def _png(n):
    if n not in _S:
        p = os.path.join(DIR, "mom_%s_cut.png" % n); _S[n] = _thick(p) if THICK[0] and not n.startswith("e_") else cairo.ImageSurface.create_from_png(p)
    return _S[n]


def _paint(c, s):
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


def lay(k, name, side, x, y, dirv):
    """the painted hand, its wrist at (x, y) in body units, running along dirv; a side without its own cut is the mirror"""
    sc, wx, wy, nat = CUTS[name]
    f, flip = FILE.get((name, side)), False
    if f is None:
        f, flip = FILE[(name, "L" if side == "R" else "R")], True
    s = _png(f); W = s.get_width(); c = k.c
    if side == "R" and not flip and (name, "L") in FILE:     # its own right-hand cut: the anchor is the left one's mirror
        wx, nat = W - wx, -nat
    ang = math.degrees(math.atan2(dirv[0], dirv[1]))
    if flip:
        nat = -nat
    c.save(); c.translate(x, y); c.rotate(-math.radians(ang - nat)); q = 1 / (sc * PX); c.scale(-q if flip else q, q); c.translate(-wx, -wy)
    _paint(c, s); c.restore()


def two_at(name, x, y):
    """a two-hand cut centred at (x, y): its wrists in body units"""
    f, sc, a, b = TWO[name]; s = _png(f); q = 1 / (sc * PX); W, H = s.get_width(), s.get_height()
    return [(x + (p[0] - W / 2) * q, y + (p[1] - H / 2) * q) for p in (a, b)], (s, q)


def use(sid):
    CUR[0] = sid; SPEC[0] = SHOTS.get(sid)


def install():
    mom0 = ds.sb.mfs.mom
    if getattr(mom0, "_mh", False):
        return
    g = ds.sb.mfs._body.__globals__

    def mom(k, x, feet, s=1.0, pose="bag", *a, **kw):
        if CUR[0] in OWN:                                   # a shot with its own hands (8.2'': dh_two_loops.s6_thumb)
            return mom0(k, x, feet, s, pose, *a, **kw)
        sp = SPEC[0] or {}; p = sp.get("pose"); p = p(k) if callable(p) else p
        if p is None and sp.get("two"):
            (l, r), _ = two_at(*sp["two"]); p = mo.ik(-1, *l) + mo.ik(1, *r)
        name0 = mb.TUPLE_NAME[0]
        if sp.get("Rarm"):                                  # the film's pose, only her screen-right arm changed
            p = tuple(g["POSES"][pose] if isinstance(pose, str) else pose)[:2] + sp["Rarm"]
        if sp.get("Larm"):
            p = sp["Larm"] + tuple(g["POSES"][pose] if isinstance(pose, str) else pose)[2:]
        if p is not None:
            pose = p; kw["bag"] = False
        if p is not None or sp.get("free"):
            mb.TUPLE_NAME[0] = sp.get("name", "free")    # not "wipe": no cloth, no scrub marks
        hand0, arm0, cut0, held = g["_hand"], kit.arm, g["cut"], []; laid = {}

        def cloth(k_, pts, fill, *z, **zz):                 # the cloth comes out past the hand that is drawn over it
            if fill == mb.TISSUE and len(held) == 2 and TOWEL[0]:
                return TOWEL[0](k_, sum(p_[0] for p_ in pts) / len(pts) + 7, sum(p_[1] for p_ in pts) / len(pts) + 1, 1.25, 0.15)
            if fill == mb.TISSUE and len(held) == 2:
                hx, hy = held[1]; g_ = (2.5, 2.1) if sp.get("over") and CUR[0] in ("4.1", "4.1 rest", "4.3") else (1.5, 1.35)      # the painted hand is bigger than the coded one
                pts = [(hx + (x_ - hx) * g_[0] + 3, hy + (y_ - hy) * g_[1]) for x_, y_ in pts]
            return cut0(k_, pts, fill, *z, **zz)

        def ball(k_, hx, hy, seed):
            held.append((hx, hy))
            if len(held) > 2:                               # the cloth's hand: the canon hand once more, over the cloth
                if sp.get("over") and laid.get("R"):          # loop 2: her painted hand once more, over the cloth
                    lay(k_, *laid["R"])
                    if sp.get("tongue"):
                        return
                    k_.c.new_path(); k_.c.rectangle(0, 0, 0, 0); k_.c.clip()      # and nothing after it: the film's scrub marks went over the hand
                else:
                    hp.redraw_at(k_, *_near(held, hx, hy))

        def arm(k_, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
            side = "L" if sx < 0 else "R"; cut = sp.get(side); cut = None if cut == "rest" and abs(a1 + a2) > 25 else cut; two = sp.get("two")
            if not cut and not two:
                return arm0(k_, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
            h0 = kit.HAND[0]; kit.HAND[0] = _skip
            try:
                hx, hy = arm0(k_, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
            finally:
                kit.HAND[0] = h0
            if cut:
                t = math.radians(a1 + a2); laid[side] = (cut, side, hx, hy, (math.sin(t), math.cos(t))); lay(k_, *laid[side]); LAID[side] = (k_.c.get_matrix(), laid[side])
            elif side == "R":
                _, (su, q) = two_at(*two); c = k_.c
                if sp.get("cloth"):                          # loop 2: the cloth hangs out of her folded hands
                    x_, y_ = two[1] + 6, two[2] + 8; TOWEL[0](k_, x_ + 1, y_ + 12, 1.0, 0.1) if TOWEL[0] else kit.cut(k_, [(x_ - 14, y_ - 4), (x_ + 12, y_ - 6), (x_ + 19, y_ + 17), (x_ + 3, y_ + 27), (x_ - 17, y_ + 20)], mb.TISSUE, shadow=False, lw=2)
                c.save(); c.translate(two[1], two[2]); c.scale(q, q); c.translate(-su.get_width() / 2, -su.get_height() / 2); _paint(c, su); c.restore()
            return hx, hy
        g["_hand"], kit.arm, g["cut"] = ball, arm, cloth
        try:
            out = mom0(k, x, feet, s, pose, *a, **kw)
            HANDS[:] = out["hands"]
            return out
        finally:
            g["_hand"], kit.arm, g["cut"] = hand0, arm0, cut0; mb.TUPLE_NAME[0] = name0
    mom._mh = True
    ds.sb.mfs.mom = mom
    wf = dp.wet_filter

    def wet_filter(k, x, y, s=1.0, *a, **kw):
        """the wet filter in her hand: brought to the hand (8.2: it hung above it), her fingers once more over it"""
        side = {"8.2": 1, "8.2'": 0}.get(CUR[0])
        if side is None or not HANDS:
            return wf(k, x, y, s, *a, **kw)
        if side:
            u = max(0.0, min(1.0, (0.80 - s) / 0.14)); x += LIFT[0] * u; y += LIFT[1] * u
        r = wf(k, x, y, s, *a, **kw)
        hp.redraw_at(k, *HANDS[side])
        return r
    dp.wet_filter = wet_filter
    scrub0 = ds.s6_scrub

    def s6_scrub(k, o):                                     # 8.2''': its cloth is drawn over her hand: the hand once more, on it
        r = scrub0(k, o)
        if HANDS and CUR[0] == "8.2'''":
            hp.redraw_at(k, *HANDS[1])
        return r
    ds.s6_scrub = s6_scrub


def _skip(*a, **kw):
    hp._N[0] += 1                                           # the canon's left/right count goes on: the other hand keeps its own row


def _near(held, hx, hy):
    return min(held[:2], key=lambda q: abs(q[0] - hx) + abs(q[1] - hy))


OWN = {"8.2''"}
SHOTS.update({
    "4.1": dict(L="rest"), "4.3": dict(L="rest"),
    "5.2": dict(two=("clap", 0, BT + 62)),                  # they snap into line: she greets the visitor
    "7.1a'": dict(two=("heart", 0, BT + 56)),               # the bang: both hands to her heart
    "7.2b": dict(pose=REST[:2] + mb._ik_low(1, 86, BT + 8), L="rest", R="point"),   # "there it goes"
    "8.2": dict(L="rest"), "8.2'''": dict(L="rest"), "8.3": dict(L="rest", free=True),
    "8.4b": dict(Rarm=(10, -4), R="rest"),
    "9.1r": dict(L="rest", R="rest"),
    "11.3": dict(pose=mo.ik(-1, -62, WAIST + 2) + mo.ik(1, 62, WAIST + 2)),
})


def no_filter():
    """loop 2: the filter never fell, so her other hand hangs in 8.2' too"""
    P = ds.sb.mfs._body.__globals__["POSES"]; P["lick"] = REST[:2] + tuple(P["lick"][2:])
    THICK[0] = True; _S.clear(); SHOTS["8.2'"] = dict(L="rest", R="thumb")
    CUTS["pat"] = CUTS["rest"]; FILE[("pat", "L")] = "rest_L"; CUTS["fist"] = (1.2, 42, 38, 45); FILE[("fist", "L")] = "fists_hips_L"; FILE[("fist", "R")] = "fists_hips_R"
    SHOTS["4.1 rest"] = dict(L="rest", R="pat", over=True)
    SHOTS.update({"4.1": dict(L="point", R="pat", over=True), "4.1'": dict(L="pat", R="pat", over=True), "4.2": dict(L="pat", R="pat", over=True), "4.3": dict(L="rest", R="pat", over=True),
                  "8.2'''": dict(L="rest", R="pat", over=True), "8.3": dict(L="rest", R="fist", free=True), "8.4b": dict(Rarm=(10, -4), L="pat", R="rest")})
