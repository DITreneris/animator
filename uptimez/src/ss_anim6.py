"""ANIMATION v6 of "Secret Santa" (30 Nov): a new first second and a new last second. Wraps animation v5 (ss_anim5.py,
kept and unchanged; it wraps v4, v3, v2).

Why: two cold viewers on v5: the cold open "noise", nobody reads the lipstick, the loop "a mistake?". Tomas: open on
the payoff with a kiss to the camera; the first joke by 0:01; no glasses on her face; two quick stamps. Four boards and
their cold tests: uptimez/src/ss6_board.py (v4 read 2/2 without captions; the back of the tag read as "another card"
2/2, so here it is never turned).

  0.00  the signed tag to us in her hand (TO: DON (heart) / FROM: PAM), her lips ready
  0.10  she lifts it to her lips; it covers her mouth
  0.25  the kiss to the camera (the camera is the tag)
  0.42  the tag comes down with her print on it; she is pleased
  0.70  THUNK: the robot's arm bars DON (heart), in her hand
  0.90  THUNK: and the kiss
  1.05  she looks at what is left; 1.30: the film as v5 ("Sofia... do you think I could pull off nude?")
  the last second: a new signed tag comes up into her hand; the last frame is frame 0

Out: Sofia soft in the background, the small head from the side, the lipstick tube as the first thing to recognise.
Sound: ss_sound_v6.py. Module protocol for engine_v / engine_hd: PANELS, DURATION, RAW_T, shake.
"""
import contextlib
import math

import kit
import pam_ss as ps
import ss_anim5 as M5
import ss_sb as sb
import ss6_props as p6
from kit import W, H

DURATION = M5.DURATION
RAW_T = 0.0
OPEN = 1.30                                   # v5 from here on (its pull-out from Pam with the lipstick)
T_LIFT, T_KISS, T_DOWN, T_SHOW = 0.0, 0.25, 0.42, 0.50
T_HIT1, T_HIT2, T_LOOK = 0.70, 0.90, 1.05
SPOILER = False          # v7 (Tomas 1 Dec): the first second shows no stamps (the payoff stays for the end)
CAM_S, CAM_FEET = 1.18, 55
HELD = (58, 136, 1.05, 0.03)   # v7: smaller and higher, so its left edge is in frame for her hand
OPEN_GLASSES = "off"    # v6.2b: no folded glasses on the chain at her chest in the first and last second (lifting the
                        # tag uncovered them: "a hand with a white bowl, a spoon" 2/2)
TAG_BEHIND = False  # v7: the v9.1 pinch in front, visible (the tag "floats, no hand" 1/2)
PINCH_W = 21.0
HELD_H9 = True
END_RISE = 10.0   # the end's tag comes up this far (units); v13 measures it so her hand is in frame with it
END_FACES = ((0.12, "quiet"), (0.27, "hopeful"))   # then "decide" = frame 0's face
HELD_WRAP = True        # v12: wrap_palm on the tag's left edge (False: v7's pinch v9.1 at its bottom corner)
HELD_GRIP = (-30.0, 22.5)   # on the tag (tag units): its left edge, a little below the middle
HELD_W = 21.0   # v13 (Tomas 6 Dec; v12 cold test 2/2 "a sticker on a small fist"): 1.5x, the fingers read on a phone
HELD_ARM = -1
HELD_WRIST = -1.5708       # the hand turned on the edge (the forearm comes up from lower left, not level)
_TB = True       # v6.2: her hand behind the tag, held from below (a thumb window over the edge cut its outline)
PINCH = (-34, 12, (1.0, 0.05))         # the pinch on the tag (tag units) and her forearm's direction into it
PINK = (1.0, 0.94, 0.95)
SHOULDER, ELBOW = (99, 70), (97, 118)         # the robot's arm: one place, down the frame's right edge, under her face
U = sb.U

DON_LEGS = "cuffs"   # v8 (outside audit 08: "his trousers one rectangular block"): don_v4's own two legs and shoes
#   (its "cuffs" option, already in the rig), in every shot of Don. "block" = v7.
import don_v4 as _dv
_o_costume = _dv._costume


DON_BUCKLE = True   # v9 (v8 audit: "the grey polygon around the belt and crotch looks like an exposed rig component"):
#   the grey 14x16 plate over his 12-high belt, with v8's dark gap between the legs under it, becomes a small brass buckle


def _costume(stain, badge, name="DON", legs=None):
    base = _o_costume(stain, badge, name, legs or DON_LEGS)
    if not DON_BUCKLE:
        return base

    def hook(k, name_, p, bt, seed):
        base(k, name_, p, bt, seed)
        w = bt + 150
        kit.cut(k, [(-8, w - 10), (8, w - 10), (8, w - 6), (-8, w - 6)], _dv.SHIRT, shadow=False, outline=False)
        kit.cut(k, [(-9, w - 6), (9, w - 6), (9, w + 6), (-9, w + 6)], _dv.BELT, shadow=False, outline=False)
        if (legs or DON_LEGS) == "cuffs":
            kit.cut(k, [(-9, w + 6), (9, w + 6), (9, w + 10), (-9, w + 10)], _dv.KHAKI, shadow=False, outline=False)
        c = k.c
        c.set_source_rgb(*kit.INK); c.set_line_width(1.6)
        c.move_to(-9, w - 6); c.line_to(9, w - 6); c.move_to(-9, w + 6); c.line_to(9, w + 6); c.stroke()
        kit.rect(k, -6, w - 5, 12, 10, (0.80, 0.62, 0.22), seed + 63, shadow=False, lw=1.4)
        kit.rect(k, -3, w - 2, 6, 4, _dv.BELT, seed + 64, shadow=False, lw=1.0)
    return hook


_dv._costume = _costume

DESK_FILL = True   # v9 (v8 audit: "a turquoise gap through the wooden panel", 5.50-7.60 s): the desk's top, apron and panel
#   boil separately, so for a frame a sliver between them showed Sofía's blouse; a plain wood fill under them closes it
import ss_set as _S
_o_desk = _S.desk


def _desk(k, *a, **kw):
    if DESK_FILL:
        x0, x1 = _S.DESK
        c = k.c
        c.new_path(); c.rectangle(x0 + 4, _S.TABLE_TOP + 6, x1 - x0 - 8, _S.FEET + 8 - _S.TABLE_TOP)
        c.set_source_rgb(*_S.ts.WOOD_DARK); c.fill()
        b = k.boil
        k.boil = 0                                     # and the desk does not boil: one shape every frame (the audit)
        try:
            return _o_desk(k, *a, **kw)
        finally:
            k.boil = b
    return _o_desk(k, *a, **kw)


_S.desk = _desk


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _face(k, s, feet, face, look, kiss=None):
    out = ps.pam(k, 49, feet - ps.HY * s, s, "stand", face, look=look, glasses=OPEN_GLASSES)
    if kiss is not None:
        c = k.c
        hx, hy = out["head"]
        mx, my = hx, hy + 28.5 * s
        c.set_source_rgb(*ps.SKIN); c.rectangle(mx - 15 * s, my - 8 * s, 30 * s, 21 * s); c.fill()
        p6.lips6(c, mx, my, s, press=kiss)
    return out


def _held(k, state, bars=(), dy=0.0, grow=1.0):
    """The tag in her hand, by the canon (30 Nov): her forearm up from the frame's bottom edge, a `pinch` on the tag's
    near corner, drawn after the tag (the rules: a pinch on a tag's corner read 2/2; a clutch on a hanging sheet,
    "glued"). The hand is hands_ps's, after canon_hands.setup()."""
    import hands_ps as hp
    import pam_mf as pm
    x, y, sc, rot = HELD
    y += dy
    sc *= grow
    c = k.c
    if HELD_WRAP:
        tag_in_hand(k, x, y, sc, rot, lambda: p6.tag6(k, x, y, sc, rot=rot, bars=bars, state=state))
        return
    lx, ly, d = PINCH
    px, py = x + lx * sc, y + ly * sc
    if not TAG_BEHIND:                                                       # v7: pinch v9.1, its CONTACT on the tag's
        import hands_v9_pinch as h9                                          # bottom edge (the index over, the thumb
        px, py = px - d[0] * h9.RIM_X * PINCH_W, py - d[1] * h9.RIM_X * PINCH_W   # behind): the hand sits below it
    sx0, sy0 = px - d[0] * 70, py - d[1] * 70                                 # the sleeve, out of the frame's edge
    for col, lw in ((kit.INK, 21.5), (pm.PURPLE, 18.0)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(0)
        c.new_path(); c.move_to(sx0, sy0); c.line_to(px - d[0] * 22, py - d[1] * 22); c.stroke()
    if TAG_BEHIND:                                                           # v6.2: her fingers behind the tag (audit: they
        hp.draw(k, "pinch", px, py, 21, ps.SKIN, d, -1)                      # "wrap the edge" unnaturally)
        p6.tag6(k, x, y, sc, rot=rot, bars=bars, state=state)
        return
    p6.tag6(k, x, y, sc, rot=rot, bars=bars, state=state)
    if HELD_H9:                                                              # v12 (audit: "a fist under the card's corner"):
        import hands_v9_pinch as h9                                          # pinch v9.1 itself, its "hold" pose, the tag's
        h9.draw(c, px, py, PINCH_W, ps.SKIN, d, -1, "hold", rim=False)       # edge between the pads (as the glasses)
        return
    hp.draw(k, "pinch", px, py, PINCH_W, ps.SKIN, d, -1)


def _hit(k, key, lift, weight, slide=0.0):
    """slide: the stamp still to the right of its bar (it comes in from the side, low: never across her eyes)."""
    x, y, sc, rot = HELD
    bx, by = p6.bar_point(x, y, sc, key, rot)
    p6.robot_edge(k, (120, 62))
    p6.stamp_arm(k, bx + slide, by, lift, 0.50, shoulder=SHOULDER, weight=weight, elbow=ELBOW)


def opening(k, t):
    """The first OPEN seconds, in 98 x 174 units."""
    c = k.c
    c.set_source_rgb(*PINK); c.rectangle(-2, -2, 102, 180); c.fill()
    if T_KISS <= t < T_DOWN:                                   # the kiss to the lens
        u = (t - T_KISS) / (T_DOWN - T_KISS)
        _face(k, 2.3 + 0.25 * math.sin(math.pi * min(1, u * 1.4)), 40, "rest", (0, 0), kiss=1.0)
        return
    if t < T_KISS:                                             # the tag to us, then up to her lips
        u = ease((t - T_LIFT) / (T_KISS - T_LIFT))
        _face(k, CAM_S, CAM_FEET, "rest" if u < 0.3 else "proud", (0, 0), kiss=0.6 * u)
        _held(k, "signed", dy=-52 * u, grow=1 + 0.10 * u)
        return
    if t < T_SHOW:                                             # down again, her print on it
        u = ease((t - T_DOWN) / (T_SHOW - T_DOWN))
        _face(k, CAM_S, CAM_FEET, "proud", (0, 0))
        _held(k, "kissed", dy=-52 * (1 - u), grow=1.10 - 0.10 * u)
        return
    if not SPOILER:                                            # v7 (Tomas 1 Dec, "spoilerio pradžioj nereikia"): no
        look = (0.0, 0.0) if t < T_LOOK else (0.6 * ease((t - T_LOOK) / 0.15), 0.0)   # stamps; she is pleased with it,
        _face(k, CAM_S, CAM_FEET, "proud", look)                                       # then looks off right (the office)
        bob = 1.5 * math.sin(2 * math.pi * min(1.0, (t - T_SHOW) / 0.5)) if t < T_SHOW + 0.5 else 0.0
        _held(k, "kissed", (), dy=-bob)
        return
    bars = (("to",) if t >= T_HIT1 else ()) + (("kiss",) if t >= T_HIT2 else ())
    for th, amp in ((T_HIT1, 1.6), (T_HIT2, 2.2)):             # each THUNK jolts the frame
        if th <= t < th + 0.12:
            c.translate(0, amp * (1 - (t - th) / 0.12))
    face = "proud" if t < T_HIT1 else ("hurt" if t < T_LOOK else "incredulous")
    _face(k, CAM_S, CAM_FEET, face, (0, 0) if t < T_HIT1 else (0.1, 1.0))
    _held(k, "kissed", bars)
    if T_SHOW + 0.06 <= t < T_HIT2 + 0.22:                     # the arm: in, THUNK, across, THUNK, out
        if t < T_HIT1:
            u = ease((t - T_SHOW - 0.06) / (T_HIT1 - T_SHOW - 0.06))
            _hit(k, "to", 9 * (1 - u) + 5 * math.sin(math.pi * u), 0, slide=46 * (1 - u))
        elif t < T_HIT1 + 0.08:
            _hit(k, "to", 0, 2)
        elif t < T_HIT2:
            u = (t - T_HIT1 - 0.08) / (T_HIT2 - T_HIT1 - 0.08)
            _hit(k, "kiss" if u > 0.5 else "to", 9 * math.sin(math.pi * u) + 3, 0)
        elif t < T_HIT2 + 0.10:
            _hit(k, "kiss", 0, 3)
        else:
            _hit(k, "kiss", 6, 0, slide=60 * ease((t - T_HIT2 - 0.10) / 0.12))


def tag_in_hand(k, x, y, sc, rot, draw_tag, grip=None, wrist=None):
    """v13: her wrap_palm on a tag's bottom edge (HELD_GRIP in tag units), the forearm out of the frame's bottom edge;
    draw_tag draws the tag between the hand's back and front. Used by the opening, the end and shot 14."""
    import hands_v6 as h6
    import pam_mf as pm
    c = k.c
    gx, gy = grip or HELD_GRIP
    ca, sa = math.cos(rot), math.sin(rot)
    ex, ey = x + (gx * ca - gy * sa) * sc, y + (gx * sa + gy * ca) * sc
    ang = math.pi / 2 + rot + (HELD_WRIST if wrist is None else wrist)
    wx, wy = h6.wrap_wrist_anchor(ex, ey, HELD_W * sc / 1.05, ang, HELD_ARM)
    w = HELD_W * sc / 1.05
    dxa, dya = wx - ex, wy - ey
    nn = math.hypot(dxa, dya) or 1.0
    for col, lw in ((kit.INK, 21.5 * w / HELD_W), (pm.PURPLE, 18.0 * w / HELD_W)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(0)
        c.new_path(); c.move_to(wx + dxa / nn * 80, wy + dya / nn * 80); c.line_to(wx + dxa / nn * 6, wy + dya / nn * 6); c.stroke()
    h6.wrap_palm(c, ex, ey, w, ang, ps.SKIN, HELD_ARM, "back")
    draw_tag()
    h6.wrap_palm(c, ex, ey, w, ang, ps.SKIN, HELD_ARM, "front")


def ending(k, tl):
    """The last second: a new signed tag comes up into the frame; from 0.5 s the drawing is frame 0."""
    c = k.c
    c.set_source_rgb(*PINK); c.rectangle(-2, -2, 102, 180); c.fill()
    u = ease(tl / 0.45)
    if u < 1:
        fc = "decide"
        for t1, f in END_FACES:                    # v12 (audit: "only the mouth changes"): brows and eyes first
            if tl < t1:
                fc = f
                break
        _face(k, CAM_S, CAM_FEET, fc, (0.1, 0.6 * (1 - u)))
        _held(k, "signed", dy=END_RISE * (1 - u))
    else:
        opening(kit.Ctx(c, 0), 0.0)                 # frame 0's own drawing (its boil too): the loop joins on one picture


def _screen(k, tl, dur, draw):
    """Screen space: the engine's 3 % push taken out, so the last frame can be frame 0 to the pixel."""
    c = k.c
    push = 1 + 0.03 * (tl / dur)
    c.save(); c.translate(W / 2, H / 2); c.scale(1 / push, 1 / push); c.translate(-W / 2, -H / 2)
    c.scale(U, U)
    try:
        draw()
    finally:
        c.restore()


def _first(a0, a1, old):
    def g(k, t, tl):
        if t < OPEN:
            return _screen(k, tl, a1 - a0, lambda: opening(k, t))
        return old(k, t, tl)
    g.__name__ = old.__name__
    return g


def _last(a0, a1, old):
    def g(k, t, tl):
        return _screen(k, tl, a1 - a0, lambda: ending(k, tl))
    g.__name__ = old.__name__
    return g


PANELS = list(M5.PANELS)
PANELS[0] = (PANELS[0][0], PANELS[0][1], _first(*PANELS[0]))
PANELS[-1] = (PANELS[-1][0], PANELS[-1][1], _last(*PANELS[-1]))

HANDS = [True]          # 30 Nov (Tomas: "perdaryk"): every hand in the film by the canon (ss_hands6.py)


TAIL_MAX = 95           # v6.2 (audit: "per ilgos rodyklės"): a bubble's tail at most this long (540 px); it points at
                        # the speaker and stops short


@contextlib.contextmanager
def _short_tails():
    import xmas_bubbles as xb
    old = xb._tail

    def tail(c, bx, by, bw, bh, ax, ay, width=13):
        p = old(c, bx, by, bw, bh, ax, ay, width)
        mx, my = (p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2
        L = math.hypot(ax - mx, ay - my)
        if L > TAIL_MAX:
            p[1] = (mx + (ax - mx) * TAIL_MAX / L, my + (ay - my) * TAIL_MAX / L)
        return p
    xb._tail = tail
    try:
        yield
    finally:
        xb._tail = old


def _canon(fn):
    def g(k, t, tl):
        if not HANDS[0]:
            with _short_tails():
                return fn(k, t, tl)
        import ss_hands6 as sh
        sh.setup()
        import ss_mid62 as mid
        with sh.frame(), sh.shot(fn.__name__), _short_tails(), mid.frame(fn.__name__):
            return fn(k, t, tl)
    g.__name__ = fn.__name__
    return g


PANELS = [(a0, a1, _canon(fn)) for a0, a1, fn in PANELS]

# v6.2b (Tomas 30 Nov, the frame-by-frame audit; promised in v6's scope): "He won't." held. It was on screen 0.67 s
# (37.30-37.97) before the tags insert cut it off. The film holds the last frame before the insert WONT_HOLD s longer
# (the robot's beat of silence after the line), and everything after it moves that much later. ss_sound_v6.R moves
# the same way.
WONT_AT, WONT_HOLD = 1139 / 30.0, 16 / 30.0


def _later(a0, a1, fn):
    """One panel per shot (the engine's 3 % push runs over the whole shot): the shot that holds is WONT_HOLD longer."""
    if a1 <= WONT_AT:
        return [(a0, a1, fn)]
    if a0 >= WONT_AT:
        def g(k, t, tl):
            return fn(k, t - WONT_HOLD, tl)
        g.__name__ = fn.__name__
        return [(a0 + WONT_HOLD, a1 + WONT_HOLD, g)]
    stop = WONT_AT - 2 / 30.0                       # the last drawing before the insert (the engine's t is on 12 fps)

    def held(k, t, tl):
        if t < stop:
            return fn(k, t, tl)
        if t < stop + WONT_HOLD:
            return fn(k, stop, stop - a0)
        return fn(k, t - WONT_HOLD, t - WONT_HOLD - a0)
    held.__name__ = fn.__name__
    return [(a0, a1 + WONT_HOLD, held)]


PANELS = [p for row in PANELS for p in _later(*row)]
DURATION = round(DURATION + WONT_HOLD, 4)


def shake(t):
    if t >= WONT_AT - 2 / 30.0:                            # v6.2b: the hold after "He won't."
        t = WONT_AT - 2 / 30.0 if t < WONT_AT - 2 / 30.0 + WONT_HOLD else t - WONT_HOLD
    return 0 if t < OPEN else M5.shake(t)


# v7 (Tomas 1 Dec, "tobulinam"; the outside audit: the glasses off "needs about 1 s", it had 0.6): the film runs slower
# over Pam's glasses-off (s4b) by STRETCH s; everything after moves that much later. ss_sound_v6.R moves the same way.
G0, G1, STRETCH = 11.40, 12.20, 0.45


def warp(t):
    """Film time (v7) -> film time before the stretch."""
    if t < G0:
        return t
    if t < G1 + STRETCH:
        return G0 + (t - G0) * (G1 - G0) / (G1 - G0 + STRETCH)
    return t - STRETCH


def unwarp(t):
    if t < G0:
        return t
    if t < G1:
        return G0 + (t - G0) * (G1 - G0 + STRETCH) / (G1 - G0)
    return t + STRETCH


def _stretched(a0, a1, fn):
    def g(k, t, tl):
        to = warp(t)
        return fn(k, to, to - a0)
    g.__name__ = fn.__name__
    return (unwarp(a0), unwarp(a1), g)


PANELS = [_stretched(*p) for p in PANELS]
DURATION = round(DURATION + STRETCH, 4)
_shake6 = shake


def shake(t):
    return _shake6(warp(t))
