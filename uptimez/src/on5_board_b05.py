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


def _flags(on):
    sf.PEARLS[0] = False; sf.LIPS_DARK[0] = on; sf.GOWN5[0] = on; sf.HOOP_K[0] = 0.79 if on else 0.88
    pm5.V2[0] = on; pm5.V3[0] = on
    m5.GOLD_NOW[0] = (m5.GOLD5, m5.GOLD5_DARK, m5.GOLD5_HI) if on else (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI)
    m5.ACCENTS_NOW[0] = m5.ACCENTS5 if on else m5.ACCENTS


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


def forks2(k, o, s):
    """v2 (the review: "fewer, bigger, by her face and hands"): four forks, bigger, two framing her face, one by each
    hand, each clear of her outline."""
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    for (fx, fy) in ((hx - 215 * s, hy - 30 * s), (hx + 84 * s, hy - 70 * s), (lx - 180 * s, ly + 10 * s), (rx + 44 * s, ry - 30 * s)):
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
                dc.guard(k, gx, gf, gs, flip=fl)
            thread_in2(k)
          on5_hands.check("H1 " + name, 4 if sofia == "door" else 2)          # Pam palm x2 (+ Sofia's gloves, quiet x2)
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
