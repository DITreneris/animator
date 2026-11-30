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


def regrab(k, x, y, g="grab", r2=60 ** 2, d=None):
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
        if d is not None:
            a[5] = d
        c.save(); c.set_matrix(best[1]); hp.draw(k, *a); c.restore()
        return True
    return False


BALLS = (9.0, 9.5, 10.0)                       # the rigs' held-prop hand: a round skin ball of these radii (x the rig's s)
DOME_CLOTH = [2.5]                              # v6.2: Don polishes the dome with a cloth, rubs a second (0: v6.1's palm)
DOME_D = (-0.97, 0.25)                         # v6.1: the palm's direction on the dome (forward, across the crown)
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
            if DOME_CLOTH[0]:                               # v6.2: a polishing cloth over his hand (the bare palm
                import ss6_props as p6                      # read "a knob", "a fist", "a fist": change the gesture)
                p6.cloth(k.c, x + 14, y + 5, 1.3, (sb_raw() * DOME_CLOTH[0]) % 1.0)
                return None
            if regrab(k, x, y, "palm", 90 ** 2, d=DOME_D):   # v6.1: the palm flat across the crown, bent at the wrist,
                return None                                 # the fingers forward (quiet read "a knob" 2/2, wrap "a fist")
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


GLASSES = (16.0, 84.0, 0.80)                    # v6.2: the insert's glasses drawn at 0.80 about (16, 84), so the right
#   hinge sits at x 80 and her hand has room inside the frame to hold the temple (Tomas: "Laiko už kojelės").
GLASSES_PINCH = (95.0, 72.5, (-1.0, 0.10), 22)  # v6.2: the pinch on the right temple by the hinge, from the right edge
LENS2 = (0.09, (-1, 0.1))                       # v6.2: the right lens's reflection tilted and looking elsewhere
#   (the two were the same picture: "a copy")
GLASSES_PINCH_V61 = (84.0, 95.0, (-0.6, -0.8), 22)   # v6.1: her pinch on the right lens's lower rim (98-unit insert): x,
#   y, her forearm's direction into it, width. The insert's hand was three finger ovals and a thumb under the temple,
#   with a sleeve beside them: "the hand is detached from the sleeve" 2/2. Now one canon pinch ON the frame, its sleeve
#   out of the nearest (bottom-right) edge, one piece; the left lens keeps his whole reflection.
RISE = (0.45, 0.75)                             # v6.1: Don's arm, in-betweens up to the dome (s6b's own clock). The pose
#   switched from "stand" in one frame ("the arm pops" 2/2); his right hand now rides a curve out past the side of his
#   head (don_mf units: from the stand pose's hand, round, to POSE_SMOOTH's target on the crown). From the end of the
#   rise his palm stays on the dome to the cut: a way back down crossed his face or stuck out as a pole.
RISE_PATH = ((53.0, -149.0), (92.0, -312.0), (26.0, -332.0))
FG_SHIFT = -24.0                                # v6.2: s6b's soft Pam in front moved left (audit: "covers Don's face"):
#   about a third less of her in the frame
S6B_T0 = 13.0                                   # s6b's storyboard start (ss_sb RAW_T - this = the shot's own tl)


def _sleeve(k, px, py, d, w, col, reach=90):
    c = k.c
    sx0, sy0 = px - d[0] * reach, py - d[1] * reach
    for cc, lw in ((kit.INK, w + 3.5), (col, w)):
        c.set_source_rgb(*cc); c.set_line_width(lw); c.set_line_cap(0)
        c.new_path(); c.move_to(sx0, sy0); c.line_to(px - d[0] * w, py - d[1] * w); c.stroke()


def _shot_hands(name):
    """kit.ellipse / kit.cut / don_ss.don, for the length of one shot. Returns [(module, attr, original, new)]."""
    import pam_mf as pm
    import pam_ss as ps
    import don_ss as ds
    out = []
    if name == "s6b":
        orig_don = ds.don
        import don_mf as dm
        st = kit.ARM_POSES["stand"]
        sm = ds.POSE_SMOOTH
        p0, p1, p2 = RISE_PATH

        def don(k, *a, **kw):
            a = list(a)
            if len(a) > 3 and a[3] == "stand" and DOME_CLOTH[0]:     # v6.2: polishing from the shot's first frame
                a[3] = sm
                kw["glint"] = int(sb_raw() * 6) % 2 == 0
            elif len(a) > 3 and a[3] == "stand":
                tl = sb_raw() - S6B_T0
                r0, r1 = RISE
                u = (tl - r0) / (r1 - r0) if r0 <= tl < r1 else None
                if tl >= r1:
                    a[3] = sm
                elif u is not None:
                    u = u * u * (3 - 2 * u)
                    tx, ty = [(1 - u) ** 2 * q0 + 2 * u * (1 - u) * q1 + u * u * q2 for q0, q1, q2 in zip(p0, p1, p2)]
                    a[3] = tuple(s + (e - s) * u for s, e in zip(st[:2], sm[:2])) + dm.ik(1, tx, ty)
            return orig_don(k, *a, **kw)
        out.append((ds, "don", orig_don, don))
        import ss_sb as sb                                            # v6.2: Pam's soft foreground off Don's face
        o_pam = sb.ps.pam

        def pam(k, x, *a, **kw):
            return o_pam(k, x + FG_SHIFT if x == -26 else x, *a, **kw)
        out.append((sb.ps, "pam", o_pam, pam))
    table = {
        "s7b": {(8, 7): ("quiet", (0.55, 0.85), 19)},                 # 7B: her hand on the box (resting on its top)
        "s12b": {(11, 9): (None, None, None)},                        # v6.1: her two fists at the bottom held nothing,
        "s4b": {(5.5, 4.2): (None, None, None), (4.6, 6.0): ("glasses", None, None)},   # "pasted" 2/2: gone
    }.get(name)
    if not table:
        return out
    orig = kit.ellipse
    skins = (ps.SKIN, pm.SKIN)

    def ellipse(k, x, y, rx, ry, col, *a, **kw):
        job = table.get((rx, ry)) if col in skins else None
        if job is None:
            return orig(k, x, y, rx, ry, col, *a, **kw)
        g, d, w = job
        if g is None:
            return None
        import hands_ps as hp
        if g == "glasses":                                            # the thumb oval: her hand, drawn after the glasses
            _LATE.append(col)
            return None
        hp.draw(k, g, x, y, w, col, d, 1 if x > 49 else -1)
        return None
    out.append((kit, "ellipse", orig, ellipse))
    if name == "s4b":
        out += _glasses()
    if name in ("s4b", "s12b"):                                       # their old purple sleeves (the cuff stubs)
        orig_cut = kit.cut

        def cut(k, pts, col, *a, **kw):
            if col == pm.PURPLE and len(pts) == 4 and pts[0][1] == 180 and pts[1][1] == 180:
                return None
            return orig_cut(k, pts, col, *a, **kw)
        out.append((kit, "cut", orig_cut, cut))
    return out


_LATE = []


def _glasses():
    """s4b: the glasses smaller and to the left inside the insert, the right lens's reflection different, the bubble's
    tail on the moved lens, and her hand on the temple, unscaled, after the glasses."""
    import ss_sb as sb
    import xmas_bubbles as xb
    import pam_mf as pm
    import hands_ps as hp
    gx0, gy0, gs = GLASSES
    o_screen, o_speech, o_don = sb.screen, xb.speech, sb.ds.don
    n = [0]

    def screen(k, tl, name, draw):
        if name != "s4b":
            return o_screen(k, tl, name, draw)

        def d():
            c = k.c
            c.set_source_rgb(*kit.WALL); c.rectangle(-5, -5, 108, 184); c.fill()
            c.save(); c.translate(gx0, gy0); c.scale(gs, gs); c.translate(-gx0, -gy0)
            n[0] = 0; del _LATE[:]
            try:
                out = draw()
            finally:
                c.restore()
            for col in _LATE:
                px, py, pd, pw = GLASSES_PINCH
                hx, hy = gx0 + (96 - gx0) * gs, gy0 + (68 - gy0) * gs      # the hinge; the temple runs on to her hand
                c.set_source_rgb(*kit.INK); c.set_line_width(2.4 * gs); c.set_line_cap(1)
                c.move_to(hx, hy); c.line_to(px + 4, py + 0.6); c.stroke()
                _sleeve(k, px, py, pd, pw * 0.95, pm.PURPLE)
                hp.draw(k, "pinch", px, py, pw, col, pd, 1)
            return out
        return o_screen(k, tl, name, d)

    def don(k, *a, **kw):
        n[0] += 1
        if n[0] == 2:                                                 # the right lens (the scratch call is outside d)
            ang, look = LENS2
            c = k.c
            c.save(); c.rotate(ang)
            try:
                kw["look"] = look
                return o_don(k, *a, **kw)
            finally:
                c.restore()
        return o_don(k, *a, **kw)

    def speech(k, s, anchors, *a, **kw):
        if s.startswith("Agent Santa"):
            u = sb.U
            ax, ay = anchors
            anchors = ((gx0 + (ax / u - gx0) * gs) * u, (gy0 + (ay / u - gy0) * gs) * u)
        return o_speech(k, s, anchors, *a, **kw)
    return [(sb, "screen", o_screen, screen), (xb, "speech", o_speech, speech), (sb.ds, "don", o_don, don)]


def sb_raw():
    import ss_sb as sb
    return sb.RAW_T


@contextlib.contextmanager
def shot(name):
    sw = _shot_hands(name)
    for mod, attr, _, new in sw:
        setattr(mod, attr, new)
    try:
        yield
    finally:
        for mod, attr, old, _ in reversed(sw):
            setattr(mod, attr, old)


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
