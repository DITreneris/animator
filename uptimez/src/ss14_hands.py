"""Secret Santa v14: held props by the canon's rows, and two hand checks (Tomas 14 Dec).

1. Held props (Tomas: "sutvarkyti pagal kanona, kad nepiestume is naujo"). v13's ss_hands6._no_ball turns a rig's
   held-prop ball into `regrab`: the hand already drawn as `quiet` is drawn again on top as `grab`. Two shapes on one
   wrist: two wrists and a seam (9.0 Don's card, 12.5 Pam's glasses). The canon (rules-hands-and-phones.md) says one
   hand per wrist, and "one hand, two passes": the SAME hand under the prop and again over it. Here the hand that will
   hold is found first (a scrap pass records which hand regrab takes), then drawn in both passes as the canon's row
   for its job: Don's card `clutch` ("Holding an edge (sheet, card, lid)"), Pam's glasses `pinch` pose "hold" (its row
   names a glasses frame). canon_hands' own functions, edition 2026-12-10; ss_hands6 and v13 are not edited.

2. Checks, read off the drawing (not boxes):
   TWO SHAPES  two hand draws on one wrist (closer than 0.45 of the hand's width) with different shapes.
   MISSING     a hand the rig returns inside the frame with no hand drawn at it (v13's mirror hand, queued and
               never drawn in the canon room: 3.0 / 6.5 before the fix).
   HIDDEN      a hand whose centre is in the frame and of which less than 0.30 w^2 device px shows (each hand is
               drawn again in its own flat colour and its pixels counted in the finished frame).
"""
import contextlib
import math

import canon_hands as ch
import hands_ps as hp
import ss_hands6 as sh
import don_ss as ds
import pam_ss as ps

JOB = {tuple(ds.SKIN): "pinch", tuple(ps.SKIN): "pinch"}  # whose held prop: the canon row for the job
# Don's card, third pick (Tomas 14 Dec "B"): `pinch` pose "hold" on the card's corner (the row: "a tag's corner").
# clutch lay as a fist under the card; sheet_hold's four fingers covered SAN of SANTA ("ranka kerta kortele").
# Don's card: row sheet_hold (14 Dec, "Keturi pirštai ant lapo"; Tomas 14 Dec "a": the card is shown up, seen from the
# front, so clutch's top-edge hold was the wrong row): part "back" under the card, the card with its edge at
# sheet_edge running on along the forearm, part "front" (the four fingers over its edge) on top.
TARGETS = set()          # (skin, hx, hy, arm) of the hands regrab takes, from the scrap pass
COLLECT = [False]
LOG = []                 # this frame's hand draws: (job, device x, device y, device w, colour key)
RECOLOR = [None]
CARD_BOX = []            # device rects of the hand card as drawn (a held story prop: whole in frame, kept clear)         # {colour key: (r, g, b)} while the audit pass draws
_ORIG = {}


def _key(args):
    g, hx, hy, w, skin, d, arm = args
    return (tuple(skin), round(hx, 1), round(hy, 1), arm)


def _dev(k, hx, hy, w):
    c = k.c
    x, y = c.user_to_device(hx, hy)
    dx, dy = c.user_to_device_distance(w, 0)
    return x, y, math.hypot(dx, dy)


def _skin(k, hx, hy, skin):
    if RECOLOR[0] is None:
        return skin
    x, y = k.c.user_to_device(hx, hy)
    ck = (round(x / 6), round(y / 6))
    for kk, col in RECOLOR[0].items():
        if abs(kk[0] - ck[0]) <= 2 and abs(kk[1] - ck[1]) <= 2:
            return col
    col = (1.0, 0.0, (len(RECOLOR[0]) + 1) / 40.0)
    RECOLOR[0][ck] = col
    return col


def _job_draw(k, args, second=False):
    g, hx, hy, w, skin, d, arm = args
    job = JOB[tuple(skin)]
    x, y, wd = _dev(k, hx, hy, w)
    LOG.append((job, x, y, wd))
    sk = _skin(k, hx, hy, skin)
    if job == "clutch":
        return ch.clutch(k, hx, hy, w, sk, arm)
    if job == "sheet_hold":
        return ch.sheet_hold(k, hx, hy, w, sk, d, arm, "front" if second else "back")
    return ch.pinch(k, hx, hy, w, sk, d, arm, pose="hold")


def _draw(k, g, hx, hy, w, skin, d, arm):
    args = (g, hx, hy, w, skin, d, arm)
    if not COLLECT[0] and _key(args) in TARGETS:
        return _job_draw(k, args)
    x, y, wd = _dev(k, hx, hy, w)
    LOG.append((g, x, y, wd))
    return _ORIG["draw"](k, g, hx, hy, w, _skin(k, hx, hy, skin), d, arm)


def _regrab(k, x, y, g="grab", r2=60 ** 2, d=None):
    if g != "grab":
        return _ORIG["regrab"](k, x, y, g, r2, d)
    c = k.c
    dx, dy = c.user_to_device(x, y)
    best = None
    for m, args in hp.DRAWN:
        c.save(); c.set_matrix(m); hx, hy = c.user_to_device(args[1], args[2]); c.restore()
        dd = (hx - dx) ** 2 + (hy - dy) ** 2
        if best is None or dd < best[0]:
            best = (dd, m, args)
    if not best or best[0] >= r2:
        return False
    args = best[2]
    if tuple(args[4]) not in JOB:
        return _ORIG["regrab"](k, x, y, g, r2, d)
    if COLLECT[0]:
        TARGETS.add(_key(args))
        return True                               # the scrap pass: nothing drawn
    c.save(); c.set_matrix(best[1]); _job_draw(k, args, True); c.restore()   # the same hand, second pass, over the prop
    return True


def _wrap_palm(c, x, y, w, ang, skin, arm=1, part="all", handle=None):
    """hands_v6.wrap_palm (Sofía's mirror): logged and recoloured like the rest."""
    import kit
    k = kit.Ctx(c, 0)
    if part != "front":
        X, Y, wd = _dev(k, x, y, w)
        LOG.append(("wrap_palm", X, Y, wd))
    return _ORIG["wrap"](c, x, y, w, ang, _skin(k, x, y, skin), arm, part, handle)


def _h9_draw(c, x, y, w, skin, d, arm, pose="grip", rim=False):
    """hands_v9_pinch.draw (Pam's lipstick pinch, and the canon pinch): logged and recoloured."""
    import kit
    k = kit.Ctx(c, 0)
    X, Y, wd = _dev(k, x, y, w)
    LOG.append(("pinch", X, Y, wd))
    return _ORIG["h9"](c, x, y, w, _skin(k, x, y, skin), d, arm, pose, rim)


def _secret_card(k, x, y, s=1.0, rot=0.0, seed=0):
    """don_ss's card in his hand, placed for the pinch: the corner facing back down his forearm at the pads' contact
    point, the card running away from the hand with its own tilt. The vest card (smaller) is drawn as before."""
    if COLLECT[0] or rot < 0.1 or not hp.DRAWN:            # the hand card is drawn at rot 0.12, the vest cards below 0
        return _ORIG["card"](k, x, y, s, rot, seed)
    c = k.c
    dx, dy = c.user_to_device(x, y)
    best = None
    for m, args in hp.DRAWN:
        if tuple(args[4]) != tuple(ds.SKIN):
            continue
        c.save(); c.set_matrix(m); hx, hy = c.user_to_device(args[1], args[2]); c.restore()
        dd = (hx - dx) ** 2 + (hy - dy) ** 2
        if best is None or dd < best[0]:
            best = (dd, m, args)
    if not best or _key(best[2]) not in TARGETS:
        return _ORIG["card"](k, x, y, s, rot, seed)
    m, (g, hx, hy, w, skin, d, arm) = best[1], best[2]
    import hands_v9_pinch as h9
    n = math.hypot(*d) or 1.0
    ux, uy = d[0] / n, d[1] / n
    c.save(); c.set_matrix(m)
    p0 = c.user_to_device(hx + ux * h9.RIM_X * w, hy + uy * h9.RIM_X * w)      # the pads' contact point
    p1 = c.user_to_device(hx + ux * (h9.RIM_X * w + 1), hy + uy * (h9.RIM_X * w + 1))
    c.restore()
    P = c.device_to_user(*p0)
    P1 = c.device_to_user(*p1)
    vx, vy = P1[0] - P[0], P1[1] - P[1]                    # the forearm's direction here
    # the card keeps its own tilt (rot); the corner held is the one facing back down the forearm, so the card runs
    # away from the hand, never across it (the pinch row)
    # Of the corners facing back down the forearm, the one that puts the card on his outer side (away from his own
    # head: arm +1 is the screen-right hand, so the card runs right of it), so it is not laid on his scalp.
    ca, sa = math.cos(rot), math.sin(rot)
    cands = []
    for qx, qy in ((-24, 16), (24, 16), (-24, -16), (24, -16)):
        rx, ry = (qx * ca - qy * sa) * s, (qx * sa + qy * ca) * s
        cands.append((rx * vx + ry * vy, rx, ry))
    cands.sort()
    back = [q for q in cands if q[0] < 0] or cands[:1]
    def out_x(q):
        dx_ = c.user_to_device(P[0] - q[1], P[1] - q[2])[0] - c.user_to_device(*P)[0]
        return dx_ * (1 if arm > 0 else -1)
    _, rx, ry = max(back, key=out_x)
    inset = 2.5 * s                                         # the pads just over the corner, not beside it
    ln = math.hypot(rx, ry) or 1.0
    cx, cy = P[0] - rx + rx / ln * inset, P[1] - ry + ry / ln * inset
    pts = [c.user_to_device(cx + (qx * ca - qy * sa) * s, cy + (qx * sa + qy * ca) * s)
           for qx, qy in ((-24, -16), (24, -16), (24, 16), (-24, 16))]
    CARD_BOX.append((min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)))
    return _ORIG["card"](k, cx, cy, s, rot, seed)


def install():
    if _ORIG:
        return
    _ORIG["card"] = ds.secret_card
    ds.secret_card = _secret_card
    import hands_v6 as h6
    import hands_v9_pinch as h9
    _ORIG["h9"] = h9.draw
    h9.draw = _h9_draw
    _ORIG["draw"], _ORIG["regrab"], _ORIG["wrap"] = hp.draw, sh.regrab, h6.wrap_palm
    hp.draw = _draw
    sh.regrab = _regrab
    h6.wrap_palm = _wrap_palm


@contextlib.contextmanager
def collecting():
    TARGETS.clear()
    COLLECT[0] = True
    try:
        yield
    finally:
        COLLECT[0] = False


def faults_two_shapes():
    out = []
    for i, (g1, x1, y1, w1) in enumerate(LOG):
        for g2, x2, y2, w2 in LOG[i + 1:]:
            if g1 != g2 and math.hypot(x1 - x2, y1 - y2) < 0.45 * max(w1, w2):
                out.append("HAND two shapes on one wrist (%s + %s) at (%d, %d)" % (g1, g2, x1, y1))
    return out


def count_visible(surface, W, H):
    """After a pass with RECOLOR on: {colour key: visible px}."""
    import numpy as np
    surface.flush()
    a = np.ndarray((H, W, 4), np.uint8, surface.get_data())       # BGRA
    res = {}
    for kk, col in RECOLOR[0].items():
        b = int(round(col[2] * 255))
        m = (a[:, :, 2] == 255) & (a[:, :, 1] == 0) & (np.abs(a[:, :, 0].astype(int) - b) <= 1)
        res[kk] = int(m.sum())
    return res
