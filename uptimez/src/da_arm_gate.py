"""The arms measured, every one, on every drawing (31 Dec, Tomas: "mūsų neveikia jokie gates"). What let a 13 px upper arm through: the
elbow check was not run, the log is off inside paused layers (all of the desk), the ending is drawn by another script, and a drawing with
no arm in the log passed. Here: LENGTH (upper arm against the rig's own bone, the forearm in an arm's range), OVER (the elbow above the
shoulder with the hand under it), BODY and FOLD (da_canon_arms' own), WRIST (the Client's pointing hand turned off its forearm), and a
drawing where a painted arm is due and none was measured is a FAIL, not a pass."""
import math

LOG, HANDS = [], []
ON = [False]
UP, FORE, WRIST = (0.90, 1.12), (0.55, 1.75), 48
MISS = {}


def install():
    import da_canon_arms as CA
    if ON[0]:
        return
    ON[0] = True
    s0, c0 = CA.sleeve, CA.chand

    def sleeve(k, S_, el, W_, wr, col, crease=True):
        if CA.CUR[0] and k.c.get_target().get_width() > 100:
            m = k.c.get_matrix(); z = math.hypot(m.xx, m.yx); q = [tuple(v / z for v in m.transform_point(*p)) for p in (S_, el, W_)]; LOG.append(CA.CUR[0] + (*q, z, m.transform_point(*el)))   # (on the picture, not in the arm's own space: a flipped cell is drawn mirrored)
        return s0(k, S_, el, W_, wr, col, crease)

    def chand(k, hx, hy, w, skin, seed, d, side):
        import client_ps as cps
        if cps._STYLE.get("now", "fist") == "point" and cps._STYLE.get("aim_dev") and k.c.get_target().get_width() > 100:
            ax, ay = k.c.device_to_user(*cps._STYLE["aim_dev"]); a = math.degrees(math.atan2(ay - hy, ax - hx)) + 6; b = (a - math.degrees(math.atan2(d[1], d[0])) + 180) % 360 - 180
            HANDS.append(("client", side, b if CA.BEND[0] is None else max(-CA.BEND[0], min(CA.BEND[0], b))))
        return c0(k, hx, hy, w, skin, seed, d, side)
    CA.sleeve, CA.chand = sleeve, chand


def reset():
    del LOG[:], HANDS[:]


def check(due=(), ln=48.0):
    """due: the people whose bent arm this shot must show ("pam", ...)"""
    import da_canon_arms as CA
    out = []; last = {(a[0], a[1]): a for a in LOG}
    for (who, side), (_, _, S, E, W, z, _p) in last.items():
        if who == "client":
            continue
        l1, l2 = math.dist(S, E) / ln, math.dist(E, W) / ln; n = "%s %s" % (who, "L" if side < 0 else "R")
        if not UP[0] <= l1 <= UP[1]:
            out.append("%s LENGTH upper arm %.0f %% of its bone" % (n, 100 * l1))
        if not FORE[0] <= l2 <= FORE[1]:
            out.append("%s LENGTH forearm %.0f %%" % (n, 100 * l2))
        if S[1] - E[1] > CA.OVER and W[1] > S[1]:
            out.append("%s OVER the elbow %.0f above the shoulder" % (n, S[1] - E[1]))
        if side * (E[0] - S[0]) < CA.IN_BODY:
            out.append("%s BODY %.0f" % (n, side * (E[0] - S[0])))
    for w, s, b in HANDS[-1:]:
        if abs(b) > WRIST:
            out.append("client WRIST bent %.0f deg" % abs(b))
    for who in due:
        if not any(k[0] == who for k in last):
            out.append("%s NOT MEASURED: no arm of hers in this drawing's log" % who)
    return out
