"""DADDY'S HOME loop 1, v8 (Tomas, 23 Dec: "reikia judinti ir kitu zmoniu lupas"; "0:27 kazkas blogai su rankomis"):
  the mouths of Father, the repairman and (v9: "roboto burna irgi turi judeti") the robot (docs/rules-lipsync.md: the Day One shapes, each line's own sounds over the take's voiced span)
  the repairman's closed fist (his Gemini hand from the brush insert) wherever he holds a thing: the case, the brush, the invoice.
      hands table: "gripping" -> the painted fist; the thing first, then the fingers over it; a sheet goes between fingers and thumb"""
import math
import os

import cairo
import cv2
import numpy as np

import hands_ps as hp
import iwry_mouths as im
import kit
from kit import Ctx

VOW = set("AEOU")
# (take, [(from, to, sounds)]) in the take's own seconds: the spans are where it is voiced
LINES = {"0.3": ("0.3", [(0.10, 0.78, "COCE")]), "0.5a": ("0.5", [(0.0, 1.08, "MAMECOEC"), (1.22, 1.68, "FUCC")]), "0.7a": ("0.7", [(0.08, 0.80, "CUCE")]),
         "5.1": ("5.2", [(0.0, 0.70, "AMCECU"), (0.70, 1.00, "ECM"), (1.00, 1.62, "ECMECE")]), "7.4": ("7.4", [(0.0, 0.32, "OCC"), (0.33, 0.70, "CEU")]),
         "7.6": ("7.6", [(0.0, 0.09, "C"), (0.16, 0.60, "OFE"), (0.62, 1.10, "MUCE")])}
CODE = [None]


def code(sid, sc, tt):
    """the mouth of this drawing: the sound that fills most of it; m, b, p and f, v win a tie"""
    if sid not in LINES:
        return None
    key, spans = LINES[sid]; a = tt - sc.AT[key]; best = None
    for t0, t1, seq in spans:
        w = np.array([1.6 if q in VOW else 1.0 for q in seq]); e = t0 + np.concatenate([[0], np.cumsum(w / w.sum())]) * (t1 - t0)
        for q, b, d in zip(seq, e[:-1], e[1:]):
            o = min(d, a + 1 / 12.0) - max(b, a); o += 0.012 if q in "MF" else 0
            if o > 0.018 and (best is None or o > best[0]):
                best = (o, q)
    return best[1] if best else None


def father_mouth(k, z, jolt=0.0):
    """over the level line of dh_props.booth (240..300, 84): a small mouth on a big jaw, he barely opens it"""
    if not CODE[0] or CODE[0] == "M":
        return
    import dh_cast as dc
    c = k.c; c.save(); c.translate(270, 430 + jolt); c.scale(z, z); c.translate(-270, -430); c.translate(270, 84); c.scale(2.5, 1.35)
    c.set_source_rgb(*dc.SKIN_F); c.rectangle(-14, -3.2, 28, 6.4); c.fill(); im.mouth(k, 0, 0, CODE[0], dc.SKIN_F, erase=(1, 1), seed=7700); c.restore()


BOT = [0.0]                                                  # the robot's mouth in this drawing: 0 is its smile, else the canon's open box


def bot_talk(sid, sc, tt):
    """the canon robot's own talking mouth (waiter_kit.screen_face): the box is as tall as the voice is loud, the smile is back in the gaps"""
    a = np.abs(np.asarray(sc.WAV[sid], float)); sr = len(a) / BOT_LEN(sc, sid); i0 = int((tt - sc.AT[sid]) * sr); w = a[max(i0, 0):max(i0 + int(sr / 12), 0)]
    if len(w) < sr / 60:
        return 0.0
    n = int(sr / 25); top = max(np.sqrt((a[j:j + n] ** 2).mean()) for j in range(0, len(a) - n, n)); q = np.sqrt((w ** 2).mean()) / top
    return 0.0 if q < 0.14 else 0.2 if q < 0.36 else 0.6 if q < 0.66 else 1.0


def BOT_LEN(sc, sid):
    import dh_anim
    return len(sc.WAV[sid]) / float(dh_anim.SR)


# ---- the fist
FIST = dict(p=(520, 250), d=(-1.0, 0.0), w=400.0, at=(0, 0))
WRIST = 772                                                  # px: the painted sleeve is cut off here, the rig's own sleeve takes over
LAID = []


def load(GH, tool_png):
    a = cv2.imread(tool_png, -1)[:, :WRIST].astype(np.float32); h, w = a.shape[:2]; al = a[..., 3:] / 255
    def surf(m):
        b = np.dstack([a[..., :3] * al * m[..., None], a[..., 3] * m]).round().astype(np.uint8).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, w, h); KEEP.append(b); return s
    one = np.ones((h, w), np.float32); t = np.zeros((h, w), np.uint8); cv2.fillPoly(t, [np.int32([(0, 0), (WRIST, 0), (WRIST, 300), (470, 262), (352, 168), (262, 164), (150, 196), (40, 196)])], 1)
    for name, m in (("fist", one), ("thumb", cv2.GaussianBlur(t.astype(np.float32), (0, 0), 0.8))):
        GH._BANK["repair_%s_L" % name] = dict(FIST); GH._SF["repair_%s_L" % name] = surf(m)


KEEP = []


def setup(V):
    import dh_cast as dc
    L, F, FX = V.L, V.F, V.FX; GH = L.GH; O, MX, MB = L.O, L.MX, L.MB; dq = L.dq; GS = L.dl.GS; load(GH, os.path.join(GH.OUT, "repair_tool.png"))
    (cx, cy, _z), what = O.CAMS["G"]; O.CAMS["G"] = ((807, cy, 1.79), what)      # his other hand is whole in the frame, not a scrap at its edge
    lay0 = GH.lay

    def lay(k, who, name, hx, hy, w, d, arm):
        if who == "repair" and name in ("fist", "thumb"):
            LAID[:] = [(hx, hy, w, d, arm, k.c.get_matrix())]
        return lay0(k, who, name, hx, hy, w, d, arm)
    GH.lay = lay
    for s_ in ("7.1a", "7.1c", "7.6"):
        GH.FORCE[(s_, "repair", "grab")] = "fist"
    # mouths
    hv = dc._heavy

    def heavy(k, x, feet, s, kind, pose, look, seed, flip, mouth, case):
        if kind == "repair" and GH.SHOT[0] in ("7.1a", "7.1c", "7.4", "7.6"):
            pose = tuple(SIDE) + tuple(pose[2:])             # the idle arm hangs closer, or the frame cuts its hand
        return hv(k, x, feet, s, kind, pose, look, seed, flip, CODE[0] if kind == "repair" and CODE[0] else mouth, case)
    dc._heavy = heavy; import robot_mf as rm; rs = rm.screen
    rm.screen = lambda k, state, look=(0, 0), talk=0.0, side=1, seed=0, t=0.0: rs(k, state, look, BOT[0] or talk, side, seed, t)
    BS = {"6.2": F.MODS[4].sc, "7.3b": F.MODS[5].sc}; fr, ins, bo = L.frame, F.insert, V.FX.A.d_booth; SC = {"5.1": F.MODS[4].sc, "7.4": F.MODS[5].sc, "7.6": F.MODS[5].sc}

    def frame(sid, i, *a, **k):
        CODE[0] = code(sid, SC[sid], L.T0(sid) + i / 12.0) if sid in SC else None; BOT[0] = bot_talk(sid, BS[sid], L.T0(sid) + i / 12.0) if sid in BS else 0.0
        try:
            return fr(sid, i, *a, **k)
        finally:
            CODE[0] = None; BOT[0] = 0.0

    def insert(n, sid, i, hi):
        CODE[0] = code(sid, F.MODS[1].V7, i / 12.0) if n == 1 else None
        try:
            return ins(n, sid, i, hi)
        finally:
            CODE[0] = None

    def booth(t, tap=0.0, down=False, jolt=0.0, turn=None):
        f = bo(t, tap, down, jolt, turn); tz = t if FX.LEAN[0] is None else FX.LEAN[0]

        def g(k, c):
            f(k, c); father_mouth(k, 1.0 + 0.035 * FX.A.ease(tz / 1.6), jolt)
        return g
    L.frame, F.insert, FX.A.d_booth = frame, insert, booth

    # hands: the thing held is drawn along his forearm, then his fingers over it
    def fig(k, x, f, pose, look, lay_again=True):
        hp.reset("relax", "grab"); dc.repairman(k, x, f, GS, pose=pose, case=False, look=look, flip=True); L._sticker(k, x, f)

    def spot(x, f, pose):
        """where his fist will be: (the grip, the way the forearm points, a hand's width), office units"""
        hp.reset("relax", "grab"); k = Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0); LAID[:] = []; dc.repairman(k, x, f, GS, pose=pose, case=False, flip=True)
        hx, hy, w, d, _arm, m = LAID[0]; p = m.transform_point(hx, hy); v = m.transform_distance(*d); n = math.hypot(*v); return p, (v[0] / n, v[1] / n), w * n

    def again(k, name="fist"):
        hx, hy, w, d, arm, m = LAID[0]; c = k.c; c.save(); c.set_matrix(m); lay0(k, "repair", name, hx, hy, w, d, arm); c.restore()

    def r_brush(k, box, t, tt, n):
        x, f = L.RX, L.RF; pose = L._arm(*BRUSH, x, f); (px, py), (dx, dy), w = spot(x, f, pose); fig(k, x, f, pose, (0.6, 0.1))
        c = k.c; c.save(); c.translate(px + dx * w * 0.62, py + dy * w * 0.62); c.rotate(math.atan2(dy, dx)); c.translate(0, -w * 0.02); dc.brush(k, 9, 0, 1.0, 0.0); c.restore(); again(k)

    def r_bang(k, box, t, tt, n):
        i = L.V5.idx(t); cy = MB + CASE[3] + L.V5.seq(t, [-12, -5, 3, -1, 0]); cx = CASE[0]; x, f = L.RX, L.RF; pose = L._arm(cx + CASE[1], cy + CASE[2], x, f)
        fig(k, x, f, pose, (1, 0.2)); dc.tool_case(k, cx, cy - 22, 0.56); again(k)
        if i in (2, 3):
            L.ds._lines(k, [(cx - 34, cy + 4, cx - 45, cy - 2), (cx - 34, cy + 13, cx - 47, cy + 13)])

    def r_inv(k, box, t, tt, n):
        dx_ = L.V5.seq(t, [22, 7, -3, 0]); bob = -2 if (L.A5.sc.speaking("7.6", tt) and n % 2) else 0; x, f = L.RX + dx_, L.RF + bob; s_ = GS
        pose = L._arm(INV[0] + dx_, INV[1] + bob, x, f); (px, py), (dx, dy), w = spot(x, f, pose); fig(k, x, f, pose, (1, 0)); c = k.c
        c.save(); c.translate(px + dx * w * 0.32, py + dy * w * 0.32); c.rotate(-0.08); c.scale(1.5 * s_, 1.5 * s_); c.translate(-32, INV[2]); L._off(c, -34, -46, 34, 46)
        kit.rect(k, -32, -44, 64, 88, (0.99, 0.98, 0.94), 3240, lw=2); kit.text(k, "INVOICE", 0, -28, 9, kit.INK); kit.text(k, "$80", -8, 8, 27, (0.80, 0.12, 0.12)); c.restore(); again(k, "thumb")
    L.OVER.update({"7.1a": r_bang, "7.1c": r_brush, "7.6": r_inv})


SIDE = [4, 6]
BRUSH = (858, 318)
CASE = (816, 6, -25, -16)                                    # on the table, not in front of it: x; his grip from it; its foot
INV = (838, 366, -3)
