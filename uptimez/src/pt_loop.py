"""Prompt Telephone, the loop (Tomas 9 Dec grill): 15 s = 8 bars of 4/4 at 128 BPM (1.875 s a bar), one beat of
the chain per bar, the canon cast (Don v4, Pam mf, RUSH v3, LAPTOP v3).

Loop kind (rules-loops §0): bring a new one. The last bar ends with DON's hand sliding a NEW printout over the
laptop; frame 0 is that printout slammed on the desk under his order. Nothing is undone.

  bar 1  0.000  DON slams the new printout: BOLD! AUTHENTIC! VIRAL!          (frame 0 = the slam, physical, 0:00)
  bar 2  1.875  PAM strikes AUTHENTIC with a red marker and flicks it off
  bar 3  3.750  RUSH sprays VIRAL with sanitiser: "Ew. Bold."
  bar 4  5.625  the laptop: RUSH (frantic, his face in shot) types "Bald."
  bar 5  7.500  "Did you mean: Bold?" -> RUSH, sure of himself, stabs NO (red, pushed in)
  bar 6  9.375  the post: DON, BALD, the reactions climbing
  bar 7  11.25  DON, hand on his heart, a tear: "...Finally." / "A post about me."
  bar 8  13.125 the laptop: the 0.5 s freeze, the slow eye-roll, DON's new printout covers the screen -> frame 0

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
from pt_hands import _HELD, last_hand, to_base, held, kit_ik, wrap_side, bottle, new_order
import hands_lr  # noqa: E402  (canon_hands.setup() runs there)


BAR = 60 / 128 * 4                       # 1.875 s
L = 8 * BAR                              # 15.0 s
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


def printout(k, x, y, rot, s=1.0, seed=710):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(k, -70, -46, 140, 92, PAPER, seed, lw=2)
    c.set_source_rgb(0.70, 0.72, 0.76); c.set_line_width(2.4)
    for i in range(5):
        c.move_to(-54, -28 + i * 14); c.line_to(54 - (i % 2) * 16, -28 + i * 14); c.stroke()
    c.restore()


# ---------------------------------------------------------------- bar 1: DON's new order (frame 0)
def b1_don(k, u):
    pt4.accent_wall(k, "DON")
    slam = ease(clamp(u / 0.12))                                   # the hand is already coming down at frame 0
    target = (lerp(400, 385, slam), lerp(735, 790, slam))
    ang, (hx, hy) = kit_ik(kit.PEOPLE["DON"], 1.9, 1, target[0], target[1], 250, 1150)
    kit.ARM_POSES["pt_slam"] = (-8, 0) + ang                        # fixed bones, elbow out (of_scenes.ik2)
    desk(k)
    printout(k, hx - 4, hy + 10, 0.10, 1.2)                         # the printout goes where his palm lands
    with canon_hands.people(right="palm"):
        dv.don(k, 250, 1150, 1.9, "pt_slam", "panic", look=(0.3, 0.2))
    pt4.tile_bubble(k, WORDS, 270, 100, (230, 520), 400)
    if u < 0.30:
        sfx(k, "SLAM!", 440, 680, 60, rot=0.1, fill=(1, 1, 1))


MK = (300, 600)                                                    # her fist, on screen
MK_R = 359                                                         # a giant marker: her edit power, tip on the tile


def marker_held(k, rec, tip, seed=430):
    """The giant red marker in her fist (wrap_palm): back of the hand, marker, fingers over it."""
    c = k.c
    hx, hy, w, d = to_base(k, rec)
    a = math.atan2(tip[1] - hy, tip[0] - hx)
    ln = math.hypot(tip[0] - hx, tip[1] - hy)
    skin = kit.PEOPLE["PAM"]["skin"] if "PAM" in kit.PEOPLE else pm.SKIN
    side = -wrap_side((hx, hy), (-d[0], -d[1]), a)                    # the forearm's side of the marker (left/right)
    canon_hands.wrap_palm(c, hx, hy, w * 0.8, a, pm.SKIN, side, "back")
    c.save(); c.translate(hx, hy); c.rotate(a)
    rect(k, -40, -13, ln + 36, 26, (0.85, 0.10, 0.10), seed, lw=2.2)                    # body, past the fist behind
    rect(k, ln - 40, -9, 34, 18, (0.95, 0.95, 0.95), seed + 1, shadow=False, lw=1.8)     # collar
    kit.cut(k, [(ln - 8, -7), (ln + 8, 0), (ln - 8, 7)], (0.70, 0.05, 0.05), shadow=False, lw=1.6)  # felt tip
    c.restore()
    canon_hands.wrap_palm(c, hx, hy, w * 0.8, a, pm.SKIN, side, "front")


def b2_pam(k, u):
    pt4.accent_wall(k, "PAM")
    tx, ty = (MK[0] - 150) / 1.85, (MK[1] - 1060) / 1.85            # her right fist at MK, in her body units
    with canon_hands.people(right=_HELD):
        pm.pam(k, 150, 1060, 1.85, (-8, 0) + pm.ik(1, tx, ty), "stare", look=(0.9, -0.9))
        rec = last_hand(1)
    strike = ease(clamp((u - 0.10) / 0.40))
    f = clamp((u - 0.62) / 0.33)
    hx, hy, _, _ = to_base(k, rec)
    R = hy - 241                                                      # the tip passes through the tile's middle
    x = lerp(150, 420, strike)
    tip = (x, hy - math.sqrt(max(R ** 2 - (x - hx) ** 2, 0)))

    def extra(k, slots):
        sx, sy = slots["AUTHENTIC!"]
        if f <= 0:
            pt4.big_tile(k, "AUTHENTIC!", sx, sy, 412, strike=strike)
        else:
            x_, y_ = pt4.fall(f, sx, sy, 110, 900, side=-1)
            pt4.big_tile(k, "AUTHENTIC!", x_, y_, 412, rot=-f * 1.1, strike=1.0)

    pt4.tile_bubble(k, WORDS, 270, 100, (200, 470), 410, hide=("AUTHENTIC!",), extra=extra)
    marker_held(k, rec, tip if f <= 0 else (hx + 150, hy - R * 0.95))
    if f >= 1:
        sfx(k, "CLUNK", 300, 860, 44, rot=-0.1, fill=(1, 1, 1))


# ---------------------------------------------------------------- bar 3: RUSH sprays VIRAL
def b3_rush(k, u):
    pt4.accent_wall(k, "RUSH")
    mist = clamp((u - 0.10) / 0.30) if u < 0.62 else 0.0
    f = clamp((u - 0.62) / 0.33)
    ang, _ = kit_ik(kit.PEOPLE["RUSH"], 1.85, 1, 450, 600, 235, 1150)   # bottle out toward the tile, elbow bent
    kit.ARM_POSES["pt_spray"] = (-8, 0) + ang
    with canon_hands.people(right=_HELD):
        rv.rush(k, 235, 1150, 1.85, "pt_spray", "ew", look=(0.7, -0.8), seed=639)
        rec = last_hand(1)
    hx, hy, w, d = to_base(k, rec)
    skin = kit.PEOPLE["RUSH"]["skin"]
    side = -wrap_side((hx, hy), (-d[0], -d[1]), math.pi / 2)
    canon_hands.wrap_palm(k.c, hx, hy, w * 0.8, math.pi / 2, skin, side, "back")
    bottle(k, hx, hy, w)
    canon_hands.wrap_palm(k.c, hx, hy, w * 0.8, math.pi / 2, skin, side, "front")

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
    if u < 0.40:                                                      # 4a his frantic face (v04.1: show RUSH)
        rush_face(k, "frantic", (0.5, 1.0))
        return
    sx, sy, sw, sh = lap(k)                                           # 4b the screen: "Bald." types itself in
    typed = "Bald."[:int(clamp((u - 0.42) / 0.40) * 5 + 0.999)]
    ls.ui_chat(k, sx, sy, sw, sh, typed)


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
        kit.ARM_POSES["pt_chest"] = (-8, 0) + kit_ik(kit.PEOPLE["DON"], sc_, 1, 270 + 10 * sc_, ft + (bt + 74) * sc_, 270, ft)[0]
    with canon_hands.people(right="palm" if moved else "quiet"):
        p = dv.don(k, 270, lerp(1150, 1250, lean), lerp(1.9, 2.2, lean), "pt_chest" if moved else "stand",
                   "pleased" if moved else "shock", look=(0, 0.4), chin=1 if moved else 0)
    if moved:
        hx, hy = p["head"]
        d = clamp((u - 0.35) / 0.6)
        ellipse(k, hx + 36, hy + 20 + d * 60, 7, 10, (0.45, 0.8, 1.0), 560, shadow=False, lw=1.5)
    line = "...Finally." if u < 0.45 else "A post about me."
    kit.bubble(k, line, 270, 330, size=44)


BARS = [b1_don, b2_pam, b3_rush, b4_type, b5_no, b6_post, b7_don, b8_roll]


SPLIT = {3: 0.40, 4: 0.45}                                           # bars with two shots (face, then screen)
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
