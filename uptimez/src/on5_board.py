"""OFFICE NOIR 5: THE RED THREAD, the board v1, beat 01 only (29 Nov, Tomas's "1, 2, 3": frames 1.1 and 1.2 first,
the 0:01 gate). Script v5, beat 01:
  1.1  wide, low. Frame 0. Rain, the doorway's pool of light. Sofia mid-stride, hurrying, her phone lit in her hand;
       behind her, mid-creep, the black-clad agent, the shut umbrella held like a sword, the red knitted hat. Sofia's head
       snaps round.
  1.2a the same wide, 0:01. The umbrella pops open toward us; its inside shows the board, stage 1 (Sofia, Don, a red
       thread between them).
  1.2b it lifts over a bent granny, knitting; on the needles a few red rows. Sofia: "Just a granny."
Reused: alley_on5 (the set, camera A2), noir2_cast.sofia, mom_on5.agent / granny (PROP_V2: the umbrella prop),
of_cast.phone_grip (hands_v4.enable(phone="v4c")), engine_on.accent_pass with mom_on5.ACCENTS (grey but red and gold).
v2 (29 Nov, the outside review "FAIL, per tamsu", Tomas "viska tvarkom, tobulinam"): the light, not the drawing.
- Measured in v1: ~80 % of the pixels under 0.08, the top half 0.013, the agent's coat 0.058. Cause: the colour set run
  through engine_on.grey_curve, which sends everything under 0.10 to black; and set, clothes and props on ONE value.
- So the board greys in LAYERS with its own curves (engine_on stays as it is): the set L**1.3 floor 0.03 (night ~#1C,
  deepest #08), the people and props L**0.75 (black cloth ~#35, the ink stays black), the accents (the red, the gold)
  untouched; a side light from the doorway on the agent/granny, a light edge along the shut umbrella (fabric and the
  metal tip: it stays an umbrella, protect list 1), the phone's light on Sofia's face (no words: KEYS = OFFICE is 1.3);
  the rain 30 % stronger; the camera 1.15x about the bottom middle (the pop in 1.2a stays whole).
v3 (29 Nov, the second outside review "V2 PARTIAL 6/10", Tomas "tvarkom, tvirtinam"): one umbrella, acting poses.
- ONE umbrella: every frame draws umbrella_on5 (CONSTR L 250, r 118) at the same scale: furled (1.1), opening toward us
  in three steps (open_three u 0.4 / 0.8 / 1.1: the cloth loosens, the ribs come out, the pop and the board), then
  the same canopy open over the granny (open_side). In 1.1 the prop is flipped so the duck hangs under her fist like a
  sword's pommel (it read as "a mechanical claw" pointing back over her wrist), and its tip goes behind Sofia's back,
  not her hair.
- The two modes: the agent upright, chin up (8); the granny folded (lean 16, stoop 0.86), the needles and a red ball of
  yarn at her feet, the thread up to her knitting. Her own glasses, hat and face in both (no "tech goggles", no menace:
  Tomas's earlier calls).
- Sofia acts: 1.1 she snaps round (sideeye), 1.2a-c her eyes go up to the umbrella (surprised); script v6 (Sofia knows
  Mom): 1.2d she leans in, curious, about to name her; 1.2e the granny's "Just a granny, dear.", Sofia's slow blink.
- People +20 %; the light selective: the set -15 %, a key on Mom's face and a brighter rim on her coat (#C8), the
  phone -40 %, the rain back to v1.
Stills only (PNG before any render). python3 on5_board.py [outdir] [1|2|3]"""
import math
import random
import sys
import cairo
import numpy as np
import alley_on5 as al
import engine_on as eo
import hands_v4
import mom_on5 as m5
import noir2_cast as n2
import of_cast as oc
from kit import Ctx
from street_on3 import view

W, H = 540, 960
CAM = (440, 236, 1.6)                                       # the near doorway behind them, its pool under their feet
FLOOR_S, FLOOR_M = 860, 742                                 # Sofia in front, the agent behind (feet higher, smaller)
S_SOF, S_MOM = 0.86, 0.70


def rain(c, t=0.0, seed=5, n=170, strong=False):
    r = random.Random(seed)
    c.set_line_cap(1)
    for _ in range(n):
        x, y = r.uniform(-60, W), r.uniform(-40, H)
        ln = r.uniform(18, 34)
        al_ = r.uniform(0.18, 0.40)
        c.set_source_rgba(*((0.92, 0.93, 0.96, min(1.0, al_ * 1.3)) if strong else (0.85, 0.88, 0.95, al_))); c.set_line_width(r.uniform(0.8, 1.6))
        c.new_path(); c.move_to(x, y); c.line_to(x + ln * 0.22, y + ln); c.stroke()
    c.set_line_cap(0)


ZOOM = 1.15                                                 # v2: the camera 1.15x about the bottom middle
SET_G, SET_FLOOR, CHAR_G = 1.30, 0.03, 0.75


def grey_layer(surf, gamma, floor=0.0, accents=None):
    """The board's own grey pass (v2): L -> floor + (1-floor) * L**gamma, the accent colours kept as drawn. Works on
    RGB24 and on premultiplied ARGB32 (it un-premultiplies first)."""
    import engine_on as eo_
    surf.flush()
    h, w = surf.get_height(), surf.get_width()
    buf = np.ndarray((h, w, 4), np.uint8, surf.get_data())
    argb = surf.get_format() == cairo.FORMAT_ARGB32
    a = buf[..., 3].astype(np.float32) / 255.0 if argb else np.ones((h, w), np.float32)
    safe = np.maximum(a, 1e-4)[..., None]
    bgr = buf[..., :3].astype(np.float32) / 255.0 / (safe if argb else 1.0)
    bgr = np.clip(bgr, 0, 1)
    r, g, b = bgr[..., 2], bgr[..., 1], bgr[..., 0]
    yv = floor + (1 - floor) * np.power(0.2126 * r + 0.7152 * g + 0.0722 * b, gamma)
    out = np.stack([yv, yv, yv], -1)
    for (col, sat) in (m5.ACCENTS_NOW[0] if accents is None else accents):
        m = (np.abs(r - col[0]) <= eo_.KEY_TOL) & (np.abs(g - col[1]) <= eo_.KEY_TOL) & (np.abs(b - col[2]) <= eo_.KEY_TOL)
        out[m] = bgr[m]
    if argb:
        out = out * a[..., None]
    buf[..., :3] = np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8)
    surf.mark_dirty()


def umbrella_edge(c, x, y, ang, s, ln=230):
    """v2: the shut umbrella catches the door's light: a light edge along its top, the metal tip bright."""
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = dy, -dx
    c.set_line_cap(1)
    c.set_source_rgba(0.78, 0.78, 0.80, 0.9); c.set_line_width(2.2 * s)
    c.new_path(); c.move_to(x + dx * 40 * s + nx * 6 * s, y + dy * 40 * s + ny * 6 * s)
    c.line_to(x + dx * (ln - 30) * s + nx * 3 * s, y + dy * (ln - 30) * s + ny * 3 * s); c.stroke()
    tx, ty = x + dx * ln * s, y + dy * ln * s
    c.set_source_rgb(0.90, 0.90, 0.92); c.set_line_width(4.5 * s)
    c.new_path(); c.move_to(tx - dx * 18 * s, ty - dy * 18 * s); c.line_to(tx, ty); c.stroke()
    c.set_line_cap(0)


def face_light(c, head, s):
    """v2: the phone's light on her face from below, soft."""
    hx, hy = head
    g = cairo.RadialGradient(hx + 10 * s, hy + 60 * s, 4, hx + 10 * s, hy + 40 * s, 80 * s)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.30); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.save(); c.set_source(g); c.arc(hx, hy + 20 * s, 80 * s, 0, 2 * math.pi); c.fill(); c.restore()


def lit_phone(k, x, y, s):
    """Her phone in her hand, its screen lit (the message comes in 1.3): v4c grip, a white screen and a glow."""
    c = k.c
    g = cairo.RadialGradient(x, y - 24 * s, 2, x, y - 24 * s, 60 * s)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.55); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.arc(x, y - 24 * s, 60 * s, 0, 2 * math.pi); c.fill()
    oc.phone_grip(k, x, y, s, screen=lambda c: None, ang=0.0, body_x=x - 40 * s)   # lit, no words yet


def pop(k, x, feet, s, R=190):
    """1.2a: the agent's umbrella popped open TOWARD US, big: the board side (stage 1) fills the frame's left half, her
    hand on the handle below it, her face clear to the left of the shaft. mom_on5.agent draws "a_show" at a fixed
    size (its sheet stays as approved), so the board calls the same pieces with a bigger radius."""
    m5.CHIN[0] = 6.0
    try:
        o = m5._call(k, x, feet, s, "a_show", "keen", (1, 0), 70, 0.0, 0.0, False, "off")
    finally:
        m5.CHIN[0] = 0.0
    (lx, ly), (rx, ry) = o["hands"]
    m5._U().open_inside(k, rx + 150 * s, ry - 170 * s, R * s, 1, grip=(rx, ry), s=s)
    return o


def set_(c):
    c.save(); view(c, *CAM); al.draw(Ctx(c, 0)); c.restore()


def shot(name, out, scale=2, v=2):
    """v=1 draws exactly as board v1 (kept); v=2 the light pass above."""
    if v == 1:
        return _shot_v1(name, out, scale)
    WS, HS = W * scale, H * scale

    def cam(c):
        c.scale(scale, scale)
        c.translate(W / 2, H); c.scale(ZOOM, ZOOM); c.translate(-W / 2, -H)

    bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
    cam(c); set_(c)
    grey_layer(bg, SET_G, SET_FLOOR, [(m5.RED, 1.0), (m5.RED_DARK, 1.0)])   # the set's warm windows hit the gold key: gold is for the cast only
    fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
    cam(c)
    side = dict(dx=5.0, rgb=(0.63, 0.63, 0.63), back=2.0)       # the side light from the doorway (#A0), screen-right
    m5.PROP_V2[0] = True
    import on5_hands
    if on5_hands.ACTIVE[0]:
        on5_hands.setup()
    hands_v4.enable(phone="v4c", handle="v5b")
    try:
      with on5_hands.scope("beat 01 " + name):
        if name == "1.1":
            box = []
            m5.rim_light(k, lambda: box.append(m5.agent(k, 110, FLOOR_M, S_MOM, "a_sword", look=(1, 0), brolly="shut")) or box[0], **side)
            rx, ry = box[0]["hands"][1]
            umbrella_edge(c, rx, ry, -0.08, S_MOM)
            o = n2.sofia(k, 375, FLOOR_S, S_SOF, "n_walk", umbrella_=False, look=(-1, 0.1))
            (lx, ly), (prx, pry) = o["hands"]
            lit_phone(k, prx, pry, S_SOF)
            face_light(c, o["head"], S_SOF)
        elif name == "1.2a":
            m5.rim_light(k, lambda: pop(k, 110, FLOOR_M, S_MOM), **side)
            n2.sofia(k, 400, FLOOR_S, S_SOF, "n_walk", face="interested", umbrella_=False, look=(-1, -0.4))
        elif name == "1.2b":
            m5.rim_light(k, lambda: m5.granny(k, 140, FLOOR_M, S_MOM, "g_brolly", brolly="open", rows=4), **side)
            n2.sofia(k, 390, FLOOR_S, S_SOF, "n_walk", umbrella_=False, look=(-1, 0.3))
    finally:
        hands_v4.disable()
        m5.PROP_V2[0] = False
    grey_layer(fg, CHAR_G)
    c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
    c.scale(scale, scale)
    rain(c, seed={"1.1": 5, "1.2a": 6, "1.2b": 7}[name], strong=True)
    bg.write_to_png(out)


S3 = 1.20                                                   # v3: the people +20 %
SET3_DIM = 0.85


def mom_key(c, head, s, amt=0.32):
    """v3: a key light on Mom's face from the doorway (screen-right), soft."""
    hx, hy = head
    hy += 18 * s                                            # below the hat's band: a light over the red changes it, and the
    g = cairo.RadialGradient(hx + 14 * s, hy, 4, hx + 8 * s, hy, 44 * s)          # grey pass then takes the hat's red away
    g.add_color_stop_rgba(0, 1, 1, 1, amt); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.save(); c.set_source(g); c.arc(hx, hy, 44 * s, 0, 2 * math.pi); c.fill(); c.restore()


def yarn_ball(k, x, y, s, to):
    """v3: the red ball at the granny's feet, its thread up to the knitting."""
    c = k.c
    m5.yarn(k, [(x, y - 8 * s), ((x + to[0]) / 2 + 10 * s, (y + to[1]) / 2 + 20 * s), to], max(1.6, 2.6 * s))
    c.new_path(); c.arc(x, y - 8 * s, 13 * s, 0, 2 * math.pi); c.set_source_rgb(*m5.RED); c.fill_preserve()
    c.set_source_rgb(0, 0, 0); c.set_line_width(1.8 * s); c.stroke()
    c.set_source_rgb(*m5.RED_DARK); c.set_line_width(1.4 * s)
    for a in (0.4, 1.3, 2.2):
        c.new_path(); c.arc(x, y - 8 * s, 9 * s, a, a + 1.6); c.stroke()


SWORD11 = [None]                       # (rotation, scale) of the agent's umbrella in 1.1; None = the approved v4 drawing


def shot3(name, out, scale=2):
    import umbrella_on5 as U
    WS, HS = W * scale, H * scale
    sm, ss = S_MOM * S3, S_SOF * S3
    XM, XS = 100, 352

    def cam(c):
        c.scale(scale, scale)
        c.translate(W / 2, H); c.scale(ZOOM, ZOOM); c.translate(-W / 2, -H)

    bg = cairo.ImageSurface(cairo.FORMAT_RGB24, WS, HS); c = cairo.Context(bg)
    cam(c); set_(c)
    grey_layer(bg, SET_G, SET_FLOOR, [(m5.RED, 1.0), (m5.RED_DARK, 1.0)])
    c = cairo.Context(bg); c.set_source_rgba(0, 0, 0, 1 - SET3_DIM); c.paint()            # the set -15 %
    fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, WS, HS); c = cairo.Context(fg); k = Ctx(c, 0)
    cam(c)
    side = dict(dx=5.0, rgb=(0.78, 0.78, 0.78), back=2.0)       # the doorway's rim, brighter than v2 (#A0 -> #C8)
    m5.PROP_V2[0] = True
    old_h = U.HANDLE_V5B[0]; U.HANDLE_V5B[0] = True
    import on5_hands
    if on5_hands.ACTIVE[0]:
        on5_hands.setup()
    hands_v4.enable(phone="v4c", handle="v5b")
    u = {"1.2a": 0.4, "1.2b": 0.8, "1.2c": 1.1}.get(name)
    try:
      on5_hands.SOFIA_HANDS[0] = ("quiet", None) if name == "1.1" else ("quiet", "quiet")   # 1.1: her phone's grip is that hand
      with on5_hands.scope("beat 01 " + name):
        if name == "1.1":
            box = []

            def ag():
                if SWORD11[0] == "cane":                          # 7 Dec (Tomas): the umbrella as a cane, tip down, as she
                    o = m5.agent(k, XM, FLOOR_M, sm, "a_poise2", "keen", (1, 0.1), brolly="shut")   # held it in 0.0b
                    box.append(o)
                    return o
                m5.CHIN[0] = 8.0
                try:
                    o = m5._call(k, XM, FLOOR_M, sm, "a_sword", "keen", (1, 0.1), 70, 0.0, 0.0, False, "off")
                finally:
                    m5.CHIN[0] = 0.0
                rx, ry = o["hands"][1]
                if SWORD11[0]:                                    # 7 Dec (4 cold viewers: "pliers, a grabber"): the shut
                    rot, us = SWORD11[0]                          # umbrella bigger, the duck up above her fist, its
                    c.save(); c.translate(rx, ry); c.rotate(rot)                       # canopy's folds toward Sofia
                    U.furled(k, 0, 0, 0.0, sm * us); m5._grip_on(k, 0, 0, 0.0)
                    c.restore()
                else:
                    c.save(); c.translate(rx, ry); c.rotate(0.42); c.scale(1, -1)      # the duck under her fist, a pommel; aimed at her back
                    U.furled(k, 0, 0, 0.0, sm); m5._grip_on(k, 0, 0, 0.0)
                    c.restore()
                box.append(o)
                return o
            m5.rim_light(k, ag, **side)
            mom_key(c, box[0]["head"], sm)
            o = n2.sofia(k, XS, FLOOR_S, ss, "n_walk", face="sideeye", umbrella_=False, look=(-1, 0.0))
            (lx, ly), (prx, pry) = o["hands"]
            c.push_group(); lit_phone(k, prx, pry, ss); ph = c.pop_group()
            c.set_source(ph); c.paint_with_alpha(1.0)
            c.save(); c.set_source_rgba(0, 0, 0, 0.40)                           # the phone -40 %: its glow and screen
            c.mask(ph); c.restore()
        elif u is not None:
            box = []

            def ag():
                if SWORD11[0] == "cane":                          # 7 Dec (Tomas): the umbrella as a cane, tip down, as she
                    o = m5.agent(k, XM, FLOOR_M, sm, "a_poise2", "keen", (1, 0.1), brolly="shut")   # held it in 0.0b
                    box.append(o)
                    return o
                m5.CHIN[0] = 8.0
                try:
                    o = m5._call(k, XM, FLOOR_M, sm, "a_show", "keen", (1, 0), 70, 0.0, 0.0, False, "off")
                finally:
                    m5.CHIN[0] = 0.0
                box.append(o)
                return o
            m5.rim_light(k, ag, **side)
            mom_key(c, box[0]["head"], sm)
            rx, ry = box[0]["hands"][1]
            U.open_three(k, rx, ry, sm * 1.25, u, stage=1)                         # toward us; the switch happens behind it
            n2.sofia(k, XS, FLOOR_S, ss, "n_walk", face="surprised", umbrella_=False,
                     look=(-1, -0.7))
        elif name in ("1.2d", "1.2e"):
            box = []

            def gr():
                o = m5.granny(k, XM + 20, FLOOR_M, sm, "g_brolly", brolly=None, rows=4, lean=16.0, stoop=0.86)
                lx, ly = o["hands"][0]
                c.save(); c.translate(lx, ly); c.rotate(-math.pi / 2 + 0.16)
                U.open_side(k, 0, 0, 0.0, sm * 1.25); m5._grip_on(k, 0, 0, 0.0)
                c.restore()
                box.append(o)
                return o
            m5.rim_light(k, gr, **side)
            mom_key(c, box[0]["head"], sm, 0.38)
            rx, ry = box[0]["hands"][1]
            yarn_ball(k, XM + 70, FLOOR_M, sm, (rx - 16 * sm, ry + 20 * sm))
            if name == "1.2d":                     # script v6: she knows that face; she leans in, about to name her
                n2.sofia(k, XS - 14, FLOOR_S, ss, "n_walk", face="curious", umbrella_=False, look=(-1, 0.6), lean=-0.10)
            else:                                  # "Just a granny, dear." -- the slow blink: she lets it go
                n2.sofia(k, XS, FLOOR_S, ss, "n_walk", face="closed", umbrella_=False, look=(-1, 0.6))
    finally:
        hands_v4.disable()
        m5.PROP_V2[0] = False
        U.HANDLE_V5B[0] = old_h
    grey_layer(fg, CHAR_G)
    c = cairo.Context(bg); c.set_source_surface(fg, 0, 0); c.paint()
    c.scale(scale, scale)
    rain(c, seed={"1.1": 5, "1.2a": 6, "1.2b": 6, "1.2c": 6, "1.2d": 7, "1.2e": 7}[name])
    bg.write_to_png(out)


def _shot_v1(name, out, scale=2):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * scale, H * scale); c = cairo.Context(surf); k = Ctx(c, 0)
    c.scale(scale, scale)
    set_(c)
    m5.PROP_V2[0] = True
    import on5_hands
    if on5_hands.ACTIVE[0]:
        on5_hands.setup()
    hands_v4.enable(phone="v4c", handle="v5b")
    try:
      with on5_hands.scope("beat 01 " + name):
        if name == "1.1":
            m5.rim_light(k, lambda: m5.agent(k, 110, FLOOR_M, S_MOM, "a_sword", look=(1, 0), brolly="shut"))
            o = n2.sofia(k, 375, FLOOR_S, S_SOF, "n_walk", umbrella_=False, look=(-1, 0.1))
            (lx, ly), (rx, ry) = o["hands"]
            lit_phone(k, rx, ry, S_SOF)
        elif name == "1.2a":
            m5.rim_light(k, lambda: pop(k, 110, FLOOR_M, S_MOM))
            n2.sofia(k, 400, FLOOR_S, S_SOF, "n_walk", face="interested", umbrella_=False, look=(-1, -0.4))
        elif name == "1.2b":
            m5.rim_light(k, lambda: m5.granny(k, 140, FLOOR_M, S_MOM, "g_brolly", brolly="open", rows=4))
            n2.sofia(k, 390, FLOOR_S, S_SOF, "n_walk", umbrella_=False, look=(-1, 0.3))
        rain(c, seed={"1.1": 5, "1.2a": 6, "1.2b": 7}[name])
    finally:
        hands_v4.disable()
        m5.PROP_V2[0] = False
    eo.accent_pass(surf, m5.ACCENTS)
    surf.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    v = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    if v in (3, 4):                                    # v4 = v3 with the canon's hands (on5_hands, 29 Nov)
        if v == 4:
            import on5_hands
            on5_hands.ACTIVE[0] = True
        for n in ("1.1", "1.2a", "1.2b", "1.2c", "1.2d", "1.2e"):
            shot3(n, "%s/on5_board_%s_v%d.png" % (d, n, v))
        print("ok")
        sys.exit()
    for n in ("1.1", "1.2a", "1.2b"):
        shot(n, "%s/on5_board_%s%s.png" % (d, n, "" if v == 1 else "_v2"), v=v)
    print("ok")
