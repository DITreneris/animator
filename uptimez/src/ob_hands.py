"""THE ONBOARDING v22: every hand through the canon (Tomas 7 Dec: "as tau daviau aiskius canon").

The canon is DITreneris/uptimez docs/rules-hands-and-phones.md, wired once by canon_hands.setup(): hands_lr (left and
right), the class sheet v4 (phone v4c), `relax` -> `quiet`, the 30 Nov rows (palm, fist v6, tapered wrist, board_two)
and pinch v9.1. v21 drew only four jobs by the canon; every other hand was kit's ball. Here:

  1 one hand      kit.HAND is hand() below, so every rig arm that ends through kit.HAND (kit.arm, acts_ob.arm for Don
                  and Pam, cand_bc.limb for the Client) ends in hands_ps.draw with the shot's row, not a ball.
  2 Sofia         sofia_v4._arm drew its own ball and a red nail dot; it ends in the same hand (her nails as the canon
                  draws them: none).
  3 the rows      JOB[(who, side)] -> a row of the table; unset is `quiet` (the canon's rest). ob_anim sets it per shot.
  4 the gate      qa_ob_hands sees hands_ps.draw as an arm's hand (it wraps the rig arms), so the gate is unchanged.

Opt-in: ob_anim (V >= v22) calls setup(). v19 and v21 never import this file (the freeze rule).
"""
import math

import kit

_SET = [False]
WHO = [None]                       # the figure being drawn: "don", "pam", "client", "sofia" (ob_anim's wrappers set it)
JOB = {}                           # (who, side) -> row; side -1 the screen-left hand
# ONE SIZE PER PERSON (Tomas 7 Dec 17:41, hands plan v2): the hand's w in the canon's units against the head's width.
# Every hand of a person, whatever row or function draws it, gets the same w; the functions' own factors are the canon's
# (bp_hand_rows_films: wrap_palm 0.8 w, phone_grip s = w / 17 x 0.62). qa_ob_hand_size.py is the gate.
TARGET = {"don": 0.244, "client": 0.303, "pam": 0.215, "sofia": 0.215}
#   the Client 0.303, not 0.244 (Tomas 7 Dec 18:40, "KODEL ... SUPISAI KLIENTO RANKAS"): his rig's arms are twice as thick
#   as kit's (forearm 39 at a head of 107); at 0.244 his hand came out of the sleeve thinner than the cuff. 0.303 is v21's
#   hand after the 7 Dec review (20 % smaller), the one Tomas saw, as wide as his cuff
HEAD_LOCAL = {"don": 100.0, "pam": 100.0, "sofia": 100.0, "client": 97.0 * 1.10}   # head width in each rig's own units
SKINS = {}                         # skin -> who (filled in setup)
DEVW = {}                          # this frame: who -> his hand's w in device px (from his rig's hands, or an insert's anchor)


def _sc(c):
    xx, yx, xy, yy, _x0, _y0 = c.get_matrix()
    return math.sqrt(abs(xx * yy - xy * yx)) or 1.0


def rig_w(who):
    """the hand's w in that person's rig units"""
    return TARGET[who] * HEAD_LOCAL[who]


def who_of(skin, k=None, x=None, y=None):
    """the person by skin colour; else the person being drawn (a check that repaints skins), else the nearest hand's"""
    try:
        w = SKINS.get(tuple(round(float(v), 3) for v in skin[:3]))
    except Exception:
        w = None
    if w is None and WHO[0] in TARGET:
        w = WHO[0]
    if w is None and k is not None and SEEN:
        p = k.c.user_to_device(x, y)
        e = min(SEEN, key=lambda e: (e[0][0] - p[0]) ** 2 + (e[0][1] - p[1]) ** 2)
        w = e[6]
    return w


def note(k, who, w_local):
    """an anchor: here (this context) that person's hand is w_local wide (an insert: the held thing sets its scale)"""
    DEVW[who] = w_local * _sc(getattr(k, "c", k))


def w_here(k, who, via=None):
    """that person's hand w in the current context's units: from his own hands drawn this frame, or from another
    person's in the same insert (via), else his rig's units (the caller is inside his rig)"""
    sc = _sc(getattr(k, "c", k))
    if who in DEVW:
        return DEVW[who] / sc
    if via is not None and via in DEVW:
        return DEVW[via] * rig_w(who) / rig_w(via) / sc
    return rig_w(who)


PLAN = []                          # rows for the next hands a rig draws, in its drawing order; empty: `quiet`
#   "none": the arm ends with no hand here, a row drawn over the thing held does the hand (clutch, a phone grip)
#   ("wrap", ang): wrap_palm's part "back" here (before the thing held); wrap_front() after it


NOHAND = [False]
SIDE_ROW = {}                      # Sofia's arms by shoulder: -1 her screen-left arm (SH[0]), 1 the other


def plan(*rows):
    PLAN[:] = list(rows)


def hand(k, hx, hy, w, skin, seed, d, side):
    import hands_ps as hp
    arm = 1 if k.c.user_to_device_distance(-d[0], -d[1])[0] > 0 else -1        # the side the forearm leaves on
    p = k.c.user_to_device(hx, hy)
    who = WHO[0] or who_of(skin)
    w_t = rig_w(who) if who in TARGET else w * 1.25    # one size per person (rig units); else hands_ps.hand's own
    if who in TARGET:
        note(k, who, w_t)
    if NOHAND[0]:
        return None                                    # a pass the rig draws over again (pam_mf: kit.person, then the arms)
    sarm = screen_side(k, side)                        # the canon's arm: the screen side, not kit's elbow-bend sign
    again = [e for e in SEEN if abs(e[0][0] - p[0]) < 2 and abs(e[0][1] - p[1]) < 2 and e[2] not in ("none", "hidden")]
    g = again[-1][2] if again else (PLAN.pop(0) if PLAN else "quiet")     # a rig that draws an arm twice keeps its row
    SEEN.append((k.c.user_to_device(hx, hy), arm, g, k.c.user_to_device_distance(*d), side, sarm, who))
    if g in ("none", "hidden"):                        # "hidden": in a pocket (no bare wrist ends in the air: client_limb)
        return None
    if isinstance(g, tuple) and g[0] == "dir":             # ("dir", row, (dx, dy)): the wrist bent, the hand along that
        g, d = g[1], g[2]                                  # direction (Pam's "wait" finger: up and a little out)
    if isinstance(g, tuple) and g[0] == "up":              # ("up", row): the wrist bent, the fingers straight up (a palm
        g, d = g[1], (0.0, -1.0)                           # under a thing's bottom edge: uptimez PR #24's frame row)
    if isinstance(g, tuple) and g[0] == "roll":        # ("roll", mx, my, a): a roll the rig drew BEFORE the hands (its
        import canon_hands                             # middle, its angle from the vertical): wrap_palm round its axis
        dx_, dy_ = -math.sin(g[3]), math.cos(g[3])     # where the hand meets it, back and front in one go (the roll is
        t_ = (hx - g[1]) * dx_ + (hy - g[2]) * dy_     # already under the hand). 7 Dec: `quiet` beside the roll let it
        cx_, cy_ = g[1] + t_ * dx_, g[2] + t_ * dy_    # hang loose ("ieina kreivai")
        ang_ = math.atan2(dy_, dx_)
        canon_hands.wrap_palm(k.c, cx_, cy_, 0.8 * w_t, ang_, skin, arm, part="back")
        return canon_hands.wrap_palm(k.c, cx_, cy_, 0.8 * w_t, ang_, skin, arm, part="front")
    if isinstance(g, tuple) and g[0] == "wrap":
        import canon_hands
        return canon_hands.wrap_palm(k.c, hx, hy, 0.8 * w_t, g[1], skin, arm, part="back")
    arm = sarm
    if isinstance(g, tuple) and g[0] == "prop":        # ("prop", row, fn): a thing held, drawn in this hand's coordinates
        import hands_v9_pinch as h9                    # before the fingers (canon "Holding and moving things": the prop in
        n_ = math.hypot(*d) or 1.0                     # the rig's hand, the object first, the fingers over it; the thing
        ux_, uy_ = d[0] / n_, d[1] / n_                # starts at the contact and runs away from the hand). 7 Dec: 7.1's
        cx_, cy_ = hx + ux_ * h9.RIM_X * w_t, hy + uy_ * h9.RIM_X * w_t     # card was drawn in the scene, the hand
        g[2](k, cx_, cy_, math.atan2(uy_, ux_), w_t, arm)                   # dragged onto it: a second forearm
        CONTACT[0] = k.c.user_to_device(cx_, cy_)
        g = g[1]
    import hands_lr
    key = KEY.get(WHO[0], 90) + 100 * INST.get(WHO[0], 0) + (0 if arm < 0 else 1)
    hands_lr._IDX[0] = key
    dd = k.c.user_to_device_distance(*d)
    lvl = 1 if dd[1] > 0 else -1                          # below or above level, on screen
    if hands_lr._SHOT[0] is not None and LEVEL.get(key, lvl) != lvl:
        hands_lr._SHOT[0].pop(key, None)                  # canon: the side changes only when the forearm crosses level
        CROSSED.add((hands_lr._FRAME[0], key))            # (a gate reading "changed sides" here is told it is the canon's)
    LEVEL[key] = lvl   # a hand's side is kept by who and which arm,
    return hp.draw(k, g, hx, hy, w_t, skin, d, arm)    # (the side key is kept by who and which arm, not by drawing order)


KEY = {"don": 10, "pam": 20, "client": 30, "sofia": 40}
LEVEL = {}
CROSSED = set()                    # (hands_lr frame, hand key) where a forearm crossed level and its thumb changed side
INST = {}                          # which drawing of that person in this frame (the Client and his portrait in 10.4, 10.5)


def tag(name, f):
    """f draws `name`: its hands are that person's (the rows, the side key, the gates)."""
    def g(*a, **kw):
        outer = WHO[0] is None
        old = WHO[0]; WHO[0] = name
        if outer:
            INST[name] = INST.get(name, -1) + 1
        try:
            return f(*a, **kw)
        finally:
            WHO[0] = old
            if outer:
                PLAN[:] = []
    g.__name__ = getattr(f, "__name__", name)
    return g


def screen_side(k, fallback):
    """The canon's `arm`: the screen side of the arm about its figure (-1 screen-left). Not kit's elbow-bend sign (rules,
    "The hand itself": of_cast.quiet_hand's fault). The rig's arm function has the shoulder x in its figure's units."""
    import inspect
    f = inspect.currentframe().f_back.f_back
    for _ in range(3):
        if f is None:
            break
        sx = f.f_locals.get("sx")
        if isinstance(sx, (int, float)) and sx != 0:
            dx = k.c.user_to_device_distance(sx, 0)[0]
            return 1 if dx > 0 else -1
        f = f.f_back
    return fallback


CONTACT = [None]                   # the device point of the last prop's contact (a scene places what it touches there)
SEEN = []                          # (device point, forearm side, row, forearm d, kit side, screen side, who) this frame


def _arm_at(k, hx, hy):
    p = k.c.user_to_device(hx, hy)
    best = min(SEEN, key=lambda e: (e[0][0] - p[0]) ** 2 + (e[0][1] - p[1]) ** 2, default=None)
    return best[1] if best else 1


def _near(k, hx, hy):
    p = k.c.user_to_device(hx, hy)
    return min(SEEN, key=lambda e: (e[0][0] - p[0]) ** 2 + (e[0][1] - p[1]) ** 2, default=None)


def pinch(k, hx, hy, w, skin, pose="hold"):
    """Row pinch v9.1 at a hand the rig drew with "none": its forearm direction from that hand, its side the screen side
    of that arm (7 Dec: e[4], kit's elbow-bend sign, drew 7.1's and 8.5-9.1's pinches as the other hand). w: unused,
    the person's one size."""
    import canon_hands
    e = _near(k, hx, hy)
    dd = e[3]
    m = k.c.get_matrix(); m.invert()
    d = m.transform_distance(*dd); n = math.hypot(*d) or 1.0
    m2 = k.c.get_matrix()
    sarm = e[5] * (-1 if m2[0] < 0 else 1)            # the screen side, in this context's x (a mirrored figure)
    return canon_hands.pinch(k, hx, hy, w_here(k, e[6] or who_of(skin, k, hx, hy)), skin, (d[0] / n, d[1] / n), sarm, pose=pose)


def pinch_contact(k, hx, hy, skin):
    """where pinch() at (hx, hy) holds (between its pads) and the forearm's angle, in this context's units: the thing
    held starts there and runs on along the forearm (7 Dec: Pam's strip was drawn from her wrist, under the hand)"""
    import hands_v9_pinch as h9
    e = _near(k, hx, hy)
    m = k.c.get_matrix(); m.invert()
    d = m.transform_distance(*e[3]); n = math.hypot(*d) or 1.0
    w = w_here(k, e[6] or who_of(skin, k, hx, hy))
    return hx + d[0] / n * h9.RIM_X * w, hy + d[1] / n * h9.RIM_X * w, math.atan2(d[1], d[0])


def wrap_front(k, hx, hy, w, ang, skin, d=None):
    """the front pass of a wrap whose back pass hand() drew: the same size (w unused)."""
    import canon_hands
    arm = _arm_at(k, hx, hy)
    canon_hands.wrap_palm(k.c, hx, hy, 0.8 * w_here(k, who_of(skin, k, hx, hy)), ang, skin, arm, part="front")


def clutch(k, x, y, w, skin, arm, via=None, who=None):
    """row clutch at the person's one size (w unused); via: an insert's other person, whose hand sets the scale"""
    import canon_hands
    canon_hands.clutch(k, x, y, w_here(k, who or who_of(skin, k, x, y), via=via), skin, arm)


def _sofia_arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
    """Sofia's arm by the canon (TAPER + ELBOW): the blouse's rolled sleeve to the elbow, the bare forearm narrowing to
    the wrist, a crease at a bend; the hand through hand() (her red nail dot is not a canon row)."""
    import sofia_v4 as sv
    from kit import cut
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    (ex, ey), (hx, hy), d2 = tapered(k, sx, sy, a1, a2, ln, ln, w + 3, w + 1, w - 4, sv.BLOUSE, sv.SKIN)
    ang = math.atan2(ey - sy, ex - sx)                # the rolled cuff at the elbow
    nx, ny = -math.sin(ang) * (w / 2 + 2.5), math.cos(ang) * (w / 2 + 2.5)
    cx, cy = ex - (ex - sx) * 0.14, ey - (ey - sy) * 0.14
    cut(k, [(cx + nx, cy + ny), (ex + nx * 0.9, ey + ny * 0.9), (ex - nx * 0.9, ey - ny * 0.9), (cx - nx, cy - ny)], sv.BLOUSE,
        shadow=False, lw=2)
    row = SIDE_ROW.get(1 if sx > 0 else -1)
    if row is not None:
        PLAN.insert(0, row)
    hand(k, hx, hy, w, sv.SKIN, seed, d2, 1 if sx > 0 else -1)
    return hx, hy

def tapered(k, sx, sy, a1, a2, ln1, ln2, ws, we, ww, col_up, col_fore, crease=True):
    """The canon's arm (rules "The arm", rv_hands TAPER + ELBOW) for a rig that draws its own two-bone arm: a rounded
    shoulder, the upper arm ws -> we, a round elbow, the forearm we -> ww (narrower than it), and at a bend over 15 deg
    a crease at the elbow's inside corner. Returns the elbow, the hand and the forearm's direction."""
    from kit import cut, ellipse
    c = k.c
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    d1, d2 = d(a1), d(a1 + a2)
    ex, ey = sx + d1[0] * ln1, sy + d1[1] * ln1
    hx, hy = ex + d2[0] * ln2, ey + d2[1] * ln2

    def piece(ax, ay, bx, by, w0, w1, col):
        g = math.atan2(by - ay, bx - ax)
        nx, ny = -math.sin(g), math.cos(g)
        cut(k, [(ax + nx * w0 / 2, ay + ny * w0 / 2), (bx + nx * w1 / 2, by + ny * w1 / 2), (bx - nx * w1 / 2, by - ny * w1 / 2),
                (ax - nx * w0 / 2, ay - ny * w0 / 2)], col, shadow=False, lw=2)
    piece(ex, ey, hx, hy, we, ww, col_fore)                    # the forearm first: the sleeve's elbow over its top
    piece(sx, sy, ex, ey, ws, we, col_up)
    c.new_path(); c.arc(ex, ey, we / 2 - 1.0, 0, 2 * math.pi); c.set_source_rgb(*col_up); c.fill()   # the round elbow
    c.set_source_rgb(0.12, 0.10, 0.10); c.set_line_width(2.0)
    c.new_path(); c.arc(ex, ey, we / 2, 0, 2 * math.pi)
    c.save(); c.clip_preserve(); c.restore()
    # the outline of the elbow's outer side only (the inner side is the crease)
    turn = d1[0] * d2[1] - d1[1] * d2[0]
    sg = 1 if turn >= 0 else -1
    b1 = math.atan2(-sg * (d1[0]), sg * d1[1])
    c.new_path(); c.arc(ex, ey, we / 2, b1 - 1.4, b1 + 1.4) if False else None
    if crease and abs(a2) > 15:
        n1, n2 = (-d1[1], d1[0]), (-d2[1], d2[0])
        mx, my = n1[0] + n2[0], n1[1] + n2[1]
        m = math.hypot(mx, my) or 1.0
        ix, iy = ex + sg * mx / m * we / 2, ey + sg * my / m * we / 2
        vx, vy = (ex - ix) / (we / 2), (ey - iy) / (we / 2)
        ln_ = we / 2 * (1.3 if abs(a2) > 30 else 0.8)
        c.new_path(); c.set_line_cap(1); c.move_to(ix + vx * 1.5, iy + vy * 1.5); c.line_to(ix + vx * ln_, iy + vy * ln_)
        px, py = -vy, vx
        o = 3.2 * (1 if (px * d2[0] + py * d2[1]) > 0 else -1)
        c.move_to(ix + vx * 2 + px * o, iy + vy * 2 + py * o); c.line_to(ix + vx * ln_ * 0.6 + px * o, iy + vy * ln_ * 0.6 + py * o)
        c.stroke()
    return (ex, ey), (hx, hy), d2


def client_limb(k, sx, sy, a1, a2, ln1, ln2, w1, w2, col1, col2, skin, hand_r, seed, hand_first=False, **kw):
    """cand_bc.limb for the Client, by the canon: tapered, a real elbow; the hand through hand()."""
    import client_ob as co
    hidden = bool(PLAN) and PLAN[0] == "hidden"        # the hand is inside a pocket: the sleeve runs into it, as the rig's
    SKIP.clear()
    if WRIST[0] and hand_r == co.HAND and not hidden:  # 8 Dec (Tomas: "negerai sujungimas laikrodžio ramybės būsenoje"):
        w = rig_w("client")                            # the rig put its cuff 25 and its watch 16 behind the hand POINT, made
        back = -SLEEVE_END * w                         # for a ball hand centred there. The canon's hand STARTS at that point,
        _e, (qx, qy), d2 = tapered(k, sx, sy, a1, a2, ln1, ln2 - back, w1 + 3, w2 + 1, w2 - 4, col1, col2)   # so they sat
        hx, hy = qx + d2[0] * back, qy + d2[1] * back  # mid-forearm (first on the sleeve; then, the sleeve cut back to the
        #   cuff, "the hand comes out of the elbow": hand check 3). Now: the sleeve to 0.60 w behind the hand (two thirds of
        #   the forearm), the cuff over its end, the watch on the hand's own wrist, the hand. Drawn here; the rig's own cuff,
        #   strap and watch face are dropped (SKIP)
        hand_wrist(k, "client", hx, hy, d2, w, "skin", skin=skin)
        hand(k, hx, hy, hand_r / 0.6 * 0.8, skin, seed, d2, 1 if a2 >= 0 else -1)
        hand_wrist(k, "client", hx, hy, d2, w, "worn", worn=sx > 0)
        SKIP.update({"cuff": 1, "strap": 1 if sx > 0 else 0, "face": 2 if sx > 0 else 0})
        return hx, hy
    _e, (hx, hy), d2 = tapered(k, sx, sy, a1, a2, ln1, ln2, w1 + 3, w2 + 1, w2 - 6, col1, col2)
    hand(k, hx, hy, hand_r / 0.6 * 0.8, skin, seed, d2, 1 if a2 >= 0 else -1)   # (the size is his one size: hand())
    return hx, hy


WRIST = [False]                                        # opt-in (v22): the Client's sleeve ends at his cuff
SKIP = {}                                              # the rig's next cuff, strap and watch-face drawings are not drawn
SLEEVE_END, CUFF, WATCH = -0.60, (-0.92, -0.55), -0.27  # along the forearm from the hand point, in hand widths (the cuff
#   reaches back past the round end of the canon hand's own wrist, 0.85 w behind the point: at -0.78 a skin half-disc
#   showed on the sleeve behind it: hand check 4)


def hand_wrist(k, who, hx, hy, d, w, part, skin=None, worn=True):
    """The Client's wrist at a rig hand: part "skin" (before the hand): the bare wrist from under the sleeve to the hand
    point; "worn" (after it): the white cuff over the sleeve's end and, worn=True, the watch on the wrist."""
    import client_ob as co
    px, py = -d[1], d[0]
    P = lambda a, b: (hx + (d[0] * a + px * b) * w, hy + (d[1] * a + py * b) * w)
    u = w / rig_w(who)
    if part == "skin":
        kit.cut(k, [P(CUFF[0] + 0.10, 0.33), P(-0.30, 0.31), P(0.05, 0.21), P(0.05, -0.21), P(-0.30, -0.31), P(CUFF[0] + 0.10, -0.33)],   # starts UNDER the cuff
                skin if skin is not None else co.SKIN, shadow=False, lw=2.0 * u)
        return
    kit.cut(k, [P(CUFF[0], 0.59), P(CUFF[1], 0.56), P(CUFF[1], -0.56), P(CUFF[0], -0.59)], co.SHIRT, shadow=False, lw=1.8 * u)
    if worn:
        kit.cut(k, [P(WATCH - 0.15, 0.375), P(WATCH + 0.15, 0.36), P(WATCH + 0.15, -0.36), P(WATCH - 0.15, -0.375)], co.STEEL,
                shadow=False, lw=1.4 * u)
        bx, by = P(WATCH, 0.0)
        kit.ellipse(k, bx, by, 0.30 * w, 0.30 * w, co.GOLD, 918, shadow=False, lw=1.6 * u)
        kit.ellipse(k, bx, by, 0.19 * w, 0.19 * w, (0.10, 0.16, 0.14), 919, shadow=False, lw=1.0 * u)


class _NoOil:
    """The Client's rig strokes oil creases over its own ball hand (rgba OIL, 0.75). On the canon's hand they are a
    second drawing on the hand: this context drops exactly those strokes and passes everything else to cairo."""
    def __init__(self, c, oil):
        self._c, self._oil, self._skip = c, oil, False

    def set_source_rgba(self, r, g, b, a=1.0):
        self._skip = (r, g, b) == tuple(self._oil) and abs(a - 0.75) < 1e-6
        return self._c.set_source_rgba(r, g, b, a)

    def set_source_rgb(self, *a):
        self._skip = False
        return self._c.set_source_rgb(*a)

    def stroke(self):
        if self._skip:
            return self._c.new_path()
        return self._c.stroke()

    def __getattr__(self, n):
        return getattr(self._c, n)


def client_canon(f):
    """client_ob.client by the canon, without editing it: its hands' rows (`palm` for its "offer", none in the pocket),
    no own open-hand overlay (the "offer" pose passed as its angles), no oil creases on the hand."""
    import client_ob as co

    def g(k, x, feet, s=1.0, pose="arrive", *a, **kw):
        if not PLAN:
            rolled = kw.get("roll") if kw.get("roll") is not None else (isinstance(pose, str) and pose in co.CARRIES)
            left = "fist" if rolled else "quiet"           # the roll under his arm runs along the forearm into the
            #   hand (client_ob draws it before the arms): a fist closed round its end, the end showing below it, as v19's
            #   ball read. 7 Dec: `quiet` beside it let it hang loose ("ieina kreivai"); wrap_palm takes a handle across
            #   the forearm, not along it
            plan(left, "none" if (isinstance(pose, str) and pose in co.IN_POCKET) else "palm" if pose == "offer" else "quiet")
        if pose == "offer":
            if kw.get("roll") is None and len(a) < 6:
                kw["roll"] = True                          # CARRIES: the roll under the other arm, as the string gave it
            pose = co.POSES["offer"]
        real = k.c
        k.c = _NoOil(real, co.OIL)
        try:
            return f(k, x, feet, s, pose, *a, **kw)
        finally:
            k.c = real
    return g


def setup():
    if _SET[0]:
        return
    import of_scenes                                   # noqa: F401 first: it sets kit.HAND to of_cast's cartoon hand on
    #                                                    import, and client_of reads client_ob.client's source (unpatched)
    import canon_hands
    canon_hands.setup(edition="2026-12-10")
    kit.HAND[0] = hand
    import rv_hands, acts_ob as _ac, client_ob as _co
    _ac.arm = rv_hands.arm_tapered                     # canon "The arm": TAPER, SHOULDER, ELBOW (episode 16's own)
    _co.limb = client_limb
    # client_ob.cut is wrapped below. The wrapper calls kit.cut by NAME at draw time, so a tracer that swaps kit.cut
    # (qa_ob_hand_size reads heads off it, qa_ob_frame the people's boxes) still sees the Client's cuts. 8 Dec: a closure
    # hid them, the size gate printed 0 with him unmeasured and the frame gate measured him without his body

    def _cut(k, pts, fill, *a, **kw):                  # client_ob draws its cuff, strap and watch right after the arm
        f_ = tuple(fill) if fill is not None else None
        if SKIP.get("cuff") and f_ == tuple(_co.SHIRT):
            SKIP["cuff"] -= 1; return None
        if SKIP.get("strap") and f_ == tuple(_co.STEEL):
            SKIP["strap"] -= 1; return None
        return kit.cut(k, pts, fill, *a, **kw)
    _co.cut = _cut

    def _ell(k, cx, cy, rx, ry, fill, *a, **kw):
        if SKIP.get("face") and fill is not None and tuple(fill) in (tuple(_co.GOLD), (0.10, 0.16, 0.14)):
            SKIP["face"] -= 1; return None
        return kit.ellipse(k, cx, cy, rx, ry, fill, *a, **kw)
    _co.ellipse = _ell
    person = kit.person

    def person_once(k, who, *a, **kw):                 # pam_mf draws her arms twice (in kit.person, then over the
        import inspect                                 # cardigan): the first pass ends with no hand, so one hand a wrist
        f = inspect.currentframe().f_back
        first = who == "PAM" and f.f_code.co_filename.endswith("pam_mf.py")
        old = NOHAND[0]; NOHAND[0] = NOHAND[0] or first
        try:
            return person(k, who, *a, **kw)
        finally:
            NOHAND[0] = old
    kit.person = person_once
    import acts_ob, sofia_ob, client_ob
    acts_ob.CANON[0] = sofia_ob.CANON[0] = True
    acts_ob.KNEEL[0] = "one"                           # 7 Dec silhouette test, round 2: 2/2 "kneeling on one knee"
    client_ob.client = client_canon(client_ob.client)     # client_ob.py is read as text by client_of: patched from here
    for mod, name, who in ((acts_ob, "don", "don"), (acts_ob, "pam", "pam"), (acts_ob, "pam_floor", "pam"),
                           (acts_ob, "pam_arms", "pam"), (acts_ob, "client", "client"), (client_ob, "client", "client"),
                           (sofia_ob, "sofia", "sofia")):
        setattr(mod, name, tag(who, getattr(mod, name)))      # every call of a rig, the film's own or direct
    import set_ob
    robot = set_ob.robot

    def robot_v19(*a, **kw):                           # the robot's grippers are not a hand of the canon: as v19
        old = kit.HAND[0]; kit.HAND[0] = None
        try:
            return robot(*a, **kw)
        finally:
            kit.HAND[0] = old
    set_ob.robot = robot_v19
    import sofia_v4 as sv
    sv._arm = _sofia_arm
    for who, sk in (("don", kit.PEOPLE["DON"]["skin"]), ("pam", kit.PEOPLE["PAM"]["skin"]), ("client", client_ob.SKIN),
                    ("sofia", sv.SKIN)):
        SKINS[tuple(round(float(v), 3) for v in sk)] = who
    _SET[0] = True


def frame(cut=False):
    import canon_hands
    import hands_lr
    SEEN[:] = []
    SKIP.clear()
    DEVW.clear()
    INST.clear()
    if cut or hands_lr._SHOT[0] is None:
        hands_lr._SHOT[0] = {}
        LEVEL.clear()                 # canon: inside a shot a hand keeps the side of its first drawing
    canon_hands.frame(cut=cut)


# ------------------------------------------------------------------ plan v3, step 2 (8 Dec): one wrist per person
# A hand drawn outside its rig (an insert) had its own wrist each time: 6.3 a bare stub, 7.2 a bare forearm with the
# watch, 10.2 a cuff far down the forearm and no watch. The rig's wrist is the only one: these are its measurements,
# in units of the person's canon hand w (client_ob.client: cuff 25 and watch 16 behind the hand point, w 32.33;
# sofia_ob: the bracelet 12.5 behind, w 21.5), so an insert is the film's own wrist enlarged as one picture.
def insert_scale(k, who, w_here_):
    """Scale the context so the person's rig hand (rig_w, with the rig's own line weights) is w_here_ wide: the hand,
    its outline and its wrist enlarge together (canon, 8 Dec: an insert's hand is the film's hand enlarged)."""
    s = w_here_ / rig_w(who)
    k.c.scale(s, s)
    return rig_w(who)


def wrist(k, who, hx, hy, d, w, part, far=7.0, worn=True, bracelet=-0.58):
    """The person's wrist for a hand at (hx, hy) whose forearm arrives along d. part "back": the sleeve or bare forearm,
    out to far x w behind the hand (BEFORE the hand); "front": what sits on the wrist (AFTER the hand): the Client's
    white cuff and, worn=True, his watch (his screen-right hand in the rig); Sofia's pearl bracelet (worn=True: her
    screen-left hand). Call it inside insert_scale's context with w = rig_w(who)."""
    from kit import cut, ellipse
    n = math.hypot(*d) or 1.0
    ux, uy = d[0] / n, d[1] / n
    px, py = -uy, ux
    P = lambda a, b: (hx + (ux * a + px * b) * w, hy + (uy * a + py * b) * w)
    u = w / rig_w(who)                                         # line weights in the rig's own units
    if who == "client":
        import client_ob as co
        J = co.LOOKS["B"]["jacket"]
        if part == "back":
            cut(k, [P(SLEEVE_END, 0.60), P(-far, 0.73), P(-far, -0.73), P(SLEEVE_END, -0.60)], J, shadow=False, lw=2.4 * u)
            hand_wrist(k, "client", hx, hy, (ux, uy), w, "skin")
        else:
            hand_wrist(k, "client", hx, hy, (ux, uy), w, "worn", worn=worn)
    elif who == "sofia":
        import sofia_ob as so
        import sofia_bc as sbc_
        EL = -2.25                                         # her elbow: the rig's forearm is 48, her hand 21.5 wide
        if part == "back":                                 # the bare forearm widens to the elbow (the rig's w-4 -> w+1), then
            if far > -EL:                                  # her blazer's sleeve, rolled there: with one width to the frame's
                cut(k, [P(EL + 0.1, 0.52), P(-far, 0.56), P(-far, -0.56), P(EL + 0.1, -0.52)], sbc_.BLAZER, shadow=False, lw=2.2 * u)   # edge
            cut(k, [P(-0.52, 0.29), P(EL, 0.44), P(EL, -0.44), P(-0.52, -0.29)], so.SKIN, shadow=False, lw=2.0 * u)   # it read
            if far > -EL:                                  # "a post, a pole, no navy sleeve: nobody's" (cold viewers, 8 Dec)
                cut(k, [P(EL - 0.22, 0.58), P(EL + 0.02, 0.56), P(EL + 0.02, -0.56), P(EL - 0.22, -0.58)], sbc_.BLAZER, shadow=False, lw=1.8 * u)
        elif worn:
            c = k.c
            a0, a1 = P(bracelet, 0.37), P(bracelet, -0.37)
            c.set_source_rgb(*INK_); c.set_line_width(1.2 * u); c.move_to(*a0); c.line_to(*a1); c.stroke()
            for i, b in enumerate((-0.307, -0.102, 0.102, 0.307)):
                x_, y_ = P(bracelet, b)
                so.pearl(k, x_, y_, 0.153 * w, 990 + i, lw=1.3 * u)


INK_ = (0.16, 0.11, 0.09)
