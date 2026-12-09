"""RUSH's expedition look for the Downloads Expedition loop (9 Dec 2026): the canon RUSH v3 (rush_v3, rush_back) with
v10's props fitted to him, not a new figure: the hard hat with its lamp and the mini mark (dlx_kit.helmet), the rope
coiled over his left shoulder (dlx_kit.rope), and the beard he comes out with (dlx_kit.beard). Deadpan after the cave:
kit's "hollow" face, no mugging (KEVIN's two reviews: the situation is funny, not the acting).
rush_x(...) front, rush_x_back(...) from behind (frame 0 at the DOWNLOADS door). Sheet: python3 rush_dlx.py OUT.png"""
import math
import sys
import kit
from kit import INK, rect, ellipse, cut, text, file_sheet
import rush_v3 as rv
import rush_back as rb
import dlx_kit as dk
import canon_hands

BT = -300 * kit.PEOPLE["RUSH"]["h"] + 78
HY = BT - 44


def _in_lean(k, x, feet, sign=1):
    c = k.c
    c.save(); c.translate(x, feet); c.rotate(math.radians(sign * rv.LEAN)); c.translate(-x, -feet)


def beard(k, hx, hy, s, length):
    """dlx_kit.beard with a deadpan mouth: a patch of skin and a flat line where v10 had an open red hole (a spoken
    mouth is drawn over the patch by the film's lips)."""
    keep = dk.ellipse
    dk.ellipse = lambda *a, **kw: None                                  # its last call is the red mouth
    try:
        dk.beard(k, hx, hy, s, length)
    finally:
        dk.ellipse = keep
    ellipse(k, hx, hy + 31 * s, 15 * s, 7.5 * s, kit.PEOPLE["RUSH"]["skin"], 613, shadow=False, lw=1.5)
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(2.6 * s); c.set_line_cap(1)
    c.move_to(hx - 8 * s, hy + 31 * s); c.line_to(hx + 8 * s, hy + 31.5 * s); c.stroke()


def rush_x(k, x, feet, s=1.0, pose="stand", face="neutral", look=(0, 0), seed=600, helmet=True, rope=True, beard=0.0,
           lamp=1.0, sweat=None):
    """beard 0 = none, 0.3 = to the collar, 0.6 = to the chest, 1.0 = v10's, to the belt."""
    rv.NO_LOCK[0] = bool(helmet)
    try:
        o = rv.rush(k, x, feet, s, pose, face, look=look, seed=seed, sweat=sweat)
    finally:
        rv.NO_LOCK[0] = False
    hx, hy = x, feet + HY * s
    _in_lean(k, x, feet)
    if rope:
        dk.rope(k, x, feet + BT * s, s)
    if beard:
        globals()['beard'](k, hx, hy, s, beard)
    if helmet:
        dk.helmet(k, hx, hy, s, lamp=lamp)
    k.c.restore()
    return o


def helmet_back(k, hx, hy, s):
    """The same hard hat from behind: the dome, the brim, the adjuster; no lamp, no mark."""
    dome = [(hx + math.cos(math.pi + i / 16 * math.pi) * 60 * s, hy - 24 * s + math.sin(math.pi + i / 16 * math.pi) * 54 * s)
            for i in range(17)]
    cut(k, dome, dk.YELLOW, lw=2.5)
    rect(k, hx - 64 * s, hy - 32 * s, 128 * s, 11 * s, dk.YELLOW, 611)
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(1.6 * s)
    c.move_to(hx, hy - 76 * s); c.line_to(hx, hy - 34 * s); c.stroke()                 # the ridge
    rect(k, hx - 9 * s, hy - 22 * s, 18 * s, 9 * s, (0.2, 0.2, 0.22), 615, shadow=False, lw=1.3)   # the adjuster


def rush_x_back(k, x, feet, s=1.0, arms=None, rope=True, **kw):
    o = rb.rush_back(k, x, feet, s, arms=arms, **kw)
    _in_lean(k, x, feet, -1)
    if rope:                                                             # from behind the coil is on the screen-right
        k.c.save(); k.c.translate(x, 0); k.c.scale(-1, 1); k.c.translate(-x, 0)
        dk.rope(k, x, feet + BT * s, s); k.c.restore()
    helmet_back(k, x, feet + HY * s, s)
    k.c.restore()
    return o


def sheet(out):
    import pt_canon_sheets as ls
    import kevin_v3
    t, wrap, box, clip, GREY, TEAL = ls.t, ls.wrap, ls.box, ls.clip, ls.GREY, ls.TEAL
    surf, c, k = ls.base("RUSH", "Downloads Expedition look · the hard hat, the rope, the beard · dlx v1")
    DARK = (0.11, 0.11, 0.13)
    with canon_hands.people():
        box(c, 20, 76, 250, 470, fill=(0.24, 0.30, 0.37))
        clip(c, 20, 76, 250, 470); rush_x(k, 148, 528, 1.14, "stand", "neutral", seed=601); c.restore()
        t(c, "FRONT · EXPEDITION", 28, 540, 8.5, bold=True, col=(1, 1, 1))
        t(c, "BEFORE → IN → AFTER (same scale, with KEVIN)", 290, 92, 10, bold=True)
        box(c, 290, 100, 440, 250)
        clip(c, 290, 100, 440, 250)
        rv.rush(k, 350, 336, 0.60, "stand", "neutral")
        rush_x(k, 450, 336, 0.60, "stand", "neutral")
        rush_x(k, 550, 336, 0.60, "stand", "hollow", beard=0.6, lamp=0.0)
        kevin_v3.kevin(k, 660, 336, 0.58, "stand")
        c.restore()
        for lbl, xx in (("office (v3)", 322), ("expedition", 424), ("after", 534), ("KEVIN v3", 636)):
            t(c, lbl, xx, 345, 8.5, col=GREY)
        t(c, "FACES", 750, 92, 10, bold=True)
        faces = (("in: neutral", "neutral", 0.0, 1.0), ("the lamp finds KEVIN: shock", "shock", 0.0, 1.0),
                 ("after: hollow", "hollow", 0.6, 0.0))
        for i, (lbl, f, bd, lp) in enumerate(faces):
            x, y = 750 + i * 144, 100
            box(c, x, y, 138, 150, lbl)
            clip(c, x, y, 138, 136); rush_x(k, x + 69, y + 312, 0.86, "stand", f, seed=610 + i, beard=bd, lamp=lp, rope=False); c.restore()
        t(c, "THE BEARD: how long? (pick one)", 750, 268, 10, bold=True)
        for i, (lbl, bd) in enumerate((("A · collar", 0.3), ("B · chest", 0.6), ("C · belt (v10)", 1.0))):
            x, y = 750 + i * 144, 276
            box(c, x, y, 138, 190, lbl)
            clip(c, x, y, 138, 176); rush_x(k, x + 69, y + 172, 0.50, "stand", "hollow", seed=640 + i, beard=bd, lamp=0.0); c.restore()
        t(c, "POSES FOR THE LOOP", 290, 380, 10, bold=True)
        # 1 frame 0: from behind at the door
        cells = ["frame 0 · at the door", "abseil", "pulls FINAL (27)", "\"Got it!\"", "FINAL (28) lands", "\"Downloads.\""]
        for i, lbl in enumerate(cells):
            x, y = 290 + i * 76, 388
            if i >= 3:
                x += 0
            box(c, x, y, 72, 200, None, fill=DARK if i in (1, 2) else (1, 1, 1))
            t(c, lbl, x + 3, y + 194, 6.6, col=(0.8, 0.8, 0.8) if i in (1, 2) else GREY)
            clip(c, x, y, 72, 186)
            fx, fy, sc = x + 36, y + 178, 0.33
            if i == 0:
                rush_x_back(k, fx, fy, sc)
            elif i == 1:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 6, fy - 22, sc, "hold_up", "confused", look=(0, 1), seed=650, rope=False)
                hx_, hy_ = o["hands"][1]
                for col, lw in ((INK, 4.2), (dk.ROPE, 2.6)):                # the rope from above into his fist and on down
                    c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(hx_, y); c.line_to(hx_, fy + 8); c.stroke()
            elif i == 2:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 20, fy, sc, "reach_r", "sure", look=(1, 0.3), seed=651)
                hx_, hy_ = o["hands"][1]
                file_sheet(k, hx_ + 8, hy_, 26, 20, "", 97, rot=0.2); text(k, "(27)", hx_ + 8, hy_ + 1, 6.5, INK)
            elif i == 3:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 12, fy, sc, "hold_up", "hollow", seed=652, beard=0.6, lamp=0.0)
                hx_, hy_ = o["hands"][1]
                file_sheet(k, hx_ - 2, hy_ - 12, 30, 22, "", 98, rot=-0.1); text(k, "(27)", hx_ - 2, hy_ - 11, 7, INK)
            elif i == 4:
                c.save(); c.translate(fx, fy); c.scale(1.08, 0.80); c.translate(-fx, -fy)
                rush_x(k, fx, fy, sc, "stand", "hollow", seed=653, beard=0.6, lamp=0.0)
                c.restore()
                file_sheet(k, fx, fy - 104, 52, 30, "", 99, rot=-0.06); text(k, "FINAL (28)", fx, fy - 103, 7, INK)
            else:
                with canon_hands.people(left="point_t"):
                    rush_x(k, fx + 20, fy, sc, "point_l", "hollow", look=(-1, 0), seed=654, beard=0.6, lamp=0.0)
            c.restore()
        t(c, "FROM BEHIND · frame 0", 20, 580, 10, bold=True)
        box(c, 20, 588, 250, 176)
        clip(c, 20, 588, 250, 176)
        rush_x_back(k, 86, 758, 0.50); rush_x(k, 192, 758, 0.50, "stand", "neutral")
        c.restore()
        t(c, "PHONE SIZE", 750, 482, 10, bold=True)
        box(c, 750, 490, 426, 98)
        rush_x_back(k, 800, 580, 0.22); rush_x(k, 880, 580, 0.22, "stand", "neutral")
        rush_x(k, 960, 580, 0.22, "stand", "hollow", beard=0.3, lamp=0.0); rush_x(k, 1040, 580, 0.22, "stand", "hollow", beard=0.6, lamp=0.0)
        rush_x(k, 1120, 580, 0.22, "stand", "hollow", beard=1.0, lamp=0.0)
    t(c, "COLOURS (added to RUSH v3)", 290, 612, 10, bold=True)
    for i, (nm, col) in enumerate((("hard hat", dk.YELLOW), ("lamp", (1, 1, 0.85)), ("rope", dk.ROPE), ("beard", dk.BEARD), ("streaks", dk.GREY))):
        x = 290 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 620, 58, 30); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 620, 58, 30); c.stroke()
        t(c, nm, x, 664, 8.5, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 676, 7.5, col=GREY)
    wrap(c, "THE LOOK — RUSH v3 unchanged underneath (shirt, crooked tie, pens, badge, trousers, the 5° lean). Added for "
            "this film: the yellow hard hat with a lamp and the mini mark (his cowlick is under it), a rope coiled over "
            "his left shoulder, and the beard he comes out with. The lamp is on inside and dead after.", 290, 704, 9.5, 420)
    wrap(c, "RULES — The beard starts under the mouth: the face is never covered. Before and inside he is himself "
            "(neutral, shock at KEVIN); after, he is hollow and plays nothing: no mugging, no sweat. From behind he is "
            "the hard hat, the yoke of his shirt and the rope: frame 0 and the last frame are this drawing. Props are "
            "v10's (dlx_kit), fitted, not redrawn.", 750, 612, 9.5, 420)
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "uptimez-rush-dlx-v1-sheet.png")
