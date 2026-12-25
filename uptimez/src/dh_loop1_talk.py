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
        if who == "repair" and BW_.HIDE[0]:
            return None
        if who == "repair" and name == "rest" and BW_.DEG[0]:
            BW_.REST.append(((who, name, hx, hy, w, d, arm), k.c.get_matrix()))
        if who == "repair" and name in ("fist", "thumb"):
            LAID[:] = [(hx, hy, w, d, arm, k.c.get_matrix())]
        return lay0(k, who, name, hx, hy, w, d, arm)
    GH.lay = lay; import dh_loop1_bow as BW_; BW_.LAY[0] = lay0
    for s_ in ("7.1a", "7.1c", "7.6"):
        GH.FORCE[(s_, "repair", "grab")] = "fist"
    # mouths
    import dh_loop1_bow as BW_
    hv = dc._heavy

    def heavy(k, x, feet, s, kind, pose, look, seed, flip, mouth, case):
        if kind == "repair" and GH.SHOT[0] in ("7.1a", "7.1c", "7.4", "7.6"):
            pose = (SIDE[0] - 0.3 * max(BW_.DEG[0], 0), SIDE[1]) + tuple(pose[2:])             # the idle arm hangs closer, or the frame cuts its hand
        return hv(k, x, feet, s, kind, pose, look, seed, flip, CODE[0] if kind == "repair" and CODE[0] else mouth, case)
    dc._heavy = heavy; import robot_mf as rm; rs = rm.screen
    rm.screen = lambda k, state, look=(0, 0), talk=0.0, side=1, seed=0, t=0.0: rs(k, state, look, BOT[0] or talk, side, seed, t)
    BS = {"6.2": F.MODS[4].sc, "7.3b": F.MODS[5].sc}; fr, ins, bo = L.frame, F.insert, V.FX.A.d_booth; SC = {"5.1": F.MODS[4].sc, "7.4": F.MODS[5].sc, "7.6": F.MODS[5].sc}

    def frame(sid, i, *a, **k):
        CODE[0] = code(sid, SC[sid], L.T0(sid) + i / 12.0) if sid in SC else None; HIT[0] = i / 12.0; BOT[0] = bot_talk(sid, BS[sid], L.T0(sid) + i / 12.0) if sid in BS else 0.0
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

    # hands: the thing held is drawn along his forearm, then his fingers over it; v10: the body bows with the work (dh_loop1_bow)
    import dh_loop1_bow as BW
    co = dc.co; lb = dc.limb

    def limb(k, sx, sy, a1, a2, ln1, ln2, w1, w2, col1, col2, skin, hand_r, seed, **kw):
        if not BW.ROUND[0] or kw or not kit.HAND[0]:
            return lb(k, sx, sy, a1, a2, ln1, ln2, w1, w2, col1, col2, skin, hand_r, seed, **kw)
        d1, d2 = dc._d(a1), dc._d(a1 + a2); ex, ey = sx + d1[0] * ln1, sy + d1[1] * ln1; hx, hy = ex + d2[0] * ln2, ey + d2[1] * ln2
        BW.sleeve(k, sx, sy, ex, ey, hx, hy, w1, w2 * 0.86, col1, 2); kit.HAND[0](k, hx, hy, hand_r / 0.6 * 0.8, skin, seed, d2, 1 if a2 >= 0 else -1)
        return hx, hy
    dc.limb = limb

    def body(k, x, f, pose, look):
        hp.reset("relax", "grab"); dc.repairman(k, x, f, GS, pose=pose, case=False, look=look, flip=True); L._sticker(k, x, f)

    def aim(px, py, x, f):
        return L._arm(*BW.back(px, py, x, f, GS, co), x, f)

    def spot(x, f, pose):
        """where his fist will be in the body's own frame: (the grip, the way the forearm points, a hand's width), office units"""
        hp.reset("relax", "grab"); k = Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0); LAID[:] = []; dc.repairman(k, x, f, GS, pose=pose, case=False, flip=True)
        hx, hy, w, d, _arm, m = LAID[0]; p = m.transform_point(hx, hy); v = m.transform_distance(*d); n = math.hypot(*v); return p, (v[0] / n, v[1] / n), w * n

    def again(k, name="fist"):
        hx, hy, w, d, arm, m = LAID[0]; c = k.c; c.save(); c.set_matrix(m); lay0(k, "repair", name, hx, hy, w, d, arm); c.restore()

    def bow(fn):
        def g(k, box, t, tt, n):
            i = L.V5.idx(t); BW.DEG[0] = BW.deg(GH.SHOT[0], i); BW.ROUND[0] = True
            try:
                fn(k, i, tt, n)
            finally:
                BW.DEG[0] = 0.0; BW.ROUND[0] = False
        return g

    def r_brush(k, i, tt, n):
        x, f = L.RX, L.RF; bx, by = BRUSH; j = min(i, len(DAB) - 1); pose = aim(bx + DAB[j][0], by + DAB[j][1], x, f); (px, py), (dx, dy), w = spot(x, f, pose)

        def draw(k):
            body(k, x, f, pose, (0.9, 0.1)); c = k.c; c.save(); c.translate(px + dx * w * 0.62, py + dy * w * 0.62); c.rotate(math.atan2(dy, dx)); c.translate(0, -w * 0.02)
            dc.brush(k, 9, 0, 1.0, 0.0); c.restore(); again(k)
        BW.bowed(k, x, f, GS, co, draw)

    def r_bang(k, i, tt, n):
        dx_, dy_ = SLAM[min(i, len(SLAM) - 1)]; cx, cy = CASE[0] + dx_, MB + CASE[3] + dy_; x, f = L.RX, L.RF; pose = aim(cx + CASE[1], cy + CASE[2], x, f)
        BW.bowed(k, x, f, GS, co, lambda k: body(k, x, f, pose, (1, 0.2))); dc.tool_case(k, cx, cy - 22, 0.56); again(k)
        if i in (2, 3):
            L.ds._lines(k, [(cx - 34, cy + 4, cx - 45, cy - 2), (cx - 34, cy + 13, cx - 47, cy + 13)])

    def r_clear(k, i, tt, n):
        x, f = L.RX, L.RF
        BW.bowed(k, x, f, GS, co, lambda k: (hp.reset("relax", "relax"), dc.repairman(k, x, f, GS, look=(0.6, 0), case=False, flip=True), L._sticker(k, x, f)))

    def r_inv(k, i, tt, n):
        dx_, (ox, oy) = STEP[min(i, len(STEP) - 1)], HAND_OUT[min(i, len(HAND_OUT) - 1)]; x, f = L.RX + dx_, L.RF; s_ = GS
        pose = aim(INV[0] + dx_ + ox, INV[1] + oy, x, f); (px, py), (dx, dy), w = spot(x, f, pose)

        def draw(k):
            body(k, x, f, pose, (1, 0)); c = k.c
            c.save(); c.translate(px + dx * w * 0.32, py + dy * w * 0.32); c.rotate(math.radians(BW.DEG[0]) - 0.08); c.scale(1.5 * s_, 1.5 * s_); c.translate(-32, INV[2]); L._off(c, -34, -46, 34, 46)
            kit.rect(k, -32, -44, 64, 88, (0.99, 0.98, 0.94), 3240, lw=2); kit.text(k, "INVOICE", 0, -28, 9, kit.INK); kit.text(k, "$80", -8, 8, 27, (0.80, 0.12, 0.12)); c.restore(); again(k, "thumb")
        BW.bowed(k, x, f, GS, co, draw)
    r_brush, r_bang, r_clear, r_inv = map(bow, (r_brush, r_bang, r_clear, r_inv)); L.OVER["7.4"] = r_clear

    # 5.1: he walks in (a big man's front walk: the whole figure rocks over the planted foot, the case swings a drawing late), then the line
    A4 = L.A4; rp = dc.repairman

    def repairman(k, *a, **q):
        BW.ROUND[0], was = True, BW.ROUND[0]
        try:
            return rp(k, *a, **q)
        finally:
            BW.ROUND[0] = was
    dc.repairman = repairman

    def r_a(k, o, t, tt, n):
        i = int(round(t * 12)); j = WALK[0]; F_ = A4.F + 8
        dx, up, rock, sw = STEPS[j] if j is not None else STAND.get(i, (0, 0, 0, 0)); x = 134 + dx; c = k.c; foot = x + (34 if rock > 0 else -30) * GS
        look = (0.6, 0) if j is not None or i < 6 else (-0.7, 0.1) if i < 11 else (0.8, -0.1) if i < 17 else (0.2, 0.2); p = dc.WORK_POSE
        c.save(); c.translate(foot, F_ - up); c.rotate(math.radians(rock)); c.translate(-foot, -F_)
        hp.reset("relax", "grab"); q = dc.repairman(k, x, F_, GS, case=True, look=look, pose=(p[0] + sw, p[1], p[2] + sw * 0.6, p[3])); c.restore(); o["head"] = q["head"]
    A4.SHOTS["5.1"] = (A4.SHOTS["5.1"][0], r_a) + tuple(A4.SHOTS["5.1"][2:])
    vis = A4.visitor

    def visitor(k, o, look):                                 # 6.1'': the slap goes through him
        i = int(round(HIT[0] * 12)) if GH.SHOT[0] == "6.1''" else -1; sx, sy = {3: (1.03, 0.965), 4: (0.99, 1.012), 5: (1.0, 0.995)}.get(i, (1, 1))
        c = k.c; c.save(); c.translate(A4.VX, A4.S.VF); c.scale(sx, sy); c.translate(-A4.VX, -A4.S.VF)
        try:
            return vis(k, o, look)
        finally:
            c.restore()
    A4.visitor = visitor
    L.OVER.update({"7.1a": r_bang, "7.1c": r_brush, "7.6": r_inv})


SIDE = [4, 6]
BRUSH = (858, 318)
CASE = (816, 6, -25, -16)                                    # on the table, not in front of it: x; his grip from it; its foot
INV = (838, 366, -3)
# v10, one entry a drawing, the last one holds: wind-up, action, overshoot, settle
SLAM = [(20, -26), (8, -15), (-2, 3), (0, -2), (0, 0)]
DAB = [(-34, -6), (-28, -10), (-34, -10), (-46, -8), (-38, -17), (-46, -9), (-37, -18), (-46, -9), (-39, -17), (-46, -9), (-39, -17)]
STEP = [20, 6, -3, 0]
HAND_OUT = [(34, -4), (12, -8), (-8, 2), (2, 0), (0, 0)]
WALK = [None]                                                # drawing of the walk-in before 5.1's line, or None
HIT = [0.0]
# (x from his mark, lift, rock in degrees, swing of the arms)
STEPS = [(-92, 0, 3, 4), (-76, 5, 1, 8), (-60, 2, -2.5, 6), (-46, 0, -3.5, -2), (-32, 5, -1, -8), (-18, 2, 2.5, -7), (-7, 0, 3, 0)]
STAND = {0: (0, 0, 1, 5), 1: (2, 0, -1.5, 6), 2: (1, 0, -0.6, 2), 3: (0, 0, 0.6, -3), 4: (0, 0, 0, -1), 5: (0, 0, 0, 1)}
