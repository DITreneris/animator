"""OFFICE NOIR 5: THE RED THREAD, beat 00 and the loop's join (Tomas 1 Dec, /grill-me "kad paskutinis kadras sutaptu
su sedincia ant suoliuko, kad mama pasiimtu sketi ir persijungtu"). Picks:
  - a NEW frame 0 before 1.1: the alley, the granny SITTING on a bench under the doorway's light (left, where 1.1's
    agent stands), knitting, her umbrella hung on the bench's end, dripping, the red ball at her feet; Sofia hurries
    past, eyes on her lit phone (0.0a). While nobody looks, the granny takes the umbrella, her glasses go up (0.0b);
    then 1.1 (the agent, as approved), Sofia turns, the pop (1.2): the gag's rule shown at once.
  - 7.5 ends on a push into Mom on the throne, the camera sliding left so she lands where the granny sits, the same
    size; rain starts on the glass; a match cut to 0.0a. The old 7.5a-c (the umbrella to camera, black) is dropped.
Reused: on5_board (the alley, camera, grey layers, rain, mom_key, the phone), on5_board_b04's bench (props_on5.bench),
mom_on5 (granny g_knit / g_cane, the glasses "up" of the agent), umbrella_on5.hooked, on5_board_b05._s8r_mom (7.5).
Sketch only. python3 on5_board_b00.py [outdir]"""
import math
import sys
import cairo
import hands_v4
import mom_on5 as m5
import noir2_cast as n2
import on5_board as ob
from kit import Ctx

W, H = ob.W, ob.H
SM, SS = ob.S_MOM * ob.S3, ob.S_SOF * ob.S3
XM, XS = ob.XM if hasattr(ob, "XM") else 100, 352
BENCH0 = [(XM + 6, ob.FLOOR_M)]                 # the bench's seat-front middle on the ground (world)
SOF0 = {"0.0a": XS + 40, "0.0b": XS + 6}       # Sofia hurrying in from the right; 1.1 has her at 352


def _scr(p):
    """World (the alley camera's units) to screen: on5_board's ZOOM about the bottom middle."""
    z = ob.ZOOM
    return (W / 2 + (p[0] - W / 2) * z, H + (p[1] - H) * z)


BENCH_S = [SM * 3.0]                            # a park bench a seated person fits (props_on5.bench is drawn low: x3)


def _hung_brolly(k, bx, by, bs):
    """Her umbrella by its crook on the bench's back rail, left of her, swung out so its tip is on the ground, dripping."""
    import umbrella_on5 as U
    c = k.c
    us = SM * 0.72
    hx, hy = bx + 34 * bs, by - 50 * bs                        # the back rail, right of her (the throne's: BROLLY0)
    Lh = (36 + U.CONSTR["L"]) * us
    sw = -math.acos(min(0.98, (by - hy) / Lh))                 # swung out (right) so its tip touches the ground
    U.hooked(k, hx, hy, us, sw)
    tx, ty = hx - math.sin(sw) * Lh, by
    c.set_source_rgba(0.80, 0.84, 0.92, 0.9)
    for j, dy in enumerate((-30, -16)):
        c.new_path(); c.save(); c.translate(tx + 2, ty + dy); c.scale(2.0, 3.2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgba(0.80, 0.84, 0.92, 0.35); c.new_path(); c.save(); c.translate(tx, ty); c.scale(16, 3); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()


def granny_bench(k, c, name, box):
    """The granny SITTING on the bench: her shins down from the seat's front, her lap, her body clipped at the seat
    (the way b05._s8r_mom seats Mom on the throne), so the throne and the bench match."""
    import props_on5 as po
    import on4_street as st
    bx, by = BENCH0[0]
    bs = BENCH_S[0]
    po.bench(k, bx, by, bs)
    seat = by - 30 * bs
    if name == "0.0a":
        _hung_brolly(k, bx, by, bs)
    LEG, SHOE, LAP = (0.22, 0.22, 0.24), (0.08, 0.08, 0.09), (0.30, 0.30, 0.32)
    for sx in (-1, 1):                                          # her shins and shoes, down from the seat's front
        st.poly(k, [(XM + sx * 8 * SM, seat + 4), (XM + sx * 32 * SM, seat + 4), (XM + sx * 30 * SM, by - 12), (XM + sx * 12 * SM, by - 12)], LEG, 1.8)
        st.poly(k, [(XM + sx * 6 * SM, by - 14), (XM + sx * 40 * SM, by - 14), (XM + sx * 42 * SM, by), (XM + sx * 4 * SM, by)], SHOE, 1.6)
    st.poly(k, [(XM - 50 * SM, seat - 10), (XM + 50 * SM, seat - 10), (XM + 56 * SM, seat + 14), (XM - 56 * SM, seat + 14)], LAP, 2.0)
    gf = seat + 104 * SM                                        # her hips on the seat
    c.save(); c.rectangle(-1000, -1000, 3000, 1000 + seat - 4); c.clip()
    if name == "0.0a":                                          # knitting, eyes down
        o = m5.granny(k, XM, gf, SM, "g_knit", "sweet", (0.2, 1.0), knit=True)
    else:                                                       # 0.0b: nobody looks: her hand on the crook, glasses up
        c.save(); c.translate(XM, gf); c.scale(1.0, 0.92); c.translate(-XM, -gf)
        o = m5._call(k, XM, gf, SM, "g_cane", "keen", (1, 0.1), 70, 9.0, -4.0, True, "off")
        c.restore()
    c.restore()
    (lx, ly), (rx, ry) = o["hands"]
    if name == "0.0b":                                          # the umbrella now in her hand, its tip on the ground
        m5.brolly_shut(k, rx, ry, math.pi / 2 - 0.05, SM, 70, ln=-(ry - by) / SM - 6)
        m5._redraw_u(k, (rx, ry))
        m5.knitting(k, lx + 6 * SM, ly + 8 * SM, SM * 1.05, 77, 4)
        m5._redraw(k, (lx, ly))
        ob.yarn_ball(k, XM + 18, by, SM, (lx + 6 * SM, ly + 16 * SM))
    else:
        ob.yarn_ball(k, XM + 18, by, SM, (rx - 16 * SM, ry + 20 * SM))
    box.append(o)
    return o


def shot0(name, out, scale=2):
    import on5_hands
    import umbrella_on5 as U
    WS, HS = W * scale, H * scale

    def cam(c):
        c.scale(scale, scale)
        if CU0[0]:                                              # the close-up (polish 7 Dec): her head to (tx, ty), Zc
            zc, tx_, ty_ = CU0[0]
            hx_, hy_ = _scr(HEAD0[0])
            c.translate(tx_, ty_); c.scale(zc, zc); c.translate(-hx_, -hy_)
        c.translate(W / 2, H); c.scale(ob.ZOOM, ob.ZOOM); c.translate(-W / 2, -H)

    bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
    cam(c); ob.set_(c)
    ob.grey_layer(bg, ob.SET_G, ob.SET_FLOOR, [(m5.RED, 1.0), (m5.RED_DARK, 1.0)])
    c = cairo.Context(bg); c.set_source_rgba(0, 0, 0, 1 - ob.SET3_DIM); c.paint()
    fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
    cam(c)
    side = dict(dx=5.0, rgb=(0.78, 0.78, 0.78), back=2.0)
    m5.PROP_V2[0] = True
    old_h = U.HANDLE_V5B[0]; U.HANDLE_V5B[0] = True
    hands_v4.enable(phone="v4c", handle="v5b")
    box = []
    try:
        on5_hands.SOFIA_HANDS[0] = ("quiet", None)
        m5.rim_light(k, lambda: granny_bench(k, c, name, box), **side)
        ob.mom_key(c, box[0]["head"], SM, 0.38)
        xs_ = SOF0CU[0] if (CU0[0] and name == "0.0a") else SOF0[name]   # the close-up: only her coat's edge and lit phone
        mir = bool(CU0[0] and name == "0.0a")                  # mirrored, so her phone hand is the near one at the edge
        if mir:
            c.save(); c.translate(xs_, 0); c.scale(-1, 1); c.translate(-xs_, 0)
        o = n2.sofia(k, xs_, ob.FLOOR_S, SS, "n_walk", face="neutral", umbrella_=False, look=(0.5, 1.0))
        (lx_, ly_), (prx, pry) = o["hands"]
        ob.lit_phone(k, prx, pry, SS)
        ob.face_light(c, o["head"], SS)
        if mir:
            c.restore()
    finally:
        hands_v4.disable()
        m5.PROP_V2[0] = False
        U.HANDLE_V5B[0] = old_h
    ob.grey_layer(fg, ob.CHAR_G)
    c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
    c.scale(scale, scale)
    ob.rain(c, seed={"0.0a": 4, "0.0b": 3}[name])
    bg.write_to_png(out)
    return box[0]


CU0 = [None]
SOF0CU = [270]                                  # 0.0a close-up (Tomas 7 Dec, A): Sofia hurrying past at the right edge                                    # 0.0a/b as a close-up: (zoom, head x, head y on screen); None = 1.1's wide
G75 = [1.0]                                     # 7.5: Mom's size against the granny's (set by the onion check)
HEAD0 = [(138.6, 509.8)]                        # the granny's head in 0.0a (world), from shot0's return


def shot75(out, scale=2):
    """7.5's last drawing (colour): the push ends with Mom on the throne where the granny sits in 0.0a and the same
    size (the throne's seat on the bench's seat); the glass's rain begins. Needs b05's V7FIX / V7KEYS on."""
    import da_set as ds_
    import da_s8r as r8
    import on5_board_b05 as b5
    b5.BROLLY0[0] = True
    try:
        img, needles, tug = b5._s8r_mom("2")
    finally:
        b5.BROLLY0[0] = False
    mh = b5.MOMHEAD7[0]
    b5.RIB_A[0] = 0.40
    WS, HS = W * scale, H * scale
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(surf); c.scale(scale, scale); k = Ctx(c, 0)
    tx, tf, ts = r8.THRONE
    seat = tf - 110 * ts
    zc = CU0[0][0] if CU0[0] else 1.0
    g = SM * ob.ZOOM * zc / b5.MOMT7[0] * G75[0]              # her scale on screen = the granny's
    sx, sy = (CU0[0][1], CU0[0][2]) if CU0[0] else _scr(HEAD0[0])   # her head lands on the granny's head (0.0a)
    ox, oy = sx - g * mh[0], sy - g * mh[1]
    M = lambda p: (ox + g * p[0], oy + g * p[1])
    try:
        c.set_source_rgb(*ds_.IN_WALL); c.paint()
        rx_ = ox + g * 540                                     # the room's right edge in frame: the glass's mullion there
        c.save(); c.translate(ox, oy); c.scale(g / 2.0, g / 2.0); c.set_source_surface(img, 0, 0); c.paint(); c.restore()
        sw = 17 * g
        lap = (tx - 20, seat - 10); edge = (tx - 50, seat + 12); pile = (tx + b5.PILE7[0], tf - 4)
        b5._scarf_fabric(k, [M(needles), M((needles[0] - 6, needles[1] + 20)), M(lap)], sw, seed=2)
        b5._scarf_fabric(k, [M(lap), M(edge)] + [M(q) for q in b5._sag(edge, (pile[0] + 6, pile[1] - 26), 10, 8)][1:], sw, seed=3)
        run = b5._bez(pile, (pile[0] - 70, pile[1] - 4), (pile[0] - 130, pile[1] - 46), 10)
        b5._scarf_fabric(k, [M(q) for q in run] + [(-20, M((0, pile[1] - 52))[1])], sw, seed=5, shadow=(2, 3))
        c.save(); c.translate(*M(pile)); c.scale(g, g); b5._pile7(k, 0, 0, 170); c.restore()
        if rx_ < W:
            c.set_source_rgb(0.30, 0.30, 0.33); c.rectangle(rx_, 0, 16, H); c.fill()
            c.set_source_rgb(0, 0, 0); c.set_line_width(2.2); c.rectangle(rx_, 0, 16, H); c.stroke()
        c.set_source_rgba(0.78, 0.86, 0.92, 0.10); c.paint()                     # the glass, cool
        import random
        r = random.Random(11)                                                   # the rain begins on the glass
        for _ in range(46):
            x, y = r.uniform(0, W), r.uniform(0, H)
            ln = r.uniform(10, 40)
            c.set_source_rgba(0.92, 0.95, 1.0, r.uniform(0.25, 0.55)); c.set_line_width(r.uniform(1.0, 2.0)); c.set_line_cap(1)
            c.new_path(); c.move_to(x, y); c.line_to(x + 1.5, y + ln); c.stroke()
            c.new_path(); c.arc(x + 1.5, y + ln, r.uniform(1.6, 3.0), 0, 2 * math.pi); c.fill()
        c.set_line_cap(0)
    finally:
        b5.RIB_A[0] = 1.0
    surf.write_to_png(out)
    return (sx, sy)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    for n in ("0.0a", "0.0b"):
        shot0(n, "%s/on5_board_%s_v1.png" % (d, n))
    print("ok")
