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


OCHRE = (0.80, 0.62, 0.22)            # v2: an industrial ochre, not a toy's yellow
ROPE2 = (0.60, 0.51, 0.40)
BEARD2 = (0.27, 0.24, 0.22)           # charcoal-brown, nearly one tone
STREAK = (0.46, 0.45, 0.44)
V1 = [False]                          # the sheet's "what changed" panel draws dlx v1 with this on


def _deadpan(orig):
    """This film's three faces (third review, 9 Dec: 'the absurdity is in the situation, not in his performance'):
    dlx_flat (routine: upper lids a little down, a level mouth), dlx_stare (KEVIN: the same eyes wide open at their
    normal size, small pupils, nothing else moves), dlx_after (lids half down, a level mouth, no rings), dlx_blink."""
    skin = kit.PEOPLE["RUSH"]["skin"]

    def face_draw(k, x, y, face, look, glasses=False, seed=0):
        if not face.startswith("dlx_"):
            return orig(k, x, y, face, look, glasses=glasses, seed=seed)
        c = k.c
        lid = {"dlx_flat": 0.22, "dlx_stare": 0.0, "dlx_after": 0.50, "dlx_blink": 1.0}[face]
        pup = 3.4 if face == "dlx_stare" else 4.3
        for sx in (-17, 17):
            if lid < 1.0:
                ellipse(k, sx, y, 10, 10, (1, 1, 1), seed + sx, shadow=False, lw=2)
                ellipse(k, sx + look[0] * 4, y + (2.5 if lid > 0.4 else 0) + look[1] * 3, pup, pup, INK, seed + sx + 1,
                        shadow=False, outline=False)
            if lid > 0:
                yl = y - 11 + 22 * lid
                c.save(); c.new_path(); c.arc(sx, y, 11.2, 0, 2 * math.pi); c.clip()
                c.set_source_rgb(*skin); c.rectangle(sx - 12, y - 12, 24, yl - (y - 12)); c.fill(); c.restore()
                c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
                w = math.sqrt(max(0.0, 11.0 ** 2 - (yl - y) ** 2)) if lid < 1.0 else 10
                c.move_to(sx - w, yl if lid < 1.0 else y + 1); c.line_to(sx + w, yl if lid < 1.0 else y + 1); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(3.5); c.set_line_cap(1)
        c.move_to(-28, y - 21); c.line_to(-8, y - 22); c.stroke()         # his asymmetric brows, level and high:
        c.move_to(8, y - 25); c.line_to(28, y - 23); c.stroke()           # low brows over lowered lids read as anger
        if face == "dlx_after":                                            # one short line under each eye: tired
            c.set_line_width(1.8)
            for sx in (-17, 17):
                c.move_to(sx - 8, y + 13); c.line_to(sx + 7, y + 14); c.stroke()
        c.set_line_width(4); c.move_to(-11, y + 28); c.line_to(11, y + 28); c.stroke()   # the mouth: level, always
    return face_draw


def helmet(k, hx, hy, s, lamp=1.0):
    """v10's hard hat in ochre, the lamp a small lens in a dark housing (it read as a cartoon eye)."""
    dome = [(hx + math.cos(math.pi + i / 16 * math.pi) * 60 * s, hy - 24 * s + math.sin(math.pi + i / 16 * math.pi) * 54 * s)
            for i in range(17)]
    cut(k, dome, OCHRE, lw=2.5)
    rect(k, hx - 70 * s, hy - 32 * s, 140 * s, 12 * s, OCHRE, 611)
    lx, ly = hx, hy - 60 * s
    rect(k, lx - 12 * s, ly - 10 * s, 24 * s, 20 * s, (0.20, 0.20, 0.22), 616, shadow=False, lw=1.8)
    ellipse(k, lx, ly, 7 * s, 7 * s, (1, 0.97, 0.78) if lamp > 0 else (0.45, 0.45, 0.42), 612, shadow=False, lw=1.5)
    if s >= 0.5:
        import brand
        brand.mark(k.c, hx + 26 * s, hy - 50 * s, 15 * s, zzz=False)
    return lx, ly


def rope2(k, x, top, s):
    """v10's rope, muted, the coil a little irregular (it read as an ornament)."""
    c = k.c
    for col, wdt in ((INK, 8.5 * s), (ROPE2, 5.5 * s)):
        c.set_source_rgb(*col); c.set_line_width(wdt); c.set_line_cap(1)
        c.move_to(x - 30 * s, top + 4 * s); c.line_to(x - 40 * s, top + 96 * s); c.stroke()
    for dx, dy, r, sq, rot in ((-48, 116, 19, 1.22, 0.10), (-41, 124, 17, 1.05, -0.25), (-45, 121, 21, 1.12, 0.32)):
        c.save(); c.translate(x + dx * s, top + dy * s); c.rotate(rot); c.scale(0.8, sq)
        c.arc(0, 0, r * s, 0, 2 * math.pi)
        c.set_source_rgb(*INK); c.set_line_width(8.5 * s); c.stroke_preserve()
        c.set_source_rgb(*ROPE2); c.set_line_width(5.5 * s); c.stroke()
        c.restore()


def beard2(k, hx, hy, s):
    """To the chest (B): narrower and straighter than v10's, an uneven end, nearly one tone, two faint streaks."""
    bot = hy + 188 * s
    pts = [(hx - 45 * s, hy + 12 * s), (hx - 27 * s, hy + 42 * s), (hx + 27 * s, hy + 42 * s), (hx + 45 * s, hy + 12 * s),
           (hx + 40 * s, hy + 80 * s), (hx + 37 * s, hy + 106 * s), (hx + 42 * s, hy + 116 * s), (hx + 33 * s, hy + 134 * s),
           (hx + 36 * s, hy + 146 * s), (hx + 27 * s, bot - 22 * s), (hx + 17 * s, bot - 4 * s), (hx + 9 * s, bot - 19 * s),
           (hx - 2 * s, bot + 5 * s), (hx - 11 * s, bot - 12 * s), (hx - 21 * s, bot - 3 * s), (hx - 30 * s, bot - 30 * s),
           (hx - 37 * s, hy + 140 * s), (hx - 33 * s, hy + 128 * s), (hx - 42 * s, hy + 112 * s), (hx - 38 * s, hy + 98 * s),
           (hx - 40 * s, hy + 80 * s)]                                    # review 9 Dec: strands at the sides, not a cloth's edge
    cut(k, pts, BEARD2, lw=2.5)
    c = k.c
    c.set_source_rgb(*STREAK); c.set_line_width(2.0 * s); c.set_line_cap(1)
    c.move_to(hx - 10 * s, hy + 62 * s); c.line_to(hx - 8 * s, bot - 44 * s); c.stroke()
    c.move_to(hx + 13 * s, hy + 74 * s); c.line_to(hx + 10 * s, bot - 58 * s); c.stroke()
    c.move_to(hx - 24 * s, hy + 90 * s); c.line_to(hx - 21 * s, bot - 70 * s); c.stroke()
    c.move_to(hx + 26 * s, hy + 96 * s); c.line_to(hx + 22 * s, bot - 40 * s); c.stroke()
    ellipse(k, hx, hy + 31 * s, 14 * s, 7 * s, kit.PEOPLE["RUSH"]["skin"], 613, shadow=False, lw=1.5)
    c.set_source_rgb(*INK); c.set_line_width(2.6 * s)
    c.move_to(hx - 8 * s, hy + 31 * s); c.line_to(hx + 8 * s, hy + 31 * s); c.stroke()


def rush_x(k, x, feet, s=1.0, pose="stand", face="dlx_flat", look=(0, 0), seed=600, helmet=True, rope=True, beard=0.0,
           lamp=1.0, sweat=False, hat_lag=(0.0, 0.0)):
    """The expedition look. face: dlx_flat / dlx_stare / dlx_after / dlx_blink (or any RUSH v3 face). beard: 0 or 1."""
    hat = globals()["helmet"]
    rv.NO_LOCK[0] = bool(helmet)
    keep = kit.face_draw
    kit.face_draw = _deadpan(keep)
    try:
        o = rv.rush(k, x, feet, s, pose, face, look=look, seed=seed, sweat=sweat)
    finally:
        rv.NO_LOCK[0] = False
        kit.face_draw = keep
    hx, hy = x, feet + HY * s
    _in_lean(k, x, feet)
    if V1[0]:
        if rope:
            dk.rope(k, x, feet + BT * s, s)
        if beard:
            globals()["beard"](k, hx, hy, s, 0.6)
        if helmet:
            dk.helmet(k, hx, hy, s, lamp=lamp)
    else:
        if rope:
            rope2(k, x, feet + BT * s, s)
        if beard:
            beard2(k, hx, hy, s)
        if helmet:                                                        # hat_lag: the hat a pixel or two behind the head
            hat(k, hx + hat_lag[0], hy + hat_lag[1], s, lamp)
    k.c.restore()
    return o


def helmet_back(k, hx, hy, s):
    """The same hard hat from behind: the dome, the brim, the adjuster; no lamp, no mark."""
    dome = [(hx + math.cos(math.pi + i / 16 * math.pi) * 60 * s, hy - 24 * s + math.sin(math.pi + i / 16 * math.pi) * 54 * s)
            for i in range(17)]
    cut(k, dome, OCHRE, lw=2.5)
    rect(k, hx - 64 * s, hy - 32 * s, 128 * s, 11 * s, OCHRE, 611)
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(1.6 * s)
    c.move_to(hx, hy - 76 * s); c.line_to(hx, hy - 34 * s); c.stroke()                 # the ridge
    rect(k, hx - 9 * s, hy - 22 * s, 18 * s, 9 * s, (0.2, 0.2, 0.22), 615, shadow=False, lw=1.3)   # the adjuster


def rush_x_back(k, x, feet, s=1.0, arms=None, rope=True, **kw):
    o = rb.rush_back(k, x, feet, s, arms=arms, **kw)
    _in_lean(k, x, feet, -1)
    if rope:                                                             # from behind the coil is on the screen-right
        k.c.save(); k.c.translate(x, 0); k.c.scale(-1, 1); k.c.translate(-x, 0)
        rope2(k, x, feet + BT * s, s); k.c.restore()
    helmet_back(k, x, feet + HY * s, s)
    k.c.restore()
    return o


def sheet(out):
    import pt_canon_sheets as ls
    import kevin_v3
    t, wrap, box, clip, GREY = ls.t, ls.wrap, ls.box, ls.clip, ls.GREY
    surf, c, k = ls.base("RUSH", "Downloads Expedition look · an ordinary working day · dlx v2")
    DARK = (0.11, 0.11, 0.13)
    with canon_hands.people():
        box(c, 20, 76, 250, 470, fill=(0.24, 0.30, 0.37))
        clip(c, 20, 76, 250, 470); rush_x(k, 148, 528, 1.14, "stand", "dlx_flat", seed=601); c.restore()
        t(c, "FRONT · EXPEDITION", 28, 540, 8.5, bold=True, col=(1, 1, 1))
        t(c, "BEFORE → IN → AFTER: the same stance (same scale, with KEVIN)", 290, 92, 10, bold=True)
        box(c, 290, 100, 440, 250)
        clip(c, 290, 100, 440, 250)
        rv.rush(k, 350, 336, 0.60, "stand", "neutral")
        rush_x(k, 450, 336, 0.60, "stand", "dlx_flat")
        rush_x(k, 550, 336, 0.60, "stand", "dlx_after", beard=1, lamp=0.0)
        kevin_v3.kevin(k, 660, 336, 0.58, "stand")
        c.restore()
        for lbl, xx in (("office (v3)", 322), ("expedition", 424), ("after", 534), ("KEVIN v3", 636)):
            t(c, lbl, xx, 345, 8.5, col=GREY)
        t(c, "FACES: almost no difference (that is the joke)", 750, 92, 10, bold=True)
        faces = (("routine", "dlx_flat", 0, 1.0), ("KEVIN: a silent stare", "dlx_stare", 0, 1.0),
                 ("after", "dlx_after", 1, 0.0), ("the one blink", "dlx_blink", 1, 0.0))
        for i, (lbl, f, bd, lp) in enumerate(faces):
            x, y = 750 + i * 108, 100
            box(c, x, y, 103, 150, lbl)
            clip(c, x, y, 103, 136); rush_x(k, x + 52, y + 300, 0.78, "stand", f, seed=610 + i, beard=bd, lamp=lp, rope=False); c.restore()
        t(c, "WHAT CHANGED (dlx v1 → v2)", 750, 268, 10, bold=True)
        box(c, 750, 276, 426, 190)
        clip(c, 750, 276, 426, 190)
        V1[0] = True
        rush_x(k, 800, 458, 0.50, "stand", "shock", seed=640); rush_x(k, 900, 458, 0.50, "stand", "hollow", seed=641, beard=1, lamp=0.0)
        V1[0] = False
        rush_x(k, 1026, 458, 0.50, "stand", "dlx_stare", seed=642); rush_x(k, 1126, 458, 0.50, "stand", "dlx_after", seed=643, beard=1, lamp=0.0)
        c.restore()
        t(c, "v1: shock, a toy hat, a wizard", 756, 290, 8.5, col=GREY); t(c, "v2: a stare, ochre, beard B", 986, 290, 8.5, col=GREY)
        t(c, "POSES FOR THE LOOP: nobody acts", 290, 380, 10, bold=True)
        cells = ["frame 0 · the door", "abseil · serious", "KEVIN · stare", "takes FINAL (27)", "back · \"Got it.\"", "gets (28) · a blink"]
        for i, lbl in enumerate(cells):
            x, y = 290 + i * 76, 388
            dark = i in (1, 2, 3)
            box(c, x, y, 72, 200, None, fill=DARK if dark else (1, 1, 1))
            t(c, lbl, x + 3, y + 194, 6.4, col=(0.8, 0.8, 0.8) if dark else GREY)
            clip(c, x, y, 72, 186)
            fx, fy, sc = x + 36, y + 178, 0.33
            if i == 0:
                rush_x_back(k, fx, fy, sc)
            elif i == 1:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 6, fy - 22, sc, "hold_up", "dlx_flat", look=(0, 1), seed=650, rope=False)
                hx_, hy_ = o["hands"][1]
                for col, lw in ((INK, 4.2), (ROPE2, 2.6)):
                    c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(hx_, y); c.line_to(hx_, fy + 8); c.stroke()
            elif i == 2:
                rush_x(k, fx, fy, sc, "stand", "dlx_stare", look=(1, 0.4), seed=655)
            elif i == 3:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 20, fy, sc, "reach_r", "dlx_flat", look=(1, 0.3), seed=651)
                hx_, hy_ = o["hands"][1]
                file_sheet(k, hx_ + 8, hy_, 26, 20, "", 97, rot=0.2); text(k, "(27)", hx_ + 8, hy_ + 1, 6.5, INK)
            elif i == 4:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 8, fy, sc, "click", "dlx_after", seed=652, beard=1, lamp=0.0)
                hx_, hy_ = o["hands"][1]
                file_sheet(k, hx_ + 4, hy_ - 2, 30, 22, "", 98, rot=-0.08); text(k, "(27)", hx_ + 4, hy_ - 1, 7, INK)
            else:
                with canon_hands.people(right="fist"):
                    o = rush_x(k, fx - 8, fy, sc, "click", "dlx_blink", seed=653, beard=1, lamp=0.0)
                hx_, hy_ = o["hands"][1]
                file_sheet(k, hx_ + 4, hy_ - 2, 34, 22, "", 99, rot=-0.08); text(k, "(28)", hx_ + 4, hy_ - 1, 7, INK)
            c.restore()
        t(c, "FROM BEHIND · frame 0", 20, 580, 10, bold=True)
        box(c, 20, 588, 250, 176)
        clip(c, 20, 588, 250, 176)
        rush_x_back(k, 86, 758, 0.50); rush_x(k, 192, 758, 0.50, "stand", "dlx_flat")
        c.restore()
        t(c, "PHONE SIZE", 750, 482, 10, bold=True)
        box(c, 750, 490, 426, 98)
        rush_x_back(k, 810, 580, 0.22); rush_x(k, 910, 580, 0.22, "stand", "dlx_flat")
        rush_x(k, 1010, 580, 0.22, "stand", "dlx_stare"); rush_x(k, 1110, 580, 0.22, "stand", "dlx_after", beard=1, lamp=0.0)
    t(c, "COLOURS (added to RUSH v3)", 290, 612, 10, bold=True)
    for i, (nm, col) in enumerate((("hard hat", OCHRE), ("lamp", (1, 0.97, 0.78)), ("housing", (0.20, 0.20, 0.22)), ("rope", ROPE2), ("beard", BEARD2), ("streaks", STREAK))):
        x = 290 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 620, 58, 30); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 620, 58, 30); c.stroke()
        t(c, nm, x, 664, 8.5, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 676, 7.5, col=GREY)
    wrap(c, "THE LOOK — RUSH v3 unchanged underneath (proportions, shirt, crooked tie, pens, badge, trousers, the 5° "
            "lean). Added for this film: an ochre hard hat with a small lamp in a dark housing and the mini mark (his "
            "cowlick is under it), a muted rope coiled over his left shoulder, and the beard he comes out with: to the "
            "chest, straight, uneven at the end, nearly one tone.", 290, 704, 9.5, 420)
    wrap(c, "RULES — The absurdity is in the situation, not in his performance. He takes all of it completely "
            "seriously: the same stance before and after, the mouth level throughout, the eyes at their normal size "
            "(upper lids a little down; wide open once, at KEVIN; half down after). No shock, no celebration, no "
            "sweat; one blink when the next version arrives. The beard starts under the mouth. From behind he is the "
            "hard hat, the shirt's yoke and the rope: frame 0 and the last frame are this drawing.", 750, 612, 9.5, 420)
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "uptimez-rush-dlx-v2-sheet.png")
