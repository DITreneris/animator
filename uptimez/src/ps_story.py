"""PICK A SIDE v10 stills (Tomas 28 Dec 13:14 "what does it mean", 13:21 his review of the first fix). install() before ps_life.
1.3: Don stands in FRONT of the three, on the same floor, his legs seen, the blind short; they stare, lean in together, he
     looks up at them: "Who invited you?"; Pam sips.
2.1b: the robot carries a card, its blank side to us, and tucks it behind the throne. 2.2: Don sees the price, wants it, turns
     the throne, points at himself with both thumbs: OWNER: INVESTOR behind him. One eye opens; the smile goes.
All shots: Don on two legs with shoes (don_v4's own "cuffs"), the card bigger, INVESTOR red."""
import math, os
import cairo
LINE_13 = "Who invited you?"
CAM_13 = (432, 739, 1.95)
DON_13 = (0.485, 0.945, 1.12)                                 # 1.3: x, feet (parts of the frame), how much nearer than the set
LEAN_13, HOLD_13, UP_13, SIP_13 = (0.40, 0.55), 8, (0.70, 0.95), 2.25
SIP_A = 0.88
HALF_21, ROB_X = (-60, -72), 72
T22 = dict(see=.40, want=.85, push=1.30, turn=(1.38, 1.72), me=1.80, eye=2.55, fall=2.72, end=3.05)
CARD_S = 1.32
OWN_FACES = [True]                                           # his faces are the canon's (ps_don_faces): no eye drawn over them


def card(k, x, y, s=1.0, ang=-0.04, blank=False):
    """the robot's card: OWNER: black, INVESTOR red and as wide as the card; blank = its back"""
    from kit import rect
    c = k.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); rect(k, -44, -29, 88, 58, (0.99, 0.99, 0.97), 4970, shadow=False, lw=1.8)
    if not blank:
        for word, size, yy, col in (("OWNER:", 13, -7, (.08, .10, .14)), ("INVESTOR", 17.5, 17, (.80, .06, .08))):
            c.select_font_face("Inter Black", 0, 1); c.set_font_size(size); e = c.text_extents(word); q = min(1, 80 / e.x_advance); c.set_font_size(size * q); e = c.text_extents(word)
            c.set_source_rgb(*col); c.move_to(-e.x_advance / 2, yy); c.show_text(word)
    rect(k, -9, -36, 18, 11, (0.55, 0.58, 0.62), 4971, shadow=False, lw=1.4); c.restore()


def cut_clasp():
    """his two hands one over the other: Don's library, sheet D, row 1 cell 2"""
    import cv2, numpy as np, ps_don_canon as DC
    DC.paint(os.path.join("..", "don_gemini", "library_v1", "don_library_D_basic.png"), (214, 268, 444, 500), "don_cclasp.png", 0.45, 1.7, 2.0, 160)


def install():
    import ps_cast_canon as CC, ps_scenes as ps, ps_film as pf, ps_gem_hands as PG, don_ps as dp, don_v4 as dv, acts_ob as ac, bb_life, kit
    ps.sp.FROM[0] = "DON'S"; ps.sp.ss.SHOE_PAIR[0] = True; pss = ps.pss; e = pf.ease; shot0 = pf.shot_at; d0 = dv.don; dv.don = lambda *a, **kw: d0(*a, **dict(kw, legs="cuffs"))
    pf.TIMING["1.3"]["line"] = pf.TIMING["1.3"]["line"].replace("This meeting does not exist.", LINE_13)
    pss.robot_card = lambda k, x, y, s=1.0, ang=-0.04: card(k, x, y, s * CARD_S * .92, ang)

    # --- 1.3
    def s13(t):
        u = e((t - LEAN_13[0]) / (LEAN_13[1] - LEAN_13[0])); sip = e((t - SIP_13) / .25)

        def cast(k):
            h = {}; c = k.c; f = ps.F

            def lean(n, x, y, deg, fn):
                a = math.radians(deg * u); q = 1 + (.12 if n == "mom" else .05) * u; c.save(); c.translate(x, y); c.rotate(a); c.scale(q, q); c.translate(-x, -y)
                try:
                    _, v = fn()
                finally:
                    c.restore()
                dx, dy = (v[0] - x) * q, (v[1] - y) * q; h[n] = (x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), v[2] * q)
            CC.SIP[0] = SIP_A * sip
            lean("mom", 428, f + 8, 0, lambda: ps.mom(k, (428, f + 8 + 6 * u), "folded", "stern", (-.45, 1)))
            lean("sofia", 529, f + 26, -8, lambda: ps.sofia(k, (529, f + 26), "stand", "eyebrow", (-1, .7)))
            lean("pam", 336, f + 24, 8, lambda: ps.pam(k, (336, f + 24), "cup_mid", "quiet" if sip > .3 else "doubt", (.9, .7)))
            CC.SIP[0] = 0.0
            return h

        def fg(k):
            x, y, z = DON_13[0] * 540, DON_13[1] * 960, DON_13[2] * CAM_13[2]; c = k.c; c.save(); c.translate(x, y); c.scale(z, z); v = e((t - UP_13[0]) / (UP_13[1] - UP_13[0]))
            try:
                o, hd = ps.don(k, (0, 0), "stand", "neutral", (.15 * v, -1.0 * v)); hx, hy = o["head"][:2]; s = ps.SC["don"]
                c.save(); c.translate(hx, hy - 70 * s); c.rotate(.05 * math.cos(t * 9) * math.exp(-t * 2.2)); c.translate(-hx, -hy + 70 * s)
                b = hy + 150 * s; c.save(); c.rectangle(hx - 200, hy - 200, 400, b - hy + 200); c.clip(); dp.blind_over(k, (hx, hy), s); c.restore()     # the blind, a third shorter
                kit.cut(k, [(hx - 77 * s, b - 5 * s), (hx + 77 * s, b - 7 * s), (hx + 76 * s, b + 5 * s), (hx - 76 * s, b + 6 * s)], (.70, .69, .64), shadow=False, lw=2); c.restore()
            finally:
                c.restore()
            return {"don": (x + hd[0] * z, y + hd[1] * z, hd[2] * z)}
        return dict(ps.S("1.3", CAM_13, dict(pf.BOARD["1.3"]["room"], mark=False), cast), fg=fg)

    # --- 2.1b
    def s21b(t):
        b = pf.BOARD["2.1b"]; x0, f = ps.at("rob_throne"); q = 1.3 * ps.SC["robot"]
        dx = ROB_X + 18 * (1 - e((t - .4) / .08)) + 20 * (1 - e(t / .2)) if t < .55 else ROB_X + 60 * e((t - .58) / .22)
        go = (e((t - .2) / .1) * .5 + e((t - .4) / .08) * .5) if t < .55 else 1 - e((t - .57) / .12)

        def cast(k):
            c = k.c; w = min(1, 2 * go); arm = HALF_21 if go <= .5 else tuple(m + (n - m) * (2 * go - 1) for m, n in zip(HALF_21, (-88, -10)))
            tilt = .06 if t < .2 else -.05; dry = pf.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4)), 0)
            hx, hy = ps.robot(dry, (x0 + dx, f), arms=(arm, (-8, 0)), tilt=tilt, visor=None)[0]["hands"][0]
            if t < .5:                                       # the card first, his claw closed over its lower edge
                card(k, hx + 6 - 16 * w, hy - 30, q, -.12, blank=True)
            o, h = ps.robot(k, (x0 + dx, f), arms=(arm, (-8, 0)), tilt=tilt, visor=None)
            if go > 0:                                       # the throne over the claw and the card
                X, F_, s = pss.THRONE; c.save(); c.new_path(); c.rectangle(X - 300, 0, 300 + 93 * s, 2000); c.clip(); pss.throne(k); c.restore()
            return {"robot": h}
        return ps.S("2.1b", b["cam"], b["room"], cast)

    # --- 2.2
    thr0 = pss.throne

    def throne(k, spun=False, card=False):                    # the turn: only the seat and the back; the wheels stay
        if pss.SPIN[0] is None:
            return thr0(k, spun, card)
        x, feet, s = pss.THRONE; c = k.c; y = feet - 92 * s; u = pss.SPIN[0]; pss.SPIN[0] = None
        c.save(); c.rectangle(x - 400, y, 800, 400); c.clip(); pss.dp.ceo_chair(k, x, feet, s); c.restore(); pss.SPIN[0] = u
        c.save(); c.rectangle(x - 400, y - 900, 800, 900); c.clip()
        try:
            return thr0(k, spun, card)
        finally:
            c.restore()
    pss.throne = throne

    def s22(t):
        b = pf.BOARD["2.2"]; x1, f1 = ps.at("don_throne"); x1 -= 4; a, z = T22["turn"]; walk = e(t / .4)
        pss.SPIN[0] = e((t - a) / (z - a)) if a <= t <= z else None; room = dict(b["room"], spun=t > z); s = ps.SC["don"]

        def cast(k):
            c = k.c; bob = -5 * abs(math.sin(math.pi * t / .2)) if t < .4 else 0.0; at = (x1 - 120 * (1 - walk), f1 + bob); clasp = None
            if t < T22["see"]:
                p, fc, lk = "stand", "neutral", (1, 0)
            elif t < T22["want"]:
                p, fc, lk = "stand", "shock" if t > T22["see"] + .1 else "neutral", (1, -.9)
            elif t < T22["push"]:                            # his palms, one over the other, small quick strokes
                r = math.sin((t - T22["want"]) * 2 * math.pi * 3.75) * 4; cy = -300 + 78 + 118; clasp = r; p, fc, lk = ac._pose(1.0, left=(-15, cy - 16 + r), right=(15, cy - 16 - r)), "grin", (1, -.7)
            elif t < T22["me"]:
                p, fc, lk = "push", "grin", (1, -.2)
            elif t < T22["fall"]:
                p, fc, lk = "vest", "smug", (-1, .3)
            else:
                p, fc, lk = "vest", "crushed" if t > T22["fall"] + .12 else "neutral", (1, 0)
            o, h = ps.don(k, at, p, fc, lk); hx, hy = o["head"][:2]
            if clasp is not None:
                PG.paste(c, os.path.join(PG.OUT, "don_cclasp.png"), hx + 1 * s, hy + 151 * s + clasp * .5 * s, s / 3.59 * 3 / 8, 0, (28 * 8, 27 * 8))
            if T22["eye"] <= t < T22["fall"] and not OWN_FACES[0]:                 # one eye opens, to the card behind him
                ex, ey, r = hx + 17 * s, hy + 4 * s, 11.5 * s; c.new_path(); c.arc(ex, ey, r + 2.6 * s, 0, 7); c.set_source_rgb(*kit.PEOPLE["DON"]["skin"]); c.fill()
                c.arc(ex, ey, r, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.6 * s); c.stroke(); c.arc(ex + 5 * s, ey, 5 * s, 0, 7); c.fill()
            return {"don": h}
        return ps.S("2.2", b["cam"], room, cast)
    pf.SHOT_FN.update({"1.3": s13, "2.1b": s21b, "2.2": s22}); pf.DUR["2.2"] = T22["end"]; pf.SPIN_22 = T22["turn"]
    tag0 = pss.price_tag; pss.price_tag = lambda k, *a, **kw: None if PG.SID[0] == "1.3" else tag0(k, *a, **kw)

    def shot_at(sid, t):
        sh = shot0(sid, t)
        return dict(sh, cam=CAM_13) if sid == "1.3" else sh
    pf.shot_at = shot_at


if __name__ == "__main__":
    cut_clasp()
