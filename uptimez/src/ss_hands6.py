"""Secret Santa v6: the hands by the canon (Tomas 30 Nov: "o kodėl aš matau dar senas rankas?" -> "perdaryk Secret
Santa"). The film was drawn on 15-18 Nov, before the hands canon (DITreneris/uptimez docs/rules-hands-and-phones.md):
every hand in it was a skin ball (kit's default hand), and Sofia's had a red nail dot. This file puts the whole film on
the canon the way the rules page says an episode does it: from the episode, without editing a shared rig.

  1 the canon         canon_hands.setup(): left and right (hands_lr), the sheet's rows (hands_v4, hands_v6: palm, fist
                      v6, phone v4c, handle v5b), rest drawn as `quiet`, the tapered wrist
  2 one hand          kit.HAND = hands_ps.hand while a frame is drawn: every kit.arm (Pam, Don, kit.person) ends in the
                      canon's hand
  3 Sofia             sofia_v4._arm (her rolled sleeve, a ball and a red nail) -> the same sleeve, the canon's hand
  4 the held props    the rigs draw a ball over a hand that holds something (the compact, the notebook, the Secret Santa
                      card, the folder, the palm on Don's dome): with the canon hand already at that wrist, that ball is
                      a second hand on one wrist (rules: "One hand per wrist"). Inside these rigs it is not drawn
  5 jobs              a hand that holds a thing is `grab`; a resting hand `quiet` (hands_ps.reset's own default `relax`
                      is not a row)

Not changed: the robot's own claws and gripper (the canon's robot rows), and the shots' staging.
The film opts in through ss_anim6.HANDS; v5 and earlier never import this file and rebuild as they were.
"""
import contextlib
import math

import kit

_SET = [False]
SOFIA_JOB = [("quiet", "quiet")]               # her (screen-left, screen-right) hand jobs for the frame being drawn
_SAVED = {}


def _sofia_arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
    """sofia_v4._arm with the canon's hand at the wrist, not its ball and red nail."""
    import hands_ps as hp
    import sofia_v4 as sv
    from kit import cut
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    ex, ey = sx + d(a1)[0] * ln, sy + d(a1)[1] * ln
    hx, hy = ex + d(a1 + a2)[0] * ln, ey + d(a1 + a2)[1] * ln
    for (ax, ay, bx, by), col in (((sx, sy, ex, ey), sv.BLOUSE), ((ex, ey, hx, hy), sv.SKIN)):
        ang = math.atan2(by - ay, bx - ax)
        nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
        cut(k, [(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], col, shadow=False, lw=2)
    ang = math.atan2(ey - sy, ex - sx)                                   # her rolled cuff at the elbow
    nx, ny = -math.sin(ang) * (w / 2 + 2), math.cos(ang) * (w / 2 + 2)
    cx, cy = ex - (ex - sx) * 0.12, ey - (ey - sy) * 0.12
    cut(k, [(cx + nx, cy + ny), (ex + nx, ey + ny), (ex - nx, ey - ny), (cx - nx, cy - ny)], sv.BLOUSE, shadow=False, lw=2)
    g = SOFIA_JOB[0][0 if sx < 0 else 1]
    if g:
        args = (g, hx, hy, w * 1.25, sv.SKIN, d(a1 + a2), -1 if sx < 0 else 1)
        hp.DRAWN.append((k.c.get_matrix(), args))                        # recorded, so a held prop can regrab it
        hp.draw(k, *args)
    return hx, hy


def regrab(k, x, y, g="grab", r2=60 ** 2):
    """The recorded canon hand nearest (x, y), drawn again ON TOP as `g` (a prop under its fingers: the rules' "one
    hand, two passes"). hands_ps.redraw_at draws the same job again; a held prop needs the holding job."""
    import hands_ps as hp
    c = k.c
    dx, dy = c.user_to_device(x, y)
    best = None
    for m, args in hp.DRAWN:
        c.save(); c.set_matrix(m); hx, hy = c.user_to_device(args[1], args[2]); c.restore()
        dd = (hx - dx) ** 2 + (hy - dy) ** 2
        if best is None or dd < best[0]:
            best = (dd, m, args)
    if best and best[0] < r2:
        a = list(best[2]); a[0] = g
        c.save(); c.set_matrix(best[1]); hp.draw(k, *a); c.restore()
        return True
    return False


BALLS = (9.0, 9.5, 10.0)                       # the rigs' held-prop hand: a round skin ball of these radii (x the rig's s)
PALM_ON_DOME = (15.0, 8.5)                     # Don's palm on his dome (don_ss, POSE_SMOOTH)


def _no_ball(mod, skin):
    """In `mod`, the rigs' ball hand over a held prop is the canon hand at that wrist, drawn again on top holding it
    (`grab`); Don's flat palm on his dome is the canon `palm`. Anything else (ears, heads, cheeks) draws as before."""
    orig = mod.ellipse

    def ellipse(k, x, y, rx, ry, col, *a, **kw):
        if col == skin and abs(rx - ry) < 1e-6:
            sc = kw.get("lw", a[2] if len(a) > 2 else 2) / 2.0 or 1.0           # the rigs pass lw = 2 * s
            if any(abs(rx - b * sc) < 1e-3 or abs(rx - b) < 1e-3 for b in BALLS):
                if regrab(k, x, y, "grab"):
                    return None
        if col == skin and (rx, ry) == PALM_ON_DOME:
            if regrab(k, x, y, "quiet", 90 ** 2):          # flat on the dome: `palm` (fingers spread) read as a fist from above
                return None
        return orig(k, x, y, rx, ry, col, *a, **kw)
    return orig, ellipse


def setup():
    if _SET[0]:
        return
    import canon_hands
    import sofia_v4 as sv
    import sofia_ss as so
    import don_ss as ds
    import pam_ss as ps
    canon_hands.setup()
    _SAVED["sv_arm"] = sv._arm
    sv._arm = _sofia_arm
    for mod, skin in ((so, sv.SKIN), (ds, ds.SKIN), (ps, ps.SKIN)):
        orig, new = _no_ball(mod, skin)
        _SAVED[mod] = orig
        mod.ellipse = new
    _SET[0] = True


def teardown():
    if not _SET[0]:
        return
    import canon_hands
    import sofia_v4 as sv
    sv._arm = _SAVED.pop("sv_arm")
    for mod in list(_SAVED):
        mod.ellipse = _SAVED.pop(mod)
    canon_hands.teardown()
    _SET[0] = False


def _shot_hands(name):
    """kit.ellipse, for the length of one shot: the hands that shot's own code draws as skin ovals become canon
    hands. Each entry: (rx, ry) of the oval -> the job, its forearm direction, its width (98-unit screen space)."""
    import pam_mf as pm
    import pam_ss as ps
    table = {
        "s7b": {(8, 7): ("quiet", (0.55, 0.85), 19)},                 # 7B: her hand on the box (resting on its top)
        "s12b": {(11, 9): ("fist", (0.0, -1.0), 24)},                 # 12: her two fists at the bottom, tense
        "s4b": {(5.5, 4.2): (None, None, None), (4.6, 6.0): ("pinch", (-0.42, -0.91), 22)},   # the glasses insert
    }.get(name)
    if not table:
        return None
    orig = kit.ellipse
    skins = (ps.SKIN, pm.SKIN)

    def ellipse(k, x, y, rx, ry, col, *a, **kw):
        job = table.get((rx, ry)) if col in skins else None
        if job is None:
            return orig(k, x, y, rx, ry, col, *a, **kw)
        g, d, w = job
        if g is None:                                                 # the insert's three finger ovals: one pinch draws them
            return None
        import hands_ps as hp
        arm = 1 if x > 49 else -1
        if g == "pinch":                                              # thumb and index on the frame's temple
            x, y = x + 4, y + 10
        hp.draw(k, g, x, y, w, col, d, arm)
        return None
    return orig, ellipse


@contextlib.contextmanager
def shot(name):
    sw = _shot_hands(name)
    if sw:
        kit.ellipse = sw[1]
    try:
        yield
    finally:
        if sw:
            kit.ellipse = sw[0]


@contextlib.contextmanager
def frame(cut=False):
    """Around one frame: the canon hand on every kit.arm."""
    import canon_hands
    import hands_ps as hp
    canon_hands.frame(cut)
    old = kit.HAND[0]
    kit.HAND[0] = hp.hand
    hp.reset("quiet", "quiet")
    try:
        yield
    finally:
        kit.HAND[0] = old
