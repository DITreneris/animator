"""The Double Agent 15b: the minutes in a hand, ONE way for every shot (14 Dec 2026).

Tomas, 14 Dec: "ar gali būti pas tą patį žmogų skirtingi pinch?" No (the canon: one shape per state; one prop, one
shape; this film's hand jobs page: "the minutes: one hold"). Every shot that has the minutes in a hand (6.1, 6.2, 6.3,
6.4, 6.8, 6.8b, 7.2) draws them through this module:

  the hand   the canon's `sheet_hold` (canon_hands.sheet_hold, uptimez PR #49; Tomas's pick, "keturi pirštai ant lapo"):
             wrist, palm and thumb under the sheet, the four fingers over its front
  the sheet  FOLLOWS the hand: its edge crosses the hand where the row says (canon_hands.sheet_edge) and it runs on
             along the forearm, so no arm lies across it (da_hold_gate ALONG is 0 by construction)
  the place  a shot says where it WANTS the sheet's middle; solve() finds the wrist that puts it there; where the arm
             cannot (too near its own shoulder, out of reach) the sheet goes where the hand is and `miss` says by how much

Until 14 Dec each shot placed the sheet and then tuned a `pinch` to reach one of its edges: seven shots, five different
holds, the arm across the sheet in three of them.
"""
import math

import cairo

import da_layouts as L
from da_layouts import kit

PW, PH = 40.0, 60.0            # the page's half size at s = 1 (da_props.minutes)
_PEND = [None]
_ON = [False]


def install():
    """Once: a `pinch` drawn right after a sheet's back part (same wrist) is the row's front part."""
    if _ON[0]:
        return
    import canon_hands as ch
    keep = ch.pinch

    def pinch(k, x, y, w, skin, d, arm, pose="grip", rim=False):
        if _PEND[0] is not None:
            side, _PEND[0] = _PEND[0], None
            return ch.sheet_hold(k, x, y, w, skin, d, side, "front")
        return keep(k, x, y, w, skin, d, arm, pose, rim)
    ch.pinch = pinch
    _ON[0] = True


def _unit(d):
    n = math.hypot(d[0], d[1]) or 1.0
    return (d[0] / n, d[1] / n)


ANCHOR = 0.30                  # the forearm's line runs through the sheet this far below its middle (of the half height):
                               # the fingers land on the grey lines, off WITHOUT HIM (14 Dec: 6.4's fingers covered the T)


def centre_from_hand(wrist, d, w, s):
    """Where the sheet's middle is for a hand at wrist, forearm along d: the sheet's edge at the row's edge point, the
    forearm's line running on through the sheet's anchor (a point below its middle, under the words)."""
    import canon_hands as ch
    d = _unit(d)
    e = ch.sheet_edge(wrist[0], wrist[1], w, d)
    a = ANCHOR * PH * s
    ty = 1e9
    if d[1] > 1e-6:                                                  # coming down onto it: in through its top edge
        ty = (PH * s + a) / d[1]
    elif d[1] < -1e-6:                                               # coming up: in through its bottom edge
        ty = (PH * s - a) / -d[1]
    t = min(PW * s / abs(d[0]) if abs(d[0]) > 1e-6 else 1e9, ty)
    return (e[0] + d[0] * t, e[1] + d[1] * t - a)


def _probe(rig, scale, arm, T, out, elbow, kw):
    import da_hand_gate as g_
    got = {}
    j = dict(T=T, pose="PINCH", out=out, reach=True, contact="tip", obj_info=True,
             obj=lambda kk, P, w, info: got.update(wrist=info["wrist"], d=_unit(info["d"]), w=w))
    if elbow:
        j["elbow"] = elbow
    with g_.paused():
        kk = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0)
        L.rig_hands(kk, rig, scale, {arm: j}, **kw)
    return got


def solve(want, s, rig, scale, arm, out=None, elbow=None, **kw):
    """The wrist target that puts the sheet's middle at `want` (as near as the arm allows)."""
    out = arm if out is None else out
    T = (want[0] - arm * (PW * s + 8), want[1] + 4)
    best = None
    for i in range(10):
        got = _probe(rig, scale, arm, T, out, elbow, kw)
        c = centre_from_hand(got["wrist"], got["d"], got["w"], s)
        miss = (c[0] - want[0], c[1] - want[1])
        m = math.hypot(*miss)
        if best is None or m < best["m"]:
            best = dict(T=T, m=m, miss=miss, d=got["d"], w=got["w"], centre=c)
        if m < 0.75:
            break
        k_ = 0.85 if i < 6 else 0.5
        T = (T[0] - miss[0] * k_, T[1] - miss[1] * k_)
    best.update(out=out, elbow=elbow, arm=arm)
    return best


def job(sol, s, skin, draw_page, under=None):
    """The rig_hands job for a solved hold. draw_page(k, cx, cy) draws the sheet (and whatever is cut in it) with its
    middle at (cx, cy); under(k) is drawn first (what lies on the holder's body under the sheet)."""
    install()
    seen = {}

    def obj(kk, P, w, info):
        import canon_hands as ch
        import hands_lr as lr
        d = _unit(info["d"])
        side = info["arm"]                  # ONE hand per arm for the whole film (the other arm's is its mirror): hands_lr's
        if under:                           # side turns over as the forearm passes level, and the same hold then looked
                                            # like two different hands (cold test 14 Dec, 2/2: "a fist", then "an open palm")
            under(kk)
        _PEND[0] = side
        ch.sheet_hold(kk, info["wrist"][0], info["wrist"][1], w, skin, d, side, "back")
        c = centre_from_hand(info["wrist"], d, w, s)
        seen["centre"] = c
        try:                                                        # (the hold gate: this hand holds this sheet)
            import da_hold_gate as HG
            HG.HOLD.append((info["wrist"][0], info["wrist"][1], d, w, info["arm"], c[0], c[1], s))
        except ImportError:
            pass
        draw_page(kk, c[0], c[1])
    j = dict(T=sol["T"], pose="PINCH", out=sol["out"], reach=True, contact="tip", obj_info=True, behind=True, obj=obj)
    if sol.get("elbow"):
        j["elbow"] = sol["elbow"]
    j["seen"] = seen
    return j


def hold(want, s, rig, scale, arm, skin, draw_page, out=None, elbow=None, under=None, **kw):
    """solve + job. Returns (job, sol): sol["centre"] is where the sheet will be, sol["m"] how far from `want`."""
    sol = solve(want, s, rig, scale, arm, out, elbow, **kw)
    return job(sol, s, skin, draw_page, under), sol
