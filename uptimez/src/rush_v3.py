"""RUSH v3 (sales). v2 was the canon pass for Prompt Telephone's loop (Tomas, 9 Dec: "darom naujus lapus").

v1 (kit.PEOPLE["RUSH"] through pt42.branded_person) was a white tube to the floor: no trousers, no collar, no
shoes, the classic tag. v2 keeps his head, skin, hair, height, white shirt and red tie and dresses him the way
don_v4 dresses Don (through kit.BADGE_HOOK, so v1 and every older film are untouched):
- charcoal trousers with a belt, black shoes (the cuffs build don_v4 uses),
- a shirt collar over the tie, the knot on top; a chest pocket with two pens (he is sales),
- the Day One staff badge (don_v4.staff_badge), clipped left of the tie,
- one cowlick that stands up (he never has time to fix it),
- a sweat drop at the temple on every nervous face (his mark since v1's sheet note),
- three faces for this film on top of kit's: "ew" (the sanitiser), "sure" (the NO, smug and certain),
  "frantic" (typing: wide eyes, teeth).
v3 (Tomas 9 Dec, outside review of the v2 sheet): a natural hairline in place of kit's helmet cap, the
cowlick 30 % bigger and alive (straight up in a panic, drooping when let down), the tie always crooked, a
5 deg lean into the hurry, asymmetric brows on the calm faces, "panic" with tiny pupils so it is not
"shock", three pens and one without a cap. Archetype: "The Human Emergency": he mistakes speed for
competence and acts before he understands.
Usage: p = rush(k, x, feet, s, pose="stand", face="neutral", look=(0, 0), seed=600, badge=True, sweat=None)
Returns kit.person's points (head, hands)."""
import math
import kit
import don_v4 as dv
from kit import INK, cut, rect, ellipse

SHIRT = (0.95, 0.95, 0.97)
TROUSER = (0.24, 0.25, 0.29)
TROUSER_GAP = (0.14, 0.15, 0.18)
SHOE = (0.09, 0.09, 0.10)
SOLE = (0.03, 0.03, 0.03)
BELT = (0.10, 0.09, 0.09)
BUCKLE = (0.70, 0.71, 0.74)
PEN = [(0.16, 0.36, 0.78), (0.86, 0.22, 0.22), (0.15, 0.15, 0.15)]
SWEAT = (0.56, 0.80, 0.96)
LEAN = 5.0                      # degrees, the top toward screen right: he is always late
NERVOUS = {"panic", "shock", "frantic", "confused", "ew"}

# film poses on kit's arm table: (left upper, left fore, right upper, right fore) in degrees
POSES = {
    "spray": (-8, 0, 70, 95),       # right arm straight out in front, at chest height: the sanitiser
    "stab":  (-8, 0, 40, 60),       # right arm forward and down: the finger on NO
    "type2": None,                  # kit's "type"
}


def _trousers(k, waist):
    c = k.c
    cut(k, [(-9, waist), (9, waist), (10, 0), (-10, 0)], TROUSER_GAP, shadow=False, outline=False)
    cut(k, [(-47, waist), (-5, waist), (-9, -24), (-47, -18)], TROUSER, shadow=False, lw=2)
    cut(k, [(5, waist), (47, waist), (47, -18), (9, -24)], TROUSER, shadow=False, lw=2)
    for sx in (-1, 1):
        cut(k, [(sx * 50, -4), (sx * 45, -20), (sx * 7, -22), (sx * 6, -5), (sx * 8, 0), (sx * 52, 0)],
            SHOE, shadow=False, lw=1.8)
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(2)                       # a shine on the toe
        c.move_to(sx * 40, -15); c.line_to(sx * 30, -16); c.stroke()


def _costume(badge):
    def hook(k, name, p, bt, seed):
        c = k.c
        waist = bt * 0.45                      # legs ~45 % of the body, like Pam mf (bt + 150 left him 60 px of leg)
        _trousers(k, waist)
        rect(k, -45, waist - 6, 90, 11, BELT, seed + 61, shadow=False, lw=1.6)
        rect(k, -7, waist - 8, 14, 14, BUCKLE, seed + 62, shadow=False, lw=1.4)
        cut(k, [(-13, bt + 2), (13, bt + 2), (13, bt + 90), (-13, bt + 90)], SHIRT, shadow=False, outline=False)
        c.save(); c.translate(0, bt + 6); c.rotate(0.30)                             # the tie, always crooked
        cut(k, [(0, -2), (-10, 64), (2, 82), (11, 63)], p["tie"], shadow=False, lw=1.8)
        c.restore()
        for sx in (-1, 1):                                                           # collar points over the tie
            cut(k, [(0, bt + 3), (sx * 18, bt - 2), (sx * 13, bt + 18)], SHIRT, shadow=False, lw=1.6)
        cut(k, [(-7, bt + 1), (7, bt + 1), (5, bt + 12), (-5, bt + 12)], p["tie"], shadow=False, lw=1.6)   # knot
        rect(k, -38, bt + 40, 22, 22, SHIRT, seed + 63, shadow=False, lw=1.5)                         # pocket
        for i, col in enumerate(PEN):                                               # three pens, the last uncapped
            rect(k, -36 + i * 7, bt + 29 + (3 if i == 2 else 0), 5, 16, col, seed + 64 + i, shadow=False, lw=1.2)
        c.set_source_rgb(*PEN[2]); c.move_to(-21, bt + 32); c.line_to(-22, bt + 27); c.line_to(-23, bt + 32)
        c.fill()
        c.set_source_rgba(*PEN[0], 0.6); c.arc(-24, bt + 47, 2.2, 0, 6.3); c.fill()          # the ink mark it left
        if badge:
            dv.staff_badge(k, "RUSH", 13, bt + 34, 32, 8)
    return hook


HAIR_DOWN = {"confused", "hollow"}
CALM = {"neutral", "sure", "smug", "happy", "pleased"}
NO_LOCK = [False]                 # opt-in (rush_dlx): no cowlick, it is under a hard hat


def _hair(k, hy, face, seed):
    """v3: a natural hairline over kit's cap (it read as a helmet): a bumpy fringe, sideburns, and the cowlick,
    30 % bigger, standing straight up in a panic and drooping when he is let down."""
    c = k.c
    hair = kit.PEOPLE["RUSH"]["hair"]
    pts = kit.rough_ellipse_pts(k, 0, hy - 8, 53, 47, seed, n=30)
    top = [q for q in pts if q[1] < hy - 10]
    fringe = [(46, hy - 6), (40, hy - 20), (30, hy - 13), (19, hy - 22), (8, hy - 14), (-4, hy - 24),
              (-16, hy - 15), (-28, hy - 23), (-38, hy - 14), (-47, hy - 4)]
    burns = [(-50, hy - 4), (-50, hy + 12), (-45, hy + 12), (-45, hy - 2)]
    top.sort(key=lambda q: -math.atan2(q[1] - (hy - 8), q[0]))
    cut(k, [(-49, hy - 6)] + top[::-1] + [(49, hy - 6)] + fringe, hair, shadow=False, lw=2)
    for sx in (-1, 1):
        cut(k, [(sx * x, y) for x, y in burns], hair, shadow=False, lw=1.6)
    if face in ("panic", "shock", "frantic"):
        lock = [(-7, hy - 50), (-2, hy - 86), (6, hy - 84), (8, hy - 50)]              # straight up
    elif face in HAIR_DOWN:
        lock = [(-6, hy - 50), (14, hy - 66), (24, hy - 58), (8, hy - 48)]             # drooping to the side
    else:
        lock = [(-7, hy - 50), (4, hy - 82), (14, hy - 72), (8, hy - 50)]              # the usual curl
    if not NO_LOCK[0]:
        cut(k, lock, hair, shadow=False, lw=1.8)


def _faces(orig, sweat):
    def face_draw(k, x, y, face, look, glasses=False, seed=0):
        c = k.c
        hy = y - 4
        _hair(k, hy, face, seed + 50)
        if face == "panic":                                                          # v3: tiny pupils, not "shock"
            for sx in (-17, 17):
                ellipse(k, sx, y, 13, 14, (1, 1, 1), seed + sx, shadow=False, lw=2)
                ellipse(k, sx + look[0] * 3, y + look[1] * 3, 2.2, 2.2, INK, seed + sx + 1, shadow=False, outline=False)
            c.set_source_rgb(*INK); c.set_line_width(3.5); c.set_line_cap(1)
            c.move_to(-14, y + 26)
            for i, dx in enumerate(range(-9, 16, 5)):
                c.line_to(dx, y + 22 if i % 2 else y + 28)
            c.stroke()
        elif face == "ew":
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            for sx in (-17, 17):                                                     # eyes squeezed: > <
                d = 1 if sx < 0 else -1
                c.move_to(sx - 7 * d, y - 6); c.line_to(sx + 6 * d, y); c.line_to(sx - 7 * d, y + 6); c.stroke()
            c.set_line_width(3.5)                                                    # a wavy grimace
            c.move_to(-16, y + 26)
            for i, dx in enumerate(range(-10, 17, 6)):
                c.line_to(dx, y + 23 if i % 2 else y + 28)
            c.stroke()
            ellipse(k, 6, y + 31, 5, 5, (0.86, 0.36, 0.42), seed + 9, shadow=False, lw=1.6)   # tongue tip
        elif face == "sure":
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            for sx in (-17, 17):
                ellipse(k, sx, y, 10, 8, (1, 1, 1), seed + sx, shadow=False, lw=2)
                ellipse(k, sx + look[0] * 4, y + 1 + look[1] * 3, 4.5, 4.5, INK, seed + sx + 1,
                        shadow=False, outline=False)
                c.move_to(sx - 12, y - 12 + (2 if sx < 0 else -3)); c.line_to(sx + 11, y - 9); c.stroke()  # flat brows
            c.move_to(-12, y + 24); c.curve_to(-2, y + 27, 8, y + 25, 15, y + 17); c.stroke()      # one-sided smirk
        elif face == "frantic":
            for sx in (-17, 17):
                ellipse(k, sx, y, 13, 13, (1, 1, 1), seed + sx, shadow=False, lw=2)
                ellipse(k, sx + look[0] * 4, y + look[1] * 4, 3.5, 3.5, INK, seed + sx + 1,
                        shadow=False, outline=False)
            rect(k, -15, y + 18, 30, 13, (1, 1, 1), seed + 7, shadow=False, lw=2)                 # gritted teeth
            c.set_source_rgb(*INK); c.set_line_width(1.5)
            for dx in (-7, 0, 7):
                c.move_to(dx, y + 18); c.line_to(dx, y + 31); c.stroke()
            c.move_to(-15, y + 24.5); c.line_to(15, y + 24.5); c.stroke()
        else:
            orig(k, x, y, face, look, glasses=glasses, seed=seed)
            if face in CALM:                                                         # v3: asymmetric brows, worried
                c.set_source_rgb(*INK); c.set_line_width(3.5); c.set_line_cap(1)
                c.move_to(-28, y - 15); c.line_to(-8, y - 19); c.stroke()
                c.move_to(8, y - 23); c.line_to(28, y - 17); c.stroke()
        if sweat or (sweat is None and face in NERVOUS):
            c.save(); c.translate(38, hy - 22)                                       # a sweat drop at the temple
            c.move_to(0, -11); c.curve_to(6, -2, 7, 4, 0, 7); c.curve_to(-7, 4, -6, -2, 0, -11); c.close_path()
            c.set_source_rgb(*SWEAT); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.8); c.arc(-2, 1, 1.6, 0, 2 * math.pi); c.fill()
            c.restore()
    return face_draw


def rush(k, x, feet, s=1.0, pose="stand", face="neutral", look=(0, 0), seed=600, badge=True, sweat=None):
    old_p = dict(kit.PEOPLE["RUSH"])
    old_hook, old_face = kit.BADGE_HOOK, kit.face_draw
    added = [n for n, v in POSES.items() if v is not None and n not in kit.ARM_POSES]
    for n in added:
        kit.ARM_POSES[n] = POSES[n]
    p = dict(old_p); p["body"] = SHIRT
    kit.PEOPLE["RUSH"] = p
    kit.BADGE_HOOK = _costume(badge)
    kit.face_draw = _faces(old_face, sweat)
    c = k.c
    c.save(); c.translate(x, feet); c.rotate(math.radians(LEAN)); c.translate(-x, -feet)   # v3: always in a hurry
    try:
        pts = kit.person(k, "RUSH", x, feet, s, pose=pose, face=face, seed=seed, look=look, badge=True)
    finally:
        c.restore()
        kit.PEOPLE["RUSH"] = old_p
        kit.BADGE_HOOK, kit.face_draw = old_hook, old_face
        for n in added:
            del kit.ARM_POSES[n]
    a_ = math.radians(LEAN)

    def rot(q):                                                                  # the points, leaned with him
        dx, dy = q[0] - x, q[1] - feet
        return (x + dx * math.cos(a_) - dy * math.sin(a_), feet + dx * math.sin(a_) + dy * math.cos(a_))
    return {"head": rot(pts["head"]), "hands": [rot(h) for h in pts["hands"]]}


def sanitiser(k, hand, s=1.0, seed=640):
    """The pump bottle in his fist, nozzle forward (drawn over the hand point rush() returns)."""
    hx, hy = hand
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    rect(k, -9, -30, 18, 34, (0.80, 0.93, 0.96), seed, shadow=False, lw=1.8)        # bottle
    rect(k, -7, -20, 14, 12, (1, 1, 1), seed + 1, shadow=False, lw=1.2)             # label
    c.set_source_rgb(0.2, 0.6, 0.4); c.rectangle(-5, -16, 10, 3); c.fill()
    rect(k, -4, -40, 8, 10, (0.95, 0.95, 0.95), seed + 2, shadow=False, lw=1.5)     # pump
    rect(k, -4, -44, 18, 5, (0.95, 0.95, 0.95), seed + 3, shadow=False, lw=1.5)     # nozzle, forward
    ellipse(k, 0, 0, 11, 10, kit.PEOPLE["RUSH"]["skin"], seed + 4, shadow=False, lw=2)   # the fist over it
    c.restore()
