"""OFFICE NOIR 5: THE RED THREAD, the board v1, beat 04, the square (29 Nov, Tomas "dek" on the square set v2).
Script v7 (Tomas, 29 Nov): the coins go in Santa Don's OPEN TRUMPET CASE (his hat stays on his head for 4.2 and the
doff in 4.3). Frames:
  4.1  Q1 wide. Santa Don by his crate in front of the dead market, the gold trumpet level, the case open on the
       stones; Sofia crossing toward the lit club, her eyes on him. N: "One boss."
  4.2  Q2 two-shot. She stops; her eyes on his vest (the stain). He pulls the hat down to his brows and plays louder.
  4.3a Q3 low at the case. Her hand at shoulder height, the coin falling into the case; his eyes down on it.
  4.3b Q1 wide. He takes the hat off, raised (the doff, silhouette test 2/2); she is already at the club's door.
The same pipeline as on5_board v3: the set greyed in its own layer (square_on5 V2 + CASE), the people in theirs
(on5_board.grey_layer, CHAR_G), a side light from the club's door, the rain, the narration card (on3_animatic._card).
Stills only. python3 on5_board_b04.py [outdir]"""
import sys
import cairo
import don_on5 as dn
import hands_v4
import mom_on5 as m5
import on5_board as ob
import sofia_on5 as sf
import square_on5 as sq
from kit import Ctx
from street_on3 import view

W, H = 540, 960
FRAMES = {"4.1": "Q1", "4.2": "Q2", "4.3a": "Q3", "4.3b": "Q1"}
FRAMES5 = {"4.3a": "Q3", "4.3b": "Q2", "4.3c": "Q1"}   # v5 (Tomas 30 Nov): the coin, the gift (poison), she goes; the granny sees
V5 = [False]
GRANNY5 = {"4.3a": (318, 712, 0.40), "4.3b": (300, 575, 0.30), "4.3c": (300, 714, 0.40)}   # v5: the granny on the bench, behind
SOFIA5 = [(352, 860, 0.92)]
GIFT5 = [(118, -200)]                                  # v5 4.3b: his gift hand (his units): out to her at chest height
BOT5 = [1.5]
V6 = [False]                                           # v6 (4.3 context test, Tomas "tvarkom"): the toss, the handover low,
TOSS6 = [(318, 716)]                                   # the granny bigger, the mouthpiece gold, the ribbon out
GIFT6 = [(124, -150)]
GRANNY6 = {"4.3a": (330, 700, 0.46), "4.3b": (300, 640, 0.44), "4.3c": (296, 706, 0.48)}
NECK5 = [(6, 0)]                                       # her fingertips' offset from the neck (world)                                           # the bottle's scale in his hand


def ground(c, x, feet, s):
    """v2: a contact shadow under a person's feet (nobody floats)."""
    c.save(); c.translate(x, feet + 2 * s); c.scale(70 * s, 10 * s); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    c.set_source_rgba(0, 0, 0, 0.45); c.fill()


def granny5(k, c, look=(0.6, 0.2), stopped=True, name="4.3b"):
    """v5: the granny on the bench behind them; her needles stop, her eyes up over her glasses to the bottle."""
    import props_on5 as po
    gx, gf, gs = (GRANNY6 if V6[0] else GRANNY5)[name]
    po.bench(k, gx, gf, gs * 1.1)
    m5.granny(k, gx, gf - 22 * gs, gs, "g_knit", "keen" if stopped else "sweet", look, knit=True)
    po.yarn_ball(k, gx + 40 * gs, gf - 4, gs * 0.9)


def people5(k, c, name):
    """v5: 4.3 with the props v3 and the gift (script v9, Tomas 30 Nov)."""
    import props_on5 as po
    import hands_ps as hp_
    side = dict(dx=5.0, rgb=(0.78, 0.78, 0.78), back=2.0)
    if name == "4.3a" and V6[0]:                                         # v6: a toss over the case, not a point
        import math
        import on5_board_b05 as b5
        granny5(k, c, look=(0.4, 0.6), stopped=False, name="4.3a")
        m5.rim_light(k, lambda: dn.santa(k, 128, 806, 1.05, "play4", "tired", look=(0.6, 1.0), trumpet_="play"), **side)
        ground(c, 420, 860, 0.92)
        bt = -300 * 1.02 + 78
        tx, ty = TOSS6[0]
        pose = b5._sofia_pose("_43a6", ((tx - 420) / 0.92, (ty - 860) / 0.92 - (bt + 14)), (34, 80))
        o = sf.sofia(k, 420, 860, 0.92, pose, "unimpressed", (-1, 0.9))
        rx, ry = min(o["hands"], key=lambda h: h[0])
        hx, hy = sq.CASE_AT
        ex, ey = hx - 6, hy - 18                                          # the plush (case3 sits there, scaled 0.9)
        c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(1.6); c.set_dash([4, 5])
        c.move_to(rx - 4, ry + 8); c.curve_to(rx - 14, ry + 30, ex + 10, ey - 30, ex, ey - 6); c.stroke(); c.set_dash([])
        for (cx, cy, sz) in ((rx - 6, ry + 14, 1.0), (ex + 2, ey - 16, 1.15)):   # the coin: silver, a rim, a glint
            c.save(); c.translate(cx, cy); c.rotate(0.4); c.scale(sz, sz)
            c.save(); c.scale(7.5, 4.2); c.arc(0.12, 0.25, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.48, 0.50, 0.54); c.fill()
            c.save(); c.scale(7.5, 4.0); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.80, 0.82, 0.86); c.fill_preserve()
            c.set_source_rgb(0, 0, 0); c.set_line_width(1.0); c.stroke()
            c.set_source_rgb(1, 1, 1); c.set_line_width(1.2); c.new_path(); c.arc(-2, -0.8, 3.2, 3.5, 4.6); c.stroke()
            c.restore()
        c.set_source_rgb(1, 1, 1); c.set_line_width(2.0)                 # the clink
        for a in (-2.4, -1.6, -0.8):
            c.move_to(ex + 10 * math.cos(a), ey - 4 + 10 * math.sin(a)); c.line_to(ex + 18 * math.cos(a), ey - 4 + 18 * math.sin(a)); c.stroke()
    elif name == "4.3a":
        granny5(k, c, look=(0.4, 0.6), stopped=False, name="4.3a")
        people(k, c, "4.3a")
    elif name == "4.3b":                                                  # the handover, both hands in frame
        granny5(k, c, look=(-0.6, 0.1), stopped=True, name="4.3b")
        bottle = lambda k_, hx, hy: po.poison(k_, hx + 2, hy + 3 * BOT5[0], BOT5[0], 0.0, True, True)   # held at the base: the skull shows
        box = []
        m5.rim_light(k, lambda: box.append(dn.gift(k, 128, 806, 1.05, "tired", (1, 0.3), target=(GIFT6 if V6[0] else GIFT5)[0], bottle=bottle)) or box[0], **side)
        lx, ly = box[0]["hands"][0]
        dn.trumpet(k, lx + 2, ly + 2, 1.05 * 0.95, 1.45); hp_.redraw_at(k, lx, ly)
        x5, f5, s5 = SOFIA5[0]
        rx, ry = box[0]["hands"][1]                                       # her pinch on the bottle's neck (the canon:
        nx, ny = rx + 2, ry + 3 * BOT5[0] - 42 * BOT5[0]                 # out, taken), well above his fist
        import on5_board_b05 as b5
        bt = -300 * 1.02 + 78
        ux, uy = (nx + NECK5[0][0] - x5) / s5, (ny + NECK5[0][1] - f5) / s5
        pose = b5._sofia_pose("_43b5", (ux, uy - (bt + 14)), (34, 80))
        ground(c, x5, f5, s5)
        sf.sofia(k, x5, f5, s5, pose, "unimpressed", (-1, -0.2))
    elif name == "4.3c":                                                  # wide: she goes to the club with it; he plays again
        granny5(k, c, look=(0.9, -0.2), stopped=True, name="4.3c")
        m5.rim_light(k, lambda: dn.santa(k, 128, 806, 1.05, "play4", "tired", look=(0.6, 0.0), trumpet_="play"), **side)
        ground(c, 372, 694, 0.52)
        o = sf.sofia(k, 372, 694, 0.52, "n_walk", "neutral", (1, 0))
        hx, hy = min(o["hands"], key=lambda h: -h[1])                      # the bottle in her lower hand, by its neck
        po.poison(k, hx, hy + 22 * 0.52 * 1.2, 0.52 * 1.2, 0.0, True, True)
        hp_.redraw_at(k, hx, hy)


def people(k, c, name):
    """Everyone in world coordinates (the set camera scales them with the set)."""
    side = dict(dx=5.0, rgb=(0.78, 0.78, 0.78), back=2.0)              # the club's door light from screen-right
    if name == "4.1":
        m5.rim_light(k, lambda: dn.santa(k, 128, 806, 1.05, "play4", "tired", look=(0.3, 0.2), trumpet_="play"), **side)
        ground(c, 430, 880, 0.92)
        sf.sofia(k, 430, 880, 0.92, "n_walk", "sideeye", (-1, 0.1))
    elif name == "4.2":
        m5.rim_light(k, lambda: dn.santa(k, 128, 806, 1.05, "blow4", "blow", hat_down=True, trumpet_="play"), **side)
        ground(c, 350, 860, 0.92)
        sf.sofia(k, 350, 860, 0.92, "n_walk", "knowing", (-1, 0.7))
    elif name == "4.3a":
        m5.rim_light(k, lambda: dn.santa(k, 128, 806, 1.05, "play4", "tired", look=(0.6, 1.0), trumpet_="play"), **side)
        ground(c, 420, 860, 0.92)
        o = sf.sofia(k, 420, 860, 0.92, "point_l", "unimpressed", (-1, 0.8))    # her arm out at shoulder height
        hands = o["hands"]
        rx, ry = min(hands, key=lambda h: h[0])                                  # the hand over the case
        hx, hy = sq.CASE_AT
        tx, ty = hx - 14, hy - 10                                               # where it lands: the plush
        c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(1.6); c.set_dash([4, 5])  # v2: its whole path, hand to case
        c.move_to(rx - 2, ry + 10); c.curve_to(rx - 6, ry + 60, tx, ty - 60, tx, ty - 8); c.stroke(); c.set_dash([])
        for (cx, cy, sz) in ((rx - 3, ry + 16, 0.8), (tx, ty - 26, 1.3)):        # the coin leaving her fingers; the coin near the case
            c.save(); c.translate(cx, cy); c.scale(7 * sz, 4 * sz); c.arc(0, 0, 1, 0, 6.2832); c.restore()
            c.set_source_rgb(0.88, 0.89, 0.92); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(0.8); c.stroke()
        c.set_source_rgb(1, 1, 1); c.set_line_width(2.0)                       # the clink
        for a in (-2.4, -1.6, -0.8):
            import math
            c.move_to(tx + 10 * math.cos(a), ty - 4 + 10 * math.sin(a)); c.line_to(tx + 18 * math.cos(a), ty - 4 + 18 * math.sin(a)); c.stroke()
    elif name == "4.3b":
        box = []
        m5.rim_light(k, lambda: box.append(dn.doff(k, 128, 806, 1.05, "high")) or box[0], **side)
        import hands_ps as hp_
        lx, ly = box[0]["hands"][0]                                             # v2: the trumpet stays in his other hand
        dn.trumpet(k, lx + 2, ly + 2, 1.05 * 0.95, 1.45); hp_.redraw_at(k, lx, ly)
        ground(c, 372, 694, 0.52)
        sf.sofia(k, 372, 694, 0.52, "n_walk", "neutral", (1, 0))                # v2: at the club's door, scaled to her distance


def shot(name, out, scale=2, v=3):
    """v2: the pearls and the first gold (as sent); v3 (Tomas 29 Nov): no pearls, the antique gold."""
    sf.PEARLS[0] = v < 3
    m5.GOLD_NOW[0] = (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI) if v < 3 else (m5.GOLD5, m5.GOLD5_DARK, m5.GOLD5_HI)
    m5.ACCENTS_NOW[0] = m5.ACCENTS if v < 3 else m5.ACCENTS5
    try:
        _shot(name, out, scale)
    finally:
        sf.PEARLS[0] = False
        m5.GOLD_NOW[0] = (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI)
        m5.ACCENTS_NOW[0] = m5.ACCENTS


def _shot(name, out, scale=2):
    cam = sq.CAMS[(FRAMES5 if V5[0] else FRAMES)[name]]
    if (FRAMES5 if V5[0] else FRAMES)[name] == "Q3":
        cam = (290, 700, 1.4)                                                    # v2: less tight: her hand, the case, his face
    WS, HS = W * scale, H * scale
    sq.V2[0] = True; sq.CASE[0] = not V5[0]
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); sq.draw(c)
        if V5[0]:                                                        # v5: the case is props v3 (trumpet-shaped, open)
            import props_on5 as po
            po.case3(Ctx(c, 0), sq.CASE_AT[0] + 4, sq.CASE_AT[1] - 10, 0.9, "open")
        c.restore()
    finally:
        sq.V2[0] = False; sq.CASE[0] = False
    ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
    fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
    c.scale(scale, scale); view(c, *cam)
    m5.PROP_V2[0] = True
    import on5_hands
    if on5_hands.ACTIVE[0]:
        on5_hands.setup()
    hands_v4.enable(phone="v4c")
    try:
        on5_hands.SOFIA_HANDS[0] = ("pinch", "quiet") if name in ("4.3a", "4.3b") else ("quiet", "quiet")   # 4.3: the coin, pinched
        if V5[0] and name == "4.3c":
            on5_hands.SOFIA_HANDS[0] = ("quiet", "grab")                 # v5: the bottle by its neck as she goes
        with on5_hands.scope("beat 04 " + name):
            (people5 if V5[0] else people)(k, c, name)
    finally:
        hands_v4.disable(); m5.PROP_V2[0] = False
    ob.grey_layer(fg, ob.CHAR_G)
    c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
    c.scale(scale, scale)
    ob.rain(c, seed=40 + (list(FRAMES).index(name) if name in FRAMES else 7))
    if name == "4.1":
        import on3_animatic as an
        an._card(c, "One boss.")
    bg.write_to_png(out)


def shot6(name, out, scale=2):
    """4.3 v6 (the context test): v5 plus the toss, the low handover, the bigger granny, the gold mouthpiece, no ribbon."""
    import props_on5 as po
    V6[0] = True; po.MOUTH_GOLD[0] = True; sq.NO_RIBBON[0] = True
    try:
        shot5(name, out, scale)
    finally:
        V6[0] = False; po.MOUTH_GOLD[0] = False; sq.NO_RIBBON[0] = False


def shot5(name, out, scale=2):
    """4.3 v5: the props v3 in the frame; the canon's hands (on5_hands ACTIVE)."""
    import on5_hands
    import props_on5 as po
    keep = (dn.trumpet, dn._beard, m5.knitting)
    dn.trumpet = lambda k, x, y, s, ang=0.0: po.trumpet(k, x, y, s, ang)            # the props v2/v3 in the frame
    dn._beard = lambda k, hx, hy, s, stretch=0.0: po.beard3(k, hx, hy + 64 * s * 0.86, s * 0.86 * 1.25, 0.0, "on")
    m5.knitting = lambda k, x, y, s=1.0, seed=0, rows=4, ang=0.0: po.knitting(k, x, y, s, ang, rows + 1)
    V5[0] = True; on5_hands.ACTIVE[0] = True
    try:
        shot(name, out, scale, v=3)
    finally:
        V5[0] = False; on5_hands.ACTIVE[0] = False
        dn.trumpet, dn._beard, m5.knitting = keep


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    v = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    if v == 4:                                         # v4 = v3 with the canon's hands (on5_hands, 29 Nov)
        import on5_hands
        on5_hands.ACTIVE[0] = True
        for n in FRAMES:
            shot(n, "%s/on5_board_%s_v4.png" % (d, n), v=3)
        print("ok"); sys.exit()
    for n in FRAMES:
        shot(n, "%s/on5_board_%s_v%d.png" % (d, n, v), v=v)
    print("ok")
