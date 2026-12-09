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


BAR = 60 / 128 * 4                       # 1.875 s
L = 9 * BAR                              # 16.875 s (grill 9 Dec: +1 bar for the voices)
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
def b1_don(k, u):
    pt4.accent_wall(k, "DON")
    slam = ease(clamp(u / 0.12))                                   # the hand is already coming down at frame 0
    target = (lerp(440, 425, slam), lerp(712, 800, slam))           # the palm lands on the sheet on the desk
    ang, (hx, hy) = kit_ik(kit.PEOPLE["DON"], 1.9, 1, target[0], target[1], 250, 1150, low=True)   # elbow down by his side (262)
    kit.ARM_POSES["pt_slam"] = (-8, 0) + ang                        # fixed bones, elbow out (of_scenes.ik2)
    desk(k)
    printout(k, 425, 808, 0.10, 1.25, flat=0.42)                     # flat on the desk top (y 760), under his palm
    with canon_hands.people(right="palm"):
        dv.don(k, 250, 1150, 1.9, "pt_slam", "panic", look=(0.3, 0.2))
    pt4.tile_bubble(k, WORDS, 270, 100, (230, 520), 400)
    if u < 0.30:
        sfx(k, "SLAM!", 400, 890, 60, rot=0.1, fill=(1, 1, 1))     # on the desk's front, clear of his arm


PAM_X, PAM_FEET, PAM_S = 150, 1060, 1.85
STICK_L = 500.0                      # the giant marker, fist to nib (screen px), held by the stick's principle; Tomas 9 Dec: "rašo kaip su
TILE_Y = 241                         # demonstravimo lazdele, didele lazdele"
A1_RANGE = (5.0, 60.0)               # upper arm from straight down: the elbow BELOW the shoulder, by her side (lesson 262)
A2_RANGE = (35.0, 106.0)             # the bend: elbow inner angle 74-145 deg (lesson 268's corridor)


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
            if best is None or e < best[0]:
                best = (e, a1, a2)
    return best[1], best[2]


_PATH = {}


def _build_path():
    """The tip's path solved once, left to right, each step searched only near the step before (one target path per
    hand, no pops: rules, Poses before motion). Fixed bones, the elbow low, the bend in the corridor."""
    a1, a2 = _solve(110)
    _PATH[110] = (a1, a2)
    for x in range(111, 431):
        best = None
        for i in range(-12, 13):
            b1 = min(A1_RANGE[1], max(A1_RANGE[0], a1 + i * 0.25))
            for j in range(-12, 13):
                b2 = min(A2_RANGE[1], max(A2_RANGE[0], a2 + j * 0.25))
                tx, ty = _tip(b1, b2)
                e = math.hypot(tx - x, ty - TILE_Y) + 0.02 * (abs(b1 - a1) + abs(b2 - a2))
                if best is None or e < best[0]:
                    best = (e, b1, b2)
        a1, a2 = best[1], best[2]
        _PATH[x] = (a1, a2)


def _arm_for(x):
    if not _PATH:
        _build_path()
    return _PATH[min(430, max(110, round(x)))]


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

    pt4.tile_bubble(k, WORDS, 270, 100, (200, 470), 410, hide=("AUTHENTIC!",), extra=extra)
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


def b4_type(k, u):
    if u < 0.30:                                                      # 4a his frantic face (v04.1: show RUSH)
        rush_face(k, "frantic", (0.5, 1.0))
        return
    sx, sy, sw, sh = lap(k)                                           # 4b the screen: "Bald." types itself in
    typed = "Bald."[:int(clamp((u - 0.32) / 0.28) * 5 + 0.999)]
    ls.ui_chat(k, sx, sy, sw, sh, typed)


def b5_ask(k, u):
    """The extra bar (grill 9 Dec, '+1 taktas'): "Bald." stays on screen ~1.5 s, then the laptop asks."""
    sx, sy, sw, sh = lap(k)
    if u < 0.40:
        ls.ui_chat(k, sx, sy, sw, sh, "Bald.")
    else:
        ls.ui_dialog(k, sx, sy, sw, sh, pressed=False)


def b5_no(k, u):
    """Two shots on the half bar (v04.1: 'show RUSH's face as he presses'): his face, sure of himself, then the
    screen big with his finger: row tap_insert v10, a cuffed stub out of the bottom edge."""
    if u < 0.45:
        rush_face(k, "sure", (0.6, 0.9))
        return
    x, y, w = 0, 300, 540
    sx, sy, sw, sh = lap(k, x, y, w)
    pressed = u > 0.70
    ls.ui_dialog(k, sx, sy, sw, sh, pressed=pressed)
    s_ = sw / 466
    nx, ny = sx + 36 * s_ + (sw - 72 * s_) - 98 * s_, sy + 24 * s_ + 133 * s_ + (3 * s_ if pressed else 0)
    reach = ease(clamp((u - 0.45) / 0.25))
    px, py = nx + 58 * s_, lerp(1060, ny + 14 * s_, reach)          # the pad on NO's right edge: the word stays clear
    canon_hands.tap_insert(k, px, py, "bottom", 60, kit.PEOPLE["RUSH"]["skin"], cuff=rv.SHIRT)
    if 0.70 < u < 0.90:
        sfx(k, "THUD!", 440, 230, 56, rot=0.1)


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
        sc_, ft = lerp(1.9, 2.2, lean), lerp(1150, 1250, lean)       # folded to the collar (read as "hand at his chin")
        bt = -300 * kit.PEOPLE["DON"]["h"] + 78
        kit.ARM_POSES["pt_chest"] = (-8, 0) + kit_ik(kit.PEOPLE["DON"], sc_, 1, 270 + 14 * sc_, ft + (bt + 44) * sc_, 270, ft, low=True)[0]   # mid-chest, elbow low: cold test 2/2 "me? flattered" (bt+74 read as the belly 2/2, bt+34 as the chin)
    with canon_hands.people(right="palm" if moved else "quiet"):
        p = dv.don(k, 270, lerp(1150, 1250, lean), lerp(1.9, 2.2, lean), "pt_chest" if moved else "stand",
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
    kit.bubble(k, line, 270, 330, size=44)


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
