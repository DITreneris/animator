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


def ground(c, x, feet, s):
    """v2: a contact shadow under a person's feet (nobody floats)."""
    c.save(); c.translate(x, feet + 2 * s); c.scale(70 * s, 10 * s); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    c.set_source_rgba(0, 0, 0, 0.45); c.fill()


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
    cam = sq.CAMS[FRAMES[name]]
    if FRAMES[name] == "Q3":
        cam = (290, 700, 1.4)                                                    # v2: less tight: her hand, the case, his face
    WS, HS = W * scale, H * scale
    sq.V2[0] = True; sq.CASE[0] = True
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); sq.draw(c); c.restore()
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
        on5_hands.SOFIA_HANDS[0] = ("pinch", "quiet") if name == "4.3a" else ("quiet", "quiet")   # 4.3: the coin, pinched
        with on5_hands.scope("beat 04 " + name):
            people(k, c, name)
    finally:
        hands_v4.disable(); m5.PROP_V2[0] = False
    ob.grey_layer(fg, ob.CHAR_G)
    c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
    c.scale(scale, scale)
    ob.rain(c, seed=40 + list(FRAMES).index(name))
    if name == "4.1":
        import on3_animatic as an
        an._card(c, "One boss.")
    bg.write_to_png(out)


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
