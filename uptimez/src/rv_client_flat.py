"""Approved. (episode 16): the Client lying flat (3.7b-c, 4.2), drawn again by the canon (14 Dec, Tomas "darom").

Tomas 14 Dec: "klientas gulintis dabar rankos jo baisiai atrodo". The causes (rv_layouts.client_flat, 28 Nov):
  1  his near arm hid behind his chest: client_of.profile's IK takes the elbow with the larger local x (side=1), which,
     laid down, is the elbow UP; the forearm then drops into his chest and only a hand shows "out of the chest"
  2  a second hand over the rig's: a skin ellipse painted over the rig's round hand, a new hand drawn on top
  3  the hand was episode 15's library (hand_lib_v4 SAUCER_SUPPORT), not a canon function
Here, opt-in (rv_board3 sets it): the rig's OWN arm, the elbow DOWN on the floor (the IK's other solution), the rig's
round hand not drawn and the canon's saucer_hold (canon_hands, uptimez rows of 14 Dec) drawn at that same wrist: one
hand per wrist. The mug: the vessel between the palm and the thumb (one hand, two passes).
"""
import math

import kit
import rv_layouts as L
import rv_hands as rh

W_HAND = 20.0


def client_flat(k, x, floor, mug_hand=None):
    import client_of as cof
    import client_ob as co
    import da_cups as cups
    cups.install()
    c = k.c
    s_ = L.SC["client"]
    T = (x, floor - 6)
    L_ = lambda X, Y: (-(Y - T[1]), X - T[0])
    sh = (T[0] + (co.BT + 30) * s_, T[1] - 4 * s_)
    # the elbow ON the floor, not under it: its lower edge (the sleeve's half width, 25 rig units) on the floor line,
    # the upper arm its full length from the shoulder (so the IK's lower solution is exactly this elbow)
    ey = floor - 6 - 25 * s_
    dy = ey - sh[1]
    dx = math.sqrt(max(0.0, (co.LN1 * s_) ** 2 - dy * dy))
    elbow = (sh[0] + dx, ey)
    hand_pt = (elbow[0], elbow[1] - co.LN2 * s_ * 0.98)
    # the far arm lies straight along his body, behind the torso (drawn before it): with the near arm no longer over
    # his chest, v1's far elbow (bent up) showed above it
    far = (sh[0] + 0.86 * (co.LN1 + co.LN2) * s_, sh[1] - 14 * s_)

    def body_shadow():
        c.save(); c.translate(T[0] + (co.HY * 0.5) * s_, floor + 2)
        c.scale(-co.HY * 0.56 * s_, 9); c.set_source_rgba(0, 0, 0, 0.30); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    L.drawn(body_shadow)

    got = {}
    keep_ik, keep_ell = cof.co.ik, cof.ellipse

    calls = [0]

    def ik(sx, sy, tx, ty, l1, l2, side):                          # (1) the NEAR arm's elbow down, on the floor (the
        calls[0] += 1                                               # profile draws the far arm first: it keeps its own)
        return keep_ik(sx, sy, tx, ty, l1, l2, -side if calls[0] == 2 else side)

    def ell(k_, ex, ey, rx, ry, col, seed, **kw):                  # (2) the rig's near hand not drawn: its wrist kept
        if seed == 963:
            got["hand"] = k_.c.user_to_device(ex, ey); return
        if seed == 965:
            got["watch"] = k_.c.user_to_device(ex, ey)
        return keep_ell(k_, ex, ey, rx, ry, col, seed, **kw)
    cof.co.ik, cof.ellipse = ik, ell
    try:
        c.save(); c.translate(*T); c.rotate(-math.pi / 2)
        o = cof.profile(k, 0, 0, s_, facing=1, look_up=0.0, hands=[L_(*hand_pt), L_(*far)], seed=960)
        c.restore()
    finally:
        cof.co.ik, cof.ellipse = keep_ik, keep_ell
    hx_, hy_ = o["head"]
    wx, wy = c.device_to_user(*got["hand"])
    vx, vy = c.device_to_user(*got["watch"])
    n = math.hypot(wx - vx, wy - vy) or 1.0
    d = ((wx - vx) / n, (wy - vy) / n)                              # the forearm, elbow to hand
    wx, wy = wx - d[0] * 0.25 * W_HAND, wy - d[1] * 0.25 * W_HAND   # the canon hand's wrist at the forearm's end
    L.PALM[0] = (wx, wy)

    def hold():                                                     # (3) the canon at that wrist
        if not mug_hand:                                            # 3.7b: reaching for the falling mug: row palm
            import hands_ps as hp                                   # (canon: "also the hand that reaches for a thing")
            hp.draw(k, "palm", wx + d[0] * 0.25 * W_HAND, wy + d[1] * 0.25 * W_HAND, W_HAND * 1.2, co.SKIN, d, 1)
            return
        # the cup on the palm: episode 15's pending saucer_hold (hand_lib_v4 SAUCER_SUPPORT, logged by the gate);
        # 14 Dec: its canon row withdrawn after the outside audit (3/10): a construction sheet comes first
        L.palm_mug(k, wx, wy, W_HAND, cups.MUG_FLOOR * 0.95, co.SKIN)
    L.drawn(hold)
    return (T[0] + hy_, T[1] - hx_, L.R["client"] * L.SC["client"])
