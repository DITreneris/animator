"""MOM, "Office Noir 5: The Red Thread", v1 (29 Nov, Tomas's /grill-me): the umbrella sleuth, two looks in one body.
Built as mom_on3.queen is: mom_bc.mom's own source with the coat block, the hat hair, the faces and the hands swapped;
mom_bc, mom_fs, mom_on and mom_on3 draw exactly as before.
What Tomas picked (29 Nov):
- AGENT: sleek black, upright, fast; NO dark glasses (canon: the eyes carry the face, nothing covers it): her own
  glasses off, the eyes narrowed ("sharp": mom_fs's glare without the frames, both brows down). Her marks stay: the
  ONE forgotten curler and the RED KNITTED HAT (the film's one red), its yarn hanging loose behind.
- GRANNY (when Sofia turns): the SAME coat, hat and curler; what changes is the POSE and A SHAWL: bent forward, the
  head tilted, a grey knitted shawl over the shoulders, the reading glasses at the tip of the nose (mom_fs's slid-down
  glasses), the sweet face, the knitting in her hands.
- BLACK GLOVES on both: hands_ps in glove mode (the series' one hand), not mom_bc's round hands.
The umbrella is black (the red stays the hat and its yarn): shut (a sword, a hook, a cane) or open (a shield, a roof).
Usage: o = agent(k, x, feet, s, pose, face="sharp", look, brolly=None|"shut"|"open", seed)
       o = granny(k, x, feet, s, pose, face="sweet", look, brolly=None|"open"|"cane", knit=True, seed)
       -> {"head", "hands", "yarn": the hat's loose end (for the red thread)}
Poses: a_stand, a_sword, a_hook, a_shield; g_knit, g_brolly, g_cane."""
import math
import inspect
import kit
import hands_ps as hp
import mom_on as mo
import mom_bc as mb
import mom_fs as mf
from kit import INK, cut, ellipse

SKIN, HAIR, HAIR_DARK = mo.SKIN, mo.HAIR, mo.HAIR_DARK
BT, HY, HEM, SH_X, WAIST = mo.BT, mo.HY, mo.HEM, mo.SH_X, mo.SASH
COAT = (0.09, 0.09, 0.11)
SLEEVE = (0.16, 0.16, 0.19)                               # a tone up, so an arm across the coat still reads
COAT_LINE = (0.44, 0.44, 0.50)
BELT = (0.20, 0.20, 0.24)
STOCKING = (0.14, 0.14, 0.16)
SHOE = (0.06, 0.06, 0.07)
GLOVE_C = (0.11, 0.11, 0.13)
RED = (0.80, 0.10, 0.14)                                   # the one red: her hat, its yarn, her knitting
RED_DARK = (0.52, 0.05, 0.09)
SHAWL = (0.62, 0.62, 0.64)
SHAWL_DARK = (0.44, 0.44, 0.47)
BROLLY = (0.07, 0.07, 0.08)
BROLLY_RIB = (0.36, 0.36, 0.40)
NEEDLE = (0.78, 0.78, 0.82)
ARM_RIM = (0.46, 0.46, 0.50)
GOLD = (0.88, 0.68, 0.22)                                  # the second accent (Tomas, 29 Nov): Sofia's hoops, Father's keys, the trumpet
GOLD_DARK = (0.60, 0.44, 0.12)
GOLD_HI = (1.0, 0.90, 0.58)
ACCENTS = [(RED, 1.0), (RED_DARK, 1.0), (GOLD, 1.0), (GOLD_DARK, 1.0), (GOLD_HI, 1.0)]
GOLD5 = (0.71, 0.58, 0.27)                                 # Tomas 29 Nov: the gold darkened to antique gold (#B59446)
GOLD5_DARK = (0.50, 0.39, 0.14)
GOLD5_HI = (0.88, 0.78, 0.52)
GOLD_NOW = [(GOLD, GOLD_DARK, GOLD_HI)]                   # what the gold props draw with; old sheets keep the first gold
ACCENTS5 = [(RED, 1.0), (RED_DARK, 1.0), (GOLD5, 1.0), (GOLD5_DARK, 1.0), (GOLD5_HI, 1.0)]   # the keys with the antique gold
ACCENTS_NOW = [ACCENTS]                                   # on5_board.grey_layer's keys; ACCENTS itself never changes (old renders)   # engine_on.accent_pass: the yarn's red, the gold
YARN_END = (-30, HY - 70)                                  # the hat's loose end, in her units


def _hair_v4(curler):
    """v4 (Tomas, 29 Nov: "the granny lost her features"): Mom's own set grey curls in view, as in every film, and the red
    beanie small, pushed back on the crown; the one curler as ever."""
    def draw(k, seed, back=False):
        c = k.c
        for sx in (-1, 1):
            c.new_path()
            c.move_to(sx * 50, HY - 28); c.curve_to(sx * 66, HY - 16, sx * 64, HY + 10, sx * 54, HY + 18)
            c.line_to(sx * 46, HY + 6); c.line_to(sx * 46, HY - 26); c.close_path()
            mo._fill_stroke(c, HAIR, 2.2)
        top = HY - 58
        c.new_path()
        c.move_to(-56, HY - 22); c.curve_to(-62, top - 8, 62, top - 8, 56, HY - 22)
        c.curve_to(30, HY - 34, -30, HY - 34, -56, HY - 22); c.close_path()
        mo._fill_stroke(c, HAIR, 2.4)
        if curler:
            mo._curler(c, -60, HY - 34, 42, -1.0, big=True)
        for i in range(7):                                                # her curls, the series' own
            u = i / 6.0
            cx = -45 + 90 * u
            cy = HY - 27 - 9 * math.sin(math.pi * u)
            c.new_path(); c.arc(cx, cy, 9.5, 0, 2 * math.pi); mo._fill_stroke(c, HAIR, 2.0)
            c.set_source_rgb(*HAIR_DARK); c.set_line_width(1.4)
            c.new_path(); c.arc(cx, cy, 4.5, 0.2 * math.pi, 1.5 * math.pi); c.stroke()
        c.save(); c.translate(6, HY - 62); c.rotate(0.10)                  # the beanie: small, on the back of the crown
        c.new_path(); c.move_to(-44, 6); c.curve_to(-48, -40, 48, -40, 44, 6); c.close_path()
        mo._fill_stroke(c, RED, 2.4)
        c.set_source_rgb(*RED_DARK); c.set_line_width(1.4)
        for i in range(-3, 4):
            c.new_path(); c.move_to(i * 11, 0); c.curve_to(i * 9, -14, i * 6, -22, i * 3, -27); c.stroke()
        c.new_path(); c.move_to(-46, -2); c.curve_to(-22, -8, 22, -8, 46, -2); c.line_to(46, 12); c.curve_to(22, 6, -22, 6, -46, 12)
        c.close_path(); mo._fill_stroke(c, RED, 2.2)
        c.set_source_rgb(*RED_DARK); c.set_line_width(1.8)
        for i in range(-7, 8):
            x = i * 6.0
            c.new_path(); c.move_to(x, -4 + abs(x) * 0.05); c.line_to(x, 10 - abs(x) * 0.02); c.stroke()
        c.restore()
    return draw


def _hair_beanie(curler):
    """mom_bc's set hair and curls; a red knitted beanie pulled down over them, ribbed, a loose end of yarn behind;
    the one curler pokes out at the side."""
    def draw(k, seed, back=False):
        c = k.c
        for sx in (-1, 1):
            c.new_path()
            c.move_to(sx * 50, HY - 28); c.curve_to(sx * 66, HY - 16, sx * 64, HY + 10, sx * 54, HY + 18)
            c.line_to(sx * 46, HY + 6); c.line_to(sx * 46, HY - 26); c.close_path()
            mo._fill_stroke(c, HAIR, 2.2)
        for i in (0, 6):                                                  # two curls show under the brim
            u = i / 6.0
            c.new_path(); c.arc(-45 + 90 * u, HY - 25, 9.0, 0, 2 * math.pi); mo._fill_stroke(c, HAIR, 2.0)
        if curler:
            mo._curler(c, -64, HY - 26, 40, -1.0, big=True)
        top = HY - (92 if POMPOM[0] else 80)                              # v2: lower, closer to the skull
        c.new_path()                                                      # the crown, a soft dome
        c.move_to(-58, HY - 30); c.curve_to(-64, top + 6, 64, top + 6, 58, HY - 30); c.close_path()
        mo._fill_stroke(c, RED, 2.6)
        c.set_source_rgb(*RED_DARK); c.set_line_width(1.6)                # knit ribs on the crown
        for i in range(-4, 5):
            c.new_path(); c.move_to(i * 11, HY - 40); c.curve_to(i * 9, HY - 60, i * 6, top + 14, i * 3, top + 8); c.stroke()
        c.new_path(); c.move_to(-60, HY - 44); c.curve_to(-30, HY - 52, 30, HY - 52, 60, HY - 44)     # the turned-up brim
        c.line_to(60, HY - 24); c.curve_to(30, HY - 32, -30, HY - 32, -60, HY - 24); c.close_path()
        mo._fill_stroke(c, RED, 2.4)
        c.set_source_rgb(*RED_DARK); c.set_line_width(2.0)
        for i in range(-9, 10):
            x = i * 6.4
            c.new_path(); c.move_to(x, HY - 47 + abs(x) * 0.1); c.line_to(x, HY - 29 + abs(x) * 0.1); c.stroke()
        if POMPOM[0]:                                                     # v1 only (the review of 29 Nov: "too homely")
            c.new_path(); c.arc(0, top + 2, 13, 0, 2 * math.pi); mo._fill_stroke(c, RED, 2.2)
    return draw


def _faces(inner_eyes, inner_brows, inner_mouth):
    """mom_fs's faces (sweet, glare, stern ...), plus sharp: the glare's eyes narrowed further, both brows down."""
    e0, b0, m0 = mf._faces(inner_eyes, inner_brows, inner_mouth)

    def eyes(c, face, look, turn=0.0):
        if face == "keen":
            return _keen_eyes(c, look, turn)
        if face != "sharp":
            return e0(c, face, look, turn)
        ey = HY - 4
        for sx in (-1, 1):
            x = sx * 20 + turn
            c.new_path(); c.save(); c.translate(x, ey); c.scale(10.5, 7.0); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            mo._fill_stroke(c, (1, 1, 1), 2.2)
            c.new_path(); c.arc(x + look[0] * 4.5, ey + 1.5 + look[1] * 1.2, 3.6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
            c.save(); c.new_path(); c.save(); c.translate(x, ey); c.scale(11.5, 8.0); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
            c.new_path(); c.rectangle(x - 14, ey - 12, 28, 9.5); c.set_source_rgb(*mo.SKIN_SHADE); c.fill()       # the upper lid, low
            c.new_path(); c.rectangle(x - 14, ey + 4.5, 28, 9); c.fill()                                        # the lower lid, up
            c.restore()
            c.set_source_rgb(*INK); c.set_line_width(3.6); c.set_line_cap(1)
            c.new_path(); c.move_to(x - 12, ey - 2.5); c.line_to(x + 12, ey - 2.5 + sx * 0.0); c.stroke(); c.set_line_cap(0)

    def brows(c, face, turn=0.0):
        if face == "keen":                                               # one brow cocked high, the other level and low
            by = HY - 22 - CHIN[0]
            c.set_source_rgb(*HAIR_DARK); c.set_line_width(6.0); c.set_line_cap(1)
            c.new_path(); c.move_to(turn - 33, by - 2); c.line_to(turn - 8, by + 1); c.stroke()
            c.new_path(); c.move_to(turn + 8, by - 4); c.curve_to(turn + 16, by - 20, turn + 28, by - 20, turn + 35, by - 10); c.stroke()
            c.set_line_cap(0)
            return
        if face != "sharp":
            return b0(c, face, turn)
        by = HY - 22
        c.set_source_rgb(*HAIR_DARK); c.set_line_width(6.4); c.set_line_cap(1)
        for sx in (-1, 1):                                               # both down hard at the middle
            c.new_path(); c.move_to(turn + sx * 8, by + 6); c.line_to(turn + sx * 33, by - 5); c.stroke()
        c.set_line_cap(0)

    def mouth(c, face, m, turn=0.0):
        if face == "keen":                                               # closed, calm; one corner a little up: she knows
            if m:
                return m0(c, "stern", m, turn)
            m0(c, "stern", None, turn)
            c.set_source_rgb(*mo.SKIN); c.rectangle(turn - 18, HY + 25, 36, 12); c.fill()
            my = HY + 30 - CHIN[0]
            c.set_source_rgb(*mf.PLUM); c.set_line_width(4.0); c.set_line_cap(1)
            c.new_path(); c.move_to(turn - 11, my + 2); c.curve_to(turn - 2, my + 3, turn + 6, my + 2, turn + 12, my - 3); c.stroke()
            c.set_line_cap(0)
            return
        return m0(c, "glare" if face == "sharp" else face, m, turn)
    return eyes, brows, mouth


CHIN = [0.0]                                                # v3: the chin up (features lifted, in her units)


def _keen_eyes(c, look, turn):
    """Calm and piercing: the screen-left eye narrowed, the other open under its cocked brow; small pupils."""
    ey = HY - 4 - CHIN[0]
    for sx, lid in ((-1, 6.5), (1, 2.5)):
        x = sx * 20 + turn
        c.new_path(); c.save(); c.translate(x, ey); c.scale(10.5, 8.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        mo._fill_stroke(c, (1, 1, 1), 2.2)
        c.new_path(); c.arc(x + look[0] * 4.0, ey + 1.0 + look[1] * 1.5, 3.0, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.save(); c.new_path(); c.save(); c.translate(x, ey); c.scale(11.5, 9.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
        c.new_path(); c.rectangle(x - 14, ey - 14, 28, 14 - 9 + lid); c.set_source_rgb(*mo.SKIN_SHADE); c.fill(); c.restore()
        c.set_source_rgb(*INK); c.set_line_width(3.4); c.set_line_cap(1)
        c.new_path(); c.move_to(x - 11, ey - 9 + lid); c.line_to(x + 11, ey - 9 + lid); c.stroke(); c.set_line_cap(0)


def _coat(k, seed, shawl):
    """Where mom_bc's wool coat is: a black belted coat to mid-calf, the collar up; for the granny a knitted shawl."""
    c = k.c
    pts = mo._coat_pts(k, seed)
    cut(k, pts, COAT)
    c.set_source_rgb(*COAT_LINE); c.set_line_width(2.0); c.set_line_cap(1)
    c.new_path(); c.move_to(4, BT + 40); c.line_to(9, HEM); c.stroke()                            # the front edge
    c.new_path(); c.move_to(-SH_X - 10, HEM - 7); c.line_to(SH_X + 10, HEM - 7); c.stroke()      # the hem
    c.set_line_cap(0)
    cut(k, [(-SH_X - 8, WAIST - 6), (SH_X + 8, WAIST - 6), (SH_X + 8, WAIST + 8), (-SH_X - 8, WAIST + 8)], BELT, shadow=False, lw=1.8)
    c.new_path(); c.rectangle(-10, WAIST - 9, 20, 20); mo._fill_stroke(c, COAT_LINE, 1.8)          # the buckle
    c.new_path(); c.rectangle(-5, WAIST - 4, 10, 10); mo._fill_stroke(c, BELT, 1.2)
    hi = 46 if COLLAR_HI[0] else 30
    for sx in (-1, 1):                                                                           # the collar, up (v2: higher, to the jaw)
        c.new_path(); c.move_to(sx * 6, BT + 22); c.line_to(sx * 36, BT - hi); c.line_to(sx * 54, BT - hi + 18); c.line_to(sx * 32, BT + 30)
        c.close_path(); mo._fill_stroke(c, SLEEVE, 2.0)
        c.set_source_rgb(*COAT_LINE); c.set_line_width(1.6)
        c.new_path(); c.move_to(sx * 14, BT + 14); c.line_to(sx * 38, BT - hi + 10); c.stroke()
    if shawl:
        r = k.rng(seed + 300)
        pts = [(-SH_X - 22, BT - 6), (SH_X + 22, BT - 6), (SH_X + 30, BT + 52), (0, BT + 118), (-SH_X - 30, BT + 52)]
        cut(k, [(px + r.uniform(-1.5, 1.5), py + r.uniform(-1.5, 1.5)) for px, py in pts], SHAWL, lw=2.4)
        c.set_source_rgb(*SHAWL_DARK); c.set_line_width(1.3)                                     # the knit, in rows of Vs
        for j in range(6):
            y = BT + 6 + j * 17
            half = (SH_X + 22) * (1 - j / 7.0)
            n = int(half * 2 / 13)
            for i in range(n):
                x = -half + 6 + i * 13
                c.new_path(); c.move_to(x - 4, y - 4); c.line_to(x, y + 2); c.line_to(x + 4, y - 4); c.stroke()
        for i in range(9):                                                                       # the fringe
            u = i / 8.0
            x0, y0 = -SH_X - 30 + (SH_X + 30) * u, BT + 52 + 66 * u
            c.new_path(); c.move_to(x0, y0); c.line_to(x0 - 2, y0 + 16); c.set_source_rgb(*SHAWL_DARK); c.set_line_width(2.0); c.stroke()
            x0 = SH_X + 30 - (SH_X + 30) * u
            c.new_path(); c.move_to(x0, y0); c.line_to(x0 + 2, y0 + 16); c.stroke()


def _no_hand(k, x, y, seed):
    pass


def _build():
    src = inspect.getsource(mb.mom)
    a, b = src.index("    pts = mo._coat_pts(k, seed)"), src.index("    tdx, tdy, tsc")
    src = src[:a] + "    _coat(k, seed, SHAWL_ON[0])\n" + src[b:]
    for x, y in (("_hair_hat(curler)", "(_hair_v4(curler) if V4[0] else _hair_beanie(curler))"), ("_sweet(old[1], old[2], old[3])", "_faces(old[1], old[2], old[3])"),
                 ("u, f, TEAL, SKIN, seed + 10 + side", "u, f, SLEEVE, GLOVE_C, seed + 10 + side")):
        assert x in src, x
        src = src.replace(x, y)
    ns = dict(vars(mb))
    ns.update(_coat=_coat, _hair_beanie=_hair_beanie, _hair_v4=_hair_v4, V4=V4, _faces=_faces, _hand=_no_hand, SHAWL_ON=SHAWL_ON, SLEEVE=SLEEVE,
              GLOVE_C=GLOVE_C, LEGS=STOCKING, SHOE=SHOE, POSES=POSES)
    exec(src, ns)
    return ns["mom"]


SHAWL_ON = [False]
V4 = [True]                                                # v4: her curls in view, her own glasses on both looks
POMPOM = [False]                                           # v1's pompom (off from v2)
COLLAR_HI = [True]
CLEAR = [True]                                             # v3's clear reading glasses                                         # v2's collar up to the jaw
POSES = dict(mb.POSES,
             a_stand=mo.ik(-1, -64, WAIST + 14) + mo.ik(1, 64, WAIST + 14),
             a_sword=mo.ik(-1, -58, WAIST + 6) + mo.ik(1, 132, BT + 22),
             a_hook=mo.ik(-1, -64, WAIST + 14) + mo.ik(1, 60, HY - 22),
             a_shield=mo.ik(-1, -6, BT + 34) + mo.ik(1, 44, BT + 24),
             a_poise=mo.ik(-1, -40, WAIST + 30) + mo.ik(1, 66, WAIST + 22),
             a_poise2=mo.ik(-1, -36, WAIST + 2) + mo.ik(1, 66, WAIST + 22),
             g_tug=mo.ik(-1, -16, WAIST - 12) + mo.ik(1, 84, HY + 34),
             g_show=mo.ik(-1, -16, WAIST - 12) + mo.ik(1, 92, BT + 6),
             a_show=mo.ik(-1, -40, WAIST + 30) + mo.ik(1, 92, BT + 10),
             g_knit=mo.ik(-1, -16, WAIST - 12) + mo.ik(1, 20, WAIST - 14),
             g_brolly=mo.ik(-1, -86, BT - 14) + mo.ik(1, 20, WAIST - 14),
             g_cane=mo.ik(-1, -16, WAIST - 12) + mo.ik(1, 78, WAIST + 26))
GEST = {"a_stand": ("quiet", "quiet"), "a_sword": ("fist", "fist"), "a_hook": ("quiet", "fist"), "a_shield": ("fist", "fist"), "a_poise": ("quiet", "fist"), "a_poise2": ("tuck", "fist"), "g_tug": ("grab", "fist"), "g_show": ("grab", "fist"), "a_show": ("quiet", "fist"),
        "g_knit": ("grab", "grab"), "g_brolly": ("fist", "grab"), "g_cane": ("grab", "fist")}
_body = _build()


PROP_V2 = [True]                                           # the umbrella prop v2 (umbrella_on5, approved 29 Nov) in her hands


def _U():
    import umbrella_on5 as U
    return U


def _grip_on(k, x, y, ang):
    """The canon handle_grip's fingers over the handle at (x, y), the handle's axis ang (the rig drew the back of the hand)."""
    U = _U()
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); U.grip_front(k); c.restore()


def brolly_shut(k, hx, hy, ang, s=1.0, seed=0, ln=230, hook=True):
    if PROP_V2[0]:                                                  # the same call, drawn by the prop v2: scaled to the length asked
        U = _U()
        sc = s * max(0.3, ln / (U.CONSTR["L"] - 8))
        U.furled(k, hx, hy, ang, sc)
        _grip_on(k, hx, hy, ang)
        return
    return _brolly_shut_v1(k, hx, hy, ang, s, seed, ln, hook)


def _brolly_shut_v1(k, hx, hy, ang, s=1.0, seed=0, ln=230, hook=True):
    """Furled: the crook behind the fist, the shaft out along ang (radians, 0 = screen-right), a slim canopy, the tip."""
    c = k.c
    c.save(); c.translate(hx, hy); c.rotate(ang); c.scale(s, s)
    if hook:
        c.set_source_rgb(*INK); c.set_line_width(11); c.set_line_cap(1)
        c.new_path(); c.move_to(4, 0); c.line_to(-14, 0); c.curve_to(-34, 0, -38, 22, -24, 30); c.stroke()
        c.set_source_rgb(*BROLLY_RIB); c.set_line_width(6)
        c.new_path(); c.move_to(4, 0); c.line_to(-14, 0); c.curve_to(-34, 0, -38, 22, -24, 30); c.stroke(); c.set_line_cap(0)
    c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(0, 0); c.line_to(ln, 0); c.stroke()
    c.set_source_rgb(*BROLLY_RIB); c.set_line_width(2.6); c.new_path(); c.move_to(0, 0); c.line_to(ln, 0); c.stroke()
    a0 = ln * 0.30
    cut(k, [(a0, -3), (a0 + 26, -12), (ln - 40, -7), (ln - 12, -2), (ln - 12, 2), (ln - 40, 7), (a0 + 26, 12), (a0, 3)], BROLLY, shadow=False, lw=2.2)
    c.set_source_rgb(*BROLLY_RIB); c.set_line_width(1.4)
    c.new_path(); c.move_to(a0 + 30, -4); c.line_to(ln - 30, -2); c.stroke()
    c.new_path(); c.move_to(a0 + 40, 9); c.curve_to(a0 + 46, 2, a0 + 50, -6, a0 + 54, -10); c.stroke()     # the strap
    c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(ln - 12, 0); c.line_to(ln + 6, 0); c.stroke()
    c.restore()


def brolly_open(k, hx, hy, ang, s=1.0, seed=0, ln=150, r=118):
    if PROP_V2[0]:
        U = _U()
        c = k.c
        c.save(); c.translate(hx, hy); c.rotate(ang)
        if abs(ang) < 0.6:                                          # held out level (the shield): the duck turned down, off her face
            c.scale(1, -1)
        U.open_side(k, 0, 0, 0.0, s * max(0.6, r / U.CONSTR["r"]))
        _grip_on(k, 0, 0, 0.0)
        c.restore()
        return
    return _brolly_open_v1(k, hx, hy, ang, s, seed, ln, r)


def _brolly_open_v1(k, hx, hy, ang, s=1.0, seed=0, ln=150, r=118):
    """Open: the shaft from the hand along ang to the hub, the canopy a scalloped dome across it, ribs, the ferrule."""
    c = k.c
    c.save(); c.translate(hx, hy); c.rotate(ang); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(-8, 0); c.line_to(ln, 0); c.stroke()
    c.set_source_rgb(*BROLLY_RIB); c.set_line_width(2.6); c.new_path(); c.move_to(-8, 0); c.line_to(ln, 0); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(11); c.set_line_cap(1)                       # the crook below the fist
    c.new_path(); c.move_to(2, 0); c.line_to(-14, 0); c.curve_to(-32, 0, -34, -20, -22, -26); c.stroke()
    c.set_source_rgb(*BROLLY_RIB); c.set_line_width(6)
    c.new_path(); c.move_to(2, 0); c.line_to(-14, 0); c.curve_to(-32, 0, -34, -20, -22, -26); c.stroke(); c.set_line_cap(0)
    hub = ln + 18
    n = 6
    pts = []
    for i in range(n + 1):                                   # the canopy's rim: tips at the ribs, scallops between
        t = -math.pi / 2 + math.pi * i / n
        pts.append((ln - 28 + r * 0.34 * math.cos(t) * 0 + 0, r * math.sin(t)))
    c.new_path(); c.move_to(hub + 4, 0)
    c.move_to(ln - 20, -r)
    c.curve_to(hub + r * 0.62, -r * 0.92, hub + r * 0.64, r * 0.92, ln - 20, r)
    for i in range(n, 0, -1):
        y1, y0 = r * (2 * i / n - 1), r * (2 * (i - 1) / n - 1)
        c.curve_to(ln - 6, y1 - (y1 - y0) * 0.3, ln - 6, y0 + (y1 - y0) * 0.3, ln - 20, y0)
    c.close_path()
    c.set_source_rgb(*BROLLY); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    c.set_source_rgb(*BROLLY_RIB); c.set_line_width(1.6)
    for i in range(1, n):
        y = r * (2 * i / n - 1)
        c.new_path(); c.move_to(hub + r * 0.50, 0); c.curve_to(hub + r * 0.30, y * 0.6, ln - 4, y * 0.95, ln - 20, y); c.stroke()
    c.set_source_rgba(0.85, 0.85, 0.90, 0.85); c.set_line_width(2.2)                 # wet shine on the dome
    c.new_path(); c.arc(hub - 6, 0, r * 0.80, -1.25, -0.55); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(hub + r * 0.52, 0); c.line_to(hub + r * 0.52 + 14, 0); c.stroke()
    c.restore()


def knitting(k, x, y, s=1.0, seed=0, rows=4, ang=0.0):
    """Red knitting on two needles (mom_fs.knitting's shape, in the film's one red, no letters): rows sets its length."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    h = 8 * rows
    cut(k, [(-28, -6), (24, -6), (26, h), (-26, h)], RED, shadow=False, lw=1.6)
    c.set_source_rgb(*RED_DARK); c.set_line_width(1.1)
    for j in range(rows):
        for i in range(6):
            x0 = -23 + i * 9
            c.new_path(); c.move_to(x0, -3 + j * 8); c.line_to(x0 + 4, 2 + j * 8); c.line_to(x0 + 8, -3 + j * 8); c.stroke()
    for a in (-0.42, -0.72):
        c.save(); c.rotate(a)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-14, -8); c.line_to(54, -8); c.stroke()
        c.set_source_rgb(*NEEDLE); c.set_line_width(3); c.new_path(); c.move_to(-14, -8); c.line_to(54, -8); c.stroke()
        ellipse(k, 56, -8, 4, 4, INK, seed + 3, shadow=False, lw=1.0)
        c.restore()
    c.restore()


def yarn(k, pts, w=2.6):
    """The red thread: a smooth line through pts (world coordinates), outlined so it reads on black and on white."""
    c = k.c
    def path():
        c.new_path(); c.move_to(*pts[0])
        for i in range(1, len(pts) - 1):
            mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
            c.curve_to(pts[i][0], pts[i][1], pts[i][0], pts[i][1], mx, my)
        c.line_to(*pts[-1])
    c.set_line_cap(1)
    path(); c.set_source_rgb(*INK); c.set_line_width(w + 2.2); c.stroke()
    path(); c.set_source_rgb(*RED); c.set_line_width(w); c.stroke()
    c.set_line_cap(0)


def _glasses_clear(c, turn=0.0, with_chain=True):
    """v3: her reading glasses low on the nose, the lenses almost clear (the review: "the glasses hide her eyes")."""
    gy = HY + 12
    c.set_source_rgb(*INK); c.set_line_width(3.6)
    for sx in (-1, 1):
        x = sx * 20 + turn
        mo._rrect(c, x - 13, gy - 7, 26, 14, 3)
        c.set_source_rgba(0.90, 0.94, 0.98, 0.10); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.new_path(); c.move_to(turn - 7, gy - 2); c.line_to(turn + 7, gy - 2); c.stroke()


def _call(k, x, feet, s, pose, face, look, seed, lean, tilt, shawl, glasses):
    old_g = mo._glasses
    if V4[0] and glasses == "off":                                # the agent: her own glasses pushed up onto the curls
        glasses = "up"
    elif V4[0] and glasses == "low":                              # the granny: her own glasses, where they always are
        glasses = "own"
    if glasses == "up":
        def up(c_, turn=0.0, with_chain=True):
            c_.save(); c_.translate(0, -36); old_g(c_, turn, False); c_.restore()
            for sx in (-1, 1):                                    # the pearl chain, from the raised hinges down outside the face
                P = [(sx * 33 + turn, HY - 34), (sx * 68 + turn, HY - 30), (sx * 72 + turn, HY + 40), (sx * 54, BT + 2)]
                c_.new_path(); c_.move_to(*P[0]); c_.curve_to(*P[1], *P[2], *P[3])
                c_.set_source_rgb(*INK); c_.set_line_width(2.6); c_.stroke_preserve()
                c_.set_source_rgb(*mo.PEARL); c_.set_line_width(1.2); c_.stroke()
                for i in range(1, 13):
                    u = i / 12
                    bx, by = (sum(((1 - u) ** (3 - j)) * (u ** j) * (1, 3, 3, 1)[j] * P[j][q] for j in range(4)) for q in (0, 1))
                    c_.new_path(); c_.arc(bx, by, 3.4 if i % 3 == 0 else 2.3, 0, 2 * math.pi)
                    c_.set_source_rgb(*mo.PEARL); c_.fill_preserve(); c_.set_source_rgb(*INK); c_.set_line_width(1.0); c_.stroke()
        mo._glasses = up
    elif glasses == "own":
        pass
    elif glasses == "off":
        mo._glasses = lambda c_, turn=0.0, with_chain=True: None
    elif glasses == "low" and CLEAR[0]:
        mo._glasses = _glasses_clear
    elif glasses == "low":
        mo._glasses = mf._glasses_low(lambda c_, turn=0.0, with_chain=True: old_g(c_, turn, False))
    old_h, old_gl, old_rim = kit.HAND[0], hp.GLOVE[0], kit.ARM_RIM[0]
    kit.HAND[0] = hp.hand; hp.GLOVE[0] = {"shade": (0.30, 0.30, 0.34), "shine": True}
    kit.ARM_RIM[0] = ARM_RIM                                  # episode 13's grey rim: a black sleeve reads on a black coat
    hp.reset(*GEST.get(pose, ("quiet", "quiet")))
    SHAWL_ON[0] = shawl
    try:
        o = _body(k, x, feet, s, pose, face, look, seed, None, lean, 0.0, False, True, tilt)
    finally:
        mo._glasses = old_g; kit.HAND[0] = old_h; hp.GLOVE[0] = old_gl; kit.ARM_RIM[0] = old_rim; SHAWL_ON[0] = False
    o["yarn"] = _to_world(k, x, feet, s, lean, *YARN_END)
    return o


def _to_world(k, x, feet, s, lean, ux, uy):
    a = math.radians(lean)
    px, py = ux * s, uy * s
    return x + px * math.cos(a) - py * math.sin(a), feet + px * math.sin(a) + py * math.cos(a)


def _redraw_u(k, pt):
    """The hand on the umbrella: with the prop v2 its fingers are the canon handle_grip, drawn by the prop already."""
    if not PROP_V2[0]:
        _redraw(k, pt)


def _redraw(k, pt):
    old = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.30, 0.30, 0.34), "shine": True}
    try:
        hp.redraw_at(k, *pt)
    finally:
        hp.GLOVE[0] = old


def agent(k, x, feet, s=0.5, pose="a_poise2", face="keen", look=(0, 0), brolly="shut", seed=70, lean=0.0, tilt=0.0, board=0,
          chin=6.0):
    """The black-clad agent. brolly: "shut" (a sword in a_sword; a hook up in a_hook), "open" (a shield in a_shield).
    a_poise2 (v3): chin up, one hand behind her back, the other on the umbrella as a cane."""
    CHIN[0] = chin if face == "keen" else 0.0
    try:
        o = _call(k, x, feet, s, pose, face, look, seed, lean, tilt, False, "off")
    finally:
        CHIN[0] = 0.0
    (lx, ly), (rx, ry) = o["hands"]
    if pose in ("a_poise", "a_poise2") and brolly == "shut":                    # leaning on it like a cane, the tip on the ground, a little out
        brolly_shut(k, rx, ry, math.atan2(feet - ry, 30 * s), s, seed, ln=math.hypot(feet - ry, 30 * s) / s - 6)
        _redraw_u(k, (rx, ry))
        return o
    if pose == "a_show":                                          # the open umbrella held out, its inside to us: the board
        if PROP_V2[0]:
            _U().open_inside(k, rx + 118 * s, ry - 30 * s, 112 * s, board, grip=(rx, ry), s=s)
        else:
            brolly_board(k, rx + 118 * s, ry - 30 * s, 112 * s, board, seed)
            _redraw_u(k, (rx, ry))
        return o
    if brolly == "shut" and pose == "a_hook":                     # the crook over her head (on a roof's edge), the tip down past her
        brolly_shut(k, rx, ry, math.pi / 2, s, seed, ln=210) if PROP_V2[0] else brolly_shut(k, rx, ry - 34 * s, math.pi / 2, s, seed, ln=210)
        _redraw_u(k, (rx, ry))
    elif brolly == "shut":
        brolly_shut(k, rx, ry, -0.08 if pose == "a_sword" else 1.35, s, seed)
        _redraw_u(k, (rx, ry))
    elif brolly == "open":
        brolly_open(k, rx, ry, -0.12, s, seed, ln=60, r=150)
        _redraw_u(k, (rx, ry)); _redraw(k, (lx, ly))
    return o


def granny(k, x, feet, s=0.5, pose="g_knit", face="sweet", look=(0, 0), brolly=None, knit=True, rows=4, seed=70,
           lean=9.0, tilt=-10.0, stoop=0.92, board=2):
    """The frail granny: bent (lean, degrees), shorter by stoop, the head tilted, the shawl, the glasses at the nose's tip.
    brolly: "open" over her head (g_brolly), "cane" leaning on it shut (g_cane)."""
    c = k.c
    c.save(); c.translate(x, feet); c.scale(1.0, stoop); c.translate(-x, -feet)
    try:
        return _granny(k, x, feet, s, pose, face, look, brolly, knit, rows, seed, lean, tilt, board)
    finally:
        c.restore()


def _granny(k, x, feet, s, pose, face, look, brolly, knit, rows, seed, lean, tilt, board=2):
    o = _call(k, x, feet, s, pose, face, look, seed, lean, tilt, True, "low")
    (lx, ly), (rx, ry) = o["hands"]
    if brolly == "open" and pose == "g_brolly":
        brolly_open(k, lx, ly, -math.pi / 2 + 0.16, s, seed, ln=150, r=130)
        _redraw_u(k, (lx, ly))
    elif brolly == "cane" and pose == "g_cane":
        brolly_shut(k, rx, ry, math.pi / 2 - 0.05, s, seed, ln=-(ry - feet) / s - 6 if s else 200)
        _redraw_u(k, (rx, ry))
    if pose == "g_tug":                                          # the deduction: she pulls one thread taut, up out of the knitting
        knitting(k, lx + 14 * s, ly + 6 * s, s * 1.05, seed + 7, rows)
        yarn(k, [(lx + 10 * s, ly + 2 * s), (rx, ry), (rx + 26 * s, ry - 80 * s)], max(2.0, 3.4 * s))
        _redraw(k, (rx, ry)); _redraw(k, (lx, ly))
        return o
    if pose == "g_show":                                         # case solved: the umbrella opens, its inside to us
        knitting(k, lx + 14 * s, ly + 6 * s, s * 1.05, seed + 7, rows)
        if PROP_V2[0]:
            _U().open_inside(k, rx + 118 * s, ry - 40 * s, 112 * s, board, grip=(rx, ry), s=s)
        else:
            brolly_board(k, rx + 118 * s, ry - 40 * s, 112 * s, board, seed)
            _redraw(k, (rx, ry))
        _redraw(k, (lx, ly))
        return o
    if knit:
        if pose == "g_knit":
            kx, ky = (lx + rx) / 2, (ly + ry) / 2 + 6 * s
        elif pose == "g_cane":
            kx, ky = lx + 6 * s, ly + 8 * s
        else:
            kx, ky = rx - 18 * s, ry + 4 * s
        knitting(k, kx, ky, s * 1.05, seed + 7, rows)
        for pt in ((lx, ly), (rx, ry)) if pose == "g_knit" else (((lx, ly),) if pose == "g_cane" else ((rx, ry),)):
            _redraw(k, pt)
    return o


# ---- the board: the inside of her umbrella (Tomas, 29 Nov: shown three times, growing; every thread leads to Don) ---------
PHOTO = (0.95, 0.94, 0.90)
PIN = (0.86, 0.86, 0.88)
BOARD_HI = [None]                                          # opt-in: the slot whose thread to Don is drawn thick
DON_ICON_V4 = [False]                                      # opt-in: Don's photo on the board as Santa Don (cap, beard)
STAGES = {1: ("sofia", "don"),
          2: ("sofia", "don", "father", "glass", "keys", "client", "pam", "club"),
          3: ("sofia", "don", "father", "glass", "keys", "client", "pam", "club", "office", "robot")}
DON_UP = [0.24]                                            # v2 of the umbrella (29 Nov): Don's photo above the hub, clear of the shaft
SLOTS = {"don": (0.0, 0.0), "sofia": (-0.55, -0.42), "father": (0.55, -0.42), "glass": (-0.70, 0.08), "keys": (0.70, 0.08),
         "client": (-0.52, 0.46), "pam": (0.52, 0.46), "club": (0.0, -0.70), "office": (-0.20, 0.72), "robot": (0.20, 0.72)}


def _icon(c, who, r):
    """A tiny drawing inside a photo of half-width r: one shape each, readable as a silhouette."""
    c.set_source_rgb(*INK); c.set_line_width(max(1.0, r * 0.12)); c.set_line_cap(1)
    if who == "don" and DON_ICON_V4[0]:                    # v4 (Noir 5, 30 Nov; cold: the v3 head read "a woman with a bun"):
        c.new_path(); c.move_to(-r * 0.50, -r * 0.30); c.curve_to(-r * 0.30, -r * 0.95, r * 0.30, -r * 1.00, r * 0.62, -r * 0.62)
        c.line_to(r * 0.50, -r * 0.30); c.close_path(); c.fill()                                                        # Santa's cap
        c.new_path(); c.arc(r * 0.66, -r * 0.62, r * 0.13, 0, 2 * math.pi); c.stroke()                                  # its bobble
        c.new_path(); c.move_to(-r * 0.56, -r * 0.30); c.line_to(r * 0.56, -r * 0.30); c.stroke()                      # the fur brim
        for sx in (-1, 1):
            c.new_path(); c.arc(sx * r * 0.18, -r * 0.14, r * 0.07, 0, 2 * math.pi); c.fill()                          # eyes
        c.new_path(); c.move_to(-r * 0.46, -r * 0.08)                                                                   # the beard,
        c.curve_to(-r * 0.56, r * 0.50, -r * 0.20, r * 0.86, 0, r * 0.88)                                               # big and round
        c.curve_to(r * 0.20, r * 0.86, r * 0.56, r * 0.50, r * 0.46, -r * 0.08); c.stroke()
        c.new_path(); c.move_to(-r * 0.20, r * 0.10); c.curve_to(-r * 0.08, r * 0.02, r * 0.08, r * 0.02, r * 0.20, r * 0.10); c.stroke()   # moustache
    elif who == "don":                                     # v3: Don at a glance: the bald head, the one curl, the headset, his vest
        c.new_path(); c.arc(0, -r * 0.12, r * 0.42, 0, 2 * math.pi); c.stroke()
        c.set_line_width(max(1.4, r * 0.16))
        c.new_path(); c.move_to(0, -r * 0.54); c.curve_to(-r * 0.04, -r * 0.82, r * 0.26, -r * 0.92, r * 0.24, -r * 0.70)
        c.curve_to(r * 0.22, -r * 0.60, r * 0.10, -r * 0.62, r * 0.10, -r * 0.70); c.stroke()                     # the curl
        c.set_line_width(max(1.0, r * 0.12))
        c.new_path(); c.arc(0, -r * 0.12, r * 0.50, math.pi * 1.05, math.pi * 1.95); c.stroke()                     # the headset
        c.new_path(); c.move_to(r * 0.48, -r * 0.05); c.curve_to(r * 0.52, r * 0.18, r * 0.30, r * 0.22, r * 0.18, r * 0.16); c.stroke()
        for sx in (-1, 1):
            c.new_path(); c.arc(sx * r * 0.16, -r * 0.16, r * 0.06, 0, 2 * math.pi); c.fill()
        c.new_path(); c.move_to(-r * 0.6, r * 0.75); c.line_to(-r * 0.4, r * 0.32); c.line_to(0, r * 0.55); c.line_to(r * 0.4, r * 0.32)
        c.line_to(r * 0.6, r * 0.75); c.stroke()                                                                     # the vest's V
    elif who == "sofia":                                   # long hair round a face, a hoop
        c.new_path(); c.arc(0, -r * 0.05, r * 0.42, 0, 2 * math.pi); c.stroke()
        c.new_path(); c.move_to(-r * 0.45, -r * 0.2); c.curve_to(-r * 0.7, r * 0.3, -r * 0.6, r * 0.6, -r * 0.4, r * 0.75); c.stroke()
        c.new_path(); c.move_to(r * 0.45, -r * 0.2); c.curve_to(r * 0.7, r * 0.3, r * 0.6, r * 0.6, r * 0.4, r * 0.75); c.stroke()
    elif who == "father":                                  # a hat brim and crown
        c.new_path(); c.move_to(-r * 0.7, r * 0.1); c.line_to(r * 0.7, r * 0.1); c.stroke()
        c.new_path(); c.rectangle(-r * 0.4, -r * 0.5, r * 0.8, r * 0.6); c.fill()
    elif who == "glass":                                   # a cocktail glass
        c.new_path(); c.move_to(-r * 0.5, -r * 0.5); c.line_to(r * 0.5, -r * 0.5); c.line_to(0, r * 0.1); c.close_path(); c.stroke()
        c.new_path(); c.move_to(0, r * 0.1); c.line_to(0, r * 0.6); c.move_to(-r * 0.3, r * 0.6); c.line_to(r * 0.3, r * 0.6); c.stroke()
    elif who == "keys":                                    # a key
        c.new_path(); c.arc(-r * 0.35, 0, r * 0.25, 0, 2 * math.pi); c.stroke()
        c.new_path(); c.move_to(-r * 0.1, 0); c.line_to(r * 0.6, 0); c.move_to(r * 0.4, 0); c.line_to(r * 0.4, r * 0.25)
        c.move_to(r * 0.6, 0); c.line_to(r * 0.6, r * 0.25); c.stroke()
    elif who == "client":                                  # a gear (his mark)
        for i in range(8):
            a = i * math.pi / 4
            c.new_path(); c.move_to(r * 0.35 * math.cos(a), r * 0.35 * math.sin(a)); c.line_to(r * 0.6 * math.cos(a), r * 0.6 * math.sin(a)); c.stroke()
        c.new_path(); c.arc(0, 0, r * 0.35, 0, 2 * math.pi); c.stroke()
    elif who == "pam":                                     # cat ears on a head
        c.new_path(); c.arc(0, r * 0.1, r * 0.42, 0, 2 * math.pi); c.stroke()
        c.new_path(); c.move_to(-r * 0.40, -r * 0.1); c.line_to(-r * 0.35, -r * 0.65); c.line_to(-r * 0.08, -r * 0.30); c.stroke()
        c.new_path(); c.move_to(r * 0.40, -r * 0.1); c.line_to(r * 0.35, -r * 0.65); c.line_to(r * 0.08, -r * 0.30); c.stroke()
    elif who == "club":                                    # a heart (the club's neon)
        c.new_path(); c.move_to(0, r * 0.55); c.curve_to(-r * 0.9, -r * 0.05, -r * 0.4, -r * 0.75, 0, -r * 0.25)
        c.curve_to(r * 0.4, -r * 0.75, r * 0.9, -r * 0.05, 0, r * 0.55); c.stroke()
    elif who == "office":                                  # the throne: a high back, a seat
        c.new_path(); c.rectangle(-r * 0.35, -r * 0.6, r * 0.7, r * 0.7); c.stroke()
        c.new_path(); c.move_to(-r * 0.5, r * 0.1); c.line_to(r * 0.5, r * 0.1); c.move_to(-r * 0.4, r * 0.1); c.line_to(-r * 0.4, r * 0.6)
        c.move_to(r * 0.4, r * 0.1); c.line_to(r * 0.4, r * 0.6); c.stroke()
    elif who == "robot":                                   # a square head, an antenna, two dot eyes
        c.new_path(); c.rectangle(-r * 0.45, -r * 0.3, r * 0.9, r * 0.7); c.stroke()
        c.new_path(); c.move_to(0, -r * 0.3); c.line_to(0, -r * 0.62); c.stroke()
        c.new_path(); c.arc(0, -r * 0.68, r * 0.09, 0, 2 * math.pi); c.fill()
        for sx in (-1, 1):
            c.new_path(); c.arc(sx * r * 0.2, r * 0.02, r * 0.09, 0, 2 * math.pi); c.fill()
    c.set_line_cap(0)


def brolly_board(k, cx, cy, r, stage=3, seed=0):
    """Her open umbrella seen from inside, its hub at (cx, cy): eight ribs, and between them the board: photos pinned to
    the canopy, every red thread from a photo to the hub, where Don's photo is (stage 1: two photos, 2: eight, 3: ten)."""
    c = k.c
    n = 8
    rim = [(cx + r * math.cos(-math.pi / 2 + i * 2 * math.pi / n), cy + r * math.sin(-math.pi / 2 + i * 2 * math.pi / n)) for i in range(n)]
    c.new_path(); c.move_to(*rim[0])
    for i in range(n):                                            # the scalloped edge, between each pair of rib tips
        a, b = rim[i], rim[(i + 1) % n]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ix, iy = cx + (mx - cx) * 0.90, cy + (my - cy) * 0.90
        c.curve_to(ix, iy, ix, iy, b[0], b[1])
    c.close_path()
    c.set_source_rgb(0.20, 0.20, 0.23); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    for (x, y) in rim:                                            # the ribs, lit
        c.set_source_rgb(*BROLLY_RIB); c.set_line_width(2.0); c.new_path(); c.move_to(cx, cy); c.line_to(x, y); c.stroke()
    who = STAGES[stage]
    pr = r * 0.17
    for w in who[::-1]:                                           # the threads first, under the photos
        if w == "don":
            continue
        u, v = SLOTS[w]
        dx, dy = cx, cy - DON_UP[0] * r                        # every thread ends at Don's photo
        yarn(k, [(cx + u * r, cy + v * r), ((cx + u * r + dx) / 2, (cy + v * r + dy) / 2 + r * 0.04), (dx, dy)],
             max(1.6, r * 0.022) * (2.4 if BOARD_HI[0] == w else 1.0))        # (opt-in: one thread thick, the one followed)
    for w in who:
        u, v = SLOTS[w]
        if w == "don":
            v = -DON_UP[0]
        px, py = cx + u * r, cy + v * r
        big = 1.25 if w == "don" else 1.0
        c.save(); c.translate(px, py); c.rotate(((hash(w) % 7) - 3) * 0.04)
        ww, hh = pr * 1.6 * big, pr * 1.9 * big
        c.new_path(); c.rectangle(-ww / 2, -hh / 2, ww, hh); c.set_source_rgb(*PHOTO); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
        c.save(); c.translate(0, -hh * 0.08); _icon(c, w, pr * 0.95 * big); c.restore()
        c.new_path(); c.arc(0, -hh / 2 + 3, max(2.2, pr * 0.14), 0, 2 * math.pi); c.set_source_rgb(*RED); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()            # the pin, red: the thread is tied to it
        c.restore()
    c.new_path(); c.arc(cx, cy + pr * 1.25, max(2.5, r * 0.03), 0, 2 * math.pi); c.set_source_rgb(*NEEDLE); c.fill()


def rim_light(k, draw, dx=-4.0, dy=-1.0, rgb=(0.86, 0.88, 0.94), a=1.0, back=1.6):
    """Draw a figure with a rim of light on one side (alley_on5.figure's trick): the figure's own silhouette, offset, in
    light, under the figure. Returns what draw() returns."""
    c = k.c
    c.push_group(); o = draw(); pat = c.pop_group()
    c.save(); c.translate(dx, dy); c.set_source_rgba(*rgb, a); c.mask(pat); c.restore()          # v3: silver, 4 px
    if back:                                                                                     # and a thin one on the far side
        c.save(); c.translate(back, dy); c.set_source_rgba(*rgb, 0.55); c.mask(pat); c.restore()
    c.set_source(pat); c.paint()
    return o
