"""v3 (29 Nov, Tomas's "1, 2, 3", after the second review 6.5/10; v2 is don_on5_v2.py, its sheet kept):
- the bow (4.3) is a HIP ROTATION: the legs planted, everything above the waist turns about the hip, the head its own
  size (v2 squashed it), the arms hanging plumb, the beard hanging plumb from his chin on a stretched elastic (it lags);
- the cheeks puff the head's own outline (4.2), not two discs inside it;
- the beard TOUCHES what holds it: its elastic hooked over the cap badge; pinched in his glove (pinch row); wound round
  the torch's barrel; over Sofia's shoulder, the elastic across the top of it;
- the trumpet: one hand on the valves (grab), the other palm up under the bell (palm row);
- the torch on his shoulder in a fist (handle_grip row, canon v5b), the elbow down;
- the coat in parts: the sleeves a lighter red than the body panels, a seam at each armhole, a lining inside the open front.
v2 (29 Nov, after the outside review 7.5/10 and Tomas's "proceed"; v1 is don_on5_v1.py, its sheet kept):
- ONE beard: the same silhouette, size, toothed top edge and elastic everywhere (chin, cap, glove, torch, her shoulder);
- the trumpet GOLD (the second accent, mom_on5.GOLD) and held LEVEL, the mouthpiece at his lips, one hand on the valves,
  the other under the bell (silhouette test v1: 2/2); the Santa coat's own wide sleeves with white fur cuffs (the test's
  "arms like sticks");
- the bow (4.3) bends at the waist, the feet planted, the arms hanging, the beard lagging on its elastic;
- the stain bigger, an uneven shape with splashes (no red: in the dream it is grey);
- 4.2 escalates in the body: cheeks puffed, eyes squeezed shut, brows knotted, shoulders up, the pompom shaking;
- the cop's faces: neutral, confused, annoyed, lost; the failed shake (6.1); the beard on Sofia's shoulder (6.5);
  the torch bigger, held with the canon handle_grip in his white glove.
DON, "Office Noir 5: The Red Thread", v1 (29 Nov, Tomas's /grill-me): Santa Don in mid-January, and Don the cop with
the Santa beard still stuck to him. Nothing in his rig changes: don_ps.don draws him; the Santa coat is laid by wrapping
don_v4's costume hook (under his arms), the hat, beard and props are drawn over him. don_ps, don_v4 and on4_cast draw
exactly as before.
What Tomas picked (29 Nov):
- SANTA, tired after the holidays: the Santa coat OPEN, his own vest under it with the KETCHUP STAIN (how Sofia knows
  him), the beard on its elastic slipped down to his chin (canon: nothing over the face, so it sits below the mouth),
  the hat's pompom hanging limp, his one hair sticking out under the brim; a trumpet; his hat on the stones for coins.
- THE COP: Office Noir 4's Don the traffic cop (on4_cast.don_cop2: the cap, the shield, white gloves) with the Santa
  beard stuck on: on the cap (6.1), on his glove (6.1), on the torch (6.2-6.3). The torch is new.
In the dream everything is grey (engine_on.accent_pass with mom_on5.ACCENTS): the Santa coat's red is NOT the accent
red, so it goes grey; only Mom's yarn stays red.
Usage: o = santa(k, x, feet, s, pose, face, look, beard="chin"|"stretch", hat_down=False, trumpet=None|"play"|"hold")
       o = cop(k, x, feet, s, pose, face, look, beard=None|"cap"|"glove"|"torch", torch=False)"""
import math
import sys
import contextlib
import kit
import hands_ps as hp
import don_ps
import don_v4 as dv
import fs_storyboard as sb
import on4_cast as c4
import of_cast as oc
import acts_ob as ac
import mom_on5 as m5
from kit import INK, cut, ellipse

SANTA = (0.66, 0.16, 0.18)                                  # not mom_on5.RED: the accent pass turns it grey
SANTA_DARK = (0.46, 0.10, 0.12)
SLEEVE = (0.80, 0.24, 0.26)                                  # v3: the sleeves lighter than the body panels (parts read in grey)
LINING = (0.86, 0.62, 0.58)                                  # v3: the coat's lining, inside the open front
FUR = (0.95, 0.94, 0.91)
FUR_SHADE = (0.72, 0.71, 0.68)
BRASS = m5.GOLD                                             # v2: gold, the dream's second accent
BRASS_DARK = m5.GOLD_DARK
TORCH = (0.20, 0.20, 0.23)
LENS = (0.96, 0.96, 0.86)
POSES = dict(don_ps.POSES, play=(-34, -112, 46, 108), hold=(-8, 0, 30, 100), bow=(-20, 0, 20, 0),
             torch=(-70, 20, 8, 0), glove=(-8, 0, 118, 14), point=(-8, 0, 92, 0))
HANDS = dict(don_ps.HANDS, play=("grab", "grab"), hold=("relax", "grab"), bow=("relax", "relax"),
             torch=("grab", "relax"), glove=("relax", "palm"), point=("relax", "point"))


@contextlib.contextmanager
def _swap(*items):
    old = [(o, n, getattr(o, n)) for o, n, _ in items]
    for o, n, v in items:
        setattr(o, n, v)
    try:
        yield
    finally:
        for o, n, v in old:
            setattr(o, n, v)


def _fur(k, pts, w):
    """A fluffy white band along pts (rig units): bumps on both edges."""
    c = k.c
    for col, ww in ((INK, w + 4), (FUR, w)):
        c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke()
    c.set_line_cap(0); c.set_line_join(0)
    c.set_source_rgb(*FUR_SHADE); c.set_line_width(1.4)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / 9))
        for i in range(n):
            u = (i + 0.5) / n
            c.new_path(); c.arc(ax + (bx - ax) * u, ay + (by - ay) * u, w * 0.22, 0.2, 2.6); c.stroke()


def _santa_arm(orig):
    """kit.arm for Santa: the coat's own sleeve, half as wide again, in Santa red, a white fur cuff at the wrist."""
    def arm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        hand = kit.HAND[0]; kit.HAND[0] = None
        try:
            h = orig(k, sx, sy, a1, a2, SLEEVE, skin, seed, ln, w * 1.55)
        finally:
            kit.HAND[0] = hand
        d = (math.sin(math.radians(a1 + a2)), math.cos(math.radians(a1 + a2)))
        cx, cy = h[0] - d[0] * ln * 0.22, h[1] - d[1] * ln * 0.22
        c = k.c
        c.save(); c.translate(cx, cy); c.rotate(math.atan2(d[1], d[0]))
        c.new_path(); c.save(); c.scale(8, w * 0.95); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*FUR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
        c.restore()
        if hand:                                                         # the hand, once, over the cuff
            hand(k, h[0], h[1], w * 1.15, skin, seed, d, 1 if a2 >= 0 else -1)
        return h
    return arm


def _stain(k, x, y, seed=0):
    """v2: the stain 30 % bigger, an uneven shape, three splashes: Sofia's proof, readable in grey at 270 px."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(1.3, 1.3)
    c.new_path(); c.move_to(-14, -2); c.curve_to(-12, -12, -2, -14, 4, -8); c.curve_to(12, -12, 18, -4, 14, 3)
    c.curve_to(18, 10, 6, 14, 0, 9); c.curve_to(-6, 15, -18, 10, -14, -2); c.close_path()
    c.set_source_rgb(*dv.KETCHUP); c.fill_preserve(); c.set_source_rgb(*dv.KETCHUP_DARK); c.set_line_width(2.4); c.stroke()
    for (px, py, r) in ((20, -10, 2.6), (-20, 12, 2.0), (12, 18, 1.6)):
        c.new_path(); c.arc(px, py, r, 0, 2 * math.pi); c.set_source_rgb(*dv.KETCHUP_DARK); c.fill()
    c.new_path(); c.move_to(2, 10); c.curve_to(3, 16, 1, 22, 2, 26); c.set_line_width(3); c.stroke()   # a drip
    c.restore()


BELT_ENDS = [True]                                       # Noir 5.10c v10: False leaves the undone belt's ends off


def _santa_costume(orig):
    """don_v4's costume (vest, stain, trousers), then the open Santa coat over its sides, under his arms."""
    def make(stain, badge, name="DON", legs="block"):
        inner = orig(False, False, name, legs)                  # no staff badge on Santa; the stain lower, below the beard

        def hook(k, name_, p, bt, seed):
            inner(k, name_, p, bt, seed)
            if stain:
                _stain(k, 0, bt + 128, seed + 70)
            hem = bt + 236
            for sx in (-1, 1):
                panel = [(sx * 34, bt - 4), (sx * 58, bt + 2), (sx * 76, hem), (sx * 36, hem), (sx * 40, bt + 150)]
                cut(k, panel, SANTA, shadow=False, lw=2.2)
                c = k.c
                cut(k, [(sx * 34, bt + 4), (sx * 46, bt + 8), (sx * 50, hem - 4), (sx * 38, hem - 4), (sx * 42, bt + 150)],
                    LINING, shadow=False, lw=1.6)                                               # v3: the lining, inside the front
                c.set_source_rgb(*INK); c.set_line_width(2.2)                                   # v3: the armhole seam
                c.new_path(); c.move_to(sx * 40, bt - 4); c.curve_to(sx * 60, bt + 10, sx * 64, bt + 40, sx * 58, bt + 62); c.stroke()
                c.set_source_rgb(*SANTA_DARK); c.set_line_width(2.0)
                c.new_path(); c.move_to(sx * 56, bt + 40); c.curve_to(sx * 60, bt + 110, sx * 66, bt + 170, sx * 68, hem - 8); c.stroke()
                _fur(k, [(sx * 36, bt - 2), (sx * 40, bt + 150), (sx * 38, hem)], 12)        # the open front's trim
                _fur(k, [(sx * 37, hem), (sx * 76, hem)], 13)                                   # the hem's trim
                if BELT_ENDS[0]:                                                                # Noir 5.10c v10: opt-out
                    cut(k, [(sx * 46, bt + 150), (sx * 60, bt + 150), (sx * 58, bt + 166), (sx * 44, bt + 166)], INK, shadow=False, lw=1.4)  # the belt, undone, hanging
            _fur(k, [(-34, bt - 4), (-18, bt - 10), (18, bt - 10), (34, bt - 4)], 12)          # the collar
        return hook
    return make


def _hat(k, hx, hy, s, down=False):
    """The Santa hat, the brim at the top of his head (down: pulled to his eyebrows, the eyes still clear), the tip and
    its pompom hanging limp to one side; his one hair pokes out under the brim."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    by = -26 if down else -40
    c.set_source_rgb(*INK); c.set_line_width(3.2); c.set_line_cap(1)                  # the one hair, out under the brim
    c.new_path(); c.move_to(26, by + 2); c.curve_to(40, by - 8, 46, by + 6, 38, by + 12); c.stroke(); c.set_line_cap(0)
    cut(k, [(-52, by), (-40, by - 42), (-6, by - 70), (36, by - 62), (66, by - 24), (78, by + 26), (66, by + 30), (52, by - 4)],
        SANTA, shadow=False, lw=2.4)                                                   # the cone, flopped over to his left
    c.set_source_rgb(*SANTA_DARK); c.set_line_width(2.0)
    c.new_path(); c.move_to(-20, by - 6); c.curve_to(0, by - 50, 30, by - 52, 56, by - 10); c.stroke()
    _fur(k, [(-56, by + 2), (-20, by - 6), (20, by - 6), (56, by + 2)], 16)            # the brim
    ellipse(k, 72, by + 38, 14, 13, FUR, 901, shadow=False, lw=2)                       # the pompom, hanging
    c.restore()


def _beard(k, hx, hy, s, stretch=0.0):
    """The beard on its elastic, slipped below his mouth (canon: nothing over the face). stretch 0..1: pulled down on
    the elastic (the bow, 4.3) before it snaps back."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s * 0.86, s * 0.86)               # v1 sheet: a size smaller, the vest shows
    top = 58 + 70 * stretch
    c.set_source_rgb(*INK); c.set_line_width(1.6)                                      # the elastic, ear to ear
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 52, 4); c.curve_to(sx * 52, 22, sx * 44, top - 6, sx * 34, top + 2); c.stroke()
    _beard_shape(c, top)
    c.restore()


def _beard_shape(c, top):
    """The beard's one silhouette: a toothed top edge, a pointed bottom, three strands."""
    c.new_path(); c.move_to(-36, top)
    for i in range(7):                                                                 # a cloud: bumps round its edge
        a0 = math.pi + i * math.pi / 6
        c.curve_to(-36 + 12 * i, top - 8, -36 + 12 * i + 6, top - 8, -36 + 12 * (i + 1), top)
    c.curve_to(52, top + 30, 40, top + 70, 0, top + 82)
    c.curve_to(-40, top + 70, -52, top + 30, -36, top)
    c.close_path()
    c.set_source_rgb(*FUR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgb(*FUR_SHADE); c.set_line_width(1.6)
    for dx in (-20, 0, 20):
        c.new_path(); c.move_to(dx, top + 14); c.curve_to(dx + 4, top + 34, dx - 4, top + 50, dx, top + 66); c.stroke()


def beard_draped(k, sx_, sy_, s, side=1):
    """v3: the beard over someone's shoulder: (sx_, sy_) the top of the shoulder; the elastic across it, the beard hanging
    down the front of the shoulder, its top edge just under the shoulder line."""
    c = k.c
    bx, by = sx_ + side * 16 * s, sy_ + 14 * s
    c.set_source_rgb(*INK); c.set_line_width(2.0 * s)
    for d in (-1, 1):                                    # the elastic, over the shoulder's top and down behind
        c.new_path(); c.move_to(bx + d * 26 * s, by + 4 * s); c.curve_to(bx + d * 18 * s, sy_ - 10 * s, sx_ - side * 20 * s, sy_ - 8 * s, sx_ - side * 30 * s, sy_ + 6 * s); c.stroke()
    beard_loose(k, bx, by, s, side * 0.12, loops=False)


SOFIA_EAR = (53, 30)                                      # her screen-right earring's stem, in her units from her head's centre


def beard_earring(k, head, s_her, s, side=1):
    """v3b (Tomas 29 Nov): the beard's elastic hooked on Sofia's earring; the beard hangs beside her neck, clear of her face."""
    c = k.c
    hx, hy = head
    ex, ey = hx + side * SOFIA_EAR[0] * s_her, hy + SOFIA_EAR[1] * s_her
    bx, by = ex + side * 26 * s, ey + 40 * s
    c.set_source_rgb(*INK); c.set_line_width(2.0 * s)
    for d in (-1, 1):
        c.new_path(); c.move_to(ex + d * 1.5 * s, ey); c.line_to(bx + d * 26 * s, by + 4 * s); c.stroke()
    beard_loose(k, bx, by, s, side * 0.10, loops=False)
    c.new_path(); c.arc(ex, ey + 2 * s, 4 * s, math.pi, 2 * math.pi); c.set_line_width(2.4 * s); c.stroke()   # over the stem


def beard_loose(k, x, y, s, ang=0.0, loops=True):
    """v2: the ONE beard off his face: the same silhouette and size as on his chin (no shrinking), (x, y) where its top edge
    is stuck, the elastic hanging in two loops below it."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * 0.86, s * 0.86)
    c.set_source_rgb(*INK); c.set_line_width(1.8)                       # the elastic, two loose loops
    for sx in ((-1, 1) if loops else ()):              # v3 contacts draw their own elastic (cold test: the loops read as a copy)
        c.new_path(); c.move_to(sx * 34, 2); c.curve_to(sx * 60, 30, sx * 56, 70, sx * 30, 64); c.stroke()
    c.translate(0, -58)
    _beard_shape(c, 58)
    c.restore()


def trumpet(k, x, y, s, ang=0.0):
    """A brass trumpet, the mouthpiece at (x, y), the bell along ang (pointing down and away from his face)."""
    c = k.c
    BRASS, _bd, _bh = m5.GOLD_NOW[0]                                # the gold in force (m5.GOLD_NOW; antique from 29 Nov)
    BRASS_DARK = _bd
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for col, w in ((INK, 9), (BRASS, 5)):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
        c.new_path(); c.move_to(0, 0); c.line_to(92, 0); c.stroke()
        c.new_path(); c.move_to(18, 0); c.curve_to(18, 18, 70, 18, 70, 0); c.stroke()
    c.set_line_cap(0)
    for i, vx in enumerate((34, 44, 54)):
        c.new_path(); c.rectangle(vx - 3, -14, 6, 14); c.set_source_rgb(*BRASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.new_path(); c.move_to(92, -4); c.curve_to(110, -6, 120, -22, 126, -26); c.line_to(126, 26); c.curve_to(120, 22, 110, 6, 92, 4); c.close_path()
    c.set_source_rgb(*BRASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(*BRASS_DARK); c.new_path(); c.save(); c.translate(126, 0); c.scale(5, 26); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def torch(k, x, y, s, ang=0.0, beam=True, length=260):
    """A police torch held at (x, y) (the grip), shining along ang."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang)
    if beam:
        c.save(); c.scale(s, s)
        c.new_path(); c.move_to(46, -10); c.line_to(46 + length, -70); c.line_to(46 + length, 70); c.line_to(46, 10); c.close_path()
        c.set_source_rgba(1, 1, 0.92, 0.22); c.fill()
        c.restore()
    c.scale(s, s)
    cut(k, [(-24, -7), (30, -7), (30, 7), (-24, 7)], TORCH, shadow=False, lw=2)
    cut(k, [(30, -11), (46, -14), (46, 14), (30, 11)], TORCH, shadow=False, lw=2)
    c.new_path(); c.save(); c.translate(46, 0); c.scale(3, 13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*LENS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.restore()


SH = (40, -244)                                             # his screen-right shoulder, in person units (kit.person, h 1.12)
HEAD = -302                                                  # his head's centre, person units
ARM = 48


def ik(side, tx, ty):
    """kit arm angles (a1, a2) putting this hand at person point (tx, ty), the elbow outward and down."""
    sx, sy = side * SH[0], SH[1]
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ARM - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ARM)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ex = sx + math.sin(math.radians(a1)) * ARM
        ey = sy + math.cos(math.radians(a1)) * ARM
        score = ex * side + ey * 0.6                         # outward, and below the shoulder
        if best is None or score > best[0]:
            best = (score, a1, -2 * sg * al)
    return best[1], best[2]


TR_ANG, TR_S, MOUTH = 0.0, 1.15, (14, HEAD + 33)             # v2: level, the mouthpiece at his lips (silhouette test v1, pose 2)


def _along(u):
    return MOUTH[0] + u * TR_S * math.cos(TR_ANG), MOUTH[1] + u * TR_S * math.sin(TR_ANG)


POSES["play"] = ik(-1, *_along(32)) + ik(1, *_along(80))      # one hand on the valves, the other under the bell
HANDS["play"] = ("grab", "grab")
POSES["blow"] = POSES["play"]
HANDS["blow"] = ("grab", "grab")
HANDS["play"] = ("grab", "point_t")
UNDER_BELL = (_along(98)[0], _along(98)[1] + 14 * TR_S)      # v3: the palm up under the bell
POSES["play3"] = ik(-1, *_along(32)) + ik(1, *UNDER_BELL)
HANDS["play3"] = ("grab", "palm")
POSES["blow3"] = POSES["play3"]; HANDS["blow3"] = HANDS["play3"]
UNDER_BELL4 = (_along(102)[0], _along(102)[1] + 30 * TR_S)     # board beat 04 v2: the palm lower, under the bell, off the tube
POSES["play4"] = ik(-1, *_along(32)) + ik(1, *UNDER_BELL4)
HANDS["play4"] = ("grab", "palm")
POSES["blow4"] = POSES["play4"]; HANDS["blow4"] = HANDS["play4"]
SH_TORCH = (-30, -214)                                         # v3: the fist at his chest, the torch over his shoulder
POSES["torch_sh"] = ik(-1, *SH_TORCH) + (8, 0)
HANDS["torch_sh"] = ("grab", "relax")
POSES["pinch"] = POSES["glove"]; HANDS["pinch"] = ("relax", "pinch")


CHEEKS_V3 = [True]


def _faces(orig):
    """v2: the faces kit.face_draw does not have. blow (4.2): eyes squeezed shut, brows knotted, cheeks puffed.
    annoyed: squinting, brows down in a V, the mouth a tight line. lost: eyes wide, the pupils off in two directions,
    the brows up, the mouth a wavy line."""
    t = _tired(orig)

    def face_draw(k, x, y, face, look, glasses=False, seed=0):
        c = k.c
        skin = kit.PEOPLE["DON"]["skin"]
        if face == "blow":
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            for sx in (-17, 17):                                          # eyes squeezed: > <
                c.new_path(); c.move_to(sx - 9 * (1 if sx < 0 else -1), y - 6); c.line_to(sx + 7 * (1 if sx < 0 else -1), y); c.line_to(sx - 9 * (1 if sx < 0 else -1), y + 6); c.stroke()
                c.new_path(); c.move_to(sx - 12, y - 14 + (6 if sx < 0 else 0)); c.line_to(sx + 12, y - 14 + (0 if sx < 0 else 6)); c.stroke()
            if CHEEKS_V3[0]:                                              # v3: the head's own outline swells
                for sx in (-1, 1):
                    c.save(); c.translate(sx * 40, y + 24); c.scale(17, 19); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                    c.set_source_rgb(*skin); c.fill()
                    c.save(); c.new_path(); c.rectangle(-200, y - 200, 400, 400); c.arc_negative(0, y, 50, 2 * math.pi, 0)
                    c.set_fill_rule(1); c.clip(); c.set_fill_rule(0)            # the stroke only outside the old outline
                    c.save(); c.translate(sx * 40, y + 24); c.scale(17, 19); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                    c.set_source_rgb(*INK); c.set_line_width(3.0); c.stroke(); c.restore()
                    c.set_source_rgb(*skin); c.new_path(); c.arc(sx * 40, y + 24, 12, 0, 2 * math.pi); c.fill()   # hide the old line inside
                c.set_source_rgb(*INK); c.set_line_width(1.6)
                for sx in (-1, 1):
                    c.new_path(); c.arc(sx * 38, y + 22, 7, -1.9 if sx > 0 else math.pi + 0.6, -1.0 if sx > 0 else math.pi + 1.5); c.stroke()
            else:
                for sx in (-1, 1):                                        # cheeks blown out, wide of the mouth
                    c.new_path(); c.arc(sx * 32, y + 30, 12, 0, 2 * math.pi); c.set_source_rgb(*skin); c.fill_preserve()
                    c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
            c.new_path(); c.arc(4, y + 28, 5, 0, 2 * math.pi); c.set_source_rgb(0.35, 0.08, 0.08); c.fill()
            c.set_line_cap(0)
            return
        if face == "annoyed":
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            for sx in (-17, 17):
                c.new_path(); c.move_to(sx - 9, y + 1); c.line_to(sx + 9, y + 1); c.stroke()
                c.new_path(); c.arc(sx + look[0] * 3, y + 3, 2.6, 0, 2 * math.pi); c.fill()
            c.new_path(); c.move_to(-28, y - 20); c.line_to(-8, y - 12); c.stroke()
            c.new_path(); c.move_to(8, y - 12); c.line_to(28, y - 20); c.stroke()
            c.new_path(); c.move_to(-10, y + 30); c.line_to(10, y + 30); c.stroke()
            c.set_line_cap(0)
            return
        if face == "lost":
            for sx, (px, py) in ((-17, (-0.8, -0.4)), (17, (0.7, 0.5))):
                ellipse(k, sx, y, 13, 13, (1, 1, 1), seed + sx, shadow=False, lw=2)
                ellipse(k, sx + px * 5, y + py * 5, 4.0, 4.0, INK, seed + sx + 1, shadow=False, outline=False)
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            for sx in (-17, 17):
                c.new_path(); c.arc(sx, y - 6, 16, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
            c.new_path(); c.move_to(-12, y + 30); c.curve_to(-6, y + 24, -2, y + 36, 4, y + 30); c.curve_to(8, y + 26, 10, y + 32, 12, y + 30); c.stroke()
            c.set_line_cap(0)
            return
        return t(k, x, y, face, look, glasses, seed)
    return face_draw


def _tired(orig):
    """kit.face_draw plus "tired": the neutral eyes under heavy lids, bags beneath, the mouth turned down a little."""
    def face_draw(k, x, y, face, look, glasses=False, seed=0):
        if face != "tired":
            return orig(k, x, y, face, look, glasses=glasses, seed=seed)
        orig(k, x, y, "neutral", (look[0], 0.6), glasses=glasses, seed=seed)
        c = k.c
        skin = kit.PEOPLE["DON"]["skin"]
        for sx in (-17, 17):
            c.save(); c.new_path(); c.save(); c.translate(sx, y); c.scale(11.5, 11.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
            c.set_source_rgb(*skin); c.rectangle(sx - 14, y - 14, 28, 13); c.fill(); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            c.new_path(); c.move_to(sx - 11, y - 1); c.line_to(sx + 11, y - 1); c.stroke()
            c.set_line_width(1.8)
            c.new_path(); c.arc(sx, y + 6, 11, 0.25 * math.pi, 0.75 * math.pi); c.stroke()
            c.set_line_cap(0)
        my = y + 28
        c.set_source_rgb(*skin); c.rectangle(-14, my - 3, 28, 6); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
        c.new_path(); c.move_to(-11, my + 3); c.curve_to(-4, my - 2, 4, my - 2, 11, my + 3); c.stroke(); c.set_line_cap(0)
    return face_draw


def santa(k, x, feet, s=0.60, pose="stand", face="tired", look=(0, 0), beard="chin", hat_down=False, trumpet_=None,
          stretch=0.0, lean=0.0, hat_flop=False, hat=True):
    p = POSES.get(pose, pose)
    hands = HANDS.get(pose, ("relax", "relax"))
    with _swap((dv, "_costume", _santa_costume(dv._costume)), (sb, "don_signs", lambda *a, **kw: None),
               (kit, "face_draw", _faces(kit.face_draw)), (ac, "arm", _santa_arm(ac.arm))):
        o = don_ps.don(k, x, feet, s, p, face, look, hands=hands, lean=lean)
    hx, hy = o["head"]
    c = k.c
    c.save(); c.translate(x, feet); c.rotate(lean); c.translate(-x, -feet)          # the hat and beard lean with him
    if hat_flop:                                            # the bow: the hat tips forward over the brow line (not the eyes)
        c.save(); c.translate(hx, hy - 30 * s); c.rotate(0.35); c.translate(-hx, -(hy - 30 * s))
    if hat:
        _hat(k, hx, hy, s, hat_down)
    else:                                                   # v3 doff: the hat is in his hand; his one hair stands free
        c.set_source_rgb(*INK); c.set_line_width(3.2 * s); c.set_line_cap(1)
        c.new_path(); c.move_to(hx + 4 * s, hy - 48 * s); c.curve_to(hx + 10 * s, hy - 70 * s, hx + 24 * s, hy - 66 * s, hx + 18 * s, hy - 56 * s); c.stroke()
        c.set_line_cap(0)
    if hat_flop:
        c.restore()
    if beard:
        _beard(k, hx, hy, s, stretch if beard == "stretch" else 0.0)
    c.restore()
    (lx, ly), (rx, ry) = o["hands"]
    if trumpet_ == "play":                                  # level, the mouthpiece at his lips; the hands over it
        trumpet(k, x + MOUTH[0] * s, feet + MOUTH[1] * s, s * TR_S, TR_ANG)
        hp.redraw_at(k, rx, ry); hp.redraw_at(k, lx, ly)
        if pose in ("blow", "blow3", "blow4") or face == "blow":                # 4.2: shoulders up (two strain lines), the pompom shaking
            c.set_source_rgb(*INK); c.set_line_width(2.4 * s); c.set_line_cap(1)
            for sx in (-1, 1):
                bx, by = x + sx * 46 * s, feet - 262 * s
                c.new_path(); c.move_to(bx, by - 6 * s); c.line_to(bx + sx * 4 * s, by - 18 * s); c.stroke()
            px, py = hx + 72 * s, hy - (26 if hat_down else 40) * s + 38 * s
            for i in (-1, 1):
                c.new_path(); c.arc(px, py, 20 * s + i * 4 * s, -0.6 if i > 0 else 2.5, 0.6 if i > 0 else 3.7); c.stroke()
            c.set_line_cap(0)
    elif trumpet_ == "hold":
        trumpet(k, rx - 8 * s, ry - 4 * s, s * 0.9, 1.25)
        hp.redraw_at(k, rx, ry)
    return o


def bow3(k, x, feet, s=0.60, turn=0.55, face="tired", side=-1):
    """4.3, v3: a bow by HIP ROTATION. Under the waist he stands as he stood (feet planted); above it the whole upper body
    turns about the hip by `turn` toward `side`, the head keeping its size; the arms are set so they hang plumb; the beard
    leaves his chin and hangs plumb on its stretched elastic (it lags behind the turn)."""
    c = k.c
    wy = feet + WAIST_Y * s
    th = side * turn
    d = math.degrees(th)
    POSES["_bow3"] = (d - 4, 0, d + 4, 0)
    HANDS["_bow3"] = ("relax", "relax")
    c.save(); c.rectangle(x - 600, wy - 6 * s, 1200, 2000); c.clip()          # under the waist: as he stands
    santa(k, x, feet, s, "stand", face, beard=None)
    c.restore()
    c.save(); c.translate(x, wy); c.rotate(th); c.translate(-x, -wy)
    c.rectangle(x - 600, wy - 2000, 1200, 2000 + 2 * s); c.clip()
    o = santa(k, x, feet, s, "_bow3", face, look=(0, 1), beard=None, hat_flop=True)
    c.restore()
    hx0, hy0 = o["head"]
    ca, sa = math.cos(th), math.sin(th)
    rx, ry = hx0 - x, hy0 - wy
    hx, hy = x + rx * ca - ry * sa, wy + rx * sa + ry * ca                    # the head where the turn put it
    ex, ey = hx + (-52 * ca - 4 * sa) * 0.86 * s, hy + (-52 * sa + 4 * ca) * 0.86 * s   # the elastic's ends at his ears
    fx, fy = hx + (52 * ca - 4 * sa) * 0.86 * s, hy + (52 * sa + 4 * ca) * 0.86 * s
    bx, by = hx + side * 6 * s, hy + 96 * s                                   # the beard: plumb under his chin, swung out
    c.set_source_rgb(*INK); c.set_line_width(1.6 * s)
    for (qx, qy), sx in (((ex, ey), -1), ((fx, fy), 1)):
        c.new_path(); c.move_to(qx, qy); c.curve_to(qx, qy + 30 * s, bx + sx * 30 * s, by - 20 * s, bx + sx * 30 * s, by + 4 * s); c.stroke()
    c.save(); c.translate(bx, by); c.scale(s * 0.86, s * 0.86); _beard_shape(c, 0); c.restore()
    o["head"] = (hx, hy)
    return o


DOFF = {"high": ((70, -330), -0.2), "sweep": ((128, -226), 0.9), "chest": ((-4, -200), 0.0)}
for _n, ((_tx, _ty), _a) in DOFF.items():
    POSES["doff_" + _n] = (-8, 0) + ik(1, _tx, _ty)
    HANDS["doff_" + _n] = ("relax", "grab")


GIFT = [(96, -236)]                                     # 4.3 v5 (Tomas 30 Nov): the gift held out toward her (his units)
POSES["gift"] = (-14, 0) + ik(1, *GIFT[0])
HANDS["gift"] = ("relax", "grab")


def gift(k, x, feet, s=0.60, face="tired", look=(1, 0.2), target=None, bottle=None):
    """4.3 v5: out of the case, Santa's gift held out to her in his screen-right hand: the poison bottle with its bow,
    drawn first, the fist again on top (the canon). bottle: a function(k, hx, hy) drawing it at the hand."""
    if target:
        POSES["gift"] = (-14, 0) + ik(1, *target)
    o = santa(k, x, feet, s, "gift", face, look=look, beard="chin")
    rx, ry = o["hands"][1]
    if bottle:
        bottle(k, rx, ry)
        hp.redraw_at(k, rx, ry)
    return o


def doff(k, x, feet, s=0.60, variant="sweep", face="tired", look=(0, 1)):
    """4.3, v3b (Tomas 29 Nov: the bow failed three times, the gesture changes): he takes the Santa hat off in his
    screen-right hand and nods; the legs planted, the beard on his chin."""
    o = santa(k, x, feet, s, "doff_" + variant, face, look=look, beard="chin", hat=False)
    rx, ry = o["hands"][1]
    a = DOFF[variant][1]
    c = k.c
    c.save(); c.translate(rx, ry); c.rotate(a); c.translate(-rx, -ry)
    _hat(k, rx, ry + 34 * s, s)                              # the brim's middle in his fist
    c.restore()
    hp.redraw_at(k, rx, ry)
    return o


def bow(k, x, feet, s=0.60, drop=0.30, face="tired", stretch=1.0):
    """4.3, v2: a bow seen from the front. The feet and legs planted; above the waist the body folds toward us: shorter
    (squashed by drop), the head lower, the hat flopping forward, the arms hanging straight down; the beard lags, pulled
    down on its elastic."""
    c = k.c
    wy = feet + WAIST_Y * s
    POSES["_bow"] = (-2, 0, 2, 0)
    HANDS["_bow"] = ("relax", "relax")
    c.save(); c.rectangle(x - 600, wy, 1200, 2000); c.clip()           # under the waist: as he stands
    santa(k, x, feet, s, "stand", face, beard=None)
    c.restore()
    c.save(); c.translate(x, wy); c.scale(1.04, 1 - drop); c.translate(-x, -wy)
    c.rectangle(x - 600, wy - 2000, 1200, 2000 + 2); c.clip()
    o = santa(k, x, feet, s, "_bow", face, look=(0, 1), beard=None, hat_flop=True)
    c.restore()
    hx, hy0 = o["head"]
    hy = wy + (hy0 - wy) * (1 - drop)
    _beard(k, hx, hy, s, stretch)
    o["head"] = (hx, hy)
    return o


WAIST_Y = don_ps.WAIST_Y


def cop(k, x, feet, s=0.60, pose="stand", face="neutral", look=(0, 0), beard=None, torch_=False, beam=True, shake=False):
    p = POSES.get(pose, pose)
    hands = HANDS.get(pose, ("relax", "relax"))
    with _swap((don_ps, "POSES", dict(don_ps.POSES, **{pose: p})), (don_ps, "HANDS", dict(don_ps.HANDS, **{pose: hands})),
               (kit, "face_draw", _faces(kit.face_draw))):
        o = c4.don_cop2(k, x, feet, s, pose, face, look)
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    c = k.c
    if torch_ == "shoulder":                                # v3: the torch on his shoulder, his fist at his chest
        a = -2.05
        torch(k, lx, ly, s * 1.7, a, False)
        oc.handle_grip(k, lx, ly, 26 * s, a, c4.GLOVE_WHITE)
    elif torch_:                                            # v2: bigger, held with the canon handle_grip in his white glove
        a = math.pi + 0.15 if pose == "torch" else 0.05
        torch(k, lx, ly, s * 1.7, a, beam)
        oc.handle_grip(k, lx, ly, 26 * s, a, c4.GLOVE_WHITE)
    if beard == "cap3":                                     # v3: its elastic hooked over the cap's badge, the beard hanging beside
        bx, by = hx + 70 * s, hy - 30 * s
        c.set_source_rgb(*INK); c.set_line_width(2.0 * s)
        for dy in (-10, -2):
            c.new_path(); c.move_to(bx - 26 * s, by + 4 * s); c.curve_to(hx + 30 * s, hy - 80 * s, hx + 10 * s, hy - 74 * s + dy * s, hx - 12 * s, hy - 58 * s + dy * s); c.stroke()
        c.new_path(); c.arc(hx, hy - 60 * s, 13 * s, math.pi * 0.95, math.pi * 1.7); c.stroke()   # round behind the badge
        beard_loose(k, bx, by, s, 0.18, loops=False)
    elif beard == "pinch3":                                 # v3: he holds it by the elastic, pinched, the beard swinging below
        bx, by = rx + 4 * s, ry + 56 * s
        c.set_source_rgb(*INK); c.set_line_width(2.0 * s)
        for sx in (-1, 1):
            c.new_path(); c.move_to(rx, ry + 4 * s); c.line_to(bx + sx * 26 * s, by + 4 * s); c.stroke()
        beard_loose(k, bx, by, s, 0.0, loops=False)
        hp.redraw_at(k, rx, ry)
    elif beard == "torch3" and torch_:                      # v3: the elastic wound twice round the barrel, the beard under it
        a = math.pi + 0.15 if pose == "torch" else 0.05
        tx, ty = lx + math.cos(a) * 14 * s * 1.7, ly + math.sin(a) * 14 * s * 1.7
        bx, by = tx, ty + 46 * s
        c.set_source_rgb(*INK); c.set_line_width(2.0 * s)
        for sx in (-1, 1):
            c.new_path(); c.move_to(tx + sx * 8 * s, ty + 6 * s); c.line_to(bx + sx * 26 * s, by + 4 * s); c.stroke()
        beard_loose(k, bx, by, s, 0.05, loops=False)
        for du in (-6, 6):                                  # the two turns over the barrel, in front of the beard's top
            ux, uy = tx + math.cos(a) * du * s, ty + math.sin(a) * du * s
            c.save(); c.translate(ux, uy); c.rotate(a); c.scale(3 * s, 14 * s); c.new_path(); c.arc(0, 0, 1, -math.pi / 2, math.pi / 2); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(2.2 * s); c.stroke()
    elif beard == "cap":                                    # the same beard, its top stuck to the cap's side, hanging
        beard_loose(k, hx + 86 * s, hy - 46 * s, s, 0.10)
    elif beard == "glove":                                  # stuck to the back of his glove, hanging below his hand
        beard_loose(k, rx + 6 * s, ry + 8 * s, s, 0.0)
        hp.redraw_at(k, rx, ry)
    elif beard == "torch" and torch_:
        beard_loose(k, lx - 70 * s, ly + 10 * s, s, 0.1)
    if shake:                                               # the failed shake: motion arcs round the hand
        c.set_source_rgb(*INK); c.set_line_width(2.6 * s); c.set_line_cap(1)
        for r_ in (30, 44):
            c.new_path(); c.arc(rx, ry, r_ * s, -2.6, -1.6); c.stroke()
            c.new_path(); c.arc(rx, ry, r_ * s, -0.6, 0.4); c.stroke()
        c.set_line_cap(0)
    return o


# ---- the sheet ------------------------------------------------------------------------------------------------------
def sheet(out):
    import cairo
    import engine_on as eo
    import mom_on5 as m
    import noir2_cast as n2
    from kit import Ctx
    PAPER = (0.95, 0.93, 0.88)

    def label(c, t, x, y, size=16, bold=True):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

    def panel(w, h, draw):
        s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c_ = cairo.Context(s_); k_ = Ctx(c_, 0)
        g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
        g.add_color_stop_rgb(0, 0.82, 0.82, 0.84); g.add_color_stop_rgb(1, 0.40, 0.40, 0.43); c_.set_source(g); c_.paint()
        draw(k_, c_)
        eo.accent_pass(s_, m.ACCENTS)
        return s_

    W, H = 1700, 2400
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "DON in OFFICE NOIR 5: THE RED THREAD  (v3, 29 Nov)", W / 2, 46, 28)
    label(c, "Santa in mid-January (the vest and the stain under the open coat, a gold trumpet), then the cop. ONE beard, the same "
          "everywhere: it follows him like his past.", W / 2, 78, 15, False)
    fl = 560

    def row1(k, c):
        S_ = 0.9
        don_ps.don(k, 120, fl, S_, "stand", "neutral")
        santa(k, 400, fl, S_, "stand")
        santa(k, 700, fl, S_, "play3", trumpet_="play")
        santa(k, 1010, fl, S_, "blow3", face="blow", trumpet_="play", hat_down=True)
        doff(k, 1380, fl, S_, "high")
    p = panel(1640, 600, row1); c.set_source_surface(p, 30, 100); c.paint()
    for x, t in ((120, "office Don"), (400, "Santa, tired"), (700, "4.1 valves + palm under the bell"),
                 (1010, "4.2 the cheeks swell the head"), (1400, "4.3 the hat off, raised (doff)")):
        label(c, t, 30 + x, 728, 14)

    def row2(k, c):
        S_ = 0.9
        cop(k, 130, fl, S_, "stand", beard="cap3", look=(0.6, -0.6))
        cop(k, 420, fl, S_, "pinch", face="annoyed", beard="pinch3", shake=True, look=(1, 0.3))
        cop(k, 760, fl, S_, "torch", face="lost", beard="torch3", torch_=True, beam=False)
        so_ = n2.sofia(k, 1060, fl, 0.47 / 0.60 * S_, "n_walk", umbrella_=False, look=(-0.8, 0.4))
        sh, sy_ = so_["head"]
        beard_earring(k, (sh, sy_), 0.47 / 0.60 * S_, S_ * 0.78, 1)
        cop(k, 1420, fl, S_, "torch_sh", face="neutral", torch_="shoulder", look=(-0.6, 0))
    p = panel(1640, 600, row2); c.set_source_surface(p, 30, 760); c.paint()
    for x, t in ((130, "6.1 elastic over the badge"), (420, "6.1 pinched, the shake fails"), (760, "6.2 wound on the torch"),
                 (1060, "6.5 hooked on her earring"), (1420, "torch on the shoulder, fist")):
        label(c, t, 30 + x, 1388, 14)

    def faces(k, c):
        for i, f in enumerate(("tired", "blow", "neutral", "confused", "annoyed", "lost")):
            x0 = 140 + i * 270
            if i < 2:
                santa(k, x0, 250 + 302 * 1.6, 1.6, "stand", face=f, look=(0.2, 0.5), beard="chin" if i == 0 else None)
            else:
                cop(k, x0, 250 + 302 * 1.6, 1.6, "stand", face=f, look=(0.4, 0))
    p = panel(1640, 420, faces); c.set_source_surface(p, 30, 1420); c.paint()
    for i, t in enumerate(("tired", "blow (4.2)", "cop: neutral", "confused", "annoyed", "lost")):
        label(c, t, 30 + 140 + i * 270, 1866, 14)

    def scale(k, c):
        fl2 = 420
        n2.sofia(k, 90, fl2, 0.47 * 0.8, "n_walk", umbrella_=False)
        santa(k, 250, fl2, 0.60 * 0.8, "play3", trumpet_="play")
        m.rim_light(k, lambda: m.granny(k, 430, fl2, 0.50 * 0.8, "g_knit"))
        cop(k, 570, fl2, 0.60 * 0.8, "stand", beard="cap3")
    p = panel(640, 460, scale); c.set_source_surface(p, 30, 1900); c.paint()
    label(c, "series scale: Sofia 0.47, Don 0.60, Mom 0.50", 30 + 320, 2384 - 6, 14)

    def phone(k, c):
        santa(k, 330, 1000, 1.25, "play3", trumpet_="play", look=(-1, 0.3))
        n2.sofia(k, 110, 1060, 1.0, "n_walk", umbrella_=False, look=(1, 0))
    p = panel(540, 960, phone)
    c.save(); c.translate(700, 1900); c.scale(0.5, 0.5); c.set_source_surface(p, 0, 0); c.paint(); c.restore()
    label(c, "4.1 at 270 px", 700 + 135, 2396, 13)
    rules = ["Rules this sheet keeps (v3)",
             "- ONE beard, and it TOUCHES what holds it:",
             "  elastic over the badge, pinched, wound",
             "  on the torch, hooked on Sofia's earring",
             "- 4.3: the hat raised off his head (the bow",
             "  failed 3x; silhouette test doff 2/2)",
             "- the cheeks swell the head's outline",
             "- trumpet: valves (grab) + palm under the bell",
             "- torch on the shoulder in a fist (v5b)",
             "- coat in parts: lighter sleeves, armhole",
             "  seams, lining; gold = the second accent"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(1010, 1930 + i * 28); c.show_text(r)
    S.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../characters"
    sheet(d + "/uptimez-don-on5-v3-sheet.png")
    print("ok")
