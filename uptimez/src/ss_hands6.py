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
RUB_PATH = (42.0, -328.0, 9.0, 4.0)             # v6.2b: the rag's circle on the side of his dome (don_mf units): nearer
#   the shoulder than v6.1's crown target, so the elbow bends (at the crown the arm was straight: "a pole")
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
                p6.cloth(k.c, x + 5, y + 0, 1.55, rub_phase())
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
    canon_hands.setup(edition="2026-12-10")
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


GLASSES = (16.0, 84.0, 1.00)                    # v6.2: the insert's glasses drawn at 0.80 about (16, 84), so the right
#   hinge sits at x 80 and her hand has room inside the frame to hold the temple (Tomas: "Laiko už kojelės").
GLASSES_HAND = False   # v6.2e (cold test 2/2: "a hand with no body", "sausage fingers", the third time): the insert is
#   the glasses alone, filling the frame; the wide shots either side show them in her hand
GLASSES_PINCH = (95.0, 72.5, (-1.0, 0.10), 22)  # v6.2: the pinch on the right temple by the hinge, from the right edge
LENS_REFL = ((-2.0, -5.0, 1.12, 1.05, -0.05, (-1, 0.4)),    # v7: left lens: nearer, bigger, he looks into it
             (4.0, -1.0, 0.80, 0.74, 0.18, (-0.6, -0.4)))    # right lens: further, smaller, turned, his eyes down
_HEAD = []
IN_INSERT = [False]
LENS_FADE = 0.14   # v9 (two audits: "too pale", "ghosting"): the glass over his face lighter (v7 0.30)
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
            if len(a) > 3 and (a[3] == "stand" or a[3] == sm) and NO_RAG[0]:   # v6.2e: arms down, the flash and
                import ss_mid62 as mid                                            # the smile carry it
                a[3] = "stand"
                kw["glint"] = mid.FLASH[0] <= sb_raw() - S6B_T0 < mid.FLASH[1]
                return orig_don(k, *a, **kw)
            if len(a) > 3 and (a[3] == "stand" or a[3] == sm) and TWO_HANDS[0]:      # v6.2d: both hands, the rag over the crown
                return _two_hands(k, orig_don, a, kw)
            if len(a) > 3 and a[3] == "stand" and DOME_CLOTH[0]:     # v6.2: polishing from the shot's first frame
                ph = 2 * math.pi * rub_phase()  # v6.2b: his whole forearm goes round, the rag
                cx, cy, rx, ry = RUB_PATH                             # on his hand ("a little cloud spins": the rag
                pose = tuple(sm[:2]) + dm.ik(1, cx + rx * math.cos(ph), cy + ry * math.sin(ph))   # went round alone)
                ds.POSE_SMOOTH = pose                                 # don_ss draws the palm (and so the rag) only
                try:                                                  # for pose == POSE_SMOOTH
                    a[3] = pose
                    import ss_mid62 as mid
                    tl = sb_raw() - S6B_T0
                    kw["glint"] = mid.FLASH[0] <= tl < mid.FLASH[1]     # v6.2c: one flash, when the rag stops
                    return orig_don(k, *a, **kw)
                finally:
                    ds.POSE_SMOOTH = sm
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
    if name in ("s2b", "s3b"):
        out += _bent(name)
    if name in ("s1", "s2b"):
        out += lipstick_patches()
    if name == "s2b":
        out += compact_patches()
    if name == "s15b":
        out += _gift_down()
    table = {
        "s7b": {(8, 7): (None, None, None)},                          # v6.2b: the hand on the box poked at her chin
                                                                      # ("a hand in her face"): the box alone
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
        out += _glasses_out()
        gl_don = [n_ for m_, a_, o_, n_ in out if a_ == "don"]
        out += _walk_in(gl_don[-1] if gl_don else None)   # v7: on top of the lens patch (it replaced it since v6.2e)
        import ss_glasses63 as g63                    # v6.3: the glasses off with a canon pinch (after _glasses_out)
        out += g63.patch()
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
            IN_INSERT[0] = True
            try:
                out = draw()
            finally:
                IN_INSERT[0] = False
                c.restore()
            if not GLASSES_HAND:                               # v6.2e: no hand; the temples run out of both edges
                c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.set_line_cap(1)
                c.move_to(2, 68); c.line_to(-6, 67); c.stroke()
                c.move_to(96, 68); c.line_to(104, 67); c.stroke()
                del _LATE[:]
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
        if not IN_INSERT[0]:                                          # v7: the wide shot's Don is left alone
            return o_don(k, *a, **kw)
        n[0] += 1
        if n[0] in (1, 2):                                            # v7 (audit: "two identical faces, copied"): each
            dx, dy, sx, sy, ang, look = LENS_REFL[n[0] - 1]           # lens sees him from its own angle, a little
            c = k.c                                                   # bent (a convex lens), and weaker
            if not _HEAD:
                import cairo as _ca
                scr = kit.Ctx(_ca.Context(_ca.ImageSurface(_ca.FORMAT_ARGB32, 4, 4)), 0)
                _HEAD.append(o_don(scr, 0, 0, 1.0, "stand", "smug", look=(-1, 0.4), shades="down")["head"])
            hx_, hy_ = _HEAD[0]                                       # about his head (dx, dy: lens units)
            c.save(); c.translate(hx_ - dx / 0.30, hy_ + dy / 0.30); c.rotate(ang); c.scale(sx, sy)
            c.translate(-hx_, -hy_)
            try:
                kw["look"] = look
                out = o_don(k, *a, **kw)
            finally:
                c.restore()
            c.save(); c.identity_matrix()
            c.set_source_rgba(0.93, 0.96, 1.0, LENS_FADE); c.paint()  # the clip is the lens: the glass over his face
            c.restore()
            return out
        return o_don(k, *a, **kw)

    def speech(k, s, anchors, *a, **kw):
        if s.startswith("Agent Santa"):
            u = sb.U
            ax, ay = anchors
            anchors = ((gx0 + (ax / u - gx0) * gs) * u, (gy0 + (ay / u - gy0) * gs) * u)
        return o_speech(k, s, anchors, *a, **kw)
    return [(sb, "screen", o_screen, screen), (xb, "speech", o_speech, speech), (sb.ds, "don", o_don, don)]


GLASSES_OUT_AT = (96.0, -206.0)                # v6.2b: Pam's hand holding her glasses out, in pam_mf body units:
#   v5's target (62, HY + 58) sat beside the shoulder, the arm folded up with the elbow over her shoulder and the hand
#   hanging under it ("Pam's elbow, WTF" 0:12-0:15). Out at chest height toward Don, the elbow below.
LENS_OUT = (28.0, 13.0)                         # v6.2b: the held glasses' lenses, rounder (25 x 10 edge-on read "a spoon")


def _ik_down(side, tx, ty, ln=48):
    import pam_mf as pm
    sx, sy = side * 40, pm.BT + 14
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ey = sy + math.cos(math.radians(a1)) * ln
        if best is None or ey > best[0]:
            best = (ey, a1, -2 * sg * al)
    return best[1], best[2]


def _glasses_out():
    import ss_sb as sb
    ps = sb.ps                                       # ss_sb's own copy of pam_ss (pam_ss_anim)
    pm = ps.pm
    pose = (-8, 0) + _ik_down(1, *GLASSES_OUT_AT)
    o_hm = pm.half_moon

    def half_moon(c, cx, top, w, h):
        if (w, h) == (25, 10):
            w, h = LENS_OUT
            cx = cx * 1.12
        return o_hm(c, cx, top, w, h)
    return [(ps, "POSE_GLASSES_OUT", ps.POSE_GLASSES_OUT, pose), (pm, "half_moon", o_hm, half_moon)]


SOFIA_COMPACT = (-30.0, 150.0)                   # v6.2b: s2b, Sofia's compact arm: elbow out, forearm up, the compact at her
#   own shoulder (v5's (-62, -48) laid the arm across the desk and behind Pam: "a pole", the compact hidden)
DON_DOOR = (-104.0, -52.0)                      # v6.2b: s3b, Don's arm up at the door, bent (v5's (-112, -18): straight)


def _bent(name):
    import ss_sb as sb
    if name == "s2b":
        P = sb.sss.so.POSES                          # sofia_seated draws with ss_set_sheet's own sofia module
        old = P["compact"]
        new = SOFIA_COMPACT + tuple(old[2:])
        return [(_DictItem(P, "compact"), "v", old, new)]
    old = sb.ds.POSE_WIDE_CARD
    return [(sb.ds, "POSE_WIDE_CARD", old, DON_DOOR + tuple(old[2:]))]


class _DictItem:
    """setattr(_DictItem(d, key), "v", x) sets d[key] (so a dict entry rides shot()'s attribute list)."""
    def __init__(self, d, key):
        object.__setattr__(self, "_d", d); object.__setattr__(self, "_k", key)

    def __setattr__(self, attr, value):
        self._d[self._k] = value


def _gift_down():
    """s15b: Don's blue gift stands on the floor from the shot's first frame (v5 dropped it from his hip height in
    0.5 s with no hand on it: "falls out of his hand")."""
    import ss_set as S
    import ss_anim4 as M4
    o_present, o_card = S.present, M4.card
    blue = (0.20, 0.42, 0.70)

    def present(k, x, y, w, h, col, *a, **kw):
        if col == blue and w == 124:
            y = S.FEET
        return o_present(k, x, y, w, h, col, *a, **kw)

    def card(k, x, y, s, lift):
        if s == 1.3:
            y = S.FEET - 64
        return o_card(k, x, y, s, lift)
    out = [(S, "present", o_present, present), (M4, "card", o_card, card)]
    import ss_sb as sb
    if CAM15B_V8:
        out.append((sb, "CAM15B", sb.CAM15B, CAM15B_V8))
    if GIFT_FROM_0[0]:
        import ss_sb as sb
        o_don = sb.ds.don

        def don(k, x, feet, *a, **kw):                  # v8 (audit 03): the box is there from the shot's first frame
            r = o_don(k, x, feet, *a, **kw)
            if sb.RAW_T - S15B_T0 <= 0.6:               # ss_sb draws it itself from 0.6 s, right after Don
                sb.don_gift(k, sb.X["sofia"] - 140, S.FEET, False)
            return r
        out.append((sb.ds, "don", o_don, don))
    return out


CAM15B_V8 = None   # v8 (audit 07, "characters too small"): tried (494, 470, 1.21), +5 %: the robot's head and the blue
#   box are cut at the frame's edges (at 1.15 they already span 8-520 of 540 px, plus the shot's 3 % push). Bigger
#   needs the four of them closer together (a re-blocking), not a zoom. Off: v7's camera.
S15B_T0 = 28.8              # s15b's storyboard start (ss_sb RAW_T - this = the shot's own tl)
GIFT_FROM_0 = [True]        # v8 (outside audit 03: "the blue present appears abruptly", 36.00 s): s15b is the first
#   shot of Don at the table, so the box stands at his side from its first frame and never appears. A hand setting it
#   down is out of his reach: his fingertips hang 44 px above the box's top (shoulder BT+14, two bones of 48).


NO_RAG = [True]            # v6.2e (cold test 2/2: "a white tube arm", "an oven mitt or a hat?"): no rag, no hand on his head
TWO_HANDS = [False]          # v6.2d (Tomas 30 Nov, "Darom Don"): he holds the rag by both ends and saws it over his
#   crown like a shoe-shine (one hand with the rag read "a pole", "an oven mitt", "a little cloud" three times)
TWO = (60.0, -300.0, 7.0)   # his hands beside the upper head (don_mf units): x either side, y, the saw's travel
BAND_DY = 4.0               # the band's top over the crown (+ lower): it lies on the dome, not above it
RAG_W = 15.0                # the rag band's width (don_mf units)


DROP = 26.0                 # v6.2d: Don lower in the close-up so his crown and the rag on it are in the frame


def _two_hands(k, orig_don, a, kw):
    import don_mf as dm
    import don_ss as ds
    import ss_mid62 as mid
    import ss6_props as p6
    tl = sb_raw() - S6B_T0
    ph = 2 * math.pi * rub_phase()
    sw = math.sin(ph)                                   # the saw: one hand up as the other goes down
    hx, hy, tr = TWO
    a[1] = a[1] + DROP
    a[3] = dm.ik(-1, -hx, hy + tr * sw) + dm.ik(1, hx, hy - tr * sw)
    kw["glint"] = mid.FLASH[0] <= tl < mid.FLASH[1]
    out = orig_don(k, *a, **kw)
    s = a[2] if len(a) > 2 else 1.0
    (lx, ly), (rx, ry) = out["hands"]
    cx, cy = out["head"]
    c = k.c
    top = cy + (ds.HY - 48 - ds.HY) * s if False else cy - 50 * s
    off = 10 * s * sw                                   # the rag slides with the saw
    def band():
        c.new_path()
        c.move_to(lx, ly)
        c.curve_to(lx + 2 * s, top + 4 * s, cx - 34 * s + off, top + BAND_DY * s, cx + off, top + BAND_DY * s)
        c.curve_to(cx + 34 * s + off, top + BAND_DY * s, rx - 2 * s, top + 4 * s, rx, ry)
    c.save()
    for col, w in ((kit.INK, RAG_W * s + 3.6), (p6.CLOTH, RAG_W * s)):
        band(); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(0); c.stroke()
    c.set_source_rgba(*p6.CHECK, 0.85)                  # checks: stripes across the band (dashes) ...
    band(); c.set_line_width(RAG_W * s); c.set_dash([3.2 * s, 3.8 * s], off); c.stroke()
    c.set_dash([])
    for f in (-0.3, 0.3):                               # ... and two along it
        c.set_source_rgba(*p6.CHECK, 0.55)
        c.save(); c.translate(0, f * RAG_W * s); band(); c.set_line_width(2.4 * s); c.stroke(); c.restore()
    c.restore()
    for (x, y), side in (((lx, ly), -1), ((rx, ry), 1)):   # his fists over the rag's ends
        regrab(k, x, y, "fist", 40 ** 2)
    return out


def rub_phase():
    """v6.2c (audit: "the flash repeats, the rag flickers"): Don rubs while Sofia asks, then his arm stops."""
    import ss_mid62 as mid
    tl = min(sb_raw() - S6B_T0, mid.RUB_END)
    return (tl * DOME_CLOTH[0]) % 1.0


WALK = (0.70, 1.05, 150.0)     # v6.2e: s4b's clock; Don walks in from the right over these, from this far out
#   (he appeared in one frame at 0.7: "pops in" 2/2)


def _walk_in(inner=None):
    import ss_sb as sb
    o = inner or sb.ds.don

    def don(k, x, *a, **kw):
        tl = sb_raw() - 8.0
        if WALK[0] <= tl < WALK[1]:
            u = (tl - WALK[0]) / (WALK[1] - WALK[0]); u = 1 - (1 - u) ** 2
            x = x + WALK[2] * (1 - u)
            kw["look"] = (-1, 0)
        return o(k, x, *a, **kw)
    return [(sb.ds, "don", o, don)]


def sb_raw():
    import ss_sb as sb
    return sb.RAW_T


@contextlib.contextmanager
def shot(name):
    _LIP_WRAP[0] = None
    sw = _shot_hands(name)
    for mod, attr, _, new in sw:
        setattr(mod, attr, new)
    if _LIP_WRAP[0] is not None:                      # v13b: the lipstick's hand wrapper goes over every other one
        import hands_ps as _hp
        o_top = _hp.draw
        _hp.draw = _LIP_WRAP[0](o_top)
        sw = list(sw) + [(_hp, "draw", o_top, _hp.draw)]
    try:
        yield
        if _LIP_HELD[0] is not None and _LIP_K[0] is not None:    # a recorded right hand no lipstick took
            _lip_unheld(_LIP_K[0])
    finally:
        _LIP_HELD[0] = None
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


# ---------------------------------------------------------------- v7: Pam's lipstick in pinch v9.1 (shots 1, 2)
# Her lipstick hand was a skin ball (pam_ss_anim's own ellipse, never routed to the canon) and the cold viewers read it
# "a ball fist" 1/2. Now the hand at that wrist is pinch v9.1 and the tube sits in the pinch: its axis through the
# contact point, LIP_GRIP units above its base, at the angle the scene gave it (pointing to her mouth).
LIP_GRIP = 9.0
LIP_TILT = 0.45     # v7: the tube leans this much further from her face (its tip crossed her glasses: "no prop over an eye")
_LIP = []


def _lip_unheld(k):
    """Draw any recorded right hand no lipstick took (the pinch replaced only the one holding it)."""
    if _LIP_HELD[0] is None:
        return
    held, o_hdraw = _LIP_HELD[0]
    c = k.c
    for m, args in held:
        c.save(); c.set_matrix(m); o_hdraw(k, *args); c.restore()
    held.clear()


def _lip_pinch(k, x, y, s, ang, uncap, seed, cap_col, skin_of=None, **kw):
    import hands_ps as hp
    import hands_v9_pinch as h9
    import props_ss as props
    c = k.c
    dx_, dy_ = c.user_to_device(x, y)
    best = None
    for m, args in hp.DRAWN:
        if skin_of is not None and tuple(args[4]) != tuple(skin_of):
            continue
        c.save(); c.set_matrix(m); hx, hy = c.user_to_device(args[1], args[2]); c.restore()
        dd = (hx - dx_) ** 2 + (hy - dy_) ** 2
        if best is None or dd < best[0]:
            best = (dd, m, args)
    if not best or best[0] > 90 ** 2:
        _ORIG_LIP[0](k, x, y, s, ang, uncap, seed, cap_col=cap_col, **kw)
        _lip_unheld(k)
        return False
    if _LIP_HELD[0] is not None:                                  # the rig's hand under the pinch: not drawn
        held = _LIP_HELD[0][0]
        held[:] = [h for h in held if h[1][1:3] != best[2][1:3]]
        _lip_unheld(k)
    _, m, (g, hx, hy, w, skin, d, arm) = best
    m0 = c.get_matrix()
    c.save(); c.set_matrix(m)
    cx_, cy_ = hx + d[0] * h9.RIM_X * w, hy + d[1] * h9.RIM_X * w
    dvx, dvy = c.user_to_device(cx_, cy_)
    c.restore()
    c.save(); c.set_matrix(m0)
    cx, cy = c.device_to_user(dvx, dvy)
    ang = ang - LIP_TILT if ang < 0 else ang + LIP_TILT
    ux, uy = math.sin(ang), -math.cos(ang)                       # the tube's up
    _ORIG_LIP[0](k, cx - ux * LIP_GRIP * s, cy - uy * LIP_GRIP * s, s, ang, uncap, seed, cap_col=cap_col, **kw)
    c.restore()
    c.save(); c.set_matrix(m); h9.draw(c, hx, hy, w, skin, d, arm, "grip"); c.restore()
    return True


_ORIG_LIP = [None]
LIP_ONE_HAND = [True]
_LIP_K = [None]
_LIP_WRAP = [None]
_LIP_HELD = [None]


def lipstick_patches():
    """For shots 1 and 2: props_ss.lipstick deferred to the ball that follows it, the ball drawn as the pinch."""
    import props_ss as props
    import ss_sb as sb
    import kit as _kit
    ps2 = sb.ps
    _ORIG_LIP[0] = props.lipstick
    o_lip, o_ell, o_kell, o_lih = props.lipstick, ps2.ellipse, _kit.ellipse, sb.lipstick_in_hand

    def lipstick(k, x, y, s=1.0, ang=0.0, uncap=0.0, seed=0, cap_col=None, **kw):
        _LIP.append((x, y, s, ang, uncap, seed, cap_col, kw))

    def flush(k, bx, by):
        x, y, s, ang, uncap, seed, cap_col, kw = _LIP.pop()
        return _lip_pinch(k, bx, by, s, ang, uncap, seed, cap_col, skin_of=ps2.SKIN, **kw)

    def ell(k, x, y, rx, ry, col, *a, **kw):
        if _LIP and abs(rx - ry) < 1e-6:
            if flush(k, x, y):
                return None
        return o_ell(k, x, y, rx, ry, col, *a, **kw)

    def lih(k, o, s=1.0, uncap=0.0):
        hx, hy = o["hands"][1]
        _LIP.append((hx - 2 * s, hy + 2 * s, 0.85 * s, -0.25, uncap, 31, props.CAP_BLACK, {}))
        if not flush(k, hx, hy):
            o_kell(k, hx, hy, 10 * s, 10 * s, ps2.SKIN, 32, shadow=False, lw=2 * s)
    import pam_ss as ps1
    o_ell1 = ps1.ellipse

    def ell1(k, x, y, rx, ry, col, *a, **kw):
        if _LIP and abs(rx - ry) < 1e-6:
            if flush(k, x, y):
                return None
        return o_ell1(k, x, y, rx, ry, col, *a, **kw)
    del _LIP[:]
    out = [(props, "lipstick", o_lip, lipstick), (ps2, "ellipse", o_ell, ell), (ps1, "ellipse", o_ell1, ell1),
           (sb, "lipstick_in_hand", o_lih, lih)]
    if LIP_ONE_HAND[0]:                       # v13b (Tomas 6 Dec, "00:03 Pam dvigubos rankos"): her lipstick hand was
        import hands_ps as hp                 # drawn twice, the rig's canon hand AND the pinch over it; now the rig's
        held = []

        def hdraw_factory(o_hdraw):
            _LIP_HELD[0] = (held, o_hdraw)

            def hdraw(k, g, hx, hy, w, skin, d, arm):
                if tuple(skin) in (tuple(ps2.SKIN), tuple(ps1.SKIN)) and arm == 1:
                    held.append((k.c.get_matrix(), (g, hx, hy, w, skin, d, arm)))
                    _LIP_K[0] = k
                    return None
                return o_hdraw(k, g, hx, hy, w, skin, d, arm)
            return hdraw
        o_hdraw = None
        _LIP_WRAP[0] = hdraw_factory                 # installed by shot() over the final hp.draw (Sofía's mirror
    return out                                       # patch also wraps hp.draw and replaced this one: the double hand)


# ---------------------------------------------------------------- v7c (grill 4): Sofia's compact, bigger, in pinch v9.1
COMPACT_S = 1.25    # the compact's scale (1.0 read "a ring" at film size, 1/2)
_CMP = []
_LATE_CMP = []
COMPACT_TILT = -0.40   # v8 (audit 01: the mirror turned more toward her face; v7 -0.9 pointed it at Pam). Mouth and eyes stay clear
COMPACT_OFF = (0.0, 20.0)   # v8: lower, by the base's rim now in her pinch (v7 (-6, -6) at the hinge)


COMPACT_V8 = [True]    # v8 (outside audit 01: "mirror and powder merge with her fingers"): a gap and a hinge between
#   the two rounds, her pinch on the base's far rim (not over the powder), the lid's mirror turned a little toward her,
#   one highlight (the streak; no sparkle star)
COMPACT_RIM = 27.0     # from the hinge to her pinch, along the base (compact units; the base's rim is at 30)
COMPACT_GAP = 3.0      # each round this much further from the hinge than v7's 15
MIRROR_TURN = 0.78     # the lid's width (a turn toward her face: it narrows across, not down)


def compact_v8(k, x, y, s=1.0, ang=0.0, open_=1.0, seed=0):
    """(x, y) = the hinge. The base below it (powder in a gold round), a hinge bar, the lid above with its mirror."""
    import props_ss as props
    c = k.c
    g = COMPACT_GAP
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    kit.ellipse(k, 0, 15 + g, 17, 15, props.LIP_GOLD, seed + 1, shadow=False, lw=1.8)
    kit.ellipse(k, 0, 15 + g, 12, 10.5, (0.93, 0.82, 0.74), seed + 2, shadow=False, lw=1.2)
    if open_ > 0:
        c.save(); c.scale(MIRROR_TURN, max(0.08, open_))
        kit.ellipse(k, 0, -15 - g, 17, 15, props.LIP_GOLD, seed + 3, shadow=False, lw=1.8)
        kit.ellipse(k, 0, -15 - g, 13, 11.5, props.MIRROR, seed + 4, shadow=False, lw=1.4)
        c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(2.4)
        c.move_to(-7, -20 - g); c.line_to(-1, -26 - g); c.stroke()
        c.restore()
    hw = 7.0
    c.new_path(); c.rectangle(-hw, -2.6, 2 * hw, 5.2)
    c.set_source_rgb(0.62, 0.46, 0.12); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke()
    c.restore()


COMPACT_SAUCER = [True]   # v9 (Tomas 2 Dec, "B. Delnas po pudrine kaip DA lėkštutė, nykštys ant priekinio krašto";
#   the v8 audit: "the hand merges with the compact's lower rim"): the compact stands on her palm, the hand level and palm
#   up, the thumb over the base's front rim: The Double Agent's SAUCER_SUPPORT (hand_lib_v4, cold test 2/2 "palm up
#   under a plate, like a waiter"; a pending row of the canon). False = v8 (the pinch on the base's rim).
SAUCER_W = 1.5           # the palm's width over the rig hand's (the base, 42 units across, needs a palm under it)
SAUCER_OFF = (0.0, 0.0)
SAUCER_TILT = -0.6 # the compact on the palm, a little toward her face
SAUCER_S = 0.85
SAUCER_POSE = (-60, 150, 8, 0) # her compact arm (sofia_ss POSES["compact"] = (-62, -48, 8, 0)): lower, so the palm is over the desk


def _compact_on_palm(k, m, wx, wy, w, skin, open_, seed):
    import hand_lib_v4 as hl
    c = k.c
    wl = w * SAUCER_W
    S = SAUCER_S
    c.save(); c.set_matrix(m)
    px, py = hl.to_screen("SAUCER_SUPPORT", wx, wy, 0.0, wl, 1, hl.contact("SAUCER_SUPPORT", "saucer"))
    r = (30.0 + COMPACT_GAP) * S
    a = SAUCER_TILT

    def obj(k_):
        compact_v8(k_, px + r * math.sin(a), py - r * math.cos(a), S, a, open_, seed)
    hl.draw(k, "SAUCER_SUPPORT", wx, wy, 0.0, wl, skin, 1, obj=obj)
    c.restore()


COMPACT_WRAP = [False]    # v10 (Tomas 2 Dec, "A"; the v9 audit: "glued to the palm", three grips failed the same way, so
#   the gesture changes, rule 7): the canon's wrap_palm (2/2, "a hold that must read") round the compact's base, held
#   like a handle: palm toward us, four fingers round its far edge, the thumb across the front; her elbow on the desk,
#   the forearm up; the lid upright, its mirror turned to HER (we see its gold back and a sliver of glass)
WRAP_POSE = (-20, 195, 8, 0) # sofia_ss POSES["compact"]: upper arm down to the desk, forearm up
WRAP_S = 0.85 # the compact's scale
WRAP_TURN = 0.80              # the lid's width seen from the back (turned toward her face)


def compact_back(k, x, y, s=1.0, open_=1.0, seed=0):
    """The compact as she looks into it: (x, y) the base's middle (the handle in her hand), a flat gold base, the hinge,
    the lid upright behind it with its back to us, a sliver of mirror on the side toward her face."""
    import props_ss as props
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    if open_ > 0:
        lw_, lh_ = 15 * WRAP_TURN, 15 * max(0.08, open_)
        kit.ellipse(k, 2.5, -4 - lh_, lw_ + 1.6, lh_, props.MIRROR, seed + 4, shadow=False, lw=1.4)   # the glass's edge
        kit.ellipse(k, 0, -4 - lh_, lw_, lh_, props.LIP_GOLD, seed + 3, shadow=False, lw=1.8)         # the lid's back
        kit.ellipse(k, 0, -4 - lh_, lw_ * 0.62, lh_ * 0.62, (0.93, 0.76, 0.36), seed + 5, shadow=False, lw=1.0)
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(2.0)
        c.move_to(-lw_ * 0.5, -4 - lh_ * 1.3); c.line_to(-lw_ * 0.2, -4 - lh_ * 1.6); c.stroke()
    kit.rect(k, -5, -6, 10, 4, (0.62, 0.46, 0.12), seed + 6, shadow=False, lw=1.2)                       # the hinge
    kit.ellipse(k, 0, 0, 17, 5.5, props.LIP_GOLD, seed + 1, shadow=False, lw=1.8)                         # the base, flat
    c.restore()


def _compact_wrapped(k, m, wx, wy, w, skin, d, arm, open_, seed):
    import hands_v6 as h6
    c = k.c
    c.save(); c.set_matrix(m)
    side = 1 if arm > 0 else -1
    ang = math.atan2(-d[1] * side, -d[0] * side) + math.pi / 2     # the handle across the forearm
    vx, vy = h6.wrap_wrist_anchor(0.0, 0.0, w, ang, arm)
    cx, cy = wx - vx, wy - vy
    h6.wrap_palm(c, cx, cy, w, ang, skin, arm, "back")
    compact_back(k, cx, cy, WRAP_S, open_, seed)
    h6.wrap_palm(c, cx, cy, w, ang, skin, arm, "front")
    c.restore()


HAND_MIRROR = [True]      # v11 (Tomas 2 Dec, "D"; v10's cold test 0/2: "a gold coin stuck on her knuckles", "a fist like a
#   mitten"): the prop is a hand mirror with a handle, held by the canon's wrap_palm (its job: a handle; 2/2), the glass
#   big and toward us, a little turned to her. False = v10 (the compact in wrap_palm)
MIRROR_POSE = (-70, 210, 8, 0) # sofia_ss POSES["compact"]: the forearm level across her chest, the handle upright
MIRROR_HEAD = (19.0, 23.0)        # the frame's half width and half height
MIRROR_TURN = 0.86                # its width (turned toward her face)
MIRROR_HANDLE = 26.0              # from the grip to the frame's lower edge
MIRROR_DX = 0.0
MIRROR_LIPS = [True]
ARM_OVER_HAIR = [True]   # v13c: the raised arm in front of her hair lock and hoop (rules: what is nearer the camera is drawn later)
ARM_REPLAY = [None, False]
SLEEVE_SHADE = [True]
MIRROR_TAIL = 24.0               # the handle past the grip (v11: 12, hidden in the fist: "it sits on top of the fist" 2/2)
MIRROR_GLANCE = (6.20, 6.90, (-1.0, 0.9)) # storyboard time: her eyes down into the glass, then back to Pam
MIRROR_TILT = 0.0 # the handle leaning out (radians, - = its glass away from her face, toward Pam)


def hand_mirror(c, x, y, seed=0):
    """In wrap_palm's frame: (0, 0) the grip, the handle along local y; the glass at -y (up on screen)."""
    import props_ss as props
    INK = kit.INK
    gold, gold_d = props.LIP_GOLD, (0.66, 0.48, 0.14)
    hw, hh = MIRROR_HEAD[0] * MIRROR_TURN, MIRROR_HEAD[1]
    top = -MIRROR_HANDLE - hh
    c.save(); c.translate(x, y)
    c.new_path(); c.rectangle(-3.2, -MIRROR_HANDLE - 2, 6.4, MIRROR_HANDLE + 2 + MIRROR_TAIL)   # the handle (v11b: its end out below the fist)
    c.set_source_rgb(*gold); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.new_path(); c.save(); c.translate(0, top); c.scale(hw, hh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*gold); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
    c.new_path(); c.save(); c.translate(0, top); c.scale(hw - 4, hh - 4); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*props.MIRROR); c.fill_preserve(); c.set_source_rgb(*gold_d); c.set_line_width(1.2); c.stroke()
    c.save()
    c.new_path(); c.save(); c.translate(0, top); c.scale(hw - 4, hh - 4); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.clip()
    if MIRROR_LIPS[0]:                                     # v11c: her own red lips in the glass (a mirror reads by what is
        import sofia_v4 as sf4                             # in it: a bare glass read "a magnifying glass" 3/4, a back "a coin")
        c.save(); c.translate(1.5, top + 4); c.scale(0.95, 0.95)
        c.new_path(); c.move_to(-9, 0); c.curve_to(-6, -5, -2, -5, 0, -2); c.curve_to(2, -5, 6, -5, 9, 0)
        c.curve_to(5, 6, -5, 6, -9, 0); c.close_path()
        c.set_source_rgb(*sf4.RED); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()
        c.move_to(-8, 0.3); c.curve_to(-3, 1.6, 3, 1.6, 8, 0.3); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(1.6); c.set_line_cap(1)               # and an eye's lashes above them
        for ex in (-6.5, 6.5):
            c.move_to(ex - 3.5, -11); c.curve_to(ex - 1.5, -13, ex + 1.5, -13, ex + 3.5, -11); c.stroke()
        c.restore()
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(3.0)                       # one highlight
    c.move_to(-hw * 0.55, top + hh * 0.15); c.line_to(-hw * 0.05, top - hh * 0.55); c.stroke(); c.restore()
    c.new_path(); c.arc(0, MIRROR_TAIL, 4.0, 0, 2 * math.pi)                                 # the end knob
    c.set_source_rgb(*gold); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.new_path(); c.arc(0, -MIRROR_HANDLE - 1, 3.6, 0, 2 * math.pi)                         # the collar
    c.set_source_rgb(*gold_d); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.restore()


def _mirror_wrapped(k, m, wx, wy, w, skin, d, arm, seed):
    import hands_v6 as h6
    c = k.c
    if ARM_OVER_HAIR[0] and ARM_REPLAY[0] is not None:          # her whole arm again, over the lock and the hoop
        import sofia_v4 as sf4
        am, aa, akw, blouse = ARM_REPLAY[0]
        ob = sf4.BLOUSE
        sf4.BLOUSE = blouse
        ARM_REPLAY[1] = True
        c.save(); c.set_matrix(am)
        try:
            sf4._arm(k, *aa, **akw)
        finally:
            c.restore(); sf4.BLOUSE = ob; ARM_REPLAY[1] = False
        ARM_REPLAY[0] = None
    c.save(); c.set_matrix(m)
    side = 1 if arm > 0 else -1
    ang = math.atan2(-d[1] * side, -d[0] * side) + math.pi / 2 + MIRROR_TILT   # v11c: the tilt turns hand AND mirror
    vx, vy = h6.wrap_wrist_anchor(0.0, 0.0, w, ang, arm)                         # (v11b turned the mirror alone: the
    cx, cy = wx - vx, wy - vy                                                    # handle lay across the knuckles 2/2)
    rot = ang - math.pi / 2
    flip = math.cos(rot) < 0                              # the glass always up: the handle runs either way in the fist
    h6.wrap_palm(c, cx, cy, w, ang, skin, arm, "back")
    c.save(); c.translate(cx, cy); c.rotate(rot + (math.pi if flip else 0.0)); hand_mirror(c, MIRROR_DX, 0.0, seed); c.restore()
    h6.wrap_palm(c, cx, cy, w, ang, skin, arm, "front")
    c.restore()


def compact_patches():
    import props_ss as props
    import ss_sb as sb
    import hands_ps as hp
    import hands_v9_pinch as h9
    import sofia_ss as so2                           # the proxy (sofia_ss_anim) calls the real module's sofia
    o_cmp, o_ell = props.compact, so2.ellipse

    def compact(k, x, y, s=1.0, ang=0.0, open_=1.0, seed=0):
        _CMP.append((ang, open_, seed))

    def ell(k, x, y, rx, ry, col, *a, **kw):
        if _CMP and abs(rx - ry) < 1e-6:
            ang, open_, seed = _CMP.pop()
            c = k.c
            dx_, dy_ = c.user_to_device(x, y)
            best = None
            for m, args in hp.DRAWN:
                if tuple(args[4]) != tuple(col):              # her own hand (Pam's lipstick hand is near)
                    continue
                c.save(); c.set_matrix(m); hx, hy = c.user_to_device(args[1], args[2]); c.restore()
                dd = (hx - dx_) ** 2 + (hy - dy_) ** 2
                if best is None or dd < best[0]:
                    best = (dd, m, args)
            if best and best[0] < 90 ** 2:
                _, m, (g, hx, hy, w, skin, d, arm) = best
                m0 = c.get_matrix()
                c.save(); c.set_matrix(m)
                pvx, pvy = c.user_to_device(hx + d[0] * h9.RIM_X * w, hy + d[1] * h9.RIM_X * w)
                c.restore()
                c.save(); c.set_matrix(m0)
                cx, cy = c.device_to_user(pvx, pvy)
                _LATE_CMP.append((m0, (cx, cy, ang, open_, seed), m, (hx, hy, w, skin, d, arm)))
                c.restore()                                    # drawn after her (her torso covered it)
                return None
            o_cmp(k, x - 4, y - 14, 1.0, ang, open_, seed)
        return o_ell(k, x, y, rx, ry, col, *a, **kw)
    del _CMP[:]
    del _LATE_CMP[:]
    import ss_set as S_
    o_desk = S_.desk

    def desk(k, *a, **kw):                               # after the desk (s2_new draws her, then the desk, then Pam)
        out = o_desk(k, *a, **kw)
        flush_late(k)
        return out

    def flush_late(k):
        if True:
            c = k.c
            for m0, (cx, cy, ang, open_, seed), m, (hx, hy, w, skin, d, arm) in _LATE_CMP:
                c.save(); c.set_matrix(m0)
                a_ = ang + COMPACT_TILT                           # the lid turned toward Pam, below her face
                if HAND_MIRROR[0]:                                # v11: D, a hand mirror by its handle (wrap_palm)
                    c.restore()
                    _mirror_wrapped(k, m, hx, hy, w, skin, d, arm, seed)
                    continue
                if COMPACT_WRAP[0]:                               # v10: A, the canon's wrap_palm round its base
                    c.restore()
                    _compact_wrapped(k, m, hx, hy, w, skin, d, arm, open_, seed)
                    continue
                if COMPACT_SAUCER[0]:                             # v9: B, on her palm (Double Agent's SAUCER_SUPPORT)
                    c.restore()
                    _compact_on_palm(k, m, hx + SAUCER_OFF[0], hy + SAUCER_OFF[1], w, skin, open_, seed)
                    continue
                if COMPACT_V8[0]:                                 # v8: her pinch holds the base's far rim
                    rr = COMPACT_RIM * COMPACT_S
                    compact_v8(k, cx + COMPACT_OFF[0] + rr * math.sin(a_), cy + COMPACT_OFF[1] - rr * math.cos(a_),
                               COMPACT_S, a_, open_, seed)
                else:
                    o_cmp(k, cx + COMPACT_OFF[0], cy + COMPACT_OFF[1], COMPACT_S, a_, open_, seed)
                if open_ > 0.5 and not COMPACT_V8[0]:
                    gx_ = cx + COMPACT_OFF[0] + 18 * COMPACT_S * math.sin(a_)
                    gy_ = cy + COMPACT_OFF[1] - 18 * COMPACT_S * math.cos(a_)
                    props.sparkle(c, gx_ - 3, gy_ - 4, 4 * COMPACT_S)
                c.restore()
                c.save(); c.set_matrix(m); h9.draw(c, hx, hy, w, skin, d, arm, "grip"); c.restore()
            del _LATE_CMP[:]
    out = [(props, "compact", o_cmp, compact), (so2, "ellipse", o_ell, ell), (S_, "desk", o_desk, desk)]
    if COMPACT_SAUCER[0] or COMPACT_WRAP[0] or HAND_MIRROR[0]:   # her rig hand under the compact is not drawn (one hand per
        o_sof, o_hd = so2.sofia, hp.draw                 # wrist: the palm drawn later is that hand)
        supp = [False]

        def sofia(k, *a, **kw):
            supp[0] = kw.get("compact_open") is not None
            if supp[0] and HAND_MIRROR[0] and SLEEVE_SHADE[0]:   # v12 (cold test 0/2 "a loose forearm"): her sleeve a
                import sofia_v4 as sf4                           # shade darker than the blouse, so the upper arm reads
                o_bl = sf4.BLOUSE                                # from shoulder to elbow across her chest
                sf4.BLOUSE = sf4.BLOUSE_SHADE
                try:
                    return _sof_inner(k, a, kw)
                finally:
                    sf4.BLOUSE = o_bl
            return _sof_inner(k, a, kw)

        def _sof_inner(k, a, kw):
            if supp[0] and HAND_MIRROR[0] and MIRROR_GLANCE[0] <= sb_raw() < MIRROR_GLANCE[1]:
                kw["look"] = MIRROR_GLANCE[2]                  # v11: she looks into it, once, before her line
            try:
                return o_sof(k, *a, **kw)
            finally:
                supp[0] = False

        def hdraw(k, g, hx, hy, w, skin, d, arm):
            if (supp[0] or ARM_REPLAY[1]) and arm == -1 and tuple(skin) == tuple(so2.SKIN):
                return None
            return o_hd(k, g, hx, hy, w, skin, d, arm)
        import sofia_v4 as sf4_
        o_arm = sf4_._arm

        def arm_rec(k, x, y, *a, **kw):                        # v13c: her mirror arm, recorded to be drawn again over
            if supp[0] and x < 0 and ARM_OVER_HAIR[0]:         # her hair lock and hoop (the rig draws arms before them:
                ARM_REPLAY[0] = (k.c.get_matrix(), (x, y) + a, dict(kw), sf4_.BLOUSE)   # "kiaurai auskarą ir plaukus")
            return o_arm(k, x, y, *a, **kw)
        out += [(so2, "sofia", o_sof, sofia), (hp, "draw", o_hd, hdraw), (sf4_, "_arm", o_arm, arm_rec)]
        pose_ = MIRROR_POSE if HAND_MIRROR[0] else (WRAP_POSE if COMPACT_WRAP[0] else SAUCER_POSE)
        if pose_:
            out.append((_DictItem(so2.POSES, "compact"), "v", so2.POSES["compact"], pose_))
    return out
