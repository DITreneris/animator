"""Secret Santa v6.3: Pam takes her glasses off (s4b, 0:11.3-0:12.3), with a canon pinch (Tomas 1 Dec: "blogai, labai
blogai", the outside audit: the old gesture was a stick of a finger on the bridge with a ball for a hand,
pam_mf finger="bridge", and a second hand shape once the glasses were out).

One hand, one job, the whole way: her right hand (screen right, toward Don) reaches up, pinches the frame (thumb and
index, the `pinch` row), draws the glasses FORWARD off her face, then out toward Don, and holds them out by the same
pinch. The arm is the rig's two bones by IK; the elbow stays below the hand. The glasses are drawn here (front view,
no chain: folded on the chain they read "a spoon"); the hand is drawn by the rig through kit.HAND as `pinch`, and
again on top of the glasses (one hand, two passes).

GRIP picks where the pinch holds the frame (the three variants of the silhouette test)."""
import math

import kit
from kit import INK

GRIPS = {"temple": (33.0, 1.5), "hinge": (29.0, 1.0), "bridge": (0.0, -1.5), "rim": (17.0, 11.0), "c2": (21.0, 9.0)}   # on the glasses (body units, from the
GRIP = ["temple"]   # v8 (outside audit 02: "fingers should grip the outer temple"); v7 "c2" = the lens's lower outer edge                                                                # bridge's centre at the lenses' top)
#                s4b clock: reach, grip, forward, out, held
PHASES = (0.28, 0.50, 0.55, 0.67, 0.92)   # v7: the out phase longer (it was 2 drawings: "a jump")
FORWARD = (3.0, 3.0, 1.10)       # off the face: down this far, toward Don this far (body units), and this much bigger
OUT_AT = (90.0, -236.0)           # held out at chest height toward Don (body units; the grip point)
REACH_SHAPE = 0.55                # v7: the hand relaxed for this share of the reach, then pre-shaped
REACH_VIA = (70.0, -200.0)       # the reach's curve passes here (body units)
REST_HAND = (52.0, -150.0)       # her right hand at rest (approx. the stand pose's hand)
LENS = (25.0, 10.0)
REFLECT_FROM = 1.10
HANG = 0.70                      # v6.3 C polish: once off the face the glasses turn about the pinch toward hanging
#   (a pinch holds them, so not all the way: this share of the free-hang angle), with a small damped swing on arrival
COM = (0.0, 6.0)                 # the glasses' centre of mass from the bridge (body units)
LEAN = 2.0                       # her head and shoulders tip this many degrees with the pull (forward phase)             # Don's face in the held lenses from this s4b time on

RIM = [False]   # v9 (v8 audit: "a dangling wire" at 12.35): the pinch's own rim line stuck out of her fingers; the glasses'
#   temple is the thing in the pinch, so no rim line
REACH_OUTSIDE = [True]   # v8: the reach is a curve outside her cheek (body units out past the temple), outer elbow
REACH_OUT = 44.0
DEBUG_OFF = False
REACH_END_OFF = (22.0, 9.0)   # the wrist's end of the reach: the pinch's contact is this far left/up of it (measured
#   by the grip phase's dry run: -22, -9), so the reach ends where the grip starts and the fingers never cover a lens
YAW = [True]          # v8 (audit 02: "forward before rotating sideways", "never through the nose or eyes", "rigid"):
#   after the pull the frame turns about the gripped temple (a yaw: drawn as the frame narrowing toward her hand, the
#   strokes kept their width), so it slides off her face edge-on instead of swinging down across it; it turns down to
#   hang only once the hand is out past her face. False = v7 (the in-plane swing from the start of "out").
YAW_MIN = 0.40        # the narrowest the frame gets (cos of the yaw) mid-way out (v8 0.22: "a dangling wire", v8 audit)
YAW_HELD = 0.80       # how far it turns back toward us once held (the destination, which the audit kept)
OUT_SPLIT = 0.5       # "out": the first part level and sideways (the yaw), the rest down to the held pose (the hang)


def yaw_of(phase, pu):
    if not YAW[0] or phase not in ("out", "held"):
        return 1.0
    if phase == "held":
        return YAW_HELD
    if pu < OUT_SPLIT:
        return 1.0 - (1.0 - YAW_MIN) * _ease(pu / OUT_SPLIT)
    return YAW_MIN + (YAW_HELD - YAW_MIN) * _ease((pu - OUT_SPLIT) / (1 - OUT_SPLIT))


def out_path(fwd, u):
    """v8: the grip's path out: level and sideways first (toward Don, at eye height), then down to OUT_AT."""
    if not YAW[0]:
        return _lerp(fwd, OUT_AT, _ease(u))
    mid = (OUT_AT[0], fwd[1])
    if u < OUT_SPLIT:
        return _lerp(fwd, mid, _ease(u / OUT_SPLIT))
    return _lerp(mid, OUT_AT, _ease((u - OUT_SPLIT) / (1 - OUT_SPLIT)))


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _lerp(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def glasses(c, cx, top, g=1.0, temples="on", reflect=None, yaw=1.0, pivot=None, held=False):
    """Her half-moon reading glasses, front view, bridge centre at (cx, top), scale g. temples "on" (out to the hair)
    or "folded" (short, swung back behind the lenses). reflect: a callable drawing into a lens (cx, cy).
    v8: yaw < 1 turns the frame about the vertical line x = pivot (canvas x; the gripped temple): its points close in on
    that line, the strokes keep their width (a rigid frame seen turning, not a squashed one); the far lens comes over."""
    lw, lh = LENS
    px = 0.0 if pivot is None else (pivot - cx) / g

    def X(x):
        return px + (x - px) * yaw
    c.save(); c.translate(cx, top); c.scale(g, g)
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
    for sx in (-1, 1):
        if temples == "on":
            end = sx * 42
            if held and pivot is not None and sx * (end - px) > 0 and sx * px > 0:
                end = px                                   # v9: the held temple ends in her fingers ("a wire" past them)
            c.move_to(X(sx * 29), 1); c.line_to(X(end), 2); c.stroke()
        else:
            c.move_to(X(sx * 29), 1); c.line_to(X(sx * 21), 5); c.stroke()
    order = (-17, 17) if (yaw >= 1.0 or px <= 0) else (17, -17)      # the lens away from the pivot comes over
    if yaw < 1.0 and px < 0:
        order = (-17, 17)[::-1]
    for sx in order:
        _moon(c, sx, 0, lw, lh, X)
        c.set_source_rgba(0.90, 0.95, 1.0, 0.85); c.fill()
        if reflect is not None:
            c.save(); _moon(c, sx, 0, lw, lh, X); c.clip(); reflect(c, X(sx), 5); c.restore()
        c.save(); _moon(c, sx, 0, lw, lh, X); c.clip()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2.2)
        c.move_to(X(sx - 7), 9); c.line_to(X(sx - 1), 1); c.stroke()
        c.restore()
        _moon(c, sx, 0, lw, lh, X); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    c.move_to(X(-5), 1); c.curve_to(X(-2), -3, X(2), -3, X(5), 1); c.stroke()
    c.restore()


def _moon(c, cx, top, w, h, X=lambda x: x):
    c.new_path(); c.move_to(X(cx - w / 2), top); c.line_to(X(cx + w / 2), top)
    c.curve_to(X(cx + w / 2), top + h * 1.2, X(cx - w / 2), top + h * 1.2, X(cx - w / 2), top); c.close_path()


def _don_face(c, x, y):
    """A tiny Don in a lens: a skin dome and his black shades (mirrored, as v5's reflection)."""
    import don_ss as ds
    c.save(); c.translate(x, y)
    c.arc(0, 0, 5.2, 0, 2 * math.pi); c.set_source_rgb(*ds.SKIN); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(0.8); c.stroke()
    c.set_source_rgb(0.05, 0.05, 0.07); c.rectangle(-4.4, -1.2, 8.8, 2.2); c.fill()
    c.restore()


def ik_in(tx, ty, ln=48):
    """Her right arm to (tx, ty), the elbow on the INSIDE branch every frame (in front of her body, below the hand).
    ss_hands6._ik_down picks the lower elbow per frame, which flips sides mid-reach (the arm swung out to the right)."""
    import ss_sb as sb
    pm = sb.ps.pm
    sx, sy = 40, pm.BT + 14
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ex = sx + math.sin(math.radians(a1)) * ln
        if best is None or ex < best[0]:
            best = (ex, a1, -2 * sg * al)
    return best[1], best[2]


def ik_out(tx, ty, ln=48):
    """Her right arm to (tx, ty), the elbow OUT to her right and below the hand (v7: the inside elbow put the forearm
    up across her mouth, "a hand on her nose"; from the side the hand meets the lens's outer edge, her face clear)."""
    import ss_sb as sb
    pm = sb.ps.pm
    sx, sy = 40, pm.BT + 14
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ex = sx + math.sin(math.radians(a1)) * ln
        if best is None or ex > best[0]:
            best = (ex, a1, -2 * sg * al)
    return best[1], best[2]


def ik_both(tx, ty, ln=48):
    import ss_sb as sb
    pm = sb.ps.pm
    sx, sy = 40, pm.BT + 14
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    return [(angD + sg * al, -2 * sg * al) for sg in (1, -1)]


def _adiff(a, b):
    return (a - b + 180) % 360 - 180


def out_pose(u):
    """v7: from the pull to held in JOINT angles (the hand's path through points flipped the elbow: the hand dipped to
    her waist for a drawing): A = the pull's end (outer elbow), B = the held pose's solution nearest A."""
    fwd = plan_fwd()
    A = ik_out(*fwd)
    B = min(ik_both(*OUT_AT), key=lambda q: abs(_adiff(q[0], A[0])) + abs(_adiff(q[1], A[1])))
    return (A[0] + _adiff(B[0], A[0]) * u, A[1] + _adiff(B[1], A[1]) * u)


def plan_fwd():
    import ss_sb as sb
    pm = sb.ps.pm
    gx, gy = GRIPS[GRIP[0]]
    return (gx + FORWARD[1], pm.HY + 9 + gy + FORWARD[0])


def plan(tl):
    """(grip point, glasses scale, temples, phase name) in body units relative to (x, feet), or None before the reach.
    The grip point is where her pinch is; the glasses hang from it by GRIP."""
    import ss_sb as sb
    pm = sb.ps.pm
    gx, gy = GRIPS[GRIP[0]]
    face = (0.0 + gx, pm.HY + 9 + gy)                       # the grip on the glasses where they sit on her face
    r0, r1, r2, r3, r4 = PHASES
    if tl < r0:
        return None
    if tl < r1:                                             # reach: rest -> the frame
        return _lerp(REST_HAND, face, _ease((tl - r0) / (r1 - r0))), 1.0, "on", "reach", 0.0
    if tl < r2:                                             # grip: hold still
        return face, 1.0, "on", "grip", 0.0
    fwd = (face[0] + FORWARD[1], face[1] + FORWARD[0])
    if tl < r3:                                             # forward: off the face, toward us
        u = _ease((tl - r2) / (r3 - r2))
        return _lerp(face, fwd, u), 1.0 + (FORWARD[2] - 1) * u, "on", "forward", u
    if tl < r4:                                             # out toward Don, the same pinch
        u = (tl - r3) / (r4 - r3)
        return out_path(fwd, u), FORWARD[2], "on", "out", (u if YAW[0] else _ease(u))
    return OUT_AT, FORWARD[2], "on", "held", 1.0 + (tl - r4)


def patch():
    """[(module, attr, old, new)] for s4b: ss_sb's Pam drawn with the pinch and these glasses."""
    import ss_sb as sb
    import hands_ps as hp
    import ss_hands6 as sh
    import hands_v9_pinch as h9
    ps = sb.ps
    pm = ps.pm
    o_pam = ps.pam

    def pam(k, x, feet, s, pose, *a, **kw):
        tl = sh.sb_raw() - 8.0
        p = plan(tl)
        if p is None:
            kw["glasses"] = "off"
            if tl > PHASES[0] - 0.12:
                kw["look"] = (0.6 * _ease((tl - PHASES[0] + 0.12) / 0.12), 0.0)
            out = o_pam(k, x, feet, s, pose, *a, **kw)
            hx0, hy0 = out["head"]
            glasses(k.c, hx0, hy0 + 9 * s, s)
            return out
        (px, py), g, temples, phase, pu = p
        gx, gy = GRIPS[GRIP[0]]
        kw["glasses"] = "off"
        kw.pop("finger", None)
        kw["look"] = (0.6 * _ease((tl - PHASES[0] + 0.12) / 0.12), 0.0)    # v7: she glances toward Don first
        if phase in ("forward", "out"):                     # head and shoulders go with the pull, then settle
            kw["lean"] = kw.get("lean", 0) + LEAN * math.sin(math.pi * (pu if phase == "forward" else 1 - pu) / 2)
        qx, qy = px, py
        pose = (-8, 0) + ik_out(px, py)                       # the elbow below the hand (audit: "lower the elbow")
        if phase == "reach":                                # v7: the reach in joint angles, rest (8, 0) to the
            u = _ease((tl - PHASES[0]) / (PHASES[1] - PHASES[0]))   # outer-elbow target: one swing up the side, the
            gx_, gy_ = GRIPS[GRIP[0]]                               # elbow out and below the hand all the way (a path
            tgt = ik_out(gx_, pm.HY + 9 + gy_)                      # through points flipped the elbow over the hand)
            a0 = (tgt[0] - 8 + 180) % 360 - 180
            a1 = (tgt[1] + 180) % 360 - 180
            ue = us = u                                      # v7c (Tomas, grill 1: "tiesiai prie veido"): elbow and
            #                                                  shoulder together (elbow-first lifted the hand over her head)
            pose = (-8, 0, 8 + a0 * us, a1 * ue)
            if REACH_OUTSIDE[0]:                             # v8: the hand goes up OUTSIDE her face to the temple
                p0, p2 = REST_HAND, (gx_ + REACH_END_OFF[0], pm.HY + 9 + gy_ + REACH_END_OFF[1])  # (the joint blend crossed her eye at 11.77 s)
                p1 = (max(p0[0], p2[0]) + REACH_OUT, p2[1] + 6.0)
                hxr, hyr = [(1 - u) ** 2 * q0 + 2 * u * (1 - u) * q1 + u * u * q2 for q0, q1, q2 in zip(p0, p1, p2)]
                pose = (-8, 0) + ik_out(hxr, hyr)
            qx, qy = None, None
        def run(pose_):                                     # the rig with her right hand captured, not drawn
            cap = []
            o_draw = hp.draw

            def dr(k_, g_, hx_, hy_, w_, skin_, d_, arm_):
                if g_ == "pinch":
                    cap.append((hx_, hy_, w_, skin_, d_, arm_, k_.c.get_matrix()))
                    return None
                return o_draw(k_, g_, hx_, hy_, w_, skin_, d_, arm_)
            hp.draw = dr
            hp.reset("quiet", "pinch")
            try:
                out_ = o_pam(k, x, feet, s, pose_, *a, **kw)
            finally:
                hp.draw = o_draw
                hp.reset("quiet", "quiet")
            return out_, cap
        c = k.c
        tx, ty = px, py
        if phase == "reach":
            cap0 = []
        else:
          c.push_group()                                      # v7: a dry run finds the pinch's contact offset, so
          try:                                              # the CONTACT (not the wrist) lands on the frame
              _, cap0 = run(pose)
          finally:
              c.pop_group()
        if phase in ("out", "held"):                        # joint angles, no point IK
            pose = (-8, 0) + out_pose(pu if phase == "out" else 1.0)
            cap0 = []
        if cap0:
            hx_, hy_, w_, _, d_, _, m_ = cap0[0]
            c.save(); c.set_matrix(m_)                       # the offset in device space, then in the rig's body units
            ax, ay = c.user_to_device(hx_, hy_)
            bx, by = c.user_to_device(hx_ + d_[0] * h9.RIM_X * w_, hy_ + d_[1] * h9.RIM_X * w_)
            c.restore()
            hb = c.device_to_user(ax, ay); cb = c.device_to_user(bx, by)
            ox, oy = (cb[0] - hb[0]) / s, (cb[1] - hb[1]) / s
            if DEBUG_OFF: print("OFF", phase, round(ox, 2), round(oy, 2))
            pose = (-8, 0) + ik_out(tx - ox, ty - oy)
        out, cap = run(pose)
        hx0, hy0 = out["head"]
        hx, hy, w, skin, d, arm, m = cap[0]
        c.save(); c.set_matrix(m)
        dx_, dy_ = c.user_to_device(hx + d[0] * h9.RIM_X * w, hy + d[1] * h9.RIM_X * w)
        c.restore()
        cx_, cy_ = c.device_to_user(dx_, dy_)               # the contact point, in this space
        cx, top = cx_ - gx * g * s, cy_ - gy * g * s        # the glasses hang from the contact by the grip
        if phase in ("reach", "grip"):                      # on her face until the pull
            cx, top, g = hx0, hy0 + 9 * s, 1.0
        don_in = tl > REFLECT_FROM and phase == "held"
        refl = (lambda c_, lx, ly: _don_face(c_, lx, ly)) if don_in else None
        th = 0.0
        if phase in ("out", "held"):
            vx, vy = COM[0] - gx, COM[1] - gy
            full = math.pi / 2 - math.atan2(vy, vx)
            full = (full + math.pi) % (2 * math.pi) - math.pi
            if phase == "out" and YAW[0]:
                th = HANG * full * _ease((pu - OUT_SPLIT) / (1 - OUT_SPLIT)) if pu > OUT_SPLIT else 0.0
            elif phase == "out":
                th = HANG * full * _ease(pu)
            else:
                tt = pu - 1.0
                th = HANG * full + 0.10 * math.exp(-tt * 7) * math.sin(tt * 20)
        c.save(); c.translate(cx_, cy_); c.rotate(th); c.translate(-cx_, -cy_)
        glasses(c, cx, top, g * s, temples, refl, yaw=yaw_of(phase, pu), pivot=cx_, held=phase in ("forward", "out", "held"))
        c.restore()
        u_r = (tl - PHASES[0]) / (PHASES[1] - PHASES[0])
        hpose = ("quiet" if u_r < REACH_SHAPE else "reach") if phase == "reach" else ("grip" if phase in ("grip", "forward") else "hold")
        c.save(); c.set_matrix(m)
        if hpose == "quiet":                                # relaxed on the way up; the beak opens near the face
            hp.draw(k, "quiet", hx, hy, w, skin, d, arm)
        else:
            h9.draw(c, hx, hy, w, skin, d, arm, hpose, rim=RIM[0])   # pinch v9.1, its pose for the phase, over the frame
        c.restore()
        out = dict(out)
        out["hands"] = [out["hands"][0], (-10000, -10000)]  # s4b's own reflection ovals land off-frame
        return out
    return [(ps, "pam", o_pam, pam)]
