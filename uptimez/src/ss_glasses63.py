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

GRIPS = {"hinge": (29.0, 1.0), "bridge": (0.0, -1.5), "rim": (17.0, 11.0), "c2": (21.0, 9.0)}   # on the glasses (body units, from the
GRIP = ["c2"]                                                                # bridge's centre at the lenses' top)
#                s4b clock: reach, grip, forward, out, held
PHASES = (0.36, 0.56, 0.62, 0.74, 0.90)
FORWARD = (2.0, 2.0, 1.18)       # off the face: down this far, toward Don this far (body units), and this much bigger
OUT_AT = (96.0, -206.0)          # held out at chest height toward Don (body units; the grip point)
REACH_VIA = (12.0, -200.0)       # the reach's curve passes here (body units)
REST_HAND = (52.0, -150.0)       # her right hand at rest (approx. the stand pose's hand)
LENS = (25.0, 10.0)
REFLECT_FROM = 1.10
HANG = 0.45                      # v6.3 C polish: once off the face the glasses turn about the pinch toward hanging
#   (a pinch holds them, so not all the way: this share of the free-hang angle), with a small damped swing on arrival
COM = (0.0, 6.0)                 # the glasses' centre of mass from the bridge (body units)
LEAN = 2.0                       # her head and shoulders tip this many degrees with the pull (forward phase)             # Don's face in the held lenses from this s4b time on


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _lerp(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def glasses(c, cx, top, g=1.0, temples="on", reflect=None):
    """Her half-moon reading glasses, front view, bridge centre at (cx, top), scale g. temples "on" (out to the hair)
    or "folded" (short, swung back behind the lenses). reflect: a callable drawing into a lens (cx, cy)."""
    lw, lh = LENS
    c.save(); c.translate(cx, top); c.scale(g, g)
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
    for sx in (-1, 1):
        if temples == "on":
            c.move_to(sx * 29, 1); c.line_to(sx * 42, 2); c.stroke()
        else:
            c.move_to(sx * 29, 1); c.line_to(sx * 21, 5); c.stroke()
    for sx in (-17, 17):
        _moon(c, sx, 0, lw, lh)
        c.set_source_rgba(0.90, 0.95, 1.0, 0.85); c.fill()
        if reflect is not None:
            c.save(); _moon(c, sx, 0, lw, lh); c.clip(); reflect(c, sx, 5); c.restore()
        c.save(); _moon(c, sx, 0, lw, lh); c.clip()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2.2)
        c.move_to(sx - 7, 9); c.line_to(sx - 1, 1); c.stroke()
        c.restore()
        _moon(c, sx, 0, lw, lh); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    c.move_to(-5, 1); c.curve_to(-2, -3, 2, -3, 5, 1); c.stroke()
    c.restore()


def _moon(c, cx, top, w, h):
    c.new_path(); c.move_to(cx - w / 2, top); c.line_to(cx + w / 2, top)
    c.curve_to(cx + w / 2, top + h * 1.2, cx - w / 2, top + h * 1.2, cx - w / 2, top); c.close_path()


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
        u = _ease((tl - r3) / (r4 - r3))
        return _lerp(fwd, OUT_AT, u), FORWARD[2], "on", "out", u
    return OUT_AT, FORWARD[2], "on", "held", 1.0 + (tl - r4)


def patch():
    """[(module, attr, old, new)] for s4b: ss_sb's Pam drawn with the pinch and these glasses."""
    import ss_sb as sb
    import hands_ps as hp
    import ss_hands6 as sh
    ps = sb.ps
    pm = ps.pm
    o_pam = ps.pam

    def pam(k, x, feet, s, pose, *a, **kw):
        tl = sh.sb_raw() - 8.0
        p = plan(tl)
        if p is None:
            kw["glasses"] = "off"
            out = o_pam(k, x, feet, s, pose, *a, **kw)
            hx0, hy0 = out["head"]
            glasses(k.c, hx0, hy0 + 9 * s, s)
            return out
        (px, py), g, temples, phase, pu = p
        gx, gy = GRIPS[GRIP[0]]
        kw["glasses"] = "off"
        kw.pop("finger", None)
        if phase in ("forward", "out"):                     # head and shoulders go with the pull, then settle
            kw["lean"] = kw.get("lean", 0) + LEAN * math.sin(math.pi * (pu if phase == "forward" else 1 - pu) / 2)
        pose = (-8, 0) + ik_in(px, py)                       # the elbow below the hand (audit: "lower the elbow")
        if phase == "reach":                                # the hand rises in front of her chest (a curve, IK
            u = _ease((tl - PHASES[0]) / (PHASES[1] - PHASES[0]))   # each frame, the elbow down): straight lines or
            gx_, gy_ = GRIPS[GRIP[0]]                               # joint angles swung the arm out sideways
            p0 = (40 + 96 * math.sin(math.radians(8)), pm.BT + 14 + 96 * math.cos(math.radians(8)))
            p2 = (gx_, pm.HY + 9 + gy_)
            p1 = REACH_VIA
            qx, qy = [(1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c_ for a, b, c_ in zip(p0, p1, p2)]
            pose = (-8, 0) + ik_in(qx, qy)
        hp.reset("quiet", "quiet" if phase == "reach" else "pinch")   # the hand closes on the frame on arrival
        try:
            out = o_pam(k, x, feet, s, pose, *a, **kw)
        finally:
            hp.reset("quiet", "quiet")
        hx, hy = out["hands"][1]
        cx, top = hx - gx * g * s, hy - gy * g * s           # the glasses hang from the pinch by the grip
        hx0, hy0 = out["head"]
        if phase in ("reach",):                             # still on her face while the hand comes up
            cx, top, g = hx0, hy0 + 9 * s, 1.0
        don_in = tl > REFLECT_FROM and phase == "held"
        refl = (lambda c, lx, ly: _don_face(c, lx, ly)) if don_in else None
        th = 0.0
        if phase in ("out", "held"):
            vx, vy = COM[0] - gx, COM[1] - gy
            full = math.pi / 2 - math.atan2(vy, vx)
            full = (full + math.pi) % (2 * math.pi) - math.pi
            if phase == "out":
                th = HANG * full * _ease(pu)
            else:
                tt = pu - 1.0
                th = HANG * full + 0.10 * math.exp(-tt * 7) * math.sin(tt * 20)
        c = k.c
        c.save(); c.translate(hx, hy); c.rotate(th); c.translate(-hx, -hy)
        glasses(c, cx, top, g * s, temples, refl)
        c.restore()
        if phase != "reach":
            sh.regrab(k, hx, hy, "pinch", 60 ** 2)          # her fingers over the frame
        out = dict(out)
        out["hands"] = [out["hands"][0], (-10000, -10000)]  # s4b's own reflection ovals land off-frame
        return out
    return [(ps, "pam", o_pam, pam)]
