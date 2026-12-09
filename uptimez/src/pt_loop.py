"""Prompt Telephone, the loop (Tomas 9 Dec grill): 16.875 s = 9 bars of 4/4 at 128 BPM (1.875 s a bar), one beat of
the chain per bar, the canon cast (Don v4, Pam mf, RUSH v3, LAPTOP v3). Every character voiced (second grill):
the extra bar 5 holds "Bald." and lets the laptop ask.

Loop kind (rules-loops §0): bring a new one. The last bar ends with DON's hand sliding a NEW printout over the
laptop; frame 0 is that printout slammed on the desk under his order. Nothing is undone.

  bar 1  0.000  DON slams the new printout: BOLD! AUTHENTIC! VIRAL!          (frame 0 = the slam, physical, 0:00)
  bar 2  1.875  PAM strikes AUTHENTIC with a red marker and flicks it off
  bar 3  3.750  RUSH sprays VIRAL with sanitiser: "Ew. Bold."
  bar 4  5.625  the laptop: RUSH (frantic, his face in shot) types "Bald."
  bar 5  7.500  "Bald." held, then the laptop: "Did you mean: Bold?"
  bar 6  9.375  RUSH, sure of himself, stabs NO (red, pushed in): "No!"
  bar 7  11.25  the post: DON, BALD, the reactions climbing
  bar 8  13.125 DON, hand on his heart, a tear: "...Finally." / "A post about me."
  bar 9  15.000 the laptop: the 0.5 s freeze, the slow eye-roll ("Ugh."), DON's palm pushes a new printout over
                the screen -> frame 0

Draws at 540x960 (engine_v); every bar is a function of the time in the film, t.
"""
import math
import kit
from kit import INK, rect, ellipse, ease, clamp, lerp, sfx
import pt4
import don_v4 as dv
import pam_mf as pm
import rush_v3 as rv
import pt_canon_sheets as ls
import hands_ps as hp
import canon_hands

# ---------------------------------------------------------------- hands (Tomas 9 Dec: "per the canon")
# docs/rules-hands-and-phones.md 0.0, the hands of the script before any hand is drawn:
#   bar  who    hand    job                                   row (function)
#   1    DON    right   palm flat on the printout, the slam   palm (hands_ps v6), arm to it by IK, contact all the way
#   2    PAM    right   holds the giant marker                wrap_palm (canon_hands), back / marker / front
#   3    RUSH   right   holds the sanitiser                   wrap_palm
#   4a   RUSH   both    typing, out of frame (face shot)      none drawn
#   5b   RUSH   right   presses NO in the screen insert       tap_insert v10 (canon_hands), stub out of the bottom
#   7    DON    right   hand on his heart                     palm (NEW JOB: no row yet; silhouettes + 2 cold viewers first)
#   8    DON    right   slides the new printout in            clutch on the sheet's side edge + cuffed stub (insert_cuff)
#   all  rest   other   at rest                               quiet (canon_hands.people)
from pt_hands import _HELD, last_hand, to_base, held, kit_ik, wrap_side, bottle, new_order, grip
import hands_lr  # noqa: E402  (canon_hands.setup() runs there)


BAR = 56 / 30                            # 56 frames exactly (128.57 BPM): bars land on frames (v4, 9 Dec; was 56.25)
L = 9 * BAR                              # 16.8 s = 504 frames
WORDS = ["BOLD!", "AUTHENTIC!", "VIRAL!"]
PAPER = (1, 1, 1)
kit.ARM_POSES["pt_slam"] = (-8, 0, 30, 30)        # DON's palm down on the printout
kit.ARM_POSES["pt_chest"] = dv.POSE_CHEST       # the canon pose (I Will Replace You), not our own IK          # DON flattered: hand on his heart


def bar_of(t):
    return int(t // BAR), (t % BAR) / BAR


# ---------------------------------------------------------------- props
def desk(k, y=760):
    rect(k, -20, y, 580, 260, (0.62, 0.47, 0.32), 700, lw=2.4)
    k.c.set_source_rgba(0, 0, 0, 0.12); k.c.rectangle(-20, y, 580, 14); k.c.fill()


def printout(k, x, y, rot, s=1.0, seed=710, flat=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(1.0, flat); c.rotate(rot); c.scale(s, s)
    rect(k, -70, -46, 140, 92, PAPER, seed, lw=2)
    c.set_source_rgb(0.70, 0.72, 0.76); c.set_line_width(2.4)
    for i in range(5):
        c.move_to(-54, -28 + i * 14); c.line_to(54 - (i % 2) * 16, -28 + i * 14); c.stroke()
    c.restore()


# ---------------------------------------------------------------- bar 1: DON's new order (frame 0)
DON_X, DON_FEET, DON_S = 315, 1000, 1.75                            # dead zones (9 Dec audit): the slam sat under the
                                                                      # captions (y > 720) and the buttons (x > 470)


def b1_don(k, u):
    pt4.accent_wall(k, "DON")
    slam = ease(clamp(u / 0.12))                                   # the hand is already coming down at frame 0
    target = (lerp(140, 182, slam), lerp(615, 682, slam))           # (cold v7 2/2: a stiff pole, the sheet glued on)           # his RIGHT hand (screen left: he faces us) slams,
    ang, (hx, hy) = kit_ik(kit.PEOPLE["DON"], DON_S, -1, target[0], target[1], DON_X, DON_FEET, low=True)   # well below the shoulder
    kit.ARM_POSES["pt_slam"] = ang + (8, 0)                         # his left hangs; fixed bones, elbow down (262)
    desk(k, 672)                                                      # the desk top above the captions (y 720)
    a_ = math.radians(sum(ang))                                       # the forearm's direction: the palm's middle is
    e_ang, end = kit_ik(kit.PEOPLE["DON"], DON_S, -1, 182, 682, DON_X, DON_FEET, low=True)   # where the palm lands:
    ed = math.radians(sum(e_ang))                                     # the palm's middle is past the hand point along
    printout(k, end[0] + math.sin(ed) * 30, end[1] + math.cos(ed) * 12 + 8, -0.10, 1.05, flat=0.42)   # the forearm; the
                                                                      # sheet lies there and does not follow the hand
    with canon_hands.people(left="palm"):
        dv.don(k, DON_X, DON_FEET, DON_S, "pt_slam", "panic", look=(-0.3, 0.2))
    pt4.tile_bubble(k, WORDS, 270, 100, (300, 400), 400)
    if u < 0.30:
        sfx(k, "SLAM!", 120, 548, 58, rot=-0.1, fill=(1, 1, 1))     # above his hand, above the captions, off his body


PAM_X, PAM_FEET, PAM_S = 140, 980, 1.85      # up 80 (9 Dec audit: her fist sat in the captions/buttons corner)
STICK_L = 500.0                      # the giant marker, fist to nib (screen px), held by the stick's principle; Tomas 9 Dec: "rašo kaip su
TILE_Y = 241                         # demonstravimo lazdele, didele lazdele"
A1_RANGE = (5.0, 60.0)               # upper arm from straight down: the elbow BELOW the shoulder, by her side (lesson 262)
A2_RANGE = (36.0, 106.0)             # the bend: elbow inner angle 74-145 deg (lesson 268's corridor)


def _pam_arm(a1, a2):
    """Her right arm (two bones of fixed length 48 units) at kit angles a1, a2: hand and forearm direction on screen."""
    ln = 48 * PAM_S
    shx, shy = PAM_X + 40 * PAM_S, PAM_FEET + (pm.BT + 14) * PAM_S
    r1 = math.radians(a1); r12 = math.radians(a1 + a2)
    ex, ey = shx + math.sin(r1) * ln, shy + math.cos(r1) * ln
    return (ex + math.sin(r12) * ln, ey + math.cos(r12) * ln), (math.sin(r12), math.cos(r12))


def _tip(a1, a2):
    (hx, hy), d = _pam_arm(a1, a2)
    a = math.atan2(d[1], d[0]) - math.pi / 2                        # grip(flip=1): the stick across the fist, upward
    return hx + STICK_L * math.cos(a), hy + STICK_L * math.sin(a)


def _solve(x, prev=None):
    """Arm angles that put the stick's tip on (x, TILE_Y): the shoulder fixed, both bones fixed, the elbow kept low.
    Of all solutions, the one nearest the previous drawing (one target path, no pops)."""
    best = None
    for i in range(81):
        a1 = A1_RANGE[0] + (A1_RANGE[1] - A1_RANGE[0]) * i / 80
        for j in range(143):
            a2 = A2_RANGE[0] + (A2_RANGE[1] - A2_RANGE[0]) * j / 142
            tx, ty = _tip(a1, a2)
            e = math.hypot(tx - x, ty - TILE_Y) + 0.15 * abs(a1 - 22)
            if HAND_MAX_Y[0] is not None and _pam_arm(a1, a2)[0][1] > HAND_MAX_Y[0]:
                e += 1000                                             # her fist above the desk top, never behind it
            if best is None or e < best[0]:
                best = (e, a1, a2)
    return best[1], best[2]


_PATH = {}
HAND_MAX_Y = [None]                                                   # v9: the desk top in the frame, minus a margin
STRIKE_X = (110, 430)                                                 # v10: the struck tile's left and right ends (frame x)


def _build_path():
    """The tip's path solved once, left to right, each step searched only near the step before (one target path per
    hand, no pops: rules, Poses before motion). Fixed bones, the elbow low, the bend in the corridor. The marker's
    length is fitted first, so the tip stays on the word along the whole path."""
    global STICK_L
    best = None
    for L in range(380, 620, 10):
        STICK_L = float(L)
        e = max(math.hypot(_tip(*_solve(x))[0] - x, _tip(*_solve(x))[1] - TILE_Y) for x in (STRIKE_X[0], sum(STRIKE_X) / 2, STRIKE_X[1]))
        if best is None or e < best[0]:
            best = (e, L)
    STICK_L = float(best[1])
    x0_, x1_ = int(STRIKE_X[0]), int(STRIKE_X[1])
    a1, a2 = _solve(x0_)
    _PATH[x0_] = (a1, a2)
    for x in range(x0_ + 1, x1_ + 1):
        best = None
        for i in range(-12, 13):
            b1 = min(A1_RANGE[1], max(A1_RANGE[0], a1 + i * 0.25))
            for j in range(-12, 13):
                b2 = min(A2_RANGE[1], max(A2_RANGE[0], a2 + j * 0.25))
                tx, ty = _tip(b1, b2)
                e = math.hypot(tx - x, ty - TILE_Y) + 0.02 * (abs(b1 - a1) + abs(b2 - a2))
                if HAND_MAX_Y[0] is not None and _pam_arm(b1, b2)[0][1] > HAND_MAX_Y[0]:
                    e += 1000
                if best is None or e < best[0]:
                    best = (e, b1, b2)
        a1, a2 = best[1], best[2]
        _PATH[x] = (a1, a2)


def _arm_for(x):
    if not _PATH:
        _build_path()
    return _PATH[min(int(STRIKE_X[1]), max(int(STRIKE_X[0]), round(x)))]


def marker(c, cx, cy, ang, w, seed=430):
    """The giant whiteboard marker, fist to nib along `ang`: posted red cap out past the fist, white barrel with a
    highlight and a shade edge, red band, grey neck, red felt nib. Narrower than the fist (0.66 w), or it reads as a block."""
    k = kit.Ctx(c, 0)
    c.save(); c.translate(cx, cy); c.rotate(ang)
    t, ln = w * 0.66, STICK_L
    h = t / 2
    ink = (0.86, 0.10, 0.12)
    kit.cut(k, [(-w * 1.05, -h * 0.92), (-w * 0.35, -h * 0.92), (-w * 0.35, h * 0.92), (-w * 1.05, h * 0.92)],
            ink, shadow=False, lw=2.0)                                                   # the posted cap behind the fist
    kit.cut(k, [(-w * 1.05, -h * 0.5), (-w * 1.25, -h * 0.35), (-w * 1.25, h * 0.35), (-w * 1.05, h * 0.5)],
            ink, shadow=False, lw=2.0)
    kit.cut(k, [(-w * 0.35, -h), (ln - 62, -h), (ln - 62, h), (-w * 0.35, h)], (0.95, 0.95, 0.96), shadow=False, lw=2.2)
    kit.cut(k, [(-w * 0.2, h * 0.45), (ln - 66, h * 0.45), (ln - 66, h * 0.85), (-w * 0.2, h * 0.85)],
            (0.80, 0.81, 0.85), shadow=False, lw=0)                                      # shade on the lower edge
    kit.cut(k, [(-w * 0.1, -h * 0.62), (ln - 80, -h * 0.62), (ln - 80, -h * 0.38), (-w * 0.1, -h * 0.38)],
            (1, 1, 1), shadow=False, lw=0)                                                # highlight along the top
    kit.cut(k, [(ln - 150, -h), (ln - 104, -h), (ln - 104, h), (ln - 150, h)], ink, shadow=False, lw=2.0)    # red band
    kit.cut(k, [(ln - 141, -h * 0.18), (ln - 113, -h * 0.18), (ln - 113, h * 0.18), (ln - 141, h * 0.18)],
            (1, 1, 1), shadow=False, lw=0)
    kit.cut(k, [(ln - 62, -h), (ln - 22, -h * 0.42), (ln - 22, h * 0.42), (ln - 62, h)], (0.62, 0.64, 0.68),
            shadow=False, lw=2.0)                                                         # the neck
    kit.cut(k, [(ln - 23, -h * 0.40), (ln + 2, -h * 0.12), (ln + 2, h * 0.30), (ln - 23, h * 0.40)], ink,
            shadow=False, lw=1.8)                                                         # the felt nib, chisel cut
    c.restore()


def b2_pam(k, u):
    pt4.accent_wall(k, "PAM")
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)
    x = lerp(110, 430, strike) if f <= 0 else 430                   # the tip runs the tile's width with the red line
    a1, a2 = _arm_for(x)
    if f > 0:                                                         # done: the marker stood up like a staff
        e = ease(clamp(f / 0.6))
        a1, a2 = lerp(a1, 20.0, e), lerp(a2, 70.0, e)
    if f > 0:                                                         # the tile falls BEHIND her: never across her face
        x_, y_ = pt4.fall(f, 270, 100 + 18 + 74 + 12 + 37, 110, 900, side=-1)
        pt4.big_tile(k, "AUTHENTIC!", x_, y_, 412, rot=-f * 1.1, strike=1.0)
    with canon_hands.people(right=_HELD):
        pm.pam(k, PAM_X, PAM_FEET, PAM_S, (-8, 0, a1, a2), "stare", look=(0.9, -0.9))
        rec = last_hand(1)

    def extra(k, slots):
        sx, sy = slots["AUTHENTIC!"]
        if f <= 0:
            pt4.big_tile(k, "AUTHENTIC!", sx, sy, 412, strike=strike)

    pt4.tile_bubble(k, WORDS, 270, 100, (200, 395), 410, hide=("AUTHENTIC!",), extra=extra)
    cx, cy, ang, w, side = grip(k, rec, None, flip=1)
    canon_hands.wrap_palm(k.c, cx, cy, w, ang, pm.SKIN, side, "back")
    marker(k.c, cx, cy, ang, w)
    canon_hands.wrap_palm(k.c, cx, cy, w, ang, pm.SKIN, side, "front")
    if f >= 1:
        sfx(k, "CLUNK", 300, 860, 44, rot=-0.1, fill=(1, 1, 1))


# ---------------------------------------------------------------- bar 3: RUSH sprays VIRAL
SPRAY = (-8, 0, 16, 100)        # canon: elbow below the shoulder and by the body (lesson 262), inner 80 (corridor 74-145)


def b3_rush(k, u):
    pt4.accent_wall(k, "RUSH")
    mist = clamp((u - 0.10) / 0.30) if u < 0.62 else 0.0
    f = clamp((u - 0.62) / 0.33)
    kit.ARM_POSES["pt_spray"] = SPRAY                               # elbow hangs by his side, forearm up-forward
    with canon_hands.people(right=_HELD):
        rv.rush(k, 190, 1150, 1.85, "pt_spray", "ew", look=(0.7, -0.8), seed=639)
        rec = last_hand(1)
    skin = kit.PEOPLE["RUSH"]["skin"]
    cx, cy, ang, w, side = grip(k, rec, None, flip=1)
    if math.sin(ang) > 0:                                              # the bottle's top up, whichever way the arm came
        cx, cy, ang, w, side = grip(k, rec, None, flip=-1)
    canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "back")
    k.c.save(); k.c.translate(cx, cy); k.c.rotate(ang + math.pi / 2); bottle(k, 0, 0, w * 0.62, tall=1.9); k.c.restore()   # narrower than the fist, tall enough to read
    canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "front")

    def extra(k, slots):
        sx, sy = slots["VIRAL!"]
        if f <= 0:
            pt4.big_tile(k, "VIRAL!", sx, sy, 422, mist=mist)
        else:
            x, y = pt4.fall(f, sx, sy, 470, 900)
            pt4.big_tile(k, "VIRAL!", x, y, 422, rot=f * 1.2)

    pt4.tile_bubble(k, ["BOLD!", "VIRAL!"], 270, 100, (240, 520), 420, hide=("VIRAL!",), extra=extra)
    if 0.10 < u < 0.50:
        sfx(k, "PSSHT", 330, 470, 42, rot=-0.08, fill=(1, 1, 1))


# ---------------------------------------------------------------- bars 4, 5, 6, 8: the laptop
LX, LY, LW = 40, 230, 460


def lap(k, x=LX, y=LY, w=LW):
    kit.office_bg(k)
    desk(k, y + w * 0.62 + w * 0.14)
    return ls.laptop_body(k, x, y, w)


def rush_face(k, face, look):
    """RUSH's face shot: chest up, his hands below the frame (typing / about to press): no hand drawn."""
    pt4.accent_wall(k, "RUSH")
    with canon_hands.people():
        rv.rush(k, 270, 1330, 2.6, "stand", face, look=look, seed=660)


# Over RUSH's shoulder (cold test 9 Dec: 2/2 could not tell who typed, 2/2 called the bottom-edge finger a pole).
# Drawn with rush_back (the approved back sheet: his own rig, arms of two 48 bones). His reach is about one head
# across, so the laptop sits within it: a small laptop in a world zoomed 1.4x (the proportions, and so the reach,
# unchanged). World units below; the zoom puts the scene above the captions and left of the buttons.
OTS_LAP = (40, 520, 240)                                              # laptop x, y, width (world)
OTS_RUSH = (390, 854, 1.3)                                            # his x, feet, scale (world): the laptop at his
                                                                      # left, at shoulder height: his reach goes left through
                                                                      # open air, never past his head (cold test v7 2/2:
                                                                      # 'a head-scratch', 'folds up past his head')
OTS_ZOOM = ((275, 470), 1.22, (250, 650))                             # translate, scale, translate back
KEYS = (250, 670)                                                     # where his finger types (world): the deck


def ots(k, screen, hand, face="neutral"):
    """screen(sx, sy, sw, sh, s_) draws the UI; hand(sx, sy, sw, sh, s_) -> (world x, y, shape) for his screen-left
    arm (the right one rests at his side)."""
    import rush_back
    c = k.c
    kit.office_bg(k)
    c.save()
    (tx, ty), z, (bx, by) = OTS_ZOOM
    c.translate(tx, ty); c.scale(z, z); c.translate(-bx, -by)
    lx, ly, lw = OTS_LAP
    desk(k, ly + lw * 0.76)
    sx, sy, sw, sh = ls.laptop_body(k, lx, ly, lw)
    s_ = sw / 466
    screen(sx, sy, sw, sh, s_)
    hx, hy, shape = hand(sx, sy, sw, sh, s_)
    X, Y = c.user_to_device(hx, hy)
    x, feet, s = OTS_RUSH
    rush_back.rush_back(k, x, feet, s, arms={-1: ("to", X, Y, shape, "low"), 1: (8, 0)}, face=face, min_reach=1.3)
    c.restore()


def _no_point(sx, sy, sw, sh, s_):
    return sx + sw - 60 * s_ + 12, sy + 177 * s_ + 8                  # past NO's right end: the fingertip on its edge,
                                                                      # the word clear of the hand


def b4_type(k, u):
    if u < 0.30:                                                      # 4a his frantic face (v04.1: show RUSH)
        rush_face(k, "frantic", (0.5, 1.0))
        return
    typed = "Bald."[:int(clamp((u - 0.32) / 0.28) * 5 + 0.999)]      # 4b over his shoulder: HE types it, one finger
    peck = -7 * abs(math.sin((u * 14) * math.pi)) if u < 0.62 else 0.0
    ots(k, lambda *r: ls.ui_chat(k, *r[:4], typed), lambda *r: (KEYS[0], KEYS[1] + peck, "point_t"), face="frantic")


def b5_ask(k, u):
    """The extra bar (grill 9 Dec, '+1 taktas'): "Bald." stays ~1.5 s, then the laptop asks; his hand waits."""
    scr = (lambda *r: ls.ui_chat(k, *r[:4], "Bald.")) if u < 0.40 else (lambda *r: ls.ui_dialog(k, *r[:4], pressed=False))
    ots(k, scr, lambda *r: (KEYS[0], KEYS[1], "palm"))


def b5_no(k, u):
    """His face, sure of himself, then over his shoulder: the same hand leaves the keys and stabs NO (row point_t,
    the arm from his shoulder, the elbow in frame)."""
    if u < 0.45:
        rush_face(k, "sure", (0.6, 0.9))
        return
    pressed = u > 0.70
    reach = ease(clamp((u - 0.45) / 0.25))

    def hand(sx, sy, sw, sh, s_):
        nx, ny = _no_point(sx, sy, sw, sh, s_)
        hx, hy = lerp(KEYS[0], nx, reach), lerp(KEYS[1], ny + (2 if pressed else 0), reach)
        return hx, hy, "point_t"
    ots(k, lambda *r: ls.ui_dialog(k, *r[:4], pressed=pressed), hand)
    if 0.70 < u < 0.90:
        sfx(k, "THUD!", 300, 200, 56, rot=0.1)                       # inside the safe area (was x 440)


def b6_post(k, u):
    sx, sy, sw, sh = lap(k)
    ls.ui_post(k, sx, sy, sw, sh)
    if u < 0.20:
        sfx(k, "POP", 440, 210, 46, rot=0.1, fill=(1, 1, 1))


def b8_roll(k, u):
    sx, sy, sw, sh = lap(k)
    tt = u * BAR
    if tt < 0.5:
        ls.face3(k, sx + sw / 2, sy + sh * 0.42, sw / 230)                       # the freeze
    else:
        r = ease(clamp((tt - 0.5) / 0.6))                                          # the slow roll, then held
        ls.face3(k, sx + sw / 2, sy + sh * 0.42, sw / 230, roll=r)
    cover = ease(clamp((tt - 1.35) / 0.50))                                         # DON's new printout
    if cover > 0:
        new_order(k, sx, sy, sw, sh, cover)


# ---------------------------------------------------------------- bar 7: DON's reaction
def b7_don(k, u):
    pt4.accent_wall(k, "DON")
    moved = u > 0.20
    lean = ease(clamp(u / 0.4))
    if moved:                                       # palm on his chest, the screen-right arm, elbow out and down: dv.POSE_CHEST
        sc_, ft = lerp(1.9, 2.3, lean), lerp(1060, 1160, lean)       # bigger (cold v7 2/2: 'a clump'), the palm above y 720
        bt = -300 * kit.PEOPLE["DON"]["h"] + 78
        kit.ARM_POSES["pt_chest"] = kit_ik(kit.PEOPLE["DON"], sc_, -1, 270 + 14 * sc_, ft + (bt + 44) * sc_, 270, ft, low=True)[0] + (8, 0)   # his RIGHT hand on his heart (his left chest: screen right)   # mid-chest, elbow low: cold test 2/2 "me? flattered" (bt+74 read as the belly 2/2, bt+34 as the chin)
    with canon_hands.people(left="palm" if moved else "quiet"):
        p = dv.don(k, 270, lerp(1060, 1160, lean), lerp(1.9, 2.3, lean), "pt_chest" if moved else "stand",
                   "pleased" if moved else "shock", look=(0, 0.4), chin=1 if moved else 0)
    if moved:
        hx, hy = p["head"]
        d = clamp((u - 0.35) / 0.6)
        tx_, ty_ = hx + 50, hy - 6 + d * 46                         # from the eye's outer corner down the cheek
        if d > 0.05:                                                   # (grill 9 Dec: by the mouth it read as drool)
            k.c.set_source_rgba(0.45, 0.8, 1.0, 0.55); k.c.set_line_width(4); k.c.set_line_cap(1)
            k.c.move_to(hx + 49, hy - 8); k.c.line_to(tx_, ty_ - 10); k.c.stroke()
        kit.cut(k, [(tx_, ty_ - 15), (tx_ + 7, ty_ - 1), (tx_ + 6, ty_ + 6), (tx_, ty_ + 9), (tx_ - 6, ty_ + 6),
                    (tx_ - 7, ty_ - 1)], (0.45, 0.8, 1.0), shadow=False, lw=1.6)
    line = "...Finally." if u < 0.45 else "A post about me."
    kit.bubble(k, line, 270, 300, y=118, size=44)


BARS = [b1_don, b2_pam, b3_rush, b4_type, b5_ask, b5_no, b6_post, b7_don, b8_roll]


SPLIT = {3: 0.30, 5: 0.45}                                           # bars with two shots (face, then screen)
_SHOT = [None, None]                                                 # (shot id, hands_lr.shot() context)


def shot_id(t):
    i, u = bar_of(t % L)
    return (i, u >= SPLIT[i]) if i in SPLIT else (i, False)


def frame(k, t):
    """One frame. Hands: canon_hands rules: hands_lr.shot() per shot (each hand keeps its side through it) and
    hands_lr.frame() before every frame, cut=True on the shot's first frame."""
    sid = shot_id(t)
    cut = sid != _SHOT[0]
    if cut:
        if _SHOT[1] is not None:
            _SHOT[1].__exit__(None, None, None)
        _SHOT[1] = hands_lr.shot(); _SHOT[1].__enter__(); _SHOT[0] = sid
    hands_lr.frame(cut=cut)
    i, u = bar_of(t % L)
    BARS[i](k, u)


# ================================================================ v9: the canon room (Tomas 9 Dec)
# "paimk sceną pagal kanoną", "yra stalas", "nereikia Mom daiktų, gali stovėti nugara, o ant stalo kompas".
# The room is the Blueprint's (pt_room: the-blueprint/set-16x9.md, bp_set copied from the canon). Every shot is a
# camera (cx, cy, z) into that world; people stand on its floor lines with contact shadows: Pam behind the desk at
# her place (694, BACK 418, 0.50); Don at the desk's right end by his own door (872, 452, 0.60) for the slam, at home
# (476, FRONT 500, 0.60) for the reaction; RUSH in front of the desk (770, 452, 0.60), turned to it from behind for the
# laptop, which stands on the desk top at its left end facing us (and him). No Mom, none of her things on the desk.
import pt_room as R
import bp_set as _bs

_BASE = [None]
DESK_TOP = _bs.TOP_FRONT - 2                       # where things stand on the desk (world)
RUSH_W = (795, 452, 0.60)
DON_DOOR = (872, 452, 0.60)
PAM_W = (694, _bs.BACK, 0.62)                      # (as RUSH: kit's Pam at 0.62 is the canon Pam's size)
LAP_W = (728, DESK_TOP - 0.76 * 52, 52)            # laptop_body's (x, y, w): its deck on the desk top, its screen
                                                    # below his shoulder line and left of his head (his reach)
CAM_A = (840, 260, 2.6)                            # 1  Don at the desk's right end
CAM_B = (700, 255, 2.6)                            # 2  Pam at her place
CAM_C = (785, 300, 2.4)                            # 3  RUSH in front of the desk
CAM_D = (775, 330, 3.2)                            # 4b 5? 6b  over RUSH's shoulder at the laptop
CAM_L = (754, 316, 8.8)                            # 5 7 9  the laptop's screen (inserts, no hand)


def to_screen(cam, x, y, s=None):
    cx, cy, z = cam
    X, Y = 270 + z * (x - cx), 480 + z * (y - cy)
    return (X, Y) if s is None else (X, Y, s * z)


def _scr(fn):
    """Draw fn in frame units (540x960) from inside the room's view: the shot's actors between the room's planes."""
    def d(k):
        c = k.c
        c.save(); c.set_matrix(_BASE[0]); fn(k); c.restore()
    return d


def _fig(fn):
    def d(k):
        hands_lr.figure(); fn(k)
    return d


def stage(k, cam, behind=(), on_desk=(), front=(), pam=True, pam_face="stare", pam_look=(0.9, -0.9)):
    """The room under cam; behind/on_desk are world callables or _scr-wrapped frame callables; front: frame units,
    drawn after the room."""
    c = k.c
    _BASE[0] = c.get_matrix()
    c.save(); R.view(c, *cam)
    b = list(behind)
    b = [_fig(fn) for fn in b]
    front = [_fig(fn) for fn in front]
    if pam:
        def pam_bg(k):
            hands_lr.figure()
            R.contact(k, PAM_W[0], PAM_W[1], 28)
            with canon_hands.people():
                pm.pam(k, *PAM_W, "stand", pam_face, look=pam_look)
        b.insert(0, pam_bg)
    R.room(k, behind=b, on_desk=on_desk, front=(), chairs=(True, False))
    c.restore()
    for fn in front:
        fn(k)


def _laptop_world(screen_fn=None):
    def d(k):
        sx, sy, sw, sh = ls.laptop_body(k, *LAP_W)
        if screen_fn:
            screen_fn(k, sx, sy, sw, sh)
    return d


# ---------------------------------------------------------------- 1: Don slams the new printout on the desk
def b1_don(k, u):
    slam = ease(clamp(u / 0.12))
    X, F_, S_ = to_screen(CAM_A, *DON_DOOR)
    land = to_screen(CAM_A, 828, DESK_TOP)                            # on the desk top, by its right end
    target = (lerp(land[0] + 10, land[0], slam), lerp(land[1] - 80, land[1], slam))
    ang, (hx, hy) = kit_ik(kit.PEOPLE["DON"], S_, -1, target[0], target[1], X, F_, low=True)
    kit.ARM_POSES["pt_slam"] = ang + (8, 0)                           # his RIGHT hand (screen left): the desk is on his right

    def sheet(k):
        printout(k, land[0] - 4, land[1] + 4, -0.10, 0.9, flat=0.42)

    def don(k):
        R.contact(k, X, F_ + 2, 34 * S_ / 0.6)
        with canon_hands.people(left="palm"):
            dv.don(k, X, F_, S_, "pt_slam", "panic", look=(-0.3, 0.2))
    stage(k, CAM_A, on_desk=[_scr(sheet)], front=[don], pam=False)
    head = (X, F_ + (-300 * kit.PEOPLE["DON"]["h"] + 78 - 94) * S_)
    pt4.tile_bubble(k, WORDS, 270, 100, (X - 20, head[1] + 10), 400)
    if u < 0.30:
        sfx(k, "SLAM!", max(40, land[0] - 150), land[1] - 110, 56, rot=-0.1, fill=(1, 1, 1))


# ---------------------------------------------------------------- 2: Pam at her place strikes AUTHENTIC
_PAM_SCREEN = to_screen(CAM_B, *PAM_W)


def b2_pam_v9(k, u):
    global PAM_X, PAM_FEET, PAM_S
    PAM_X, PAM_FEET, PAM_S = to_screen(CAM_B, *PAM_W)
    HAND_MAX_Y[0] = to_screen(CAM_B, 0, DESK_TOP)[1] - 30
    if not getattr(b2_pam_v9, "_built", False):
        _PATH.clear(); _build_path(); b2_pam_v9._built = True
    c = k.c
    _BASE[0] = c.get_matrix()
    c.save(); R.view(c, *CAM_B)

    def behind(k):                                                    # Pam and her marker, behind the desk
        c.save(); c.set_matrix(_BASE[0])
        R_ = PAM_S / 0.5
        c.save(); c.set_matrix(_BASE[0]); c.restore()
        _b2_actors(k, u)
        c.restore()
    R.room(k, behind=[behind], chairs=(True, False))
    c.restore()
    _b2_bubble(k, u)


def _b2_actors(k, u):
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)
    x = lerp(110, 430, strike) if f <= 0 else 430
    a1, a2 = _arm_for(x)
    if f > 0:
        e = ease(clamp(f / 0.6))
        a1, a2 = lerp(a1, 20.0, e), lerp(a2, 70.0, e)
    R.contact(k, PAM_X, PAM_FEET, 28 * PAM_S / 0.5)
    with canon_hands.people(right=_HELD):
        pm.pam(k, PAM_X, PAM_FEET, PAM_S, (-8, 0, a1, a2), "stare", look=(0.9, -0.9))
        rec = last_hand(1)
    cx, cy, ang, w, side = grip(k, rec, None, flip=1)
    canon_hands.wrap_palm(k.c, cx, cy, w, ang, pm.SKIN, side, "back")
    marker(k.c, cx, cy, ang, w)
    canon_hands.wrap_palm(k.c, cx, cy, w, ang, pm.SKIN, side, "front")


def _b2_bubble(k, u):
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)

    def extra(k, slots):
        sx, sy = slots["AUTHENTIC!"]
        if f <= 0:
            pt4.big_tile(k, "AUTHENTIC!", sx, sy, 412, strike=strike)
        else:
            x_, y_ = pt4.fall(f, sx, sy, 110, 900, side=-1)
            pt4.big_tile(k, "AUTHENTIC!", x_, y_, 412, rot=-f * 1.1, strike=1.0)
    head_y = PAM_FEET + (pm.BT - 94) * PAM_S
    pt4.tile_bubble(k, WORDS, 270, 100, (PAM_X - 40, head_y + 10), 410, hide=("AUTHENTIC!",), extra=extra)
    if f >= 1:
        sfx(k, "CLUNK", 300, 660, 44, rot=-0.1, fill=(1, 1, 1))


# ---------------------------------------------------------------- 3: RUSH, in front of the desk, sprays VIRAL
def b3_rush_v9(k, u):
    mist = clamp((u - 0.10) / 0.30) if u < 0.62 else 0.0
    f = clamp((u - 0.62) / 0.33)
    X, F_, S_ = to_screen(CAM_C, *RUSH_W)
    kit.ARM_POSES["pt_spray"] = SPRAY

    def rush(k):
        R.contact(k, X, F_ + 2, 30 * S_ / 0.6)
        with canon_hands.people(right=_HELD):
            rv.rush(k, X, F_, S_, "pt_spray", "ew", look=(0.7, -0.8), seed=639)
            rec = last_hand(1)
        skin = kit.PEOPLE["RUSH"]["skin"]
        cx, cy, ang, w, side = grip(k, rec, None, flip=1)
        if math.sin(ang) > 0:
            cx, cy, ang, w, side = grip(k, rec, None, flip=-1)
        canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "back")
        k.c.save(); k.c.translate(cx, cy); k.c.rotate(ang + math.pi / 2); bottle(k, 0, 0, w * 0.62, tall=1.9); k.c.restore()
        canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "front")
    stage(k, CAM_C, on_desk=[_laptop_world()], front=[rush], pam_face="stare", pam_look=(0.8, 0))

    def extra(k, slots):
        sx, sy = slots["VIRAL!"]
        if f <= 0:
            pt4.big_tile(k, "VIRAL!", sx, sy, 422, mist=mist)
        else:
            x, y = pt4.fall(f, sx, sy, 470, 900)
            pt4.big_tile(k, "VIRAL!", x, y, 422, rot=f * 1.2)
    head_y = F_ + (-300 * kit.PEOPLE["RUSH"]["h"] + 78 - 94) * S_
    pt4.tile_bubble(k, ["BOLD!", "VIRAL!"], 270, 100, (X, head_y + 10), 420, hide=("VIRAL!",), extra=extra)
    if 0.10 < u < 0.50:
        sfx(k, "PSSHT", 330, 400, 42, rot=-0.08, fill=(1, 1, 1))


# ---------------------------------------------------------------- RUSH's face (4a, 6a): the same spot, closer
def rush_face_v9(k, face, look):
    S_ = 2.6
    z = S_ / RUSH_W[2]
    cam = (RUSH_W[0], RUSH_W[1] - (1330 - 480) / z, z)                # his feet at 1330, as the old face shot
    def rush(k):
        with canon_hands.people():
            rv.rush(k, 270, 1330, S_, "stand", face, look=look, seed=660)
    stage(k, cam, on_desk=[_laptop_world()], front=[rush], pam_face="stare", pam_look=(0.8, 0))


# ---------------------------------------------------------------- over his shoulder at the laptop (4b, 6b)
def ots_v9(k, screen_fn, hand_fn, face="neutral"):
    """hand_fn(sx, sy, sw, sh, s_) -> (world x, y, shape) for his screen-left arm (his right rests at his side)."""
    import rush_back
    got = {}

    def lap(k):
        sx, sy, sw, sh = ls.laptop_body(k, *LAP_W)
        s_ = sw / 466
        screen_fn(sx, sy, sw, sh)
        hx, hy, shape = hand_fn(sx, sy, sw, sh, s_)
        got["t"] = (k.c.user_to_device(hx, hy), shape)

    def rush(k):
        X, F_, S_ = to_screen(CAM_D, *RUSH_W)
        R.contact(k, X, F_ + 2, 30 * S_ / 0.6)
        (DX, DY), shape = got["t"]
        rush_back.rush_back(k, X, F_, S_, arms={-1: ("to", DX, DY, shape, "low"), 1: (8, 0)}, face=face, min_reach=1.3)
    stage(k, CAM_D, on_desk=[lap], front=[rush], pam_face="stare", pam_look=(0.8, 0))


KEYS_W = (LAP_W[0] + LAP_W[2] * 0.62, DESK_TOP - 4)                  # where his finger types (world): the deck's right


def _no_world(sx, sy, sw, sh, s_):
    return sx + sw - 60 * s_ + 1.2, sy + 177 * s_ + 0.8


def b4_type_v9(k, u):
    if u < 0.30:
        rush_face_v9(k, "frantic", (-0.5, 0.9))
        return
    typed = "Bald."[:int(clamp((u - 0.32) / 0.28) * 5 + 0.999)]
    peck = -0.8 * abs(math.sin((u * 14) * math.pi)) if u < 0.62 else 0.0
    ots_v9(k, lambda *r: ls.ui_chat(k, *r, typed), lambda *r: (KEYS_W[0], KEYS_W[1] + peck, "point_t"), face="frantic")


def _lap_insert(k, screen_fn, after=None):
    """The laptop's screen, close (an insert: the screen alone, no hand)."""
    def lap(k):
        sx, sy, sw, sh = ls.laptop_body(k, *LAP_W)
        screen_fn(sx, sy, sw, sh)
        if after:
            after(k, sx, sy, sw, sh)
    stage(k, CAM_L, on_desk=[lap], pam=True, pam_face="stare")


def b5_ask_v9(k, u):
    if u < 0.40:
        _lap_insert(k, lambda *r: ls.ui_chat(k, *r, "Bald."))
    else:
        _lap_insert(k, lambda *r: ls.ui_dialog(k, *r, pressed=False))


def b5_no_v9(k, u):
    if u < 0.45:
        rush_face_v9(k, "sure", (-0.6, 0.9))
        return
    pressed = u > 0.70
    reach = ease(clamp((u - 0.45) / 0.25))

    def hand(sx, sy, sw, sh, s_):
        nx, ny = _no_world(sx, sy, sw, sh, s_)
        return lerp(KEYS_W[0], nx, reach), lerp(KEYS_W[1], ny + (0.3 if pressed else 0), reach), "point_t"
    ots_v9(k, lambda *r: ls.ui_dialog(k, *r, pressed=pressed), hand)
    if 0.70 < u < 0.90:
        sfx(k, "THUD!", 300, 200, 56, rot=0.1)


def b6_post_v9(k, u):
    _lap_insert(k, lambda *r: ls.ui_post(k, *r))
    if u < 0.20:
        sfx(k, "POP", 380, 210, 46, rot=0.1, fill=(1, 1, 1))


def b8_roll_v9(k, u):
    tt = u * BAR
    r = 0.0 if tt < 0.5 else ease(clamp((tt - 0.5) / 0.6))
    cover = ease(clamp((tt - 1.35) / 0.50))

    def face(*rect_):
        sx, sy, sw, sh = rect_
        c = k.c
        c.set_source_rgb(*ls.SCREEN); c.rectangle(sx, sy, sw, sh); c.fill()
        ls.face3(k, sx + sw / 2, sy + sh * 0.42, sw / 230, roll=r if tt >= 0.5 else None)

    def after(k, sx, sy, sw, sh):
        if cover > 0:
            new_order(k, sx, sy, sw, sh, cover)
    _lap_insert(k, face, after)


# ---------------------------------------------------------------- 8: Don at home, his right hand on his heart
def b7_don_v9(k, u):
    moved = u > 0.20
    lean = ease(clamp(u / 0.4))
    sc_ = lerp(1.9, 2.3, lean)
    z = sc_ / R.DON_HOME[2]
    ft = 1160 if moved else lerp(1060, 1160, lean)
    ft = lerp(1060, 1160, lean)
    cam = (R.DON_HOME[0], R.DON_HOME[1] - (ft - 480) / z, z)          # the camera pushes in on him at home
    if moved:
        bt = -300 * kit.PEOPLE["DON"]["h"] + 78
        kit.ARM_POSES["pt_chest"] = kit_ik(kit.PEOPLE["DON"], sc_, -1, 270 + 14 * sc_, ft + (bt + 44) * sc_, 270, ft,
                                           low=True)[0] + (8, 0)
    out = {}

    def don(k):
        R.contact(k, 270, ft + 2, 34 * sc_ / 0.6)
        with canon_hands.people(left="palm" if moved else "quiet"):
            out["p"] = dv.don(k, 270, ft, sc_, "pt_chest" if moved else "stand",
                              "pleased" if moved else "shock", look=(0, 0.4), chin=1 if moved else 0)
    stage(k, cam, front=[don], pam=False)
    if moved:
        hx, hy = out["p"]["head"]
        d = clamp((u - 0.35) / 0.6)
        tx_, ty_ = hx + 50, hy - 6 + d * 46
        if d > 0.05:
            k.c.set_source_rgba(0.45, 0.8, 1.0, 0.55); k.c.set_line_width(4); k.c.set_line_cap(1)
            k.c.move_to(hx + 49, hy - 8); k.c.line_to(tx_, ty_ - 10); k.c.stroke()
        kit.cut(k, [(tx_, ty_ - 15), (tx_ + 7, ty_ - 1), (tx_ + 6, ty_ + 6), (tx_, ty_ + 9), (tx_ - 6, ty_ + 6),
                    (tx_ - 7, ty_ - 1)], (0.45, 0.8, 1.0), shadow=False, lw=1.6)
    line = "...Finally." if u < 0.45 else "A post about me."
    kit.bubble(k, line, 270, 300, y=118, size=44)


BARS = [b1_don, b2_pam_v9, b3_rush_v9, b4_type_v9, b5_ask_v9, b5_no_v9, b6_post_v9, b7_don_v9, b8_roll_v9]


# ================================================================ v9b: RUSH behind the desk, like Pam (Tomas 9 Dec pick)
# Seen from behind at the desk he had to reach to shoulder and head height (the counter is his shoulder's height):
# "a head-scratch", "his arm behind his back". He stands behind the desk at the second place, the desk at his waist,
# facing us; the laptop stands on the desk between Pam and him, its lid's back to us, turned to him. We see him type
# and jab; the screen is its own insert, from his side (no hand in it).
RUSH_W = (800, _bs.BACK, 0.62)                     # kit rigs at 0.50 stood a head shorter than the Blueprint's: at
LAP_C = (765, DESK_TOP, 50)                         # 0.62 the desk top is at his chest, as in the canon still; Don
                                                    # (0.60 x h 1.12) stays the tallest                         # the laptop: centre x, the desk top, width (world)
CAM_C = (790, 285, 2.6)                             # 3  RUSH behind the desk
CAM_E = (785, 300, 3.4)                             # 4b 6b  RUSH typing / jabbing, the laptop beside him
KEYS_RUSH = (752, DESK_TOP - 4)                     # behind the lid: his finger on the keys (world)


def _lap_back(k):
    R.laptop_back(k, *LAP_C)


def _rush_behind(face, look, arm=None, shape="point_t", rest=False):
    """RUSH behind the desk in world units; arm: a world target for his screen-left arm (his right), elbow low."""
    def d(k):
        x, feet, s = RUSH_W
        R.contact(k, x, feet, 26)
        pose = "stand"
        if arm is not None:
            ang = kit_ik(kit.PEOPLE["RUSH"], s, -1, arm[0], arm[1], x, feet, low=True)[0]
            kit.ARM_POSES["pt_rush_type"] = ang + ((12, -100) if rest else (-6, -4))   # v4d: rest = the idle hand on the desk top before him, elbow out;: the idle hand behind the desk   # the other hand on the desk top
            pose = "pt_rush_type"
        with canon_hands.people(left=shape if arm is not None else "quiet", right="quiet"):
            rv.rush(k, x, feet, s, pose, face, look=look, seed=651)
    return d


def stage2(k, cam, behind=(), front=(), pam=True):
    stage(k, cam, behind=behind, on_desk=[_lap_back], front=front, pam=pam, pam_face="stare", pam_look=(0.9, 0.3))


def b3_rush_v9(k, u):
    mist = clamp((u - 0.10) / 0.30) if u < 0.62 else 0.0
    f = clamp((u - 0.62) / 0.33)
    X, F_, S_ = to_screen(CAM_C, *RUSH_W)
    kit.ARM_POSES["pt_spray"] = SPRAY

    def rush(k):                                                      # behind the desk: drawn in frame units
        c = k.c
        c.save(); c.set_matrix(_BASE[0])
        with canon_hands.people(right=_HELD):
            rv.rush(k, X, F_, S_, "pt_spray", "ew", look=(0.7, -0.8), seed=639)
            rec = last_hand(1)
        skin = kit.PEOPLE["RUSH"]["skin"]
        cx, cy, ang, w, side = grip(k, rec, None, flip=1)
        if math.sin(ang) > 0:
            cx, cy, ang, w, side = grip(k, rec, None, flip=-1)
        canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "back")
        k.c.save(); k.c.translate(cx, cy); k.c.rotate(ang + math.pi / 2); bottle(k, 0, 0, w * 0.62, tall=1.9); k.c.restore()
        canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "front")
        c.restore()

    def shadow(k):
        R.contact(k, RUSH_W[0], RUSH_W[1], 26)
    stage2(k, CAM_C, behind=[shadow, rush])

    def extra(k, slots):
        sx, sy = slots["VIRAL!"]
        if f <= 0:
            pt4.big_tile(k, "VIRAL!", sx, sy, 422, mist=mist)
        else:
            x, y = pt4.fall(f, sx, sy, 470, 900)
            pt4.big_tile(k, "VIRAL!", x, y, 422, rot=f * 1.2)
    head_y = F_ + (-300 * kit.PEOPLE["RUSH"]["h"] + 78 - 94) * S_
    pt4.tile_bubble(k, ["BOLD!", "VIRAL!"], 270, 100, (X, head_y + 10), 420, hide=("VIRAL!",), extra=extra)
    if 0.10 < u < 0.50:
        sfx(k, "PSSHT", 360, 640, 42, rot=-0.08, fill=(1, 1, 1))     # by the bottle, off his face


def rush_face_v9(k, face, look):
    S_ = 2.6
    z = S_ / RUSH_W[2]
    cam = (RUSH_W[0], RUSH_W[1] - (1330 - 480) / z, z)
    stage2(k, cam, behind=[_rush_behind(face, look)])


def b4_type_v9(k, u):
    if u < 0.30:
        rush_face_v9(k, "frantic", (-0.6, 0.8))
        return
    peck = -1.6 * abs(math.sin((u * 14) * math.pi)) if u < 0.62 else 0.0
    stage2(k, CAM_E, behind=[_rush_behind("frantic", (-0.9, 0.7), (KEYS_RUSH[0], KEYS_RUSH[1] + peck))])


def b5_no_v9(k, u):
    if u < 0.45:
        rush_face_v9(k, "sure", (-0.7, 0.8))
        return
    up = ease(clamp((u - 0.45) / 0.15)); down = ease(clamp((u - 0.62) / 0.08))
    tx = lerp(KEYS_RUSH[0], 736, up); ty = lerp(KEYS_RUSH[1], 300, up)   # up over the lid, left of his face
    tx = lerp(tx, 741, down); ty = lerp(ty, LAP_C[1] - LAP_C[2] * 0.62 + 8, down)   # the jab: down behind the lid's top
    stage2(k, CAM_E, behind=[_rush_behind("sure", (-0.9, 0.6), (tx, ty))])
    if 0.70 < u < 0.90:
        sfx(k, "THUD!", 300, 200, 56, rot=0.1)


def _lap_insert(k, screen_fn, after=None):
    """The screen from his side (an insert: the screen alone, no hand): the laptop big on the desk top, the wall."""
    c = k.c
    c.set_source_rgb(*_bs.WALL); c.paint()
    kit.cut(k, [(-20, 700), (560, 700), (560, 980), (-20, 980)], _bs.TOP, shadow=False, lw=2.4)    # the desk top
    sx, sy, sw, sh = ls.laptop_body(k, 40, 330, 410)                   # the screen inside x 470 (the buttons)
    screen_fn(sx, sy, sw, sh)
    if after:
        after(k, sx, sy, sw, sh)


def b1_don(k, u):                                                     # the laptop's back on the desk here too
    slam = ease(clamp(u / 0.12))
    X, F_, S_ = to_screen(CAM_A, *DON_DOOR)
    land = to_screen(CAM_A, 828, DESK_TOP)
    target = (lerp(land[0] - 60, land[0], slam), lerp(land[1] - 45, land[1], slam))   # the wind-up out to the side (inner 105)
    ang, (hx, hy) = kit_ik(kit.PEOPLE["DON"], S_, -1, target[0], target[1], X, F_, low=True)
    kit.ARM_POSES["pt_slam"] = ang + (8, 0)

    def sheet(k):
        printout(k, land[0] - 4, land[1] + 4, -0.10, 0.9, flat=0.42)

    def don(k):
        R.contact(k, X, F_ + 2, 34 * S_ / 0.6)
        with canon_hands.people(left="palm"):
            dv.don(k, X, F_, S_, "pt_slam", "panic", look=(-0.3, 0.2))
    stage(k, CAM_A, on_desk=[_lap_back, _scr(sheet)], front=[don], pam=False)
    head = (X, F_ + (-300 * kit.PEOPLE["DON"]["h"] + 78 - 94) * S_)
    pt4.tile_bubble(k, WORDS, 270, 100, (X - 20, head[1] + 10), 400)
    if u < 0.30:
        sfx(k, "SLAM!", max(60, land[0] - 120), land[1] - 120, 56, rot=-0.1, fill=(1, 1, 1))


BARS = [b1_don, b2_pam_v9, b3_rush_v9, b4_type_v9, b5_ask_v9, b5_no_v9, b6_post_v9, b7_don_v9, b8_roll_v9]


# ================================================================ v10 (Tomas 9 Dec): layers, bubble places, RUSH's panic
# - The marker writes ON the tile, so it is drawn over the bubble (it went under it).
# - Bubbles by the canon place table (DITreneris/uptimez docs/rules-bubbles.md): Pam and RUSH have hair, so `side`:
#   the box in clear wall beside the face, level with the mouth, the tail's tip on the cheek; the camera reframes
#   them to the left to make that wall. Don is bald: `overhead`, the tail touching his scalp.
# - RUSH panics first and types before he reads (series README): frantic through the NO, no smug turn.
# - Frame 0: the laptop out of the slam's frame ("as if Don slams the computer"), SLAM! by his hand.
BOX_W = 268                                          # a side box's width on the 540 frame (tiles scaled from 410)


def side_tiles(k, words, x0, y0, cheek, seed, hide=(), extra=None, w=BOX_W):
    """A tile bubble in place `side`: box at (x0, y0), w wide; the tail from its left edge, level with the mouth, to
    the cheek point. extra(k, slots) draws in the box's own (unscaled) units. Returns slots in frame units."""
    c = k.c
    sc = w / 410.0
    n = len(words)
    bh = 26 + n * (pt4.TILE_H + 12)
    my = cheek[1]
    ty0, ty1 = max(y0 + 14, my - 16), min(y0 + bh * sc - 14, my + 16)
    tail = [(x0 + 4, ty0), (cheek[0], cheek[1]), (x0 + 4, ty1)]
    kit.cut(k, tail, (1, 1, 1))
    c.save(); c.translate(x0, y0); c.scale(sc, sc)
    kit.cut(k, kit.rough_rect_pts(k, 0, 0, 410, bh, seed, j=1.6), (1, 1, 1))
    c.restore()
    c.move_to(*tail[0]); c.line_to(*tail[1]); c.line_to(*tail[2]); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    local, slots = {}, {}
    c.save(); c.translate(x0, y0); c.scale(sc, sc)
    for i, wd in enumerate(words):
        y = 18 + pt4.TILE_H / 2 + i * (pt4.TILE_H + 12)
        local[wd] = (205, y)
        slots[wd] = (x0 + 205 * sc, y0 + y * sc)
        if wd not in hide:
            pt4.big_tile(k, wd, 205, y, seed + 10 + i)
    if extra:
        extra(k, local)
    c.restore()
    return slots, sc


def overhead_tiles(k, words, cx, top, scalp, seed, scale=0.86, hide=(), extra=None):
    """Place `overhead` for Don's bare scalp: the box above, the tail's tip ON the scalp (a gap points at the wall)."""
    c = k.c
    sc = scale
    n = len(words)
    bh = 26 + n * (pt4.TILE_H + 12)
    x0 = cx - 205 * sc
    tail = [(cx - 16, top + bh * sc - 4), scalp, (cx + 16, top + bh * sc - 4)]
    kit.cut(k, tail, (1, 1, 1))
    c.save(); c.translate(x0, top); c.scale(sc, sc)
    kit.cut(k, kit.rough_rect_pts(k, 0, 0, 410, bh, seed, j=1.6), (1, 1, 1))
    c.restore()
    c.move_to(*tail[0]); c.line_to(*tail[1]); c.line_to(*tail[2]); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); c.translate(x0, top); c.scale(sc, sc)
    for i, wd in enumerate(words):
        y = 18 + pt4.TILE_H / 2 + i * (pt4.TILE_H + 12)
        if wd not in hide:
            pt4.big_tile(k, wd, 205, y, seed + 10 + i)
    if extra:
        extra(k, {wd: (205, 18 + pt4.TILE_H / 2 + i * (pt4.TILE_H + 12)) for i, wd in enumerate(words)})
    c.restore()


# ---------------------------------------------------------------- 1
CAM_A = (846, 280, 3.0)                               # laptop (765) off the left edge: nothing reads as slammed but the sheet


def b1_don(k, u):
    slam = ease(clamp(u / 0.12))
    X, F_, S_ = to_screen(CAM_A, *DON_DOOR)
    land = to_screen(CAM_A, 828, DESK_TOP)
    bt = -300 * kit.PEOPLE["DON"]["h"] + 78
    sh = (X - 40 * S_, F_ + (bt + 14) * S_)
    start = (sh[0] - 0.55 * 96 * S_, sh[1] + 0.35 * 96 * S_)           # the wind-up, out and up (elbow corridor)
    target = (lerp(start[0], land[0], slam), lerp(start[1], land[1], slam))
    ang, (hx, hy) = kit_ik(kit.PEOPLE["DON"], S_, -1, target[0], target[1], X, F_, low=True)
    kit.ARM_POSES["pt_slam"] = ang + (8, 0)

    def sheet(k):
        printout(k, land[0] - 6, land[1] + 6, -0.10, 1.0, flat=0.42)

    def don(k):
        R.contact(k, X, F_ + 2, 34 * S_ / 0.6)
        with canon_hands.people(left="palm"):
            dv.don(k, X, F_, S_, "pt_slam", "panic", look=(-0.3, 0.2))
    stage(k, CAM_A, on_desk=[_scr(sheet)], front=[don], pam=False)
    scalp = (X - 6, F_ + (bt - 94) * S_ + 6)
    overhead_tiles(k, WORDS, 270, 108, scalp, 400)
    if u < 0.30:
        sfx(k, "SLAM!", max(110, land[0] - 10), land[1] - 70, 56, rot=-0.1, fill=(1, 1, 1))   # on the sheet, under the hand


# ---------------------------------------------------------------- 2
CAM_B = (748, 255, 2.6)                               # Pam at the left: wall for her box on her right
_LAST_GRIP = [None]


def _b2_layout():
    X, F_, S_ = to_screen(CAM_B, *PAM_W)
    head = (X, F_ + (pm.BT - 44) * S_)
    r = 50 * S_
    cheek = (X + r * 0.92, head[1] + r * 0.35)
    x0 = cheek[0] + 16
    y0 = cheek[1] - 150                                             # v10b: raised; the mouth still inside the box's height
    return X, F_, S_, cheek, x0, y0


def b2_pam_v9(k, u):
    global PAM_X, PAM_FEET, PAM_S, TILE_Y, STRIKE_X
    X, F_, S_, cheek, x0, y0 = _b2_layout()
    PAM_X, PAM_FEET, PAM_S = X, F_, S_
    sc = PAM_BOX_W / 410.0
    tile_w = 412 * sc * 0.74                                       # v10b: the word, not the tile's edges
    TILE_Y = y0 + (18 + pt4.TILE_H / 2 + 1 * (pt4.TILE_H + 12)) * sc
    STRIKE_X = (x0 + 205 * sc - tile_w / 2 + 8, x0 + 205 * sc + tile_w / 2 - 8)
    HAND_MAX_Y[0] = to_screen(CAM_B, 0, DESK_TOP)[1] - 75 - 20           # v10b: the desk top's BACK edge
    if not getattr(b2_pam_v9, "_built10", False):
        _PATH.clear(); _build_path(); b2_pam_v9._built10 = True
    c = k.c
    _BASE[0] = c.get_matrix()
    c.save(); R.view(c, *CAM_B)

    def behind(k):
        c.save(); c.set_matrix(_BASE[0]); hands_lr.figure(); _b2_actors(k, u); c.restore()
    R.room(k, behind=[behind], chairs=(True, False))
    c.restore()
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)

    def extra(k, slots):
        sx, sy = slots["AUTHENTIC!"]
        for i_, wd in ((0, "BOLD!"), (2, "VIRAL!")):                # v4 gold: hers is gold without the glint
            gold_tile(k, wd, slots[wd][0], slots[wd][1], 410 + i_, "pam")
        if f <= 0:                                                  # the gold dies behind her marker's line
            gold_tile(k, "AUTHENTIC!", sx, sy, 412, "pam", die=strike, die_from_left=True)
        else:
            x_, y_ = pt4.fall(f, sx, sy, -120, 900, side=-1)
            gold_tile(k, "AUTHENTIC!", x_, y_, 412, "dead", rot=-f * 1.1, strike=1.0)
    side_tiles(k, WORDS, x0, y0, cheek, 410, hide=WORDS, extra=extra, w=PAM_BOX_W)
    if f <= 0 and strike > 0:                                         # the red line is where the nib has been
        xn = lerp(STRIKE_X[0], STRIKE_X[1], strike)
        pts = [_tip(*_PATH[x_], _TILT.get(x_, 0.0)) for x_ in range(int(STRIKE_X[0]), int(xn) + 1, 3)]
        if len(pts) > 1:
            c.set_source_rgb(0.85, 0.1, 0.1); c.set_line_width(7.5); c.set_line_cap(1); c.set_line_join(1)
            c.move_to(*pts[0])
            for q in pts[1:]:
                c.line_to(*q)
            c.stroke()
    if _LAST_GRIP[0] is not None:                                     # the marker writes ON the tile: over the bubble
        cx, cy, ang, w, side, tl = _LAST_GRIP[0]
        marker(k.c, cx, cy, ang + tl, w)
        _thumb_up(k.c, cx, cy, w, ang, side, "front")
    if f >= 1:
        sfx(k, "CLUNK", 300, 660, 44, rot=-0.1, fill=(1, 1, 1))


def _b2_actors(k, u):
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)
    x = lerp(STRIKE_X[0], STRIKE_X[1], strike) if f <= 0 else STRIKE_X[1]
    a1, a2 = _arm_for(x)                                              # v10b: she holds the end pose while it falls
    tl = math.radians(_tilt_for(x))                                    # (her fist stays above the desk)
    R.contact(k, PAM_X, PAM_FEET, 28 * PAM_S / 0.5)
    with canon_hands.people(right=_HELD):
        pm.pam(k, PAM_X, PAM_FEET, PAM_S, (-8, 0, a1, a2), "stare", look=(0.9, -0.9))
        rec = last_hand(1)
    cx, cy, ang, w, side = grip(k, rec, None, flip=1)
    _LAST_GRIP[0] = (cx, cy, ang, w, side, tl)
    _thumb_up(k.c, cx, cy, w, ang, side, "back")
    marker(k.c, cx, cy, ang + tl, w)
    _thumb_up(k.c, cx, cy, w, ang, side, "front")


# ---------------------------------------------------------------- 3
CAM_C = (846, 285, 2.6)                               # RUSH at the left: wall for his box on his right


def b3_rush_v9(k, u):
    mist = clamp((u - 0.10) / 0.30) if u < 0.62 else 0.0
    f = clamp((u - 0.62) / 0.33)
    X, F_, S_ = to_screen(CAM_C, *RUSH_W)
    kit.ARM_POSES["pt_spray"] = SPRAY

    def rush(k):
        c = k.c
        c.save(); c.set_matrix(_BASE[0])
        with canon_hands.people(right=_HELD):
            rv.rush(k, X, F_, S_, "pt_spray", "ew", look=(0.7, -0.8), seed=639)
            rec = last_hand(1)
        skin = kit.PEOPLE["RUSH"]["skin"]
        cx, cy, ang, w, side = grip(k, rec, None, flip=1)
        if math.sin(ang) > 0:
            cx, cy, ang, w, side = grip(k, rec, None, flip=-1)
        canon_hands.wrap_palm(k.c, cx, cy, w, ang + math.pi, skin, -side, "back")
        k.c.save(); k.c.translate(cx, cy); k.c.rotate(ang + math.pi / 2); bottle(k, 0, 0, w * 0.62, tall=1.9); k.c.restore()
        canon_hands.wrap_palm(k.c, cx, cy, w, ang + math.pi, skin, -side, "front")   # v10c: the thumb toward the cap
        c.restore()

    def shadow(k):
        R.contact(k, RUSH_W[0], RUSH_W[1], 26)
    stage2(k, CAM_C, behind=[shadow, rush])
    bt = -300 * kit.PEOPLE["RUSH"]["h"] + 78
    head = (X, F_ + (bt - 44) * S_)
    r = 50 * S_
    cheek = (X + r * 0.95, head[1] + r * 0.35)

    def extra(k, slots):
        sx, sy = slots["VIRAL!"]
        gold_tile(k, "BOLD!", slots["BOLD!"][0], slots["BOLD!"][1], 420, "rush")    # v4 gold: his is matte already
        if f <= 0:                                                  # the last shine goes with the mist
            gold_tile(k, "VIRAL!", sx, sy, 422, "rush", die=mist, mist=mist)
        else:
            x, y = pt4.fall(f, sx, sy, 470, 900)
            gold_tile(k, "VIRAL!", x, y, 422, "dead", rot=f * 1.2)
    side_tiles(k, ["BOLD!", "VIRAL!"], cheek[0] + 16, cheek[1] - 90, cheek, 420, hide=("BOLD!", "VIRAL!"), extra=extra)
    if 0.10 < u < 0.50:
        sfx(k, "PSSHT", 330, 700 - 60, 42, rot=-0.08, fill=(1, 1, 1))


# ---------------------------------------------------------------- 6: frantic through the NO (he types before he reads)
def b5_no_v9(k, u):
    if u < 0.45:
        rush_face_v9(k, "frantic", (-0.7, 0.8))
        return
    up = ease(clamp((u - 0.45) / 0.15)); down = ease(clamp((u - 0.62) / 0.08))
    tx = lerp(KEYS_RUSH[0], 736, up); ty = lerp(KEYS_RUSH[1], 300, up)
    tx = lerp(tx, 741, down); ty = lerp(ty, LAP_C[1] - LAP_C[2] * 0.62 + 8, down)
    stage2(k, CAM_E, behind=[_rush_behind("frantic", (-0.9, 0.6), (tx, ty))])
    if 0.70 < u < 0.90:
        sfx(k, "THUD!", 300, 200, 56, rot=0.1)


# ---------------------------------------------------------------- 8: the bubble's tail on his scalp
_b7_prev = b7_don_v9


def b7_don_v10(k, u):
    moved = u > 0.04
    lean = ease(clamp(u / 0.4))
    sc_ = lerp(1.9, 2.3, lean)
    z = sc_ / R.DON_HOME[2]
    ft = lerp(1060, 1160, lean)
    cam = (R.DON_HOME[0], R.DON_HOME[1] - (ft - 480) / z, z)
    if moved:
        bt = -300 * kit.PEOPLE["DON"]["h"] + 78
        kit.ARM_POSES["pt_chest"] = kit_ik(kit.PEOPLE["DON"], sc_, -1, 270 + 14 * sc_, ft + (bt + 44) * sc_, 270, ft,
                                           low=True)[0] + (8, 0)
    out = {}

    def don(k):
        R.contact(k, 270, ft + 2, 34 * sc_ / 0.6)
        with canon_hands.people(left="palm" if moved else "quiet"):   # canon row "Palm on his own chest" (9 Dec)
            out["p"] = dv.don(k, 270, ft, sc_, "pt_chest" if moved else "stand",
                              "pleased" if moved else "shock", look=(0, 0.4), chin=1 if moved else 0)
    stage(k, cam, front=[don], pam=False)
    hx, hy = out["p"]["head"]
    if moved:
        d = clamp((u - 0.35) / 0.6)
        tx_, ty_ = hx + 50, hy - 6 + d * 46
        if d > 0.05:
            k.c.set_source_rgba(0.45, 0.8, 1.0, 0.55); k.c.set_line_width(4); k.c.set_line_cap(1)
            k.c.move_to(hx + 49, hy - 8); k.c.line_to(tx_, ty_ - 10); k.c.stroke()
        kit.cut(k, [(tx_, ty_ - 15), (tx_ + 7, ty_ - 1), (tx_ + 6, ty_ + 6), (tx_, ty_ + 9), (tx_ - 6, ty_ + 6),
                    (tx_ - 7, ty_ - 1)], (0.45, 0.8, 1.0), shadow=False, lw=1.6)
    gl = (u * BAR - 1.02) / 0.40                                     # v4 gold: the only gold left is in his eye:
    if moved and 0 < gl < 1:                                         # one glint over the tear on "about ME"
        a_ = math.sin(gl * math.pi); r_ = 26 * a_
        k.c.save(); k.c.translate(tx_ + 2, ty_ - 4); k.c.rotate(0.4 * gl)
        k.c.move_to(0, -r_)
        for i_ in range(1, 8):
            rr = r_ if i_ % 2 == 0 else r_ * 0.22
            k.c.line_to(rr * math.sin(i_ * math.pi / 4), -rr * math.cos(i_ * math.pi / 4))
        k.c.close_path(); k.c.set_source_rgb(*GOLD); k.c.fill_preserve()
        k.c.set_source_rgb(*INK); k.c.set_line_width(1.8); k.c.stroke(); k.c.restore()
    line = "...Finally." if u < 0.39 else "A post about me."
    kit.bubble(k, line, hx, hy - 50 * sc_ + 10, y=150, size=44)         # overhead: the tail's tip on his scalp


BARS = [b1_don, b2_pam_v9, b3_rush_v9, b4_type_v9, b5_ask_v9, b5_no_v9, b6_post_v9, b7_don_v10, b8_roll_v9]


# ================================================================ v10b (Tomas 9 Dec: "markeris per didelis", "ranką dengia stalas",
# "rankos lankstosi 3-4 vietose"). Pam's arm: two bones, NO wrist bend (the marker crosses the fist as grip() holds it).
# The model now puts the fist where the rig draws it: grip()'s centre sits 41 px on along the forearm, 1.9 across
# (measured on pam_mf, constant over poses), so the nib in the solve is the nib on screen. Fist AND elbow above the
# desk top's BACK edge (her arm behind the desk is hidden from there, not from the front edge). The elbow may go out
# to shoulder height (canon arm_ik elbow="out"). The marker is the shortest that keeps the nib on the word, 240 at most.
A1_RANGE = (5.0, 100.0)
FIST_OFF = (41.0, 1.9)


def _fist(a1, a2):
    (hx, hy), d = _pam_arm(a1, a2)
    return hx + FIST_OFF[0] * d[0] - FIST_OFF[1] * d[1], hy + FIST_OFF[0] * d[1] + FIST_OFF[1] * d[0], d


def _tip(a1, a2):
    fx, fy, d = _fist(a1, a2)
    a = math.atan2(d[1], d[0]) - math.pi / 2
    return fx + STICK_L * math.cos(a), fy + STICK_L * math.sin(a)


def _elbow(a1):
    ln = 48 * PAM_S
    shx, shy = PAM_X + 40 * PAM_S, PAM_FEET + (pm.BT + 14) * PAM_S
    r1 = math.radians(a1)
    return shx + math.sin(r1) * ln, shy + math.cos(r1) * ln


def _bad(a1, a2):
    if HAND_MAX_Y[0] is None:
        return False
    return _fist(a1, a2)[1] > HAND_MAX_Y[0] or _pam_arm(a1, a2)[0][1] > HAND_MAX_Y[0] or _elbow(a1)[1] > HAND_MAX_Y[0] + 10


def _solve(x, prev=None):
    best = None
    for i in range(96):
        a1 = A1_RANGE[0] + (A1_RANGE[1] - A1_RANGE[0]) * i / 95
        for j in range(71):
            a2 = A2_RANGE[0] + (A2_RANGE[1] - A2_RANGE[0]) * j / 70
            if _bad(a1, a2):
                continue
            tx, ty = _tip(a1, a2)
            e = math.hypot(tx - x, ty - TILE_Y) + 0.05 * abs(a1 - 40)
            if best is None or e < best[0]:
                best = (e, a1, a2)
    return best[1], best[2]


def _build_path():
    global STICK_L
    xs = (STRIKE_X[0], sum(STRIKE_X) / 2, STRIKE_X[1])
    best = None
    for L in range(100, 241, 10):
        STICK_L = float(L)
        e = max(math.hypot(_tip(*_solve(x))[0] - x, _tip(*_solve(x))[1] - TILE_Y) for x in xs)
        if best is None or e + 0.005 * L < best[0]:
            best = (e + 0.005 * L, L, e)
    STICK_L = float(best[1])
    x0_, x1_ = int(STRIKE_X[0]), int(STRIKE_X[1])
    a1, a2 = _solve(x0_)
    _PATH.clear(); _PATH[x0_] = (a1, a2)
    for x in range(x0_ + 1, x1_ + 1):
        bb = None
        for i in range(-10, 11):
            b1 = min(A1_RANGE[1], max(A1_RANGE[0], a1 + i * 0.3))
            for j in range(-10, 11):
                b2 = min(A2_RANGE[1], max(A2_RANGE[0], a2 + j * 0.3))
                if _bad(b1, b2):
                    continue
                tx, ty = _tip(b1, b2)
                e = math.hypot(tx - x, ty - TILE_Y) + 0.02 * (abs(b1 - a1) + abs(b2 - a2))
                if bb is None or e < bb[0]:
                    bb = (e, b1, b2)
        a1, a2 = bb[1], bb[2]
        _PATH[x] = (a1, a2)


PAM_BOX_W = 240                                                       # v10b: Pam's box a little narrower: the word in her reach



# v10b: the marker may sit up to 20 deg slanted IN the fist (the fist and wrist stay straight on the forearm: no extra
# joint). The slant goes toward the word, so her straight-armed reach stays inside the canon 145 deg.
TILT_MAX = 20.0
_TILT = {}


def _tip(a1, a2, tl=0.0):
    fx, fy, d = _fist(a1, a2)
    a = math.atan2(d[1], d[0]) - math.pi / 2 + math.radians(tl)
    return fx + STICK_L * math.cos(a), fy + STICK_L * math.sin(a)


def _solve(x, prev=None):
    best = None
    for i in range(96):
        a1 = A1_RANGE[0] + (A1_RANGE[1] - A1_RANGE[0]) * i / 95
        for j in range(71):
            a2 = A2_RANGE[0] + (A2_RANGE[1] - A2_RANGE[0]) * j / 70
            if _bad(a1, a2):
                continue
            for tl in range(0, int(TILT_MAX) + 1, 4):
                tx, ty = _tip(a1, a2, tl)
                e = math.hypot(tx - x, ty - TILE_Y) + 0.05 * abs(a1 - 40) + 0.03 * tl
                if best is None or e < best[0]:
                    best = (e, a1, a2, float(tl))
    return best[1:]


def _build_path():
    global STICK_L
    xs = (STRIKE_X[0], sum(STRIKE_X) / 2, STRIKE_X[1])
    best = None
    for L in range(100, 241, 10):
        STICK_L = float(L)
        e = max(math.hypot(_tip(*_solve(x))[0] - x, _tip(*_solve(x))[1] - TILE_Y) for x in xs)
        if best is None or e + 0.005 * L < best[0]:
            best = (e + 0.005 * L, L, e)
    STICK_L = float(best[1])
    x0_, x1_ = int(STRIKE_X[0]), int(STRIKE_X[1])
    a1, a2, tl = _solve(x0_)
    _PATH.clear(); _TILT.clear(); _PATH[x0_] = (a1, a2); _TILT[x0_] = tl
    for x in range(x0_ + 1, x1_ + 1):
        bb = None
        for i in range(-8, 9):
            b1 = min(A1_RANGE[1], max(A1_RANGE[0], a1 + i * 0.35))
            for j in range(-8, 9):
                b2 = min(A2_RANGE[1], max(A2_RANGE[0], a2 + j * 0.35))
                if _bad(b1, b2):
                    continue
                for m in (-0.5, 0.0, 0.5):
                    v = min(TILT_MAX, max(0.0, tl + m))
                    tx, ty = _tip(b1, b2, v)
                    e = math.hypot(tx - x, ty - TILE_Y) + 0.02 * (abs(b1 - a1) + abs(b2 - a2) + abs(v - tl))
                    if bb is None or e < bb[0]:
                        bb = (e, b1, b2, v)
        a1, a2, tl = bb[1:]
        _PATH[x] = (a1, a2); _TILT[x] = tl


def _tilt_for(x):
    return _TILT.get(min(int(STRIKE_X[1]), max(int(STRIKE_X[0]), round(x))), 0.0)


def _thumb_up(c, cx, cy, w, ang, side, part):
    """v10c (Tomas 9 Dec: "nykštys turi būti viršuje"): hands_v6.wrap_palm puts the little finger toward the handle's
    top and the thumb toward its bottom (a dagger held point down). A marker is held thumb and index toward the nib:
    the same palm with its handle axis turned round and its side swapped, so the wrist stays on the forearm and only
    the finger order flips."""
    canon_hands.wrap_palm(c, cx, cy, w, ang + math.pi, pm.SKIN, -side, part)


# ================================================================ v4 lips (Tomas 9 Dec: "tvarkom lūpas")
# The repo's lip sync (docs/rules-lipsync.md; lessons 256, 272, 273): pt_lips.json (python3 pt_lips.py) holds a mouth
# code per 1/12 s for DON, PAM and RUSH; the mouths are iwry_mouths' Day One set, drawn AFTER each rig's face (272).
# The rigs are wrapped once, here, for this film's process only (283: a patch on import must not apply twice).
# The mouth leads the sound by LIP_LEAD (2 frames; new to this repo, to be judged on the motion test).
import json as _json
import os
import iwry_mouths as _im

LIP_LEAD = 2 / 30
_NOW = [0.0]
_DON_MOUTH_S = [1.0]
try:
    _LIPS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pt_lips.json")))
except FileNotFoundError:
    _LIPS = {}


def lip(who):
    seq = _LIPS.get(who)
    if not seq:
        return ""
    return seq[int(((_NOW[0] + LIP_LEAD) % L) * 12) % len(seq)]


def _mouth_on(k, head, s, fn):
    c = k.c
    c.save(); c.translate(head[0], head[1]); c.scale(s, s); fn(); c.restore()


if not getattr(rv, "_pt_lips", False):
    rv._pt_lips = True
    _rush0, _don0, _pam0 = rv.rush, dv.don, pm.pam

    def _rush_l(k, x, feet, s=1.0, *a, **kw):
        o = _rush0(k, x, feet, s, *a, **kw)
        code = lip("RUSH")
        if code and o and "head" in o:
            _mouth_on(k, o["head"], s, lambda: _im.mouth(k, 0, 4 + 24, code, kit.PEOPLE["RUSH"]["skin"],
                                                         erase=(21, 13), seed=660))
        return o

    def _don_l(k, x, feet, s=1.0, *a, **kw):
        o = _don0(k, x, feet, s, *a, **kw)
        code = lip("DON")
        if code and o and "head" in o:
            m = _DON_MOUTH_S[0]
            _mouth_on(k, (o["head"][0], o["head"][1] + (4 + 28) * s * (1 - m)), s * m,
                      lambda: _im.don_mouth(k, (0, 0), code, chin=kw.get("chin", 0)))
        return o

    def _pam_l(k, *a, **kw):
        code = lip("PAM")
        if code and "mouth" not in kw and len(a) < 11:
            kw["mouth"] = code
        return _pam0(k, *a, **kw)
    rv.rush, dv.don, pm.pam = _rush_l, _don_l, _pam_l

_frame0 = frame


def frame(k, t):
    _NOW[0] = t % L
    _frame0(k, t)


# ================================================================ v4 motion (docs/rules-motion.md; Tomas 9 Dec: "tvarkom judesį")
# Shared: a blink per character on a seeded, jittered schedule (2 frames closing, 1 shut, 3 opening, a half-shut
# drawing each way), a breath (torso scale on a ~100-frame sine, a phase per character), a damped overshoot.
# Bar 1 first (the slam): anticipation, a 3-frame strike on ones, 3 frames of hit-stop, a decaying shake, the settle.
import random as _random
import cairo

FPB = 56                                                              # frames per bar
_DON_MOUTH_S = [1.0]


def _blink_times(who):
    r = _random.Random(sum(map(ord, who)) * 7)
    out, f = [], r.uniform(20, 50)
    n = int(round(L * 30))
    while f < n - 10:
        out.append(f); f += r.uniform(63, 117)                        # every 60-120 frames, jittered
    return out


_BLINKS = {w: _blink_times(w) for w in ("DON", "RUSH")}


def blink(who, extra=()):
    """0 open, 0.5 half, 1 shut at this frame."""
    f = _NOW[0] * 30
    for b in list(_BLINKS.get(who, ())) + list(extra):
        d = f - b
        if 0 <= d < 6:
            return (0.5, 1.0, 1.0, 0.7, 0.4, 0.15)[int(d)]
    return 0.0


def _lids(k, skin, amount, r=13.5):
    """Lids over both eyes in the face's own units (eyes at (+-17, 0)): skin down from the top, a lid line."""
    c = k.c
    for sx in (-17, 17):
        c.save()
        c.new_path(); c.arc(sx, 0, r + 1.2, 0, 2 * math.pi); c.clip()
        yl = -r - 2 + (2 * r + 2) * (0.5 + 0.5 * amount) * amount ** 0.3
        yl = min(yl, 3.0)
        c.set_source_rgb(*skin); c.rectangle(sx - r - 2, -r - 3, 2 * r + 4, yl + r + 3); c.fill()
        if amount >= 0.95:
            c.set_source_rgb(*skin); c.rectangle(sx - r - 2, -r - 3, 2 * r + 4, 2 * r + 6); c.fill()
        c.restore()
        c.set_source_rgb(*INK); c.set_line_width(3.2); c.set_line_cap(1)
        yy = 2.0 if amount >= 0.95 else yl
        hw = math.sqrt(max(1.0, r * r - yy * yy)) if abs(yy) < r else 3
        c.move_to(sx - hw, yy); c.curve_to(sx - hw * 0.4, yy + 2.5, sx + hw * 0.4, yy + 2.5, sx + hw, yy); c.stroke()


def breath(who):
    ph = {"DON": 0.0, "PAM": 2.1, "RUSH": 4.0}.get(who, 1.0)
    return 1.0 + 0.012 * math.sin(2 * math.pi * _NOW[0] * 30 / 100 + ph)


def overshoot(g, amp=1.0, decay=0.28, w=0.85):
    """A damped bounce after an arrival, g frames ago: amp at 0, through zero, shrinking (closed form)."""
    return amp * math.exp(-decay * g) * math.cos(w * g) if g >= 0 else 0.0


_NO_BLINK = ("pleased", "happy", "smug", "squint", "hollow", "ew")
_don1, _rush1 = dv.don, rv.rush


def _don_m(k, x, feet, s=1.0, pose="stand", face="neutral", *a, **kw):
    o = _don1(k, x, feet, s, pose, face, *a, **kw)
    b = blink("DON")
    if b and face not in _NO_BLINK and o and "head" in o:
        _mouth_on(k, (o["head"][0], o["head"][1] + 4 * s), s, lambda: _lids(k, kit.PEOPLE["DON"]["skin"], b))
    return o


def _rush_m(k, x, feet, s=1.0, pose="stand", face="neutral", *a, **kw):
    o = _rush1(k, x, feet, s, pose, face, *a, **kw)
    b = blink("RUSH")
    if b and face not in _NO_BLINK and o and "head" in o:
        _mouth_on(k, (o["head"][0], o["head"][1]), s, lambda: _lids(k, kit.PEOPLE["RUSH"]["skin"], b, r=14.0))
    return o


if not getattr(rv, "_pt_motion", False):
    rv._pt_motion = True
    dv.don, rv.rush = _don_m, _rush_m


def b1_don_v4(k, u):
    f = u * FPB
    fe = f if f < 7 else (7.0 if f < 10 else f - 3)                   # hit-stop: 3 frames held on the contact
    g = fe - 7                                                         # frames since the contact (after the stop)
    X, F_, S_ = to_screen(CAM_A, *DON_DOOR)
    land = to_screen(CAM_A, 808, DESK_TOP)                             # v4c: 60 px further from him (at 828 the hand landed
                                                                       # 51 px from his shoulder: the elbow folded into his torso)
    bt = -300 * kit.PEOPLE["DON"]["h"] + 78
    sh = (X - 40 * S_, F_ + (bt + 14) * S_)
    start = (sh[0] - 0.62 * 96 * S_, sh[1] - 0.30 * 96 * S_)           # the sheet held up at head height (frame 0)
    back = (sh[0] - 0.50 * 96 * S_, sh[1] - 0.55 * 96 * S_)            # the anticipation: higher and back
    if fe < 4:                                                         # anticipation: up and back, the body with it
        a = ease(fe / 4)
        target = (lerp(start[0], back[0], a), lerp(start[1], back[1], a))
        fwd = -2.5 * a
    elif fe < 7:                                                       # the strike: 3 frames, accelerating
        q = ((fe - 4) / 3) ** 2
        r0, a0 = math.hypot(back[0] - sh[0], back[1] - sh[1]), math.atan2(back[1] - sh[1], back[0] - sh[0])
        r1, a1 = math.hypot(land[0] - sh[0], land[1] - sh[1]), math.atan2(land[1] - sh[1], land[0] - sh[0])
        if a1 > 0 > a0:
            a0 += 2 * math.pi                                          # the short way round: down the front, an arc
        rr, aa = lerp(r0, r1, q), lerp(a0, a1, q)                      # (a straight line passed by the shoulder: 56 deg)
        target = (sh[0] + rr * math.cos(aa), sh[1] + rr * math.sin(aa))
        fwd = lerp(-2.5, 1.2, q)
    else:                                                              # the settle: a damped bounce onto +2.5 deg
        target = land
        fwd = 0.2 + overshoot(g, 1.0)
    rot = -math.radians(fwd)                                           # forward = toward the desk (screen-left)
    br = breath("DON")
    # the hand's target in the rig's own (leaning, breathing) frame, so the palm stays on the sheet
    dx, dy = target[0] - X, target[1] - F_
    tx = X + dx * math.cos(-rot) - dy * math.sin(-rot)
    ty = F_ + (dx * math.sin(-rot) + dy * math.cos(-rot)) / br
    ang, _h = kit_ik(kit.PEOPLE["DON"], S_, -1, tx, ty, X, F_, low=True)
    kit.ARM_POSES["pt_slam"] = ang + (8, 0)
    shake = 9.0 * max(0.0, 1 - g / 6.0) * math.cos(g * math.pi) if 0 <= g < 6 and f >= 7 else 0.0
    c = k.c
    c.save(); c.translate(0, shake)

    def sheet(k):                                                      # the printout comes down under his palm
        px, py = (target[0], target[1]) if fe < 7 else land
        printout(k, px - 6, py + 6, -0.10 - 0.25 * max(0.0, (7 - fe) / 7), 1.0, flat=0.42)

    def don(k):
        R.contact(k, X, F_ + 2, 34 * S_ / 0.6)
        k.c.save(); k.c.translate(X, F_); k.c.rotate(rot); k.c.scale(1, br); k.c.translate(-X, -F_)
        _DON_MOUTH_S[0] = 1.4                                          # he shouts: the spoken mouths bigger
        try:
            with canon_hands.people(left="palm"):
                dv.don(k, X, F_, S_, "pt_slam", "panic", look=(-0.3, 0.2))
        finally:
            _DON_MOUTH_S[0] = 1.0
            k.c.restore()
    stage(k, CAM_A, on_desk=[_scr(sheet)], front=[don], pam=False)
    hd = (0.0, (bt - 94) * S_ + 6)
    scalp = (X - 6 + hd[0] * math.cos(rot) - hd[1] * math.sin(rot), F_ + hd[0] * math.sin(rot) + hd[1] * math.cos(rot) * br)
    cues = _LIPS.get("cues", {})                                       # each word pops as he shouts it (measured
    tnow = u * BAR                                                     # on his take: pt_lips.py), 2 frames ahead
    since = {wd: (tnow + LIP_LEAD - cues.get(wd, 0.0)) * 30 for wd in WORDS}
    grow_bubble(k, WORDS, 222, 350, scalp, 400, since, scale=0.84)   # v4b: left of the gold door plate
    if 7 <= f < 26:                                                    # SLAM! pops on the contact frame
        pop = 1.0 + 0.35 * math.exp(-max(0.0, f - 7) / 2.0)
        sfx(k, "SLAM!", max(168, land[0] + 6), land[1] - 108, 56 * pop, rot=-0.1, fill=(1, 1, 1))   # above the hand, off the arm
    c.restore()


BARS[0] = b1_don_v4


# ================================================================ v4 gold (grill 9 Dec: "blizga pas Don, miršta krisdami")
# The buzzwords are the gold of Don's own door plate (bp_set: 0.85, 0.70, 0.30). The shine fades down the chain:
# DON full gold with a glint as each word pops; PAM gold, no glint; RUSH a matte pale yellow; a struck or sprayed
# tile dies to grey card before it falls. No hanging sparkles (lesson 37: a glint comes and goes). The bubble grows
# with each word (frame 0 has none): a new word pops in nearest his head and pushes the earlier ones up.
GOLD = (0.85, 0.70, 0.30)
TILE_FILL = {"don": GOLD, "pam": (0.86, 0.75, 0.42), "rush": (0.88, 0.83, 0.62), "dead": (0.74, 0.72, 0.68)}
TILE_INK = {"don": (0.20, 0.13, 0.03), "pam": (0.20, 0.13, 0.03), "rush": (0.22, 0.17, 0.08), "dead": (0.38, 0.36, 0.34)}


def _mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def gold_tile(k, word, x, y, seed, state="don", rot=0.0, size=52, glint=None, die=0.0, die_from_left=False,
              strike=0.0, mist=0.0):
    """pt4.big_tile in a state. glint: 0..1, a white band crossing once and a four-pointed star at its corner.
    die: 0..1 toward grey card (from the left edge on, with die_from_left: behind Pam's marker line)."""
    c = k.c
    c.select_font_face(kit.FONT)
    c.set_font_size(size)
    w = c.text_extents(word).width + 36
    h = pt4.TILE_H
    fill, ink = TILE_FILL[state], TILE_INK[state]
    c.save()
    c.translate(x, y); c.rotate(rot)
    if die_from_left and 0 < die < 1:
        kit.rect(k, -w / 2, -h / 2, w, h, fill, seed, lw=2.4)
        c.save(); c.rectangle(-w / 2 + 1.5, -h / 2 + 1.5, (w - 3) * die, h - 3); c.clip()
        c.set_source_rgb(*TILE_FILL["dead"]); c.paint(); c.restore()
        tcol = ink
    else:
        kit.rect(k, -w / 2, -h / 2, w, h, _mix(fill, TILE_FILL["dead"], die), seed, lw=2.4)
        tcol = _mix(ink, TILE_INK["dead"], die)
    if state == "don" and die == 0:                                    # a soft lit upper half: metal, not paint
        c.save(); c.rectangle(-w / 2 + 3, -h / 2 + 3, w - 6, h * 0.36); c.clip()
        c.set_source_rgba(1, 1, 1, 0.22); c.paint(); c.restore()
    kit.text(k, word, 0, 0, size, tcol)
    if die_from_left and 0 < die < 1:                                  # the dead part's letters go grey too
        c.save(); c.rectangle(-w / 2, -h / 2, w * die, h); c.clip(); kit.text(k, word, 0, 0, size, TILE_INK["dead"]); c.restore()
    if glint is not None and 0 < glint < 1:
        gx = -w / 2 - 30 + (w + 60) * glint
        c.save(); c.rectangle(-w / 2 + 2, -h / 2 + 2, w - 4, h - 4); c.clip()
        c.move_to(gx - 14, h / 2); c.line_to(gx + 6, -h / 2); c.line_to(gx + 26, -h / 2); c.line_to(gx + 6, h / 2)
        c.close_path(); c.set_source_rgba(1, 1, 1, 0.80); c.fill(); c.restore()
        a = math.sin(glint * math.pi)                                  # the star: grows, turns a little, goes
        sx_, sy_, r = w / 2 - 8, -h / 2 + 6, 20 * a
        c.save(); c.translate(sx_, sy_); c.rotate(0.3 * glint)
        c.move_to(0, -r)
        for i_ in range(1, 8):
            rr = r if i_ % 2 == 0 else r * 0.22
            c.line_to(rr * math.sin(i_ * math.pi / 4), -rr * math.cos(i_ * math.pi / 4))
        c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke(); c.restore()
    if strike > 0:
        c.set_source_rgb(0.85, 0.1, 0.1); c.set_line_width(9); c.set_line_cap(1)
        x0 = -w / 2 + 6
        c.move_to(x0, 6); c.line_to(x0 + (w - 12) * strike, -4 + 8 * math.sin(strike * 9)); c.stroke()
    if mist > 0:
        for i_ in range(7):
            a_ = i_ / 7 * 2 * math.pi
            r_ = 24 + 26 * mist
            c.arc(math.cos(a_) * r_ * 1.6, math.sin(a_) * r_ * 0.6, 14 + 10 * mist, 0, 2 * math.pi)
            c.set_source_rgba(0.85, 0.95, 1.0, 0.75 * (1 - mist * 0.5)); c.fill()
    c.restore()
    return w


def grow_bubble(k, words, cx, bottom, scalp, seed, since, scale=0.86):
    """Don's bubble, bottom-anchored over his scalp. since[word]: frames since its cue (negative: not yet). Each
    word pops in at the bottom and the earlier ones step up; the box grows with them. Nothing before the first."""
    c = k.c
    sc = scale
    step = pt4.TILE_H + 12
    n_eff = 0.0
    for wd in words:
        d = since.get(wd, -1)
        if d >= -2:                                                    # the box and the older words move 2 frames
            n_eff += min(1.0, (d + 2) / 3.0) + 0.10 * overshoot(max(0.0, d - 1), 1.0, 0.45, 1.1)   # ahead: room first, then the word
    if n_eff <= 0.02:
        return
    bh = 26 + n_eff * step
    top = bottom - bh * sc
    c.select_font_face(kit.FONT); c.set_font_size(52)                 # v4b: the box as wide as its widest word (a small
    bw = 0.0                                                           # tile in a 410 box was mostly white)
    for wd in words:
        d = since.get(wd, -9)
        if d >= -2:
            bw = max(bw, (c.text_extents(wd).width + 36 + 44) * min(1.0, 0.6 + 0.4 * (d + 2) / 3.0))
    x0 = cx - bw / 2 * sc
    tb = max(x0 + 24, min(x0 + bw * sc - 24, scalp[0] - 30))           # the tail leaves the box nearest his scalp
    tail = [(tb - 16, bottom - 4), (scalp[0] - 14, scalp[1] + 4), (tb + 16, bottom - 4)]
    kit.cut(k, tail, (1, 1, 1))
    c.save(); c.translate(x0, top); c.scale(sc, sc)
    kit.cut(k, kit.rough_rect_pts(k, 0, 0, bw, bh, seed, j=1.6), (1, 1, 1))
    c.restore()
    c.move_to(*tail[0]); c.line_to(*tail[1]); c.line_to(*tail[2]); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); c.translate(x0, top); c.scale(sc, sc)
    shown = [wd for wd in words if since.get(wd, -1) >= 0]
    for i, wd in enumerate(shown):                                     # the newest at the bottom
        d = since[wd]
        below = sum(min(1.0, (since[w2] + 2) / 3.0) for w2 in words[words.index(wd) + 1:] if since.get(w2, -9) >= -2)
        y = bh - 8 - step / 2 - below * step
        pop = 0.55 + 0.45 * min(1.0, d / 2.0) + 0.22 * overshoot(max(0.0, d - 2), 1.0, 0.45, 1.1) if d < 14 else 1.0
        c.save(); c.translate(bw / 2, y); c.scale(pop, pop)
        gold_tile(k, wd, 0, 0, seed + 10 + words.index(wd), "don", rot=0.10 * overshoot(max(0.0, d - 1), 1.0, 0.5, 1.3),
                  glint=(d - 1) / 9.0 if 1 <= d <= 10 else None)
        c.restore()
    c.restore()


# ================================================================ v4 motion, bars 2-9 (Tomas 9 Dec after the bar 1 test: "B, judam
# toliau": characters on twos, strikes and screens on ones; the slam, the lips and the word pops approved).
# Don big and snappy, Pam nearly still (her arm, her eyes after the falling word), RUSH fast and shaking.
# Screens (grill): a slow push-in and a live interface. docs/rules-motion.md.
ONES = {0: [(4, 13)], 4: [(0, 56)], 5: [(34, 56)], 6: [(0, 56)], 8: [(0, 56)]}   # bar: frame ranges drawn on ones


def _jit(amp=1.2, hz=15.0, ph=0.0):
    """RUSH's shake: a small two-axis tremble (sampled on the frame, so on twos it steps)."""
    t = _NOW[0]
    return amp * math.sin(2 * math.pi * hz * t + ph), amp * 0.6 * math.sin(2 * math.pi * hz * 1.37 * t + ph + 1.0)


def _dart(period=7, a=(-0.6, 0.8), b=(0.5, 0.7)):
    """Panic eyes: the gaze jumps between two points every `period` frames."""
    return a if int(_NOW[0] * 30 / period) % 2 == 0 else b


def _about(k, x, y, rot=0.0, sx=1.0, sy=1.0, dx=0.0, dy=0.0):
    c = k.c
    c.translate(x + dx, y + dy); c.rotate(rot); c.scale(sx, sy); c.translate(-x, -y)


# ---------------------------------------------------------------- 2: Pam's eyes follow the dead word down
_b2_actors_v10 = _b2_actors


def _b2_actors(k, u):
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)
    x = lerp(STRIKE_X[0], STRIKE_X[1], strike) if f <= 0 else STRIKE_X[1]
    a1, a2 = _arm_for(x)
    tl = math.radians(_tilt_for(x))
    look = (0.9, -0.9) if f <= 0 else (lerp(0.9, -0.7, ease(clamp(f / 0.35))), lerp(-0.9, 0.9, ease(clamp(f / 0.5))))
    R.contact(k, PAM_X, PAM_FEET, 28 * PAM_S / 0.5)
    with canon_hands.people(right=_HELD):
        pm.pam(k, PAM_X, PAM_FEET, PAM_S, (10, 8, a1, a2), "stare", look=look)   # her other hand behind the desk
        rec = last_hand(1)
    cx, cy, ang, w, side = grip(k, rec, None, flip=1)
    _LAST_GRIP[0] = (cx, cy, ang, w, side, tl)
    _thumb_up(k.c, cx, cy, w, ang, side, "back")
    marker(k.c, cx, cy, ang + tl, w)
    _thumb_up(k.c, cx, cy, w, ang, side, "front")


# ---------------------------------------------------------------- 3: RUSH recoils from his own spray, shaking
_b3_v10 = b3_rush_v9


def b3_rush_v4(k, u):
    f = u * FPB
    g = f - 6                                                          # the squeeze at frame 6
    back = (2.5 + overshoot(g, 2.0, 0.22, 0.7)) if g >= 0 else -1.5 * ease(clamp(f / 6))   # in, then away from it
    jx, jy = _jit(1.3)
    X, F_, S_ = to_screen(CAM_C, *RUSH_W)
    old = rv.rush

    def shaken(k_, x, feet, s=1.0, *a, **kw):
        k_.c.save(); _about(k_, x, feet, rot=math.radians(-back), dx=jx, dy=jy)
        try:
            return old(k_, x, feet, s, *a, **kw)
        finally:
            k_.c.restore()
    rv.rush = shaken
    try:
        _b3_v10(k, u)
    finally:
        rv.rush = old


# ---------------------------------------------------------------- 4: panic eyes, then typing with the whole body
def rush_face_v4(k, face, zoom=1.0):
    S_ = 2.6 * zoom
    z = S_ / RUSH_W[2]
    cam = (RUSH_W[0], RUSH_W[1] - (1330 - 480) / z * zoom, z)
    stage2(k, cam, behind=[_rush_behind(face, _dart())])


def _rush_shake(fn, amp=1.2):
    """fn(k) drawn with RUSH trembling about his feet."""
    def d(k):
        jx, jy = _jit(amp)
        k.c.save(); k.c.translate(jx, jy)
        try:
            fn(k)
        finally:
            k.c.restore()
    return d


def b4_type_v4(k, u):
    f = u * FPB
    if u < 0.30:
        rush_face_v4(k, "frantic", zoom=1.0 + 0.05 * ease(clamp(u / 0.30)))
        return
    peck = -2.2 * abs(math.sin((u * 14) * math.pi)) if u < 0.62 else 0.0
    stage2(k, CAM_E, behind=[_rush_shake(_rush_behind("frantic", (-0.9, 0.7), (KEYS_RUSH[0], KEYS_RUSH[1] + peck), rest=True), 0.5)])


# ---------------------------------------------------------------- screens: a push-in and a live interface
def _lap_insert_v4(k, screen_fn, after=None, zoom=1.0):
    c = k.c
    c.set_source_rgb(*_bs.WALL); c.paint()
    c.save(); _about(k, 245, 470, sx=zoom, sy=zoom)
    kit.cut(k, [(-600, 700), (1200, 700), (1200, 2400), (-600, 2400)], _bs.TOP, shadow=False, lw=2.4)   # (room for a pull-back)
    sx, sy, sw, sh = ls.laptop_body(k, 40, 330, 410)
    screen_fn(sx, sy, sw, sh)
    if after:
        after(k, sx, sy, sw, sh)
    c.restore()


def b5_ask_v4(k, u):
    f = u * FPB
    pop_f = f - 0.40 * FPB                                             # the dialog arrives on the chime

    def screen(sx, sy, sw, sh):
        c = k.c
        s = sw / 466
        ls.ui_chat(k, sx, sy, sw, sh, "Bald.")
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(56 * s)
        cx_ = sx + 18 * s + 20 * s + c.text_extents("Bald.").x_advance + 8 * s
        if int(f / 8) % 2 == 0:                                        # the cursor waits after his word
            c.set_source_rgb(*INK); c.rectangle(cx_, sy + sh - 92 * s + 14 * s, 4 * s, 48 * s); c.fill()
        if pop_f >= 0:
            p = 0.6 + 0.4 * min(1.0, pop_f / 2.0) + 0.12 * overshoot(max(0.0, pop_f - 2), 1.0, 0.4, 1.0) if pop_f < 14 else 1.0
            dx, dy, dw, dh = sx + 36 * s, sy + 24 * s, sw - 72 * s, 168 * s
            c.save(); _about(k, dx + dw / 2, dy + dh / 2, sx=p, sy=p)
            c.rectangle(dx - 4, dy - 4, dw + 8, dh + 8); c.clip()
            ls.ui_dialog(k, sx, sy, sw, sh, pressed=False)
            c.restore()
    _lap_insert_v4(k, screen, zoom=1.0 + 0.05 * u)


def _ui_post_live(k, sx, sy, sw, sh, f):
    """ls.ui_post alive: the card slides up into the screen, the reactions pop one by one, the count runs to 2,431."""
    c = k.c
    s = sw / 466
    c.set_source_rgb(*ls.SCREEN); c.rectangle(sx, sy, sw, sh); c.fill()
    c.save(); c.rectangle(sx, sy, sw, sh); c.clip()
    rise = (1 - min(1.0, f / 6.0)) ** 2 * sh - 10 * s * overshoot(max(0.0, f - 6), 1.0, 0.35, 0.9)
    c.translate(0, rise)
    c.set_source_rgb(1, 1, 1); c.rectangle(sx, sy, sw, sh); c.fill()
    ls.brand.mark(c, sx + 14 * s, sy + 10 * s, 32 * s, zzz=False)
    ls.t(c, "UptimeZ Inc.", sx + 56 * s, sy + 34 * s, 24 * s, bold=True)
    ls.don_photo(k, sx + 14 * s, sy + 50 * s, sw - 28 * s, sh - 140 * s)
    ls._ctext(c, "BALD", sx + sw / 2, sy + sh - 52 * s, 42 * s)
    for i, col in enumerate([(0.24, 0.45, 0.85), (0.88, 0.25, 0.30), (0.97, 0.72, 0.15)]):
        d = f - (12 + i * 5)
        if d < 0:
            continue
        r = 11 * s * (min(1.0, d / 2.0) + 0.35 * overshoot(max(0.0, d - 2), 1.0, 0.4, 1.1))
        c.set_source_rgb(*col); c.arc(sx + (28 + i * 20) * s, sy + sh - 18 * s, max(0.5, r), 0, 2 * math.pi); c.fill()
    if f >= 14:
        q = clamp((f - 14) / 30.0)
        n = int(round(2 + (2431 - 2) * (1 - (1 - q) ** 3)))            # fast, then slowing onto 2,431
        ls.t(c, "Don and {:,} others".format(n), sx + 92 * s, sy + sh - 10 * s, 22 * s, col=ls.GREY, bold=True)
    c.restore()


def b6_post_v4(k, u):
    f = u * FPB
    _lap_insert_v4(k, lambda *r: _ui_post_live(k, *r, f), zoom=1.0 + 0.06 * ease(u))
    if 2 <= f < 14:
        sfx(k, "POP", 380, 210, 46 * (1 + 0.3 * math.exp(-(f - 2) / 2.0)), rot=0.1, fill=(1, 1, 1))


# ---------------------------------------------------------------- 6: the NO with a hit
def b5_no_v4(k, u):
    f = u * FPB
    if u < 0.45:
        rush_face_v4(k, "frantic", zoom=1.0 + 0.04 * ease(clamp(u / 0.45)))
        return
    hit = 0.70 * FPB                                                   # 39.2: the contact (the THUD's frame)
    fe = f if f < hit else (hit if f < hit + 2 else f - 2)             # 2 frames of hit-stop
    ue = fe / FPB
    up = ease(clamp((ue - 0.45) / 0.15)); down = clamp((ue - 0.63) / 0.07) ** 2      # up eased, down accelerating
    shw = (RUSH_W[0] - 40 * RUSH_W[2], RUSH_W[1] + (-300 * kit.PEOPLE["RUSH"]["h"] + 78 + 14) * RUSH_W[2])   # his shoulder

    def polar(p0, p1, q):                                              # round the shoulder, never through it
        r0, a0 = math.hypot(p0[0] - shw[0], p0[1] - shw[1]), math.atan2(p0[1] - shw[1], p0[0] - shw[0])
        r1, a1 = math.hypot(p1[0] - shw[0], p1[1] - shw[1]), math.atan2(p1[1] - shw[1], p1[0] - shw[0])
        if a0 < 0:
            a0 += 2 * math.pi
        if a1 < 0:
            a1 += 2 * math.pi
        rr, aa = lerp(r0, r1, q), lerp(a0, a1, q)
        return shw[0] + rr * math.cos(aa), shw[1] + rr * math.sin(aa)
    keys, top, key = KEYS_RUSH, (746, 262), (748, 326)                 # v4d: UP over the laptop (above his shoulder:
    tx, ty = polar(keys, top, up)                                      # the laptop is 20 units from it, no room for a
    if down > 0:                                                       # legal arm at its height), then down behind the
        tx, ty = polar(top, key, down)                                 # lid, onto the keys
    g = f - hit
    if g >= 5:                                                         # v4d (cold test, 2/2: "never saw NO pressed"):
        p = min(1.0, (g - 5) / 2.0)                                    # the screen, NO going red under his finger's hit

        def screen(sx, sy, sw, sh):
            ls.ui_dialog(k, sx, sy, sw, sh, pressed=p > 0.5)
        _lap_insert_v4(k, screen, zoom=1.05 + 0.03 * clamp((g - 5) / 12.0))
        return
    shake = 4.0 * max(0.0, 1 - g / 4.0) * math.cos(g * math.pi) if 0 <= g < 4 else 0.0
    k.c.save(); k.c.translate(0, shake)
    stage2(k, CAM_E, behind=[_rush_shake(_rush_behind("frantic", (-0.9, 0.6), (tx, ty), rest=True), 0.6 if g < 0 else 0.0)])
    if 0 <= g < 12:
        sfx(k, "THUD!", 300, 200, 56 * (1 + 0.35 * math.exp(-g / 2.0)), rot=0.1)
    k.c.restore()


# ---------------------------------------------------------------- 8: his hand travels to his heart
_b7_v10 = b7_don_v10


def b7_don_v4(k, u):
    f = u * FPB
    lean = ease(clamp(u / 0.4))
    sc_ = lerp(1.9, 2.3, lean)
    z = sc_ / DON_DOOR[2]                                            # v4d: at his own door, where bar 1 left him
    ft = lerp(960, 1060, lean)                                         # (cold test: 'suddenly in another room'); 100 px
                                                                       # higher: his door plate above the bubble
    cam = (DON_DOOR[0], DON_DOOR[1] - (ft - 480) / z, z)
    bt = -300 * kit.PEOPLE["DON"]["h"] + 78
    go = ease(clamp((f - 3) / 6.0))                                    # frames 3-9: the hand up to the chest
    rest = (270 - 46 * sc_, ft + (bt + 104) * sc_)                     # hanging by his side
    chest = (270 + 14 * sc_, ft + (bt + 44) * sc_ - 4 * sc_ * overshoot(f - 9, 1.0, 0.35, 0.9) * (1 if f >= 9 else 0))
    tgt = (lerp(rest[0], chest[0], go), lerp(rest[1], chest[1], go))
    moved = f >= 3
    if moved:
        kit.ARM_POSES["pt_chest"] = kit_ik(kit.PEOPLE["DON"], sc_, -1, tgt[0], tgt[1], 270, ft, low=True)[0] + (8, 0)
    happy = f >= 6
    br = breath("DON")
    out = {}

    def don(k):
        R.contact(k, 270, ft + 2, 34 * sc_ / 0.6)
        k.c.save(); _about(k, 270, ft, sy=br)
        try:
            with canon_hands.people(left="palm" if go > 0.5 else "quiet"):   # canon row "Palm on his own chest" (9 Dec)
                out["p"] = dv.don(k, 270, ft, sc_, "pt_chest" if moved else "stand",
                                  "pleased" if happy else "shock", look=(0, 0.4), chin=1 if happy else 0)
        finally:
            k.c.restore()
    stage(k, cam, front=[don], pam=False)
    hx, hy = out["p"]["head"]
    hy = ft + (hy - ft) * br
    if happy:
        d = clamp((u - 0.35) / 0.6)
        tx_, ty_ = hx + 50, hy - 6 + d * 46
        if d > 0.05:
            k.c.set_source_rgba(0.45, 0.8, 1.0, 0.55); k.c.set_line_width(4); k.c.set_line_cap(1)
            k.c.move_to(hx + 49, hy - 8); k.c.line_to(tx_, ty_ - 10); k.c.stroke()
        kit.cut(k, [(tx_, ty_ - 15), (tx_ + 7, ty_ - 1), (tx_ + 6, ty_ + 6), (tx_, ty_ + 9), (tx_ - 6, ty_ + 6),
                    (tx_ - 7, ty_ - 1)], (0.45, 0.8, 1.0), shadow=False, lw=1.6)
        gl = (u * BAR - 1.02) / 0.40
        if 0 < gl < 1:
            a_ = math.sin(gl * math.pi); r_ = 26 * a_
            k.c.save(); k.c.translate(tx_ + 2, ty_ - 4); k.c.rotate(0.4 * gl)
            k.c.move_to(0, -r_)
            for i_ in range(1, 8):
                rr = r_ if i_ % 2 == 0 else r_ * 0.22
                k.c.line_to(rr * math.sin(i_ * math.pi / 4), -rr * math.cos(i_ * math.pi / 4))
            k.c.close_path(); k.c.set_source_rgb(*GOLD); k.c.fill_preserve()
            k.c.set_source_rgb(*INK); k.c.set_line_width(1.8); k.c.stroke(); k.c.restore()
    line = "...Finally." if u < 0.39 else "A post about me."
    if f >= 2:
        kit.bubble(k, line, hx, hy - 50 * sc_ + 10, y=150, size=44)


# ---------------------------------------------------------------- 9: the screen blinks, says "Ugh.", rolls its eyes
def b8_roll_v4(k, u):
    tt = u * BAR
    f = u * FPB
    r = 0.0 if tt < 0.5 else ease(clamp((tt - 0.5) / 0.6))
    cover = ease(clamp((tt - 1.35) / 0.50))

    def face(*rect_):
        sx, sy, sw, sh = rect_
        c = k.c
        s = sw / 230
        cx_, cy_ = sx + sw / 2, sy + sh * 0.42
        c.set_source_rgb(*ls.SCREEN); c.rectangle(sx, sy, sw, sh); c.fill()
        ls.face3(k, cx_, cy_, s, roll=r if tt >= 0.5 else None)
        b = (0.5, 1.0, 1.0, 0.6, 0.3)[int(f) - 4] if 4 <= f < 9 else 0.0       # a blink before the roll
        if b:
            for dx in (-40, 40):
                c.set_source_rgb(*ls.SCREEN); c.rectangle(cx_ + dx * s - 16 * s, cy_ - 16 * s, 32 * s, 32 * s * b); c.fill()
                c.set_source_rgb(*INK); c.set_line_width(2.4 * s)
                c.move_to(cx_ + dx * s - 12 * s, cy_ - 16 * s + 32 * s * b); c.line_to(cx_ + dx * s + 12 * s, cy_ - 16 * s + 32 * s * b); c.stroke()
        o = 0.0                                                         # "Ugh." (8B + 0.55 s, about 0.35 s): the flat
        if 0.55 - LIP_LEAD <= tt < 0.92:                                # mouth opens and shuts once
            o = math.sin(math.pi * (tt - 0.55 + LIP_LEAD) / 0.44)
        if o > 0.1:
            c.set_source_rgb(*ls.SCREEN); c.rectangle(cx_ - 32 * s, cy_ + 26 * s, 64 * s, 18 * s); c.fill()
            c.save(); c.translate(cx_, cy_ + 36 * s); c.scale(20 * s, 3 * s + 9 * s * o); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*INK); c.fill()

    def after(k, sx, sy, sw, sh):
        if cover > 0:
            new_order(k, sx, sy, sw, sh, cover)
    _lap_insert_v4(k, face, after, zoom=1.0 + 0.04 * clamp(tt / 1.3))


BARS = [b1_don_v4, b2_pam_v9, b3_rush_v4, b4_type_v4, b5_ask_v4, b5_no_v4, b6_post_v4, b7_don_v4, b8_roll_v4]
_frame1 = frame


def frame(k, t):
    """Characters on twos, the listed ranges on ones (the picture's time; the lips and blinks read it)."""
    f = int(round((t % L) * 30))
    i, fb = f // FPB, f % FPB
    if not any(a <= fb <= b for a, b in ONES.get(i, ())):
        f -= fb % 2
    _frame1(k, f / 30 + 1e-6)


# ================================================================ v4e: the loop as a match cut on the action (Tomas 9 Dec: "darom A")
# The last shot no longer lays the printout on the screen: Don's hand comes up in front of the laptop holding the
# new order and LIFTS it; the last frame's palm is frame 0's palm (the same point, size 44, direction, the sheet at
# the same offset and turn) and it arrives moving the way frame 0's anticipation goes on. docs/rules-loops.md,
# kind 2 (match cut). One sheet, one motion across the seam.
SEAM_PALM = (168.9, 505.0)                                           # frame 0's hand point (measured on bar 1)
SEAM_HW = 43.9                                                        # its width on screen (24.4 x 1.8)
SEAM_ROT = -0.35                                                      # the sheet's turn at frame 0


def _bez(p0, p1, p2, p3, q):
    a = (1 - q) ** 3; b = 3 * (1 - q) ** 2 * q; c_ = 3 * (1 - q) * q * q; d = q ** 3
    return (a * p0[0] + b * p1[0] + c_ * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c_ * p2[1] + d * p3[1])


def _arm_up(k, palm, hw):
    """pt_hands.don_arm_in with the vest carried to the frame's corner (at this size its block ended in mid-frame)."""
    import rush_back as rb
    import hands_ps as hp
    c = k.c
    s = hw / (17 * 1.15)
    g = hw / 84.0
    sh = (palm[0] + 235.0 * g, palm[1] + 310.0 * g)                   # the forearm as frame 0's (-0.3, -0.95)
    el, hd = canon_hands.arm_ik(sh, palm, 48 * s, 48 * s, elbow="low")
    kit.cut(k, [(sh[0] - 70 * s / 4, sh[1] + 10 * g), (sh[0] + 10 * g, sh[1] - 55 * g), (620, sh[1] - 110 * g),
                (620, 1020), (sh[0] - 90 * g, 1020)], dv.VEST, shadow=False, lw=2.4)
    L_ = math.hypot(hd[0] - el[0], hd[1] - el[1]) or 1.0
    d = ((hd[0] - el[0]) / L_, (hd[1] - el[1]) / L_)
    wr = (hd[0] - d[0] * 0.55 * hw, hd[1] - d[1] * 0.55 * hw)
    for e, col in ((2.4, INK), (0.0, dv.SHIRT)):
        rb._limb(c, sh, el, 19 * s, 16 * s, col, e)
        rb._limb(c, el, wr, 16 * s, 14 * s, col, e)
    hp.draw(k, "palm", hd[0], hd[1], hw / 1.8 * 1.8, kit.PEOPLE["DON"]["skin"], d, -1)
    return d


def b8_roll_v4e(k, u):
    tt = u * BAR
    f = u * FPB
    r = 0.0 if tt < 0.5 else ease(clamp((tt - 0.5) / 0.6))

    def face(*rect_):
        sx, sy, sw, sh = rect_
        c = k.c
        s = sw / 230
        cx_, cy_ = sx + sw / 2, sy + sh * 0.42
        c.set_source_rgb(*ls.SCREEN); c.rectangle(sx, sy, sw, sh); c.fill()
        ls.face3(k, cx_, cy_, s, roll=r if tt >= 0.5 else None)
        b = (0.5, 1.0, 1.0, 0.6, 0.3)[int(f) - 4] if 4 <= f < 9 else 0.0
        if b:
            for dx in (-40, 40):
                c.set_source_rgb(*ls.SCREEN); c.rectangle(cx_ + dx * s - 16 * s, cy_ - 16 * s, 32 * s, 32 * s * b); c.fill()
                c.set_source_rgb(*INK); c.set_line_width(2.4 * s)
                c.move_to(cx_ + dx * s - 12 * s, cy_ - 16 * s + 32 * s * b); c.line_to(cx_ + dx * s + 12 * s, cy_ - 16 * s + 32 * s * b); c.stroke()
        o = 0.0
        if 0.55 - LIP_LEAD <= tt < 0.92:
            o = math.sin(math.pi * (tt - 0.55 + LIP_LEAD) / 0.44)
        if o > 0.1:
            c.set_source_rgb(*ls.SCREEN); c.rectangle(cx_ - 32 * s, cy_ + 26 * s, 64 * s, 18 * s); c.fill()
            c.save(); c.translate(cx_, cy_ + 36 * s); c.scale(20 * s, 3 * s + 9 * s * o); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*INK); c.fill()
    t0 = 1.20
    qz = ease(clamp((tt - t0) / (BAR - t0)))                           # the camera pulls back as his hand comes up: by the
    _lap_insert_v4(k, face, zoom=lerp(1.0 + 0.04 * clamp(tt / 1.3), 0.52, qz))   # seam the laptop is the hand's own scale
    if tt >= t0:                                                      # the new order comes up in front of the laptop
        q = clamp((tt - t0) / (BAR - t0))                             # and is lifted: its last frame is frame 0's hand
        palm = _bez((380, 900), (120, 780), (142, 566), SEAM_PALM, q)
        rot = lerp(-0.05, SEAM_ROT, q)
        with canon_hands.people():
            pass
        printout(k, palm[0] - 6, palm[1] + 6, rot, 1.0, flat=0.42)
        _arm_up(k, palm, SEAM_HW)


BARS[8] = b8_roll_v4e
