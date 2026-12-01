"""OFFICE NOIR 5: the square, set v1 (29 Nov; Tomas "imam" on his photo walk of 29 Nov, 17:50-17:55: the cathedral
square's Christmas market, photos 1-2, and the park pavilion with string lights and long shadows, photos 9-10).
Beat 04 (script v6, 4.1-4.3) and the way into the club (5.x): Santa Don busks on a crate in front of the market, Sofia
drops a coin in his hat and walks on to the club's door across the square.
The gag in the set: MID-JANUARY. The market is over: the stalls are shuttered, half the canopy of bulbs is dark, the
big tree is being taken down (a ladder, a gap in its lights, a crate of baubles at its foot). Only Santa Don is still
playing. The club (the pavilion from photo 9, generic: no real building copied) is the one lit thing that is open.
Colour (the photos' warm bulbs against cold blue tree lights) is for the board's grey pass: the bulbs are WARM, never
mom_on5.GOLD (gold is the hoops, the keys and the trumpet only); no real names, signs or logos (the photo's hotel
sign and the market's logo are not drawn).
Zones (world = the screen at z=1, 540x960): A the busking spot (left foreground: the crate, the hat on the stones);
B Sofia's lane (the wide wet paving, left to right, toward the club); C the club's door (right, its pool of light);
D the market and the tree (the back, the January gag). One key light: the floodlight on its mast, top left (photo 1),
its long shadows to the lower right; a second, warm one: the club's door.
Cameras: Q1 the wide (4.1), Q2 the two-shot at the crate (4.2), Q3 low at the hat (4.3), Q4 toward the club's door.
frame(cam, t=0) -> a 540x960 surface (colour). python3 square_on5.py [out]  -> stills, colour and the dream grey.
v2 (29 Nov, the outside review 6/10 triaged, Tomas "tvarkom"; V2[0] = True, v1 draws as before): THE CONTRAST is the
lit club against the dead market. The club: one tall middle door under an awning, a marquee PAM-CAT in bulbs (Noir 4's
the club's word CABARET since Tomas's 29 Nov call: not Noir 4's club; Pam-Cat's act is inside), warm windows with dancers' silhouettes (one with cat's ears), a big pool of light on the
wet stones. The market: the tree has a body (tiers), its bottom third dark; a crate of taken-down baubles by the
ladder; the party's leftovers on the stones (confetti, a ribbon, a crushed cup); irregular wet slabs with long
reflections under every light; the crate a battered tangerine crate; Santa Don's hat on the stones with three
(silver) coins; mist over the market. Kept out (Tomas's calls): snow (it rains), a lavish full tree (it is January),
red doors and gold (the one red is Mom's yarn; gold is the hoops, the keys, the trumpet)."""
import math
import random
import sys
import cairo
from street_on3 import view

NIGHT = (0.04, 0.05, 0.09)
WARM = (1.0, 0.78, 0.38)
WARM_HI = (1.0, 0.92, 0.70)
COLD = (0.72, 0.86, 1.0)
STONE = (0.30, 0.27, 0.24)
STONE_D = (0.20, 0.18, 0.17)
HORIZON = 452                                            # the far edge of the square (the stalls' feet)
CRATE = (150, 760)                                       # zone A: where Santa Don sits (the crate's front middle, its foot)
HAT = (236, 792)                                         # his hat on the stones
CLUB_DOOR = (405, 660)                                   # zone C: the door's foot (on screen)
CAMS = {"Q1": (270, 520, 1.0), "Q2": (220, 620, 1.45), "Q3": (250, 700, 1.9), "Q4": (410, 560, 1.5)}


def _poly(c, pts, rgb, a=1.0):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgba(*rgb, a); c.fill()


def _glow(c, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 1, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def sky(c):
    g = cairo.LinearGradient(0, 0, 0, HORIZON)
    g.add_color_stop_rgb(0, 0.02, 0.03, 0.05); g.add_color_stop_rgb(1, 0.10, 0.12, 0.16)
    c.set_source(g); c.rectangle(-500, -500, 1600, HORIZON + 500); c.fill()
    _glow(c, 110, 320, 260, (0.70, 0.74, 0.80), 0.20)    # the floodlight's haze (photo 1)


def palace(c):
    """A generic neoclassical front far behind the market: a pediment, two rows of lit windows (no real building)."""
    _poly(c, [(40, 360), (40, 300), (110, 300), (130, 280), (150, 300), (230, 300), (230, 360)], (0.24, 0.22, 0.20))
    _poly(c, [(110, 300), (130, 280), (150, 300)], (0.34, 0.31, 0.27))
    for row, y in enumerate((310, 332)):
        for i in range(9):
            x = 52 + i * 19
            c.rectangle(x, y, 8, 12); c.set_source_rgb(*(WARM_HI if (i + row) % 3 else (0.16, 0.14, 0.12))); c.fill()
    _poly(c, [(230, 330), (230, 360), (330, 360), (330, 336)], (0.14, 0.14, 0.16))   # a low block, dark


def tree(c):
    """The big tree, being taken down: its cold lights only on the top two thirds, the bottom dark; a ladder against
    it; a gap where a string has come off; the star still on."""
    cx, top, foot = 300, 250, 448
    _poly(c, [(cx, top), (cx + 62, foot), (cx - 62, foot)], (0.06, 0.08, 0.07))
    r = random.Random(4)
    for _ in range(260):
        f = r.uniform(0.04, 1.0) ** 0.8
        y = top + (foot - top) * f
        x = cx + r.uniform(-1, 1) * 62 * f
        if f > 0.68 or (0.36 < f < 0.44):                # January: the bottom third dark, one string gone
            continue
        c.arc(x, y, r.uniform(0.9, 1.8), 0, 2 * math.pi); c.set_source_rgba(*COLD, r.uniform(0.6, 1.0)); c.fill()
    _glow(c, cx, top + 70, 70, COLD, 0.18)
    c.save(); c.translate(cx, top - 6)                    # the star
    c.new_path()
    for i in range(8):
        a = i * math.pi / 4; rr = 11 if i % 2 == 0 else 4
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source_rgb(*COLD); c.fill(); c.restore()
    _glow(c, cx, top - 6, 26, COLD, 0.45)
    c.set_source_rgb(0.40, 0.38, 0.34); c.set_line_width(2.2)       # the ladder against its right side
    for dx in (0, 10):
        c.move_to(cx + 40 + dx, foot); c.line_to(cx + 14 + dx, top + 110); c.stroke()
    c.set_line_width(1.4)
    for i in range(1, 9):
        f = i / 9.0
        c.move_to(cx + 40 - 26 * f, foot - (foot - top - 110) * f); c.line_to(cx + 50 - 26 * f, foot - (foot - top - 110) * f); c.stroke()
    _poly(c, [(cx - 58, foot), (cx - 30, foot), (cx - 30, foot - 12), (cx - 58, foot - 12)], (0.30, 0.24, 0.18))   # baubles' crate


def canopy(c):
    """The market's canopy of warm bulbs (photo 1), sagging between masts; January: every other strand dark."""
    r = random.Random(9)
    for k, (x0, x1, y, sag) in enumerate(((-40, 250, 400, 26), (-40, 250, 414, 30), (240, 420, 408, 20), (380, 600, 400, 26))):
        lit = k % 2 == 0
        for i in range(70):
            u = i / 69.0
            x = x0 + (x1 - x0) * u; yy = y + sag * math.sin(math.pi * u) + r.uniform(-2, 2)
            on = lit and (not V2[0] or i % 3 == 0)         # v2b: on the lit strands only every third bulb still burns
            c.arc(x, yy, 1.5, 0, 2 * math.pi)
            c.set_source_rgba(*(WARM_HI if on else (0.28, 0.25, 0.20)), 0.95 if on else 0.8); c.fill()
        if lit:
            _glow(c, (x0 + x1) / 2, y + sag * 0.7, (x1 - x0) * 0.5, WARM, 0.08)
    c.set_source_rgb(0.10, 0.10, 0.11); c.set_line_width(2)
    for mx in (-30, 245, 415, 590):
        c.move_to(mx, 400); c.line_to(mx, HORIZON); c.stroke()


def stalls(c):
    """The market's huts, white, their shutters DOWN (January); the cold string along each roof, half dark."""
    for i, x in enumerate((-20, 52, 124, 196, 344, 410)):
        w, h = 64, 30
        _poly(c, [(x, HORIZON), (x, HORIZON - h), (x + w, HORIZON - h), (x + w, HORIZON)], (0.70, 0.70, 0.68))
        _poly(c, [(x - 4, HORIZON - h), (x + w / 2, HORIZON - h - 14), (x + w + 4, HORIZON - h)], (0.82, 0.82, 0.80))
        _poly(c, [(x + 6, HORIZON - 4), (x + 6, HORIZON - h + 6), (x + w - 6, HORIZON - h + 6), (x + w - 6, HORIZON - 4)], (0.40, 0.40, 0.40))
        c.set_source_rgba(0.25, 0.25, 0.25, 1); c.set_line_width(0.8)
        for yy in range(int(HORIZON - h + 9), int(HORIZON - 4), 3):    # the shutter's slats
            c.move_to(x + 6, yy); c.line_to(x + w - 6, yy); c.stroke()
        for j in range(9):                                # the roof's cold bulbs, only on the first and the fourth
            if i not in (0, 3):
                break
            u = j / 8.0
            px = x - 4 + (w + 8) * u; py = HORIZON - h - 14 * (1 - abs(2 * u - 1))
            c.arc(px, py, 1.4, 0, 2 * math.pi); c.set_source_rgb(*COLD); c.fill()


def club(c, glow=1.0):
    """Zone C: the club, a generic octagonal pavilion (photo 9's shape): pale walls, a lantern on top, three tall lit
    doors between columns, strings of bulbs from its roof to masts. The one place open."""
    x, foot = 360, 540                                   # drawn in the back's transform at 0.8: on screen x ~405, foot ~660
    c.save(); c.translate(x, foot); c.scale(0.8, 0.8); c.translate(-x, -foot)
    _poly(c, [(x - 96, foot), (x - 96, foot - 92), (x + 96, foot - 92), (x + 96, foot)], (0.80, 0.74, 0.62))   # the wall
    _poly(c, [(x - 108, foot - 92), (x - 70, foot - 122), (x + 70, foot - 122), (x + 108, foot - 92)], (0.52, 0.36, 0.24))  # roof
    _poly(c, [(x - 34, foot - 122), (x - 34, foot - 150), (x + 34, foot - 150), (x + 34, foot - 122)], (0.84, 0.78, 0.66))  # lantern
    _poly(c, [(x - 40, foot - 150), (x, foot - 168), (x + 40, foot - 150)], (0.16, 0.14, 0.14))
    for i in range(4):
        c.rectangle(x - 28 + i * 15, foot - 144, 9, 14); c.set_source_rgb(*WARM_HI); c.fill()
    for i, dx in enumerate((-60, 0, 60)):                 # three doors, lit inside
        _poly(c, [(dx + x - 20, foot), (dx + x - 20, foot - 70), (dx + x + 20, foot - 70), (dx + x + 20, foot)],
              WARM_HI if i == 1 else (0.92, 0.80, 0.56))
        c.set_source_rgb(0.08, 0.08, 0.08); c.set_line_width(1.6)
        for gx in range(-14, 16, 9):
            c.move_to(dx + x + gx, foot - 68); c.line_to(dx + x + gx, foot - 2); c.stroke()
        for gy in range(8, 70, 14):
            c.move_to(dx + x - 20, foot - gy); c.line_to(dx + x + 20, foot - gy); c.stroke()
    for dx in (-84, -30, 30, 84):                          # columns
        _poly(c, [(x + dx - 5, foot), (x + dx - 5, foot - 88), (x + dx + 5, foot - 88), (x + dx + 5, foot)], (0.88, 0.84, 0.74))
    _glow(c, x, foot - 30, 110, WARM, 0.22 * glow)
    r = random.Random(3)
    for (ax, ay, bx, by, sag) in ((x - 70, foot - 120, x - 230, foot - 150, 30), (x + 70, foot - 120, x + 210, foot - 170, 24),
                                  (x - 34, foot - 150, x - 140, foot - 200, 16)):
        for i in range(26):                                # strings of bulbs (photo 9)
            u = i / 25.0
            px = ax + (bx - ax) * u; py = ay + (by - ay) * u + sag * math.sin(math.pi * u)
            c.arc(px, py, 2.0, 0, 2 * math.pi); c.set_source_rgb(*WARM_HI); c.fill()
            _glow(c, px, py, 7, WARM, 0.25)
    c.restore()


def floodlight(c):
    """The key light: a mast top left, its lamp a hard white point (photo 1)."""
    c.set_source_rgb(0.08, 0.08, 0.09); c.set_line_width(4); c.move_to(110, 452); c.line_to(110, 300); c.stroke()
    _glow(c, 110, 300, 90, (1, 1, 0.96), 0.55); _glow(c, 110, 300, 16, (1, 1, 1), 1.0)


def paving(c):
    """The square: big wet stone slabs in perspective from the stalls' feet to the bottom; lighter where the light
    falls; a band of darker setts across it (photo 12's strip)."""
    H0 = BG[1]
    _poly(c, [(-500, H0), (1100, H0), (1100, 1000), (-500, 1000)], STONE)
    vp = (270, 380)
    c.set_source_rgba(0, 0, 0, 0.32); c.set_line_width(1.1)
    for i in range(-14, 16):                               # slab joints toward the vanishing point
        x = 270 + i * 70
        c.move_to(vp[0] + (x - vp[0]) * (H0 - vp[1]) / (1000 - vp[1]), H0); c.line_to(x, 1000); c.stroke()
    for j in range(1, 12):
        f = (j / 12.0) ** 1.7
        y = H0 + (1000 - H0) * f
        c.move_to(-500, y); c.line_to(1100, y); c.stroke()
    _poly(c, [(-500, 660), (1100, 630), (1100, 656), (-500, 690)], STONE_D, 0.9)         # the dark strip of setts
    g = cairo.LinearGradient(0, 820, 0, 1000)              # the near stones darken: the title's room
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.set_source(g); c.rectangle(-500, 820, 1600, 200); c.fill()


def wet(c, t=0.0):
    """Rain on the stones: the lights' streaks (the club's warm, the tree's cold), a few glints."""
    for (x, y, w, h, rgb, a) in ((405, 740, 80, 150, WARM, 0.32), (315, 620, 30, 90, COLD, 0.22), (30, 620, 50, 130, (1, 1, 0.96), 0.22)):
        c.save(); c.translate(x, y); c.scale(w, h)
        g = cairo.RadialGradient(0, 0, 0.05, 0, 0, 1)
        g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
        c.set_source(g); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
    r = random.Random(11 + int(t * 6))
    c.set_line_cap(1)
    for _ in range(26):
        x, y = r.uniform(-20, 560), r.uniform(HORIZON + 10, 900)
        c.set_source_rgba(1, 1, 0.95, r.uniform(0.15, 0.45)); c.set_line_width(1.6)
        c.move_to(x - 6, y); c.line_to(x + 6, y); c.stroke()
    c.set_line_cap(0)


def crate(c):
    """Zone A: the crate he sits on (an empty fruit crate, slats), and the long shadow of it from the floodlight."""
    x, foot = CRATE
    _poly(c, [(x - 46, foot), (x + 46, foot), (x + 46 + 150, foot + 54), (x - 46 + 150, foot + 54)], (0, 0, 0), 0.30)
    _poly(c, [(x - 46, foot), (x - 46, foot - 52), (x + 46, foot - 52), (x + 46, foot)], (0.44, 0.34, 0.24))
    _poly(c, [(x - 46, foot - 52), (x - 36, foot - 60), (x + 56, foot - 60), (x + 46, foot - 52)], (0.56, 0.44, 0.30))
    _poly(c, [(x + 46, foot), (x + 46, foot - 52), (x + 56, foot - 60), (x + 56, foot - 8)], (0.30, 0.23, 0.16))
    c.set_source_rgb(0.16, 0.12, 0.08); c.set_line_width(2)
    for yy in (foot - 36, foot - 18):
        c.move_to(x - 46, yy); c.line_to(x + 46, yy); c.stroke()


V2 = [False]
EARS = [False]
MARQUEE = ["CABARET"]                                     # Tomas 29 Nov: not Noir 4's club; the cabaret (its act: the robot throws forks)
CASE = [False]
CASE_AT = (292, 806)                                     # the open case, clear of his coat (right of the crate)                                           # script v7 (Tomas, 29 Nov): the coins go in his open trumpet case, not his hat
BG = (270, 530, 1.5)                                     # the back (market, tree, club) drawn 1.5x, its foot at y 530


def _bg(c):
    x0, y0, k = BG
    c.translate(x0, y0); c.scale(k, k); c.translate(-x0, -HORIZON)


def tree2(c):
    """v2: the tree with a body: five tiers of dark boughs; lights on the top two thirds only; the star."""
    cx, top, foot = 300, 250, 448
    for i in range(5):
        f0, f1 = i / 5.0, (i + 1) / 5.0
        y0, y1 = top + (foot - top) * f0, top + (foot - top) * f1
        w1 = 66 * f1 + 6
        _poly(c, [(cx, y0 - 4), (cx + w1, y1), (cx + w1 * 0.4, y1 - 6), (cx, y1 + 2), (cx - w1 * 0.4, y1 - 6), (cx - w1, y1)],
              (0.07 + 0.01 * i, 0.10 + 0.01 * i, 0.08))
    tree(c)


def club2(c):
    """v2: the club lit and alive. One tall door under an awning, the marquee CABARET in bulbs, warm windows with
    dancers' shadows (one with a cat's ears), a big warm pool on the wet stones."""
    x, foot = 360, 540
    c.save(); c.translate(x, foot); c.scale(0.8, 0.8); c.translate(-x, -foot)
    _glow(c, x, foot - 20, 190, WARM, 0.30)
    _poly(c, [(x - 96, foot), (x - 96, foot - 92), (x + 96, foot - 92), (x + 96, foot)], (0.80, 0.74, 0.62))
    _poly(c, [(x - 108, foot - 92), (x - 70, foot - 122), (x + 70, foot - 122), (x + 108, foot - 92)], (0.40, 0.28, 0.20))
    _poly(c, [(x - 34, foot - 122), (x - 34, foot - 150), (x + 34, foot - 150), (x + 34, foot - 122)], (0.84, 0.78, 0.66))
    _poly(c, [(x - 40, foot - 150), (x, foot - 168), (x + 40, foot - 150)], (0.16, 0.14, 0.14))
    for i in range(4):
        c.rectangle(x - 28 + i * 15, foot - 144, 9, 14); c.set_source_rgb(*WARM_HI); c.fill()
    r = random.Random(7)
    for dx in (-62, 62):                                   # two wide windows, warm, dancers' shadows on the blinds
        _poly(c, [(x + dx - 26, foot - 18), (x + dx - 26, foot - 74), (x + dx + 26, foot - 74), (x + dx + 26, foot - 18)], (1.0, 0.86, 0.60))
        for k in range(3):
            sx = x + dx - 16 + k * 16 + r.uniform(-3, 3); sy = foot - 20
            c.set_source_rgba(0.20, 0.12, 0.08, 0.75)
            c.save(); c.translate(sx, sy - 30); c.scale(5, 7); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()   # head
            _poly(c, [(sx - 7, sy), (sx - 5, sy - 22), (sx + 5, sy - 22), (sx + 7, sy)], (0.20, 0.12, 0.08), 0.75)
            arm = r.choice((-1, 1))
            c.set_line_width(3); c.move_to(sx, sy - 18); c.line_to(sx + arm * 10, sy - 34); c.stroke()
            if EARS[0] and dx > 0 and k == 1:                  # (v2 as first drawn) the cat's ears; off since Tomas: Pam is Pierrot here
                for e in (-1, 1):
                    _poly(c, [(sx + e * 2, sy - 36), (sx + e * 6, sy - 44), (sx + e * 6, sy - 34)], (0.20, 0.12, 0.08), 0.75)
        c.set_source_rgb(0.30, 0.26, 0.22); c.set_line_width(1.4)
        c.move_to(x + dx, foot - 74); c.line_to(x + dx, foot - 18); c.stroke()
    _poly(c, [(x - 24, foot), (x - 24, foot - 86), (x + 24, foot - 86), (x + 24, foot)], WARM_HI)            # the door, tall, open
    _poly(c, [(x - 8, foot), (x - 8, foot - 80), (x + 24, foot - 86), (x + 24, foot)], (1.0, 0.95, 0.82))
    _poly(c, [(x - 40, foot - 86), (x + 40, foot - 86), (x + 32, foot - 72), (x - 32, foot - 72)], (0.12, 0.11, 0.12))  # awning
    mx0, mx1, my0, my1 = x - 46, x + 46, foot - 118, foot - 96                                                # the marquee
    _poly(c, [(mx0, my1), (mx0, my0), (mx1, my0), (mx1, my1)], (0.10, 0.09, 0.10))
    for i in range(18):
        u = i / 17.0
        for (bx, by) in ((mx0 + (mx1 - mx0) * u, my0), (mx0 + (mx1 - mx0) * u, my1)):
            c.arc(bx, by, 1.4, 0, 2 * math.pi); c.set_source_rgb(*WARM_HI); c.fill()
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(15)
    e = c.text_extents(MARQUEE[0]); c.move_to(x - e.x_advance / 2, my1 - 5); c.set_source_rgb(1, 0.97, 0.88); c.show_text(MARQUEE[0])
    for dx in (-84, -40, 40, 84):
        _poly(c, [(x + dx - 5, foot), (x + dx - 5, foot - 88), (x + dx + 5, foot - 88), (x + dx + 5, foot)], (0.88, 0.84, 0.74))
    for (ax, ay, bx, by, sag) in ((x - 70, foot - 120, x - 230, foot - 150, 30), (x + 70, foot - 120, x + 210, foot - 170, 24),
                                  (x - 34, foot - 150, x - 140, foot - 200, 16)):
        for i in range(26):
            u = i / 25.0
            px = ax + (bx - ax) * u; py = ay + (by - ay) * u + sag * math.sin(math.pi * u)
            c.arc(px, py, 2.0, 0, 2 * math.pi); c.set_source_rgb(*WARM_HI); c.fill()
            _glow(c, px, py, 7, WARM, 0.25)
    c.restore()


NO_RIBBON = [False]


def leftovers(c):
    """v2: the party is over: a crate of taken-down baubles by the ladder (in the back), confetti, a ribbon, a crushed
    cup on the stones (in front)."""
    c.save(); _bg(c)
    bx, by = 236, 448                                    # at the tree's foot, left of it (clear of the club)
    _poly(c, [(bx, by), (bx, by - 12), (bx + 30, by - 12), (bx + 30, by)], (0.34, 0.26, 0.18))
    for i, (ox, oy) in enumerate(((5, -14), (13, -16), (21, -14), (9, -19), (18, -20))):
        c.arc(bx + ox, by + oy, 3.2, 0, 2 * math.pi); c.set_source_rgb(*((0.80, 0.82, 0.86) if i % 2 else (0.55, 0.58, 0.66))); c.fill()
    c.restore()
    r = random.Random(21)
    for _ in range(80):                                    # confetti, flat on the wet stones
        x, y = r.uniform(-10, 540), r.uniform(560, 900)
        c.save(); c.translate(x, y); c.rotate(r.uniform(0, 3)); c.scale(1.0, 0.45)
        c.rectangle(-2.5, -2.5, 5, 5); c.set_source_rgba(*r.choice(((0.85, 0.85, 0.82), (0.55, 0.62, 0.78), (0.70, 0.66, 0.58))), 0.8); c.fill()
        c.restore()
    if NO_RIBBON[0]:                                       # 4.3 v6 (cold test: "a rope, a cable, a rat's tail?"): no job, out
        c.set_line_cap(0)
    else:
      c.set_source_rgb(0.74, 0.74, 0.78); c.set_line_width(4); c.set_line_cap(1)         # a ribbon (pale, not red)
      c.move_to(330, 850); c.curve_to(350, 836, 372, 862, 392, 846); c.curve_to(404, 838, 410, 850, 420, 846); c.stroke()
      c.set_line_cap(0)
    if not NO_RIBBON[0]:                                   # 4.3 v6: the crushed cup out too ("litter? a note?": no job)
        _poly(c, [(470, 812), (490, 806), (496, 820), (486, 828), (472, 824)], (0.86, 0.84, 0.80))   # a crushed cup
        _poly(c, [(474, 812), (490, 806), (488, 810), (476, 816)], (0.60, 0.58, 0.55))


def paving2(c):
    """v2: irregular slabs, each a slightly different stone, a darker strip of setts; long wet reflections."""
    H0 = BG[1]
    _poly(c, [(-500, H0), (1100, H0), (1100, 1300), (-500, 1300)], STONE)
    r = random.Random(13)
    rows = [H0 + (1000 - H0) * ((j / 12.0) ** 1.7) for j in range(13)]
    for j in range(12):
        y0, y1 = rows[j], rows[j + 1]
        f = (y0 - H0) / (1000 - H0)
        wslab = 34 + 110 * f
        x = -40 - r.uniform(0, wslab)
        while x < 580:
            w = wslab * r.uniform(0.7, 1.3)
            k = r.uniform(-0.035, 0.035)
            _poly(c, [(x + 1, y0 + 1), (x + w - 1, y0 + 1), (x + w - 1, y1 - 1), (x + 1, y1 - 1)],
                  (STONE[0] + k, STONE[1] + k, STONE[2] + k))
            x += w
    _poly(c, [(-500, 660), (1100, 630), (1100, 656), (-500, 690)], STONE_D, 0.9)
    g = cairo.LinearGradient(0, 820, 0, 1300)                   # v2b: one long fall into the dark, no hard band
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.4, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0.6)
    c.set_source(g); c.rectangle(-500, 820, 1600, 480); c.fill()


def reflections(c):
    """v2: rain on the stones: every light lays a long streak toward us (the club's door longest)."""
    def streak(x, y, w, ln, rgb, a):
        g = cairo.LinearGradient(0, y, 0, y + ln)
        g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
        c.save(); c.set_source(g); c.rectangle(x - w / 2, y, w, ln); c.fill(); c.restore()
    streak(405, 662, 44, 260, WARM_HI, 0.55)                  # the club's door
    for x in (326, 484):
        streak(x, 650, 30, 150, WARM, 0.35)                    # its windows
    streak(315, 535, 26, 120, COLD, 0.30)                      # the tree
    streak(30, 535, 20, 200, (1, 1, 0.96), 0.30)               # the floodlight
    _glow(c, 405, 700, 150, WARM, 0.22)


def hat2(c):
    """v2: Santa Don's hat on the stones, upturned, three coins in it (silver: gold is kept for the hoops, keys, trumpet)."""
    x, y = HAT
    _poly(c, [(x - 30, y), (x + 30, y), (x + 40, y + 8), (x - 40, y + 8)], (0, 0, 0), 0.30)
    c.save(); c.translate(x, y - 6); c.scale(32, 11); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.95, 0.94, 0.91); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(2); c.stroke()
    c.save(); c.translate(x, y - 8); c.scale(24, 7); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.46, 0.10, 0.12); c.fill()
    for dx in (-8, 2, 10):
        c.save(); c.translate(x + dx, y - 9); c.scale(4.5, 2.2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.82, 0.83, 0.86); c.fill()
    c.save(); c.translate(x + 30, y - 6); c.rotate(0.3)                                   # the floppy tip on the stones
    _poly(c, [(0, -6), (34, -2), (36, 4), (0, 6)], (0.66, 0.16, 0.18)); c.restore()
    c.arc(x + 70, y - 2, 8, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.94, 0.91); c.fill()


def case2(c):
    """Script v7: the open trumpet case on the stones (the hat stays on his head): a dark shell, the lid up behind,
    the plush hollow in the trumpet's shape (grey-blue: no red, no gold), three silver coins."""
    x, y = CASE_AT
    _poly(c, [(x - 46, y + 2), (x + 50, y + 2), (x + 60, y + 10), (x - 40, y + 10)], (0, 0, 0), 0.30)
    _poly(c, [(x - 44, y - 6), (x - 40, y - 34), (x + 30, y - 40), (x + 50, y - 30), (x + 48, y - 8)], (0.22, 0.22, 0.25))  # the lid
    _poly(c, [(x - 44, y), (x - 44, y - 12), (x + 22, y - 16), (x + 50, y - 22), (x + 52, y), ], (0.26, 0.26, 0.29))       # the shell
    c.set_source_rgb(0.70, 0.70, 0.74); c.set_line_width(1.4)                          # the light along its rims
    c.move_to(x - 40, y - 34); c.line_to(x + 30, y - 40); c.line_to(x + 50, y - 30); c.stroke()
    c.move_to(x - 44, y - 12); c.line_to(x + 22, y - 16); c.line_to(x + 50, y - 22); c.stroke()
    c.save(); c.translate(x - 6, y - 8); c.scale(30, 4.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.30, 0.34, 0.44); c.fill()                                       # the plush hollow
    c.save(); c.translate(x + 34, y - 12); c.scale(12, 6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.30, 0.34, 0.44); c.fill()                                       # the bell's hollow
    for dx in (-18, -6, 6):
        c.save(); c.translate(x + dx, y - 9); c.scale(4.5, 2.0); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.84, 0.85, 0.88); c.fill()
    c.set_source_rgb(0.75, 0.76, 0.80); c.set_line_width(1.6)                          # its catches
    for dx in (-30, 30):
        c.move_to(x + dx, y - 2); c.line_to(x + dx, y + 2); c.stroke()


def crate2(c):
    """v2: a battered tangerine crate (slats, one broken, a peel on top); its shadow from the floodlight."""
    x, foot = CRATE
    _poly(c, [(x - 46, foot), (x + 46, foot), (x + 46 + 150, foot + 54), (x - 46 + 150, foot + 54)], (0, 0, 0), 0.30)
    _poly(c, [(x - 46, foot), (x - 46, foot - 52), (x + 46, foot - 52), (x + 46, foot)], (0.12, 0.09, 0.06))
    for i, (y0, h) in enumerate(((foot - 50, 11), (foot - 34, 11), (foot - 17, 12))):
        if i == 1:                                         # the broken slat
            _poly(c, [(x - 46, y0), (x - 6, y0 + 2), (x - 10, y0 + h), (x - 46, y0 + h)], (0.58, 0.46, 0.32))
            _poly(c, [(x + 4, y0 + 3), (x + 46, y0), (x + 46, y0 + h), (x + 8, y0 + h)], (0.52, 0.41, 0.28))
        else:
            _poly(c, [(x - 46, y0), (x + 46, y0), (x + 46, y0 + h), (x - 46, y0 + h)], (0.58, 0.46, 0.32))
    _poly(c, [(x - 46, foot - 52), (x - 36, foot - 60), (x + 56, foot - 60), (x + 46, foot - 52)], (0.64, 0.52, 0.36))
    _poly(c, [(x + 46, foot), (x + 46, foot - 52), (x + 56, foot - 60), (x + 56, foot - 8)], (0.34, 0.26, 0.18))
    c.save(); c.translate(x + 14, foot - 60); c.scale(9, 3); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.92, 0.56, 0.20); c.fill()


def mist(c):
    """v2: the dream's mist over the dead market (thicker at the back), under the lit club."""
    g = cairo.LinearGradient(0, 380, 0, 640)
    g.add_color_stop_rgba(0, 0.70, 0.72, 0.78, 0.0); g.add_color_stop_rgba(0.55, 0.70, 0.72, 0.78, 0.30)
    g.add_color_stop_rgba(1, 0.70, 0.72, 0.78, 0.0)
    c.set_source(g); c.rectangle(-500, 380, 1600, 260); c.fill()


def draw(c, t=0.0, props=True):
    if V2[0]:
        c.set_source_rgb(*NIGHT); c.rectangle(-500, -500, 1600, 2000); c.fill()
        c.save(); _bg(c); sky(c); palace(c); tree2(c); canopy(c); stalls(c); floodlight(c); c.restore()
        mist(c)
        paving2(c)
        c.save(); _bg(c); club2(c); c.restore()
        reflections(c); wet(c, t); leftovers(c)
        if props:
            crate2(c)
            case2(c) if CASE[0] else hat2(c)
        return
    c.set_source_rgb(*NIGHT); c.rectangle(-500, -500, 1600, 2000); c.fill()
    c.save(); _bg(c); sky(c); palace(c); tree(c); canopy(c); stalls(c); floodlight(c); c.restore()
    paving(c)
    c.save(); _bg(c); club(c); c.restore()
    wet(c, t)
    if props:
        crate(c)


def frame(cam="Q1", t=0.0, scale=1, props=True):
    cam = CAMS[cam] if isinstance(cam, str) else cam
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * scale, 960 * scale); c = cairo.Context(s)
    c.scale(scale, scale); c.save(); view(c, *cam); draw(c, t, props); c.restore()
    return s


if __name__ == "__main__":
    import on5_board as ob
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    v = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    V2[0] = v == 2
    if V2[0]:
        CAMS["Q3"] = (300, 730, 1.7)                       # v2: low at the hat, the crate on the left, the club's door behind
    tag = "" if v == 1 else "_v2"
    for cam in CAMS:
        s = frame(cam, scale=2); s.write_to_png("%s/on5_square_%s%s.png" % (d, cam, tag))
        ob.grey_layer(s, ob.SET_G, ob.SET_FLOOR, []); s.write_to_png("%s/on5_square_%s%s_dream.png" % (d, cam, tag))
    print("ok")
