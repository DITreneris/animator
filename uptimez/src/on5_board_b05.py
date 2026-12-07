"""OFFICE NOIR 5: THE RED THREAD, the cabaret's hall: the BLOCKING of the hardest beat (5.1, everyone in the room), and
the camera frames of the set (29 Nov, Tomas "pagrindinė salė, master scena, max effort").
5.1 (script v9): the wide. On the stage in the spot, the act: Pam (Pierrot) against the board, forks round her, the
robot (the fakir) waiting with the next one, APPROVE? on its screen; the patrons' heads to the stage; the booth:
Father, the Client, two glasses, Father's keys by his hand, a guard at each end, every head to the stage; Sofia in at
the entrance (the gown), her eyes on the booth; the red thread in under the door behind her.
Layers: the set's back (cabaret_on5.draw "back") greyed as the set; the people greyed as people (the red yarn and the
gold keys and hoops kept: mom_on5.ACCENTS5); the booth's table over them (the set's "front").
python3 on5_board_b05.py [outdir]  ->  on5_board_5.1_v1.png and the set's camera frames with the people at home."""
import math
import sys
import cairo
import cabaret_on5 as cb
import dh_cast as dc
import client_ob as co
import hands_v4
import hands_lr
import on5_hands
import mom_on5 as m5
import on5_board as ob
import pam_on5 as pm5
import sofia_on5 as sf
from kit import Ctx
from street_on3 import view

W, H = 540, 960


GLOVE_BLACK = (0.08, 0.08, 0.09)
GLOVE_GREY = (0.20, 0.20, 0.23)                           # arm test v2 winner (D, 2/2): dark satin, not grey (grey
                                                          # matched her skin: "a body of segments")
SOFIA_GREY = [False]


def _flags(on):
    sf.PEARLS[0] = False; sf.LIPS_DARK[0] = on; sf.GOWN5[0] = on; sf.HOOP_K[0] = 0.79 if on else 0.88
    pm5.V2[0] = on; pm5.V3[0] = on
    m5.GOLD_NOW[0] = (m5.GOLD5, m5.GOLD5_DARK, m5.GOLD5_HI) if on else (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI)
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 if on else m5.ACCENTS
    cb.LAMP_V2[0] = bool(on and REV30[0])                     # (REV30 frames only: earlier versions draw as before)
    g_ = bool(on and SOFIA_GREY[0])                           # Tomas 30 Nov (canon): Sofía's long gloves mid-grey, so her
    sf.GLOVE5 = GLOVE_GREY if g_ else GLOVE_BLACK             # hands read on the dark club (5.9: "a black blob, a clip")
    sf.GLOVE_SHADE[0] = (0.40, 0.40, 0.44) if g_ else (0.30, 0.30, 0.34)
    sf.ARM_TAPER[0] = g_
    m5.DON_ICON_V4[0] = g_                                    # (and the board's hub photo as Santa Don, 30 Nov)
    sf.ARM_W[0] = 1.3 if g_ else 1.0                          # (test v2: wider, the bare upper arm kept: the glove's edge)                                     # with it, her gloved arm as one tapered shape (30 Nov)


def thread_in(k):
    """The red thread: in under the entrance door, along the boards, BEHIND the booth (hidden there: the cold test read
    the bit over its back as "a red stick"), out on the floor past its right end toward the front (Mom follows)."""
    c = k.c
    x0, x1, top, seat = cb.BOOTH["x0"], cb.BOOTH["x1"], cb.BOOTH["top"], cb.BOOTH["seat"]
    c.save(); c.new_path(); c.rectangle(-200, -200, 1000, 1400)
    c.move_to(x0, 920); c.line_to(x0, top + 30); c.curve_to(x0 + 60, top - 16, x1 - 60, top - 16, x1, top + 30); c.line_to(x1 + 6, 920)
    c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    L = cb._plane_l()
    a = L.at(sum(cb.DOOR_C) / 2, 1.0)
    pts = [(a[0] + 2, a[1] - 1), (a[0] + 60, a[1] + 40), (a[0] + 40, a[1] + 120), (a[0] + 110, a[1] + 170),
           (a[0] + 330, a[1] + 210), (600, a[1] + 300)]
    m5.yarn(k, pts, 3.0)
    c.restore()


def act(k, c, approve=True):
    """Zone A: the board, Pam at it, the forks round her, the robot with the next fork."""
    x, feet, s = cb.HOME["pam"]
    pm5.board3(k, x, feet + 6, s)
    o = pm5.pierrot(k, x, feet, s, "board", "neutral")
    pm5.outline_forks3(k, o, x, feet, s)
    rx, rf, rs = cb.HOME["robot"]
    pm5.fakir(k, rx, rf, rs, (0.0, 0, 0, (-20, 0), (60, 40)), "approve" if approve else "eager", side=-1)
    return o


def booth_people(k, c):
    """Zone B: a guard at each end standing, the Client and Father seated behind the table (the table hides their legs)."""
    gx, gf, gs = cb.HOME["guard_l"]
    dc.guard(k, gx, gf, gs)
    cx, cf, cs = cb.HOME["client"]
    co.client(k, cx, cf, cs, "open", "plain", look=(1.0, -0.2), roll=False, badge=False)   # eyes hard to the stage
    fx, ff, fs = cb.HOME["father"]
    o = dc.father(k, fx, ff, fs, (-20, 30, 20, -30), "hard", (1.0, 0.0))
    return o


def guards(k):
    """The right guard stands at the booth's open end, in front (drawn over the set's front); the left one stands
    behind the banquette's left end (booth_people), clear of the Client."""
    gx, gf, gs = cb.HOME["guard_r"]
    dc.guard(k, gx, gf, gs, flip=True)


def shot(name, out, scale=2, cam="H1"):
    cam = cb.CAMS[cam] if isinstance(cam, str) else cam
    WS, HS = W * scale, H * scale
    _flags(True)
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        hands_v4.enable(phone="v4c")
        try:
            act(k, c)
            thread_in(k)
            sx, sfeet, ss = cb.HOME["sofia_in"]
            sf.sofia(k, sx + 30, sfeet - 30, ss, "n_walk", "knowing", (1, 0.5), gown=True)
            booth_people(k, c)
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.draw(c, layer="front")
        cx_, cy_, rx_, ry_ = cb.BOOTH["table"]
        cb.keys(k, cx_ + 56, cy_ - 10, 1.0)
        guards(k)
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint(); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        _flags(False)


# ---- v2 (the hall review, 29 Nov; Tomas: "H1 from behind, the faces in the reverse") ----------------------------------

def back_father(k, x, y, s=1.0, turn=0.25):
    """Father from behind, seated, the head over the banquette's crest: the grey hair slicked back in one piece (the
    comb's lines run down to the nape), his ears, the thick neck, the black shirt's collar, the velvet jacket's shoulders.
    turn: his head toward the stage (screen right +): the right ear shows less."""
    import dh_cast as dh
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    st_ = cb.st
    st_.poly(k, [(-62, 70), (-50, 40), (-20, 30), (20, 30), (50, 40), (62, 70), (66, 140), (-66, 140)], dh.VELVET_D, 2.2)   # shoulders
    c.set_source_rgba(*dh.VELVET_L, 0.8); c.set_line_width(2.4); c.move_to(0, 44); c.line_to(0, 140); c.stroke()            # the back seam
    st_.poly(k, [(-22, 20), (22, 20), (26, 44), (-26, 44)], dh.BLACK, 1.6)                                                   # the collar
    st_.poly(k, [(-20, -4), (20, -4), (22, 26), (-22, 26)], dh.SKIN_F, 1.8)                                                  # the neck
    for sx, sz in ((-1, 1.0), (1, 1.0 - turn)):
        c.save(); c.translate(sx * (42 - (turn * 8 if sx > 0 else -turn * 4)), -18); c.scale(7 * sz, 12)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*dh.SKIN_F); c.fill_preserve()
        c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    c.save(); c.translate(turn * 6, -30); c.scale(44, 46); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()                    # the head: all hair
    c.set_source_rgb(*dh.GREY_HAIR); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgba(*dh.GREY_HAIR_L, 0.95); c.set_line_width(2.2); c.set_line_cap(1)
    for dx in (-26, -13, 0, 13, 26):
        c.move_to(dx + turn * 6, -72); c.curve_to(dx * 1.05 + turn * 6, -50, dx * 1.08, -20, dx * 0.9, 6); c.stroke()
    c.set_line_cap(0)
    c.set_source_rgba(0.92, 0.88, 0.80, 0.55); c.set_line_width(3)                                                           # the spot's rim on him
    c.new_path(); c.arc(turn * 6, -30, 44, math.pi * 1.15, math.pi * 1.75); c.stroke()
    c.restore()


BACKS_RIG = [False]                      # v10: the men from behind built from their rigs (backs_on5)
LOST3Q = [False]                         # v3 (Tomas 30 Nov): the men's heads in lost profile (3/4 from behind)


CLUMPS_SLICK = [(36, -74, 28, -10, 1.6), (18, -78, 6, -4, 1.6), (-2, -78, -14, 2, 1.8), (-20, -72, -30, -4, 1.6), (6, -60, -2, -30, 1.2)]
CLUMPS_SWEPT = [(34, -72, 24, -14, 2.6), (14, -78, 2, -6, 3.0), (-6, -78, -18, -2, 3.0), (-24, -70, -34, -8, 2.6), (-36, -40, -30, 4, 2.2),
                (22, -40, 18, 2, 2.0)]


def _lost_head(k, sd, skin, hair, hair_l, rim=None, brow=(0.35, 0.33, 0.33), ear_x=30, up=0.0, temple=None, hair_d=None,
               clumps=CLUMPS_SLICK):
    """A head from behind, turned to side sd (-1 left, +1 right), to the stage (the lost profile): the hair over the back
    of the head; its hairline runs behind the near ear; in front of the ear a band of cheek, and past the head's round
    the face's edge: the jaw, the cheekbone, the nose's tip, the brow, a lash. The far ear hidden. up: the chin lifted
    (the face's edge drawn higher, the jaw's underside showing). Centre (0, -30), r 44x46: as back_father's head."""
    c = k.c
    hair_d = hair_d or tuple(v * 0.72 for v in hair)
    c.save(); c.translate(0, -10); c.rotate(-sd * up * LOST_ROT[0]); c.translate(0, 10)
    u = up * 10
    face = lambda: (c.new_path(), c.move_to(0, 14), c.line_to(sd * 18, 12),
                    c.curve_to(sd * 30, 12 - u * 0.4, sd * 40, 4 - u, sd * 46, -10 - u),                  # the jaw (its underside as the chin lifts)
                    c.curve_to(sd * 50, -16 - u, sd * 50, -20 - u, sd * 52, -24 - u),                     # the cheekbone
                    c.line_to(sd * 58, -30 - u), c.curve_to(sd * 59, -33 - u, sd * 56, -36 - u, sd * 52, -37 - u),   # the nose's tip
                    c.curve_to(sd * 53, -42 - u, sd * 54, -46 - u, sd * 51, -50 - u),                     # the brow
                    c.curve_to(sd * 46, -64 - u * 0.5, sd * 24, -76, 0, -76), c.close_path())
    face(); c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.stroke()
    c.save(); c.translate(0, -u)
    c.set_source_rgb(*brow); c.set_line_width(3.4); c.set_line_cap(1)
    c.new_path(); c.move_to(sd * 40, -48); c.curve_to(sd * 45, -51, sd * 49, -51, sd * 52, -48); c.stroke()
    c.set_source_rgb(*cb.INK); c.set_line_width(1.8)
    c.new_path(); c.move_to(sd * 47, -40); c.line_to(sd * 53, -42); c.stroke()                                 # the eye's corner, a lash
    c.set_source_rgba(0.55, 0.38, 0.32, 0.45); c.set_line_width(2.0)
    c.new_path(); c.move_to(sd * 42, -28); c.curve_to(sd * 46, -24, sd * 47, -18, sd * 44, -12); c.stroke()    # the cheek's shade
    c.set_line_cap(0); c.restore()
    hairp = lambda: (c.new_path(), c.move_to(sd * 16, 8), c.curve_to(sd * 20, -4, sd * 20, -12, sd * 22, -18),   # the nape, behind the ear
                     c.curve_to(sd * 22, -32, sd * 28, -40, sd * 36, -44),                                     # over the ear to the sideburn
                     c.curve_to(sd * 40, -50 - u * 0.6, sd * 44, -56 - u, sd * 48, -60 - u),                   # the temple, to the front
                     c.curve_to(sd * 44, -72 - u * 0.5, sd * 26, -80, 0, -80),                                 # the hairline over the brow
                     c.curve_to(-sd * 30, -80, -sd * 46, -56, -sd * 44, -28), c.curve_to(-sd * 42, -6, -sd * 30, 8, -sd * 14, 10),
                     c.curve_to(-sd * 4, 12, sd * 8, 12, sd * 16, 8), c.close_path())
    hairp(); c.set_source_rgb(*hair_d); c.fill()                                                                # three tones: the shadow,
    c.save(); hairp(); c.clip()
    c.save(); c.translate(sd * 5, -5); hairp(); c.set_source_rgb(*hair); c.fill(); c.restore()                  # the base (to the light),
    c.set_source_rgb(*hair_l); c.set_line_width(1.0)                                                             # the light: a sheen patch
    c.new_path(); c.move_to(-sd * 22, -70); c.curve_to(-sd * 4, -78, sd * 16, -74, sd * 26, -62)
    c.curve_to(sd * 10, -66, -sd * 6, -66, -sd * 22, -58); c.close_path(); c.fill()
    c.set_line_cap(1)
    for (x0, y0, x1, y1, w_) in clumps:                                                                          # the clumps, swept back
        c.set_source_rgb(*hair_d); c.set_line_width(w_)
        c.new_path(); c.move_to(sd * x0, y0); c.curve_to(sd * (x0 + x1) * 0.5 + sd * 6, (y0 + y1) * 0.5, sd * x1, y1 - 8, sd * x1, y1); c.stroke()
    c.set_line_cap(0); c.restore()
    hairp(); c.set_source_rgb(*cb.INK); c.set_line_width(2.4); c.stroke()
    if temple:                                                                                                  # grey at the temple
        c.set_source_rgb(*temple); c.set_line_width(4.0); c.set_line_cap(1)
        c.new_path(); c.move_to(sd * 24, -30); c.curve_to(sd * 28, -40, sd * 34, -44, sd * 40, -50); c.stroke(); c.set_line_cap(0)
    c.save(); c.translate(sd * ear_x, -22); c.scale(8, 13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()          # the near ear
    c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.7); c.stroke()
    c.set_source_rgba(0.45, 0.30, 0.25, 0.7); c.set_line_width(1.4)
    c.new_path(); c.save(); c.translate(sd * ear_x, -22); c.scale(sd, 1); c.arc(0, 0, 5, -1.2, 1.9); c.restore(); c.stroke()
    if rim:                                                                                                     # the stage's rim on the hair
        c.save(); hairp(); c.clip()
        c.set_source_rgba(*rim, 0.65); c.set_line_width(4); c.new_path()
        c.arc(0, -30, 46, math.pi * 1.2, math.pi * 1.8); c.stroke(); c.restore()
    c.restore()


LOST_UP = [0.8]
LOST_ROT = [0.6]                         # the head's tilt per unit of up (0.35: v9 sheet; more: the face points up)                         # how far up their faces turn (the stage is above them in the frame)


def _torso3(k, jacket, jacket_d, collar, shirt, skin, w=88, sd=1):
    """A seated man's back, v9b (cold test: "a head on a rectangle collar, no shoulders"): a broad back sloping from
    the neck (the trapezius), the shoulders' round with the sleeves' seams, the jacket's collar standing round the neck
    and the shirt's collar a curved band above it; the neck with the skull's shadow; the arms' bulk at the sides."""
    c = k.c
    st_ = cb.st
    body = lambda: (c.new_path(), c.move_to(-w, 150), c.line_to(-w + 2, 70), c.curve_to(-w + 4, 46, -w + 20, 36, -46, 32),
                    c.curve_to(-30, 26, -24, 16, -20, 8), c.line_to(20, 8), c.curve_to(24, 16, 30, 26, 46, 32),
                    c.curve_to(w - 20, 36, w - 4, 46, w - 2, 70), c.line_to(w, 150), c.close_path())
    c.save(); body(); c.set_source_rgb(*jacket_d); c.fill_preserve(); c.clip()
    c.save(); c.translate(sd * -5, -4); body(); c.set_source_rgb(*jacket); c.fill(); c.restore()
    c.set_source_rgb(*jacket_d); c.set_line_width(1.6)                                                          # the sleeves' seams
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * (w - 22), 40); c.curve_to(sx * (w - 30), 70, sx * (w - 30), 110, sx * (w - 24), 150); c.stroke()
    c.set_source_rgba(*jacket_d, 0.9); c.set_line_width(1.4)                                                    # the centre seam, a fold
    c.new_path(); c.move_to(0, 46); c.line_to(0, 150); c.stroke()
    c.new_path(); c.move_to(-sd * 30, 70); c.curve_to(-sd * 22, 90, -sd * 26, 110, -sd * 20, 130); c.stroke()
    c.restore()
    body(); c.set_source_rgb(*cb.INK); c.set_line_width(2.4); c.stroke()
    neck = lambda: (c.new_path(), c.move_to(-20, 8), c.curve_to(-22, -6, -20, -14, -18, -20), c.line_to(18, -20),
                    c.curve_to(20, -14, 22, -6, 20, 8), c.close_path())
    neck(); c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    c.set_source_rgba(0.35, 0.22, 0.18, 0.35); c.new_path(); c.rectangle(-19, -20, 38, 10); c.fill()            # the skull's shadow on it
    band = lambda: (c.new_path(), c.move_to(-24, 18), c.curve_to(-22, 4, 22, 4, 24, 18), c.line_to(22, 24),
                    c.curve_to(14, 14, -14, 14, -22, 24), c.close_path())
    band(); c.set_source_rgb(*shirt); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    jc = lambda: (c.new_path(), c.move_to(-34, 32), c.curve_to(-30, 16, -26, 14, -22, 20), c.curve_to(-12, 14, 12, 14, 22, 20),
                  c.curve_to(26, 14, 30, 16, 34, 32), c.curve_to(14, 26, -14, 26, -34, 32), c.close_path())
    jc(); c.set_source_rgb(*collar); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()


MEN_UP = [36]                            # v9b: the men sit higher over the banquette's crest (their shoulders show)


def back_father3(k, x, y, s=1.0, sd=-1):
    """Father from behind, his head turned to the stage (lost profile): velvet shoulders, black collar, the thick neck,
    the grey hair slicked back; past it his cheek, brow and nose."""
    import dh_cast as dh
    c = k.c
    c.save(); c.translate(x, y - MEN_UP[0] * s); c.scale(s, s)
    _torso3(k, dh.VELVET, dh.VELVET_D, dh.VELVET_D, dh.BLACK, dh.SKIN_F, w=84, sd=sd)
    c.save(); c.scale(0.92, 0.92)
    _lost_head(k, sd, dh.SKIN_F, dh.GREY_HAIR, dh.GREY_HAIR_L, rim=(0.92, 0.88, 0.80), brow=(0.48, 0.48, 0.50), up=LOST_UP[0],
               hair_d=(0.46, 0.46, 0.48), clumps=CLUMPS_SLICK)
    c.restore()
    c.restore()


def back_client3(k, x, y, s=1.0, sd=1):
    """The Client from behind, turned to the stage (lost profile): the olive jacket, the white collar, the neck, dark
    hair swept back with grey at the temple; past it his stubbled jaw, cheek, brow and nose."""
    import client_ob as cl
    v = cl.LOOKS["B"]
    c = k.c
    c.save(); c.translate(x, y - MEN_UP[0] * s); c.scale(s, s)
    _torso3(k, v["jacket"], v["dark"], v["collar"], cl.SHIRT, cl.SKIN, w=94, sd=sd)
    c.save(); c.scale(0.98, 0.96)
    _lost_head(k, sd, cl.SKIN, cl.HAIR, (0.42, 0.34, 0.27), rim=(0.92, 0.88, 0.80), brow=(0.20, 0.15, 0.12), up=LOST_UP[0],
               temple=cl.GREY, hair_d=(0.14, 0.10, 0.08), clumps=CLUMPS_SWEPT)
    u = LOST_UP[0] * 10
    c.save(); c.translate(0, -10); c.rotate(-sd * LOST_UP[0] * LOST_ROT[0]); c.translate(0, 10)
    c.set_source_rgba(0.30, 0.24, 0.20, 0.6)                                                                    # stubble on the jaw
    for (px, py) in ((40, -2), (34, 4), (28, 8), (44, -8), (24, 10), (38, -10), (31, 0)):
        c.new_path(); c.arc(sd * px, py - u * (px - 20) / 26.0, 1.0, 0, 2 * math.pi); c.fill()
    c.restore(); c.restore()
    c.restore()


def back_client(k, x, y, s=1.0, turn=0.15):
    """The Client from behind (his canon look B, grey temples): dark hair swept back, grey at the sides, his ears,
    the thick neck, the white shirt's collar, the olive field jacket."""
    import client_ob as cl
    v = cl.LOOKS["B"]
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    st_ = cb.st
    st_.poly(k, [(-72, 74), (-60, 40), (-26, 30), (26, 30), (60, 40), (72, 74), (78, 150), (-78, 150)], v["dark"], 2.2)
    st_.poly(k, [(-30, 20), (30, 20), (34, 44), (-34, 44)], cl.SHIRT, 1.6)
    st_.poly(k, [(-28, -6), (28, -6), (30, 26), (-30, 26)], cl.SKIN, 1.8)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 47, -18); c.scale(5.5 * (1 - turn if sx > 0 else 1), 10)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*cl.SKIN); c.fill_preserve()
        c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    c.save(); c.translate(turn * 6, -28); c.scale(48, 48); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*cl.HAIR); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(*cl.GREY); c.set_line_width(3); c.set_line_cap(1)                     # grey at the temples (thin: plates read as headphones)
    for sx in (-1, 1):
        c.move_to(sx * 44, -8); c.curve_to(sx * 46, -20, sx * 44, -32, sx * 40, -40); c.stroke()
    c.set_line_cap(0)
    c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(2.4); c.set_line_cap(1)
    for dx in (-18, 0, 18):
        c.move_to(dx, -72); c.curve_to(dx, -50, dx * 1.1, -30, dx * 0.9, -8); c.stroke()
    c.set_line_cap(0)
    c.restore()


def forks2(k, o, s, clear=False, v3=False, v8=False, v10=False):
    """v2 (the review: "fewer, bigger, by her face and hands"): four forks, bigger, two framing her face, one by each
    hand, each clear of her outline."""
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    near = (rx + 96 * s, ry + 150 * s) if clear else (rx + 44 * s, ry - 30 * s)
    if v8:                                     # v8: her right arm is out to the side now; that fork stays on the board
        near = (hx + NEAR8[0][0] * s, hy + NEAR8[0][1] * s)   # clear (5.3 audit): not into the catching hand
    pts = [(hx - 215 * s, hy - (120 if clear else 30) * s), (hx + 84 * s, hy - 70 * s), (lx - 180 * s, ly + 10 * s), near]
    if v3:                                     # v3 (review 30 Nov): the fork by her face read as a robot hand in the close-up
        del pts[1]
    if v10:                                    # v10 (review 30 Nov, "grėsmė: dalinis FAIL"): every fork aimed at her, the
        for ref, dx_, dy_, ang in FORKS10:     # tines a measured hair from her outline (on5_gate53 GAP), the handle out
            bx, by = (hx, hy) if ref == "head" else (lx, ly)
            pm5.fork_stuck3(k, bx + dx_ * s, by + dy_ * s, s * 1.9, ang)
        return
    for (fx, fy) in pts:
        pm5.fork_stuck3(k, fx, fy, s * 1.9)


def act2(k, c):
    x, feet, s = cb.HOME["pam"]
    pm5.board3(k, x, feet + 6, s, top=470)
    o = pm5.pierrot(k, x, feet, s, "board", "neutral")
    forks2(k, o, s)
    rx, rf, rs = cb.HOME["robot"]
    pm5.fakir(k, rx, rf, rs, (0.0, 0, 0, (-20, 0), (60, 40)), "approve", side=-1)
    return o


def thread_in2(k):
    """v2d: the thread: a clear run over the entrance's threshold, then along the floor toward us, in the gap between the
    left guard and the banquette, under the banquette (hidden), out past its right end, up the floor outside the right
    guard to the leg of Mom's empty table. Slack, on the boards, never across anyone's legs."""
    L = cb._plane_l()
    a = L.at(sum(cb.DOOR_C2) / 2, 1.0)
    mx, my = cb.MOM_TABLE2
    pts = [(a[0] + 2, a[1] - 1), (a[0] + 24, a[1] + 18), (a[0] + 60, a[1] + 30), (a[0] + 110, a[1] + 34),
           (a[0] + 170, a[1] + 30), (a[0] + 220, a[1] + 16), (mx - 30, my + 44), (mx + 2, my + 38)]
    # v2g: two fixed anchors, the entrance's threshold and the leg of Mom's table, as in R1; on the stage side of the
    # booth, past the table's far side
    m5.yarn(k, pts, 3.4)


def rev_thread_start():
    L = cb._plane_l()
    a = L.at(sum(cb.DOOR_C) / 2, 1.0)
    return (540 - a[0], a[1])


def spot(surf, scale, x, y, r0, r1, dark=0.45, box=None):
    """The hierarchy (the review): the spot is hardest on Pam; the stage falls off from her (the robot's belly darker)."""
    c = cairo.Context(surf); c.scale(scale, scale)
    if box:
        c.rectangle(*box); c.clip()
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, dark)
    c.set_source(g); c.paint()


HOME2 = dict(father=(306, 732, 0.86), client=(196, 738, 0.82), guard_l=(30, 800, 0.54), guard_r=(436, 796, 0.54),
             sofia_in=(112, 604, 0.38))


def shot2(name, out, scale=2, cam="H1", sofia="door"):
    """5.1 v2: H1 from behind the booth: Father and the Client are backs against the stage (their faces in the reverse,
    R1); the guards at the booth's ends; Sofia at the entrance, hip5; the act in the spot."""
    cam = cb.CAMS[cam] if isinstance(cam, str) else cam
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True; sf.GLOVE_HAND[0] = True
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]     # v2c: the robot's blue kept (Tomas)
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            o = act2(k, c)
            # v2d (Tomas): the guards by the side walls at the booth's depth, full height, faces to the hall: clear of the
            # banquette (behind it they read as seated patrons, three times), so we see their shoes on the floor
            if sofia == "door":
                sx, sfeet, ss = HOME2["sofia_in"]
                sf.sofia(k, sx, sfeet, ss, "low", "knowing", (1, 0.5), gown=True, lean=0.04)
            for gk, fl in (("guard_l", False), ("guard_r", True)):                # nearer than her: drawn after
                gx, gf, gs = HOME2[gk]
                guard_clasp(k, gx, gf, gs, flip=fl)
            thread_in2(k)
          on5_hands.check("H1 " + name, 8 if sofia == "door" else 6)          # Pam palm x2 (+ Sofia's gloves, quiet x2)
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        hx, hy = o["head"]
        cy0 = cam[1] - 480                                                       # world -> screen (z 1)
        spot(bg, scale, hx, hy + 30 - cy0, 50, 190, 0.5, (100, 110 - cy0 - 40, 340, 400))   # the stage only
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        fx, fy, fs = HOME2["father"]; back_father(k, fx, fy, fs)
        cx_, cy_, cs_ = HOME2["client"]; back_client(k, cx_, cy_, cs_)
        # v2j: the keys and the glasses lie on the table behind the heads here (where R puts them, mirrored)
        if sofia == "booth":                                                       # 5.5: from behind, the order is Sofia - Client - Father
            back_sofia(k, 126, 700, 0.66, body=False)
        cb.NO_VIG[0] = True
        try:
            cb.draw(c, layer="front")
        finally:
            cb.NO_VIG[0] = False
        # (v2b: no keys in H1: they are on the table, which H1 cannot see; the cold test saw them "move")
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        c.scale(scale, scale); view(c, *cam); cb.vignette(c)                     # after the grey pass: the accents stay coloured
        bg.write_to_png(out)
        return o
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False


# Sofia's hair silhouette, measured off her rig (sofia_on5.sofia, s=1, arms up, hoops off), relative to her head's
# centre: the left edge, row by row (the right is its mirror). The back view must be the SAME model as the front (Tomas).
SOFIA_HAIR_L = [(-11, -64), (-29, -58), (-39, -52), (-46, -46), (-50, -40), (-53, -34), (-56, -28), (-62, -22), (-62, -13), (-63, -4), (-63, 5), (-64, 14), (-64, 20), (-65, 29), (-65, 38), (-66, 47), (-66, 56), (-69, 59), (-70, 68), (-71, 77), (-71, 83), (-70, 92), (-69, 101), (-68, 110), (-68, 116), (-67, 125), (-66, 134), (-66, 137), (-63, 140), (-58, 143), (-53, 146), (-48, 149)]


def back_sofia(k, hx, hy, s=1.0, body=True):
    """Sofia from behind, from her rig's own hair (SOFIA_HAIR_L): the crown, the long hair falling down her back to
    the waist (flat, slightly scalloped ends, as the rig's back layer), its darker under-layer, the hoops hidden
    behind it but for their outer edge (as the model puts them); below, the gown's back and the gloved hands."""
    import sofia_v4 as sv_
    import sofia_mf as sm_
    import mom_on5 as m5_
    G = m5_.GOLD_NOW[0][0]
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    if body:
        cb.st.poly(k, [(-30, 140), (30, 140), (46, 160), (-46, 160)], (0.08, 0.08, 0.09), 1.8)        # the gown's waist below
    R = sm_.HOOP_R * HOOP_K_NOW()
    for sx in (-1, 1):                                                                         # the hoops, behind the hair
        c.new_path(); c.arc(sx * 53, 24 + R, R, 0, 2 * math.pi); c.set_source_rgb(*cb.INK); c.set_line_width(9); c.stroke()
        c.new_path(); c.arc(sx * 53, 24 + R, R, 0, 2 * math.pi); c.set_source_rgb(*G); c.set_line_width(6); c.stroke()
    L = SOFIA_HAIR_L
    pts = L + [(-x, y) for (x, y) in reversed(L)]
    bottom = [(48, 149), (30, 150), (18, 146), (0, 147), (-18, 146), (-30, 150), (-48, 149)]       # the scalloped ends
    poly = pts[:len(L)] + bottom + pts[len(L):]
    c.new_path(); c.move_to(*poly[0])
    for q in poly[1:]:
        c.line_to(*q)
    c.close_path()
    c.set_source_rgb(*sv_.HAIR); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.stroke()
    c.save(); c.new_path(); c.move_to(*poly[0])
    for q in poly[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    c.set_source_rgb(*sv_.HAIR_SHADE)                                                          # the under-layer, at the sides and ends
    c.new_path(); c.move_to(-72, 40); c.curve_to(-50, 80, -44, 120, -40, 152); c.line_to(-80, 152); c.close_path(); c.fill()
    c.new_path(); c.move_to(72, 40); c.curve_to(50, 80, 44, 120, 40, 152); c.line_to(80, 152); c.close_path(); c.fill()
    c.set_source_rgb(*sv_.HAIR_SHINE); c.set_line_width(4.5); c.set_line_cap(1)                 # the crown's shine, as in front
    c.new_path(); c.arc(0, -10, 46, math.pi * 1.2, math.pi * 1.62); c.stroke()
    c.set_source_rgba(0.80, 0.66, 0.34, 0.9); c.set_line_width(1.8)                            # strands down the back
    for dx in (-36, -18, 0, 18, 36):
        c.move_to(dx * 0.7, -30); c.curve_to(dx * 0.9, 20, dx * 1.0, 80, dx * 1.0, 140); c.stroke()
    c.restore()
    if body:
        for sx in (-1, 1):                                                                       # the gloved hands, at her sides
            c.new_path(); c.arc(sx * 64, 156, 9, 0, 2 * math.pi); c.set_source_rgb(0.08, 0.08, 0.09); c.fill_preserve()
            c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    c.restore()


def HOOP_K_NOW():
    return sf.HOOP_K[0]


def guard_clasp(k, x, feet, s, flip=False):
    """The guard, hands clasped at the belt (the episode's row `clasp`, 29 Nov: silhouette rounds 1-2 split; the drawn
    pose at 270 px, 2/2 "a bodyguard, hands clasped low at the belt, not crossed arms"): one `fist`, the other `palm`
    over it, the canon's hands (dh_cast's hooks), the elbows out."""
    import client_ob as co_
    ik = dc.ik
    pose = ik(-co_.SH[0], co_.BT + 26, -12, co_.HIP - 26, co_.LN1, co_.LN2, -1) + ik(co_.SH[0], co_.BT + 26, 10, co_.HIP - 30, co_.LN1, co_.LN2, 1)
    dc.ARM_FRONT[0] = 1; dc.FRONT_HAND[0] = "palm"; dc.BACK_HAND[0] = "fist"; dc.FRONT_HAND_S[0] = 1.15
    try:
        return dc.guard(k, x, feet, s, pose=pose, flip=flip)
    finally:
        dc.ARM_FRONT[0] = None; dc.FRONT_HAND[0] = None; dc.BACK_HAND[0] = None; dc.FRONT_HAND_S[0] = 1.0


def back_sofia_stand(k, x, feet, s=1.0):
    """Sofia standing, from behind (R1 at 5.1: she faces the booth, so from the stage we see her back): the bust of
    back_sofia over the long black gown to the floor."""
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    cb.st.poly(k, [(-32, -132), (32, -132), (66, -2), (-66, -2)], (0.08, 0.08, 0.09), 2.0)       # the gown, as the rig's
    c.set_source_rgba(0.35, 0.35, 0.40, 0.8); c.set_line_width(2)
    for dx in (-16, 0, 16):
        c.move_to(dx, -128); c.line_to(dx * 1.6, -6); c.stroke()
    c.restore()
    back_sofia(k, x, feet - 272 * s, s)


def back_guard_full(k, x, feet, s=1.0, flip=False):
    """A guard standing, from behind (H1 v2: the script, 5.1: "every head to the stage, the guards' too"): the black
    suit's back, the trousers, the shoes; the head as back_guard's. Canon height: the head 372 units over the feet."""
    import dh_cast as dh
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    st_ = cb.st
    for sx in (-1, 1):
        st_.poly(k, [(sx * 6, -170), (sx * 50, -170), (sx * 46, -8), (sx * 14, -8)], dh.BLACK, 2.0)
        c.save(); c.translate(sx * 30, -6); c.scale(24, 8); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.05, 0.05, 0.06); c.fill()
    c.restore()
    back_guard(k, x, feet - 336 * s, s * 0.90, flip=flip, torso=150)


def back_guard(k, x, y, s=1.0, flip=False, torso=300):
    """A guard from behind (the reverse: they stand at the booth's ends facing the hall, so their backs are to the
    stage): the black suit's broad back, a short dark crop, the ears, the earpiece's coiled wire to the collar."""
    import dh_cast as dh
    c = k.c
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    st_ = cb.st
    if torso < 300:                                                                       # full figure: the arms hang
        for sx in (-1, 1):
            st_.poly(k, [(sx * 96, 50), (sx * 126, 80), (sx * 122, torso + 40), (sx * 96, torso + 44), (sx * 90, 110)], dh.BLACK, 2.0)
            c.save(); c.translate(sx * 110, torso + 50); c.scale(13, 15); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(0.86, 0.66, 0.54); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.4); c.stroke()
    st_.poly(k, [(-120, 110), (-104, 50), (-34, 24), (34, 24), (104, 50), (120, 110), (130 - (300 - torso) * 0.3, torso),
                 (-130 + (300 - torso) * 0.3, torso)], dh.BLACK, 2.4)
    c.set_source_rgba(*dh.BLACK_L, 0.9); c.set_line_width(2.2); c.move_to(0, 40); c.line_to(0, torso); c.stroke()
    c.set_source_rgba(0.95, 0.85, 0.65, 0.45); c.set_line_width(3)                                         # the lamp's rim on the shoulders
    c.new_path(); c.move_to(-112, 60); c.curve_to(-80, 36, -40, 28, -30, 28); c.stroke()
    c.new_path(); c.move_to(112, 60); c.curve_to(80, 36, 40, 28, 30, 28); c.stroke()
    st_.poly(k, [(-26, 18), (26, 18), (30, 30), (-30, 30)], (0.72, 0.72, 0.72), 1.2)                     # the shirt's collar
    st_.poly(k, [(-28, -10), (28, -10), (28, 22), (-28, 22)], (0.86, 0.66, 0.54), 1.8)                   # the neck
    for sx in (-1, 1):
        c.save(); c.translate(sx * 46, -26); c.scale(8, 13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.86, 0.66, 0.54); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    c.save(); c.translate(0, -36); c.scale(42, 44); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.22, 0.19, 0.17); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(0.86, 0.86, 0.88); c.set_line_width(1.6)                                           # the earpiece's coil
    for i in range(7):
        c.new_path(); c.arc(-50 + (i % 2) * 2, -14 + i * 6, 3, 0, 2 * math.pi); c.stroke()
    c.set_source_rgba(0.95, 0.85, 0.65, 0.5); c.set_line_width(3)                                         # the lamp's rim on him
    c.new_path(); c.arc(0, -36, 44, math.pi * 1.2, math.pi * 1.8); c.stroke()
    c.restore()


def rev_shot(out, scale=2, cam="R1", sofia="booth"):
    cb.PANEL[0] = True
    try:
        return _rev_shot(out, scale, cam, sofia)
    finally:
        cb.PANEL[0] = False


def _rev_shot(out, scale=2, cam="R1", sofia="booth"):
    """The reverse (R1-R3): the booth frontal. Father and the Client with their eyes to the stage (past our left and
    right shoulders), the keys by Father's hand; the guards' backs framing; Sofia at the entrance."""
    cam = cb.R_CAMS[cam]
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True; sf.GLOVE_HAND[0] = True
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]     # v2c: the robot's blue kept (Tomas)
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False                         # one hand per wrist (its ring: a job of 5.8)
            try:
                fo = dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "hard", (0.35, -0.35))
            finally:
                dc.RING_ON[0] = ring
            cx_, cs_ = cb.R_HOME["client"]
            co.client(k, cx_, 615, cs_, "open", "suspicious", look=(-0.4, -0.35), roll=False, badge=False)
            if sofia == "booth":
                sx, sfeet, ss = cb.R_HOME["sofia_booth"]
                sf.sofia(k, sx, sfeet, ss, "low", "knowing", (-0.6, -0.3), gown=True)
          on5_hands.check("R " + str(cam), 4 if sofia == "booth" else 2,       # Father quiet x2 (+ Sofia's gloves x2);
                          [2, 2, 2] if sofia == "booth" else [2, 2])           # the Client's own rig hands are logged too
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        cb.keys(k, fo["hands"][1][0] - 6, 552, 1.0)                             # by Father's hand, on his side
        hands_v4.enable(phone="v4c")
        try:
            if False:
                sx, sfeet, ss = cb.R_HOME["sofia_door"]
                sf.sofia(k, sx, sfeet, ss, "hip5", "knowing", (-1, 0.3), gown=True)
        finally:
            hands_v4.disable()
        if cam == cb.R_CAMS["R1"]:                                              # v2c: not in the closer two-shots (a cut guard
            for gk, fl in (("guard_l", True), ("guard_r", False)):                   # at her shoulder read as a hand grabbing her) (v2j: the coils mirrored)
                gx, gf, gs = cb.R_HOME[gk]; back_guard_full(k, gx, gf, 0.56, flip=fl)  # v2h: their backs, standing taller than the seated
        t0 = rev_thread_start()
        m5.yarn(k, [(t0[0] + 2, t0[1]), (t0[0] - 14, t0[1] + 16), (440, 700), (420, 708), (404, 694), (350, 710), (280, 700), (210, 716), (140, 740), (100, 810), (66, 900), (62, 936)], 3.4)
        if sofia == "door":                                                     # v2i: nearer us than the booth, her BACK to us
            back_sofia_stand(k, 418, 790, 0.50)                                    # (she faces the booth), just in from the door
        if cam == cb.R_CAMS["R1"]:
            cb.rev_patrons(k)                                                      # v2h: the patrons, near us, between booth and stage
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False


ZONES = [("A", "THE STAGE: the act", (270, 300)), ("B", "THE BOOTH: Father, the Client, guards", (170, 700)),
         ("C", "THE ENTRANCE", (38, 470)), ("D", "THE CLOAKROOM", (500, 440)), ("E", "MOM'S TABLE", (424, 650)),
         ("F", "THE PATRONS", (290, 540)), ("G", "THE CHAIR (6.4)", (230, 830))]


def set_sheet(out):
    """Sheet 1: the clean set (colour, the dream) and its zones with the people's home marks."""
    def lab(c, t, x, y, size=16, bold=True, rgb=(0.1, 0.1, 0.1)):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*rgb)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)
    a = cb.frame("H1", 1)
    b = cb.frame("H1", 1); ob.grey_layer(b, ob.SET_G, ob.SET_FLOOR, [])
    z = cb.frame("H1", 1); ob.grey_layer(z, ob.SET_G, ob.SET_FLOOR, [])
    cz = cairo.Context(z)
    cz.set_source_rgba(0, 0, 0, 0.35); cz.paint()
    for (key, name, (x, y)) in ZONES:
        cz.set_source_rgba(1, 0.85, 0.2, 0.95); cz.arc(x, y, 15, 0, 2 * math.pi); cz.fill()
        cz.select_font_face("Inter", 0, 1); cz.set_font_size(18); cz.set_source_rgb(0, 0, 0)
        e = cz.text_extents(key); cz.move_to(x - e.x_advance / 2 - e.x_bearing, y + 6); cz.show_text(key)
        cz.set_font_size(11); cz.set_source_rgb(1, 1, 1)
        e = cz.text_extents(name); tx = min(max(x - e.x_advance / 2, 4), 536 - e.x_advance); cz.move_to(tx, y + 30); cz.show_text(name)
    for who, (x, f, sc) in cb.HOME.items():
        cz.set_source_rgba(0.4, 0.9, 1.0, 0.95); cz.arc(x, f, 5, 0, 2 * math.pi); cz.fill()
        cz.set_font_size(10); cz.set_source_rgb(0.6, 0.95, 1.0); cz.move_to(x + 7, f + 4); cz.show_text(who)
    W2, H2 = 3 * 540 + 80, 960 + 140
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W2, H2); c = cairo.Context(S)
    c.set_source_rgb(0.95, 0.93, 0.88); c.paint()
    lab(c, "THE CABARET'S HALL  -  the clean set v1 (29 Nov): zones, depth, light, home marks", W2 / 2, 40, 26)
    lab(c, "one key light (the stage spot, from the flies), the booth lamp, the small lamps; no red, no gold in the set",
        W2 / 2, 70, 14, False)
    for i, (srf, t) in enumerate(((a, "H1 in colour (for the grade)"), (b, "H1 in the dream"), (z, "zones A-G, home marks"))):
        c.set_source_surface(srf, 20 + i * 560, 100); c.paint(); lab(c, t, 20 + i * 560 + 270, 1090, 15)
    S.write_to_png(out)


PLAN = {   # top-down: x across the room 0..400, y from the stage (0) to the front (500)
    "stage": (60, 0, 340, 90), "booth": (0, 340, 220, 440), "mom": (330, 330), "chair": (180, 500),
    "tables": [(110, 220), (200, 250), (290, 210)], "door_c": (0, 200, 0, 270), "door_d": (400, 180, 400, 250),
    "pam": (170, 40), "robot": (260, 50), "father": (120, 400), "client": (60, 400), "guards": [(-10, 420), (240, 420)],
}
SETUPS = [("H1", (200, 560), -90, 50, "wide: 5.1, 6.4"), ("H2", (250, 500), -140, 35, "booth from behind Sofia: 5.2"),
          ("H3", (200, 260), -90, 30, "the stage: 5.3, 6.1"), ("H4", (130, 520), -95, 22, "booth table, low: 5.4, 5.8"),
          ("H5", (190, 510), -125, 28, "Client and Sofia: 5.5, 5.6"), ("H6", (250, 250), -10, 26, "cloakroom door: 5.10, 6.1"),
          ("H7", (230, 520), -110, 20, "the lamp, the chair: 6.6")]
SHOTS = [("5.1", "H1", "A B C", "wide"), ("5.2", "H2", "B", "medium"), ("5.3", "H3", "A", "medium"), ("5.4", "H4", "B E", "low"),
         ("5.5", "H5", "B", "two"), ("5.6", "H5", "B", "two"), ("5.7", "H2", "B", "medium"), ("5.8", "H4", "B", "insert"),
         ("5.9", "H5", "B", "medium"), ("5.10", "H6", "D", "medium"), ("6.1", "H6/H3", "D A", "medium"), ("6.2", "H2", "B", "medium"),
         ("6.3", "H5", "B", "two"), ("6.4", "H1", "G B", "wide"), ("6.5", "H7", "G", "medium"), ("6.6", "H7", "G", "frame M"),
         ("6.7", "H5", "G B", "two")]


def plan_sheet(out, title="THE CABARET'S HALL  -  top-down plan and camera setups (v1, 29 Nov)",
               footer="Every zone is visited: A (5.1, 5.3, 6.1), B (most), C (5.1), D (5.10, 6.1), E (5.4, 5.7), F (5.1, 6.4), G (6.4-6.7)"):
    """Sheet 2: the top-down plan (zones, marks, the seven camera setups) and the shot table."""
    W2, H2 = 1700, 1100
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W2, H2); c = cairo.Context(S)
    c.set_source_rgb(0.95, 0.93, 0.88); c.paint()

    def lab(t, x, y, size=15, bold=False, rgb=(0.1, 0.1, 0.1)):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*rgb)
        c.move_to(x, y); c.show_text(t)
    lab(title, 40, 50, 26, True)
    ox, oy, k_ = 80, 120, 1.7
    T = lambda x, y: (ox + x * k_, oy + y * k_)
    c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(3); c.rectangle(*T(0, 0), 400 * k_, 600 * k_); c.stroke()
    sx0, sy0, sx1, sy1 = PLAN["stage"]
    c.set_source_rgb(0.55, 0.45, 0.35); c.rectangle(*T(sx0, sy0), (sx1 - sx0) * k_, (sy1 - sy0) * k_); c.fill()
    lab("A  STAGE (the act; the spot from the flies)", T(sx0 + 6, 20)[0], T(0, 20)[1], 14, True, (1, 1, 1))
    bx0, by0, bx1, by1 = PLAN["booth"]
    c.set_source_rgb(0.45, 0.45, 0.50); c.rectangle(*T(bx0, by0), (bx1 - bx0) * k_, (by1 - by0) * k_); c.fill()
    lab("B  BOOTH", T(bx0 + 10, by0 + 70)[0], T(0, by0 + 70)[1], 14, True, (1, 1, 1))
    for (x, y) in PLAN["tables"]:
        c.set_source_rgb(0.35, 0.35, 0.38); c.arc(*T(x, y), 16 * k_, 0, 2 * math.pi); c.fill()
    lab("F  PATRONS", *T(PLAN["tables"][1][0] - 50, PLAN["tables"][1][1] + 50), 13, True)
    c.set_source_rgb(0.35, 0.35, 0.38); c.arc(*T(*PLAN["mom"]), 18 * k_, 0, 2 * math.pi); c.fill(); lab("E  MOM'S TABLE", *T(PLAN["mom"][0] - 40, PLAN["mom"][1] + 45), 13, True)
    c.set_source_rgb(0.5, 0.35, 0.2); c.rectangle(*T(PLAN["chair"][0] - 12, PLAN["chair"][1] - 12), 24 * k_, 24 * k_); c.fill()
    lab("G  CHAIR", *T(PLAN["chair"][0] - 30, PLAN["chair"][1] + 40), 13, True)
    for key, (x0, y0, x1, y1) in (("C  ENTRANCE", PLAN["door_c"]), ("D  CLOAKROOM", PLAN["door_d"])):
        c.set_source_rgb(0.85, 0.55, 0.15); c.set_line_width(10); c.move_to(*T(x0, y0)); c.line_to(*T(x1, y1)); c.stroke()
        lab(key, T(x0, y0)[0] + (8 if x0 == 0 else -120), T(x0, y1 + 20)[1], 13, True)
    marks = [("Pam", PLAN["pam"]), ("robot", PLAN["robot"]), ("Father", PLAN["father"]), ("Client", PLAN["client"]),
             ("guard", PLAN["guards"][0]), ("guard", PLAN["guards"][1])]
    for (n, (x, y)) in marks:
        c.set_source_rgb(0.1, 0.5, 0.7); c.arc(*T(x, y), 7, 0, 2 * math.pi); c.fill(); lab(n, T(x, y)[0] + 10, T(x, y)[1] + 4, 12)
    r = cb._plane_l()
    for (name, (x, y), ang, fov, txt) in SETUPS:
        px_, py_ = T(x, y)
        a0, a1 = math.radians(ang - fov / 2), math.radians(ang + fov / 2)
        c.set_source_rgba(0.9, 0.3, 0.2, 0.18); c.move_to(px_, py_); c.arc(px_, py_, 220, a0, a1); c.close_path(); c.fill()
        c.set_source_rgb(0.8, 0.2, 0.1); c.arc(px_, py_, 9, 0, 2 * math.pi); c.fill()
        lab(name, px_ + 10, py_ + 18, 14, True, (0.7, 0.15, 0.08))
    tx, ty = 840, 130
    lab("SETUPS", tx, ty, 18, True)
    for i, (name, _, _, _, txt) in enumerate(SETUPS):
        lab("%s  %s" % (name, txt), tx, ty + 30 + i * 26, 15)
    ty2 = ty + 30 + len(SETUPS) * 26 + 40
    lab("SHOT  SETUP  ZONE  SIZE", tx, ty2, 18, True)
    for i, (sh, su, z, sz) in enumerate(SHOTS):
        lab("%-5s  %-6s  %-5s  %s" % (sh, su, z, sz), tx, ty2 + 30 + i * 24, 15)
    lab(footer, 840, H2 - 60, 14)
    S.write_to_png(out)


def blocking_sheet(out, frame_png, title=None, notes=None, lines=None, target=(250, 360)):
    """Sheet 3: 5.1 blocked: the frame, the eyelines to the stage, who is where."""
    im = cairo.ImageSurface.create_from_png(frame_png)
    W2, H2 = 1700, 1100
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W2, H2); c = cairo.Context(S)
    c.set_source_rgb(0.95, 0.93, 0.88); c.paint()
    c.save(); c.translate(40, 90); c.scale(0.5, 0.5); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
    c.save(); c.translate(40, 90)
    c.set_source_rgba(1, 0.85, 0.2, 0.9); c.set_line_width(2.5); c.set_dash([8, 6])
    for (x, y) in (lines or ((cb.HOME["father"][0], 680), (cb.HOME["client"][0], 700), (cb.HOME["guard_r"][0], 640), (60, 470))):
        c.move_to(x, y); c.line_to(*target); c.stroke()
    c.set_dash([]); c.restore()

    def lab(t, x, y, size=15, bold=False):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(0.1, 0.1, 0.1)
        c.move_to(x, y); c.show_text(t)
    lab(title or "5.1 BLOCKED  -  the hardest beat: everyone in the hall (v1, 29 Nov)", 40, 50, 26, True)
    notes = notes or ["What the wide must read on a phone, in this order:",
             "1  the act in the spot: Pam (Pierrot) at the board, forks round her;",
             "    the robot (the fakir) with the next fork: APPROVE? on its screen",
             "2  every head to the stage (the yellow lines): the patrons, the booth",
             "3  the booth: Father in the middle, the Client, two glasses, Father's",
             "    keys by his hand (gold), a guard at each end",
             "4  Sofia in at the entrance (her gown), eyes on the booth",
             "5  the red thread in under the door behind her (Mom follows)",
             "",
             "Depth: FG the booth (its seat front and table over the seated people),",
             "MG the patrons, the doors, Mom's empty table; BG the stage.",
             "Light: the spot (key), the booth lamp, the small lamps, the footlights.",
             "",
             "Faces: all above y 720 or left of x 470 (the rail): Father 196,",
             "the Client 100, the guards -18 and 372, Sofia 74, Pam 232.",
             "Open: the guards' eyes still to us (their rig has no look);",
             "the Client and Father are drawn standing behind the seat front."]
    for i, t in enumerate(notes):
        lab(t, 640, 120 + i * 30, 17, i == 0)
    S.write_to_png(out)


if __name__ == "__main__" and not (len(sys.argv) > 2 and sys.argv[2] == "2"):
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    shot("5.1", "%s/on5_board_5.1_v1.png" % d)
    set_sheet("%s/on5_cabaret_set_v1.png" % d)
    plan_sheet("%s/on5_cabaret_plan_v1.png" % d)
    blocking_sheet("%s/on5_cabaret_blocking_5.1_v1.png" % d, "%s/on5_board_5.1_v1.png" % d)
    for cam in ("H2", "H3", "H5", "H6"):
        shot("5.1", "%s/on5_cabaret_cam_%s_v1.png" % (d, cam), cam=cam)
    print("ok")


PLAN2 = {
    "stage": (60, 0, 340, 90), "booth": (90, 410, 330, 470), "mom": (370, 410), "chair": (250, 530),
    "tables": [(110, 200), (200, 225), (290, 200)], "door_c": (0, 300, 0, 380), "door_d": (400, 280, 400, 350),
    "pam": (170, 40), "robot": (260, 50), "father": (240, 420), "client": (160, 420), "guards": [(100, 380), (330, 380)],
}
SETUPS2 = [("H1", (210, 590), -90, 50, "wide from behind the booth: 5.1, 6.4"),
           ("H2", (150, 530), -100, 30, "the booth from behind, Sofia at it: 5.2"),
           ("H3", (200, 250), -90, 30, "the stage: 5.3, 6.1b"),
           ("H6", (250, 300), -10, 26, "the cloakroom door: 5.10, 6.1a, 6.2"),
           ("H7", (220, 380), -110, 20, "the lamp over the chair: 6.5, 6.6"),
           ("R1", (210, 130), 90, 46, "REVERSE: the booth frontal: 5.7, 6.2, 6.7"),
           ("R2", (250, 290), 90, 30, "REVERSE: Father, Client, Sofia: 5.5, 5.6, 5.9, 6.3"),
           ("R3", (180, 330), 95, 22, "REVERSE low: the table, the keys: 5.4, 5.8")]
SHOTS2 = [("5.1", "H1", "A B C F", "wide"), ("5.2", "H2", "B", "medium"), ("5.3", "H3", "A", "medium"),
          ("5.4", "R3", "B E", "low"), ("5.5", "R2", "B", "two"), ("5.6", "R2", "B", "two"), ("5.7", "R1", "B E", "medium"),
          ("5.8", "R3", "B", "insert"), ("5.9", "R2", "B", "medium"), ("5.10", "H6", "D", "medium"),
          ("6.1a", "H6", "D", "medium"), ("6.1b", "H3", "A", "medium"), ("6.2", "H6>R1", "D B", "medium"),
          ("6.3", "R2", "B", "two"), ("6.4", "H1", "G B", "wide"), ("6.5", "H7", "G", "medium"), ("6.6", "H7", "G", "frame M"),
          ("6.7", "R1", "G B", "two")]
ZONES2_H1 = [("A", "THE STAGE: the act", (270, 250)), ("B", "THE BOOTH (from behind)", (262, 610)),
             ("C", "THE ENTRANCE", (40, 420)), ("D", "THE CLOAKROOM", (500, 420)), ("E", "MOM'S TABLE", (452, 520)),
             ("F", "THE PATRONS (an arc)", (270, 520))]
ZONES2_R1 = [("B", "THE BOOTH (frontal)", (270, 380)), ("C", "THE ENTRANCE", (484, 470)), ("D", "THE CLOAKROOM", (56, 440)),
             ("E", "MOM'S TABLE", (78, 500))]


def set_sheet2(out):
    """Sheet 1 v2: H1 (from behind the booth) and its reverse R1 (from the stage), clean, colour and the dream, zones."""
    def lab(c, t, x, y, size=16, bold=True, rgb=(0.1, 0.1, 0.1)):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*rgb)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)
    cb.V2[0] = True; cb.PANEL[0] = True
    try:
        h_col = cb.frame("H1", 1)
        h_z = cb.frame("H1", 1); ob.grey_layer(h_z, ob.SET_G, ob.SET_FLOOR, [])
        r_col = cb.rev_frame("R1", 1)
        r_z = cb.rev_frame("R1", 1); ob.grey_layer(r_z, ob.SET_G, ob.SET_FLOOR, [])
    finally:
        cb.V2[0] = False; cb.PANEL[0] = False
    for srf, zones, marks in ((h_z, ZONES2_H1, [(n, (x, f - 40)) for n, (x, f, _) in HOME2.items()]),
                              (r_z, ZONES2_R1, [(n, (v[0], 615)) for n, v in cb.R_HOME.items() if len(v) == 2] +
                               [(n, (v[0], v[1])) for n, v in cb.R_HOME.items() if len(v) == 3])):
        cz = cairo.Context(srf)
        cz.set_source_rgba(0, 0, 0, 0.35); cz.paint()
        for (key, name, (x, y)) in zones:
            cz.set_source_rgba(1, 0.85, 0.2, 0.95); cz.arc(x, y, 15, 0, 2 * math.pi); cz.fill()
            cz.select_font_face("Inter", 0, 1); cz.set_font_size(18); cz.set_source_rgb(0, 0, 0)
            e = cz.text_extents(key); cz.move_to(x - e.x_advance / 2 - e.x_bearing, y + 6); cz.show_text(key)
            cz.set_font_size(11); cz.set_source_rgb(1, 1, 1)
            e = cz.text_extents(name); tx = min(max(x - e.x_advance / 2, 4), 536 - e.x_advance); cz.move_to(tx, y + 30); cz.show_text(name)
        for who, (x, f) in marks:
            cz.set_source_rgba(0.4, 0.9, 1.0, 0.95); cz.arc(x, f, 5, 0, 2 * math.pi); cz.fill()
            cz.set_font_size(10); cz.set_source_rgb(0.6, 0.95, 1.0); cz.move_to(x + 7, f + 4); cz.show_text(who)
    W2, H2 = 4 * 540 + 100, 960 + 140
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W2, H2); c = cairo.Context(S)
    c.set_source_rgb(0.95, 0.93, 0.88); c.paint()
    lab(c, "THE CABARET'S HALL v2 (29 Nov)  -  H1 from behind the booth, R1 its reverse from the stage", W2 / 2, 40, 26)
    lab(c, "pilasters and an entablature; the stage's edge curved, the tables on an arc; one lion medallion on the booth's crest; "
           "the booth lamp on an arm; no red, no gold in the set", W2 / 2, 70, 14, False)
    for i, (srf, t) in enumerate(((h_col, "H1 in colour"), (h_z, "H1: zones, home marks"), (r_col, "R1 (the reverse) in colour"),
                                  (r_z, "R1: zones, home marks"))):
        c.set_source_surface(srf, 20 + i * 560, 100); c.paint(); lab(c, t, 20 + i * 560 + 270, 1090, 15)
    S.write_to_png(out)


# ---- 5.2 (script v9): the booth from behind, Sofia at the table's far side, the pill bottle -------------------------
def _sik(sx, sy, tx, ty, ln=48.0, out=1):
    """Two-bone angles (sofia_v4._arm's convention: d(a) = (sin a, cos a), a=0 straight down) for a hand at (tx, ty)
    from the shoulder (sx, sy); out: the elbow's side (-1 screen-left)."""
    dx, dy = tx - sx, ty - sy
    D = min(math.hypot(dx, dy), 2 * ln - 0.5)
    phi = math.degrees(math.atan2(dx, dy))
    beta = math.degrees(math.acos(D / (2 * ln)))
    a1 = phi + out * beta * (1 if dy >= 0 else -1)
    return a1, -2 * out * beta * (1 if dy >= 0 else -1)


def _sofia_pose(name, lt, rt):
    """Registers a Sofia pose: her hands at lt, rt (her own units: the shoulders at (-+39, body_top + 14))."""
    import sofia_ob as so
    bt = -300 * 1.02 + 78
    a = _sik(-39, bt + 14, lt[0], bt + 14 + lt[1], out=-1) + _sik(39, bt + 14, rt[0], bt + 14 + rt[1], out=1)
    so.POSES[name] = a
    return name


def pill_bottle(k, x, y, s, ang=0.0, cap=True, pills=4):
    """v2 (the 5.2 cold test: "a small glass", "a cup"): a pill bottle that reads as one: a squat clear amber body with
    the pills showing inside, a paper label band, a tall ridged child-proof cap; its base at (x, y), along ang."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-11, 0); c.line_to(11, 0); c.line_to(11, -30); c.curve_to(11, -34, 8, -35, 6, -35)
    c.line_to(-6, -35); c.curve_to(-8, -35, -11, -34, -11, -30); c.close_path()
    c.set_source_rgba(0.72, 0.46, 0.16, 0.85); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    for (px, py) in ((-5, -6), (3, -5), (-2, -12), (5, -13))[:pills]:                         # the pills, through the plastic
        c.save(); c.translate(px, py); c.scale(3.6, 2.2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.97, 0.97, 0.97); c.fill()
    cb.st.poly(k, [(-11, -18), (11, -18), (11, -28), (-11, -28)], (0.95, 0.95, 0.92), 1.0)          # the label band
    c.set_source_rgb(0.5, 0.5, 0.5); c.set_line_width(1)
    c.move_to(-7, -23); c.line_to(7, -23); c.stroke()
    if cap:
        cap_(k, 0, -41, 1.0)
    c.restore()


def poison(k, x, y, s, ang=0.0, cork=True, level=0.7, bow=False):
    """5.2 v3 (Tomas 30 Nov: "ne piliules, o skyscio buteliuka su kaukole ir kaulais"): a small round-shouldered bottle
    of dark glass, a white label with a black skull and crossed bones, a long neck, a cork. Base at (x, y), along ang
    (0: upright). The liquid shows as a lighter band at the shoulder."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-13, 0); c.line_to(13, 0); c.line_to(13, -22); c.curve_to(13, -30, 5, -32, 4, -34)
    c.line_to(4, -46); c.line_to(-4, -46); c.line_to(-4, -34); c.curve_to(-5, -32, -13, -30, -13, -22); c.close_path()
    c.set_source_rgb(0.20, 0.22, 0.24); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(2.0); c.move_to(-9, -6); c.line_to(-9, -24); c.stroke()   # a glint
    cb.st.poly(k, [(-11, -4), (11, -4), (11, -21), (-11, -21)], (0.96, 0.96, 0.93), 1.2)                      # the label
    c.set_source_rgb(*cb.INK); c.set_line_width(2.0); c.set_line_cap(1)                                       # the bones
    c.move_to(-7, -6); c.line_to(7, -12); c.move_to(7, -6); c.line_to(-7, -12); c.stroke()
    for (bx, by) in ((-7, -6), (7, -12), (7, -6), (-7, -12)):
        c.new_path(); c.arc(bx, by, 1.4, 0, 2 * math.pi); c.fill()
    c.set_line_cap(0)
    c.new_path(); c.arc(0, -15.5, 5.0, 0, 2 * math.pi); c.fill()                                                # the skull
    c.new_path(); c.rectangle(-2.8, -12.2, 5.6, 3.0); c.fill()
    c.set_source_rgb(0.96, 0.96, 0.93)
    for ex in (-1.6, 1.6):
        c.new_path(); c.arc(ex * 1.2, -16.0, 1.4, 0, 2 * math.pi); c.fill()
    if bow:                                                                    # Santa's gift (4.3): a ribbon round the neck, a bow
        c.set_source_rgb(0.86, 0.86, 0.88); c.set_line_width(2.2)              # (silver-white: no red, no gold)
        c.move_to(-4.5, -38); c.line_to(4.5, -38); c.stroke()
        for sx in (-1, 1):
            c.new_path(); c.move_to(0, -38); c.curve_to(sx * 9, -46, sx * 12, -36, 0, -38); c.close_path()
            c.set_source_rgb(0.90, 0.90, 0.92); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.2); c.stroke()
            c.move_to(0, -38); c.line_to(sx * 5, -30); c.set_line_width(2.0); c.set_source_rgb(0.86, 0.86, 0.88); c.stroke()
    if cork:
        cork_(k, 0, -50, 1.0)
    c.restore()


def glass_(k, x, y, s=1.0, drink=True):
    """The drink glass (5.2-5.5; one function for the one prop: was drawn inline in shot52): a cone bowl on a stem, a
    dark drink, a rim glint. (x, y): the foot."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-8, -26); c.line_to(8, -26); c.line_to(2, -9); c.line_to(-2, -9); c.close_path()
    c.set_source_rgba(0.55, 0.58, 0.62, 0.55 if drink else 0.15); c.fill_preserve()
    c.set_source_rgb(*cb.INK); c.set_line_width(1.4); c.stroke()
    c.set_source_rgb(0.80, 0.82, 0.86); c.set_line_width(1.4); c.move_to(-6, -25); c.line_to(-3, -12); c.stroke()
    c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.move_to(0, -9); c.line_to(0, -2); c.stroke()
    c.save(); c.translate(0, -1.5); c.scale(5, 1.6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def cork_(k, x, y, s, ang=0.0):
    """The cork: a short tapered block, lighter grey, two pores."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    cb.st.poly(k, [(-5, -5), (5, -5), (4, 5), (-4, 5)], (0.70, 0.62, 0.50), 1.6)
    c.set_source_rgb(0.45, 0.40, 0.32)
    for (px, py) in ((-1.5, -1), (2, 2)):
        c.new_path(); c.arc(px, py, 0.9, 0, 2 * math.pi); c.fill()
    c.restore()


def cap_(k, x, y, s, ang=0.0):
    """The child-proof cap: tall, white, ridged (vertical grooves round it)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    cb.st.poly(k, [(-12, -7), (12, -7), (12, 7), (-12, 7)], (0.97, 0.97, 0.97), 1.8)
    c.set_source_rgb(0.62, 0.62, 0.62); c.set_line_width(1.2)
    for xx in range(-9, 10, 3):
        c.move_to(xx, -6); c.line_to(xx, 6); c.stroke()
    c.restore()


def cap3(k, x, y, s, ang=0.0):
    """5.3 v3 (review 30 Nov: the flat cap read as a card at 6x): the same child-proof cap, round: a short white
    cylinder seen from a little above, its top an ellipse, ridges round its side."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-12, -2); c.line_to(-12, 5); c.curve_to(-12, 10, 12, 10, 12, 5); c.line_to(12, -2); c.close_path()
    c.set_source_rgb(0.90, 0.90, 0.90); c.fill_preserve(); c.set_source_rgb(*kit_INK); c.set_line_width(1.8); c.stroke()
    c.set_source_rgb(0.55, 0.55, 0.55); c.set_line_width(1.2)
    for xx in (-9, -6, -3, 0, 3, 6, 9):
        c.move_to(xx, 2); c.line_to(xx, 8 - abs(xx) * 0.2); c.stroke()
    c.save(); c.translate(0, -2); c.scale(12, 4); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.98, 0.98, 0.98); c.fill_preserve(); c.set_source_rgb(*kit_INK); c.set_line_width(1.8); c.stroke()
    c.restore()


def cap4(k, x, y, s, ang=0.0):
    """5.3 v5 / 5.2 v2 (cold test 30 Nov: the round cap read as a cup, the flat one as a card): the child-proof cap side
    on, nearly square: a closed, slightly domed top (no rim to look into), deep ridges all round, a band at the bottom."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    def body():
        c.new_path(); c.move_to(-10, -6); c.curve_to(-6, -10, 6, -10, 10, -6); c.line_to(10, 9); c.line_to(-10, 9); c.close_path()
    body(); c.set_source_rgb(0.95, 0.95, 0.95); c.fill()
    c.set_source_rgb(0.50, 0.50, 0.50)
    for xx in (-8, -4.5, -1, 2.5, 6):                              # the ridges: dark grooves down the side
        c.rectangle(xx, -5, 1.8, 11.5); c.fill()
    c.set_source_rgb(0.78, 0.78, 0.78); c.rectangle(-10, 6.5, 20, 2.5); c.fill()      # the band at the bottom
    body(); c.set_source_rgb(*kit_INK); c.set_line_width(2.0); c.set_line_join(1); c.stroke()
    c.restore()


C3_HAND = [(60, 10)]                      # 5.2c v3: her right hand (her units): above and left of the glass
C3_AIM = [-6]


V5_HAND = {"a": (27, 36), "b": (52, 86), "c": (36, 6)}   # 5.2 v5: her right hand (her units) per beat
V5_UP = {"b": (-0.42, -1.0), "c": (0.82, 0.57)}                   # the bottle's axis: b at her mouth still, c tipped at the glass
PROPS52 = [False]                         # 5.2 v4: the props v2/v3 (bottle with its bow, cork v3, glass v3)


def _poison52(k, beat, so_, pose, SS, hx_, hy_, lx, ly, rx, ry, drops):
    """5.2 v3: the bottle first, held round its body, then her glove(s) again on top (_regrip). a: both hands hold it up,
    its neck at her mouth, the cork in her teeth; b: pop: the cork away out of the frame, the bottle in her left; c: the
    bottle tipped in her right over Father's glass, three drops falling into it."""
    c = k.c
    import props_on5 as po
    v4 = PROPS52[0]
    def held(px, py, up, sc, cork, gy_=4):
        ang = math.atan2(up[0], -up[1])                                      # the bottle's local up (0, -1) along `up`
        n = math.hypot(*up) or 1.0                                           # held where its shape shows: low on the body (gy_
        bx, by = px - up[0] / n * gy_ * sc, py - up[1] / n * gy_ * sc        # 4) or by the neck (40); the label stays clear
        if v4:                                                               # v4: the props v2 bottle, its bow (Santa's gift)
            po.poison(k, bx, by, sc, ang, cork_in=cork, bow=True)
        else:
            poison(k, bx, by, sc, ang, cork=cork)
        return bx, by, ang
    cork_draw = (lambda k_, x_, y_, s_, a_=0.0: po.cork3(k_, x_, y_, s_ * 1.15, a_)) if v4 else cork_
    if v4 and v4 >= 5:
        if HAND52[0] == 0:
            return _poison52_v5(k, beat, so_, pose, SS, hx_, hy_, lx, ly, drops)
        return _poison52_v5(k, beat, so_, pose, SS, hx_, hy_, rx, ry, drops)
    if beat == "a":
        mx, my = hx_ + 1 * SS, hy_ + 30 * SS                                 # her mouth
        hxm, hym = (lx + rx) / 2, (ly + ry) / 2
        sc = max(0.6, (hym - my) / 46.0)                                     # the neck reaches her teeth
        held(hxm, hym, (mx - hxm, my - hym), sc, False)
        cork_draw(k, mx, my + 2 * SS, sc * 1.1)                              # the cork between her teeth
        _regrip(k, so_, pose, SS, ("grab", "grab"))
    elif beat == "b":
        held(lx, ly, (0.25, -1.0), SS * 1.5, False, 40)                     # by the neck: the skull shows
        _regrip(k, so_, pose, SS, ("grab", None))
        cx0, cy0 = hx_ + 4 * SS, hy_ + 26 * SS
        ex, ey = hx_ + 150 * SS, hy_ - 150 * SS
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2.2); c.set_dash([5, 6])
        c.new_path(); c.move_to(cx0 + 24 * SS, cy0); c.curve_to(cx0 + 110 * SS, cy0 - 10 * SS, ex + 10 * SS, ey + 90 * SS, ex, ey + 12 * SS); c.stroke(); c.set_dash([])
        cork_draw(k, ex, ey, SS * 1.6, 0.9)
        c.set_source_rgb(1, 1, 1); c.set_line_width(2.4); c.set_line_cap(1)
        for a_ in (-0.7, -0.2, 0.3):
            c.move_to(cx0 + math.cos(a_) * 10 * SS, cy0 + math.sin(a_) * 10 * SS)
            c.line_to(cx0 + math.cos(a_) * 22 * SS, cy0 + math.sin(a_) * 22 * SS); c.stroke()
        c.set_line_cap(0)
    else:
        gx, gy = 294, 710 - 26                                               # Father's glass's rim
        sc = SS * 1.5
        bx, by, ang = held(rx, ry, (gx - rx + C3_AIM[0], gy - ry), sc, False, 28)   # by the shoulder: the skull shows
        tip = (bx + math.sin(ang) * 46 * sc, by - math.cos(ang) * 46 * sc)
        drops[:] = [(tip[0] + (gx - tip[0]) * t, tip[1] + (gy - tip[1]) * t, 0) for t in (0.45, 0.85)]
        _regrip(k, so_, pose, SS, (None, "grab"))


def _poison52_v5(k, beat, so_, pose, SS, hx_, hy_, rx, ry, drops):
    """5.2 v5 (two outside reviews, 30 Nov): what correlated: her hands hid the parts that must read (neck, mouth of the
    bottle, a shoulder) and the dark bottle sat on the dark dress. One hand, by the base, in all three beats; the bottle
    v4 (lit edge, big pale bow). a: the bottle leans off her face's axis, over her pale hair, the cork bitten at the
    corner of her mouth (in her teeth: Tomas's choice). b: the bottle pulled down along its own axis: a clear gap, the
    open neck up at the cork's place; the cork's path starts AT her lips and leaves the frame. c: the bottle tipped, its
    neck out past the fist at the glass, clear of her hoop; two drops: one hanging on the lip, one over the rim."""
    import props_on5 as po
    c = k.c
    sc = SS * 1.5
    GY = GY52[0]                                                             # the fist round the base: the skull stays clear
    mx, my = hx_ + MOUTH52[0] * SS, hy_ + 31 * SS                            # the corner of her mouth
    def bottle(up):
        n = math.hypot(*up); ux, uy = up[0] / n, up[1] / n
        bx, by = rx - ux * GY * sc, ry - uy * GY * sc
        ang = math.atan2(ux, -uy)
        po.poison4(k, bx, by, sc, ang, cork_in=False, bow=True)
        px_, py_ = -uy, ux                                                   # the bottle's own x axis
        for (name, lx_, ly_, r_) in (("skull", 0, 15.8, 5.6), ("neck", 0, 40, 4.2), ("shoulder", -9, 28, 4.0), ("lip", 0, 47, 4.0)):
            KEY52.append((beat, name, bx + px_ * lx_ * sc + ux * ly_ * sc, by + py_ * lx_ * sc + uy * ly_ * sc, r_ * sc))
        return (bx + ux * 48 * sc, by + uy * 48 * sc), (ux, uy), ang
    if beat == "a":
        lip, u, ang = bottle((mx - rx, my - ry))
        po.cork4(k, lip[0] + u[0] * 2.5 * sc, lip[1] + u[1] * 2.5 * sc, sc * 1.15, ang)   # in the neck and in her teeth
        LOG52.append(("a", "cork_to_mouth", math.hypot(lip[0] + u[0] * 5 * sc - mx, lip[1] + u[1] * 5 * sc - my)))
    elif beat == "b":
        lip, u, ang = bottle((mx - rx, my - ry))                             # still aimed at her mouth: the gap is the pull
        LOG52.append(("b", "gap", math.hypot(lip[0] - mx, lip[1] - my)))
        c.set_source_rgb(1, 1, 1); c.set_line_width(2.0); c.set_line_cap(1)  # the POP: at the open neck
        for a_ in (-0.55, 0.0, 0.55):
            d0, d1 = 4 * SS, 13 * SS
            ca, sa = math.cos(ang - math.pi / 2 + a_), math.sin(ang - math.pi / 2 + a_)
            c.new_path(); c.move_to(lip[0] + ca * d0, lip[1] + sa * d0); c.line_to(lip[0] + ca * d1, lip[1] + sa * d1); c.stroke()
        c.set_line_cap(0)
        ex, ey = hx_ + (104 if HAND52[0] else 60) * SS, hy_ - 150 * SS       # the cork: away up, leaving by the frame's top
        c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(2.2); c.set_dash([5, 6])
        c.new_path(); c.move_to(mx + 5 * SS, my - 3 * SS)                    # its path begins at her lips
        c.curve_to(mx + 40 * SS, my - 40 * SS, ex - 30 * SS, ey + 110 * SS, ex - 4 * SS, ey + 16 * SS); c.stroke(); c.set_dash([])
        po.cork4(k, ex, ey, sc * 1.5, 0.5)
    else:
        lip, u, ang = bottle(V5_UP["c"] if HAND52[0] else A52["up_c"])
        gx, gy = GLASS52[0]
        LOG52.append(("c", "lip_over_rim", (lip[0] - gx, gy - lip[1])))
        drops[:] = [(lip[0] + (1.2 if HAND52[0] else -1.2), lip[1] + 4.6, 0), (gx, gy - 5.0, 0)]
    if not NO_REGRIP[0]:
        _regrip(k, so_, pose, SS, (None, "grab") if HAND52[0] else ("grab", None))


LOG52 = []
GLASS52 = [(294, 710 - 26)]                # Father's glass's rim (the shot sets it)
GY52 = [0.0]
HAND52 = [1]                              # which of her hands holds the bottle (1: screen right; 0: screen left, v7)
MOUTH52 = [5]
NO_REGRIP = [False]                       # the visibility gate redraws a shot without her hand on top
KEY52 = []                                # (beat, part, world x, y, r): the parts of the bottle that must read


def _regrip(k, o, pose, s, shapes):
    """The object first, then the fingers over it (the rules): her gloved hands drawn again on top of the bottle."""
    import sofia_ob as so
    import hands_ps as hp
    a = so.POSES[pose]
    d = lambda ang: (math.sin(math.radians(ang)), math.cos(math.radians(ang)))
    og = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.30, 0.30, 0.34), "shine": True}
    try:
        for i, ((hx, hy), g) in enumerate(zip(o["hands"], shapes)):
            if g:
                c = k.c
                c.save(); c.translate(hx, hy); c.scale(s, s)
                hp.draw(k, g, 0, 0, 17 * 1.1, sf.GLOVE5, d(a[2 * i] + a[2 * i + 1]), -1 if i == 0 else 1)
                c.restore()
    finally:
        hp.GLOVE[0] = og


A52 = dict(cam=(314, 575, 1.65), sofia=(412, 752, 0.52), glass=(354, 710), glass2=(236, 712), men=(-10, 0), up_c=(-0.88, 0.47),
           hand={"a": (-30, 34), "b": (-52, 80), "c": (-46, 21)})   # the camera: her face and the glass inside the safe area


def _act52_v7(k, beat):
    """5.2 v7 as it was drawn (kept for the v7 board): the fork drawn in the air by the robot's screen."""
    x, feet, s = cb.HOME["pam"]
    pm5.board3(k, x, feet + 6, s, top=470)
    o = pm5.pierrot(k, x, feet, s, "board", "neutral")
    forks2(k, o, s)
    rx, rf, rs = cb.HOME["robot"]
    pm5.fakir(k, rx, rf, rs, (0.0, 0, 0, (-20, 0), (60, 40)), "approved" if beat == "c" else "approve", side=-1)
    if beat == "b":
        c = k.c
        fx, fy = x + 62, feet - 150 * s - 34
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(1.6); c.set_line_cap(1)
        for dy in (-5, 0, 5):
            c.new_path(); c.move_to(fx + 30, fy + dy); c.line_to(fx + 62 - abs(dy), fy + dy - 3); c.stroke()
        c.set_line_cap(0)
        pm5.FORK_V2[0] = 3
        try:
            pm5.fork(k, fx + 26, fy, math.pi, s * 1.9, stuck=False)
        finally:
            pm5.FORK_V2[0] = False
    return o


def _act52(k, beat):
    """5.2 v7 (route A, Tomas 30 Nov): the ACT in the frame, over the men's heads: what they watch. a: the robot asks
    (APPROVE?), the fork in its hand; b: the fork in the air, out of its hand (her cork pops under it); c: APPROVED, its
    hand empty (the catch itself is 5.3)."""
    x, feet, s = cb.HOME["pam"]
    pm5.board3(k, x, feet + 6, s, top=470)
    o = pm5.pierrot(k, x, feet, s, "board", "neutral")
    forks2(k, o, s)
    rx, rf, rs = cb.HOME["robot"]
    ro = pm5.fakir(k, rx, rf, rs, (0.0, 0, 0, (-20, 0), (60, 40)), "approved" if beat == "c" else "approve", side=-1,
                   holding=(beat == "a"))
    if beat == "b":
        c = k.c
        h0 = min(ro["hands"], key=lambda h: h[0])                            # the hand that threw (nearest her)
        h1 = o["hands"][1]
        t = 0.55
        fx, fy = h0[0] + (h1[0] - h0[0]) * t, h0[1] + (h1[1] - h0[1]) * t - 6
        ang = math.atan2(h1[1] - h0[1], h1[0] - h0[0])
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(1.6); c.set_line_cap(1)
        for d in (-4, 0, 4):
            nx, ny = -math.sin(ang) * d, math.cos(ang) * d
            c.new_path(); c.move_to(h0[0] + nx - math.cos(ang) * 4, h0[1] + ny - math.sin(ang) * 4)
            c.line_to(fx + nx - math.cos(ang) * 30, fy + ny - math.sin(ang) * 30); c.stroke()
        c.set_line_cap(0)
        pm5.FORK_V2[0] = 3
        try:
            pm5.fork(k, fx - math.cos(ang) * 26, fy - math.sin(ang) * 26, ang, s * 1.9, stuck=False)
        finally:
            pm5.FORK_V2[0] = False
    return o


SHOTS52 = {"wide": {},
           "close": {"cam": (398, 646, 3.0), "hand": {"a": (-30, 52), "b": (-52, 80), "c": (-46, 21)}},                                # her face, the bottle, the glass below
           "pour": {"cam": (372, 690, 3.3), "bg_cam": (420, 522, 1.3)},
           "pour2": {"cam": (330, 672, 4.0), "bg_cam": (420, 522, 1.3), "drop": 2.2, "bow": 0.6}}   # v10: Father's head big, the poison behind his ear    # the glass big; the stage brought near and soft (a long lens)


def _blur(surf, r):
    from PIL import Image, ImageFilter
    w, h = surf.get_width(), surf.get_height()
    im = Image.frombuffer("RGBA", (w, h), bytes(surf.get_data()), "raw", "BGRA", surf.get_stride(), 1).filter(ImageFilter.GaussianBlur(r))
    out = cairo.ImageSurface.create_for_data(bytearray(im.tobytes("raw", "BGRA")), cairo.FORMAT_RGB24, w, h, w * 4)
    c = cairo.Context(surf); c.set_source_surface(out, 0, 0); c.paint()


def _teeth52(k, mx, my, SS):
    """5.2a close: her teeth on the cork (cold tests: the cork at her mouth read as a microphone, a snout): the mouth
    open and dark round it, a row of teeth across its top, biting."""
    c = k.c
    c.save(); c.translate(mx, my); c.scale(SS, SS)
    c.new_path(); c.save(); c.scale(11, 7.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.10, 0.09, 0.10); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    c.restore()


def _teeth52_top(k, mx, my, SS):
    c = k.c
    c.save(); c.translate(mx, my); c.scale(SS, SS)
    for i in range(4):                                                       # the upper row, down over the cork's end
        c.new_path(); c.rectangle(-8.2 + i * 4.1, -7.0, 3.8, 5.4); c.set_source_rgb(0.97, 0.97, 0.95); c.fill_preserve()
        c.set_source_rgb(*cb.INK); c.set_line_width(0.8); c.stroke()
    c.restore()


def shot52(beat, out, scale=2, v=1, shot=None):
    """5.2 a: the cap at her teeth, both hands on the bottle; b: pop, the cap flies toward the stage behind her;
    c: two pills into Father's glass. The camera H2: behind the booth, close; Father's and the Client's backs."""
    cfg = dict(A52, **SHOTS52.get(shot, {}))
    cam = (246, 668, 2.25) if v < 7 else cfg["cam"]
    bg_cam = cfg.get("bg_cam") if v >= 7 else None
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    PROPS52[0] = (v if v < 7 else 5) if v >= 4 else False
    HAND52[0] = 0 if v >= 7 else 1; MOUTH52[0] = -5 if v >= 7 else 5
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        if bg_cam:                                                            # past the hall's side wall: wall, not black
            c.set_source_rgb(0.20, 0.19, 0.19); c.paint()
        c.scale(scale, scale); c.save(); view(c, *(bg_cam or cam)); cb.draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        far = None
        if bg_cam:                                                            # the act on the far plane, its own camera
            far = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); cf = cairo.Context(far)
            cf.scale(scale, scale); view(cf, *bg_cam)
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        pills_at = []
        if v >= 7:
            GLASS52[0] = (A52["glass"][0], A52["glass"][1] - 27)
        SX, SF, SS = (250, 752, 0.52) if v < 7 else A52["sofia"]
        _unused = 0.52                                            # Sofia at the table's far side, left of Father's place
        bt = -300 * 1.02 + 78; hy = bt - 44
        if beat == "a":                                                        # the bottle's cap between her teeth, both hands
            pose = _sofia_pose("_52a", (-16, 30), (16, 30)); face = "unimpressed"; gl = ("grab", "grab")
        elif beat == "b":                                                      # pop: the bottle down in her left, the right flung
            pose = _sofia_pose("_52b", (-30, 60), (84, -30)); face = "surprised"; gl = ("grab", "palm")
        else:                                                                  # over Father's glass: two pills from her fingers
            pose = _sofia_pose("_52c", (-34, 70), (82, 66)); face = "knowing"; gl = ("grab", "pinch")
            if v >= 3:                                                         # v3: the poison bottle tipped in her right hand,
                gl = ("quiet", "grab")                                         # held higher: the neck stops over the glass's rim
                pose = _sofia_pose("_52c3", (-34, 70), C3_HAND[0])
        if v >= 5:                                                             # v5 (two reviews 30 Nov): ONE hand (her right) holds
            gl = ("quiet", "grab")                                             # the bottle by its base in all three; the left rests
            pose = _sofia_pose("_52%s5" % beat, (-34, 70), V5_HAND[beat])
        if v >= 7:                                                             # v7 (route A): her LEFT-of-screen hand, Father's side
            gl = ("grab", "quiet")
            pose = _sofia_pose("_52%s7%s" % (beat, shot or ""), cfg["hand"][beat], (34, 70))
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        sf.GLOVE_SHAPE[0] = "quiet"
        try:
          with hands_lr.shot(), on5_hands.people():
            o = act2(k, c) if v < 7 else (_act52 if v >= 8 else _act52_v7)(Ctx(cf, 0) if bg_cam else k, beat)
            if bg_cam:
                ob.grey_layer(far, ob.CHAR_G)
                cc_ = cairo.Context(bg); cc_.set_source_surface(far, 0, 0); cc_.paint()
                _blur(bg, 2.2 * scale)
                cc_ = cairo.Context(bg); cc_.set_source_rgba(0, 0, 0, 0.22); cc_.paint()
            import sofia_on5 as sfo
            shapes = list(gl)
            orig = sfo._gloved_arm

            def arm(k_, sx, sy, a1, a2, seed, ln=48, w=17):
                sfo.GLOVE_SHAPE[0] = shapes[0 if sx < 0 else 1]
                return orig(k_, sx, sy, a1, a2, seed, ln, w)
            sfo._gloved_arm = arm
            try:
                so_ = sf.sofia(k, SX, SF, SS, pose, face, ((0.6, 0.6) if beat == "c" else (0, 0.4)) if v < 7 else (-0.7, 0.5), gown=True,
                               lean=(-0.06 if beat == "c" else 0.0) if v < 7 else 0.0)
            finally:
                sfo._gloved_arm = orig; sfo.GLOVE_SHAPE[0] = "quiet"
            (lx, ly), (rx, ry) = so_["hands"]
            hx_, hy_ = so_["head"]
            if v >= 7 and beat == "a" and shot == "close":
                _teeth52(k, hx_ + MOUTH52[0] * SS, hy_ + 31 * SS, SS)
            if v >= 3:                                                         # v3 (Tomas 30 Nov): a poison bottle with a skull
                import props_on5 as po_                                         # and crossbones, a cork, drops
                bw_ = po_.BOW4[0]; po_.BOW4[0] = cfg.get("bow", 1.0) if v >= 8 else 1.0
                try:
                    _poison52(k, beat, so_, pose, SS, hx_, hy_, lx, ly, rx, ry, pills_at)
                finally:
                    po_.BOW4[0] = bw_
            elif beat == "a":                                                    # the cap in her teeth, the bottle pulled down
                mx, my = hx_ + 1 * SS, hy_ + 30 * SS                            # her mouth
                (cap4 if v >= 2 else cap_)(k, mx, my + 2 * SS, SS * (1.15 if v >= 2 else 1.25))
                pill_bottle(k, (lx + rx) / 2, (ly + ry) / 2 + 22 * SS, SS * 1.8, 0.0, cap=False)
                _regrip(k, so_, pose, SS, ("grab", "grab"))
            elif beat == "b":                                                  # pop: the cap away toward the stage, spinning
                pill_bottle(k, lx, ly + 20 * SS, SS * 1.8, 0.2, cap=False)
                _regrip(k, so_, pose, SS, ("grab", None))
                cx0, cy0 = hx_ + 4 * SS, hy_ + 26 * SS
                ex, ey = hx_ + 150 * SS, hy_ - 150 * SS
                c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2.2); c.set_dash([5, 6])        # its path: a dotted arc
                c.new_path(); c.move_to(cx0 + 24 * SS, cy0); c.curve_to(cx0 + 110 * SS, cy0 - 10 * SS, ex + 10 * SS, ey + 90 * SS, ex, ey + 12 * SS); c.stroke(); c.set_dash([])
                (cap4 if v >= 2 else cap_)(k, ex, ey, SS * 1.4, 0.7)
                c.set_source_rgb(1, 1, 1); c.set_line_width(2.4); c.set_line_cap(1)                # a POP: short burst marks at her mouth
                for a_ in (-0.7, -0.2, 0.3):
                    c.move_to(cx0 + math.cos(a_) * 10 * SS, cy0 + math.sin(a_) * 10 * SS)
                    c.line_to(cx0 + math.cos(a_) * 22 * SS, cy0 + math.sin(a_) * 22 * SS); c.stroke()
                c.set_line_cap(0)
            else:                                                              # two pills drop into his glass
                pill_bottle(k, lx, ly + 20 * SS, SS * 1.8, 0.1, cap=False, pills=2)
                _regrip(k, so_, pose, SS, ("grab", None))
                pills_at[:] = [(rx + 1, ry + dy * SS, 0.4 * i) for i, dy in enumerate((14, 30) if v >= 2 else (18, 46))]   # drawn over the glass (front)
            if v >= 7 and beat == "a" and shot == "close":
                _teeth52_top(k, hx_ + MOUTH52[0] * SS, hy_ + 31 * SS, SS)
          on5_hands.check("5.2" + beat, 2)
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.h1_table(k, lamp_x=330 if v < 7 else None)                                            # the table, in front of her (its lamp behind Father here)
        gx, gy = (294, 710) if v < 7 else A52["glass"]                         # Father's glass, in the gap, under her hand
        if v >= 4:                                                            # v4: the props v3 glass (full; the drops in)
            import props_on5 as po
            (po.glass4 if v >= 5 else po.glass3)(k, gx, gy, 0.64, "full")
            if v >= 8:                                                        # v8: the Client's glass too (cold test: "the only
                po.glass4(k, cfg["glass2"][0], cfg["glass2"][1], 0.64, "full")   # glass": whose? and 5.4 swaps two)
        elif v >= 2:                                                          # v2 (cold test 30 Nov: the white cone and its
            c.new_path(); c.move_to(gx - 8, gy - 26); c.line_to(gx + 8, gy - 26); c.line_to(gx + 2, gy - 9); c.line_to(gx - 2, gy - 9)   # splash
            c.close_path(); c.set_source_rgba(0.55, 0.58, 0.62, 0.55); c.fill_preserve()                  # read as a white hand): a
            c.set_source_rgb(*cb.INK); c.set_line_width(1.4); c.stroke()                                   # glass: a dark liquid, an
            c.set_source_rgb(0.80, 0.82, 0.86); c.set_line_width(1.4); c.move_to(gx - 6, gy - 25); c.line_to(gx - 3, gy - 12); c.stroke()  # inked
            c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.move_to(gx, gy - 9); c.line_to(gx, gy - 2); c.stroke()      # rim, stem
            c.save(); c.translate(gx, gy - 1.5); c.scale(5, 1.6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()   # and foot
        else:
            cb.st.poly(k, [(gx - 7, gy - 24), (gx + 7, gy - 24), (gx + 2, gy - 8), (gx - 2, gy - 8)], (0.85, 0.88, 0.92), 1.0)
            c.set_source_rgb(0.85, 0.88, 0.92); c.set_line_width(1.6); c.move_to(gx, gy - 8); c.line_to(gx, gy - 2); c.stroke()
        if v >= 3:                                                            # v3: the drops (front, over the glass's rim)
            ds = cfg.get("drop", 1.35) if v >= 8 else 1.35
            if v >= 8 and cfg.get("drop"):                                    # v10b: the bubbles start here (the swap test:
                bubbles(k, gx, gy, 0.64, n=2)                                 # "shot 1 shows no bubbles")
            if v >= 8 and cfg.get("drop"):                                    # v10: a ring on the drink where the drop went in
                c.set_source_rgba(0.9, 0.92, 0.95, 0.9); c.set_line_width(1.0)
                c.new_path(); c.save(); c.translate(gx, gy - 17.3); c.scale(4.6, 0.9); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
            for (px, py, rot) in pills_at:
                if v >= 5:                                                    # v5: two drops, bigger (they read at 270)
                    c.save(); c.translate(px, py); c.scale(ds, ds); c.translate(-px, -py)
                c.new_path(); c.move_to(px, py - 3); c.curve_to(px + 2, py - 0.3, px + 2, py + 2, px, py + 2.1)
                c.curve_to(px - 2, py + 2, px - 2, py - 0.3, px, py - 3); c.close_path()
                c.set_source_rgb(*((0.80, 0.83, 0.87) if v >= 5 else (0.30, 0.32, 0.34))); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.2); c.stroke()
                if v >= 5:
                    c.restore()
            pills_at = []
        for (px, py, rot) in pills_at:                                        # the pills: big, white, inked (read at 270 px)
            pr = (5.2, 3.2) if v >= 2 else (7.5, 4.6)                            # v2 (cold test 30 Nov: pill + marks read as a
            c.save(); c.translate(px, py); c.rotate(rot); c.scale(*pr); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()   # white hand):
            c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()   # smaller,
            c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(1.8 if v < 2 else 1.2)                                       # clear of
            for dx_ in ((-5, 5) if v < 2 else (0,)):                                                                       # her glove,
                c.move_to(px + dx_, py - 8); c.line_to(px + dx_, py - (17 if v < 2 else 13)); c.stroke()                   # one mark
        if beat == "c" and v >= 5:                                            # v5: no pale dots beside the drops (review)
            pass
        elif beat == "c" and v >= 2:                                          # v2: the splash as three drops over the rim
            for (dx_, dy_) in ((-6, -31), (0, -34), (6, -31)):
                c.new_path(); c.arc(gx + dx_, gy + dy_, 1.4, 0, 2 * math.pi); c.set_source_rgb(0.85, 0.87, 0.90); c.fill()
        elif beat == "c":                                                     # the first pill in: a splash
            c.set_source_rgb(1, 1, 1); c.set_line_width(1.4)
            for dx_ in (-6, -2, 2, 6):
                c.move_to(gx + dx_, gy - 25); c.line_to(gx + dx_ * 1.6, gy - 31); c.stroke()
        fx, fy, fs = HOME2["father"]; cx_, cy_, cs_ = HOME2["client"]
        if v >= 7:                                                            # v7: both heads turned to the act, on their marks
            if BACKS_RIG[0]:                                                   # v10 (Tomas 30 Nov): the backs from the rigs' parts,
                import backs_on5 as bo                                         # both to the robot (screen right), chins up
                fx_, cxx = fx + A52["men"][0], cx_ + A52["men"][1]
                if BACKS_RIG[0] >= 2:                                          # v2 (review of sheet v1): bodies from the rigs too
                    bo.client_back2(k, cxx + 18, cy_ - 36 * cs_ - 24 * cs_, cs_ * 0.80, sd=1)
                    bo.father_back2(k, fx_, fy - 36 * fs - 28 * fs, fs * 0.80, sd=1)
                else:
                    bo.client_back(k, cxx, cy_ - 36 * cs_ - 30 * cs_, cs_ * 0.80, sd=1)
                    bo.father_back(k, fx_, fy - 36 * fs - 28 * fs, fs * 0.80, sd=1)
            elif LOST3Q[0]:                                                    # v8: lost profiles, turned to the stage
                back_father3(k, fx + A52["men"][0], fy, fs, sd=-1); back_client3(k, cx_ + A52["men"][1], cy_, cs_, sd=1)
            else:
                back_father(k, fx + A52["men"][0], fy, fs, turn=-0.45); back_client(k, cx_ + A52["men"][1], cy_, cs_, turn=0.35)   # (10 off)
        else:
            back_father(k, fx + 34, fy, fs)                                    # H2's cheat: the two sit a little apart,
            back_client(k, cx_ - 24, cy_, cs_)                                 # so she shows between their heads
        cb.NO_VIG[0] = True
        try:
            cb.draw(c, layer="front")
        finally:
            cb.NO_VIG[0] = False
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        c.scale(scale, scale); view(c, *cam); cb.vignette(c)
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        HAND52[0] = 1; MOUTH52[0] = 5; GLASS52[0] = (294, 710 - 26)


# ---- 5.4 (script v10, Tomas 30 Nov: the camera frontal R2, the umbrella's dome to us; the dosed glass bubbles) ------
GLASS54 = dict(father=(214, 537), client=(334, 537), s=0.74)
CAM54 = [(270, 505, 2.8)]
BIG54 = [1.5]                             # 5.4 v3 (Tomas 30 Nov): the bubbles x1.5 (270 px: too small to follow)
SWAP54_LOW = [True]                       # 5.4 v3: the swap down in the lamp's pool on the table
RIM54 = [True]                            # 5.4 v2: the light on Mom's sleeves
REV30 = [False]                           # outside review 30 Nov (5.4 v4, 5.5 v3, 5.6 v4): holders, elbows, soft pool,
                                          # contact shadows, the granny bigger, his fingers, the shrug without marks
GRAB54 = [1.10]                           # the glove's wrist this many hand-widths back from the stem it grabs                 # R2 brought in to the table: the glasses and the gloves read


def bubbles(k, gx, gy, s, n=3, t=0.0, big=1.0):
    """The dosed glass's mark (Tomas 30 Nov): a ring on the drink and small bubbles rising in it, from the pour on.
    (gx, gy): the glass's foot (glass4's own), s its scale."""
    c = k.c
    top = gy - (16 + 16) * s                                            # glass4: the bowl from -16 up; the drink at -16 + 0.55*-16
    for i, (dx, dy, r) in enumerate(((-2.6, 2.4, 1.5), (2.0, 5.2, 1.25), (-0.4, 8.2, 1.05))[:n]):   # under the drink's surface (-32)
        c.new_path(); c.arc(gx + dx * s, top + (dy + 4 * t) * s, r * s * 2.1 * big, 0, 2 * math.pi)
        c.set_source_rgb(0.93, 0.95, 0.97); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(0.8); c.stroke()


def dome_out(k, cx, cy, r, u=1.0, squash=0.86, under=False, handle=True):
    """Mom's umbrella from outside, its dome to us (5.4: a curtain in front of the table): eight scalloped panels, the
    ribs from the tip (the ferrule, to us), a sheen; u < 1 opening (smaller, the panels slack), u > 1 the pop."""
    import umbrella_on5 as u_
    c = k.c
    rr = r * (0.45 + 0.55 * min(1.0, u))
    n = 8
    c.save(); c.translate(cx, cy); c.scale(1.0, squash)
    pts = []
    for i in range(n):
        a0 = 2 * math.pi * i / n - math.pi / 2
        pts.append((math.cos(a0) * rr, math.sin(a0) * rr))
    c.new_path()
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        sag = 0.95 if u >= 1.0 else 0.86
        if i == 0:
            c.move_to(*a)
        c.curve_to(a[0] * 0.98 + (mx - a[0]) * 0.4, a[1] * 0.98 + (my - a[1]) * 0.4, mx * sag + (b[0] - mx) * 0.2, my * sag + (b[1] - my) * 0.2, *b)
    c.close_path()
    c.set_source_rgb(*u_.CANOPY); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.6 / squash); c.stroke()
    if under:                                                           # v2 (swap test: "a ceiling, a web"): the camera is
        c.save()                                                        # low, so under the near rim the canopy's inside
        lo = [p_ for p_ in pts if p_[1] > rr * 0.2]                     # shows: a lighter band, the ribs, the shaft down to
        c.new_path(); c.move_to(-rr * 0.98, rr * 0.18)                  # Mom's duck-head handle
        c.curve_to(-rr * 0.7, rr * 1.02, rr * 0.7, rr * 1.02, rr * 0.98, rr * 0.18)
        c.curve_to(rr * 0.6, rr * 0.80, -rr * 0.6, rr * 0.80, -rr * 0.98, rr * 0.18); c.close_path()
        c.set_source_rgb(0.30, 0.30, 0.34); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(2.0 / squash); c.stroke()
        c.set_source_rgb(0.18, 0.18, 0.21); c.set_line_width(1.6)
        for xx in (-0.55, -0.2, 0.2, 0.55):
            c.new_path(); c.move_to(xx * rr * 0.9, rr * (0.80 + 0.12 * (1 - abs(xx)))); c.line_to(0, rr * 0.62); c.stroke()
        c.restore()
    for i, (px, py) in enumerate(pts):                                  # the panels: a tone each side of the rib
        c.new_path(); c.move_to(0, 0); c.line_to(px, py)
        c.set_source_rgb(0.24, 0.24, 0.27); c.set_line_width(1.8); c.stroke()
    c.save(); c.new_path(); c.arc(0, 0, rr * 0.72, -2.5, -1.3); c.set_source_rgba(0.78, 0.80, 0.86, 0.45); c.set_line_width(7); c.stroke(); c.restore()
    for (px, py) in pts:                                                # the rib tips
        c.new_path(); c.arc(px, py, 3.2, 0, 2 * math.pi); c.set_source_rgb(0.72, 0.72, 0.76); c.fill()
    c.new_path(); c.arc(0, 0, 7, 0, 2 * math.pi); c.set_source_rgb(0.72, 0.72, 0.76); c.fill_preserve()   # the ferrule, to us
    c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    c.restore()
    if under and handle:                                                # the shaft and the handle below the rim
        c.set_source_rgb(*cb.INK); c.set_line_width(5); c.new_path(); c.move_to(cx, cy + rr * 0.62 * squash); c.line_to(cx + 2, cy + rr * 1.02 * squash); c.stroke()
        c.set_source_rgb(0.55, 0.56, 0.60); c.set_line_width(3); c.new_path(); c.move_to(cx, cy + rr * 0.62 * squash); c.line_to(cx + 2, cy + rr * 1.02 * squash); c.stroke()
        hx_, hy_ = cx + 2, cy + rr * 1.02 * squash
        c.set_line_cap(1)
        for col, w_ in ((cb.INK, 9), ((0.55, 0.40, 0.24), 6)):            # the crook (the duck's neck)
            c.set_source_rgb(*col); c.set_line_width(w_); c.new_path(); c.move_to(hx_, hy_ - 4)
            c.curve_to(hx_ + 2, hy_ + 10, hx_ + 14, hy_ + 14, hx_ + 16, hy_ + 4); c.stroke()
        c.set_line_cap(0)
    if u > 1.0:                                                         # the pop: marks off the rim
        c.set_source_rgb(1, 1, 1); c.set_line_width(2.4); c.set_line_cap(1)
        for a0 in (-2.6, -2.2, -0.9, -0.5):
            x0, y0 = cx + math.cos(a0) * (rr + 8), cy + math.sin(a0) * (rr + 8) * squash
            c.new_path(); c.move_to(x0, y0); c.line_to(x0 + math.cos(a0) * 14, y0 + math.sin(a0) * 14 * squash); c.stroke()
        c.set_line_cap(0)


def contact(k, x, y, rx, a=0.38):
    """A contact shadow on the table under a glass's foot or a hand (review 30 Nov: "nothing stands on anything")."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(rx, rx * 0.28)
    g_ = cairo.RadialGradient(0, 0, 0.05, 0, 0, 1.0)
    g_.add_color_stop_rgba(0, 0, 0, 0, a); g_.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g_); c.fill(); c.restore()


def glass_c(k, x, y, s, st="full"):
    """glass4 with its contact shadow (REV30)."""
    import props_on5 as po
    if REV30[0]:
        contact(k, x, y + 1, 12 * s)
    po.glass4(k, x, y, s, st)


CAM54B = [(276, 516, 4.0)]                # REV30 round 3: b1/b2 close on the table (270 px: the swap was lost 2/2)
CAM54X = [(322, 512, 6.0)]                # round 4 (Tomas: "vienas stambus kadras, taurė per pusę kadro"): the insert
GLASS54X = [(320, 548, 2.0)]              # the dosed glass in the insert: its foot, its scale (~half the frame's height)
CAM54A = [(270, 556, 2.8)]                # round 5 (Tomas: "mažiau kupolo, daugiau krašto"; 2/2 "a wheel, a web"): lower,
                                          # the dome the top third: its scalloped rim and handle read, not the spokes
KEYS54S = [0.55]                          # round 5 (Tomas: "mažesni, šalia Tėvo"): the keys' scale (None: round 3-4's 0.9)
POOL54B = [0.78]                          # round 3 (Tomas: "pirštinės liejasi su tamsiu stalu"): the pool's centre


def keys_flat(k, x, y, s=1.0):
    """Father's keys lying ON the table (Tomas 30 Nov: "raktai nekokybiški, kaip iškarpyti, kvadratinė blogai"): the
    approved props v4 bunch (props_on5.keys v4), laid flat (the table's foreshortening), a contact shadow under it."""
    import props_on5 as po
    c = k.c
    contact(k, x, y + 14 * s, 22 * s, 0.42)
    c.save(); c.translate(x, y); c.scale(1.0, 0.62); c.rotate(-1.25)
    po.keys(k, 0, -10 * s, s * 0.9, 0.0, 0.0, v4=True)
    c.restore()


def keys54(k, fo, y=552):
    """The keys in 5.4-5.6: cabaret's hanging bunch, or (REV30) the props v4 bunch flat on the table."""
    if REV30[0] and KEYS54S[0] is not None:                             # small, by his hand, at the light's edge
        keys_flat(k, fo["hands"][1][0] - 14, 560, KEYS54S[0])
    elif REV30[0]:
        keys_flat(k, fo["hands"][1][0] - 2, 566, 0.9)
    else:
        cb.keys(k, fo["hands"][1][0] - 6, y, 1.0)


def pool54(k, cx, cy, rx, ry, peak=0.42):
    """The lamp's pool on the table, soft (review 30 Nov: "a white oval, a software effect"): no white, a wide falloff."""
    c = k.c
    c.save(); c.translate(cx, cy); c.scale(rx, ry)
    g_ = cairo.RadialGradient(0, 0, 0.05, 0, 0, 1.0)
    g_.add_color_stop_rgba(0, 0.80, 0.77, 0.69, peak); g_.add_color_stop_rgba(0.45, 0.74, 0.71, 0.63, peak * 0.62)
    g_.add_color_stop_rgba(1, 0.70, 0.67, 0.60, 0.0)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g_); c.fill(); c.restore()


def _knit54(k):
    """Mom's sign on the curtain (the swap test: "whose arms?"; script: "the knitting, an arm long now, over its handle"):
    her red knitting, long now, hung over the dome's rim, its needles through the top, the yarn running off to the floor."""
    import props_on5 as po
    import mom_on5 as m5_
    po.knitting(k, 188, 470, 1.0, 0.10, rows=9)                       # left of the dosed glass (214): it stays clear
    if REV30[0]:                                                        # round 6 (Tomas: "suminkštinti siūlą"; 2/2 "a stiff red
        m5_.yarn(k, [(200, 530), (212, 552), (210, 578), (194, 598), (182, 622),   # pole"): slack, a loose S down to
                     (186, 650), (204, 676), (222, 700), (236, 740)], 2.4)        # the floor, thinner
    else:
        m5_.yarn(k, [(200, 530), (192, 560), (184, 600), (180, 640), (178, 690)], 3.0)


def _glove_arm(k, sx, sy, hx, hy, w=11.0, grab=True, arm=1):
    """Mom's arm from under the dome's rim: her coat's sleeve to the wrist, her black glove (hands_ps, a lady's glove)."""
    import hands_ps as hp
    import mom_on5 as m5_
    c = k.c
    dx, dy = hx - sx, hy - sy; n = math.hypot(dx, dy) or 1.0
    hx, hy = hx - dx / n * w * GRAB54[0], hy - dy / n * w * GRAB54[0]    # (hx, hy) given is what she grabs: the wrist backs off
    wx, wy = hx - dx / n * w * 0.55, hy - dy / n * w * 0.55
    if REV30[0]:                                                        # review 30 Nov ("poles"): two bones, the elbow out
        L = math.hypot(wx - sx, wy - sy); bone = L * 0.56                 # (away from the middle), upper arm wider
        h_ = math.sqrt(max(0.0, bone * bone - (L / 2) ** 2))
        ux_, uy_ = (wx - sx) / L, (wy - sy) / L
        px_, py_ = -uy_, ux_
        if py_ < 0:                                                       # the elbow sags below the reach (onto a table)
            px_, py_ = -px_, -py_
        ex, ey = (sx + wx) / 2 + px_ * h_, (sy + wy) / 2 + py_ * h_
        for col, k_ in ((cb.INK, 3), (m5_.SLEEVE, 0)):
            c.set_source_rgb(*col); c.set_line_cap(1); c.set_line_join(1)
            c.set_line_width(w * 1.15 + k_); c.new_path(); c.move_to(sx, sy); c.line_to(ex, ey); c.stroke()
            c.set_line_width(w * 0.88 + k_); c.new_path(); c.move_to(ex, ey); c.line_to(wx, wy); c.stroke()
        c.set_source_rgb(0.12, 0.12, 0.14); c.set_line_width(1.4)        # the elbow's crease
        c.new_path(); c.move_to(ex - px_ * w * 0.1 - ux_ * 3, ey - py_ * w * 0.1 - uy_ * 3); c.line_to(ex - px_ * w * 0.45, ey - py_ * w * 0.45); c.stroke()
        sx, sy = ex, ey                                                   # (the rim light along the forearm only)
    else:
        for col, ww in ((cb.INK, w * 0.95 + 3), (m5_.SLEEVE, w * 0.95)):
            c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1)
            c.new_path(); c.move_to(sx, sy); c.line_to(wx, wy); c.stroke()
    if RIM54[0]:                                                        # v2 (swap test: "a dark X" at 270): the table lamp's
        nx_, ny_ = -dy / n, dx / n                                      # light along the sleeve's lower edge
        if ny_ < 0:
            nx_, ny_ = -nx_, -ny_
        c.set_source_rgba(0.82, 0.80, 0.74, 0.9); c.set_line_width(2.2)
        c.new_path(); c.move_to(sx + nx_ * w * 0.42, sy + ny_ * w * 0.42); c.line_to(wx + nx_ * w * 0.42, wy + ny_ * w * 0.42); c.stroke()
    c.set_line_cap(0)
    og = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.06, 0.06, 0.07), "shine": True}
    try:
        hp.draw(k, "grab" if grab else "quiet", hx, hy, w, (0.06, 0.06, 0.07), (dx / n, dy / n), arm)
    finally:
        hp.GLOVE[0] = og
    return (wx, wy)


def shot54(beat, out, scale=2):
    """5.4 (script v10): the booth frontal (R2), Father and the Client to the stage (behind us). a: the umbrella pops open
    in front of the table, a curtain over the men; b: under its rim two black gloves (Mom's, her coat's sleeves, the red
    thread off the rim) swap the glasses: the dosed one (bubbles) crosses to the Client's place; c: shut and gone, the
    glasses swapped, the granny shuffles past, knitting."""
    import props_on5 as po
    import mom_on5 as m5_
    cam = CAM54B[0] if (REV30[0] and beat in ("b1", "b2")) else (CAM54X[0] if beat == "bx" else CAM54[0])
    if REV30[0] and beat == "a" and KEYS54S[0] is not None:
        cam = CAM54A[0]
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    G = GLASS54
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            try:
                gl_ = REV30[0] and beat == "c"                          # review 30 Nov: their eyes drop to the granny passing
                fo = dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "hard", (0.55, 0.75) if gl_ else (0.35, -0.35))
            finally:
                dc.RING_ON[0] = ring
            cx_, cs_ = cb.R_HOME["client"]
            co.client(k, cx_, 615, cs_, "open", "suspicious" if beat != "c" else "plain", look=(-0.3, 0.8) if gl_ else (-0.4, -0.35), roll=False, badge=False)
          on5_hands.check("5.4" + beat, 4, [2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        if beat != "bx":                                                 # (the insert: out of its frame, not cut)
            keys54(k, fo)
        (fx0, fy0), (cx0, cy0), gs = G["father"], G["client"], G["s"]
        if beat == "a":
            glass_c(k, fx0, fy0, gs, "full"); bubbles(k, fx0, fy0, gs, big=BIG54[0])
            glass_c(k, cx0, cy0, gs, "full")
            dome_out(k, 270, 420, 128, u=1.15, under=True)              # the pop: over the men, the table clear under it
            _knit54(k)                                                  # (REV30: no glove here, 2/2 "floating"; whose
                                                                        # umbrella is 5.4c's reveal, both viewers' screenshot)
        elif beat == "bx":                                               # round 4: between b1 and b2, close: the dosed glass
            import hands_ps as hp                                        # carried in her glove, the bubbles big, the glove and
            pool54(k, 322, 556, 70, 16, POOL54B[0])                      # a short cuff from the frame's top-left edge (the
            dome_out(k, 270, 410, 128, u=1.0, under=True, handle=False)   # canon's edge rule), the dome's rim over it
            gx, gy, gsx = GLASS54X[0]
            contact(k, gx, gy + 10, 12 * gsx, 0.30)                      # (lifted: its shadow below it, apart)
            po.glass4(k, gx, gy, gsx, "full"); bubbles(k, gx, gy, gsx, t=0.4, big=1.0)
            wg = 11.0 * gsx / gs                                         # the glove at the glass's scale
            tx, ty = gx - 3 * gsx, gy - 6 * gsx
            u_ = (0.62, 0.78)
            hx_, hy_ = tx - u_[0] * wg * GRAB54[0], ty - u_[1] * wg * GRAB54[0]
            sx_, sy_ = 272, 438                                          # off the frame's top-left edge
            wx_, wy_ = hx_ - u_[0] * wg * 0.55, hy_ - u_[1] * wg * 0.55
            for col, ww in ((cb.INK, wg * 1.0 + 3), (m5_.SLEEVE, wg * 1.0)):
                c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1)
                c.new_path(); c.move_to(sx_, sy_); c.line_to(wx_, wy_); c.stroke()
            c.set_line_cap(0)
            if REDCUFF54[0]:                                             # v10 (whole-scene cold: "the hostess's glove" 2/2;
                c.set_source_rgb(*m5_.RED); c.set_line_width(wg * 1.0); c.set_line_cap(1)   # Mom's and Sofia's black
                c.new_path(); c.move_to(sx_, sy_); c.line_to(wx_, wy_); c.stroke(); c.set_line_cap(0)   # gloves alike): her
                nx_, ny_ = -u_[1], u_[0]                                 # sleeve a red knitted cuff (her hat's knit), ribs
                L_ = math.hypot(wx_ - sx_, wy_ - sy_)
                c.set_source_rgb(*m5_.RED_DARK); c.set_line_width(1.6)
                for i_ in range(1, int(L_ / 7)):
                    qx, qy = sx_ + u_[0] * i_ * 7, sy_ + u_[1] * i_ * 7
                    c.new_path(); c.move_to(qx - nx_ * wg * 0.42, qy - ny_ * wg * 0.42); c.line_to(qx + nx_ * wg * 0.42, qy + ny_ * wg * 0.42); c.stroke()
            else:
                m5_.yarn(k, [(sx_ - 4, sy_ + 6), (wx_ - 10, wy_ - 12), (wx_ - 2, wy_ - 4)], 2.6)   # her red thread along the cuff
            og = hp.GLOVE[0]
            try:
                hp.GLOVE[0] = {"shade": (0.62, 0.60, 0.56), "shine": False}
                hp.draw(k, "grab", hx_, hy_, wg * 1.14, (0.62, 0.60, 0.56), u_, -1)
                hp.GLOVE[0] = {"shade": (0.06, 0.06, 0.07), "shine": True}
                hp.draw(k, "grab", hx_, hy_, wg, (0.06, 0.06, 0.07), u_, -1)
            finally:
                hp.GLOVE[0] = og
        elif beat in ("b1", "b2"):                                       # REV30 (5.4b's arms "pipes" a third time: change the
            import hands_ps as hp                                        # gesture): only her cuffs and gloves from under the
            pool54(k, 274, 540, 96, 20, POOL54B[0])                      # rim (the rim is the frame's edge), no crossing, two
            keys54(k, fo)                                                # (over the pool: their gold stays gold)
            if beat == "b1":                                             # beats: b1 the dosed glass lifted from Father's place;
                held = [((190, 488), (0, 0), (228, 526), True)]      # b2 set at the Client's, the clean one at Father's
                glass_c(k, cx0 - 2, cy0, gs, "full")
            else:
                held = [((360, 488), (0, 0), (326, cy0), True), ((190, 488), (0, 0), (224, fy0), False)]
            def _wrist(sx_, sy_, glx, gly):                              # the glove's centre: back from the stem along the
                tx, ty = glx + (3 if sx_ > glx else -3) * gs, gly - 6 * gs                               # forearm by GRAB54 hand widths; the wrist behind it
                d_ = (tx - sx_, ty - sy_); n_ = math.hypot(*d_); u_ = (d_[0] / n_, d_[1] / n_)
                hx_, hy_ = tx - u_[0] * 11.0 * GRAB54[0], ty - u_[1] * 11.0 * GRAB54[0]
                return u_, (hx_, hy_), (hx_ - u_[0] * 11 * 0.55, hy_ - u_[1] * 11 * 0.55)
            for (sx_, sy_), _, (glx, gly), _ in held:                    # the sleeves first: the dome comes over their tops
                u_, _, (wx_, wy_) = _wrist(sx_, sy_, glx, gly)
                for col, ww in ((cb.INK, 13.5), (m5_.SLEEVE, 10.5)):
                    c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1)
                    c.new_path(); c.move_to(sx_, sy_); c.line_to(wx_, wy_); c.stroke()
                c.set_line_cap(0)
            dome_out(k, 270, 410, 128, u=1.0, under=True, handle=False)
            _knit54(k)
            og = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.06, 0.06, 0.07), "shine": True}
            try:
                for (sx_, sy_), (gx_, gy_), (glx, gly), dosed in held:
                    if dosed:
                        if beat == "b1":                                 # lifted: no shadow under it, the shadow left on the table
                            contact(k, fx0, fy0 + 1, 12 * gs, 0.22)
                            po.glass4(k, glx, gly, gs, "full")
                        else:
                            glass_c(k, glx, gly, gs, "full")
                        bubbles(k, glx, gly, gs, t=0.3 if beat == "b2" else 0.0, big=BIG54[0])
                    else:
                        glass_c(k, glx, gly, gs, "full")
                    u_, (hx_, hy_), _ = _wrist(sx_, sy_, glx, gly)
                    og2 = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.62, 0.60, 0.56), "shine": False}   # the lamp's rim: a light
                    try:                                                                     # glove a size up, under the black one
                        hp.draw(k, "grab", hx_, hy_, 12.6, (0.62, 0.60, 0.56), u_, 1 if sx_ > 270 else -1)
                    finally:
                        hp.GLOVE[0] = og2
                    hp.draw(k, "grab", hx_, hy_, 11.0, (0.06, 0.06, 0.07), u_, 1 if sx_ > 270 else -1)
            finally:
                hp.GLOVE[0] = og
            m5_.yarn(k, [(200, 512), (204, 506), (208, 500)], 2.6)       # her thread up under the rim, to her
        elif beat == "b":
            dome_out(k, 270, 410, 128, u=1.0, under=True, handle=False)   # (its handle would cross the swap)
            _knit54(k)
            if SWAP54_LOW[0] and REV30[0]:
                pool54(k, 270, 554, 104, 19)
                pf, pc = (296, 562), (244, 564)
            elif SWAP54_LOW[0]:                                            # v3 (Tomas 30 Nov): down on the table, in the lamp's
                c.save(); c.translate(270, 552); c.scale(96, 15)                # pool: black gloves on a light ground (270 px: "a dark X")
                g_ = cairo.RadialGradient(0, 0, 0.1, 0, 0, 1.0)
                g_.add_color_stop_rgba(0, 0.96, 0.93, 0.84, 0.78); g_.add_color_stop_rgba(0.7, 0.90, 0.86, 0.76, 0.45); g_.add_color_stop_rgba(1, 0.9, 0.86, 0.76, 0.0)
                c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g_); c.fill(); c.restore()
                pf, pc = (296, 562), (244, 564)
            else:
                pf, pc = (292, 520), (250, 522)                          # mid-swap, the arms crossed: the dosed glass (bubbles)
            glass_c(k, pc[0], pc[1], gs, "full")                       # already right of the middle, the clean one left
            _glove_arm(k, 330 if REV30[0] else 306, 500 if SWAP54_LOW[0] else 488, pc[0], pc[1] - 8 * gs, arm=1)   # (the right arm under, the left over it)
            glass_c(k, pf[0], pf[1], gs, "full"); bubbles(k, pf[0], pf[1], gs, big=BIG54[0])
            wl = _glove_arm(k, 210 if REV30[0] else 234, 500 if SWAP54_LOW[0] else 488, pf[0], pf[1] - 8 * gs, arm=-1)
            m5_.yarn(k, [(200, 512), (214, 506), (232, 500), (wl[0] - 4, wl[1] - 2)], 2.6)   # v2: the thread from her knitting to her wrist
            on5_hands.check("5.4b with Mom's gloves", 6, [2, 2, 2])     # (Tomas 30 Nov: her gloves are a canon row; in the gate)
        else:
            glass_c(k, fx0, fy0, gs, "full")                           # swapped: the bubbles now at the Client's place
            glass_c(k, cx0, cy0, gs, "full"); bubbles(k, cx0, cy0, gs, t=0.5, big=BIG54[0])
            if REV30[0]:                                                 # review 30 Nov: bigger, up off the frame's edge
                m5_.granny(k, 304, 676, 0.42, "g_cane", "sweet", (-0.6, 0.0), brolly="cane", knit=True)
            else:
                m5_.granny(k, 300, 706, 0.34, "g_cane", "sweet", (-0.6, 0.0), brolly="cane", knit=True)
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


POSE55 = [(-10, 5, 60, -150)]            # 5.5: his right arm: the elbow out and down, the glass up at his chin, toward her
CAM55 = [(318, 470, 2.25)] 
CAM55B = [(306, 472, 2.05)]               # REV30: a little wider and left, Father whole in the frame
               # 5.5: the Client and Sofía (R2 brought in)


def shot55(out, scale=2):
    """5.5 (script v10): the Client lifts the glass to her, "To the lady." The glass in his hand is the dosed one (the
    bubbles); Sofía at his side, her eyes on it, wide. Father beside him, eyes to the stage."""
    import props_on5 as po
    cam = CAM55B[0] if REV30[0] else CAM55[0]
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    G = GLASS54
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            try:
                fo = dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "hard", (0.35, -0.35))
            finally:
                dc.RING_ON[0] = ring
            sx, sfeet, ss = cb.R_HOME["sofia_booth"]
            sf.sofia(k, sx + 18, sfeet, ss, "low", "surprised", (-1.0, 0.2), gown=True)   # behind: his toast comes in front
            cx_, cs_ = cb.R_HOME["client"]
            o = co.client(k, cx_, 615, cs_, POSE55[0], "warm", look=(0.8, -0.1), roll=False, badge=False)
            gh = o["hands"][1]

            def glass_in(c_, w, a):                                      # upright in his fist, the foot under it
                c_.save(); c_.rotate(-a)
                gsc = 2.3 * w / 42.0
                po.glass4(k, 0, 0.9 * w + 2, gsc, "full"); bubbles(k, 0, 0.9 * w + 2, gsc, t=0.3, big=1.5)
                c_.restore()
            _held_in_hand(k, gh[0], gh[1], glass_in, shape="grab" if REV30[0] else None)
          on5_hands.check("5.5", 4, [2, 2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        keys54(k, fo)
        glass_c(k, G["father"][0], G["father"][1], G["s"], "full")    # the clean one, by Father
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


CAM56 = [(384, 470, 3.6)]                 # v2 (Tomas 30 Nov): close on the two of them, her finger the action
LOOK56 = [(0.0, 0.0)]                     # v2: her eyes to us (the hall is behind the camera)
TEMPLE56 = [(0.78, -0.30)]                # v2: the temple's front (beyond his eye, under his hairline)
CAM56C = [(344, 472, 2.8)]                # REV30 b: his overshoot away from her in frame
CAM56B = [(360, 472, 3.0)]                # 5.6b: a little wider and left: his bounce in frame
SHRUG56 = [0.10]                          # 5.6 v3: her shrug (radians, about her far hip)
TILT56 = [0.38]                           # 5.6: how far the Client has slid toward her (radians, about his seat)


def shot56(out, scale=2, beat=None):
    """5.6 (script v10): he nods off smiling and slides onto her shoulder; she checks who noticed (her eyes to the room)
    and props him upright with one finger at his temple. The empty glass on the table in front of him."""
    import props_on5 as po
    cam = CAM56[0] if beat != "b" else (CAM56C[0] if REV30[0] else CAM56B[0])
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    G = GLASS54
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        sf.GLOVE_SHAPE[0] = "quiet"
        try:
          with hands_lr.shot(), on5_hands.people():
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            try:
                fo = dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "hard", (0.35, -0.35))
            finally:
                dc.RING_ON[0] = ring
            cx_, cs_ = cb.R_HOME["client"]
            tilt = TILT56[0] if beat != "b" else (-0.16 if REV30[0] else -0.06)                  # b: bounced upright off her shoulder
            c.save(); c.translate(cx_, 600); c.rotate(tilt); c.translate(-cx_, -600)   # slid toward her, from the seat
            wl = co.FACES["warm"]; co.FACES["warm"] = dict(wl, lid=0.86)   # asleep, smiling: his warm smile, the lids down
            try:
                o = co.client(k, cx_, 615, cs_, "open", "warm", look=(0.0, 0.6), roll=False, badge=False)
            finally:
                co.FACES["warm"] = wl
            c.restore()
            hx0, hy0 = o["head"]                                        # his head, in the frame (the rotation applied)
            ux, uy = hx0 - cx_, hy0 - 600
            ca, sa = math.cos(tilt), math.sin(tilt)
            hx, hy = cx_ + ux * ca - uy * sa, 600 + ux * sa + uy * ca
            sx, sfeet, ss = cb.R_HOME["sofia_booth"]
            sx += 40                                                    # (5.5: +18) her shoulder under his head
            bt = -300 * 1.02 + 78
            if beat is None:                                            # v1/v2: the finger at his temple (misread twice)
                hr_ = 48.5 * co.HEAD * cs_
                tx, ty = hx + TEMPLE56[0][0] * hr_, hy + TEMPLE56[0][1] * hr_
                lt = ((tx - sx) / ss, (ty - sfeet) / ss - (bt + 14))
                pose = _sofia_pose("_56", lt, (34, 70))
                import sofia_on5 as sfo
                shapes = ("point", "quiet")
                orig = sfo._gloved_arm

                def arm(k_, sx_, sy_, a1, a2, seed, ln=48, w=17):
                    sfo.GLOVE_SHAPE[0] = shapes[0 if sx_ < 0 else 1]
                    return orig(k_, sx_, sy_, a1, a2, seed, ln, w)
                sfo._gloved_arm = arm
                try:
                    sf.sofia(k, sx, sfeet, ss, pose, "unimpressed", LOOK56[0], gown=True)
                finally:
                    sfo._gloved_arm = orig; sfo.GLOVE_SHAPE[0] = "quiet"
                import hands_ps as hp_
                og = hp_.GLOVE[0]; hp_.GLOVE[0] = {"shade": (0.30, 0.30, 0.34), "shine": True}

                def forearm(c_, w, a):
                    c_.set_line_cap(1)
                    for col_, ww in ((cb.INK, w * 0.95 + 3), (sf.GLOVE5, w * 0.95)):
                        c_.set_source_rgb(*col_); c_.set_line_width(ww); c_.new_path(); c_.move_to(-w * 0.2, 0); c_.line_to(-w * 3.2, 0); c_.stroke()
                    c_.set_line_cap(0)
                try:
                    _held_in_hand(k, tx, ty, forearm)
                finally:
                    hp_.GLOVE[0] = og
            else:                                                       # v3 (Tomas 30 Nov): she shrugs him off, no hands
                pose = _sofia_pose("_56s", (-30, 74), (34, 70))         # both hands quiet, low
                c.save()
                if beat == "b":                                         # the near shoulder up: her body tipped about the far hip
                    px_, py_ = sx + 30 * ss, sfeet - 120 * ss
                    c.translate(px_, py_); c.rotate(-SHRUG56[0] * (2.0 if REV30[0] else 1.0)); c.translate(-px_, -py_)
                    if REV30[0]:
                        c.translate(0, -6 * ss)                         # the shoulder up, not only tipped
                fb_ = ("sideeye", (-1.0, 0.1)) if REV30[0] else ("unimpressed", LOOK56[0])   # REV30: b's face turns to him
                sf.sofia(k, sx, sfeet, ss, pose, fb_[0] if beat == "b" else "knowing", fb_[1] if beat == "b" else LOOK56[0], gown=True)
                c.restore()
                if beat == "b" and not REV30[0]:                                         # the shrug and the bounce, in marks
                    shx, shy = sx - 40 * ss, sfeet + (bt + 4) * ss
                    c.set_source_rgb(1, 1, 1); c.set_line_width(2.2); c.set_line_cap(1)
                    for i_ in range(3):
                        c.new_path(); c.move_to(shx - 6 - i_ * 5, shy - 8 - i_ * 3); c.line_to(shx - 12 - i_ * 5, shy - 15 - i_ * 3); c.stroke()
                    for i_, (dx_, dy_) in enumerate(((30, -8), (33, 4), (30, 16))):     # his bounce: arcs on her side of his
                        c.new_path(); c.arc(hx + dx_ * cs_ * 1.6, hy + dy_ * cs_ * 1.6, 6, -0.9, 0.9); c.stroke()   # head, where he came from
                    c.set_line_cap(0)
          on5_hands.check("5.6", 4, [2, 2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        if not (REV30[0] and beat == "b"):                                # (5.6b: they would be cut at the edge)
            keys54(k, fo)
        glass_c(k, G["father"][0], G["father"][1], G["s"], "full")
        glass_c(k, G["client"][0], G["client"][1], G["s"], "empty")   # his: drunk down
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


# ---- 5.3 (script v9): the stage. a: medium, she catches the cap without looking; b: close, the wink and the hush ------
from kit import INK as kit_INK
R52 = dict(cam=(228, 486, 2.5), sofia=(158, 578, 0.50), lean=0.07,
           look=(0.95, -0.3),                 # both men: one target, the stage, away from her side (cold test 1: "at the viewer")
           client={"a": "suspicious", "b": "shock", "c": "relief"},   # the throw (her pop under it), the catch
           hand={"a": (30, 34), "b": (52, 80), "c": (44, -2)})


def shot52r(beat, out, scale=2, v=6):
    """5.2 v6 (Tomas 30 Nov: "kaip Dad ir the Client nematys, kad Sofia pila nuodus, kai ziuri tiesiai i ja?"): the
    booth FRONTAL (the reverse, R): Father and the Client face us with their eyes on the stage, past our shoulders, the
    same in all three beats; Sofia at the booth's end by Father's elbow, out of their eyeline, her eyes on them. The
    script's cover (every head to the stage; nobody in the booth turns) is now in the picture. The bottle, the one
    hand, the cork and the drops are 5.2 v5's (_poison52_v5); Father's glass is the left one (cx - 56)."""
    import props_on5 as po
    cam = R52["cam"]
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    PROPS52[0] = 5; cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    tcx, tcy = cb.R_BOOTH["table"][0], 540
    glass_f, glass_c = (tcx - 56, tcy - 3), (tcx + 64, tcy - 3)
    GS = 0.78
    GLASS52[0] = (glass_f[0], glass_f[1] - 42 * GS)
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        drops = []
        SX, SF, SS = R52["sofia"]
        pose = _sofia_pose("_52r" + beat, (-34, 70), R52["hand"][beat])
        face = {"a": "unimpressed", "b": "surprised", "c": "knowing"}[beat]
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        sf.GLOVE_SHAPE[0] = "quiet"
        try:
          with hands_lr.shot(), on5_hands.people():
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            try:
                fo = dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "hard", R52["look"])
            finally:
                dc.RING_ON[0] = ring
            cx_, cs_ = cb.R_HOME["client"]
            co.client(k, cx_, 615, cs_, "open", R52["client"][beat], look=R52["look"], roll=False, badge=False)   # he reacts to the ACT
            import sofia_on5 as sfo
            shapes = ("quiet", "grab")
            orig = sfo._gloved_arm

            def arm(k_, sx, sy, a1, a2, seed, ln=48, w=17):
                sfo.GLOVE_SHAPE[0] = shapes[0 if sx < 0 else 1]
                return orig(k_, sx, sy, a1, a2, seed, ln, w)
            sfo._gloved_arm = arm
            try:
                so_ = sf.sofia(k, SX, SF, SS, pose, face, (0.9, 0.25), gown=True, lean=R52["lean"])
            finally:
                sfo._gloved_arm = orig; sfo.GLOVE_SHAPE[0] = "quiet"
            (lx, ly), (rx, ry) = so_["hands"]
            hx_, hy_ = so_["head"]
            _poison52_v5(k, beat, so_, pose, SS, hx_, hy_, rx, ry, drops)
          on5_hands.check("5.2%s v6" % beat, 4, [2, 2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        po.lamp_pool(k, tcx, tcy - 2, 1.0, True, 70)
        cb.keys(k, fo["hands"][1][0] - 6, 552, 1.0)
        po.glass4(k, glass_f[0], glass_f[1], GS, "full"); po.glass4(k, glass_c[0], glass_c[1], GS, "full")
        for (px, py, rot) in drops:
            c.save(); c.translate(px, py); c.scale(1.35, 1.35); c.translate(-px, -py)
            c.new_path(); c.move_to(px, py - 3); c.curve_to(px + 2, py - 0.3, px + 2, py + 2, px, py + 2.1)
            c.curve_to(px - 2, py + 2, px - 2, py - 0.3, px, py - 3); c.close_path()
            c.set_source_rgb(0.80, 0.83, 0.87); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.2); c.stroke()
            c.restore()
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True; GLASS52[0] = (294, 710 - 26); PROPS52[0] = False


CAP3 = [22, 1.6]
FORKS10 = [("head", -55.3, -34.5, -2.584),   # the cap's top-left corner: tines down-right at it (2-3 px at 270)
           ("head", 48.6, 137.6, 0.347),    # her right side at the lower button: tines in from the right (3-5 px)
           ("hand", -17.5, 0.9, 3.092)]     # the hanging hand's outer edge: level, tines at it (2-3 px)
NEAR8 = [(70, 190)]
V4CAM = [(6, 76, 6.4)]                # v4 5.3b: (dx from Pam, height over her feet, zoom): the face and both open hands                       # v3: the cap's distance along the hand and its size
HUSH2_OUT = [-1]
HUSH3 = [(-4, 19)]                     # v3: the hush hand (screen-aligned) placed so the fingertip lands on the closed lips
HUSH2 = [(-6, 20)]                     # v2 hush target: (x, y below Pam's body top)


def shot53(beat, out, scale=2, v=1):
    """a (H3): Pam at the board, forks round her, her right hand up (bare, Pierrot v3): the cap caught (grab), her eyes on the house, not
    on it; the robot's next fork waits, APPROVE?. b (close, Tomas: "du kadrai: vidutinis + stambus"): the wink (the
    lid behind the lens, pam_on5.wink) and her finger on her lips (`hush`: point, the forearm from below, the finger
    across the lips and clear of the eyes; the episode's pending row, drawn variant 3 of 29 Nov)."""
    import pam_mf as pmf
    import hands_ps as hp
    BT = pmf.BT
    x, feet, s_ = cb.HOME["pam"]
    up = pmf.ik(1, 70, BT - 120)                                               # her right hand up, over her shoulder
    if v >= 2:                                                                 # v2 (hands audit 30 Nov): in reach, the elbow bent
        up = pmf.ik(1, 66, BT - 66)
    if beat == "a":
        cam = (300, 360, 1.85)
        pm5.POSES["_53a"] = (pmf.ik(-1, -92, BT + 2) + up, ("palm", "grab"))
        pose, look = "_53a", (-0.8, 0.2)
    elif v >= 4:                                   # v4 (Tomas 30 Nov: the hush does not work, script changed): the trick. The
        cam = (x + V4CAM[0][0], feet - V4CAM[0][1], V4CAM[0][2])   # wink, and both hands open to us: the caught hand empty,
        pm5.POSES["_53b"] = (pmf.ik(-1, -92, BT + 2) + up, ("spread", "spread"))   # the cap gone (ta-da)
        pose, look = "_53b", (0.0, 0.0)
    else:
        cam = (x + 8, feet - 96, 6.0)
        hush = (-8, BT + 8) if v < 2 else (HUSH2[0][0], BT + HUSH2[0][1]) if v < 3 else (HUSH3[0][0], BT + HUSH3[0][1])                             # v2: the fingertip below the glasses
        pm5.POSES["_53b"] = (_sik(-40, BT + 14, hush[0], hush[1], ln=48, out=1 if v < 2 else HUSH2_OUT[0]) + up, ("point" if v < 3 else "hush", "grab"))
        pose, look = "_53b", (0.0, 0.0)
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; pm5.V4[0] = True; cb.PANEL[0] = True; pm5.HANDS5[0] = v if v >= 2 else 0
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            pm5.board3(k, x, feet + 6, s_, top=470)
            o = pm5.pierrot(k, x, feet, s_, pose, "neutral", look, mouth="M" if v >= 3 and beat == "b" else None)
            forks2(k, o, s_, clear=v >= 2, v3=v >= 3)
            rx, rf, rs = cb.HOME["robot"]
            pm5.fakir(k, rx, rf, rs, (0.0, 0, 0, (-20, 0), (60, 40)), "approve", side=-1)
            hx, hy = o["head"]
            gx, gy = o["hands"][1]                                             # the cap in her right hand, the fingers over it
            if v >= 4 and beat == "b":
                pass                                                           # v4: the cap vanished, the hand open and empty
            elif v >= 3:
                (ddx, ddy), _a = hp.DIRS[1]; nn = math.hypot(ddx, ddy) or 1.0   # in the C, along the hand, its top
                cap3(k, gx + ddx / nn * CAP3[0] * s_, gy + ddy / nn * CAP3[0] * s_, s_ * CAP3[1], 0.25)   # showing past the fingers
            else:
                cap_(k, gx + 4 * s_, gy - 16 * s_, s_ * 2.0, 0.3)
            hp.redraw_at(k, gx, gy)
            if beat == "b":
                pm5.wink(k, hx, hy, s_, 1)
                if v >= 4:
                    pass
                elif v >= 2:                                                     # v2: the forearm up over the ruff, cuff, hand
                    pm5.front_arm(k, 0, s_)
                else:
                    hp.redraw_at(k, *o["hands"][0])                           # the finger over her lips, over the ruff
          on5_hands.check("5.3" + beat, 2, exact=v >= 2)
        finally:
            hands_v4.disable(); pm5.HANDS5[0] = 0
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        c.scale(scale, scale); view(c, *cam); cb.vignette(c)
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; pm5.V4[0] = False; cb.PANEL[0] = False


def main2(d):
    shot2("5.1", "%s/on5_board_5.1_v2.png" % d)
    shot2("5.5", "%s/on5_cabaret_cam_H1_5.5_v2.png" % d, sofia="booth")
    rev_shot("%s/on5_cabaret_cam_R1_5.1_v2.png" % d, sofia="door")
    rev_shot("%s/on5_cabaret_cam_R1_v2.png" % d)
    rev_shot("%s/on5_cabaret_cam_R2_v2.png" % d, cam="R2")
    rev_shot("%s/on5_cabaret_cam_R3_v2.png" % d, cam="R3")
    set_sheet2("%s/on5_cabaret_set_v2.png" % d)
    g = globals()
    old = g["PLAN"], g["SETUPS"], g["SHOTS"]
    g["PLAN"], g["SETUPS"], g["SHOTS"] = PLAN2, SETUPS2, SHOTS2
    try:
        plan_sheet("%s/on5_cabaret_plan_v2.png" % d, "THE CABARET'S HALL v2  -  top-down plan, H setups and the reverse R (29 Nov)",
                   "Every zone visited: A (5.1, 5.3, 6.1b), B (most), C (5.1), D (5.10, 6.1a, 6.2), E (5.4, 5.7), F (5.1, 6.4), G (6.4-6.7)")
    finally:
        g["PLAN"], g["SETUPS"], g["SHOTS"] = old
    blocking_sheet("%s/on5_cabaret_blocking_5.1_v2.png" % d, "%s/on5_board_5.1_v2.png" % d,
                   "5.1 BLOCKED v2  -  H1 from behind the booth; the faces are in the reverse (29 Nov)",
                   ["What the wide must read on a phone, in this order:",
                    "1  the act in the spot, the brightest thing: Pam (Pierrot)",
                    "    at the board, four forks round her face and hands;",
                    "    the robot (the fakir) with the next fork: APPROVE?",
                    "2  every head to the stage (the yellow lines): the booth's",
                    "    backs, the patrons (the guards: R1, at the booth's ends)",
                    "3  the booth from behind: Father's grey hair, the Client,",
                    "    the lion on the crest, the keys hung by Father (gold)",
                    "4  Sofia in at the entrance (the gown, hip), eyes on the booth",
                    "5  the red thread: clear over the threshold, then one way,",
                    "    under the booth to Mom's empty table",
                    "",
                    "Depth: FG the banquette's back, MG the booth's people, the",
                    "guards, the patrons on their arc, BG the stage and pilasters.",
                    "Faces: Sofia (58) and Pam (232) only; nobody in the rail.",
                    "The booth's faces: R1-R3, the reverse (5.4-5.9, 6.2-6.7)."],
                   [(306, 600), (196, 610)], (232, 300))


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "2":
    main2(sys.argv[1]); print("ok v2")


# ---- 5.3 in motion (Tomas 30 Nov: "animate 5.3, test motion"): the catch, the hand shut, a puff, both hands open empty
A53_N = 48                                  # 1.6 s at 30 fps; the cut to the close framing at A53_CUT
A53_CUT = 18


def _lerp_pose(p0, p1, u):
    u = max(0.0, min(1.0, u)); u = u * u * (3 - 2 * u)
    return tuple(a + (b - a) * u for a, b in zip(p0, p1))


def _puff(k, x, y, s, u):
    """A small stage puff at the fist: soft rings opening and fading, four sparkles out (u 0..1)."""
    c = k.c
    for i, (dx, dy, r) in enumerate(((0, 0, 10), (-9, -6, 7), (9, -5, 7), (0, -12, 6), (-6, 6, 6), (7, 6, 6))):
        rr = r * s * (0.6 + 1.1 * u)
        c.new_path(); c.arc(x + dx * s * (0.6 + u), y + dy * s * (0.6 + u), rr, 0, 2 * math.pi)
        c.set_source_rgba(0.92, 0.92, 0.94, 0.85 * (1 - u)); c.fill_preserve()
        c.set_source_rgba(0.25, 0.25, 0.28, 0.7 * (1 - u)); c.set_line_width(1.2 * s); c.stroke()
    c.set_source_rgba(1, 1, 1, 1 - u * 0.8); c.set_line_width(1.6 * s); c.set_line_cap(1)
    for a in (-2.4, -1.6, -0.8, 0.2):
        r0, r1 = (14 + 16 * u) * s, (20 + 22 * u) * s
        c.move_to(x + math.cos(a) * r0, y + math.sin(a) * r0); c.line_to(x + math.cos(a) * r1, y + math.sin(a) * r1); c.stroke()
    c.set_line_cap(0)


def frame53(f, out, scale=2):
    """One frame of 5.3 v5 (moving): f 0..A53_N-1."""
    import pam_mf as pmf
    import hands_ps as hp
    BT = pmf.BT
    x, feet, s_ = cb.HOME["pam"]
    L = pmf.ik(-1, -92, BT + 2)
    R0, R1 = pmf.ik(1, 92, BT + 2), pmf.ik(1, 66, BT - 66)
    if f < A53_CUT:                                                          # medium: her right hand rises, quiet, catches
        cam = (300, 360, 1.85)
        r = _lerp_pose(R0, R1, (f - 2) / 7.0)
        gr = "quiet" if f < 9 else "grab"
        g = ("palm", gr); look = (-0.8, 0.2); mouth = None
    else:                                                                    # close: shut, puff, open both, the wink
        cam = (x + V4CAM[0][0], feet - V4CAM[0][1], V4CAM[0][2])
        r = R1
        g = ("palm", "grab") if f < 26 else ("palm", "fist") if f < 33 else ("spread", "spread")
        look = (0.0, 0.0); mouth = "M" if f >= 33 else None
    pm5.POSES["_a53"] = (L + r, g)
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; pm5.V4[0] = True; cb.PANEL[0] = True; pm5.HANDS5[0] = 5
    pm5.TAIL5[0] = True; hp.SPREAD2[0] = True
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        hands_lr.frame(cut=(f == A53_CUT))
        with on5_hands.people():
            pm5.board3(k, x, feet + 6, s_, top=470)
            o = pm5.pierrot(k, x, feet, s_, "_a53", "neutral", look, mouth=mouth)
            forks2(k, o, s_, clear=True, v3=True)
            rx, rf, rs = cb.HOME["robot"]
            pm5.fakir(k, rx, rf, rs, (0.0, 0, 0, (-20, 0), (60, 40)), "approve", side=-1)
            hx, hy = o["head"]
            gx, gy = o["hands"][1]
            (ddx, ddy), _a = hp.DIRS[1]; nn = math.hypot(ddx, ddy) or 1.0
            cx_, cy_ = gx + ddx / nn * 27 * s_, gy + ddy / nn * 27 * s_     # the cap's place in the C
            if f < 11:                                                       # in flight, from the hall (below left), spinning
                u = f / 11.0
                sx0, sy0 = cx_ - 20 * s_, cy_ + 430 * s_                    # up from the hall, right of her head
                px = sx0 + (cx_ - sx0) * u + 28 * s_ * 4 * u * (1 - u)
                py = sy0 + (cy_ - sy0) * (1 - (1 - u) ** 2)                 # slowing as it rises into her hand
                c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(1.6); c.set_dash([4, 5])
                for j in range(1, 4):                                        # three speed dashes behind it
                    uu = max(0.0, u - 0.07 * j)
                    qx = sx0 + (cx_ - sx0) * uu + 28 * s_ * 4 * uu * (1 - uu); qy = sy0 + (cy_ - sy0) * (1 - (1 - uu) ** 2)
                    c.new_path(); c.move_to(qx, qy + 4); c.line_to(qx, qy + 12); c.stroke()
                c.set_dash([])
                cap4(k, px, py, s_ * 1.35, f * 0.7)
            elif f < 26:                                                     # held: the cap first, the fingers over it
                cap4(k, cx_, cy_, s_ * 1.35, 0.15)
                hp.redraw_at(k, gx, gy)
            if A53_CUT <= f and 29 <= f < 36:
                _puff(k, gx, gy - 8 * s_, s_, (f - 29) / 7.0)
            if f >= 33:
                pm5.wink(k, hx, hy, s_, 1)
    finally:
        pass
    try:
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        c.scale(scale, scale); view(c, *cam); cb.vignette(c)
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; pm5.V4[0] = False; cb.PANEL[0] = False; pm5.HANDS5[0] = 0
        pm5.TAIL5[0] = False; hp.SPREAD2[0] = False


def anim53(d, scale=2):
    """All of 5.3 v5 to d/f%03d.png, the canon's hands for the whole shot, then the gate."""
    import os
    os.makedirs(d, exist_ok=True)
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
    try:
        with hands_lr.shot():
            for f in range(A53_N):
                frame53(f, "%s/f%03d.png" % (d, f), scale)
        on5_hands.check("5.3 moving", 2)
    finally:
        hands_v4.disable()


# ---- 5.3 v6 (Tomas 30 Nov: "ar neturi Pam pagauti sakutes? kokia ten magic?"): two catches, no magic. The robot throws
# a fork; from the hall the cap flies. Without looking, Pam catches the fork in her right hand (nearest the robot) and the
# cap in her left; the robot's screen: APPROVED with a tick. Cut at A53_CUT to waist up: her face and both hands; the wink.
B53_CAM = [(4, 84, 6.0)]                  # the close: (dx from Pam, height over her feet, zoom)
B53_CATCH = 11


def _held_in_hand(k, wx, wy, prop, shape=None):
    _K[0] = k
    """The canon's 'a prop in a rig's hand': the hand recorded at its call (hands_ps.DRAWN: matrix and args), the prop
    drawn in that hand's own frame (+x along the forearm, w the hand's width), the same hand drawn again on top."""
    import hands_ps as hp
    c = k.c
    dx, dy = c.user_to_device(wx, wy)
    best = None
    for m, args in hp.DRAWN:
        c.save(); c.set_matrix(m); hx_, hy_ = c.user_to_device(args[1], args[2]); c.restore()
        dd = (hx_ - dx) ** 2 + (hy_ - dy) ** 2
        if best is None or dd < best[0]:
            best = (dd, m, args)
    if best is None:                                                       # no canon hand drawn (the gate's plant)
        return
    _, m, args = best
    g, hx, hy, w, skin, d, arm = args
    a = math.atan2(d[1], d[0])
    c.save(); c.set_matrix(m); c.translate(hx, hy); c.rotate(a)
    prop(c, w, a)
    c.restore()
    if shape is not None:                                                  # REV30: the top pass in another canon shape (grab)
        args = (shape,) + tuple(args[1:])
    c.save(); c.set_matrix(m); hp.draw(k, *args); c.restore()


def _fork_grip(k, wx, wy, d, s_):
    """Pam's fork: hands_v4.handle_grip_v5b (the canon's handle row, v5b) round the fork's handle, its wrist anchor on her
    wrist, the handle across the forearm, the tines out away from her head. Back of the hand, the fork, the fingers."""
    import hands_v4 as h4
    import pam_mf as pmf
    c = k.c
    n = math.hypot(*d) or 1.0
    dx, dy = d[0] / n, d[1] / n
    ax, ay = (-dy, dx) if dx < 0 else (dy, -dx)                            # the handle's axis: across the forearm, the tines up
    ang = math.atan2(ay, ax)
    W0 = 26.0                                                              # drawn at the canon's own size (w 26, line 2.0),
    sc = 17 * 1.15 * 1.25 * s_ * 0.86 / W0                                 # scaled down to her hand: the lines scale with it
    arm = FORK_ARM[0]
    ox, oy = h4.wrist_anchor_v5b(0, 0, W0, ang, arm)
    c.save(); c.translate(wx, wy); c.scale(sc, sc); c.translate(-ox, -oy)  # the grip anchor at 0,0: its wrist on her wrist
    h4.handle_grip_v5b(c, 0, 0, W0, ang, pmf.SKIN, arm, part="back")
    pm5.fork(k, -ax * FORK_OUT[0], -ay * FORK_OUT[0], ang, 1.1 / 0.86 * 0.9, stuck=False)   # the handle's end past the fist
    h4.handle_grip_v5b(c, 0, 0, W0, ang, pmf.SKIN, arm, part="front")
    c.restore()


def _fork_in_grab(c, w, a):
    """In the grab hand's frame (+x along the forearm): the handle across the C at 0.55 w, its end out past the fist on
    one side, the tines out the other, away from her head (outward on screen)."""
    import pam_on5 as pm5_
    s_ = w / (17 * 1.25)                                                   # the fork's size in the rig's units
    sy = 1 if -math.sin(a) > 0 else -1                                     # local +y is screen (-sin a, cos a): the tines out
    ang = math.pi / 2 * sy
    pm5_.fork(_K[0], 0.55 * w, -sy * 0.75 * w, ang, s_ * 1.05, stuck=False)


def _fork_at_eye(c, w, a):
    """v9: across the C as v8, but the tines turned toward her face (screen-left, up): dangerous, short of the eye.
    v11: the fork as big as the stuck ones (FORK_LOCAL: the same world size in her hand's frame), its tips where v10
    measured them (2.5 px at 270 short of her cap); the handle runs out past the fist on the far side."""
    import pam_on5 as pm5_
    s_ = w / (17 * 1.25)
    sy = 1 if -math.sin(a) < 0 else -1                                     # local +y on screen is (-sin a, cos a): toward her
    old = s_ * 1.05
    if FORK_LOCAL[0]:
        tip = -sy * FORK9[0] * w + sy * 60 * old + sy * GRIP12[0] * w      # v10's tip, along local y (v12: the fork slid toward
                                                                           # her: the fist on the handle, the head out past it)
        new = FORK_LOCAL[0]
        pm5_.fork(_K[0], 0.55 * w, tip - sy * 60 * new, math.pi / 2 * sy, new, stuck=False)
        return
    pm5_.fork(_K[0], 0.55 * w, -sy * FORK9[0] * w, math.pi / 2 * sy, old, stuck=False)


G12 = [1.05]                             # v12's slide (set into GRIP12 per drawing)
GRIP12 = [0.0]                           # v12 (review 30 Nov): the fork slid along its axis toward her, x the hand's width
R12 = [(107, -34)]                       # v12: the right hand's target, moved away from her by the same amount (tips stay)
FORK_LOCAL = [None]                      # v11: the held fork's scale in her hand's frame (set per drawing from FORK_WORLD)
FORK_WORLD = 1.9                         # v11: every fork at the stuck forks' size: Pam's rig scale x 1.9


R9 = [(78, -34)]                         # v9: the right hand's target (her units): the forearm about 45 deg, the elbow bent
R10 = [(94, -34)]
FORK9 = [1.5]                            # v9: how far the handle's end sticks out behind the fist (x the hand's width)
PAM_HAND = [15.0 / 17.0]                 # v9: the canon's female hand (class sheet: male 17, female 15)
_K = [None]
FORK_ARM = [1]
FORK_OUT = [14]
R_FORK = [(84, -24)]                     # v7: the fork's hand out to the side at the shoulder, the forearm level: the fork upright


ROBOT_COCK = [True]


def _robot_pose(f):
    if f < 4 and ROBOT_COCK[0]:
        return pm5.THROW2, True                                            # cocked, the fork in its hand
    if f < 4:                                                              # v11: the fork as big as the others would cross its
        return (0.0, 0, 0, (-20, 0), (60, 40)), True                       # screen cocked: it flicks it from the arm held out
    return (0.0, 0, 0, (-20, 0), (60, 40)), False                          # thrown: the arm out toward her


def frame53b(f, out, scale=2, v=6):
    import pam_mf as pmf
    import hands_ps as hp
    BT = pmf.BT
    x, feet, s_ = cb.HOME["pam"]
    L0, L1 = pmf.ik(-1, -92, BT + 2), pmf.ik(-1, -66, BT - 66)
    R0, R1 = pmf.ik(1, 92, BT + 2), pmf.ik(1, 66, BT - 66)
    if v >= 7:
        R1 = pmf.ik(1, R_FORK[0][0], BT + R_FORK[0][1])
    u = (f - 3) / 6.0                                                      # both arms rise, quiet, the grab on arrival
    if f < A53_CUT:
        cam = (300, 360, 1.85)
        pose = _lerp_pose(L0, L1, u) + _lerp_pose(R0, R1, u)
        g = ("grab", "grab") if f >= 9 else ("quiet", "quiet")
        look = (-0.8, 0.2)
    else:
        cam = (x + B53_CAM[0][0], feet - B53_CAM[0][1], B53_CAM[0][2])
        pose = L1 + R1; g = ("grab", "grab"); look = (0.0, 0.0)
    if v >= 9:                                                             # v9 (Tomas 30 Nov: "keliagubos rankos", the canon again;
        L0 = L1 = (-4.0, 0.0)                                              # the fork's tines toward her eye): the left arm hangs
        r9 = (R12[0] if v >= 12 else R10[0]) if v >= 10 else R9[0]        # (v10: a little right: a grey band between tines and cap)
        GRIP12[0] = G12[0] if v >= 12 else 0.0
        R1 = pmf.ik(1, r9[0], BT + r9[1])                                  # quiet (the canon's rest); the right forearm at ~45 deg,
        pose = (L0 + (_lerp_pose(R0, R1, u) if f < A53_CUT else R1))       # the grab side on as on the class sheet
        g = ("quiet", "grab" if f >= B53_CATCH else "quiet")
    elif v >= 8:                                                           # v8 (Tomas 30 Nov /grill-me: no cap; one hand catches
        L1 = L0                                                            # the fork; hands_ps only): the left hand stays on the
        pose = (L0 + (_lerp_pose(R0, R1, u) if f < A53_CUT else R1))       # board, quiet; the right rises quiet and grabs the fork
        g = ("quiet", "grab" if f >= B53_CATCH else "quiet")
    elif v >= 7 and f >= B53_CATCH:                                        # v7 (canon): the fork's hand is the handle_grip row,
        g = ("pinch" if f >= A53_CUT else "grab", "tuck")                  # drawn round the fork below; the cap caught (grab),
                                                                           # then shown between thumb and index (pinch; 5.9's ring)
    mouth = "M" if f >= 26 else None
    pm5.POSES["_b53"] = (pose, g)
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; pm5.V4[0] = True; cb.PANEL[0] = True; pm5.HANDS5[0] = 9 if v >= 9 else 6
    if v >= 11:                                                            # v11: one fork size: stuck, thrown, held, the robot's
        pm5.FORK_S[0] = s_ * FORK_WORLD; ROBOT_COCK[0] = False
        FORK_LOCAL[0] = FORK_WORLD                                         # her hand's frame is her rig's (scale s_): 1.9 there
    pm5.TAIL5[0] = True
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        hands_lr.frame(cut=(f == A53_CUT))
        with on5_hands.people():
            pm5.board3(k, x, feet + 6, s_, top=470)
            o = pm5.pierrot(k, x, feet, s_, "_b53", "neutral", look, mouth=mouth)
            forks2(k, o, s_, clear=True, v3=True, v8=v >= 8, v10=v >= 10)
            rx, rf, rs = cb.HOME["robot"]
            rp, holding = _robot_pose(f)
            ro = pm5.fakir(k, rx, rf, rs, rp, "approved" if f >= B53_CATCH + 2 else "approve", side=-1, holding=holding)
            hx, hy = o["head"]
            (lx, ly), (rhx, rhy) = o["hands"]
            dl = hp.DIRS[0][0] if len(hp.DIRS) > 0 else (0.0, -1.0)            # (no canon hand: the gate's plant)
            dr = hp.DIRS[1][0] if len(hp.DIRS) > 1 else (0.0, -1.0)
            nl, nr = math.hypot(*dl) or 1.0, math.hypot(*dr) or 1.0
            # the cap: up from the hall into her left hand
            clx, cly = lx + dl[0] / nl * 24 * s_, ly + dl[1] / nl * 24 * s_
            if v >= 8:
                pass                                                         # v8: no cap in 5.3
            elif 2 <= f < B53_CATCH:
                v_ = (f - 2) / float(B53_CATCH - 2)
                sx0, sy0 = clx + 60 * s_, cly + 430 * s_
                cs_ = s_ * (0.52 if v >= 7 else 1.35)                       # v7: the same size it is in the hand
                if v >= 7:                                                    # v7 (cold test: it floated up straight): a real
                    sx0 = clx - 120 * s_                                     # lob from the hall, rising and falling into the hand
                    px_ = sx0 + (clx - sx0) * v_; py_ = sy0 + (cly - sy0) * v_ - 140 * s_ * 4 * v_ * (1 - v_)
                    cap4(k, px_, py_, cs_, f * 0.9)
                else:
                    cap4(k, sx0 + (clx - sx0) * v_ - 30 * s_ * 4 * v_ * (1 - v_), sy0 + (cly - sy0) * (1 - (1 - v_) ** 2), cs_, f * 0.7)
            elif f >= B53_CATCH and v >= 7:                                  # v7: in the hand's own frame, narrower than the fist,
                _held_in_hand(k, lx, ly, lambda c_, w_, a_: cap4(k, 1.22 * w_, 0.0, w_ * 0.026, -a_))   # in the close: pinch, shown
            elif f >= B53_CATCH:
                cap4(k, clx, cly, s_ * 1.35, -0.15)
                hp.redraw_at(k, lx, ly)
            # the fork: from the robot's hand, tines first, into her right hand; held by the handle, tines up
            if 4 <= f < B53_CATCH:
                v_ = (f - 4) / float(B53_CATCH - 4)
                fx0, fy0 = ro["hands"][1]
                px = fx0 + (rhx - fx0) * v_; py = fy0 + (rhy - fy0) * v_ - 40 * s_ * 4 * v_ * (1 - v_)
                c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(1.4)
                c.new_path(); c.move_to(px + 30 * s_, py); c.line_to(px + 60 * s_, py); c.stroke()
                fsz = s_ * FORK_WORLD if v >= 11 else s_ * 1.1
                pm5.fork(k, px + 22 * s_ * fsz / (s_ * 1.1), py, math.pi, fsz, stuck=False)
            elif f >= B53_CATCH and v >= 9:                                  # v9: the tines toward her eye, short of it
                _held_in_hand(k, rhx, rhy, _fork_at_eye)
            elif f >= B53_CATCH and v >= 8:                                  # v8: the series' grab (hands_ps) round the handle, the
                _held_in_hand(k, rhx, rhy, _fork_in_grab)                       # fork in the hand's own frame, the hand again on top
            elif f >= B53_CATCH and v >= 7:                                  # v7: the canon's handle_grip v5b round the fork, as
                _fork_grip(k, rhx, rhy, dr, s_)                                 # the robot holds it (one prop, one grip)
            elif f >= B53_CATCH:
                a_ = -math.pi / 2 + 0.25                                        # up, leaning out from her head
                ca, sa = math.cos(a_), math.sin(a_)
                pm5.fork(k, rhx - ca * 22 * s_, rhy - sa * 22 * s_, a_, s_ * 1.1, stuck=False)   # the handle out past the fist
                hp.redraw_at(k, rhx, rhy)
            if f >= 28:
                pm5.wink(k, hx, hy, s_, 1)
    finally:
        pass
    try:
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        c.scale(scale, scale); view(c, *cam); cb.vignette(c)
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; pm5.V4[0] = False; cb.PANEL[0] = False; pm5.HANDS5[0] = 0
        pm5.TAIL5[0] = False; pm5.FORK_S[0] = None; FORK_LOCAL[0] = None; ROBOT_COCK[0] = True


def anim53b(d, scale=2, frames=None, v=6):
    import os
    os.makedirs(d, exist_ok=True)
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
    try:
        with hands_lr.shot():
            for f in (frames or range(A53_N)):
                frame53b(f, "%s/f%03d.png" % (d, f), scale, v)
        on5_hands.check("5.3 v6", 2)
    finally:
        hands_v4.disable()


# ---- 5.7 (script v10; Tomas 30 Nov /grill-me: the agent mostly hidden, the board beside the booth at 3/4, two stills,
# no whisper). a: her umbrella held out at the booth's left end, its inside (board, stage 2) to us at 3/4, her sleeve
# and glove from the frame's left edge on the duck handle; Father's eyes on it; the Client starting to tip toward him.
# b: the Client's head on Father's shoulder; the board lowered; Father's head still, his eyes along a red thread from
# Sofía's photo to Sofía.
CAM57 = [(266, 482, 1.86)]                                          # review 30 Nov: ~12% tighter
THREAD57 = [False]                                                   # the physical thread across the table (5.7b): off
CAM57YB = [(384, 500, 4.4)]                                         # 5.7by: her face, her forearm, the thread's loop
CAM57XB = [(252, 486, 3.9)]                                         # 5.7bx: his face left, the thread along the table
CAM57X = [(204, 440, 5.2)]                                           # the insert: his face right, the board's photos left
BOARD57 = dict(a=(156, 420, 62, 0.0), b=(160, 428, 62, 0.10))   # b r3: barely lowered, her glove stays in frame       # hub x, y, radius, tilt down (radians)
LEAN57 = [-0.05]                                                      # r3: Father toward the board in a
TILT57 = dict(a=-0.12, b=-0.28)                                       # the Client, about his seat (negative: to Father)


ARM57 = [math.pi - 0.5, 150]                # round 2 (cold: "a plank to the table" 2/2): her sleeve the other side of the
                                          # handle (the canon grip mirrored), long enough to leave the frame's left edge


def _inside57(k, cx, cy, r, grip, s):
    """umbrella_on5.open_inside with the sleeve's side and length set (ARM57)."""
    import umbrella_on5 as um
    import mom_on5 as m5_
    c = k.c
    m5_.brolly_board(k, cx, cy, r, 2)
    gx, gy = grip
    a = math.atan2(cy - gy, cx - gx)
    c.save(); c.translate(gx, gy); c.rotate(a); c.scale(s, s); um.grip_back(k, ARM57[0], 1.0, ARM57[1]); c.restore()
    um._line(c, [(gx, gy), (cx, cy)], 5 * s, um.RIB, 1.6)
    c.save(); c.translate(gx, gy); c.rotate(a); c.scale(s, s); um.duck(k); um.grip_front(k); c.restore()


def shot57ay(out, scale=2):
    """5.7ay (Tomas 30 Nov, the eyeline cut after 5.7ax): Father's POV, the board filling the frame, stage 2, its inside
    lit, Mom's glove on the shaft at the lower left edge."""
    import mom_on5 as m5_
    WS, HS = W * scale, H * scale
    rv = REV30[0]; REV30[0] = True
    _flags(True)
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg); c.scale(scale, scale)
        g_ = cairo.RadialGradient(270, 470, 40, 270, 470, 520)
        g_.add_color_stop_rgb(0, 0.20, 0.19, 0.20); g_.add_color_stop_rgb(1, 0.06, 0.06, 0.07)
        c.rectangle(0, 0, W, H); c.set_source(g_); c.fill()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0); c.scale(scale, scale)
        c.save(); c.translate(270, 440); c.rotate(-0.08); c.translate(-270, -440)
        m5_.BOARD_HI[0] = "sofia"                                        # the thread from Santa to Sofía's photo, thick:
        try:                                                             # the one his eyes follow
            _inside57_big(k, 270, 440, 236)
        finally:
            m5_.BOARD_HI[0] = None
        c.restore()
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        REV30[0] = rv
        _flags(False)


def _inside57_big(k, cx, cy, r):
    import mom_on5 as m5_
    m5_.brolly_board(k, cx, cy, r, 2)
    _inside57(k, cx, cy, 1, (cx - 120, cy + 420), 1.6) if False else None
    import umbrella_on5 as um
    c = k.c
    gx, gy = cx - 150, cy + 470                                            # the shaft to her glove off the lower left edge
    um._line(c, [(gx, gy), (cx, cy)], 9, um.RIB, 2.2)


def shot57(beat, out, scale=2):
    import umbrella_on5 as um
    import mom_on5 as m5_
    if beat == "ay":                                                     # his POV of the board (eyeline cut, 30 Nov)
        return shot57ay(out, scale)
    noboard = beat == "cx"                                                # 5.10a: his eyes leave her for the door (no board)
    if noboard:
        beat = "ax"
    pov = beat == "by"                                                    # his POV: the thread's end on her wrist, her face
    if pov:
        beat = "b"
    ins = beat in ("ax", "bx")                                           # 5.7ax (Tomas 30 Nov): a short insert of Father's
    if ins:                                                              # eyes on the board (3 cold rounds: his look in the
        beat = beat[0]                                                   # medium read "at us" 0/2); the board's edge in frame
                                                                         # 5.7bx: his eyes along the thread, right, to her
    cam = (CAM57X[0] if beat == "a" else CAM57XB[0]) if ins else (CAM57YB[0] if pov else CAM57[0])
    WS, HS = W * scale, H * scale
    rv = REV30[0]; REV30[0] = True
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    G = GLASS54
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            sx, sfeet, ss = cb.R_HOME["sofia_booth"]
            sx -= 6                                                     # (in from the frame's right edge: whole, not cut)
            so57 = sf.sofia(k, sx + 18, sfeet, ss, "low", "unimpressed", (-0.6, 0.1) if beat == "a" else (0.2, -0.3), gown=True)
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            lean = LEAN57[0] if beat == "a" else 0.0                    # r3 (cold 0/2 "at us"): he leans to the board
            c.save(); c.translate(fx, 600); c.rotate(lean); c.translate(-fx, -600)
            try:
                lg = dc.LOOK_GAIN[0]
                if ins:                                                  # last polish (30 Nov): in the inserts the pupils go to
                    dc.LOOK_GAIN[0] = 6.5                                # the eye's corner, and his one face move: the brow up
                try:
                    fo = dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "brow" if ins else "hard",
                                   ((-1.0, -0.25) if ins else (-0.95, -0.15)) if beat == "a" else ((1.0, 0.2) if ins else (0.95, 0.15)))
                finally:
                    dc.LOOK_GAIN[0] = lg
            finally:
                dc.RING_ON[0] = ring
                c.restore()
            cx_, cs_ = cb.R_HOME["client"]
            tilt = TILT57[beat]
            c.save(); c.translate(cx_, 600); c.rotate(tilt); c.translate(-cx_, -600)
            wl = co.FACES["warm"]; co.FACES["warm"] = dict(wl, lid=0.86)
            try:
                if not (noboard and NOCL510A[0]):                         # v9 (cold: "a fist at the right edge that belongs
                    co.client(k, cx_, 615, cs_, "open", "warm", look=(0.0, 0.6), roll=False, badge=False)   # to nobody"
            finally:                                                      # 2/2: the Client's cut shoulder): 5.10a without him
                co.FACES["warm"] = wl
            c.restore()
          if noboard and NOCL510A[0]:
              on5_hands.check("5.10a", 4, [2, 2], exact=True)
          else:
              on5_hands.check("5.7" + beat, 6, [2, 2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        glass_c(k, G["father"][0], G["father"][1], G["s"], "full")
        glass_c(k, G["client"][0], G["client"][1], G["s"], "empty")
        ks = KEYS54S[0]; KEYS54S[0] = 0.72                              # (wider shot: 0.55 read as "scissors" 2/2)
        try:
            keys54(k, fo)
        finally:
            KEYS54S[0] = ks
        if not noboard:
            bx, by, br, bt = BOARD57[beat]
            c.save(); c.translate(bx, by); c.rotate(bt); c.scale(0.80, 1.0); c.translate(-bx, -by)   # 3/4 to us
            _inside57(k, bx, by, br, (bx - 30, by + 92), 0.62)
            c.restore()
        if beat == "b" and THREAD57[0]:                                  # the thread his eyes run along (my staging, not the
                                                                         # script's: off since Tomas 30 Nov, the board's thread): Sofía's photo to her
            u, v = m5_.SLOTS["sofia"]
            ca, sa = math.cos(bt), math.sin(bt)
            px_, py_ = u * br * 0.80, v * br
            px, py = bx + px_ * ca - py_ * sa, by + px_ * sa + py_ * ca
            hx_, hy_ = sx + 18 - 20, 503                                # r3: it ends on her, a loop round her gloved forearm
            contact(k, 270, 549, 70, 0.18)                                # (under the thread: over it, it greyed the red)
            m5_.yarn(k, [(px, py), (bx + 18, by + 52), (192, 528), (214, 540), (262, 548), (318, 546),   # review 30 Nov:
                         (352, 538), (hx_ - 2, hy_ - 2)], 2.0)                                       # lying ON the table
            c.new_path(); c.save(); c.translate(hx_ + 1, hy_ - 5); c.scale(5.5, 2.4); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*m5_.RED); c.set_line_width(2.0); c.stroke()
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        REV30[0] = rv
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


# ---- 5.8 (script v10): medium, Father's hand, his sleeve and chin in frame, the Client's head on his shoulder. His face
# to the stage; his ringed hand slides the keys to the table's edge, toward her (a), and over it (b). Hand job: `palm`
# (hands_ps), flat on the keys, his sleeve from his shoulder over the table's top.
CAM58 = [(254, 522, 3.8)]
KEYS58 = dict(a=(254, 548, 0.0), b=(302, 566, 0.45))                 # the keys' place and their tip over the edge (rad)
PALM58 = dict(a=(254, 542), b=(280, 558))
ARM58 = [50.0, 58.0] 
ARM58V = [3]                              # review 30 Nov ("ranka nepatinka", Tomas; A): 2 = Father's own rig arm reaching
REACH58 = dict(a=(258, 522), b=(272, 524))
REACH58_3 = dict(a=(222, 530), b=(232, 539))   # v3 (Tomas A): his free right arm, framed on his side, he leans in
LEAN58 = [22.0]                                # how far he (and the Client on him) comes forward/down, world units
CAM58_3 = [(232, 520, 3.5)]
KEYS58B_3 = (244, 560)   # r2 (cold: "crosses the wrong man"): his LEFT arm, under the Client's head   # (kit.arm, two bones of 26.9), redrawn over the table through a mask
KEYS58B = (306, 562)                         # b: slid on past his fingers, hanging over the front edge by the ring
SHOULDER58 = (244.4, 478.36)                 # his right shoulder (measured: pose 0 vs 90), bones 26.88 each
                                               # r2 (cold: "the forearm stretches" 2/2): fixed bones                           # his palm's centre


def shot58(beat, out, scale=2):
    import hands_ps as hp
    cam = CAM58_3[0] if ARM58V[0] == 3 else CAM58[0]
    WS, HS = W * scale, H * scale
    rv = REV30[0]; REV30[0] = True
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    G = GLASS54
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            sx, sfeet, ss = cb.R_HOME["sofia_booth"]
            sf.sofia(k, sx + 12, sfeet, ss, "low", "unimpressed", (0.2, -0.3), gown=True)
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            pose58 = (-20, 30, 20, -30)
            ln_ = LEAN58[0] if ARM58V[0] == 3 else 0.0
            if ARM58V[0] == 3:                                           # his RIGHT arm (screen left, free), leaning in
                S_, T_ = (199.6, 478.36 + ln_), REACH58_3[beat]
                dxs, dys = T_[0] - S_[0], T_[1] - S_[1]; D_ = min(math.hypot(dxs, dys), 53.0)
                th = math.degrees(math.atan2(dxs, dys)); dl = math.degrees(math.acos(D_ / (2 * 26.88)))
                pose58 = (th - dl, 2 * dl, 20, -30)
            elif ARM58V[0] == 2:                                         # his own arm: kit angles (0 down, +90 right) by IK
                S_, T_ = SHOULDER58, REACH58[beat]
                dxs, dys = T_[0] - S_[0], T_[1] - S_[1]; D_ = min(math.hypot(dxs, dys), 53.0)
                th = math.degrees(math.atan2(dxs, dys)); dl = math.degrees(math.acos(D_ / (2 * 26.88)))
                pose58 = (-20, 30, th + dl, -2 * dl)                     # (screen right; the elbow out and down)
            c.save(); c.translate(0, ln_)                                # (v3: he and the Client lean in together)
            try:
                import hands_ps as hq
                dr58 = hq.draw
                if ONEHAND58[0] and ARM58V[0] == 3:                      # v9 (count: his rig hand under the canon palm,
                    hq.draw = lambda k_, g_, x_, y_, w_, sk_, d_, arm_: (None if arm_ == -1 else dr58(k_, g_, x_, y_, w_, sk_, d_, arm_))
                try:                                                     # one wrist two hands): the hand on the keys is
                    fo = dc.father(k, fx, 615, fs, pose58, "hard", (0.35, -0.35))   # recorded, not drawn; the palm is it
                    if ARM58V[0] >= 2:                                   # the same Father again, alone, for the arm's pass
                        F2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c2 = cairo.Context(F2); k2 = Ctx(c2, 0)
                        c2.scale(scale, scale); view(c2, *cam); c2.translate(0, ln_)
                        dc.father(k2, fx, 615, fs, pose58, "hard", (0.35, -0.35))
                finally:
                    hq.draw = dr58
            finally:
                dc.RING_ON[0] = ring
            cx_, cs_ = cb.R_HOME["client"]
            c.save(); c.translate(cx_, 600); c.rotate(TILT57["b"]); c.translate(-cx_, -600)
            wl = co.FACES["warm"]; co.FACES["warm"] = dict(wl, lid=0.86)
            try:
                co.client(k, cx_, 615, cs_, "open", "warm", look=(0.0, 0.6), roll=False, badge=False)
            finally:
                co.FACES["warm"] = wl
            c.restore()
            c.restore()
          if ONEHAND58[0] and ARM58V[0] == 3:                            # v9: his keys hand is the palm on the front layer
              on5_hands.check("5.8" + beat, 5, [2, 1, 2], exact=True)
          else:
              on5_hands.check("5.8" + beat, 6, [2, 2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.LAMP_POOL[0] = ARM58V[0] == 3
        try:
            cb.rev_draw(c, layer="front")
        finally:
            cb.LAMP_POOL[0] = False
        glass_c(k, G["father"][0], G["father"][1], G["s"], "full")
        glass_c(k, G["client"][0], G["client"][1], G["s"], "empty")
        if ARM58V[0] >= 2:
            if ARM58V[0] == 2:                                           # (v3: fr is greyed once below; twice washed the
                ob.grey_layer(F2, ob.CHAR_G)                             # sleeve's ink out: "see-through")
            if ARM58V[0] == 3:
                hx_, hy_ = fo["hands"][0][0], fo["hands"][0][1] + ln_
                S_ = (199.6, 478.36 + ln_)
                a1 = math.radians(pose58[0])
            else:
                hx_, hy_ = fo["hands"][1]
                S_ = SHOULDER58
                a1 = math.radians(pose58[2])
            ex_, ey_ = S_[0] + 26.88 * math.sin(a1), S_[1] + 26.88 * math.cos(a1)
            if beat == "a":                                              # the keys under his palm
                keys_flat(k, hx_ + 3, hy_ + 5, 0.72)
            else:                                                        # pushed on past his fingers, over the front edge,
                po_ = __import__("props_on5")                            # hanging from the ring (no table shadow under them)
                if ARM58V[0] == 3:                                       # cold v6 ("float, triple size" 2/2): still the flat
                    c.save(); c.translate(250, 557); c.rotate(0.35); c.translate(-250, -557)   # bunch, sliding off the
                    keys_flat(k, 250, 557, 0.72); c.restore()             # edge just past his fingertips, half over it
                else:
                    po_.keys(k, KEYS58B[0], KEYS58B[1] - 4, 0.72 * 0.9, 0.0, 0.0, v4=True)
                contact(k, hx_ + 6, hy_ + 6, 10, 0.30)
            mk = cairo.ImageSurface(cairo.FORMAT_A8, WS, HS); cm = cairo.Context(mk)
            cm.scale(scale, scale); view(cm, *cam); cm.set_line_cap(1); cm.set_line_width(24)
            if ARM58V[0] == 3:                                           # v3: the elbow and the forearm (the upper arm is his,
                cm.move_to(S_[0] + (ex_ - S_[0]) * 0.55, S_[1] + (ey_ - S_[1]) * 0.55); cm.line_to(ex_, ey_)   # in the open)
            else:
                cm.move_to(ex_ + (hx_ - ex_) * 0.25, ey_ + (hy_ - ey_) * 0.25)
            cm.line_to(hx_, hy_); cm.stroke()
            cm.arc(hx_, hy_, 14 if ARM58V[0] == 2 else 5, 0, 2 * math.pi); cm.fill()
            c.save(); c.identity_matrix(); c.set_source_surface(F2, 0, 0); c.mask_surface(mk, 0, 0); c.restore()
            _held_in_hand(k, hx_, hy_, lambda c_, w, a: None, shape="palm")   # the canon palm on top (F2's matrix: lean in)
            ob.grey_layer(fr, ob.CHAR_G)
            c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
            bg.write_to_png(out)
            return
        px, py = PALM58[beat]                                            # two bones (cold r1 of 5.7: a straight arm is a pole):
        shx, shy = fo["head"][0] - 24 + (8 if beat == "b" else 0), fo["head"][1] + 40 + (6 if beat == "b" else 0)   # b: he leans in                 # r2 (cold: "whose? a capped tube"): from inside his
        L1, L2 = ARM58                                                   # coat (a butt end, no outline across it), two bones
        tx, ty = px - 11 * 0.55 * 0.9, py - 11 * 0.55 * 0.4               # of fixed length (IK), the elbow down on the table
        dx_, dy_ = tx - shx, ty - shy; dd = min(math.hypot(dx_, dy_), L1 + L2 - 0.5)
        a0 = math.atan2(dy_, dx_); cosb = (L1 * L1 + dd * dd - L2 * L2) / (2 * L1 * dd)
        b0 = math.acos(max(-1.0, min(1.0, cosb)))
        ex, ey = shx + L1 * math.cos(a0 + b0), shy + L1 * math.sin(a0 + b0)   # (+: the elbow below the line)
        wr = (ex + L2 * math.cos(math.atan2(ty - ey, tx - ex)), ey + L2 * math.sin(math.atan2(ty - ey, tx - ex)))
        u_ = ((wr[0] - ex) / L2, (wr[1] - ey) / L2)
        for col, k_ in ((cb.INK, 3), (dc.VELVET, 0)):
            c.set_source_rgb(*col); c.set_line_join(1)
            c.set_line_cap(1); c.set_line_width(17 + k_); c.new_path(); c.move_to(shx, shy); c.line_to(ex, ey); c.stroke()
            c.set_line_cap(1); c.set_line_width(12 + k_); c.new_path(); c.move_to(ex, ey); c.line_to(*wr); c.stroke()
        c.set_line_cap(0)
        c.set_source_rgb(*cb.INK); c.set_line_width(1.4); c.new_path()  # the elbow's crease
        c.move_to(ex + u_[1] * 2, ey - u_[0] * 2); c.line_to(ex + u_[1] * 6 - u_[0] * 4, ey - u_[0] * 6 - u_[1] * 4); c.stroke()
        px, py = wr[0] + u_[0] * 11 * 0.55, wr[1] + u_[1] * 11 * 0.55
        ka = KEYS58[beat][2]                                             # r2 (cold: "a gap: held or dropped?"): the keys
        kx, ky = px + 2, py + 6                                          # under his palm, wherever the bones put it
        c.save(); c.translate(kx, ky); c.rotate(ka); c.translate(-kx, -ky); keys_flat(k, kx, ky, 0.72); c.restore()
        c.set_source_rgb(0.45, 0.42, 0.40); c.set_line_width(4); c.new_path()   # the shirt cuff at his wrist
        c.move_to(wr[0] - u_[1] * 6 - u_[0] * 3, wr[1] + u_[0] * 6 - u_[1] * 3); c.line_to(wr[0] + u_[1] * 6 - u_[0] * 3, wr[1] - u_[0] * 6 - u_[1] * 3); c.stroke()
        contact(k, px + 2, py + 6, 12, 0.35)
        c.save(); c.translate(px, py); c.scale(0.55, 0.55)               # (drawn at w 20 and halved: the canon's lines at
        hp.draw(k, "palm", 0, 0, 20.0, dc.SKIN_F, u_, 1)                 # this zoom were half the hand: "a mitten")
        c.restore()
        c.new_path(); c.arc(px + u_[0] * 4 - u_[1] * 2, py + u_[1] * 4 + u_[0] * 2, 2.2, 0, 2 * math.pi)   # his ring, silver
        c.set_source_rgb(0.80, 0.80, 0.84); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(0.8); c.stroke()
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        REV30[0] = rv
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


# ---- 5.9 (script v10): "Without looking down she catches the ring on the toe of her shoe, flips it up into her hand and
# holds it up, pleased: a dozen keys. A red thread runs from the ring down under the table; she does not see it."
# a: low insert, her leg out past the booth's end, the shoe's toe up, the ring hooked on it (sofia_ps.heel, the approved
# insert, its stiletto black here: Noir 5's gold is the hoops, the keys and the trumpet only). b: medium, the keys held
# up in her pinch, pleased; the red thread from the ring down under the table.
CAM59X = [(412, 474, 5.4)]                            # 5.9bx: close on her face's side, her light hair behind the hand
GLOVE59X = [(436, 452)]
FORE59 = [0.68]                                       # r4: the pump seen a little from the front (toe shorter)
NOCL510A = [True]                          # v9: 5.10a, Father's insert without the Client's cut shoulder
ONEHAND58 = [True]                         # v9: 5.8 one hand per wrist (the rig hand under the palm off)
REDCUFF54 = [True]                         # v10: 5.4bx, Mom's sleeve a red knitted cuff (not Sofia's glove)
BEAM62 = [False]


def shot62b(out, scale=2):
    """6.2b (Tomas /grill-me 30 Nov): the bearded torch's beam lands on her palm on the table; she sweeps the keys
    off the table's edge into her lap. 5.9b's mirror shot, her hand drawn in toward her, the keys going over."""
    l0, k0 = MIRROR59_L[0], MIRROR59_K[0]
    MIRROR59_L[0], MIRROR59_K[0], BEAM62[0] = SWEEP62_L[0], SWEEP62_K[0], True
    try:
        shot59("b", out, scale)
    finally:
        MIRROR59_L[0], MIRROR59_K[0], BEAM62[0] = l0, k0, False


SWEEP62_L = [(-44, 100)]
SWEEP62_K = [(14, 40, 1.25, 0.8)]
MIRROR59 = [True]                          # v11: 5.9b mirrors 5.8a (her palm over the keys on the table)
MIRROR59_L = [(-78, 96)]
MIRROR59_K = [(-5, 4, -0.3, 0.8)]
CAM59M = [(380, 506, 4.2)]
RIM59W = [12]
RIM59 = [True]                             # v10: 5.9b, the light rim along her whole raised glove
ONEHAND59 = [True]                         # v9: one hand per wrist in 5.9b (the rig's raised hand off)
HEEL59 = dict(x=430, y=790, s=1.45, toe=0.22)        # r3: shoe, ankle and the calf's start only        # r2 ("a plank" 2/2): closer, the calf and the hem only
CAM59 = [(384, 476, 2.5)]
SHAPE59 = ["grab"]                                    # her raised hand on the ring (30 Nov test: "grab")
HAND59 = [(112, -52)]                                     # r2 (cold: "no hand, the keys float" 2/2): in front of her,
                                                      # the black glove on her skin, the gold on her dark dress                                   # her right hand up beside her head (her units, from the shoulder)


def shot59(beat, out, scale=2):
    import props_on5 as po
    import mom_on5 as m5_
    import sofia_ps as sps
    WS, HS = W * scale, H * scale
    rv = REV30[0]; REV30[0] = True
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    try:
        if beat == "a":
            bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg); c.scale(scale, scale)
            g_ = cairo.LinearGradient(0, 0, 0, H)                         # the floor under the booth, low: boards to us
            g_.add_color_stop_rgb(0, 0.10, 0.10, 0.11); g_.add_color_stop_rgb(1, 0.20, 0.19, 0.19)
            c.rectangle(0, 0, W, H); c.set_source(g_); c.fill()
            c.set_source_rgb(0.07, 0.07, 0.08); c.set_line_width(2)
            for i in range(-6, 14):
                c.move_to(270 + i * 18, 300); c.line_to(270 + i * 70, 960); c.stroke()
            c.set_source_rgb(0.05, 0.05, 0.06); c.rectangle(0, 0, 250, 520); c.fill()    # the table's apron, top left
            c.set_source_rgb(*cb.INK); c.set_line_width(3); c.move_to(250, 0); c.line_to(250, 520); c.line_to(0, 520); c.stroke()
            fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0); c.scale(scale, scale)
            h = HEEL59
            og, ol = sps.HEEL_GOLD, sps.GOLD_LIGHT
            sps.HEEL_GOLD, sps.GOLD_LIGHT = sps.PATENT, (0.40, 0.40, 0.44)
            try:
                c.save(); c.translate(h["x"] - 120, h["y"] + 6); c.scale(130, 34)      # r4 ("a ski" 2/2): the lamp's light
                g2 = cairo.RadialGradient(0, 0, 0.05, 0, 0, 1.0)                           # on the boards under the shoe, so
                g2.add_color_stop_rgba(0, 0.85, 0.80, 0.68, 0.55); g2.add_color_stop_rgba(1, 0.85, 0.80, 0.68, 0)   # its
                c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g2); c.fill(); c.restore()   # silhouette has a ground
                c.save(); c.translate(h["x"], h["y"]); c.rotate(h["toe"]); c.scale(FORE59[0], 1.0); c.translate(-h["x"], -h["y"])
                sps.heel(k, h["x"], h["y"], h["s"], tape=False)                            # foreshortened: the toe a bit
                tx, ty = c.user_to_device(h["x"] - 178 * h["s"], h["y"] - 14 * h["s"])   # to us, shorter
                c.restore()
            finally:
                sps.HEEL_GOLD, sps.GOLD_LIGHT = og, ol
            tx, ty = tx / scale, ty / scale
            c.save(); c.translate(h["x"], h["y"]); c.rotate(h["toe"])       # her gown's hem over the calf: whose leg (r2)
            c.new_path(); c.move_to(-190, -330); c.curve_to(-120, -270, -30, -250, 90, -290); c.line_to(200, -900); c.line_to(-260, -900)
            c.close_path(); c.set_source_rgb(0.04, 0.04, 0.05); c.fill_preserve(); c.set_source_rgb(0.45, 0.45, 0.5); c.set_line_width(3); c.stroke()
            c.restore()
            m5_.yarn(k, [(tx - 4, ty + 2), (tx - 40, ty + 40), (180, ty + 70), (90, 600), (20, 560)], 2.6)   # to under the table
            po.keys(k, tx + 2, ty - 16, 1.7, 0.0, 0.18, v4=True)        # the ring hooked over the toe, the keys swinging
            ob.grey_layer(fr, ob.CHAR_G)
            c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
            bg.write_to_png(out)
            return
        cam = CAM59X[0] if beat == "bx" else CAM59[0]
        if MIRROR59[0] and beat == "b":
            cam = CAM59M[0]
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            cx_, cs_ = cb.R_HOME["client"]
            c.save(); c.translate(cx_, 600); c.rotate(TILT57["b"]); c.translate(-cx_, -600)
            wl = co.FACES["warm"]; co.FACES["warm"] = dict(wl, lid=0.86)
            try:
                co.client(k, cx_, 615, cs_, "open", "warm", look=(0.0, 0.6), roll=False, badge=False)
            finally:
                co.FACES["warm"] = wl
            c.restore()
            sx, sfeet, ss = cb.R_HOME["sofia_booth"]
            sx -= 6
            mir = MIRROR59[0] and beat == "b"                           # v11 (Tomas: mirror 5.8): her gloved palm over
            pose = _sofia_pose("_59", (-30, 74), HAND59[0] if beat != "bx" else (30, 74))
            if mir:                                                       # the keys on the lit table, as Father's in 5.8a
                pose = _sofia_pose("_59m", MIRROR59_L[0], (30, 74))
            ARM59M = []
            import sofia_on5 as sfo
            orig = sfo._gloved_arm

            def arm(k_, sx_, sy_, a1, a2, seed, ln=48, w=17):
                sfo.GLOVE_SHAPE[0] = "pinch" if a1 > 90 or a1 < -90 else "quiet"
                if mir:
                    sfo.GLOVE_SHAPE[0] = "palm" if sx_ < 0 else "quiet"
                    if sx_ < 0:
                        d_ = lambda q: (math.sin(math.radians(q)), math.cos(math.radians(q)))
                        e_ = (sx_ + d_(a1)[0] * ln, sy_ + d_(a1)[1] * ln)
                        h_ = (e_[0] + d_(a1 + a2)[0] * ln, e_[1] + d_(a1 + a2)[1] * ln)
                        ARM59M[:] = [k_.c.user_to_device(*e_), k_.c.user_to_device(*h_), k_.c.user_to_device_distance(w, 0)[0]]
                    return orig(k_, sx_, sy_, a1, a2, seed, ln, w)
                if RIM59[0] and (a1 > 90 or a1 < -90) and beat == "b":   # v10 (cold: "probably hers, the arm hard to follow"
                    d_ = lambda q: (math.sin(math.radians(q)), math.cos(math.radians(q)))   # 2/2): the fist's light rim
                    ex_, ey_ = sx_ + d_(a1)[0] * ln, sy_ + d_(a1)[1] * ln                    # carried along the whole
                    hx_, hy_ = ex_ + d_(a1 + a2)[0] * ln, ey_ + d_(a1 + a2)[1] * ln          # glove, shoulder side to
                    gx_, gy_ = sx_ + (ex_ - sx_) * 0.62, sy_ + (ey_ - sy_) * 0.62           # the fist, under it
                    k_.c.set_source_rgb(0.82, 0.82, 0.86); k_.c.set_line_width(w * sfo.ARM_W[0] + RIM59W[0]); k_.c.set_line_cap(1); k_.c.set_line_join(1)
                    k_.c.new_path(); k_.c.move_to(gx_, gy_); k_.c.line_to(ex_, ey_); k_.c.line_to(hx_, hy_); k_.c.stroke()
                    k_.c.set_line_cap(0); k_.c.set_line_join(0)
                if ONEHAND59[0] and (a1 > 90 or a1 < -90) and beat == "b":   # v9 (count: 3 hands on this wrist, cold "whose
                    import hands_ps as hq                                 # hand?" 6/8): the rig's raised hand is not drawn,
                    dr = hq.draw; hq.draw = lambda *a_, **kw_: None       # the fist over the keys is her only hand there
                    try:
                        return orig(k_, sx_, sy_, a1, a2, seed, ln, w)
                    finally:
                        hq.draw = dr
                return orig(k_, sx_, sy_, a1, a2, seed, ln, w)
            sfo._gloved_arm = arm
            try:
                so = sf.sofia(k, sx + 18, sfeet, ss, pose, "smile", (0.6, -0.5), gown=True)
            finally:
                sfo._gloved_arm = orig; sfo.GLOVE_SHAPE[0] = "quiet"
          if mir:
              on5_hands.check("5.9b", 4, [2, 2])
          elif ONEHAND59[0] and beat == "b":                              # v9: her keys hand is the fist on the front layer
              on5_hands.check("5.9b", 3, [2, 1], exact=True)
          else:
              on5_hands.check("5.9b", 4, [2, 2])
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        glass_c(k, GLASS54["client"][0], GLASS54["client"][1], GLASS54["s"], "empty")
        if beat == "bx":                                              # the insert (Tomas 30 Nov, as 5.4bx): her black glove
            import hands_ps as hp                                     # catching the ring against her light hair; her long
            gx_, gy_ = GLOVE59X[0]                                    # glove's forearm in from the frame's lower right edge
            u_ = (-0.50, -0.87)
            ex_, ey_ = gx_ - u_[0] * 60, gy_ - u_[1] * 60
            for col, ww in ((cb.INK, 17), (sf.GLOVE5, 14)):
                c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1)
                c.new_path(); c.move_to(ex_, ey_); c.line_to(gx_ - u_[0] * 6, gy_ - u_[1] * 6); c.stroke()
            c.set_line_cap(0)
            c.set_source_rgba(0.85, 0.85, 0.9, 0.9); c.set_line_width(1.6)   # the glove's satin sheen along it
            c.new_path(); c.move_to(ex_ - 4, ey_ - 1); c.line_to(gx_ - u_[0] * 10 - 4, gy_ - u_[1] * 10 - 1); c.stroke()
            po.keys(k, gx_ - 4, gy_ - 4, 0.85, 0.0, 0.10, v4=True)    # the ring, then her fingers over it (the canon's order)
            og = hp.GLOVE[0]
            try:
                hp.GLOVE[0] = {"shade": (0.78, 0.78, 0.82), "shine": False}   # a light glove a size up under the black one:
                hp.draw(k, "pinch", gx_, gy_, 15.6, (0.78, 0.78, 0.82), u_, 1)   # its outline on the dark wall
                hp.GLOVE[0] = {"shade": sf.GLOVE_SHADE[0], "shine": True}
                hp.draw(k, "pinch", gx_, gy_, 13.0, sf.GLOVE5, u_, 1)
            finally:
                hp.GLOVE[0] = og
            rx, ry = gx_ - 4, gy_ - 4 + 19 * 0.85
            m5_.yarn(k, [(rx, ry), (rx + 3, ry + 26), (rx - 2, ry + 60), (rx - 8, ry + 120)], 2.0)
            ob.grey_layer(fr, ob.CHAR_G)
            c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
            bg.write_to_png(out)
            return
        if mir:
            (edx, edy), (hdx, hdy), wd = ARM59M
            hx, hy = c.device_to_user(hdx, hdy)
            c.save(); c.translate(hx, hy + 4); c.scale(1, 0.38)             # the lamp's pool on the table under her hand
            cb._glow(c, 0, 0, 46, cb.WARM, 0.85); c.restore()
            c.save(); c.translate(hx + MIRROR59_K[0][0], hy + MIRROR59_K[0][1]); c.rotate(MIRROR59_K[0][2])
            keys_flat(k, 0, 0, MIRROR59_K[0][3]); c.restore()             # the keys first, flat on the table
            kx_, ky_ = hx + MIRROR59_K[0][0], hy + MIRROR59_K[0][1]
            if BEAM62[0]:                                                 # 6.2b v3 (cold: "a red arrow" 2/2): straight down
                m5_.yarn(k, [(kx_ + 2, ky_ + 6), (kx_ + 5, ky_ + 30), (kx_ + 1, ky_ + 60), (kx_ + 4, 640)], 1.8)
            else:
                m5_.yarn(k, [(kx_ + 8, ky_ + 4), (kx_ + 30, ky_ + 14), (kx_ + 46, ky_ + 40), (kx_ + 40, 600)], 1.8)   # the thread off the edge
            ob.grey_layer(fr, ob.CHAR_G)
            c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
            mk = cairo.ImageSurface(cairo.FORMAT_A8, WS, HS); cm = cairo.Context(mk)   # her forearm and palm again, over
            cm.set_line_cap(1); cm.set_line_width(wd * 1.9)                             # the table and the keys (5.8's pass)
            cm.move_to(edx + (hdx - edx) * 0.15, edy + (hdy - edy) * 0.15); cm.line_to(hdx, hdy); cm.stroke()
            cm.arc(hdx, hdy, wd * 1.5, 0, 2 * math.pi); cm.fill()
            c.set_source_surface(fg, 0, 0); c.mask_surface(mk, 0, 0)
            if BEAM62[0]:                                                 # 6.2b: the torch's beam on her, from the door (right)
                c.identity_matrix()
                c.new_path(); c.move_to(WS + 40, HS * 0.30); c.line_to(WS + 40, HS * 0.52)
                c.line_to(hdx - WS * 0.20, hdy - HS * 0.005); c.line_to(hdx - WS * 0.20, hdy - HS * 0.36); c.close_path()
                c.set_source_rgba(1, 1, 1, 0.20); c.fill()
                c.save(); c.translate(hdx + WS * 0.10, hdy - HS * 0.20); c.scale(WS * 0.36, HS * 0.19)
                c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.14); c.fill()
                c.set_source_rgb(0.08, 0.08, 0.09); c.set_line_width(3.0 * scale); c.set_line_cap(1)   # the sweep's ticks
                for i_ in range(3):
                    c.new_path(); c.move_to(hdx - (60 + 14 * i_) * scale, hdy - (10 - 12 * i_) * scale); c.line_to(hdx - (34 + 14 * i_) * scale, hdy - (6 - 12 * i_) * scale); c.stroke()
            bg.write_to_png(out)
            return
        hx, hy = min(so["hands"], key=lambda p_: p_[1])               # the raised one (her gloved pinch, drawn by her
        po.keys(k, hx + 1, hy - 4, 0.62, 0.0, 0.12, v4=True)          # the ring first, her fist over it (test v2: "through
        import hands_ps as hp                                          # r3 (cold: "no hand" 2/2): her pinch again on top,
        og = hp.GLOVE[0]                                               # black, a light glove a size up under it (the rim)
        try:
            hp.GLOVE[0] = {"shade": (0.70, 0.70, 0.74), "shine": False}
            hp.draw(k, SHAPE59[0], hx, hy, 13.4, (0.82, 0.82, 0.86), (0.35, -0.94), 1)   # r4 ("a dark blob" 2/2): bigger,
            hp.GLOVE[0] = {"shade": sf.GLOVE_SHADE[0], "shine": True}                 # a wider light rim
            hp.draw(k, SHAPE59[0], hx, hy, 11.0, sf.GLOVE5, (0.35, -0.94), 1)
        finally:
            hp.GLOVE[0] = og
        rx, ry = hx + 1, hy - 4 + 9 * 0.62 + 10 * 0.62                 # her fingers", not hanging under the fist)                 # the ring's bottom: the thread from it down under
        m5_.yarn(k, [(rx, ry), (rx + 4, ry + 30), (rx - 4, 540), (rx - 14, 560), (rx - 22, 600)], 1.8)   # the table
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        bg.write_to_png(out)
    finally:
        REV30[0] = rv
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


# ---- 5.10 (script v10; Tomas 30 Nov /grill-me: four stills, the half-change as written, the set's cloakroom door D).
# a: Father's eyes insert, to the door (the eyeline cut taught by 5.7); b: the door, Santa Don peering round its leaf,
# gulping; c: the leaf swings: half-changed (the cop's cap, one white glove, the Santa trousers at his knees, the beard
# on); d: the cop. b-d share one framing (H6), so the change is the joke.
CAM510 = [(468, 540, 1.75)]
DON510 = [(270, 808, 1.42)]                # in the doorway, square on
HAT510 = []
NOBELT510 = [True]                         # v10: 5.10c, the undone belt's hanging ends left off
NOGLOVE510 = [True]                        # v9: the white glove dropped (one hand per wrist)
HATFLOOR510 = [True]                       # v5 (Tomas: A): the Santa hat dropped on the floor at his feet
OTS510 = [True]                            # v6: b-d over Father's shoulder (his back, bottom left), the door his POV
OTS510_RIG = [True]
CAPBEARD510 = [True]                       # v12: 5.10d, the beard hooked on his cap's badge (6.1 starts from it)
CAM6 = {"63a": (262, 520, 1.45)}
SOFIA63A = [(140, 960, 1.5)]
SOFIA63B = [(160, 800, 1.45)]
BACK63 = [(350, 560, 0.95)]
LEAN63 = [0.30]
SOFIA63 = [(130, 866, 1.5)]
DON6 = {"61a": (270, 836, 1.42), "61b": (250, 836, 1.42), "62a": (300, 836, 1.42), "63": (330, 856, 1.42), "63a": (452, 900, 1.42), "63b": (350, 2000, 1.42)}
OTS510_SLEEP = [True]
OTS510_SLEEP_AT = [(226, 912, 1.3, -0.42)]
OTS510_CL = [True]
OTS510_CL_AT = [(468, 846, 1.5)]
OTS510_RIG_AT = [(122, 836, 1.6)]
OTS510_AT = [(96, 880, 1.95, 0.30)]
HATFLOOR510_D = [True]                     # v5b (cold v5: "the hat vanished from the floor in d" 2/2): it stays
HATFLOOR510_AT = [(-6, 52, 0.10)]         # (dx from DON510 x in screen units, dy below the feet, rotation)
HATHAND510 = [False]                       # v4: the Santa hat in his own fist, low at his side
HATLOW510 = [(40, -150), -2.8]
FIX510 = [True]                            # v3: hat half off in c, trousers as two bunched legs, no stain in b/c
CLUB510 = [True]                           # v2: the club round the door (wall studs, sconces, patrons' backs)
DOOR510 = [(150, 390, 230, 812)]           # the door's opening: x0, x1, y0, y1 (screen units)


COPBACK63 = [True]
BEARD_LOOPS = [True]                       # v2 (cold: the beard off his face "a tuft, a fist" 2/2): its elastic loops drawn


def cop_back(k, x, y, s=1.0, torch=True, legs=False, keys=None, loops=False):
    """Don the cop from behind (6.3b v3): (x, y) his head's centre, dh_back.don_back's proportions. The vest's back over
    the white shirt, the bald head, the cap from behind (no badge, no visor); both arms bent behind his back, both white
    gloves on the bearded torch (canon handle_grip twice, the wrists into the cuffs)."""
    import dh_back as db_
    import don_on5 as dn
    import of_cast as oc_
    import on4_cast as c4
    from kit import cut, ellipse
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    cut(k, [(-150, 150), (-140, 100), (-90, 74), (-34, 66), (34, 66), (90, 74), (140, 100), (150, 150), (140, 560), (-140, 560)],
        db_.SHIRT, shadow=False, lw=3)                                                   # the shirt: shoulders, no hanging sleeves
    cut(k, [(-124, 112), (-96, 84), (-40, 74), (40, 74), (96, 84), (124, 112), (128, 560), (-128, 560)], db_.VEST, shadow=False, lw=3)
    c.set_source_rgba(1, 1, 1, 0.16); c.set_line_width(3); c.move_to(0, 92); c.line_to(0, 560); c.stroke()
    cut(k, [(-40, 40), (40, 40), (44, 80), (-44, 80)], db_.SKIN, shadow=False, lw=2.6)
    cut(k, [(-46, 70), (0, 82), (46, 70), (40, 86), (0, 96), (-40, 86)], db_.SHIRT, shadow=False, lw=2.2)
    for sx in (-1, 1):
        ellipse(k, sx * 64, 2, 11, 18, db_.SKIN, 7101 + sx, shadow=False, lw=2.4)
    ellipse(k, 0, -6, 64, 70, db_.SKIN, 7100, shadow=False, lw=3)
    c.set_source_rgba(0.80, 0.55, 0.45, 0.5); c.set_line_width(2.5)
    for yy in (38, 48):
        c.move_to(-22, yy); c.curve_to(-8, yy + 4, 8, yy + 4, 22, yy); c.stroke()
    cut(k, [(-74, -40), (-92, -96), (-60, -118), (60, -118), (92, -96), (74, -40)], (0.96, 0.96, 0.95), shadow=False, lw=3)   # the cap's crown
    cut(k, [(-72, -44), (72, -44), (70, -18), (-70, -18)], (0.10, 0.10, 0.12), shadow=False, lw=2.6)                          # its band
    if legs:                                                                              # 6.7: whole, standing: trousers, shoes
        cut(k, [(-126, 556), (126, 556), (120, 1010), (8, 1010), (0, 640), (-8, 1010), (-120, 1010)], (0.72, 0.72, 0.74), shadow=False, lw=3)
        for sx in (-1, 1):
            cut(k, [(sx * 6, 1004), (sx * 128, 1004), (sx * 132, 1036), (sx * 6, 1036)], (0.10, 0.10, 0.12), shadow=False, lw=2.4)
    c.restore()
    if not torch:                                                                         # the arms down at his sides
        import hands_ps as hp
        import props_on5 as po
        for sx in (-1, 1):
            sh = (x + sx * 134 * s, y + 126 * s); el = (x + sx * 158 * s, y + 300 * s); wr = (x + sx * 160 * s, y + 452 * s)
            db_._sleeve(c, [sh, el, wr], 40 * s)
            if keys and sx == keys:
                po.keys(k, wr[0], wr[1] + 34 * s, 4.4 * s, 0.0, 0.06, v4=True)
            hp.draw(k, "grab" if (keys and sx == keys) else "relax", wr[0], wr[1] + 30 * s, 62 * s, c4.GLOVE_WHITE, (0, 1), sx)
        return
    tx, ty = x, y + 300 * s                                                              # the torch, level, across his back
    for sx in (-1, 1):                                                                   # both sleeves: shoulder, elbow out, wrist in
        sh = (x + sx * 128 * s, y + 126 * s); el = (x + sx * 176 * s, y + 262 * s); wr = (tx + sx * 36 * s, ty - 30 * s)   # v3b: the wrists down into the grips' cuffs
        db_._sleeve(c, [sh, el, wr], 40 * s)
    dn.beard_loose(k, tx - 96 * s, ty + 34 * s, s * 1.5, 0.05, loops=loops)              # the beard under the lens end
    dn.torch(k, tx - 6 * s, ty, s * 3.4, math.pi, False)
    for sx in (-1, 1):
        oc_.handle_grip(k, tx + sx * 34 * s, ty, 44 * s, math.pi, c4.GLOVE_WHITE)


def shot510(beat, out, scale=2):
    """b-d: the cloakroom door seen square on (its side-wall view was a sliver Don hid): two swing leaves with lit
    portholes, the cloakroom lit warm behind; Don in its doorway at one size and place for all three."""
    import don_on5 as dn
    import on4_cast as c4
    import on4_street as st_
    if beat == "a":
        return shot57("cx", out, scale)
    WS, HS = W * scale, H * scale
    rv = REV30[0]; REV30[0] = True
    _flags(True)
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg); c.scale(scale, scale); k = Ctx(c, 0)
        if beat in CAM6:                                                  # scene 6 inserts: a camera on the same set
            cx6, cy6, z6 = CAM6[beat]
            c.translate(W / 2, H / 2); c.scale(z6, z6); c.translate(-cx6, -cy6)
        g_ = cairo.LinearGradient(0, 0, 0, H); g_.add_color_stop_rgb(0, 0.12, 0.11, 0.11); g_.add_color_stop_rgb(1, 0.08, 0.08, 0.08)
        c.rectangle(0, 0, W, H); c.set_source(g_); c.fill()                       # the hall's wall
        c.set_source_rgb(0.16, 0.15, 0.15); c.rectangle(0, 812, W, H - 812); c.fill()   # the floor
        if CLUB510[0]:                                                    # v2 (cold: "a grey void, not the club" 2/2): the
            c.set_source_rgb(0.20, 0.19, 0.19)                            # club's studded wall panel, two sconces, the
            for yy in range(60, 800, 46):                                 # patrons' backs at the frame's edges
                for xx in range(18, W, 46):
                    if not (130 < xx < 410 and yy > 200):
                        c.new_path(); c.arc(xx + (23 if (yy // 46) % 2 else 0), yy, 3.2, 0, 2 * math.pi); c.fill()
            for sx_ in (92, 448):
                c.set_source_rgb(0.12, 0.11, 0.11); c.rectangle(sx_ - 9, 300, 18, 34); c.fill()
                cb._glow(c, sx_, 300, 70, cb.WARM, 0.55)
                c.set_source_rgb(*cb.WARM_HI); c.new_path(); c.arc(sx_, 298, 7, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(0.25, 0.23, 0.21); c.rectangle(0, 806, W, 10); c.fill()   # a skirting board
            for px_, ph, hat in (() if (OTS510[0] and OTS510_RIG[0] and OTS510_CL[0]) else ((470, 0.92, False), (530, 1.0, True)) if OTS510[0] else ((40, 0.95, True), (110, 0.80, False), (470, 0.92, False), (530, 1.0, True))):
                hy_ = 960 - 150 * ph                                      # heads and shoulders, from behind, rim-lit
                c.set_source_rgb(0.06, 0.06, 0.07)
                c.new_path(); c.move_to(px_ - 70 * ph, 970); c.curve_to(px_ - 66 * ph, hy_ + 60 * ph, px_ + 66 * ph, hy_ + 60 * ph, px_ + 70 * ph, 970); c.fill()
                c.new_path(); c.arc(px_, hy_ + 10 * ph, 34 * ph, 0, 2 * math.pi); c.fill()
                if hat:
                    c.rectangle(px_ - 44 * ph, hy_ - 12 * ph, 88 * ph, 8 * ph); c.fill()
                    c.rectangle(px_ - 28 * ph, hy_ - 44 * ph, 56 * ph, 34 * ph); c.fill()
                c.set_source_rgba(*cb.WARM, 0.55); c.set_line_width(2.4)
                c.new_path(); c.arc(px_, hy_ + 10 * ph, 34 * ph, math.pi * 1.15, math.pi * 1.75); c.stroke()
        X0, X1, Y0, Y1 = DOOR510[0]
        g2 = cairo.RadialGradient((X0 + X1) / 2, Y0 + 260, 20, (X0 + X1) / 2, Y0 + 260, 360)   # the cloakroom, lit
        g2.add_color_stop_rgb(0, 0.92, 0.84, 0.66); g2.add_color_stop_rgb(1, 0.46, 0.40, 0.32)
        c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.set_source(g2); c.fill()
        for i_ in range(6):                                                   # coats on hooks behind him
            hx_ = X0 + 22 + i_ * (X1 - X0 - 44) / 5
            c.set_source_rgb(0.30, 0.27, 0.24); c.new_path(); c.move_to(hx_ - 16, Y0 + 70); c.line_to(hx_ + 16, Y0 + 70)
            c.line_to(hx_ + 22, Y0 + 230); c.line_to(hx_ - 22, Y0 + 230); c.close_path(); c.fill()
        c.set_source_rgb(*cb.INK); c.set_line_width(6); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.stroke()   # the frame
        x, feet, s_ = DON510[0]
        step = beat in ("61a", "61b", "62a", "63", "63a", "63b")                           # scene 6: he has stepped out, in front of the leaves
        if step:
            x, feet, s_ = DON6.get(beat, DON6["61a"])

        def _people():
            on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
            st0 = dn._stain
            if FIX510[0] and beat in "bc":
                dn._stain = lambda *a, **kw: None                            # v3: the stain read "a bouquet / a blob" 2/2
            try:
                if beat == "b":
                    dn.santa(k, x, feet, s_, "stand", "lost", (-1.0, 0.0), lean=-0.22)
                elif beat == "c":
                    if HATHAND510[0]:                                         # v4 (cold v3: the hanging hat read "an arm
                        dn.DOFF["low"] = (HATLOW510[0], HATLOW510[1])          # from off-screen" 2/2; third miss, the gesture
                        dn.POSES["doff_low"] = (-8, 0) + dn.ik(1, *HATLOW510[0])   # changes): the Santa hat in his own fist,
                        dn.HANDS["doff_low"] = ("relax", "grab")               # lowered at his side (canon: 4.3 doff)
                        o = dn.doff(k, x, feet, s_, "low", "lost", look=(-1.0, 0.0))
                    else:
                        dn.BELT_ENDS[0] = not NOBELT510[0]                     # v10 (cold: "a second pair of wrists" 1/2)
                        try:
                            o = dn.santa(k, x, feet, s_, "stand", "lost", (-1.0, 0.0), hat=False)
                        finally:
                            dn.BELT_ENDS[0] = True
                    if FIX510[0]:                                             # v3 (cold v2: hat -> cap "a continuity glitch"
                        hx_, hy_ = o["head"]                                  # 2/2): the Santa hat still half on, knocked
                        if not (HATHAND510[0] or HATFLOOR510[0]): HAT510.append((hx_, hy_))                             # off over his ear by the cap (drawn after it)
                        c.set_source_rgb(*cb.INK); c.set_line_width(2.6); c.set_line_cap(1)   # two motion ticks: it is falling
                        for i_ in ((0, 1) if not (HATHAND510[0] or HATFLOOR510[0]) else ()):
                            c.new_path(); c.move_to(hx_ - (92 + 12 * i_) * s_, hy_ - (30 - 16 * i_) * s_); c.line_to(hx_ - (106 + 12 * i_) * s_, hy_ - (18 - 16 * i_) * s_); c.stroke()
                        c.set_line_cap(0)
                    c4.traffic_cap(k, o["head"][0], o["head"][1], s_)
                    if FIX510[0] and HAT510 and not (HATHAND510[0] or HATFLOOR510[0]):
                        hx_, hy_ = HAT510.pop()
                        c.save(); c.translate(hx_ - 60 * s_, hy_ - 12 * s_); c.rotate(1.45); c.scale(1, -1)   # brim up his
                        dn._hat(k, 0, 40 * s_, s_); c.restore()                                                # side, tip hanging
                    if not NOGLOVE510[0]:                                     # v9 (count: 3 hands, the glove over his bare hand)
                        import hands_ps as hp                                     # one white glove on (the cop's), the other bare
                        (lx_, ly_), _ = o["hands"]
                        og = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.80, 0.80, 0.82), "shine": True}
                        try:
                            hp.draw(k, "quiet", lx_, ly_, 17 * s_, (0.96, 0.96, 0.96), (0.0, 1.0), -1)
                        finally:
                            hp.GLOVE[0] = og
                    ky = feet - 62 * s_
                    if FIX510[0]:                                             # v3 (cold v2: "a sack or a belly" 2/2): two
                        for sx in (-1, 1):                                    # bunched trouser legs round his knees, folds,
                            l0, l1 = x + sx * 2 * s_, x + sx * 50 * s_        # no fur: pulled down over his own trousers
                            a_, b_ = min(l0, l1), max(l0, l1)
                            c.new_path(); c.move_to(a_ - 3 * s_, ky - 16 * s_)
                            for i_ in range(5):                               # a wavy top edge (the gathered cloth)
                                c.line_to(a_ + (b_ - a_) * (i_ + 0.5) / 5, ky - (20 if i_ % 2 else 13) * s_)
                            c.line_to(b_ + 3 * s_, ky - 16 * s_); c.line_to(b_ + 5 * s_, ky + 18 * s_)
                            for i_ in range(5):
                                c.line_to(b_ - (b_ - a_) * (i_ + 0.5) / 5, ky + (22 if i_ % 2 else 15) * s_)
                            c.line_to(a_ - 5 * s_, ky + 18 * s_); c.close_path()
                            c.set_source_rgb(0.42, 0.40, 0.40); c.fill_preserve()
                            c.set_source_rgb(*cb.INK); c.set_line_width(3.4); c.stroke()
                            c.set_line_width(2.0)                             # the folds
                            for f_ in (-6, 4):
                                c.new_path(); c.move_to(a_ + 4 * s_, ky + f_ * s_)
                                c.curve_to(a_ + (b_ - a_) * 0.35, ky + (f_ + 5) * s_, a_ + (b_ - a_) * 0.65, ky + (f_ - 5) * s_, b_ - 4 * s_, ky + f_ * s_); c.stroke()
                    else:
                        for col, w_ in ((cb.INK, 0), ((0.42, 0.40, 0.40), 3)):    # trim round them
                            c.set_source_rgb(*col); c.new_path()
                            c.move_to(x - 48 * s_ - w_ * 0 , ky - 18 * s_); c.curve_to(x - 20 * s_, ky - 30 * s_, x + 20 * s_, ky - 30 * s_, x + 48 * s_, ky - 18 * s_)
                            c.line_to(x + 52 * s_, ky + 22 * s_); c.curve_to(x + 20 * s_, ky + 32 * s_, x - 20 * s_, ky + 32 * s_, x - 52 * s_, ky + 22 * s_)
                            c.close_path()
                            if w_ == 0:
                                c.set_line_width(4); c.stroke_preserve(); c.set_source_rgb(0.42, 0.40, 0.40); c.fill()
                        c.set_source_rgb(0.96, 0.96, 0.94); c.set_line_width(12 * s_); c.set_line_cap(1)   # the fur cuff
                        c.new_path(); c.move_to(x - 50 * s_, ky + 24 * s_); c.curve_to(x - 20 * s_, ky + 34 * s_, x + 20 * s_, ky + 34 * s_, x + 50 * s_, ky + 24 * s_); c.stroke()
                        c.set_line_cap(0)
                elif beat == "61a":                                           # 6.1: the cop steps out, the beard hooked on his
                    dc2_ = c4.don_cop2                                        # v2 (cold: "a second whistle on his chest" 2/2):
                    c4.don_cop2 = lambda *a_, **kw_: dc2_(*a_, **dict(kw_, whistle_in=True))   # Noir 4's whistle_in (the cord
                    try:                                                      # to his mouth, cheeks puffed), no whistle of mine
                        o = dn.cop(k, x, feet, s_, "stand", "neutral", (-0.4, 0.0), beard="cap3")
                    finally:
                        c4.don_cop2 = dc2_
                    hx_, hy_ = o["head"]
                    c.set_source_rgb(*cb.INK); c.set_line_width(3.0); c.set_line_cap(1)        # the blast
                    for i_, a_ in enumerate((-0.9, -0.45, 0.0, 0.45, 0.9)):
                        r0, r1 = 74 * s_, (96 + 10 * (i_ % 2)) * s_
                        for sd_ in (-1, 1):
                            qx, qy = hx_ + sd_ * 0, hy_ + 34 * s_
                            c.new_path(); c.move_to(qx + sd_ * r0 * math.cos(a_), qy + r0 * math.sin(a_)); c.line_to(qx + sd_ * r1 * math.cos(a_), qy + r1 * math.sin(a_)); c.stroke()
                    c.set_line_cap(0)
                elif beat == "61b":                                           # he has pulled it off the cap: pinched by its
                    dn.cop(k, x, feet, s_, "pinch", "annoyed", (1.0, 0.3), beard="pinch3", shake=True)   # elastic, shaken, stuck
                elif beat == "62a":                                           # it goes onto the torch: the bearded torch, lit
                    dn.cop(k, x, feet, s_, "torch", "lost", (-1.0, 0.2), beard="torch3", torch_=True, beam=True)
                elif beat == "63a":                                           # 6.3a (v2; v1's two-shot 0/2): close, the bearded
                    sx6, sf6, ss6 = SOFIA63A[0]                               # torch in his fist, her face leaning in at it
                    sf.sofia(k, sx6, sf6, ss6, "low", "knowing", (1.0, 0.8), gown=True, lean=LEAN63[0])
                    dn.cop(k, x, feet, s_, "torch", "lost", (-1.0, 0.3), beard="torch3", torch_=True, beam=False)
                elif beat == "63b":                                           # 6.3b: from behind him: the torch behind his back
                    import dh_back as db_                                     # in his white glove (handle_grip), the beard
                    import of_cast as oc_                                     # hanging; she, beyond, a brow up at his face
                    sx6, sf6, ss6 = SOFIA63B[0]
                    sf.sofia(k, sx6, sf6, ss6, "low", "knowing", (0.8, -0.2), gown=True)
                    bx6, by6, bs6 = BACK63[0]
                    if COPBACK2[0]:                                       # v5 (Tomas: "2/10, we have the lesson"): the rig's own back
                        cop_back2(k, bx6, by6 + 302 * bs6 * 1.8, bs6 * 1.8, rt=(2, -150), hands=("quiet", "grab"), torch="one", beard=True)
                    elif COPBACK63[0]:                                    # v3 (cold v2: the office Don's headset and one-armed
                        cop_back(k, bx6, by6, bs6, loops=BEARD_LOOPS[0])  # back 2/2): the cop's own back, both hands behind
                    else:
                        db_.don_back(k, bx6, by6, bs6)
                        c4.traffic_cap(k, bx6, by6 - 6 * bs6, bs6 * 1.12)
                        tx6, ty6 = bx6 + 10 * bs6, by6 + 280 * bs6
                        sh6 = (bx6 + 118 * bs6, by6 + 132 * bs6); el6 = (bx6 + 196 * bs6, by6 + 250 * bs6)
                        db_._sleeve(c, [sh6, el6, (tx6 + 56 * bs6, ty6 + 4 * bs6)], 40 * bs6)
                        dn.beard_loose(k, tx6 - 60 * bs6, ty6 + 30 * bs6, bs6 * 1.5, 0.05, loops=False)
                        dn.torch(k, tx6, ty6, bs6 * 2.6, math.pi, False)
                        oc_.handle_grip(k, tx6, ty6, 44 * bs6, math.pi, c4.GLOVE_WHITE)
                elif beat == "63":                                            # the two-shot: she leans in at the beard, a brow up;
                    sx6, sf6, ss6 = SOFIA63[0]                                # the torch behind his back, the beard showing
                    sf.sofia(k, sx6, sf6, ss6, "low", "knowing", (1.0, 0.7), gown=True, lean=LEAN63[0])
                    tx6, ty6 = x + 70 * s_, feet - 150 * s_
                    dn.torch(k, tx6, ty6, s_ * 1.7, 0.5, False)
                    dn.beard_loose(k, tx6 + 40 * s_, ty6 + 50 * s_, s_, 0.05, loops=False)
                    dn.cop(k, x, feet, s_, "stand", "lost", (-1.0, -0.2))
                else:
                    dn.cop(k, x, feet, s_, "stand", "neutral", (-1.0, 0.0), beard="cap3" if CAPBEARD510[0] else "chin")
            finally:
                hands_v4.disable(); dn._stain = st0
        if not step:
            _people()
        W2 = (X1 - X0) / 2
        def leaf(xa, xb, ya, yb, yc, yd, port):                               # a leaf as a quad (open ones foreshortened)
            st_.poly(k, [(xa, ya), (xb, yb), (xb, yc), (xa, yd)], (0.32, 0.30, 0.29), 3.0)
            px_, py_ = (xa + xb) / 2, (ya + yd) / 2 - 60
            rr = max(6, abs(xb - xa) * 0.28)
            c.save(); c.translate(px_, py_); c.scale(max(0.35, abs(xb - xa) / W2) * 0.55, 1)
            c.set_source_rgb(*cb.WARM_HI); c.arc(0, 0, W2 * 0.28, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(*cb.INK); c.set_line_width(3); c.arc(0, 0, W2 * 0.28, 0, 2 * math.pi); c.stroke(); c.restore()
        if beat == "b":                                                       # the right leaf shut, the left swung in a crack:
            leaf(X0 + W2, X1, Y0, Y0, Y1, Y1, True)                           # he peers round the shut one's edge
            leaf(X0, X0 + W2 * 0.35, Y0 - 18, Y0 + 6, Y1 - 6, Y1 + 18, True)
        else:                                                                 # both leaves swung open toward us, foreshortened
            leaf(X0 - W2 * 0.42, X0, Y0 - 30, Y0, Y1, Y1 + 30, True)
            leaf(X1, X1 + W2 * 0.42, Y0, Y0 - 30, Y1 + 30, Y1, True)
        if step:
            _people()
        if OTS510[0] and beat not in ("63", "63a", "63b"):                                    # v6 (cold: "the patrons' eyes" / "maybe the old
            fx_, fy_, fs_, ft_ = OTS510_AT[0]                             # man's"): over Father's shoulder, his head from
            if OTS510_RIG[0]:                                             # v7 (Tomas: "a plain circle again?"): the rig back
                import backs_on5 as bo                                    # locked in 5.2 v10 (BACKS_RIG 2): his head turned
                rx_, ry_, rs_ = OTS510_RIG_AT[0]                          # to the door, ear, jaw, slicked clumps, velvet
                bo.father_back2(k, rx_, ry_, rs_, sd=1)
                if OTS510_CL[0]:                                          # v7 (cold: the right patrons "plain black circles"
                    qx_, qy_, qs_ = OTS510_CL_AT[0]                       # 2/2): the Client beside him, from behind (5.2's
                    if OTS510_SLEEP[0]:                                   # v10 (whole-scene cold: "he should be out cold"):
                        zx_, zy_, zs_, zr_ = OTS510_SLEEP_AT[0]           # slumped on Father's shoulder, as 5.6-5.8 left him
                        c.save(); c.translate(zx_, zy_ + 150 * zs_); c.rotate(zr_); c.translate(-zx_, -(zy_ + 150 * zs_))
                        bo.client_back2(k, zx_, zy_, zs_, sd=-1); c.restore()
                    else:
                        bo.client_back2(k, qx_, qy_, qs_, sd=-1)          # rig back), turned to the door too
            else:
                back_father(k, fx_, fy_, fs_, turn=ft_)                   # behind (canon back_father), turned to the door
        if (beat == "c" or (beat in ("d", "61a", "61b", "62a") and HATFLOOR510_D[0])) and FIX510[0] and HATFLOOR510[0] and not HATHAND510[0]:   # v5: the hat on the floor in front of
            dx_, dy_, r_ = HATFLOOR510_AT[0]                                        # him, on its side, no hand near it
            c.save(); c.translate(x + dx_ * s_, feet + dy_); c.rotate(r_); c.scale(1.0, 0.8)   # sitting crumpled on its brim
            dn._hat(k, 0, 0, s_ * 0.72); c.restore()
        ob.grey_layer(bg, ob.CHAR_G)
        bg.write_to_png(out)
    finally:
        REV30[0] = rv
        _flags(False)

# ---- scene 6, 6.4-6.7: the interrogation under the lamp (Tomas 1 Dec: the stock and noir references) -----------------
CAM64 = {"4": (286, 716, 1.7), "5": (334, 752, 2.2), "6": (352, 716, 3.0), "7": (316, 716, 1.62)}
CHAIR64 = [(262, 842)]                    # the chair's feet on the floor in front of the booth (world units)
SOF64 = [0.74]                            # her scale on the chair
DON64 = {"4": (384, 880, 0.43), "5": (338, 850, 0.43), "6": (318, 880, 0.43), "7": (430, 876, 0.43)}
LAMP64 = [(262, 584)]
CHAIR_V2 = [True]
BEARD65 = [False]                          # v3 (the beard off his face read as a hand three times): not in 6.5
DONLIT67 = [False]                         # v6: the spill's ellipse read "ghosted, a floating hat" 2/2; the room less dark instead
BACKSOF66 = [True, 132, 742, 1.55]
TILT64 = [-0.20, 8, 26]                   # v2 (cold: Father hidden 2/2): the Client lower on his shoulder
BACK66 = [(120, 800, 118)]                     # the lamp pulled down over her: the shade's rim (world units)


def _seated64(k, x, floor, s, pose, face, look, lean=0.0, st=None, gown=True):
    """Sofia on the chair, from the front: the chair's back, her rig above the hips (clipped), a seated skirt down to
    the floor. Returns her rig's dict; her rig's feet sit below the floor by the seat's drop."""
    import on4_street as st
    c = k.c
    h = 306 * s
    hip = floor - 0.50 * h                                        # where the seat is
    WOOD = (0.46, 0.34, 0.22)
    if CHAIR_V2[0]:                                               # v2 (cold: "a box she stands behind" 2/2): a chair that
        for sx in (-1, 1):                                        # shows: two back posts beside her arms, the top rail
            st.poly(k, [(x + sx * 0.25 * h - 4, hip - 0.52 * h), (x + sx * 0.25 * h + 4, hip - 0.52 * h), (x + sx * 0.25 * h + 4, hip + 0.02 * h), (x + sx * 0.25 * h - 4, hip + 0.02 * h)], WOOD, 1.6)
        st.poly(k, [(x - 0.27 * h, hip - 0.50 * h), (x + 0.27 * h, hip - 0.50 * h), (x + 0.27 * h, hip - 0.43 * h), (x - 0.27 * h, hip - 0.43 * h)], WOOD, 1.6)
    else:
        st.poly(k, [(x - 0.20 * h, hip - 0.40 * h), (x + 0.20 * h, hip - 0.40 * h), (x + 0.19 * h, hip), (x - 0.19 * h, hip)], (0.30, 0.22, 0.15), 1.8)
    c.save(); c.rectangle(x - 400, hip - 900, 800, 900 + 0.04 * h); c.clip()
    o = sf.sofia(k, x, hip + 0.46 * h, s, pose, face, look, gown=gown, coat=gown, lean=lean)
    c.restore()
    if CHAIR_V2[0]:                                               # the seat's edge out past her hips, the legs clear of
        st.poly(k, [(x - 0.29 * h, hip + 0.02 * h), (x + 0.29 * h, hip + 0.02 * h), (x + 0.30 * h, hip + 0.08 * h), (x - 0.30 * h, hip + 0.08 * h)], WOOD, 1.6)
        for sx in (-1, 1):                                        # the gown, which falls narrower between them
            st.poly(k, [(x + sx * 0.27 * h - 4, hip + 0.08 * h), (x + sx * 0.27 * h + 4, hip + 0.08 * h), (x + sx * 0.28 * h + 4, floor + 4), (x + sx * 0.28 * h - 4, floor + 4)], WOOD, 1.4)
        st.poly(k, [(x - 0.17 * h, hip + 0.01 * h), (x + 0.17 * h, hip + 0.01 * h), (x + 0.21 * h, hip + 0.14 * h), (x + 0.15 * h, floor),
                    (x - 0.15 * h, floor), (x - 0.21 * h, hip + 0.14 * h)], (0.07, 0.07, 0.08) if gown else SKIRT7, 1.8)
        for sx in (-1, 1):                                        # her shoes' toes under the hem
            st.poly(k, [(x + sx * 0.03 * h, floor - 2), (x + sx * 0.13 * h, floor - 2), (x + sx * 0.14 * h, floor + 5), (x + sx * 0.03 * h, floor + 5)], (0.03, 0.03, 0.04), 1.2)
    else:
        st.poly(k, [(x - 0.17 * h, hip + 0.02 * h), (x + 0.17 * h, hip + 0.02 * h), (x + 0.24 * h, hip + 0.16 * h), (x + 0.20 * h, floor),
                    (x - 0.20 * h, floor), (x - 0.24 * h, hip + 0.16 * h)], (0.07, 0.07, 0.08), 1.8)   # the gown over her knees
    c.set_source_rgba(1, 1, 1, 0.14); c.set_line_width(1.6)
    for sx in (-1, 1):
        c.new_path(); c.move_to(x + sx * 0.08 * h, hip + 0.14 * h); c.line_to(x + sx * 0.10 * h, floor - 4); c.stroke()
    for sx in (() if CHAIR_V2[0] else (-1, 1)):                    # the chair's front legs (v1)
        st.poly(k, [(x + sx * 0.22 * h - 3, hip + 0.18 * h), (x + sx * 0.22 * h + 3, hip + 0.18 * h), (x + sx * 0.23 * h + 3, floor + 4), (x + sx * 0.23 * h - 3, floor + 4)], (0.30, 0.22, 0.15), 1.4)
    return o


def _lamp64(c, x, y, pool_y, r=92):
    """The booth's lamp pulled down: cord, shade, its lit underside; the cone and its pool on the floor."""
    c.set_source_rgb(0.05, 0.05, 0.06); c.set_line_width(2.4); c.new_path(); c.move_to(x, y - 400); c.line_to(x, y - 30); c.stroke()
    c.new_path(); c.move_to(x - 16, y - 34); c.line_to(x + 16, y - 34); c.line_to(x + 54, y); c.line_to(x - 54, y); c.close_path()
    c.set_source_rgb(0.12, 0.12, 0.13); c.fill_preserve(); c.set_source_rgb(0.03, 0.03, 0.04); c.set_line_width(2.0); c.stroke()
    c.save(); c.translate(x, y); c.scale(54, 9); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(1.0, 1.0, 0.96); c.fill()


def _cone64(c, x, y, pool_y, r=92, new=True):
    if new:
        c.new_path()
    c.new_sub_path(); c.move_to(x - 54, y); c.line_to(x + 54, y); c.line_to(x + r, pool_y)
    c.save(); c.translate(x, pool_y); c.scale(r, r * 0.22); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.close_path()


def shot64(beat, out, scale=2):
    """6.4-6.7 on the booth's reverse set. "4": wide, her on the chair under the lamp, he walks the circle, the thread
    round the chair and his ankles; behind, Father watching, the Client asleep on him, Mom knitting, the guards.
    "5": close, he is behind her, his white glove up with the keys, the beard left on her shoulder.
    "7": she points at him; he has turned to Father and the guards; the yarn holds his ankles to her chair."""
    import props_on5 as po
    import don_on5 as dn
    import on4_cast as c4
    cam = CAM64[beat]
    WS, HS = W * scale, H * scale
    _flags(True); cb.V2[0] = True; sf.GLOVE_RIM[0] = True; pm5.V4[0] = True; sf.GLOVE_HAND[0] = True; cb.PANEL[0] = True
    cb.REV_GLASSES[0] = False
    import waiter_kit as wk_
    import mom_on5 as m5_
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 + [(wk_.GLOW, 1.0), (wk_.SCREEN, 1.0)]
    try:
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
        c.scale(scale, scale); c.save(); view(c, *cam); cb.rev_draw(c, layer="back"); c.restore()
        ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [])
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
        try:
          with hands_lr.shot(), on5_hands.people():
            fx, fs = cb.R_HOME["father"]
            ring = dc.RING_ON[0]; dc.RING_ON[0] = False
            try:
                dc.father(k, fx, 615, fs, (-20, 30, 20, -30), "hard", (0.5, 0.7) if beat != "7" else (0.9, 0.5))
            finally:
                dc.RING_ON[0] = ring
            cx_, cs_ = cb.R_HOME["client"]
            wl = co.FACES["warm"]; co.FACES["warm"] = dict(wl, lid=0.86)
            c.save(); c.translate(cx_, 615); c.rotate(TILT64[0]); c.translate(-cx_ + TILT64[1], -615 + TILT64[2])   # asleep on Father's shoulder
            try:
                co.client(k, cx_, 615, cs_, "open", "warm", look=(0.0, 0.6), roll=False, badge=False)
            finally:
                co.FACES["warm"] = wl
            c.restore()
            for gx_, flip in ((150, False), (410, True)):         # a guard at each end of the booth, hands clasped
                guard_clasp(k, gx_, 640, 0.40, flip=flip)
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
        fr = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fr); k = Ctx(c, 0)
        c.scale(scale, scale); view(c, *cam)
        cb.rev_draw(c, layer="front")
        c.save(); c.translate(LAMP64[0][0], CHAIR64[0][1]); c.scale(112, 26); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 0.94, 0.30); c.fill()                # the lamp's pool on the boards, under her chair
        on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
        try:
            m5_.granny(k, 132, 934, 0.40, "g_knit", "sweet", (0.6, -0.4))             # Mom at her table, knitting
            chx, chy = CHAIR64[0]; ss = SOF64[0]
            dx, dfeet, ds = DON64[beat]
            lx, ly = LAMP64[0]
            if beat == "4":
                so = _seated64(k, chx, chy, ss, "low", "unimpressed", (0.9, 0.0))
                dn.cop(k, dx, dfeet, ds / 0.36 * 0.62, "stand", "neutral", (-1.0, 0.2))
                m5_.yarn(k, [(176, 660), (168, 760), (chx - 70, chy + 6), (chx + 10, chy + 14), (chx + 60, chy + 2), (dx - 20, dfeet - 4),
                             (dx + 26, dfeet + 8), (dx + 46, dfeet - 6), (dx + 10, dfeet - 14), (chx + 56, chy - 12)], 2.2)
            elif beat == "5":
                do = dn.cop(k, dx, dfeet, ds / 0.36 * 0.62, "pinch", "neutral", (-0.8, 0.4))   # behind her chair, his glove up
                kx5, ky5 = do["hands"][1]
                po.keys(k, kx5, ky5 + 6, 1.5, 0.0, 0.12, v4=True)                          # the ring in his pinch, the keys
                import hands_ps as hp_                                                     # hanging; his fingers over it
                hp_.redraw_at(k, kx5, ky5)
                m5_.yarn(k, [(kx5 + 2, ky5 + 30), (kx5 + 14, ky5 + 90), (chx + 70, chy - 30), (chx + 40, chy + 10), (chx - 60, chy + 8)], 2.0)
                so = _seated64(k, chx, chy, ss, "low", "surprised", (0.9, -0.5))
                h5 = 306 * ss
                if BEARD65[0]:
                    dn.beard_loose(k, chx - 0.19 * h5, chy - 0.70 * h5, ss * 0.56, -0.12, loops=True)   # the beard, left on her shoulder
            elif beat == "6":                                             # over her shoulder: the lamp, the keys, his face
                do = dn.cop(k, dx, dfeet, ds / 0.36 * 0.62, "pinch", "annoyed", (-0.6, 0.5))
                kx5, ky5 = do["hands"][1]
                po.keys(k, kx5, ky5 + 6, 1.5, 0.0, 0.10, v4=True)
                import hands_ps as hp_
                hp_.redraw_at(k, kx5, ky5)
                m5_.yarn(k, [(kx5 + 2, ky5 + 30), (kx5 + 10, ky5 + 80), (kx5 - 6, ky5 + 160), (kx5 + 4, ky5 + 300)], 2.0)
            else:
                import sofia_on5 as sfo
                orig_arm = sfo._gloved_arm

                def arm7(k_, sx_, sy_, a1, a2, seed, ln=48, w=17):          # her right arm: the point, a light rim under the
                    if sx_ > 0:                                            # whole glove (5.9's lesson: black on a dark room)
                        d_ = lambda q: (math.sin(math.radians(q)), math.cos(math.radians(q)))
                        ex_, ey_ = sx_ + d_(a1)[0] * ln, sy_ + d_(a1)[1] * ln
                        hx_, hy_ = ex_ + d_(a1 + a2)[0] * (ln + 16), ey_ + d_(a1 + a2)[1] * (ln + 16)
                        k_.c.set_source_rgb(0.86, 0.86, 0.90); k_.c.set_line_width(w * sfo.ARM_W[0] + 12); k_.c.set_line_cap(1); k_.c.set_line_join(1)
                        k_.c.new_path(); k_.c.move_to(sx_, sy_); k_.c.line_to(ex_, ey_); k_.c.line_to(hx_, hy_); k_.c.stroke()
                        k_.c.set_line_cap(0); k_.c.set_line_join(0)
                        sfo.GLOVE_SHAPE[0] = "point"
                    else:
                        sfo.GLOVE_SHAPE[0] = "quiet"
                    return orig_arm(k_, sx_, sy_, a1, a2, seed, ln, w)
                sfo._gloved_arm = arm7
                try:
                    so = _seated64(k, chx, chy, ss, _sofia_pose("_67", (-30, 74), (112, -8)), "knowing", (1.0, -0.2))
                finally:
                    sfo._gloved_arm = orig_arm; sfo.GLOVE_SHAPE[0] = "quiet"
                bs7 = (ds / 0.36 * 0.62) * 0.36                               # he has turned to the booth: his back to us,
                if COPBACK2[0]:
                    cop_back2(k, dx, dfeet, ds / 0.36 * 0.62, keys=-1, hands=("grab", "relax"))
                else:
                    cop_back(k, dx, dfeet - 1036 * bs7, bs7, torch=False, legs=True, keys=-1)   # the keys still in his glove
                m5_.yarn(k, [(176, 660), (168, 760), (chx - 70, chy + 6), (chx + 10, chy + 14), (chx + 60, chy + 2), (dx - 22, dfeet - 6),
                             (dx + 24, dfeet + 4), (dx + 24, dfeet - 12), (dx - 22, dfeet - 14), (chx + 56, chy - 10)], 2.2)
            _lamp64(c, lx if beat != "6" else DON64["6"][0] + 26, ly, chy)
        finally:
            hands_v4.disable()
        ob.grey_layer(fr, ob.CHAR_G)
        c = cairo.Context(bg); c.set_source_surface(fr, 0, 0); c.paint()
        c.scale(scale, scale); view(c, *cam)                       # the light: the cone, and the dark outside it
        if beat == "6":
            lx = DON64["6"][0] + 26                                       # 6.6: the lamp between them, over him and the keys
        c.new_path(); c.rectangle(-400, -400, 1400, 1800); _cone64(c, lx, ly, chy, 104, new=False)
        if beat == "7":                                                   # 6.7: Father's eyes, in a slit of light
            fx7 = cb.R_HOME["father"][0]
            c.new_sub_path(); c.save(); c.translate(fx7, 470); c.scale(52, 60); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            if DONLIT67[0]:                                               # v5 (cold: his back "grey, the cap melts into the
                d7 = DON64["7"]                                           # dark" 2/2): the lamp's spill on him too
                c.new_sub_path(); c.save(); c.translate(d7[0], d7[1] - 118); c.scale(58, 150); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(0, 0, 0, {"6": 0.55, "7": 0.16}.get(beat, 0.30)); c.fill()
        if beat == "6":                                                   # her head and bare shoulder from behind, in the
            c.identity_matrix(); c.scale(scale, scale)                    # foreground (screen units): the white bob, a hoop
            c.set_fill_rule(cairo.FILL_RULE_WINDING)
            if BACKSOF66[0]:                                              # v2 (lesson 87): her rig's own back view
                L6 = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c6 = cairo.Context(L6); c6.scale(scale, scale)
                back_sofia(Ctx(c6, 0), BACKSOF66[1], BACKSOF66[2], BACKSOF66[3])
                ob.grey_layer(L6, ob.CHAR_G)                              # greyed as every person is, the hoops kept gold
                c.identity_matrix(); c.set_source_surface(L6, 0, 0); c.paint()
            else:
                hx6, hy6, r6 = BACK66[0]
                c.new_path(); c.move_to(hx6 - r6 * 1.9, 980); c.curve_to(hx6 - r6 * 1.7, hy6 + r6 * 1.25, hx6 + r6 * 1.7, hy6 + r6 * 1.25, hx6 + r6 * 1.9, 980)
                c.close_path(); c.set_source_rgb(0.42, 0.40, 0.40); c.fill_preserve(); c.set_source_rgb(0.05, 0.05, 0.06); c.set_line_width(3); c.stroke()
                c.new_path(); c.move_to(hx6 - r6 * 1.02, hy6 + r6 * 1.05); c.line_to(hx6 - r6 * 1.06, hy6 - r6 * 0.2)
                c.curve_to(hx6 - r6 * 1.0, hy6 - r6 * 1.3, hx6 + r6 * 1.0, hy6 - r6 * 1.3, hx6 + r6 * 1.06, hy6 - r6 * 0.2); c.line_to(hx6 + r6 * 1.02, hy6 + r6 * 1.05); c.close_path()
                c.set_source_rgb(0.84, 0.84, 0.86); c.fill_preserve(); c.set_source_rgb(0.05, 0.05, 0.06); c.stroke()
                c.set_source_rgba(0.05, 0.05, 0.06, 0.5); c.set_line_width(2)
                for i_ in range(-3, 4):
                    c.new_path(); c.move_to(hx6 + i_ * r6 * 0.26, hy6 - r6 * 0.9); c.curve_to(hx6 + i_ * r6 * 0.30, hy6, hx6 + i_ * r6 * 0.30, hy6 + r6 * 0.5, hx6 + i_ * r6 * 0.28, hy6 + r6 * 1.0); c.stroke()
                c.set_source_rgb(0.05, 0.05, 0.06); c.set_line_width(r6 * 0.17)
                c.new_path(); c.arc(hx6 + r6 * 1.16, hy6 + r6 * 0.72, r6 * 0.26, 0, 2 * math.pi); c.stroke()
                c.set_source_rgb(*m5_.GOLD); c.set_line_width(r6 * 0.11)
                c.new_path(); c.arc(hx6 + r6 * 1.16, hy6 + r6 * 0.72, r6 * 0.26, 0, 2 * math.pi); c.stroke()
        bg.write_to_png(out)
    finally:
        _flags(False); cb.V2[0] = False; sf.GLOVE_RIM[0] = False; pm5.V4[0] = False; sf.GLOVE_HAND[0] = False; cb.PANEL[0] = False
        cb.REV_GLASSES[0] = True


# ---- Don the cop from behind, from his rig's own parts (lesson 87; Tomas 1 Dec: cop_back "2/10, we have the lesson") -
COPBACK2 = [True]
BACK_MASTER = [True]                       # v2: the audited back (False: v1, as 6.3b v5 / 6.7 v4 were drawn)
VESTB = [(-47, -258, 51, -100)]           # the vest's back in person units: half width at the shoulders, top, at the hem, hem


def _cap_back(k, hx, hy, s):
    """c4.traffic_cap from behind: its own top and band (same points and colours), no visor, no badge."""
    import on4_cast as c4
    from kit import cut
    c = k.c
    c.save(); c.translate(hx, hy - 44 * s); c.scale(s, s)
    cut(k, [(-50, 0), (-60, -30), (-44, -44), (44, -44), (60, -30), (50, 0)], c4.CAP_WHITE, shadow=False, lw=2.4)
    cut(k, [(-50, 0), (50, 0), (50, 16), (-50, 16)], c4.CAP_BAND, shadow=False, lw=2.2)
    if BACK_MASTER[0]:                                            # the crown's seam, round the back
        c.set_source_rgba(0.16, 0.11, 0.09, 0.45); c.set_line_width(1.4)
        c.new_path(); c.move_to(-57, -22); c.curve_to(-30, -17, 30, -17, 57, -22); c.stroke()
    c.restore()


def cop_back2(k, x, feet, s, lt=None, rt=None, hands=None, torch=False, keys=0, beard=False):
    """Don the cop from behind, built from the cop rig itself (dn.cop: the same body, sleeves, gloves, trousers, shoes
    and measures), not drawn from nothing: the rig with no face, the cap's own top and band without visor or badge, the
    vest's back laid over his chest (the shirt front, the tag, the shield and the cord are the front's), the neck's
    folds; then his arms again on top (they are on our side of him), by the rig's own second pass through the bones'
    outlines. lt, rt: hand targets in person units (None: the arm hangs). torch: across his back in both gloves
    (canon handle_grip, as dn.cop's own torch); keys: -1 / 1, the ring in that hand (screen side)."""
    import don_on5 as dn
    import on4_cast as c4
    import of_cast as oc_
    import props_on5 as po
    import hands_ps as hp_
    import don_ps
    from kit import cut
    dv_ = don_ps.dv
    c = k.c
    pose = (dn.ik(-1, *lt) if lt else (-6, 0)) + (dn.ik(1, *rt) if rt else (6, 0))
    hands = hands or (("quiet", "quiet") if BACK_MASTER[0] else ("relax", "relax"))   # from behind the thumb is in front of the palm
    dn.POSES["_back"] = pose; dn.HANDS["_back"] = hands
    f0, sh0, wh0, cap0, st0 = dn._faces, c4.shield, c4.whistle, c4.traffic_cap, dn._stain
    import kit as kit_
    bh0, tx0 = kit_.BADGE_HOOK, kit_.text
    kit_.BADGE_HOOK = (lambda *a, **kw: None)                     # the name tag and the vest's logo are the front's
    kit_.text = lambda *a, **kw: None
    dn._faces = lambda orig: (lambda *a, **kw: None)
    c4.shield = lambda *a, **kw: None; c4.whistle = lambda *a, **kw: None; c4.traffic_cap = _cap_back
    dn._stain = lambda *a, **kw: None
    try:
        c.push_group()
        o = dn.cop(k, x, feet, s, "_back", "neutral", (0, 0))
        rig = c.pop_group()
    finally:
        dn._faces, c4.shield, c4.whistle, c4.traffic_cap, dn._stain = f0, sh0, wh0, cap0, st0
        kit_.BADGE_HOOK, kit_.text = bh0, tx0
    c.set_source(rig); c.paint()
    hx, hy = o["head"]
    S = (feet - hy) / 302.0                                       # person units to frame units (HEAD = -302)
    P = lambda px, py: (x + px * S, feet + py * S)
    w0, y0, w1, y1 = VESTB[0]
    if BACK_MASTER[0]:                                            # v2 (the back audit 6/10, Tomas 1 Dec: no hair band; the rest)
        skin = kit_.PEOPLE["DON"]["skin"]
        c.save(); c.translate(x, feet); c.scale(S, S)
        c.save(); c.new_path(); c.rectangle(-60, -327.6, 120, 40); c.clip()            # (below the cap's band only)
        c.save(); c.translate(-14, -332); c.rotate(-0.5); c.scale(1, 0.5); c.new_path(); c.arc(0, 0, 17, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*skin); c.fill(); c.restore()            # the forehead's shine is the front's
        for sx in (-1, 1):                                        # the ears' backs, over the temples' grey (narrower from here)
            c.save(); c.translate(sx * 51.5, -292); c.scale(4.6, 9.5); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*dv_.INK); c.set_line_width(1.4); c.stroke()
        c.set_source_rgba(0.80, 0.55, 0.45, 0.7); c.set_line_width(1.5); c.set_line_cap(1)   # the nape: two folds (dh_back's)
        for yy in (-268, -263):
            c.new_path(); c.move_to(-10, yy + 3); c.curve_to(-4, yy, 4, yy, 10, yy + 3); c.stroke()   # bowed up: a fold, not a smile
        c.set_line_cap(0)
        cut(k, [(-21, y0 - 2), (21, y0 - 2), (40, y0 + 5), (48, y0 + 16), (w1, y1), (-w1, y1), (-48, y0 + 16), (-40, y0 + 5)],
            dv_.VEST, shadow=False, lw=2.4)                       # the vest's back, the rig's own navy, sloped shoulders
        c.set_source_rgb(*dv_.VEST_SHADE)
        for sx in (-1, 1):                                        # the armholes' shade
            c.new_path(); c.move_to(sx * 47, y0 + 18); c.curve_to(sx * 38, y0 + 34, sx * 40, y0 + 58, sx * 49, y0 + 70); c.line_to(sx * 49, y0 + 18); c.close_path(); c.fill()
        c.set_line_width(1.8)
        c.new_path(); c.move_to(-45, y0 + 24); c.curve_to(-20, y0 + 31, 20, y0 + 31, 45, y0 + 24); c.stroke()   # the yoke's seam
        for sx in (-1, 1):                                        # the two side seams
            c.new_path(); c.move_to(sx * 30, y0 + 29); c.curve_to(sx * 33, y0 + 80, sx * 35, y1 - 40, sx * 36, y1 - 7); c.stroke()
        cut(k, [(-w1, y1 - 7), (w1, y1 - 7), (w1, y1), (-w1, y1)], dv_.VEST_SHADE, shadow=False, lw=1.6)        # the fleece hem
        c.new_path(); c.move_to(-21, y0 - 2); c.curve_to(-10, y0 + 3, 10, y0 + 3, 21, y0 - 2)                   # the shirt's collar: a
        c.line_to(22, y0 - 9); c.curve_to(10, y0 - 5, -10, y0 - 5, -22, y0 - 9); c.close_path()                 # narrow curved band
        c.set_source_rgb(*dv_.SHIRT); c.fill_preserve(); c.set_source_rgb(*dv_.INK); c.set_line_width(1.6); c.stroke()
        c.new_path(); c.rectangle(-14, y1 + 0.5, 28, 24); c.set_source_rgb(*dv_.KHAKI); c.fill()                # no fly at the back
        cut(k, [(-49, y1), (49, y1), (49, y1 + 6), (-49, y1 + 6)], dv_.BELT, shadow=False, lw=1.4)              # the belt
        c.set_source_rgb(*dv_.KHAKI_GAP); c.set_line_width(1.6)
        c.new_path(); c.move_to(0, y1 + 6); c.line_to(0, y1 + 34); c.stroke()                                   # the seat's seam
        for sx in (-1, 1):                                        # two welt pockets
            c.new_path(); c.move_to(sx * 12, y1 + 20); c.line_to(sx * 37, y1 + 18); c.stroke()
            c.new_path(); c.arc(sx * 24.5, y1 + 24, 1.6, 0, 2 * math.pi); c.fill()
        c.restore()
    else:
        c.save(); c.translate(x, feet); c.scale(S, S)
        cut(k, [(w0, y0), (-w0, y0), (w1, y1), (-w1, y1)], (0.13, 0.13, 0.17), shadow=False, lw=2.4)            # the vest's back
        c.set_source_rgba(1, 1, 1, 0.16); c.set_line_width(1.6); c.new_path(); c.move_to(0, y0 + 8); c.line_to(0, y1); c.stroke()
        cut(k, [(-17, y0 - 3), (17, y0 - 3), (15, y0 + 5), (0, y0 + 9), (-15, y0 + 5)], (0.98, 0.98, 0.96), shadow=False, lw=1.6)   # the collar
        cut(k, [(-48, y1), (48, y1), (48, y1 + 20), (-48, y1 + 20)], dv_.KHAKI, shadow=False, lw=1.6)             # the trousers' seat
        cut(k, [(-49, y1 - 1), (49, y1 - 1), (49, y1 + 5), (-49, y1 + 5)], (0.24, 0.18, 0.13), shadow=False, lw=1.4)   # the belt
        c.set_source_rgb(0.12, 0.10, 0.09); c.set_line_width(1.6); c.new_path(); c.move_to(0, y1 + 5); c.line_to(0, y1 + 22); c.stroke()
        c.set_source_rgba(0.80, 0.55, 0.45, 0.6); c.set_line_width(1.4)                                         # the neck's folds
        for yy in (-272, -267):
            c.new_path(); c.move_to(-9, yy); c.curve_to(-3, yy + 2, 3, yy + 2, 9, yy); c.stroke()
        c.restore()
    d_ = lambda q: (math.sin(math.radians(q)), math.cos(math.radians(q)))

    def _again(path):                                             # his arms again, over the vest's back, piece by piece
        c.save(); c.new_path(); path(); c.clip(); c.set_source(rig); c.paint(); c.restore()
    for sd_, (a1, a2), hand in ((-1, pose[:2], o["hands"][0]), (1, pose[2:], o["hands"][1])):
        sh = P(sd_ * 40, -244); el = (sh[0] + d_(a1)[0] * 48 * S, sh[1] + d_(a1)[1] * 48 * S)
        for a_, b_ in ((sh, el), (el, hand)):
            L = math.hypot(b_[0] - a_[0], b_[1] - a_[1]) or 1.0
            ux, uy = (b_[0] - a_[0]) / L, (b_[1] - a_[1]) / L
            nx, ny = -uy * 9.8 * S, ux * 9.8 * S

            def quad(a_=a_, b_=b_, ux=ux, uy=uy, nx=nx, ny=ny):
                c.move_to(a_[0] + nx, a_[1] + ny); c.line_to(b_[0] + ux * 4 * S + nx, b_[1] + uy * 4 * S + ny)
                c.line_to(b_[0] + ux * 4 * S - nx, b_[1] + uy * 4 * S - ny); c.line_to(a_[0] - nx, a_[1] - ny); c.close_path()
            _again(quad)
        _again(lambda: c.arc(el[0], el[1], 9.8 * S, 0, 2 * math.pi))
        _again(lambda: c.arc(hand[0], hand[1], 17 * S, 0, 2 * math.pi))
    (lx, ly), (rx, ry) = o["hands"]
    if torch == "one":                                            # v3 (cold: both hands behind him "cuffed, empty gloves"
        tx, ty = rx, ry                                           # 2/2): the torch in one glove behind his back, the other
        if beard:                                                 # arm hanging free
            dn.beard_loose(k, tx - 34 * S, ty + 12 * S, S, 0.05, loops=True)
        dn.torch(k, tx - 4 * S, ty, S * 1.7, math.pi, False)
        oc_.handle_grip(k, tx, ty, 26 * S, math.pi, c4.GLOVE_WHITE)
    elif torch:                                                   # the torch across his back, a glove at each end of the grip
        tx, ty = (lx + rx) / 2, (ly + ry) / 2
        if beard:
            dn.beard_loose(k, tx - 30 * S, ty + 12 * S, S, 0.05, loops=True)
        dn.torch(k, tx + 8 * S, ty, S * 1.7, math.pi, False)
        for hx_, hy_ in ((lx, ly), (rx, ry)):
            oc_.handle_grip(k, hx_, ty, 26 * S, math.pi, c4.GLOVE_WHITE)
    if keys:
        kx, ky = (lx, ly) if keys < 0 else (rx, ry)
        po.keys(k, kx, ky + 6 * S, 1.1 * S, 0.0, 0.06, v4=True)
        hp_.redraw_at(k, kx, ky)
    return o


# ---- scene 7, awake (Tomas 1 Dec /grill-me: the counter as the table; Mom's knitting is 6.4's g_knit; 7.1-7.3 first) ---
CAM7 = {"1": (650, 660, 1.25), "2": (790, 640, 2.1), "3": (720, 640, 1.55)}
SOF7 = [(588, 800, 0.47)]                 # Sofia on a chair at the counter's left end (world)
DON7 = {"1": (744, 812, 0.52), "3": (716, 812, 0.52)}
MOM7 = [(838, 732, 0.50)]                 # behind the counter at its right end, by DON's door
SKIRT7 = (0.20, 0.22, 0.30)               # her awake skirt (navy), on the chair
COFFEE = (0.40, 0.25, 0.14)


def _mom_knit7(k, x, feet, s, look=(0.0, 0.8), face="neutral"):
    """Mom awake (mom_fs, her office look) knitting with 6.4's own gesture: mom_on5's g_knit hand targets, her red
    knitting between the hands, the hands redrawn over it (the canon's order)."""
    import mom_bc as mb_
    import mom_fs as mfs_
    import mom_on5 as m5_
    o = mfs_.mom(k, x, feet, s, m5_.POSES["g_knit"], face, look, bag=False)   # the pose's own angles (a tuple)
    (lx, ly), (rx, ry) = o["hands"]
    if V7FIX[0]:
        o["piece"] = _knitx7(k, (lx, ly), (rx, ry), s * 1.05)
    else:
        m5_.knitting(k, (lx + rx) / 2, (ly + ry) / 2 + 6 * s, s * 1.05, 77, 4)
    import hands_ps as hp_
    for pt in ((lx, ly), (rx, ry)):
        hp_.redraw_at(k, *pt)
    return o


def _knitx7(k, lh, rh, s, rows=4):
    """v7 (the review: "both needles must cross where the knitting is"): one needle from each hand, their tips crossing
    over the middle; the red piece hangs from the crossing (mom_on5.knitting's panel, its needles left out)."""
    import mom_on5 as m5_
    from kit import cut
    c = k.c
    kx, ky = (lh[0] + rh[0]) / 2, (lh[1] + rh[1]) / 2 - 4 * s
    c.save(); c.translate(kx, ky + 4 * s); c.scale(s, s)
    h = 8 * rows
    cut(k, [(-24, -4), (22, -4), (25, h), (-25, h)], m5_.RED, shadow=False, lw=1.6)
    c.set_source_rgb(*m5_.RED_DARK); c.set_line_width(1.1)
    for j in range(rows):
        for i in range(5):
            x0 = -21 + i * 9
            c.new_path(); c.move_to(x0, -1 + j * 8); c.line_to(x0 + 4, 4 + j * 8); c.line_to(x0 + 8, -1 + j * 8); c.stroke()
    c.restore()
    for (hx, hy), sd in ((lh, 1), (rh, -1)):
        tx, ty = kx + sd * 22 * s, ky - 16 * s                       # past the middle, up: the tips cross over the piece
        for col, lw in ((m5_.INK, 5 * s), (m5_.NEEDLE, 3 * s)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.move_to(hx, hy); c.line_to(tx, ty); c.stroke()
        c.new_path(); c.arc(tx, ty, 2.6 * s, 0, 2 * math.pi); c.set_source_rgb(*m5_.INK); c.fill()
    return (kx, ky + (4 + h) * s)


def _mug7(k, x, y, s, tip=0.0):
    """v7: the canon mug (da_cups' v3 drawing, white glaze), its base at (x, y), tipped by tip; a contact shadow."""
    import da_cups as dcu
    c = k.c
    c.set_source_rgba(0, 0, 0, 0.22); c.save(); c.translate(x - 14 * s, y + 3); c.scale(22 * s, 4.5 * s); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.save(); c.translate(x, y); c.rotate(tip)
    dcu._mug_v3(k, s, (0.96, 0.96, 0.93))
    c.restore()


def _cup7(k, x, y, s, tip=0.0, spill=True):
    """A white office mug at (x, y) (its base), tipped by tip radians; coffee spilling when tipped."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(tip); c.scale(s, s)
    c.new_path(); c.rectangle(-11, -26, 22, 26); c.set_source_rgb(0.97, 0.97, 0.95); c.fill_preserve()
    c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    c.new_path(); c.arc(13, -13, 7, -1.4, 1.4); c.stroke()
    c.restore()
    if tip and spill:
        c.set_source_rgb(*COFFEE)
        mx, my = x + math.sin(tip) * 26 * s, y - math.cos(tip) * 26 * s
        c.new_path(); c.move_to(mx - 4 * s, my); c.curve_to(mx - 2 * s, my + 14 * s, mx + 6 * s, my + 24 * s, mx + 2 * s, my + 40 * s)
        c.curve_to(mx + 10 * s, my + 26 * s, mx + 8 * s, my + 10 * s, mx + 4 * s, my - 2 * s); c.close_path(); c.fill()
        for dx_, dy_, r_ in ((8, 30, 3), (-6, 22, 2.2), (14, 18, 1.8)):
            c.new_path(); c.arc(mx + dx_ * s, my + dy_ * s, r_ * s, 0, 2 * math.pi); c.fill()


def _stain7(k, x, y, s):
    c = k.c
    c.set_source_rgb(*COFFEE); c.new_path()
    pts = [(0, -14), (9, -10), (13, 0), (8, 12), (14, 22), (2, 18), (-6, 26), (-9, 10), (-14, 2), (-8, -9)]
    c.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for a, b in pts[1:]:
        c.line_to(x + a * s, y + b * s)
    c.close_path(); c.fill()


def shot7_counter(beat, out, scale=2):
    """(v1, rejected by Tomas 1 Dec: "not the counter") Scene 7 on the front desk set (ps_set.room: the tape, the throne), in colour. "1": the shape of 6.7: Sofia on a
    chair at the counter's left end, waking, her finger out; it tips Don's mug onto his vest; Mom knitting behind the
    counter. "2": over her shoulder, Mom across the counter lamp, knitting, eyes down; the umbrella shut on the counter,
    dripping. "3": the red knitting runs along the counter to a scarf round Don's neck, Father's keys on its end; he
    pulls his vest straight over the stain, eyes to the ceiling; Sofia's eyes on him."""
    import kit
    import ps_set as ps
    import fs_set4 as fs4
    import fs_storyboard_v17 as sb_
    import don_ps
    import mom_on5 as m5_
    import on4_props as pr
    import props_on5 as po
    import hands_ps as hp_
    cam = CAM7[beat]
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    c.save(); sb_.view(c, *cam)
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    mx, mf, ms = MOM7[0]

    def mom_back(k_):
        _mom_knit7(k_, mx, mf, ms, (0.0, 0.9) if beat != "1" else (-0.4, 0.9))
    orig = fs4.draw_set
    fs4.draw_set = lambda k_, cast=None, sleeves=False: orig(k_, {"mom_back": mom_back}, sleeves)
    try:
        ps.room(k, tape=True, phone=None, dim=False)
    finally:
        fs4.draw_set = orig
    try:
        sx, sf_, ss = SOF7[0]
        if beat == "2":
            pr.counter_lamp(k, mx - 74, fs4.F - 162, 1.0)
            m5_.brolly_shut(k, mx - 120, fs4.F - 150, math.pi / 2 + 0.05, 0.5, 3, hook=True)   # shut, hooked on the counter's edge
            c.set_source_rgba(0.55, 0.70, 0.90, 0.9)
            for i_ in range(3):                                   # dripping
                c.new_path(); c.arc(mx - 120, fs4.F - 30 + i_ * 14, 2.2, 0, 2 * math.pi); c.fill()
        elif beat == "1":
            fs4.shadow(k, sx, sf_ + 2, 30)
            o_s = _seated64(k, sx, sf_, ss, _sofia_pose("_71", (-26, 70), (104, -10)), "closed", (0.9, 0.2), lean=-0.10, gown=False)
            dx, df, ds = DON7["1"]
            fs4.shadow(k, dx, df + 2, 40)
            o_d = don_ps.don(k, dx, df, ds, "stand", "neutral", (-0.6, 0.6), hands=("relax", "grab"))
            hx_, hy_ = o_d["head"]
            _stain7(k, dx - 8 * ds / 0.6, hy_ + 150 * ds / 0.6, ds / 0.6)
            _cup7(k, o_s["hands"][1][0] + 16, o_s["hands"][1][1] - 2, 1.0, 1.1)   # her fingertip tips it: mid-fall, spilling
        else:
            fs4.shadow(k, sx, sf_ + 2, 30)
            _seated64(k, sx, sf_, ss, "hold", "knowing", (1.0, -0.2), gown=False)
            dx, df, ds = DON7["3"]
            fs4.shadow(k, dx, df + 2, 40)
            o_d = don_ps.don(k, dx, df, ds, "vest", "neutral", (0.2, -1.0))
            hx_, hy_ = o_d["head"]
            _stain7(k, dx - 8 * ds / 0.6, hy_ + 150 * ds / 0.6, ds / 0.6)
            S_ = ds / 0.6
            nk = hy_ + 74 * S_                                    # the scarf round his neck, from Mom's needles along the counter
            m5_.yarn(k, [(mx - 30, mf - 70), (mx - 110, fs4.F - 152), (dx + 60 * S_, fs4.F - 154), (dx + 30 * S_, nk + 6)], 6.0)
            c.set_source_rgb(*m5_.RED); c.set_line_width(14 * S_); c.set_line_cap(1)
            c.new_path(); c.move_to(dx - 34 * S_, nk); c.curve_to(dx - 10 * S_, nk + 14 * S_, dx + 10 * S_, nk + 14 * S_, dx + 34 * S_, nk); c.stroke()
            c.new_path(); c.move_to(dx - 24 * S_, nk + 6 * S_); c.line_to(dx - 30 * S_, nk + 70 * S_); c.stroke()
            c.set_line_cap(0)
            po.keys(k, dx - 30 * S_, nk + 76 * S_, 1.3, 0.0, 0.16, v4=True)   # Father's keys on its end
    finally:
        hands_v4.disable()
    c.restore()
    if beat == "2":                                               # over her shoulder: her head from behind, foreground
        c.identity_matrix(); c.scale(scale, scale)
        back_sofia(Ctx(c, 0), 120, 760, 1.5)
    surf.write_to_png(out)


# ---- scene 7 v2: Don's office (The Double Agent's S8 frame, da_s8), Mom knitting outside the glass (Tomas 1 Dec) ------
CAM7B = {"1": (270, 480, 1.0), "2": (300, 400, 1.55), "3": (300, 520, 1.25)}
MOM7B = [(318, 470, 0.46)]                # outside, behind the counter right past the glass (her legs hidden by it)
SOF7B = [(150, 772, 0.80)]                # inside, at the desk's left end, her head down on her arm
DON7B = {"1": (412, 742, 0.80), "3": (392, 742, 0.80)}
CRACK7 = [(474, 460)]
SLUMP7 = [0.42]                           # radians: her slump onto the arm                     # the window open a crack at the sill: where the yarn comes in


def _outside7(k, beat):
    """da_s8's far room (the wall, the skirting, the floor, the tape) with Mom outside instead of Don: behind the counter
    that stands right outside the glass, knitting, eyes down; her red yarn falls from the needles to the sill's crack."""
    import kit
    from kit import rect
    import da_s8 as d8
    import mom_on5 as m5_
    c = k.c
    x, y, w, h = d8.G
    c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, d8.HZ - y); c.fill()
    rect(k, x - 4, d8.HZ - 10, w + 8, 12, d8.SKIRT, 5601, shadow=False, lw=1.6)
    c.set_source_rgb(*kit.FLOOR); c.rectangle(x, d8.HZ + 2, w, y + h - d8.HZ); c.fill()
    d8._tape(k)
    mx, mf, ms = MOM7B[0]
    o = _mom_knit7(k, mx, mf, ms, (0.0, 1.0))
    d8.counter_back(k)
    (lx, ly), (rx, ry) = o["hands"]
    kx, ky = (lx + rx) / 2, (ly + ry) / 2 + 10 * ms
    cx_, cy_ = CRACK7[0]
    m5_.yarn(k, [(kx, ky), (kx + 10, ky + 30), (cx_ - 6, y + h - 34), (cx_, cy_)], 2.4)
    c.set_source_rgba(0.66, 0.71, 0.75, 0.24); c.rectangle(x, y, w, h); c.fill()          # through glass (da_s8 v4's grade, lighter)
    c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(x, y, w, h); c.fill()
    return o


def shot7_v1(beat, out, scale=2):
    """(v1 of the office version) Scene 7 v2 in Don's office (da_s8: the wall, the glass with its blinds, the desk), in colour. Outside the glass,
    behind the counter, Mom knits and never looks up; her red yarn comes in at a crack under the window.
    "1": the shape of 6.7: Sofia asleep at the desk's left end, her head on her arm, the other hand out; waking, her
    finger tips Don's mug onto his vest. "2": over her shoulder, Mom through the glass, knitting (Who authorized this?).
    "3": the yarn across the desk is a scarf round Don's neck, Father's keys on its end; he pulls his vest straight over
    the stain, eyes to the ceiling; Sofia's eyes on him."""
    import kit
    import da_s8 as d8
    import don_ps
    import mom_on5 as m5_
    import props_on5 as po
    import hands_ps as hp_
    cam = CAM7B[beat]
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    c.save(); c.translate(W / 2, H / 2); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    try:
        d8.office_wall(k)
        x, y, w, h = d8.G
        c.save(); c.rectangle(x, y, w, h); c.clip()
        _outside7(k, beat)
        c.restore()
        d8.glass(k, "tidy8")
        cx_, cy_ = CRACK7[0]
        c.set_source_rgb(0.10, 0.09, 0.08); c.rectangle(x + 8, y + h - 3, w - 16, 5); c.fill()   # the window open a crack
        sx, sf_, ss = SOF7B[0]
        if beat == "1":                                           # asleep: slumped sideways onto her own arm along the desk
            def _sleep():
                hip_ = sf_ - 0.5 * 306 * ss
                c.save(); c.translate(sx, hip_); c.rotate(SLUMP7[0]); c.translate(-sx, -hip_)
                o_ = sf.sofia(k, sx, sf_, ss, _sofia_pose("_71b", (-30, 70), (134, -6)), "closed", (0.8, 0.6), coat=False, gown=False)
                c.restore()
                m = cairo.Matrix(); m.translate(sx, hip_); m.rotate(SLUMP7[0]); m.translate(-sx, -hip_)
                o_["hands"] = [m.transform_point(*p_) for p_ in o_["hands"]]
                return o_
            so = d8.seated(k, _sleep)
        elif beat == "2":
            so = None
        else:
            so = d8.seated(k, lambda: sf.sofia(k, sx, sf_, ss, "hold", "knowing", (1.0, -0.1) if beat == "3" else (0.6, -0.8),
                                               coat=False, gown=False))
        dx, df, ds = DON7B.get(beat, DON7B["1"])
        if beat in ("1", "3"):
            od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand" if beat == "1" else "vest", "neutral",
                                                 (-0.7, 0.5) if beat == "1" else (0.1, -1.0), hands=("relax", "grab") if beat == "1" else None))
        d8.desk(k)
        m5_.yarn(k, [(cx_, cy_), (cx_ - 4, cy_ + 30), (cx_ - 14, d8.DESK_TOP_Y - 6)], 2.4)       # down the wall to the desk
        if beat == "1":
            S_ = ds / 0.6
            hx_, hy_ = od["head"]
            _stain7(k, dx - 6 * S_, hy_ + 104 * S_, S_)
            fx, fy = so["hands"][1]
            _cup7(k, fx + 16, fy + 6, 1.4, 1.05)                                                 # her finger tips his mug
            c.set_source_rgb(*COFFEE); c.set_line_width(5); c.set_line_cap(1)                    # the coffee arcs onto his vest
            c.new_path(); c.move_to(fx + 46, fy - 10); c.curve_to(fx + 70, fy - 30, dx - 30 * S_, hy_ + 80 * S_, dx - 8 * S_, hy_ + 100 * S_); c.stroke()
            c.set_line_cap(0)
            m5_.yarn(k, [(cx_ - 14, d8.DESK_TOP_Y - 6), (cx_ - 60, d8.DESK_TOP_Y + 20), (cx_ - 200, d8.DESK_TOP_Y + 44)], 2.4)
        elif beat == "3":
            S_ = ds / 0.6
            hx_, hy_ = od["head"]
            _stain7(k, dx - 6 * S_, hy_ + 104 * S_, S_)
            nk = hy_ + 74 * S_
            m5_.yarn(k, [(cx_ - 14, d8.DESK_TOP_Y - 6), (dx + 70 * S_, d8.DESK_TOP_Y - 12), (dx + 46 * S_, nk + 20 * S_), (dx + 34 * S_, nk + 4)], 2.4)
            c.set_source_rgb(*m5_.RED_DARK); c.set_line_width(17 * S_); c.set_line_cap(1)
            c.new_path(); c.move_to(dx - 36 * S_, nk); c.curve_to(dx - 12 * S_, nk + 16 * S_, dx + 12 * S_, nk + 16 * S_, dx + 36 * S_, nk); c.stroke()
            c.set_source_rgb(*m5_.RED); c.set_line_width(13 * S_)
            c.new_path(); c.move_to(dx - 36 * S_, nk); c.curve_to(dx - 12 * S_, nk + 16 * S_, dx + 12 * S_, nk + 16 * S_, dx + 36 * S_, nk); c.stroke()
            c.new_path(); c.move_to(dx - 26 * S_, nk + 6 * S_); c.line_to(dx - 34 * S_, nk + 64 * S_); c.stroke()
            c.set_line_cap(0)
            po.keys(k, dx - 34 * S_, nk + 70 * S_, 1.3, 0.0, 0.16, v4=True)                     # Father's keys on its end
        d8.light(k)
    finally:
        hands_v4.disable()
    c.restore()
    if beat == "2":
        c.identity_matrix(); c.scale(scale, scale)
        back_sofia(Ctx(c, 0), 84, 800, 1.15)
    surf.write_to_png(out)


# ---- scene 7 v3 (the outside review 6.5/10, Tomas 1 Dec "revise"): one prop chain, needles -> scarf -> neck -> keys ----
CAM7C = {"1": (275, 520, 1.3), "2": (290, 400, 1.6), "3": (300, 520, 1.3)}
MOM7C = [(250, 540, 0.80)]                # right behind the glass, big: her needles above the counter's edge
CRACK7C = [(300, 461)]
DON7C = [(404, 742, 0.80)]
SCARF_W = [11.0]                          # ONE width for the knitting from her needles to the keys


def _bez(p0, p1, p2, n=14):
    return [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * p1[1] + t * t * p2[1])
            for t in [i / float(n) for i in range(n + 1)]]


def _scarf7(k, pts, w=None):
    """The red knitting as one ribbed strip of one width through pts."""
    import mom_on5 as m5_
    c = k.c
    w = w or SCARF_W[0]
    c.set_line_cap(1); c.set_line_join(1)
    for col, ww, dash in ((cb.INK, w + 3.5, None), (m5_.RED, w, None), (m5_.RED_DARK, w * 0.72, [1.6, 5.0])):
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1 if dash is None else 0)
        c.set_dash(dash or []); c.stroke()
    c.set_dash([]); c.set_line_cap(0); c.set_line_join(0)


def shot7(beat, out, scale=2):
    """Scene 7 v3. The chain: Mom's needles (outside the glass, big) -> the scarf over the sill -> round Don's neck ->
    Father's keys on its end. "1": Sofia's waking finger knocks Don's mug over on the desk, the coffee onto his vest;
    the scarf slack. "2": Mom through the glass, knitting, eyes down. "3": she gives it one tug: the scarf taut, Don
    pulled by the neck, the keys jump; Sofia's eyes on him."""
    import kit
    from kit import rect
    import da_s8 as d8
    import don_ps
    import mom_on5 as m5_
    import props_on5 as po
    cam = CAM7C[beat]
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    c.save(); c.translate(W / 2, H / 2); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    try:
        d8.office_wall(k)
        x, y, w, h = d8.G
        cx_, cy_ = CRACK7C[0]
        c.save(); c.rectangle(x, y, w, h); c.clip()
        c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, d8.HZ - y); c.fill()
        rect(k, x - 4, d8.HZ - 10, w + 8, 12, d8.SKIRT, 5601, shadow=False, lw=1.6)
        c.set_source_rgb(*kit.FLOOR); c.rectangle(x, d8.HZ + 2, w, y + h - d8.HZ); c.fill()
        d8._tape(k)
        mx, mf, ms = MOM7C[0]
        mo_ = _mom_knit7(k, mx, mf, ms, (0.0, 1.0) if beat != "3" else (0.7, 0.9))
        d8.counter_back(k)
        (lx, ly), (rx, ry) = mo_["hands"]
        kx, ky = (lx + rx) / 2, (ly + ry) / 2 + 12 * ms
        _scarf7(k, [(kx, ky), (kx + 14, ky + 16), (cx_ - 4, cy_ - 26), (cx_, cy_ - 2)])            # from the needles to the sill
        c.set_source_rgba(0.66, 0.71, 0.75, 0.20); c.rectangle(x, y, w, h); c.fill()
        c.restore()
        d8.glass(k, "tidy8")
        c.set_source_rgb(0.10, 0.09, 0.08); c.rectangle(x + 8, y + h - 3, w - 16, 5); c.fill()      # the window open a crack
        dx, df, ds = DON7C[0]
        tug = 10 if beat == "3" else 0
        if beat == "1":
            sx, sf_, ss = SOF7B[0]

            def _sleep():
                hip_ = sf_ - 0.5 * 306 * ss
                c.save(); c.translate(sx, hip_); c.rotate(SLUMP7[0]); c.translate(-sx, -hip_)
                o_ = sf.sofia(k, sx, sf_, ss, _sofia_pose("_71b", (-30, 70), (134, -6)), "closed", (0.8, 0.6), coat=False, gown=False)
                c.restore()
                m = cairo.Matrix(); m.translate(sx, hip_); m.rotate(SLUMP7[0]); m.translate(-sx, -hip_)
                o_["hands"] = [m.transform_point(*p_) for p_ in o_["hands"]]
                return o_
            so = d8.seated(k, _sleep)
        elif beat == "3":
            sx, sf_, ss = SOF7B[0]
            d8.seated(k, lambda: sf.sofia(k, sx, sf_, ss, "hold", "knowing", (1.0, -0.1), coat=False, gown=False))
        if beat in ("1", "3"):
            def _don():
                c.save(); c.translate(dx, df); c.rotate(-0.07 if tug else 0.0); c.translate(-dx, -df)   # pulled by the neck
                o_ = don_ps.don(k, dx, df, ds, "stand" if beat == "1" else "vest", "neutral",
                                (-0.8, 0.7) if beat == "1" else (0.1, -1.0), hands=("relax", "relax") if beat == "1" else None)
                c.restore()
                return o_
            od = d8.seated(k, _don)
            hx_, hy_ = od["head"]
            hx_ -= tug
            S_ = (df - hy_) / 302.0
            nk = hy_ + 56 * S_
            st_ = (dx - 20 - tug, d8.DESK_TOP_Y - 30)                                               # the stain, where it landed
            c.save(); c.rectangle(-2000, -2000, 5000, 2000 + d8.DESK_TOP_Y + 2); c.clip()
            _stain7(k, st_[0], st_[1], 1.1)
            tail = [(hx_ + 26 * S_, nk + 4 * S_), (hx_ + 30 * S_, nk + 28 * S_), (hx_ + 28 * S_, nk + 50 * S_)]
            if beat == "3":                                                                         # the keys jump on the tug
                tail = [(hx_ + 26 * S_, nk + 4 * S_), (hx_ + 44 * S_, nk + 20 * S_), (hx_ + 64 * S_, nk + 26 * S_)]
            _scarf7(k, tail)
            po.keys(k, tail[-1][0], tail[-1][1] + 4, 1.25, 0.0 if beat == "1" else -0.5, 0.16, v4=True)
            _scarf7(k, _bez((hx_ - 36 * S_, nk), (hx_, nk + 20 * S_), (hx_ + 36 * S_, nk)))         # round his neck
            if beat == "3":                                                                         # taut: a straight line
                _scarf7(k, [(hx_ - 34 * S_, nk), (cx_ + 2, cy_ + 2)])
                c.set_source_rgb(*cb.INK); c.set_line_width(2.4); c.set_line_cap(1)
                for i_ in range(3):                                                                 # the keys' jingle
                    a_ = 0.5 + i_ * 0.6
                    kx_, ky_ = tail[-1][0] + 6, tail[-1][1] + 26
                    c.new_path(); c.move_to(kx_ + 30 * math.cos(a_), ky_ + 30 * math.sin(a_)); c.line_to(kx_ + 42 * math.cos(a_), ky_ + 42 * math.sin(a_)); c.stroke()
                c.set_line_cap(0)
            else:                                                                                   # slack: it sags
                _scarf7(k, _bez((hx_ - 34 * S_, nk), (hx_ - 70 * S_, nk + 60), (cx_ + 2, cy_ + 2)))
            c.restore()
        else:
            _scarf7(k, _bez((cx_ + 2, cy_ + 2), (cx_ + 4, cy_ + 90), (cx_ + 60, d8.DESK_TOP_Y + 40)))   # in over the sill, down, off frame
        d8.desk(k)
        if beat == "1":
            fx, fy = so["hands"][1]
            cxp, cyp = fx + 20, d8.DESK_TOP_Y + 8
            c.set_source_rgb(*COFFEE)                                                               # the puddle and the splash
            c.save(); c.translate(cxp + 48, cyp + 2); c.scale(30, 6); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            c.new_path(); c.move_to(cxp + 34, cyp - 10); c.curve_to(cxp + 52, cyp - 40, st_[0] - 18, st_[1] - 10, st_[0], st_[1])
            c.curve_to(st_[0] - 10, st_[1] + 12, cxp + 56, cyp - 8, cxp + 36, cyp + 2); c.close_path(); c.fill()
            for ddx, ddy, r_ in ((60, -34, 2.6), (74, -20, 2.0), (48, -44, 1.8)):
                c.new_path(); c.arc(cxp + ddx, cyp + ddy, r_, 0, 2 * math.pi); c.fill()
            _cup7(k, cxp, cyp, 1.4, 1.45, spill=False)                                              # on its side, mouth to him
            c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.set_line_cap(1)                     # the knock
            for dy_ in (-16, -6):
                c.new_path(); c.move_to(fx - 2, fy + dy_ - 14); c.line_to(fx + 10, fy + dy_ - 20); c.stroke()
            c.set_line_cap(0)
        d8.light(k)
    finally:
        hands_v4.disable()
    c.restore()
    if beat == "2":
        c.identity_matrix(); c.scale(scale, scale)
        back_sofia(Ctx(c, 0), 84, 800, 1.15)
    surf.write_to_png(out)


# ---- scene 7 v4 (Tomas 1 Dec /grill-me): 7.1 = 6.7's frame awake; Mom in the window over Sofia's head, on a chair,
# knitting, eyes down; the scarf leaves the window sideways and comes in through the open office door to Don's neck ----
CAM7D = {"1": CAM64["7"], "2": (222, 556, 2.6), "3": (330, 704, 1.45)}
WIN7 = [(176, 444, 348, 606)]             # the window over her chair (world): where 6.7's lamp hung
DOOR7 = [(478, 604, 548, 868)]            # the office door, open: its opening (world), at the frame's right
FLOOR7 = [780]                            # the office floor's far edge (world)
MOMW7 = [(262, 646, 0.50)]                # Mom outside the window, on a chair (her legs below the sill, not drawn)
DESK7Y = [968]
DBG7 = []
DON73 = [(388, 876, 0.43)]               # 7.3: a step into the room, so the scarf runs from the door to his neck                            # the desk, a low band across the bottom of the frame


RIB_A = [1.0]                              # the ribs' strength (v7 of 7.1: 0.4, "a segmented pipe")


def _scarf_fabric(k, pts, w=12.0, taut=False, shadow=None, seed=3):
    """The knitted scarf as fabric, not a cable: a strip whose width breathes along its length (thinner where it is
    pulled, fuller where it sags), its outline, a darker rib every few units across it, a fold where it bends hard;
    shadow: (dx, dy) of a soft contact shadow under it where it lies on a surface."""
    import mom_on5 as m5_
    import random
    rnd = random.Random(seed)
    c = k.c
    P = []                                                       # resample along the path
    for a, b in zip(pts[:-1], pts[1:]):
        L = max(1.0, math.hypot(b[0] - a[0], b[1] - a[1])); n = max(2, int(L / 4))
        for i in range(n):
            t = i / float(n); P.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    P.append(pts[-1])
    sm = [P[0]] + [((P[i - 1][0] + 2 * P[i][0] + P[i + 1][0]) / 4, (P[i - 1][1] + 2 * P[i][1] + P[i + 1][1]) / 4) for i in range(1, len(P) - 1)] + [P[-1]]
    P = sm
    N = len(P)
    L_, R_, NR = [], [], []
    for i in range(N):
        a, b = P[max(0, i - 1)], P[min(N - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / d, dx / d
        u = i / float(N - 1)
        ww = w * (0.78 if taut else 1.0) * (1.0 + (0.0 if taut else 0.16) * math.sin(u * 9.0 + seed) + 0.06 * rnd.uniform(-1, 1))
        L_.append((P[i][0] + nx * ww / 2, P[i][1] + ny * ww / 2)); R_.append((P[i][0] - nx * ww / 2, P[i][1] - ny * ww / 2)); NR.append((nx, ny, ww))
    if shadow:
        c.save(); c.translate(*shadow); c.new_path(); c.move_to(*L_[0])
        for q in L_[1:] + R_[::-1]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgba(0, 0, 0, 0.22); c.fill(); c.restore()
    c.new_path(); c.move_to(*L_[0])
    for q in L_[1:] + R_[::-1]:
        c.line_to(*q)
    c.close_path(); c.set_source_rgb(*m5_.RED); c.fill_preserve()
    c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.set_line_join(1); c.stroke()
    step = 7 if taut else 5                                      # the ribs: stretched apart when taut
    c.set_source_rgba(*m5_.RED_DARK, RIB_A[0]); c.set_line_width(1.3 if RIB_A[0] >= 1 else 1.0)
    for i in range(2, N - 2, step):
        nx, ny, ww = NR[i]
        c.new_path(); c.move_to(P[i][0] + nx * ww * 0.36, P[i][1] + ny * ww * 0.36); c.line_to(P[i][0] - nx * ww * 0.36, P[i][1] - ny * ww * 0.36); c.stroke()
    for i in range(3, N - 3):                                    # a fold where it bends hard
        a, b, q = P[i - 3], P[i], P[i + 3]
        a1 = math.atan2(b[1] - a[1], b[0] - a[0]); a2 = math.atan2(q[1] - b[1], q[0] - b[0])
        if abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi) > 0.55 and i % 4 == 0:
            nx, ny, ww = NR[i]
            c.set_source_rgba(0.30, 0.02, 0.05, 0.8); c.set_line_width(1.6)
            c.new_path(); c.move_to(P[i][0] + nx * ww * 0.5, P[i][1] + ny * ww * 0.5)
            c.curve_to(P[i][0] + nx * ww * 0.1 + 2, P[i][1] + ny * ww * 0.1, P[i][0] - nx * ww * 0.1 + 2, P[i][1] - ny * ww * 0.1, P[i][0] - nx * ww * 0.5, P[i][1] - ny * ww * 0.5); c.stroke()
    c.set_line_join(0)
    return P


def _office7(k, beat):
    """The office around 6.7's frame: the wall, the floor, the window (a recess: jambs, a deep sill) with Mom on her
    chair behind the glass, knitting, eyes down; the door, open, at the frame's right. Returns Mom's hands."""
    import da_set as ds_
    import mom_on5 as m5_
    from kit import rect
    c = k.c
    c.set_source_rgb(*ds_.IN_WALL); c.rectangle(-400, -400, 1400, FLOOR7[0] + 400); c.fill()
    c.set_source_rgb(*ds_.IN_FLOOR); c.rectangle(-400, FLOOR7[0], 1400, 1000); c.fill()
    c.set_source_rgb(0.62, 0.55, 0.44); c.rectangle(-400, FLOOR7[0] - 12, 1400, 12); c.fill()                # the skirting
    c.set_source_rgb(*cb.INK); c.set_line_width(1.6)
    for yy in (FLOOR7[0] - 12, FLOOR7[0]):
        c.new_path(); c.move_to(-400, yy); c.line_to(1000, yy); c.stroke()
    x0, y0, x1, y1 = WIN7[0]
    g = cairo.RadialGradient((x0 + x1) / 2, y1, 10, (x0 + x1) / 2, y1, 260)                               # the window's light
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, 0.30); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0.0)
    c.set_source(g); c.rectangle(-400, -400, 1400, 1600); c.fill()
    J = 12                                                                                               # the recess's depth
    c.save(); c.rectangle(x0 + J, y0 + J, x1 - x0 - 2 * J, y1 - y0 - J); c.clip()                      # outside the glass
    c.set_source_rgb(0.86, 0.83, 0.76); c.paint()
    c.set_source_rgb(0.74, 0.68, 0.56); c.rectangle(x0, y1 - 30, x1 - x0, 40); c.fill()                # the far floor
    mx, mf, ms = MOMW7[0]
    c.set_source_rgb(0.40, 0.28, 0.18)                                                                  # her chair's back
    c.new_path(); c.rectangle(mx - 48, mf - 236 * ms - 70, 96, 150); c.fill_preserve()
    c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    if beat == "3":                                                                                      # the tug: mom_on5's g_tug
        import mom_fs as mfs_                                                                            # angles, the knitting in her
        o = mfs_.mom(k, mx, mf, ms, m5_.POSES["g_tug"], "neutral", (0.0, 1.0), bag=False)               # left hand, eyes still down
        (lx_, ly_), (rx_, ry_) = o["hands"]
        m5_.knitting(k, lx_ + 8 * ms, ly_ + 4 * ms, ms * 1.05, 77, 4)
        import hands_ps as hq_
        hq_.redraw_at(k, lx_, ly_)
        o["tug"] = (rx_, ry_)
    else:
        o = _mom_knit7(k, mx, mf, ms, (0.0, 1.0))
    c.set_source_rgba(0.74, 0.80, 0.86, 0.16); c.paint()                                                # the glass
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(5)
    for dx in (24, 40):
        c.new_path(); c.move_to(x0 + J + dx, y0 + J); c.line_to(x0 + J + dx - 30, y1); c.stroke()
    c.restore()
    for pts, col in (([(x0, y0), (x0 + J, y0 + J), (x0 + J, y1), (x0, y1 + 4)], (0.66, 0.62, 0.55)),       # the jambs
                     ([(x1, y0), (x1 - J, y0 + J), (x1 - J, y1), (x1, y1 + 4)], (0.58, 0.54, 0.47)),
                     ([(x0, y0), (x1, y0), (x1 - J, y0 + J), (x0 + J, y0 + J)], (0.52, 0.48, 0.42))):
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
    rect(k, x0 - 10, y1, x1 - x0 + 20, 8, (0.92, 0.88, 0.80), 7701, shadow=False, lw=1.6)              # the sill's top
    rect(k, x0 - 10, y1 + 8, x1 - x0 + 20, 7, (0.70, 0.64, 0.54), 7702, shadow=False, lw=1.4)          # its front
    c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(x0 - 6, y1 + 15, x1 - x0 + 12, 8); c.fill()          # its shadow
    dx0, dy0, dx1, dy1 = DOOR7[0]                                                                        # the door, open
    c.set_source_rgb(0.80, 0.76, 0.66); c.rectangle(dx0, dy0, dx1 - dx0, dy1 - dy0); c.fill()          # the corridor beyond
    c.set_source_rgb(0.70, 0.64, 0.52); c.rectangle(dx0, dy1 - 40, dx1 - dx0, 40); c.fill()
    for xx in (dx0 - 8, dx0):
        c.set_source_rgb(0.42, 0.30, 0.20); c.rectangle(xx, dy0 - 8, 8, dy1 - dy0 + 8); c.fill()       # the frame
    c.rectangle(dx0 - 8, dy0 - 10, dx1 - dx0 + 16, 10); c.fill()
    c.set_source_rgb(0.48, 0.34, 0.22)                                                                   # the leaf, swung in
    c.new_path(); c.move_to(dx0 + 6, dy0); c.line_to(dx0 + 40, dy0 + 24); c.line_to(dx0 + 40, dy1 + 18); c.line_to(dx0 + 6, dy1); c.close_path()
    c.fill_preserve(); c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.stroke()
    c.new_path(); c.arc(dx0 + 32, (dy0 + dy1) / 2 + 20, 3, 0, 2 * math.pi); c.set_source_rgb(0.82, 0.68, 0.32); c.fill()
    return o


def _desk_band7(k):
    from kit import rect
    c = k.c
    y = DESK7Y[0]
    c.set_source_rgb(0.76, 0.58, 0.40); c.rectangle(-400, y, 1400, 60); c.fill()
    c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.new_path(); c.move_to(-400, y); c.line_to(1000, y); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.10); c.rectangle(-400, y, 1400, 6); c.fill()


def shot7(beat, out, scale=2):
    """Scene 7 v4. "1": 6.7's frame, awake, in colour: Sofia asleep on the chair where she sat, her arm out as it pointed,
    her head dropped; Don where he stood, now facing us, his mug held out at her finger. She jerks awake: the finger
    knocks the mug, it turns over, the coffee lands on his vest; he rears back. The window with Mom where the lamp hung.
    "2": over Sofia's shoulder, big, Mom in the window off-centre, knitting, eyes down. "3": the scarf from Mom's
    needles leaves the window sideways and comes in at the open door, round Don's neck, the keys on its end; Mom tugs
    once (eyes still down): the scarf taut, Don's head and shoulder pulled to the door, the keys jump."""
    import kit
    import don_on5 as dn
    import don_ps
    import mom_on5 as m5_
    import props_on5 as po
    import hands_ps as hp_
    cam = CAM7D[beat]
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    c.save(); view(c, *cam)
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    try:
        mo = _office7(k, beat)
        (lx, ly), (rx, ry) = mo["hands"]
        kx, ky = (lx + rx) / 2, (ly + ry) / 2 + 8
        x0, y0, x1, y1 = WIN7[0]; dx0, dy0, dx1, dy1 = DOOR7[0]
        c.save(); c.rectangle(x0 + 12, y0 + 12, x1 - x0 - 24, y1 - y0 - 12); c.clip()                  # from her needles, away right
        if beat == "3":
            tx_, ty_ = mo["tug"]
            _scarf_fabric(k, [(kx - 6, ky), (tx_, ty_ + 4), (x1 + 20, ty_ - 6)], 8.0, taut=True, seed=5)
            hp_.redraw_at(k, tx_, ty_)
            c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.set_line_cap(1)                      # the tug's ticks
            for dd in (0, 8):
                c.new_path(); c.move_to(tx_ - 14 - dd, ty_ - 12 - dd); c.line_to(tx_ - 6 - dd, ty_ - 20 - dd); c.stroke()
            c.set_line_cap(0)
        else:
            _scarf_fabric(k, [(kx, ky), (kx + 24, ky + 12), (kx + 64, ky + 14), (x1 + 20, ky + 2)], 9.0, seed=5)
        c.restore()
        chx, chy = CHAIR64[0]; ss = SOF64[0]
        dx, dfeet, ds = DON64["7"] if beat != "3" else DON73[0]
        S_ = ds / 0.36 * 0.62
        c.set_source_rgba(0, 0, 0, 0.20)                                                                  # contact shadows
        c.save(); c.translate(chx, chy + 4); c.scale(70, 10); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        c.save(); c.translate(dx, dfeet + 4); c.scale(50, 8); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        if beat in ("1", "3"):
            hp_.reset("quiet", "point" if beat == "1" else "quiet")
            if beat == "1":
                so = _seated64(k, chx, chy, ss, _sofia_pose("_67", (-30, 74), (112, -8)), "closed", (0.4, 0.8), lean=-0.08, gown=False)
            else:
                so = _seated64(k, chx, chy, ss, "low", "knowing", (1.0, -0.1), gown=False)
            lean = 0.10 if beat == "1" else 0.12
            if beat == "1":                                       # the mug held out where her finger is; he rears back
                pose = dn.ik(-1, -128, -262) + dn.ik(1, 24, -120)
                hands = ("grab", "palm")
                face = "shock"
            else:                                                 # both hands at the scarf on his neck, uneven
                pose = dn.ik(-1, -10, -238) + dn.ik(1, 26, -226)
                hands = ("grab", "grab")
                face = "panic"
            od = don_ps.don(k, dx, dfeet, S_, pose, face, (-0.8, 0.2) if beat == "1" else (0.9, -0.2), lean=lean, hands=hands)
            hx_, hy_ = od["head"]
            Sp = (dfeet - hy_) / 302.0
            nk = (hx_ + 0 * Sp, hy_ + 66 * Sp)
            DBG7[:] = [so['hands'][1], od['hands'][0]]
            dfx, dfy = od["hands"][0]
            if beat == "1":                                       # the mug turning over in his fingers, mouth to his chest
                fx, fy = so["hands"][1]
                mgx, mgy = dfx + 4, dfy + 2
                c.save(); c.translate(mgx, mgy); c.rotate(1.95); c.scale(1.3, 1.3)
                c.new_path(); c.rectangle(-11, -26, 22, 26); c.set_source_rgb(0.97, 0.97, 0.95); c.fill_preserve()
                c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.stroke()
                c.new_path(); c.arc(13, -13, 7, -1.4, 1.4); c.stroke(); c.restore()
                hp_.redraw_at(k, dfx, dfy)
                mox, moy = mgx + math.sin(1.95) * 34, mgy - math.cos(1.95) * 34      # the mug's mouth
                vx, vy = hx_ - 4 * Sp, hy_ + 136 * Sp
                c.set_source_rgb(*COFFEE)
                c.new_path(); c.move_to(mox - 4, moy - 6); c.curve_to(mox + 10, moy - 4, vx - 10, vy - 26, vx + 2, vy - 4)
                c.curve_to(vx - 12, vy + 2, mox + 2, moy + 6, mox - 4, moy + 6); c.close_path(); c.fill()
                import random
                rr = random.Random(9)
                for i_ in range(10):                               # irregular drops, splashing off his vest
                    a_ = rr.uniform(-2.6, -0.4); d_ = rr.uniform(10, 30); r_ = rr.uniform(1.2, 3.4)
                    c.save(); c.translate(vx + math.cos(a_) * d_, vy + math.sin(a_) * d_ * 0.8); c.rotate(a_); c.scale(1.4, 0.8)
                    c.new_path(); c.arc(0, 0, r_, 0, 2 * math.pi); c.restore(); c.fill()
                _stain7(k, vx + 4, vy + 16, Sp * 1.25)
                c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.set_line_cap(1)        # the knock at her fingertip
                for a_ in (-0.7, 0.0, 0.7):
                    c.new_path(); c.move_to(fx + 9 * math.cos(a_ - 1.57), fy + 9 * math.sin(a_ - 1.57)); c.line_to(fx + 17 * math.cos(a_ - 1.57), fy + 17 * math.sin(a_ - 1.57)); c.stroke()
                c.set_line_cap(0)
            else:
                _stain7(k, hx_ - 6 * Sp, hy_ + 154 * Sp, Sp * 1.2)
            # the scarf round his neck; its run goes off to the door (7.1: off the frame's right, slack; 7.3: in at the door, taut)
            door_in = (dx0 + 4, (dy0 + dy1) / 2 - 30)
            if beat == "3":
                _scarf_fabric(k, [door_in, (nk[0] + 30 * Sp, nk[1] - 2)], 10.0, taut=True, seed=7)
            else:
                _scarf_fabric(k, [(nk[0] + 30 * Sp, nk[1] + 2), (nk[0] + 52 * Sp, nk[1] + 70 * Sp), (nk[0] + 80 * Sp, nk[1] + 96 * Sp), (nk[0] + 140 * Sp, nk[1] + 60 * Sp)], 10.0, seed=7)
            _scarf_fabric(k, [(nk[0] - 32 * Sp, nk[1] - 4), (nk[0] - 10 * Sp, nk[1] + 14 * Sp), (nk[0] + 18 * Sp, nk[1] + 12 * Sp), (nk[0] + 32 * Sp, nk[1])], 12.0, seed=8)
            if beat == "3":
                tail_end = (nk[0] + 40 * Sp, nk[1] + 44 * Sp)
                tail = [(nk[0] - 18 * Sp, nk[1] + 8 * Sp), (nk[0] + 4 * Sp, nk[1] + 34 * Sp), tail_end]
                _scarf_fabric(k, tail, 11.0, seed=9)
                po.keys(k, tail_end[0], tail_end[1] + 2, 1.15, -0.8, 0.20, v4=True)          # Father's keys, swung out
                c.set_source_rgb(*cb.INK); c.set_line_width(2.0); c.set_line_cap(1)
                for i_ in range(3):
                    a_ = -0.3 + i_ * 0.5
                    c.new_path(); c.arc(tail_end[0] + 8, tail_end[1] + 20, 26 + i_ * 7, a_, a_ + 0.35); c.stroke()
                c.set_line_cap(0)
            else:
                _scarf_fabric(k, [(nk[0] - 18 * Sp, nk[1] + 8 * Sp), (nk[0] - 24 * Sp, nk[1] + 40 * Sp), (nk[0] - 20 * Sp, nk[1] + 66 * Sp)], 11.0, seed=9)
        else:
            hp_.reset("quiet", "quiet")
        _desk_band7(k)
    finally:
        hands_v4.disable()
    c.restore()
    if beat == "2":                                                # over her shoulder: her head and shoulder, big, left
        c.identity_matrix(); c.scale(scale, scale)
        back_sofia(Ctx(c, 0), 104, 720, 2.2, body=False)
    surf.write_to_png(out)


# ---- scene 7 v5 (Tomas 1 Dec: "we already had the whole scene in The Double Agent"): da_s8's S8 frame as it is ----------
# the glass shows S8r's floor with Mom ON the throne, knitting, eyes down (Tomas: on the throne); at the desk Don in his
# chair (Father's place), Sofia on the right (her S8 place), Pam on the left; the scarf leaves the glass at its side and
# comes in at the frame's side to Don's neck (Tomas: by the frame's side); the dream joins by her finger.
MOMT7 = [1.10]                            # Mom on the throne (S8r units)
DON7S = [(246, 734, 0.80)]                # Don in his chair, at Father's place in S8
SOF7S = [(404, 748, 0.62)]
V7FIX = [False]                           # 7.1 v7 (the fourth review, Tomas 1 Dec "tvarkom, o ne griaunam"): Sofia's chair
                                          # and her elbow on the desk, the needles crossed, the canon mug (da_cups v3), the
                                          # scarf's heap by the throne, a smooth scarf, the ketchup off in scene 7
SOF7L = [-0.20]                           # v7: her lean (v6 -0.34: "she falls")
PILE7 = [-4]
V7KEYS = [False]                          # 7.1-7.3 (Tomas 1 Dec grill): Father's keys on the scarf's end from 7.1 on, and
                                          # Mom's umbrella, shut, hung on the throne's arm, dripping (the script's 7.2)
BROLLY7 = [(-76, -120, 0.66)]
MOMHEAD7 = [None]                         # where _s8r_mom last drew Mom's head (S8r units): the loop's match
BROLLY0 = [False]                         # the loop (Tomas 1 Dec): the umbrella on the throne's right, as on the bench in 0.0a
VEST7 = [(-30, 75, 30, -75)]                         # 7.3b: his arms; a tuple = don_ps angles (the hem tug, polish 7 Dec)
PAM74 = [(84, 736, 0.70)]                 # 7.4: Pam at the frame's left edge (frame units, S8's seated clip)
PUSH75 = [(1.9, 300)]                     # 7.5a: the push's zoom and Mom's head's screen y
AVOID7 = [False]                          # 7.3b v3: no vest; Sofia looks at him, he looks up and away (concept v3's ending)
ZOOMX7 = [None]                           # a beat's own framing (z, zx, gy) for shot7 (F1, 7 Dec: 7.3b as a medium of Don)
LEASH7 = [False]
LEASHD7 = [(-20, -28, -0.20)]              # Don in 7.3a v2: dx, his feet up (off the seat), lean                          # 7.3a v2 (Tomas 1 Dec grill): the scarf as a leash: her hands stay on the
                                          # needles, one flick of the wrist, eyes down; one straight taut line from the
                                          # knitting out of the glass and to his neck; Don half up off his chair, leaning to it               # the umbrella's crook on the throne's arm: dx, dy from (throne x, seat), scale
SOFRT7 = [(-20, 70)]                      # v7: her right hand as in v6 (at her jaw: hidden by her hair, and a hand
                                          # at the cheek reads as a phone call, rules line 83)
SOFEL7 = [None]                           # v7: an elbow's contact shadow, if she ever leans on one                             # v7: the heap's x from the throne (S8r units; v6 -130, under Don's hair)
PAM7S = [(200, 736, 0.70)]
SCARF_IN = [(548, 372)]
WALL7 = [True]
PORT7 = [(84, 236, 1.0)]
LOGO7 = [(396, 170, 92)]
GLASS7 = [(200, 112, 298 * 9 / 16.0 * 1.5, 298 * 1.5)]   # S8r in the glass, 1.5x (Mom ~ a third of the frame)
ZOOM7 = [(1.30, 270, 18)]
GSOFT7 = [0.85]                          # the glass a little cooler again: Mom further, not only smaller                # the camera nearer the glass: scale, centre x, where the glass's top lands                   # where the scarf comes in at the frame's right edge (frame units)


def _s8r_mom(beat):
    """S8r's floor (da_s8r.room: the far wall, the skirting, the floor, the tape) and its throne with the $49,999 tag, and
    Mom seated on it, knitting (mom_fs in her office look, mom_on5's g_knit / g_tug angles), eyes down. 2x, as S8r's
    frame 0 is. Returns (surface, needles point, tug hand or None) in S8r units."""
    import da_s8r as r8
    import dh_props as dhp
    import fs_set4 as s4_
    import mom_fs as mfs_
    import mom_on5 as m5_
    import on4_street as st
    import hands_ps as hp_
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2); c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    r8.room(k)
    tx, tf, ts = r8.THRONE
    if WALL7[0]:                                                     # v6 (Tomas: the canon's decor beside Mom): OUR FIRST
        import fs_set as fs_                                         # CLIENT, cracked and plastered, on her left; the
        import brand                                                 # UptimeZ mark on her right
        fs_.PSTATE[0] = None
        fs_.portrait(k, *PORT7[0])
        brand.mark(c, *LOGO7[0], zzz=False)
    s4_.shadow(k, tx, tf + 2, 120)
    old = dhp.TAG[0], dhp.TAG_FONT[0]; dhp.TAG[0] = True; dhp.TAG_FONT[0] = r8.TAG_FONT
    try:
        dhp.ceo_chair(k, tx, tf, ts, lean=0.0)
    finally:
        dhp.TAG[0], dhp.TAG_FONT[0] = old
    if V7KEYS[0]:                                                    # her umbrella, shut, by its crook on the throne's arm
        import umbrella_on5 as U_
        bdx, bdy, bs = BROLLY7[0]
        if BROLLY0[0]:
            bdx = -bdx + 22                                        # the throne is wider on its right
        ux, uy = tx + bdx * ts, tf - 110 * ts + bdy
        U_.hooked(k, ux, uy, bs, 0.0)
        c.set_source_rgba(0.62, 0.70, 0.86, 0.9)                     # dripping: drops under its tip and a small puddle
        tipx, tipy = ux - 16 * bs, uy + (36 + U_.CONSTR["L"]) * bs
        for j, dy in enumerate((10, 26, 44)):
            c.new_path(); c.save(); c.translate(tipx + (j - 1) * 1.5, tipy + dy); c.scale(2.4, 3.8); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgba(0.62, 0.70, 0.86, 0.45); c.new_path(); c.save(); c.translate(tipx, tf - 2); c.scale(18, 3.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    ms = MOMT7[0]
    seat = tf - 110 * ts
    mf = seat + 110 * ms
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    try:
        for sx in (-1, 1):                                           # her shins and shoes, down from the seat's front
            st.poly(k, [(tx + sx * 10 * ms, seat + 14), (tx + sx * 36 * ms, seat + 14), (tx + sx * 34 * ms, tf - 14), (tx + sx * 14 * ms, tf - 14)], mfs_.LEGS, 1.8)
            st.poly(k, [(tx + sx * 8 * ms, tf - 16), (tx + sx * 42 * ms, tf - 16), (tx + sx * 44 * ms, tf - 2), (tx + sx * 6 * ms, tf - 2)], (0.30, 0.20, 0.30), 1.6)
        st.poly(k, [(tx - 56 * ms, seat - 8), (tx + 56 * ms, seat - 8), (tx + 62 * ms, seat + 22), (tx - 62 * ms, seat + 22)], mfs_.SKIRT, 2.0)   # her lap
        c.save(); c.rectangle(-1000, -1000, 3000, 1000 + seat - 6); c.clip()
        if beat == "3" or (beat == "3a" and not LEASH7[0]):
            o = mfs_.mom(k, tx, mf, ms, m5_.POSES["g_tug"], "unimpressed", (0.0, 1.0), bag=False)
            (lx, ly), (rx, ry) = o["hands"]
            m5_.knitting(k, lx + 8 * ms, ly + 4 * ms, ms * 1.05, 77, 4)
            hp_.redraw_at(k, lx, ly)
            needles, tug = (lx + 8 * ms, ly + 10 * ms), (rx, ry)
        else:
            o = _mom_knit7(k, tx, mf, ms, (0.0, 1.0), face="unimpressed")
            (lx, ly), (rx, ry) = o["hands"]
            MOMHEAD7[0] = o.get("head")
            needles, tug = (o["piece"] if V7FIX[0] else ((lx + rx) / 2, (ly + ry) / 2 + 10 * ms)), None
        c.restore()
    finally:
        hands_v4.disable()
    return surf, needles, tug


def shot7_v5(beat, out, scale=2):
    """Scene 7 v5 on The Double Agent's S8 frame (da_s8, the v14 settings). "1": Sofia asleep at the desk's right, her
    arm out on the desk as it pointed in the dream; she jerks and her finger knocks the mug Don holds out, the coffee
    onto his vest. "2"/"3": see the plan (7.1 first, for Tomas)."""
    import kit
    import da_s8 as d8
    import da_set as ds_
    import don_on5 as dn
    import don_ps
    import pm_ps as pm
    import hands_ps as hp_
    keep = (d8.V5[0], d8.V9[0], d8.GLASS_SOFT[0], d8.CHAIR_VARIANT[0], d8._S8R_IMG[0], ds_.NAME_BADGES[0])
    d8.V9[0] = True; d8.GLASS_SOFT[0] = 0.62; d8.CHAIR_VARIANT[0] = "L"; ds_.NAME_BADGES[0] = False
    img, needles, tug = _s8r_mom(beat)
    d8._S8R_IMG[0] = img
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    try:
        d8.office_wall(k)
        x, y, w, h = d8.G
        c.save(); c.rectangle(x, y, w, h); c.clip()
        d8.far_room(k)
        V = d8.S8R_IN_GLASS; sg = V[2] / float(W)
        nx_, ny_ = V[0] + needles[0] * sg, V[1] + needles[1] * sg                    # the scarf, from her needles away right
        if tug:
            tx_, ty_ = V[0] + tug[0] * sg, V[1] + tug[1] * sg
            _scarf_fabric(k, [(nx_, ny_), (tx_, ty_), (x + w + 20, ty_ + 10)], 5.0, taut=True, seed=5)
        else:
            _scarf_fabric(k, [(nx_, ny_), (nx_ + 14, ny_ + 10), (nx_ + 60, ny_ + 20), (x + w + 20, ny_ + 6)], 5.0, seed=5)
        c.restore()
        d8.glass(k, "tidy8")
        d8.chair(k, 336, 378, 1.0)
        dx, df, ds = DON7S[0]
        sx, sf_, ss = SOF7S[0]
        if beat == "1":
            od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand", "shock", (0.8, 0.6), lean=-0.06))   # rears back
        else:
            od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand", "neutral", (0.7, 0.5)))
        d8.seated(k, lambda: pm.pam(k, PAM7S[0][0], PAM7S[0][1], PAM7S[0][2], "stand", "neutral", (0.8, -0.2), mug=False))
        hp_.reset("point" if beat == "1" else "quiet", "quiet")

        def _sof():
            hip_ = sf_ - 0.5 * 306 * ss
            c.save(); c.translate(sx, hip_); c.rotate(-0.34); c.translate(-sx, -hip_)
            o_ = sf.sofia(k, sx, sf_, ss, _sofia_pose("_71s", (-128, 40), (-20, 70)), "closed", (-0.6, 0.8), coat=False, gown=False)
            c.restore()
            m = cairo.Matrix(); m.translate(sx, hip_); m.rotate(-0.34); m.translate(-sx, -hip_)
            o_["hands"] = [m.transform_point(*p_) for p_ in o_["hands"]]
            return o_
        so = d8.seated(k, _sof)
        hx_, hy_ = od["head"]; Sp = (df - hy_) / 302.0
        nk = (hx_, hy_ + 64 * Sp)
        sx_in, sy_in = SCARF_IN[0]                                            # in at the frame's side, round his neck
        _scarf_fabric(k, _bez((sx_in, sy_in), (sx_in - 30, nk[1] + 70 * Sp), (nk[0] + 30 * Sp, nk[1])), 11.0, seed=7, shadow=(3, 4))
        _scarf_fabric(k, [(nk[0] - 32 * Sp, nk[1] - 4), (nk[0] - 10 * Sp, nk[1] + 14 * Sp), (nk[0] + 18 * Sp, nk[1] + 12 * Sp), (nk[0] + 32 * Sp, nk[1])], 12.0, seed=8)
        _scarf_fabric(k, [(nk[0] - 18 * Sp, nk[1] + 8 * Sp), (nk[0] - 24 * Sp, nk[1] + 40 * Sp), (nk[0] - 20 * Sp, nk[1] + 70 * Sp)], 11.0, seed=9)
        d8.desk(k)
        if beat == "1":                                                       # his mug on the desk, knocked over toward him
            fx, fy = so["hands"][0]
            mgx, mgy = fx - 18, d8.DESK_TOP_Y + 22
            hx_, hy_ = od["head"]; Sp = (df - hy_) / 302.0
            vx, vy = hx_ + 14 * Sp, hy_ + 128 * Sp
            c.set_source_rgb(*COFFEE)
            c.save(); c.translate(mgx - 30, mgy + 4); c.scale(34, 6); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()   # the puddle
            c.new_path(); c.move_to(mgx - 26, mgy - 4); c.curve_to(mgx - 40, mgy - 40, vx + 16, vy + 10, vx, vy)         # the splash up onto him
            c.curve_to(vx + 8, vy + 20, mgx - 30, mgy - 18, mgx - 14, mgy - 2); c.close_path(); c.fill()
            import random
            rr = random.Random(9)
            for i_ in range(11):
                a_ = rr.uniform(-2.9, -0.3); d_ = rr.uniform(8, 30); r_ = rr.uniform(1.2, 3.2)
                c.save(); c.translate(vx + math.cos(a_) * d_, vy + math.sin(a_) * d_ * 0.8); c.rotate(a_); c.scale(1.4, 0.8)
                c.new_path(); c.arc(0, 0, r_, 0, 2 * math.pi); c.restore(); c.fill()
            _cup7(k, mgx, mgy, 1.3, -1.5, spill=False)                                                # on its side, mouth to him
            fx, fy = so["hands"][0]
            c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.set_line_cap(1)
            for a_ in (-0.7, 0.0, 0.7):
                c.new_path(); c.move_to(fx + 9 * math.cos(a_ - 1.57), fy + 9 * math.sin(a_ - 1.57)); c.line_to(fx + 17 * math.cos(a_ - 1.57), fy + 17 * math.sin(a_ - 1.57)); c.stroke()
            c.set_line_cap(0)
            DBG7[:] = [so["hands"][0], od["hands"][1]]
        d8.light(k)
    finally:
        hands_v4.disable()
        d8.V5[0], d8.V9[0], d8.GLASS_SOFT[0], d8.CHAIR_VARIANT[0], d8._S8R_IMG[0], ds_.NAME_BADGES[0] = keep
    surf.write_to_png(out)


def _sag(p0, p1, sag, n=16):
    """A hanging span from p0 to p1 that drops `sag` units below the straight line at its middle (gravity)."""
    return [(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + sag * 4 * t * (1 - t)) for t in [i / float(n) for i in range(n + 1)]]


def _pile7(k, x, y, w, seed=4):
    """The scarf heaped on the floor: overlapping red loops, each its own fold, a shadow under them."""
    import random
    rr = random.Random(seed)
    c = k.c
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(x, y + 3); c.scale(w * 0.62, w * 0.16); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    for i in range(6):
        cx_ = x + rr.uniform(-0.38, 0.38) * w; cy_ = y - rr.uniform(0.0, 0.16) * w
        a0 = rr.uniform(0, 3.0)
        pts = [(cx_ + math.cos(a0 + t) * w * 0.26, cy_ + math.sin(a0 + t) * w * 0.08) for t in [j * 0.5 for j in range(8)]]
        _scarf_fabric(k, pts, w * 0.11, seed=seed + i)


def shot7(beat, out, scale=2):
    """Scene 7 v6 (Tomas 1 Dec /grill-me after the v5 sketch): The Double Agent's S8 frame, the camera nearer the glass
    (ZOOM7) and S8r in it larger (GLASS7), so Mom on the throne is about a third of the frame; on the far wall OUR FIRST
    CLIENT (cracked, plastered) on her left and the UptimeZ mark on her right. The scarf has weight: from her needles into
    her lap, over the seat's edge, down to a heap on the floor, then one length along the floor out of the glass on the
    left; in the office it comes in at the left, lies along the desk (folds, a shadow) and hangs up to Don's neck. No
    Pam in 7.1 (she comes in at 7.4, from the left). "1": Sofia's finger knocks Don's mug over on the desk, the coffee
    onto his vest."""
    import kit
    import da_s8 as d8
    import da_set as ds_
    import don_ps
    import hands_ps as hp_
    import don_v4 as dv_
    if V7FIX[0]:
        import da_cups                                                 # noqa: F401 (imported before any hands_v4.enable)
    keep = (d8.V5[0], d8.V9[0], d8.GLASS_SOFT[0], d8.CHAIR_VARIANT[0], d8._S8R_IMG[0], ds_.NAME_BADGES[0], d8.S8R_IN_GLASS)
    keep_k = (dv_.KETCHUP, dv_.KETCHUP_DARK)
    if V7FIX[0]:                                                       # the one red is Mom's yarn: in scene 7 his stain
        dv_.KETCHUP, dv_.KETCHUP_DARK = (0.52, 0.34, 0.20), COFFEE    # is an old coffee mark
    d8.V9[0] = True; d8.GLASS_SOFT[0] = GSOFT7[0]; d8.CHAIR_VARIANT[0] = "L"; ds_.NAME_BADGES[0] = False
    d8.S8R_IN_GLASS = GLASS7[0]
    img, needles, tug = _s8r_mom(beat)
    RIB_A[0] = 0.40
    d8._S8R_IMG[0] = img
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    c.set_source_rgb(*ds_.IN_WALL); c.paint()
    z, zx, gy = ZOOM7[0]
    x, y, w, h = d8.G
    if ZOOMX7[0]:
        z, zx, gy = ZOOMX7[0]
    if beat == "5" and MOMHEAD7[0]:                                    # 7.5a: the push begins, toward Mom's head
        V_ = d8.S8R_IN_GLASS; sg_ = V_[2] / float(W)
        hfx, hfy = V_[0] + MOMHEAD7[0][0] * sg_, V_[1] + MOMHEAD7[0][1] * sg_
        z, (zx, sy_) = PUSH75[0][0], (hfx, PUSH75[0][1])
        gy = sy_ - z * (hfy - y)
    c.save(); c.translate(W / 2, gy); c.scale(z, z); c.translate(-zx, -y)
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b")
    try:
        d8.office_wall(k)
        V = d8.S8R_IN_GLASS; sg = V[2] / float(W)
        M = lambda p: (V[0] + p[0] * sg, V[1] + p[1] * sg)               # S8r units -> frame units
        import da_s8r as r8
        tx, tf, ts = r8.THRONE
        seat = tf - 110 * ts
        c.save(); c.rectangle(x, y, w, h); c.clip()
        d8.far_room(k)
        sw = 17 * sg                                                       # the scarf's width in the glass
        lap = (tx - 20, seat - 10); edge = (tx - 50, seat + 12); pile = (tx + (PILE7[0] if V7FIX[0] else -130), tf - 4)
        leash = LEASH7[0] and beat == "3a"
        if leash:                                                      # 7.3a v2: from the knitting, one taut line out of the
            ex_y = M((0, pile[1] - 150))[1]                             # glass at the left, off the floor (the heap pulled up)
            _scarf_fabric(k, [M(needles), M(edge), (x - 10, ex_y)], sw, taut=True, seed=2)
            c.set_source_rgb(*cb.INK); c.set_line_width(1.6); c.set_line_cap(1)        # the flick: ticks by her hands
            hx7, hy7 = M((needles[0] + 34, needles[1] - 40))
            for a_ in (-0.6, 0.0, 0.6):
                c.new_path(); c.move_to(hx7 + 5 * math.cos(a_), hy7 + 5 * math.sin(a_)); c.line_to(hx7 + 11 * math.cos(a_), hy7 + 11 * math.sin(a_)); c.stroke()
            c.set_line_cap(0)
        elif tug:                                                      # 7.3a: her one tug; the scarf taut, no sag
            _scarf_fabric(k, [M(needles), M(tug), M(lap)], sw, taut=True, seed=2)
        else:
            _scarf_fabric(k, [M(needles), M((needles[0] - 6, needles[1] + 20)), M(lap)], sw, seed=2)
        if leash:
            pass
        elif tug:
            _scarf_fabric(k, [M(lap), M(edge), M((pile[0] + 6, pile[1] - 26))], sw, taut=True, seed=3)
        elif V7FIX[0]:                                                   # over the seat's edge, straight down into the heap
            _scarf_fabric(k, [M(lap), M(edge)] + [M(q) for q in _sag(edge, (pile[0] + 6, pile[1] - 26), 10, 8)][1:], sw, seed=3)
        else:
            _scarf_fabric(k, [M(lap), M(edge)] + [M(q) for q in _sag(edge, (pile[0] + 20, pile[1] - 30), 22, 8)][1:], sw, seed=3)
        if V7FIX[0]:                                                   # back from the heap toward the wall, then along the
            run = _bez(pile, (pile[0] - 70, pile[1] - 4), (pile[0] - 130, pile[1] - 46), 10)   # skirting: clear of Don's hair
            if tug:
                run = [pile, (pile[0] - 130, pile[1] - 46)]
            if not leash:
                _scarf_fabric(k, [M(q) for q in run] + [(x - 10, M((0, pile[1] - 52))[1])], sw, taut=bool(tug), seed=5, shadow=(1.5, 2))
        else:
            _scarf_fabric(k, [M(pile), M((pile[0] - 120, pile[1] + 8)), (x - 10, M((0, pile[1] + 14))[1])], sw, seed=5, shadow=(1.5, 2))
        if not leash:
            c.save(); c.translate(*M(pile)); c.scale(sg, sg); _pile7(k, 0, 0, 170); c.restore()
        c.restore()
        d8.glass(k, "tidy8")
        c.set_source_rgba(*ds_.IN_WALL, 0.38); c.rectangle(x - 20, y - 6, w + 40, 52); c.fill()          # the blinds 35 % quieter
        d8.chair(k, DON7S[0][0], 378, 1.0)
        dx, df, ds = DON7S[0]
        sx, sf_, ss = SOF7S[0]
        if V7FIX[0]:                                                   # her chair: S8's own, 15 % smaller, its top lower
            d8.chair(k, sx + 6, 378 + 52, 0.85)
        if beat == "3a" and LEASH7[0]:                                 # pulled half up off his chair, leaning to the leash
            od = d8.seated(k, lambda: don_ps.don(k, dx + LEASHD7[0][0], df + LEASHD7[0][1], ds, "stand", "shock", (-0.9, -0.2), lean=LEASHD7[0][2]))
        elif beat == "3a":                                             # the tug: his head jerked toward her, at the glass
            od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand", "shock", (-0.6, -0.4), lean=0.10))
        elif beat == "3b":                                             # he pulls his vest straight over the stain, eyes up
            if AVOID7[0]:                                              # 7 Dec (the vest missed twice): he avoids her eyes,
                od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand", "neutral", (-0.8, -1.0)))   # up and away
            else:
                od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, VEST7[0], "neutral", (0.2, -1.0), hands=("fist", "fist")))
        elif beat in ("4", "5"):                                       # 7.4: his eyes to Pam coming in
            od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand", "neutral", (-1.0, 0.1)))
        else:
            od = d8.seated(k, lambda: don_ps.don(k, dx, df, ds, "stand", "shock" if beat == "1" else "neutral", (0.8, 0.6), lean=-0.06))
        if beat in ("4", "5"):                                         # 7.4: Pam in from the left, her blue mug (ep 12),
            px_, pf_, ps_ = PAM74[0]                                    # cut by the frame's edge: she is coming in
            import pm_ps as pmp_
            d8.seated(k, lambda: pmp_.pam(k, px_, pf_, ps_, "cup_mid", "neutral", (1.0, -0.4), mug=True))
        hp_.reset("point" if beat == "1" else "quiet", "quiet")
        awake = beat in ("3a", "3b", "4", "5")                         # 7.3: she is awake, her eyes on him
        lean_ = SOF7L[0] if V7FIX[0] else -0.34
        pose_ = _sofia_pose("_71v7", (-128, 40), SOFRT7[0]) if V7FIX[0] else _sofia_pose("_71s", (-128, 40), (-20, 70))

        def _sof():
            hip_ = sf_ - 0.5 * 306 * ss
            c.save(); c.translate(sx, hip_); c.rotate(lean_); c.translate(-sx, -hip_)
            o_ = sf.sofia(k, sx, sf_, ss, pose_, "neutral" if awake else "closed", (-1.0, 0.0) if awake else (-0.6, 0.8), coat=False, gown=False)
            c.restore()
            m = cairo.Matrix(); m.translate(sx, hip_); m.rotate(lean_); m.translate(-sx, -hip_)
            o_["hands"] = [m.transform_point(*p_) for p_ in o_["hands"]]
            return o_
        so = d8.seated(k, _sof)
        d8.desk(k)
        c.set_source_rgb(*ds_.IN_FLOOR); c.rectangle(-60, d8.DESK_FRONT_Y + 128, 700, 400); c.fill()     # its front 15 % shorter
        c.set_source_rgba(0, 0, 0, 0.20); c.rectangle(-60, d8.DESK_FRONT_Y + 128, 700, 12); c.fill()
        c.set_source_rgb(*cb.INK); c.set_line_width(2.4); c.new_path(); c.move_to(-60, d8.DESK_FRONT_Y + 128); c.line_to(640, d8.DESK_FRONT_Y + 128); c.stroke()
        hx_, hy_ = od["head"]; Sp = (df - hy_) / 302.0
        nk = (hx_, hy_ + 64 * Sp)
        dy_top = d8.DESK_TOP_Y
        lie = [(-60, dy_top + 34), (20, dy_top + 26), (80, dy_top + 36), (128, dy_top + 28)]   # along the desk, in from the left
        if V7FIX[0]:                                                   # flatter, one smooth line (the review: less angular)
            lie = _bez((-60, dy_top + 33), (40, dy_top + 27), (118, dy_top + 31), 12)
        if beat == "3a":                                               # the tug lifts it off the desk: one taut line
            lie = _bez((-60, dy_top - 10), (40, dy_top - 12), (118, dy_top - 6), 12)
        if beat == "3a" and LEASH7[0]:                                 # the leash: straight from the frame's left to his neck
            lie = [(-60, nk[1] + 40), ((nk[0] - 26 * Sp - 60) / 2.0, nk[1] + 18)]
        _scarf_fabric(k, lie, 12.0, taut=(beat == "3a"), seed=7, shadow=(3, 5) if beat != "3a" else None)
        lx_, ly_ = nk[0] - 34 * Sp, nk[1] + 2                                   # up to his neck from his own side, an S
        up = _bez(lie[-1], (lie[-1][0] + 16, lie[-1][1] - 70), (lx_ - 40, ly_ + 30), 10) if False else None
        p0, p3 = lie[-1], (lx_, ly_)
        c1, c2 = (p0[0] + 50, p0[1] - 10), (p3[0] - 70, p3[1] + 50)
        if V7FIX[0]:                                                   # off the desk's end, rising close by his side to the
            p3 = (nk[0] - 26 * Sp, nk[1] - 4)                            # neck, clear of his shoulder: one S
            c1, c2 = (p0[0] + 34, p0[1] + 4), (p3[0] - 40 * Sp, p3[1] + 90 * Sp)
        if beat == "3a" and LEASH7[0]:                                 # straight: no S while it is pulled
            c1 = (p0[0] + (p3[0] - p0[0]) / 3.0, p0[1] + (p3[1] - p0[1]) / 3.0)
            c2 = (p0[0] + 2 * (p3[0] - p0[0]) / 3.0, p0[1] + 2 * (p3[1] - p0[1]) / 3.0)
        up = [((1 - t_) ** 3 * p0[0] + 3 * (1 - t_) ** 2 * t_ * c1[0] + 3 * (1 - t_) * t_ * t_ * c2[0] + t_ ** 3 * p3[0],
               (1 - t_) ** 3 * p0[1] + 3 * (1 - t_) ** 2 * t_ * c1[1] + 3 * (1 - t_) * t_ * t_ * c2[1] + t_ ** 3 * p3[1]) for t_ in [j / 16.0 for j in range(17)]]
        _scarf_fabric(k, up, 11.0, taut=(beat == "3a"), seed=11)
        if V7FIX[0]:                                                   # the wrap and its end as smooth curves
            _scarf_fabric(k, _bez((nk[0] - 30 * Sp, nk[1] - 4), (nk[0], nk[1] + 26 * Sp), (nk[0] + 32 * Sp, nk[1]), 12), 12.0, seed=8)
            sw_ = {"3a": -16, "3b": 6}.get(beat, 0) * Sp                 # the end swings with the tug
            end_ = (nk[0] + 28 * Sp + sw_, nk[1] + 58 * Sp)
            _scarf_fabric(k, _bez((nk[0] + 22 * Sp, nk[1] + 6 * Sp), (nk[0] + 34 * Sp, nk[1] + 30 * Sp), end_, 10), 11.0, seed=9)
            if V7KEYS[0]:                                              # Father's keys on its end (gold on the red)
                import props_on5 as po_
                po_.keys(k, end_[0], end_[1] - 2 * Sp, 0.55 * Sp / 0.62, 0.0, {"3a": 0.55, "3b": -0.25}.get(beat, 0.0), v4=True)
                if beat == "3a":                                       # they jump: motion ticks
                    c.set_source_rgb(*cb.INK); c.set_line_width(1.8); c.set_line_cap(1)
                    for a_ in (-0.5, 0.0, 0.5):
                        ax_, ay_ = end_[0] + 26 * Sp, end_[1] + 20 * Sp
                        c.new_path(); c.move_to(ax_ + 6 * math.cos(a_), ay_ + 6 * math.sin(a_)); c.line_to(ax_ + 14 * math.cos(a_), ay_ + 14 * math.sin(a_)); c.stroke()
                    c.set_line_cap(0)
        else:
            _scarf_fabric(k, [(nk[0] - 34 * Sp, nk[1] - 2), (nk[0] - 10 * Sp, nk[1] + 14 * Sp), (nk[0] + 18 * Sp, nk[1] + 12 * Sp), (nk[0] + 32 * Sp, nk[1])], 12.0, seed=8)
            _scarf_fabric(k, [(nk[0] - 26 * Sp, nk[1] + 6 * Sp), (nk[0] - 38 * Sp, nk[1] + 30 * Sp), (nk[0] - 40 * Sp, nk[1] + 52 * Sp)], 11.0, seed=9)   # its end, on his far side
        if beat == "1":
            fx, fy = so["hands"][0]
            mgx, mgy = fx - 16, dy_top + 22                                    # in the gap between them
            vx, vy = hx_ + 6 * Sp, hy_ + 116 * Sp                              # on his white shirt, between the vest's sides
            c.set_source_rgb(*COFFEE)
            c.save(); c.translate(mgx - 30, mgy + 4); c.scale(34, 6); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            c.new_path(); c.move_to(mgx - 26, mgy - 4); c.curve_to(mgx - 40, mgy - 40, vx + 16, vy + 10, vx, vy)
            c.curve_to(vx + 8, vy + 20, mgx - 30, mgy - 18, mgx - 14, mgy - 2); c.close_path(); c.fill()
            import random
            rr = random.Random(9)
            for i_ in range(11):
                a_ = rr.uniform(-2.9, -0.3); d_ = rr.uniform(8, 30); r_ = rr.uniform(1.2, 3.2)
                c.save(); c.translate(vx + math.cos(a_) * d_, vy + math.sin(a_) * d_ * 0.8); c.rotate(a_); c.scale(1.4, 0.8)
                c.new_path(); c.arc(0, 0, r_, 0, 2 * math.pi); c.restore(); c.fill()
            if V7FIX[0]:
                _mug7(k, mgx, mgy, 1.25, -1.5)
                if SOFEL7[0]:
                    ex_, ey_ = SOFEL7[0]                                # under her elbow on the desk
                    c.set_source_rgba(0, 0, 0, 0.20); c.save(); c.translate(ex_, ey_); c.scale(16, 4); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            else:
                _cup7(k, mgx, mgy, 1.3, -1.5, spill=False)
            c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.set_line_cap(1)
            for a_ in (-0.7, 0.0, 0.7):
                c.new_path(); c.move_to(fx + 9 * math.cos(a_ - 1.57), fy + 9 * math.sin(a_ - 1.57)); c.line_to(fx + 17 * math.cos(a_ - 1.57), fy + 17 * math.sin(a_ - 1.57)); c.stroke()
            c.set_line_cap(0)
        if awake:                                                      # 7.1's aftermath: the puddle, the mug on its side, the
            mgx, mgy = so["hands"][0][0] - 16, dy_top + 22               # coffee dried onto his shirt
            c.set_source_rgb(*COFFEE)
            c.save(); c.translate(mgx - 30, mgy + 4); c.scale(34, 6); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            _mug7(k, mgx, mgy, 1.25, -1.5)
        d8.light(k)
    finally:
        hands_v4.disable(); RIB_A[0] = 1.0
        dv_.KETCHUP, dv_.KETCHUP_DARK = keep_k
        d8.V5[0], d8.V9[0], d8.GLASS_SOFT[0], d8.CHAIR_VARIANT[0], d8._S8R_IMG[0], ds_.NAME_BADGES[0], d8.S8R_IN_GLASS = keep
    c.restore()
    surf.write_to_png(out)


G72 = [(1.50, 350, 610)]                  # 7.2: S8r's scale in the frame, and where the throne's x / seat land


def shot72(out, scale=2, leash=False):
    """Scene 7.2 (Tomas 1 Dec grill: over Sofia's shoulder): close to the glass, S8r large in it, Mom on the throne
    knitting, eyes down ("Who authorized this?" without looking up); her umbrella shut on the throne, dripping; the
    scarf from her needles into her lap and down to its heap, then away left. In front, the back of Sofia's head and
    shoulder (back_sofia, her blazer), the desk's top. Needs V7FIX and V7KEYS on (the 7.1 v7 look)."""
    import da_s8 as d8
    import da_s8r as r8
    import da_set as ds_
    import sofia_bc as sbc
    img, needles, tug = _s8r_mom("2")
    RIB_A[0] = 0.40
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    g, gx, gy = G72[0]
    tx, tf, ts = r8.THRONE
    seat = tf - 110 * ts
    ox, oy = gx - g * tx, gy - g * seat
    M = lambda p: (ox + g * p[0], oy + g * p[1])
    GB = 800                                                           # the glass's bottom edge in this frame
    try:
        c.save(); c.rectangle(0, 0, W, GB); c.clip()
        c.save(); c.translate(ox, oy); c.scale(g / 2.0, g / 2.0); c.set_source_surface(img, 0, 0); c.paint(); c.restore()
        sw = 17 * g
        lap = (tx - 20, seat - 10); edge = (tx - 50, seat + 12); pile = (tx + PILE7[0], tf - 4)
        if leash:                                                      # F2 (7 Dec): 7.3a's insert: the flick, close; the scarf
            _scarf_fabric(k, [M(needles), M(edge), (-20, M((0, pile[1] - 150))[1])], sw, taut=True, seed=2)   # one taut line
            c.set_line_cap(1)                                          # the flick: bold, light ticks off her right wrist
            hx7, hy7 = M((needles[0] + 30, needles[1] - 44))
            for col, lw in ((cb.INK, 6.0), ((1, 1, 1), 3.0)):
                c.set_source_rgb(*col); c.set_line_width(lw)
                for a_ in (-0.8, -0.2, 0.4):
                    c.new_path(); c.move_to(hx7 + 26 * math.cos(a_), hy7 + 26 * math.sin(a_)); c.line_to(hx7 + 48 * math.cos(a_), hy7 + 48 * math.sin(a_)); c.stroke()
            c.set_line_cap(0)
        else:
            _scarf_fabric(k, [M(needles), M((needles[0] - 6, needles[1] + 20)), M(lap)], sw, seed=2)
            _scarf_fabric(k, [M(lap), M(edge)] + [M(q) for q in _sag(edge, (pile[0] + 6, pile[1] - 26), 10, 8)][1:], sw, seed=3)
            run = _bez(pile, (pile[0] - 70, pile[1] - 4), (pile[0] - 130, pile[1] - 46), 10)
            _scarf_fabric(k, [M(q) for q in run] + [(-20, M((0, pile[1] - 52))[1])], sw, seed=5, shadow=(2, 3))
            c.save(); c.translate(*M(pile)); c.scale(g, g); _pile7(k, 0, 0, 170); c.restore()
        c.set_source_rgba(0.78, 0.86, 0.92, 0.10); c.rectangle(0, 0, W, GB); c.fill()     # the glass: cool, a sheen
        c.set_source_rgba(1, 1, 1, 0.10)
        for x0, wd in ((380, 70), (470, 26)):
            c.new_path(); c.move_to(x0, 0); c.line_to(x0 + wd, 0); c.line_to(x0 + wd - 260, GB); c.line_to(x0 - 260, GB); c.close_path(); c.fill()
        c.restore()
        c.set_source_rgb(0.30, 0.30, 0.33); c.rectangle(-10, GB, W + 20, 12); c.fill()   # its bottom rail, the office wall
        c.set_source_rgb(*cb.INK); c.set_line_width(2.2); c.rectangle(-10, GB, W + 20, 12); c.stroke()
        c.set_source_rgb(*ds_.IN_WALL); c.rectangle(-10, GB + 12, W + 20, 60); c.fill()
        kit_cut = __import__("kit").cut
        kit_cut(k, [(-20, 862), (560, 862), (580, 980), (-40, 980)], d8.DESK_TOP, shadow=False, lw=2.4)   # the desk's top
        c.set_source_rgba(0, 0, 0, 0.18); c.save(); c.translate(150, 880); c.scale(190, 16); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        hx, hy, hs = 46, 724, 2.0                                       # Sofia: the back of her head, her blazer's shoulder
        cb.st.poly(k, [(hx + 60, hy + 150), (hx + 190, hy + 196), (hx + 236, hy + 300), (hx + 40, hy + 300)], sbc.BLAZER, 2.2)
        back_sofia(k, hx, hy, hs, body=False)
    finally:
        RIB_A[0] = 1.0
    surf.write_to_png(out)
