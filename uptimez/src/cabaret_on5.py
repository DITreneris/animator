"""OFFICE NOIR 5: THE RED THREAD, the cabaret's hall, set v1: the master scene (29 Nov, Tomas "pagrindinė salė, master
scena, max effort"). Beats 05 and 06 (script v9: 5.1-5.10, 6.1-6.7) happen here. Not Noir 4's club (Tomas: another
place): a small cabaret, Father's; the act on its stage is the robot (the fakir) throwing forks round Pam (Pierrot).
The set is planned in three sheets (series/production-process, gate G2b): the clean set with its zones and home
positions; the top-down plan with the camera setups and the shot table; the blocking of the hardest beat (5.1, everyone).

ZONES (one job each; world = the screen at z=1, 540x960, one-point perspective toward VP):
  A  THE STAGE       back, centre: a proscenium, grey velvet drapes, footlights; the board and the act; one hard
                     spot from the flies (the hall's key light). Jobs: 5.1, 5.3, 6.1 (the fork stops in the air).
  B  THE BOOTH       front left: a curved velvet banquette, a dark glass table, two glasses, Father's keys, one low
                     lamp on a cord (its warm pool is the second light). Father in the middle, the Client to his left,
                     a guard standing at each end. Jobs: 5.2, 5.4-5.8, 6.4-6.7 (the lamp pulled down over her chair).
  C  THE ENTRANCE    the left wall, mid-depth: a door with light under it; the red thread comes in under it. Job: 5.1.
  D  THE CLOAKROOM   the right wall, mid-depth: a swing door with a round lit window. Jobs: 5.10, 6.1.
  E  MOM'S TABLE     right, mid-front: a small round table, a lamp, an empty chair (the granny arrives in 5.4).
  F  THE PATRONS     the middle: three small tables, lamps, black silhouettes, every head to the stage (depth, life).
  G  THE CHAIR       in front of the booth (6.4): a bentwood chair, put there by Don; the lamp comes down over it.
Depth: FG the booth's back and table (B), the chair (G); MG the patrons (F), Mom's table (E), the doors (C, D);
BG the stage (A). Light: ONE key, the stage spot (hard, white, from above stage left); the booth lamp (warm, low); the
small table lamps and the footlights. The rest falls into the dark (noir: one side dark).
Colour is for the board's grey pass (on5_board.grey_layer): no red in the set (the one red is Mom's yarn), no gold
(the hoops, the keys, the trumpet); no real names, signs or logos.
Usage: draw(c, t=0, chair=False); CAMS (H1-H7); HOME (people's marks); frame(cam).   python3 cabaret_on5.py [out]"""
import math
import random
import sys
import cairo
import on4_street as st
from kit import INK
from street_on3 import view

VP = (270, 330)
LION_X = [322]                                               # v2: the medallion between Father and the Client
V2 = [False]                                                 # v2 (the hall review, Tomas's picks 29 Nov): see draw()
BACK = (110, 130, 430, 520)                                    # the back wall: x0, top, x1, the stage's front foot
STAGE_FLOOR = 470                                            # the stage's top (where the act stands)
VELVET = (0.30, 0.29, 0.32)
VELVET_D = (0.16, 0.15, 0.17)
WALL = (0.20, 0.18, 0.18)
WALL_D = (0.12, 0.11, 0.11)
BOARDS = (0.18, 0.13, 0.10)
WARM = (1.0, 0.86, 0.56)
WARM_HI = (1.0, 0.95, 0.80)
SPOT = (1.0, 1.0, 0.95)
GLASS = (0.06, 0.06, 0.08)
BOOTH = dict(x0=-10, x1=318, top=650, seat=780, table=(176, 816, 124, 28))   # the banquette and its table (cx, cy, rx, ry)
LAMP = (176, 716)                                            # the booth lamp's shade (on its cord from the ceiling)
REV = [False]                                                # set while the reverse's mirrored room is drawn: its entrance stays
                                                             # at DOOR_C, clear of the right guard (H1's moved back for its own guard)
DOOR_C2 = (0.55, 0.78)                                       # v2c: the entrance deeper (clear of the guard by the left wall)
DOOR_C = (0.30, 0.56)                                        # the entrance on the left wall: u0, u1 (depth)
DOOR_D = (0.26, 0.52)                                        # the cloakroom on the right wall
MOM_TABLE = (424, 700)
MOM_TABLE2 = (360, 548)                                       # v2 (H1): further up the room, clear of the right guard
PATRON_TABLES = [(170, 572), (296, 590), (404, 566)]
CHAIR = (230, 900)                                           # zone G, the chair's front foot (6.4)
CAMS = {
    "H1": (270, 520, 1.0),     # the wide (5.1, 6.4)
    "H2": (170, 700, 1.55),    # the booth from behind Sofia (5.2)
    "H3": (270, 380, 1.75),    # the stage (5.3, 6.1)
    "H4": (186, 790, 2.4),     # the booth's table, low (5.4, 5.8)
    "H5": (150, 720, 1.85),    # the Client and Sofia (5.5, 5.6)
    "H6": (488, 520, 1.9),     # the cloakroom door (5.10, 6.1)
    "H7": (220, 740, 2.1),     # the lamp over the chair (6.6, frame M)
}
HOME = {                                                     # (x, feet, scale) at z=1; heads to the stage unless said
    "pam": (232, 466, 0.34), "robot": (366, 466, 0.40),
    "father": (206, 880, 0.60), "client": (116, 884, 0.46), "guard_l": (-6, 892, 0.60), "guard_r": (372, 900, 0.62),
    "sofia_in": (44, 650, 0.40), "sofia_booth": (300, 900, 0.62), "mom": (424, 760, 0.46), "don_door": (500, 640, 0.48),
}


def _plane_l():
    return st.Plane((-20, -20, 1000), (BACK[0], BACK[1], BACK[3]))


def _plane_r():
    return st.Plane((560, -20, 1000), (BACK[2], BACK[1], BACK[3]))


def _glow(c, x, y, r, rgb, a, sy=1.0):
    c.save(); c.translate(x, y); c.scale(1, sy)
    g = cairo.RadialGradient(0, 0, 1, 0, 0, r)
    g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g); c.arc(0, 0, r, 0, 2 * math.pi); c.fill(); c.restore()


def shell(k):
    """The room: the ceiling, the walls with their sconces, the floor's boards."""
    c = k.c
    x0, top, x1, foot = BACK
    c.set_source_rgb(0.02, 0.02, 0.03); c.paint()
    st.poly(k, [(-20, -20), (560, -20), (x1, top), (x0, top)], (0.08, 0.08, 0.09), 1.6)          # the ceiling
    L, R = _plane_l(), _plane_r()
    L.fill(k, WALL, 2.0); R.fill(k, WALL, 2.0)
    for P in (L, R):                                                                                # the dado: panels below
        st.poly(k, P.quad(0, 1, 0.66, 1.0), WALL_D, 1.4)
        for i in range(10):
            u0, u1 = i / 10 + 0.01, (i + 1) / 10 - 0.01
            st.poly(k, P.quad(u0, u1, 0.70, 0.96), (0.15, 0.13, 0.13), 0.8)
        for u in (0.18, 0.38, 0.80):                                                                # sconces, small and warm
            sx, sy = P.at(u, 0.38)
            _glow(c, sx, sy, 34 * (1 - P.s(u)) + 10, WARM, 0.35)
            c.set_source_rgb(*WARM_HI); c.arc(sx, sy, 3 + 3 * (1 - P.s(u)), 0, 2 * math.pi); c.fill()
    st.poly(k, [(-20, 1000), (560, 1000), (x1, foot), (x0, foot)], BOARDS, 1.8)                 # the floor
    c.save(); c.new_path(); c.move_to(-20, 1000); c.line_to(560, 1000); c.line_to(x1, foot); c.line_to(x0, foot); c.close_path(); c.clip()
    c.set_source_rgba(0.05, 0.03, 0.02, 0.45); c.set_line_width(1.2)
    for i in range(-16, 17):
        xb = 270 + i * 40
        c.move_to(VP[0] + (xb - VP[0]) * 0.28, foot); c.line_to(xb, 1000); c.stroke()
    c.restore()


def stage(k, glow=1.0):
    """Zone A: the proscenium, its drapes and valance, the dark backdrop, the stage's front with footlights, the spot."""
    c = k.c
    x0, top, x1, foot = BACK
    st.poly(k, [(x0, top), (x1, top), (x1, foot), (x0, foot)], (0.05, 0.05, 0.06), 1.6)          # the back wall's dark
    st.poly(k, [(164, 176), (376, 176), (376, STAGE_FLOOR), (164, STAGE_FLOOR)], (0.09, 0.09, 0.11), 1.4)   # the backdrop
    r = random.Random(3)
    for _ in range(40):                                                                             # a faint star cloth
        sx, sy = r.uniform(170, 370), r.uniform(186, 440)
        c.set_source_rgba(0.85, 0.85, 0.90, r.uniform(0.15, 0.45)); c.arc(sx, sy, r.uniform(0.6, 1.4), 0, 2 * math.pi); c.fill()
    for (a, b, sgn) in ((x0, 168, 1), (372, x1, -1)):                                               # the drapes, gathered
        st.poly(k, [(a, top), (b, top), (b + sgn * 6, foot - 50), (a, foot - 50)], VELVET, 1.8)
        c.set_source_rgb(*VELVET_D); c.set_line_width(2.2)
        for i in range(1, 6):
            xx = a + (b - a) * i / 6
            c.move_to(xx, top + 4); c.curve_to(xx + sgn * 4, top + 140, xx - sgn * 4, top + 260, xx + sgn * 3, foot - 52); c.stroke()
        c.set_source_rgb(0.40, 0.40, 0.42); c.set_line_width(3)                                    # the tie-back
        c.move_to(a + 4, 330); c.curve_to((a + b) / 2, 340, (a + b) / 2, 326, b, 334); c.stroke()
    st.poly(k, [(x0 - 6, top - 6), (x1 + 6, top - 6), (x1 + 6, 172), (x0 - 6, 172)], VELVET, 1.8)      # the valance
    c.set_source_rgb(*VELVET_D)
    for i in range(12):
        xx = x0 + (x1 - x0) * (i + 0.5) / 12
        c.new_path(); c.arc(xx, 172, 17, 0, math.pi); c.fill()
    c.set_source_rgb(0.55, 0.55, 0.58); c.set_line_width(1.6)
    for i in range(13):
        xx = x0 + (x1 - x0) * i / 12
        c.move_to(xx, 150); c.line_to(xx, 172); c.stroke()
    if V2[0]:
        stage_front_v2(k)
    else:
      st.poly(k, [(x0 - 6, STAGE_FLOOR), (x1 + 6, STAGE_FLOOR), (x1 + 16, foot), (x0 - 16, foot)], (0.24, 0.17, 0.12), 1.8)   # the stage's front
    if not V2[0]:
      st.poly(k, [(x0 + 50, STAGE_FLOOR - 10), (x1 - 50, STAGE_FLOOR - 10), (x1 + 6, STAGE_FLOOR), (x0 - 6, STAGE_FLOOR)], (0.30, 0.22, 0.16), 1.4)
      for i in range(15):                                                                             # footlights
        fx = x0 + (x1 - x0) * i / 14
        _glow(c, fx, STAGE_FLOOR + 4, 14, WARM, 0.45 * glow)
        c.set_source_rgb(*WARM_HI); c.arc(fx, STAGE_FLOOR + 4, 2.2, 0, 2 * math.pi); c.fill()
    # the spot: a hard cone from the flies (stage left), a bright oval on the stage floor round the act
    g = cairo.LinearGradient(176, 124, 270, 460)
    g.add_color_stop_rgba(0, *SPOT, 0.30 * glow); g.add_color_stop_rgba(1, *SPOT, 0.08 * glow)
    c.set_source(g); c.new_path(); c.move_to(176, 122); c.line_to(198, 122); c.line_to(330, 462); c.line_to(166, 466); c.close_path(); c.fill()
    _glow(c, 244, 462, 110, SPOT, 0.55 * glow, sy=0.18)
    c.set_source_rgb(0.12, 0.12, 0.13); c.set_line_width(3)                                          # the lamp in the flies
    c.move_to(166, 118); c.line_to(210, 118); c.stroke()
    st.poly(k, [(176, 112), (196, 110), (204, 128), (172, 130)], (0.20, 0.20, 0.22), 1.4)


def pilasters(k):
    """v2 (Tomas): Father's court: two monumental pilasters outside the drapes, a plinth, fluting, a plain capital, and
    an entablature across the top. No masonic signs (they would promise a story the script does not have)."""
    c = k.c
    x0, top, x1, foot = BACK
    for cx in (x0 + 6, x1 - 6):
        st.poly(k, [(cx - 24, top - 20), (cx + 24, top - 20), (cx + 24, foot - 4), (cx - 24, foot - 4)], (0.42, 0.40, 0.38), 2.0)
        c.set_source_rgb(0.30, 0.29, 0.28); c.set_line_width(2)
        for dx in (-14, -5, 5, 14):                                                          # the flutes
            c.move_to(cx + dx, top + 20); c.line_to(cx + dx, foot - 54); c.stroke()
        st.poly(k, [(cx - 32, foot - 50), (cx + 32, foot - 50), (cx + 34, foot - 4), (cx - 34, foot - 4)], (0.36, 0.34, 0.33), 2.0)  # plinth
        st.poly(k, [(cx - 32, top - 6), (cx + 32, top - 6), (cx + 26, top + 18), (cx - 26, top + 18)], (0.48, 0.46, 0.44), 2.0)  # capital
        c.set_source_rgba(0.85, 0.85, 0.88, 0.55); c.set_line_width(2)                       # the spot's edge light on it
        c.move_to(cx + (22 if cx < 270 else -22), top + 20); c.line_to(cx + (22 if cx < 270 else -22), foot - 54); c.stroke()
    st.poly(k, [(x0 - 36, top - 52), (x1 + 36, top - 52), (x1 + 36, top - 20), (x0 - 36, top - 20)], (0.44, 0.42, 0.40), 2.2)   # entablature
    c.set_source_rgb(0.30, 0.29, 0.28); c.set_line_width(1.6)
    for yy in (top - 44, top - 28):
        c.move_to(x0 - 36, yy); c.line_to(x1 + 36, yy); c.stroke()
    for i in range(18):                                                                       # dentils
        xx = x0 - 30 + i * (x1 - x0 + 60) / 17
        c.rectangle(xx - 3, top - 26, 6, 6); c.fill()


def stage_front_v2(k):
    """v2: the stage's front curved toward the audience (a Greek theatre's orchestra edge), the footlights along the arc,
    dimmer (they made a bright bar across the frame)."""
    c = k.c
    x0, top, x1, foot = BACK
    c.new_path(); c.move_to(x0 - 6, STAGE_FLOOR); c.curve_to(x0 + 40, STAGE_FLOOR + 40, x1 - 40, STAGE_FLOOR + 40, x1 + 6, STAGE_FLOOR)
    c.line_to(x1 + 16, foot); c.curve_to(x1 - 40, foot + 46, x0 + 40, foot + 46, x0 - 16, foot); c.close_path()
    c.set_source_rgb(0.24, 0.17, 0.12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    c.new_path(); c.move_to(x0 - 6, STAGE_FLOOR); c.curve_to(x0 + 40, STAGE_FLOOR + 40, x1 - 40, STAGE_FLOOR + 40, x1 + 6, STAGE_FLOOR)
    c.curve_to(x1 - 40, STAGE_FLOOR - 4, x0 + 40, STAGE_FLOOR - 4, x0 - 6, STAGE_FLOOR); c.close_path()
    c.set_source_rgb(0.30, 0.22, 0.16); c.fill()
    for i in range(15):
        u = i / 14
        bx = (1 - u) ** 3 * (x0 - 6) + 3 * (1 - u) ** 2 * u * (x0 + 40) + 3 * (1 - u) * u * u * (x1 - 40) + u ** 3 * (x1 + 6)
        by = (1 - u) ** 3 * STAGE_FLOOR + 3 * (1 - u) ** 2 * u * (STAGE_FLOOR + 40) + 3 * (1 - u) * u * u * (STAGE_FLOOR + 40) + u ** 3 * STAGE_FLOOR
        _glow(c, bx, by + 2, 9, WARM, 0.22)
        c.set_source_rgb(0.85, 0.78, 0.62); c.arc(bx, by + 2, 1.6, 0, 2 * math.pi); c.fill()


def doors(k):
    """Zones C and D: the entrance (left wall: light under it) and the cloakroom (right wall: a swing door, a porthole)."""
    c = k.c
    L, R = _plane_l(), _plane_r()
    u0, u1 = DOOR_C2 if V2[0] and not REV[0] else DOOR_C
    st.poly(k, L.quad(u0, u1, 0.34, 1.0), (0.26, 0.20, 0.16), 2.0)
    st.poly(k, L.quad(u0 + 0.01, u1 - 0.01, 0.38, 0.98), (0.30, 0.24, 0.19), 1.2)
    um = u1 - (u1 - u0) * 0.22                                                                        # ajar: a blade of light
    if V2[0]:                                                                                         # v2: soft (read as "white sticks")
        c.save(); c.new_path(); q = L.quad(um, u1 - 0.01, 0.38, 0.98); c.move_to(*q[0])
        for p_ in q[1:]:
            c.line_to(*p_)
        c.close_path(); c.set_source_rgba(*WARM, 0.45); c.fill(); c.restore()
    else:
        st.poly(k, L.quad(um, u1 - 0.01, 0.38, 0.98), WARM_HI, 1.0)
    pa, pb_ = L.at(um, 0.98), L.at(u1, 0.98)
    if not V2[0]:                                                                                     # v2: no floor wedge (read as "a plank")
        g = cairo.LinearGradient(pa[0], pa[1], pa[0] + 140, pa[1] + 60)
        g.add_color_stop_rgba(0, *WARM, 0.40); g.add_color_stop_rgba(1, *WARM, 0)
        c.set_source(g); c.new_path(); c.move_to(*pa); c.line_to(*pb_); c.line_to(pb_[0] + 150, pb_[1] + 50); c.line_to(pa[0] + 90, pa[1] + 70); c.close_path(); c.fill()
    a, b = L.at(u0, 1.0), L.at(u1, 1.0)
    if not V2[0]:                                                                                     # v2: only its glow (the line read as a stick)
        c.set_source_rgba(*WARM_HI, 0.9); c.set_line_width(3)                                         # light under it
        c.move_to(a[0], a[1] - 2); c.line_to(b[0], b[1] - 2); c.stroke()
    _glow(c, (a[0] + b[0]) / 2 + 20, (a[1] + b[1]) / 2 + 6, 50, WARM, 0.30, sy=0.25)
    hx, hy = L.at((u0 + u1) / 2 + 0.03, 0.70)
    c.set_source_rgb(0.75, 0.74, 0.70); c.arc(hx, hy, 2.4, 0, 2 * math.pi); c.fill()                # its knob
    u0, u1 = DOOR_D
    st.poly(k, R.quad(u0, u1, 0.36, 1.0), (0.30, 0.28, 0.27), 2.0)
    c.set_source_rgb(0.18, 0.17, 0.16); c.set_line_width(1.6)
    m0, m1 = R.at((u0 + u1) / 2, 0.36), R.at((u0 + u1) / 2, 1.0)
    c.move_to(*m0); c.line_to(*m1); c.stroke()                                                       # its two leaves
    for uu in (u0 + (u1 - u0) * 0.25, u0 + (u1 - u0) * 0.75):                                        # the portholes, lit
        px_, py_ = R.at(uu, 0.56)
        rr = 9 * (1 - R.s(uu)) + 3
        c.set_source_rgb(*WARM_HI); c.arc(px_, py_, rr, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(1.4); c.arc(px_, py_, rr, 0, 2 * math.pi); c.stroke()
        _glow(c, px_, py_, rr * 3, WARM, 0.35)
    for uu in (u0 + 0.02, u1 - 0.02):                                                                # the kick plates
        st.poly(k, R.quad(uu - 0.015, uu + 0.015, 0.90, 0.98), (0.55, 0.54, 0.52), 0.8)


def small_table(k, x, y, s=1.0, lamp=True, chair=None):
    """A cabaret table: a round top, one leg, a small shaded lamp; chair=-1/1 an empty bentwood chair beside it."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    if chair:
        cx = chair * 34
        c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(1)
        c.move_to(cx, -40); c.curve_to(cx + chair * 10, -40, cx + chair * 10, 0, cx + chair * 6, 34); c.stroke()
        c.move_to(cx - chair * 16, 4); c.line_to(cx + chair * 10, 4); c.stroke()
        c.set_source_rgb(0.45, 0.32, 0.20); c.set_line_width(3)
        c.move_to(cx, -40); c.curve_to(cx + chair * 10, -40, cx + chair * 10, 0, cx + chair * 6, 34); c.stroke()
        c.set_line_cap(0)
    c.set_source_rgb(0.06, 0.06, 0.07); c.set_line_width(4); c.move_to(0, 0); c.line_to(0, 36); c.stroke()
    c.move_to(-12, 36); c.line_to(12, 36); c.stroke()
    c.save(); c.scale(30, 7); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.10, 0.09, 0.10); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    if lamp:
        st.poly(k, [(-7, -6), (7, -6), (10, -18), (-10, -18)], (0.85, 0.78, 0.62), 1.2)
        c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(2); c.move_to(0, -6); c.line_to(0, 0); c.stroke()
        _glow(c, 0, -10, 34, WARM, 0.40)
        _glow(c, 0, 0, 34, WARM, 0.25, sy=0.25)
    c.restore()


PATRONS3 = [False]                                          # v3 (Tomas 30 Nov): the patrons as people (Noir 3's crowd)
PATRON_STATE = ["watch"]                                    # "watch" | "throw" (lean in, frozen) | "catch" (applause)


def _person3(c, x, base, h, w, hat, g, col, rim=None, facing=1, seed=0.0, side=None):
    """One patron as a person, from film_on3_v37._person (Noir 3, cold test 42: "a crowd, heads, hats, raised arms",
    passed 2/2): a head, a neck, a line of shoulders, a body, arms with an elbow and a fist; a fedora on two in three.
    A still (no clock). g: "still" | "lean" (in toward the stage, a hand at the mouth) | "clap" | "fist1" | "chin" (an
    elbow on the table, the chin on the fist). rim: the stage's light along the top edges (the person drawn once in the
    rim tone a hair higher, then in his own tone)."""
    r = 0.105 * h
    ys = -h + 2 * r + 0.04 * h
    sw = w * 0.5
    lean = {"lean": 0.16 * facing, "clap": 0.0, "fist1": -0.03 * facing, "chin": 0.06 * facing}.get(g, 0.02 * math.sin(seed * 9))
    hy = -h + r

    def body(col_, dy=0.0):
        c.save(); c.translate(x, base + dy); c.rotate(lean)
        c.set_source_rgb(*col_)
        c.new_path(); c.move_to(-0.40 * w, 0); c.line_to(-sw, ys + 0.16 * h); c.curve_to(-sw, ys + 0.02 * h, -sw + 0.10 * w, ys, -0.14 * w, ys)
        c.line_to(-0.10 * w, ys - 0.05 * h); c.line_to(0.10 * w, ys - 0.05 * h); c.line_to(0.14 * w, ys)
        c.curve_to(sw - 0.10 * w, ys, sw, ys + 0.02 * h, sw, ys + 0.16 * h); c.line_to(0.40 * w, 0); c.close_path(); c.fill()
        c.save(); c.translate(0, hy); c.scale(r * 0.9, r); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        if hat:
            c.save(); c.translate(0, hy - 0.55 * r); c.scale(1.55 * r, 0.28 * r); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            c.new_path(); c.move_to(-0.86 * r, hy - 0.55 * r); c.curve_to(-0.9 * r, hy - 1.7 * r, -0.2 * r, hy - 1.75 * r, 0, hy - 1.45 * r)
            c.curve_to(0.2 * r, hy - 1.75 * r, 0.9 * r, hy - 1.7 * r, 0.86 * r, hy - 0.55 * r); c.close_path(); c.fill()
        c.set_line_width(0.15 * w); c.set_line_cap(1); c.set_line_join(1)

        def arm(sd, ex, ey, fx, fy):
            c.new_path(); c.move_to(sd * (sw - 0.08 * w), ys + 0.07 * h); c.line_to(ex, ey); c.line_to(fx, fy); c.stroke()
            c.arc(fx, fy, 0.105 * w, 0, 2 * math.pi); c.fill()
        if g == "clap":
            for sd in (-1, 1):
                arm(sd, sd * (sw + 0.06 * w), ys - 0.10 * h, sd * 0.06 * w, ys - 0.36 * h)
        elif g == "fist1":
            sd = 1 if seed < 0.5 else -1
            arm(sd, sd * (sw + 0.10 * w), ys - 0.06 * h, sd * (sw + 0.02 * w), ys - 0.42 * h)
        elif g == "lean":
            arm(facing, facing * (sw + 0.02 * w), ys + 0.03 * h, facing * 0.22 * w, hy + 0.55 * r)
        elif g == "chin":
            arm(-facing, -facing * (sw - 0.02 * w), ys + 0.26 * h, -facing * 0.05 * w, hy + 0.95 * r)
        c.set_line_cap(0); c.set_line_join(0)
        c.restore()
    if side:                                                    # the table lamp's light on the side toward it
        c.save(); c.translate(side[0] * max(1.2, 0.025 * h), 0); body(side[1]); c.restore()
    if rim:
        body(rim, -max(1.0, 0.018 * h))
    body(col)


def _gesture3(i, state):
    u = (i * 0.618) % 1.0
    if state == "throw":                                    # the throw: everyone in toward the stage, frozen
        return "lean" if u < 0.75 else "still"
    if state == "catch":                                    # the catch: applause, a fist or two
        return "clap" if u < 0.6 else "fist1" if u < 0.8 else "still"
    return "chin" if u < 0.25 else "still"


def patrons3(k):
    """v3 patrons (Tomas 30 Nov: "triangles and balls, not convincing"): Noir 3's people at the tables, three depths
    (a far row along the stage, the tables' far and near sitters), the farther the paler and smaller, overlapping, a
    fedora on two in three, the stage's rim on their top edges; their gesture follows the act (PATRON_STATE)."""
    c = k.c
    state = PATRON_STATE[0]
    tables = [(150, 590), (250, 604)] if PANEL[0] else [(150, 590), (270, 604), (390, 588)]
    n = 0
    for j, x in enumerate((92, 130, 196, 226, 292, 330, 404)):                       # the far row, by the stage's edge
        tone = 0.24 + 0.03 * ((j * 0.419) % 1.0)
        _person3(c, x, 600, 62 * (0.92 + 0.16 * ((j * 0.53) % 1.0)), 24, j % 3 != 1, _gesture3(n, state),
                 (tone, tone, tone + 0.02), rim=(0.56, 0.55, 0.53), facing=1 if x < 250 else -1, seed=(j * 0.27) % 1.0); n += 1
    for i, (x, y) in enumerate(tables):
        for dx, dy, hh, ww, tone in ((-6, -14, 80, 30, 0.14), (-30, 4, 92, 35, 0.06), (28, 2, 90, 34, 0.07)):
            k_ = i * 3 + int(dx > 0) + (dx == -6) * 2
            _person3(c, x + dx, y + 40 + dy, hh * (0.94 + 0.1 * ((k_ * 0.53) % 1.0)), ww, k_ % 3 != 1, _gesture3(n, state),
                     (tone, tone, tone + 0.02), rim=(0.50, 0.49, 0.47), facing=1 if x + dx < 250 else -1, seed=(k_ * 0.27) % 1.0,
                     side=((1 if dx < 0 else -1), (0.62, 0.58, 0.50)) if dx != -6 else None); n += 1
        small_table(k, x, y, 0.9, lamp=True)


def patrons(k):
    """Zone F: three tables, black silhouettes at them, every head to the stage (the act owns the room)."""
    if PATRONS3[0] and V2[0]:
        return patrons3(k)
    c = k.c
    r = random.Random(8)
    tables = ([(150, 590), (250, 604)] if PANEL[0] else [(150, 590), (270, 604), (390, 588)]) if V2[0] else PATRON_TABLES          # v2: on an arc round the stage
    for i, (x, y) in enumerate(tables):
        for dx in (-26, 24):
            px_, py_ = x + dx, y - 8
            c.set_source_rgb(0.03, 0.03, 0.04)
            c.save(); c.translate(px_, py_ - 34); c.scale(9, 10); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            c.new_path(); c.move_to(px_ - 16, py_ + 10); c.curve_to(px_ - 16, py_ - 18, px_ + 16, py_ - 18, px_ + 16, py_ + 10)
            c.close_path(); c.fill()
            c.set_source_rgba(0.75, 0.75, 0.78, 0.6); c.set_line_width(1.2)                              # the stage's rim on them
            c.new_path(); c.arc(px_, py_ - 34, 9.5, math.pi * 1.1, math.pi * 1.7); c.stroke()
        small_table(k, x, y, 0.9, lamp=True)


def mom_table(k):
    """Zone E: a small round table, its lamp, an empty chair (the granny comes in 5.4). v2: the top's edge lit, the
    chair clear (where she will sit)."""
    if not V2[0]:
        small_table(k, MOM_TABLE[0], MOM_TABLE[1], 1.25, lamp=True, chair=1)
    if V2[0]:
        c = k.c
        x, y = MOM_TABLE2
        small_table(k, x, y, 1.05, lamp=True)
        cx0 = x - 50                                                         # v2e: a plain chair (the bentwood read as "a hook")
        st.poly(k, [(cx0 - 14, y - 40), (cx0 + 14, y - 40), (cx0 + 14, y - 2), (cx0 - 14, y - 2)], (0.40, 0.29, 0.19), 1.6)   # its back
        st.poly(k, [(cx0 - 16, y - 2), (cx0 + 16, y - 2), (cx0 + 18, y + 6), (cx0 - 18, y + 6)], (0.50, 0.37, 0.24), 1.4)    # its seat
        c.set_source_rgb(*INK); c.set_line_width(3)
        for lx_ in (cx0 - 14, cx0 + 14):
            c.move_to(lx_, y + 6); c.line_to(lx_, y + 36); c.stroke()
        c.save(); c.translate(x, y); c.scale(1.05 * 30, 1.05 * 7); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.85, 0.80, 0.68, 0.9); c.set_line_width(2.4); c.stroke()



def booth_back(k):
    """Zone B, behind the people: the curved banquette's high velvet back, buttoned."""
    c = k.c
    x0, x1, top, seat = BOOTH["x0"], BOOTH["x1"], BOOTH["top"], BOOTH["seat"]
    c.new_path(); c.move_to(x0, seat); c.line_to(x0, top + 30); c.curve_to(x0 + 60, top - 16, x1 - 60, top - 16, x1, top + 30)
    c.line_to(x1, seat); c.close_path()
    c.set_source_rgb(*VELVET); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(*VELVET_D)
    for j, yy in enumerate(range(top + 30, seat - 10, 34)):
        for i in range(7):
            xx = x0 + 26 + i * 48 + (24 if j % 2 else 0)
            if xx < x1 - 10:
                c.arc(xx, yy, 2.6, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.75, 0.75, 0.78, 0.7); c.set_line_width(2)                                      # its rim, from the stage
    c.new_path(); c.move_to(x0, top + 30); c.curve_to(x0 + 60, top - 16, x1 - 60, top - 16, x1, top + 30); c.stroke()


def booth_outer(k):
    """v2, H1: the booth seen from behind (its people face the stage). v2c: the SAME banquette as the reverse's
    (rev_booth_back): a symmetric arched crest, the rolled armrests at both ends, the same width; from behind it is plain
    velvet (the buttons are on the inside), one seam; the lion over Father's place (as in the reverse)."""
    c = k.c
    x0, x1, top = 64, 460, 790                                                  # v2f: wider (closer than R1's): "one armchair" twice
    crest = ((x0, top + 40), (x0 + 40, top - 20), (x1 - 40, top - 20), (x1, top + 40))     # rev_booth_back's arch
    for sx in (x0 - 10, x1 + 10):                                                            # the rolled armrests' backs
        st.poly(k, [(sx - 20, top + 120), (sx + 20, top + 120), (sx + 22, 1000), (sx - 22, 1000)], VELVET_D, 2.0)
        c.new_path(); c.save(); c.translate(sx, top + 120); c.scale(20, 10); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*VELVET); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.new_path(); c.move_to(x0, 1000); c.line_to(*crest[0]); c.curve_to(*crest[1], *crest[2], *crest[3])
    c.line_to(x1, 1000); c.close_path()
    c.set_source_rgb(*VELVET_D); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.new_path(); c.move_to(*crest[0]); c.curve_to(*crest[1], *crest[2], *crest[3])               # the rolled top
    c.set_source_rgb(*VELVET); c.set_line_width(16); c.stroke()
    c.set_source_rgba(0.75, 0.75, 0.78, 0.6); c.set_line_width(2)
    c.new_path(); c.move_to(crest[0][0], crest[0][1] - 8); c.curve_to(crest[1][0], crest[1][1] - 8, crest[2][0], crest[2][1] - 8, x1, crest[3][1] - 8); c.stroke()
    c.set_source_rgb(0.10, 0.09, 0.11); c.set_line_width(2)                                          # one seam
    c.new_path(); c.move_to(x0, top + 120); c.curve_to(x0 + 40, top + 60, x1 - 40, top + 60, x1, top + 120); c.stroke()
    g = cairo.LinearGradient(0, top + 60, 0, 1000)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.new_path(); c.rectangle(x0, top + 40, x1 - x0, 1000); c.set_source(g); c.fill()
    if not PANEL[0]:
        lion(k, LION_X[0], top + 22, 1.0)                                                              # on the crest's face, clear of his head


LAMP_POOL = [False]                                             # opt-in: the lamp's pool only (the lamp out of shot)
LAMP_V2 = [False]                                               # opt-in (Noir 5, 30 Nov): the shade the right way up


def table_lamp(k, x, y, s=1.0, glow=1.0):
    """v2j: the booth's lamp stands on its table (seen from both sides the same; the arm from the wall read as a hook
    and could not be seen from H1): a dark stem, a pleated shade, warm light on the table and the faces."""
    c = k.c
    if LAMP_POOL[0]:                                                # Noir 5, 5.8's close (cold: the shade under the Client's
        c.save(); c.translate(x, y + 2); c.scale(46 * s, 9 * s)       # chin read "a bib, a beard" 2/2): its light only
        g_ = cairo.RadialGradient(0, 0, 0.05, 0, 0, 1.0); g_.add_color_stop_rgba(0, 1, 0.92, 0.72, 0.42); g_.add_color_stop_rgba(1, 1, 0.92, 0.72, 0)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g_); c.fill(); c.restore()
        return
    if LAMP_V2[0]:                                                  # Noir 5 review 30 Nov: the shade read "a cocktail
        c.save(); c.translate(x, y); c.scale(s, s)                  # glass" (3 cold viewers): narrow on top, wide below,
        st.poly(k, [(-10, 0), (10, 0), (7, -4), (-7, -4)], (0.10, 0.10, 0.11), 1.2)   # the bulb lit under it, a pool
        c.set_source_rgb(0.10, 0.10, 0.11); c.set_line_width(3); c.move_to(0, -4); c.line_to(0, -22); c.stroke()
        c.save(); c.translate(0, 2); c.scale(46, 9)
        g_ = cairo.RadialGradient(0, 0, 0.05, 0, 0, 1.0); g_.add_color_stop_rgba(0, 1, 0.92, 0.72, 0.42); g_.add_color_stop_rgba(1, 1, 0.92, 0.72, 0)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g_); c.fill(); c.restore()
        c.new_path(); c.arc(0, -24, 4.2, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.97, 0.86); c.fill()
        st.poly(k, [(-7, -42), (7, -42), (17, -24), (-17, -24)], (0.88, 0.82, 0.66), 1.4)
        c.set_source_rgba(0.70, 0.62, 0.46, 0.8); c.set_line_width(1)
        for dx in (-8, -3, 3, 8):
            c.move_to(dx * 0.45, -41); c.line_to(dx, -25); c.stroke()
        c.restore()
        _glow(c, x, y - 22 * s, 90 * s, WARM, 0.36 * glow)
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    st.poly(k, [(-9, 0), (9, 0), (6, -4), (-6, -4)], (0.10, 0.10, 0.11), 1.2)
    c.set_source_rgb(0.10, 0.10, 0.11); c.set_line_width(3); c.move_to(0, -4); c.line_to(0, -26); c.stroke()
    st.poly(k, [(-9, -24), (9, -24), (16, -42), (-16, -42)], (0.88, 0.82, 0.66), 1.4)
    c.set_source_rgba(0.70, 0.62, 0.46, 0.8); c.set_line_width(1)
    for dx in (-8, -3, 3, 8):
        c.move_to(dx * 0.6, -25); c.line_to(dx, -41); c.stroke()
    c.restore()
    _glow(c, x, y - 30 * s, 90 * s, WARM, 0.32 * glow)


def h1_table(k, lamp_x=None):
    """v2g: the booth's table seen from behind the sofa: beyond the sitters, between them and the stage (its glass top's
    far edge lit by the stage), mostly hidden by their heads."""
    c = k.c
    cx, cy, rx, ry = 262, 716, 150, 16
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*GLASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.set_source_rgba(0.85, 0.85, 0.90, 0.6); c.set_line_width(2)
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 0.95, math.pi * 1.1, math.pi * 1.9); c.restore(); c.stroke()
    _glow(c, cx, cy - 20, 120, WARM, 0.18, sy=0.4)
    table_lamp(k, cx if lamp_x is None else lamp_x, cy - 2, 1.0)                           # v2j: the booth's lamp ON its table
                                                                                            # (the glasses and keys are behind the heads here)


def lion(k, x, y, s=1.0):
    """The lion medallion: a dark metal roundel, a lion's head in relief (mane, muzzle), lit at one edge. Not gold."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, 0, 24, 0, 2 * math.pi); c.set_source_rgb(0.20, 0.20, 0.22); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.new_path(); c.arc(0, 0, 20, 0, 2 * math.pi); c.set_source_rgb(0.36, 0.35, 0.36); c.set_line_width(1.6); c.stroke()
    for i in range(14):                                                                               # the mane
        a = 2 * math.pi * i / 14
        c.new_path(); c.move_to(math.cos(a) * 8, math.sin(a) * 8); c.line_to(math.cos(a + 0.2) * 16, math.sin(a + 0.2) * 16)
        c.line_to(math.cos(a - 0.1) * 15, math.sin(a - 0.1) * 15); c.close_path(); c.set_source_rgb(0.42, 0.41, 0.42); c.fill()
    c.new_path(); c.arc(0, 1, 8, 0, 2 * math.pi); c.set_source_rgb(0.48, 0.47, 0.48); c.fill()        # the face
    c.set_source_rgb(0.12, 0.12, 0.13)
    for sx in (-3, 3):
        c.new_path(); c.arc(sx, -1, 1.2, 0, 2 * math.pi); c.fill()
    c.new_path(); c.move_to(-2.5, 4); c.line_to(2.5, 4); c.line_to(0, 6.5); c.close_path(); c.fill()
    c.set_source_rgba(0.9, 0.9, 0.92, 0.7); c.set_line_width(1.6); c.new_path(); c.arc(0, 0, 23, math.pi * 1.1, math.pi * 1.6); c.stroke()
    c.restore()


def lamp_arm(k, glow=1.0):
    """v2: the booth lamp on a dark metal arm from the banquette's crest, over the table beyond it (no ceiling cord:
    it read as a line through the whole room)."""
    c = k.c
    bx, by = 380, 660
    c.set_source_rgb(0.08, 0.08, 0.09); c.set_line_width(4); c.set_line_cap(1)
    c.move_to(bx, by); c.curve_to(bx + 4, by - 80, bx - 10, by - 120, bx - 34, by - 108); c.stroke(); c.set_line_cap(0)
    lx, ly = bx - 34, by - 104
    st.poly(k, [(lx - 10, ly - 4), (lx + 10, ly - 4), (lx + 20, ly + 12), (lx - 20, ly + 12)], (0.22, 0.24, 0.22), 1.4)
    _glow(c, lx, ly + 30, 70, WARM, 0.35 * glow)


def lamp(k, y=None, glow=1.0):
    """Zone B: the booth's low lamp on its cord (6.4: pulled down over the chair, y lower)."""
    c = k.c
    lx, ly = LAMP if y is None else (LAMP[0], y)
    c.set_source_rgb(0.07, 0.07, 0.08); c.set_line_width(1.0); c.move_to(lx, -20); c.line_to(lx, ly - 14); c.stroke()   # dark: it read as a glitch
    st.poly(k, [(lx - 14, ly - 14), (lx + 14, ly - 14), (lx + 30, ly + 8), (lx - 30, ly + 8)], (0.22, 0.24, 0.22), 1.6)
    c.set_source_rgb(*WARM_HI); c.new_path(); c.arc(lx, ly + 8, 6, 0, math.pi); c.fill()
    g = cairo.LinearGradient(0, ly + 8, 0, ly + 150)
    g.add_color_stop_rgba(0, *WARM, 0.42 * glow); g.add_color_stop_rgba(1, *WARM, 0.0)
    c.set_source(g); c.new_path(); c.move_to(lx - 30, ly + 8); c.line_to(lx + 30, ly + 8); c.line_to(lx + 120, ly + 150)
    c.line_to(lx - 120, ly + 150); c.close_path(); c.fill()


def seat_front(k):
    """Zone B: the banquette's front (the seat's velvet face), over the seated people's legs, under the table."""
    c = k.c
    x0, x1 = 24, BOOTH["x1"]
    st.poly(k, [(x0, 780), (x1, 780), (x1 + 6, 900), (x0 - 6, 900)], VELVET_D, 2.0)
    c.set_source_rgb(*VELVET); c.set_line_width(2)
    for xx in range(x0 + 20, x1, 36):
        c.move_to(xx, 786); c.line_to(xx + 2, 894); c.stroke()
    c.set_source_rgba(0.75, 0.75, 0.78, 0.6); c.set_line_width(2); c.move_to(x0, 781); c.line_to(x1, 781); c.stroke()


def booth_table(k, glasses=True, keys=True):
    """Zone B, in front of the people: the dark glass table, two glasses, Father's keys (gold: the keys are the accent;
    drawn with the people, not here)."""
    c = k.c
    cx, cy, rx, ry = BOOTH["table"]
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*GLASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgba(1, 0.95, 0.85, 0.35); c.set_line_width(2)
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 0.92, math.pi * 1.1, math.pi * 1.6); c.restore(); c.stroke()
    st.poly(k, [(cx - 10, cy + ry), (cx + 10, cy + ry), (cx + 14, cy + ry + 70), (cx - 14, cy + ry + 70)], (0.05, 0.05, 0.06), 1.6)
    if glasses:
        for gx in (cx - 44, cx + 38):                                                                 # two glasses
            st.poly(k, [(gx - 8, cy - 30), (gx + 8, cy - 30), (gx + 3, cy - 12), (gx - 3, cy - 12)], (0.85, 0.88, 0.92), 1.2)
            c.set_source_rgb(0.85, 0.88, 0.92); c.set_line_width(2); c.move_to(gx, cy - 12); c.line_to(gx, cy - 4); c.stroke()
            c.move_to(gx - 6, cy - 3); c.line_to(gx + 6, cy - 3); c.stroke()
            c.set_source_rgba(0.55, 0.50, 0.40, 0.8); c.new_path(); c.move_to(gx - 6, cy - 24); c.line_to(gx + 6, cy - 24)
            c.line_to(gx + 3, cy - 13); c.line_to(gx - 3, cy - 13); c.close_path(); c.fill()


def keys(k, x, y, s=1.0, gold=None):
    """Father's keys (v2, the review: "a rosette"): ONE big ring, four keys hanging apart, the front one a big classic
    key with clear teeth, one glint (mom_on5.GOLD_NOW: the dream's gold)."""
    import mom_on5 as m5
    G, GD, GH = gold or m5.GOLD_NOW[0]
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(3.6); c.arc(0, 0, 10, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(*G); c.set_line_width(2.2); c.arc(0, 0, 10, 0, 2 * math.pi); c.stroke()

    def key(ang, ln, big=False):
        c.save(); c.translate(math.sin(ang) * 10, math.cos(ang) * 10); c.rotate(-ang)
        r = 6.5 if big else 4.6
        c.new_path(); c.arc(0, r, r, 0, 2 * math.pi); c.set_source_rgb(*(G if big else GD)); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
        c.new_path(); c.arc(0, r, r * 0.38, 0, 2 * math.pi); c.set_source_rgb(0.08, 0.08, 0.08); c.fill()
        w = 2.6 if big else 1.8
        y0 = 2 * r
        c.new_path(); c.move_to(-w, y0); c.line_to(w, y0); c.line_to(w, y0 + ln)
        if big:                                                     # the teeth: three, clear
            c.line_to(w + 6, y0 + ln); c.line_to(w + 6, y0 + ln - 4); c.line_to(w + 3, y0 + ln - 4); c.line_to(w + 3, y0 + ln - 7)
            c.line_to(w + 6, y0 + ln - 7); c.line_to(w + 6, y0 + ln - 11); c.line_to(w, y0 + ln - 11)
        else:
            c.line_to(w + 3, y0 + ln - 2); c.line_to(w, y0 + ln - 5)
        c.line_to(w, y0 + 4); c.line_to(-w, y0 + 4); c.close_path()
        c.set_source_rgb(*(G if big else GD)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()
        c.restore()
    for a, ln in ((-0.8, 14), (-0.3, 17), (0.75, 15)):
        key(a, ln)
    key(0.2, 22, big=True)
    c.set_source_rgba(1, 1, 1, 0.95); c.arc(-6, -6, 2.2, 0, 2 * math.pi); c.fill()              # the glint
    c.restore()


def chair(k):
    """Zone G (6.4): the bentwood chair in front of the booth, its back to the booth."""
    c = k.c
    x, y = CHAIR
    for (col, w) in ((INK, 9), ((0.45, 0.32, 0.20), 6)):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
        c.move_to(x - 40, y - 150); c.curve_to(x - 50, y - 100, x - 46, y - 60, x - 40, y)
        c.move_to(x + 40, y - 150); c.curve_to(x + 50, y - 100, x + 46, y - 60, x + 40, y)
        c.move_to(x - 40, y - 150); c.curve_to(x - 20, y - 170, x + 20, y - 170, x + 40, y - 150)
        c.move_to(x - 44, y - 70); c.line_to(x + 44, y - 70)
        c.stroke()
    c.set_line_cap(0)


# ---- the REVERSE (v2, Tomas 29 Nov: "H1 from behind, the faces in the reverse"): the hall seen from the stage ---------
# The 180: what H1 sees on its left is on the right here. The booth stands against the hall's rear wall, frontal: Father
# (left), the Client (right), the table before them, the banquette's high back behind them with the lion on its crest.
# The entrance is on the right wall, nearer to us than the booth (Sofia comes in there and crosses to the booth); the
# cloakroom on the left wall; Mom's table to the booth's left. The light: the stage's spill from behind the camera (warm,
# low) and the booth lamp on its arm. The guards stand at the booth's ends facing the hall: here we see their backs.
NO_VIG = [False]                                             # v2i: the caller paints the vignette after the grey pass (it greyed the hoops)
PANEL = [False]                                              # v2g (the second review): the tall arched back is a PANEL on the rear
                                                             # wall (the lion, the lamp's arm); the sofa's back is low from both
                                                             # sides (the seated heads over it), as in H1
R_SOFA_CREST = 480
REV_GLASSES = [True]                                            # off: the shot draws its own glasses (5.2 v6)
R_BOOTH = dict(x0=118, x1=422, crest=338, seat=520, table=(270, 566, 132, 26))
R_MOM = (46, 556)
R_LAMP = (250, 404)
R_CAMS = {"R1": (270, 480, 1.0),       # the booth frontal, the entrance at the right: 5.2 (Sofia in), 5.7, 6.2
          "R2": (270, 470, 1.65),      # Father and the Client: 5.5, 5.6, 6.3
          "R3": (214, 470, 2.3)}       # Father alone (the keys by his hand): 5.8, 6.7
R_HOME = {"father": (222, 0.56), "client": (308, 0.45), "guard_l": (56, 600, 0.36), "guard_r": (488, 600, 0.36),
          "sofia_door": (432, 662, 0.44), "sofia_booth": (380, 590, 0.46)}
R_LION = [222]                                                 # over Father (the cold test: whoever sits under it is the boss)


def rev_shell(k):
    """The room turned round: shell and doors mirrored (the entrance comes to the right wall), the rear wall panelled."""
    c = k.c
    c.save(); c.translate(540, 0); c.scale(-1, 1)
    REV[0] = True
    try:
        shell(k); doors(k)
    finally:
        REV[0] = False
    c.restore()
    x0, top, x1, foot = BACK
    st.poly(k, [(x0, top), (x1, top), (x1, foot), (x0, foot)], WALL, 1.6)                          # the rear wall
    for i in range(5):                                                                              # tall panels
        a = x0 + 8 + i * (x1 - x0 - 16) / 5
        st.poly(k, [(a + 6, top + 20), (a + (x1 - x0 - 16) / 5 - 6, top + 20), (a + (x1 - x0 - 16) / 5 - 6, foot - 90), (a + 6, foot - 90)],
                (0.17, 0.15, 0.15), 1.0)
    st.poly(k, [(x0, foot - 80), (x1, foot - 80), (x1, foot), (x0, foot)], WALL_D, 1.4)              # the dado
    for sx in (x0 + 30, x1 - 30):                                                                    # two sconces
        _glow(c, sx, 250, 40, WARM, 0.35)
        c.set_source_rgb(*WARM_HI); c.arc(sx, 250, 4, 0, 2 * math.pi); c.fill()


def rev_booth_back(k):
    """The banquette frontal: its high buttoned back, curved at the crest, the lion on it."""
    c = k.c
    b = R_BOOTH
    x0, x1, cr, seat = b["x0"], b["x1"], b["crest"], b["seat"]
    c.new_path(); c.move_to(x0 - 10, seat + 20); c.line_to(x0 - 10, cr + 40); c.curve_to(x0 + 40, cr - 20, x1 - 40, cr - 20, x1 + 10, cr + 40)
    c.line_to(x1 + 10, seat + 20); c.close_path()
    c.set_source_rgb(*VELVET); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgb(*VELVET_D)
    for j, yy in enumerate(range(cr + 46, seat, 34)):
        for i in range(8):
            xx = x0 + 14 + i * 40 + (20 if j % 2 else 0)
            if xx < x1 - 6:
                c.new_path(); c.arc(xx, yy, 2.6, 0, 2 * math.pi); c.fill()
    for sx in (x0 - 10, x1 + 10):                                                                    # the armrests: rolled ends
        st.poly(k, [(sx - 18, seat - 40), (sx + 18, seat - 40), (sx + 20, seat + 60), (sx - 20, seat + 60)], VELVET_D, 2.0)
        c.new_path(); c.save(); c.translate(sx, seat - 40); c.scale(18, 9); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*VELVET); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.set_source_rgba(0.95, 0.85, 0.65, 0.45); c.set_line_width(3)                                   # the lamp's light on the crest
    c.new_path(); c.move_to(x0 + 20, cr + 18); c.curve_to(x0 + 60, cr - 8, x1 - 60, cr - 8, x1 - 20, cr + 18); c.stroke()
    lion(k, R_LION[0], cr - 2, 1.05)


def rev_panel(k):
    """v2h: the booth's wall panel, plainly ON THE WALL (the round test read the arch as the sofa's own back): a
    rectangular moulded frame, dark velvet inside, its foot well above the sofa (wall shows between), the lion on it over
    Father's place; the lamp's arm comes out of it."""
    c = k.c
    b = R_BOOTH
    x0, x1, top, bot = b["x0"] + 30, b["x1"] - 30, 300, 410
    st.poly(k, [(x0 - 10, top - 10), (x1 + 10, top - 10), (x1 + 10, bot + 10), (x0 - 10, bot + 10)], (0.40, 0.33, 0.25), 2.2)   # the frame
    st.poly(k, [(x0, top), (x1, top), (x1, bot), (x0, bot)], VELVET_D, 1.6)
    c.set_source_rgba(0.95, 0.85, 0.65, 0.35); c.set_line_width(2)
    c.move_to(x0 - 10, bot + 10); c.line_to(x1 + 10, bot + 10); c.stroke()
    c.set_source_rgb(*VELVET)
    for j, yy in enumerate(range(top + 18, bot - 6, 26)):
        for i in range(9):
            xx = x0 + 16 + i * 28 + (14 if j % 2 else 0)
            if xx < x1 - 10:
                c.new_path(); c.arc(xx, yy, 2.2, 0, 2 * math.pi); c.fill()
    lion(k, R_LION[0], top + 24, 0.95)


def rev_sofa_back(k):
    """v2g: the sofa's back from the front: low (to the sitters' shoulders), plain velvet with pleats, the rolled
    armrests at both ends (the same banquette H1 sees from behind)."""
    c = k.c
    b = R_BOOTH
    x0, x1, seat = b["x0"], b["x1"], b["seat"]
    cr = R_SOFA_CREST
    c.new_path(); c.move_to(x0 - 10, seat + 20); c.line_to(x0 - 10, cr + 10); c.curve_to(x0 + 40, cr - 8, x1 - 40, cr - 8, x1 + 10, cr + 10)
    c.line_to(x1 + 10, seat + 20); c.close_path()
    c.set_source_rgb(*VELVET); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgb(*VELVET_D); c.set_line_width(2)
    for xx in range(x0 + 16, x1, 30):
        c.move_to(xx, cr + 6); c.line_to(xx, seat + 16); c.stroke()
    for sx in (x0 - 10, x1 + 10):
        st.poly(k, [(sx - 18, seat - 30), (sx + 18, seat - 30), (sx + 20, seat + 60), (sx - 20, seat + 60)], VELVET_D, 2.0)
        c.new_path(); c.save(); c.translate(sx, seat - 30); c.scale(18, 9); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*VELVET); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()


def rev_lamp(k, glow=1.0):
    """The booth lamp on a straight swing arm out of the banquette's back (a post, an elbow, a drop), over the table
    between Father and the Client (the curved arm read as a hook)."""
    c = k.c
    lx, ly = R_LAMP
    px = lx + 44
    c.set_source_rgb(0.06, 0.06, 0.07); c.set_line_width(4); c.set_line_cap(1)
    c.move_to(px, 330 if PANEL[0] else R_BOOTH["crest"] + 30); c.line_to(px, ly - 66); c.line_to(lx, ly - 40); c.line_to(lx, ly - 18); c.stroke()
    c.set_line_cap(0)
    c.new_path(); c.arc(px, ly - 66, 4, 0, 2 * math.pi); c.fill()                                    # the elbow's joint
    st.poly(k, [(lx - 10, ly - 20), (lx + 10, ly - 20), (lx + 22, ly), (lx - 22, ly)], (0.22, 0.24, 0.22), 1.4)
    c.set_source_rgba(*WARM_HI, 0.9); c.new_path(); c.save(); c.translate(lx, ly); c.scale(20, 3); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.fill()
    _glow(c, lx, ly + 40, 110, WARM, 0.30 * glow)


def rev_front(k):
    """In front of the people: the seat's front, the table (two glasses), the stage's warm spill from behind us."""
    c = k.c
    b = R_BOOTH
    x0, x1, seat = b["x0"], b["x1"], b["seat"]
    sf_h = 132                                                                     # v2j: the seat's cushion only
    st.poly(k, [(x0, seat), (x1, seat), (x1 + 6, seat + sf_h), (x0 - 6, seat + sf_h)], (0.09, 0.085, 0.10), 2.0)   # the seat's front
    c.set_source_rgba(0.22, 0.21, 0.24, 0.45 if PANEL[0] else 0.9); c.set_line_width(2)
    for xx in range(x0 + 18, x1, 30 if not PANEL[0] else 46):                                        # its pleats
        c.move_to(xx, seat + 6); c.line_to(xx + 1, seat + sf_h - 4); c.stroke()
    c.set_source_rgba(0.75, 0.75, 0.78, 0.5); c.set_line_width(2); c.move_to(x0, seat + 1); c.line_to(x1, seat + 1); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.45); c.new_path(); c.save(); c.translate(270, seat + sf_h + 2); c.scale(170, 10); c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore(); c.fill()                                                                            # its contact shadow
    cx, cy, rx, ry = b["table"]
    if PANEL[0]:
        cy = 540                                                                                       # at the sitters' waists
    st.poly(k, [(cx - 10, cy), (cx + 10, cy), (cx + 14, cy + (100 if PANEL[0] else 70)), (cx - 14, cy + (100 if PANEL[0] else 70))], (0.05, 0.05, 0.06), 1.6)
    c.save(); c.translate(cx, cy + 7); c.scale(rx, ry); c.arc(0, 0, 1, 0, math.pi); c.restore()      # its thickness
    c.line_to(cx - rx, cy); c.set_source_rgb(0.16, 0.15, 0.15); c.fill()
    c.save(); c.translate(cx, cy + 7); c.scale(rx, ry); c.arc(0, 0, 1, 0, math.pi); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*GLASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgba(1, 0.92, 0.75, 0.55); c.set_line_width(2.4)                                    # the table's lit edge
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 0.96, math.pi * 1.05, math.pi * 1.95); c.restore(); c.stroke()
    if PANEL[0]:
        table_lamp(k, cx, cy - 2, 1.0)
    for gx in ((cx - 56, cx + 64) if REV_GLASSES[0] else ()):
        st.poly(k, [(gx - 8, cy - 30), (gx + 8, cy - 30), (gx + 3, cy - 12), (gx - 3, cy - 12)], (0.85, 0.88, 0.92), 1.2)
        c.set_source_rgb(0.85, 0.88, 0.92); c.set_line_width(2); c.move_to(gx, cy - 12); c.line_to(gx, cy - 4); c.stroke()
        c.move_to(gx - 6, cy - 3); c.line_to(gx + 6, cy - 3); c.stroke()


def rev_patrons(k):
    """v2h: the patrons between the booth and the stage, seen from the stage side: near us, dark, their faces to us
    (to the stage), two small tables (H1 sees them on its left; here on the right)."""
    c = k.c
    for (x, y, sc) in ((330, 820, 1.6), (470, 860, 1.8)):
        for dx in (-34, 30):
            px_, py_ = x + dx * sc / 1.6, y - 8
            c.set_source_rgb(0.03, 0.03, 0.04)
            c.save(); c.translate(px_, py_ - 50 * sc / 1.6); c.scale(14 * sc / 1.6, 15 * sc / 1.6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            w = 26 * sc / 1.6
            c.new_path(); c.move_to(px_ - w, py_ + 20); c.curve_to(px_ - w, py_ - 30 * sc / 1.6, px_ + w, py_ - 30 * sc / 1.6, px_ + w, py_ + 20)
            c.close_path(); c.fill()
        small_table(k, x, y, sc * 0.9, lamp=True)


def rev_spill(c):
    """The stage's light from behind the camera: warm and low, on the booth; the room's edges fall away."""
    g = cairo.RadialGradient(270, 980, 80, 270, 640, 560)
    g.add_color_stop_rgba(0, *WARM, 0.0); g.add_color_stop_rgba(0.6, *WARM, 0.05); g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    c.set_source(g); c.rectangle(-60, -60, 660, 1080); c.fill()


def rev_draw(c, layer="all"):
    """The reverse's set. layer "back": room, Mom's table, the banquette, the lamp; "front": seat front and table."""
    from kit import Ctx
    k = Ctx(c, 0)
    if layer in ("all", "back"):
        rev_shell(k)
        mx, my = (64, 880) if PANEL[0] else R_MOM                         # v2j: nearer the stage than the patrons, as in H1
        small_table(k, mx, my, 1.15 if not PANEL[0] else 1.7, lamp=True, chair=None if PANEL[0] else -1)
        if PANEL[0]:                                                          # its plain chair, on the far side (H1: its left)
            cx0 = mx + 80
            st.poly(k, [(cx0 - 20, my - 60), (cx0 + 20, my - 60), (cx0 + 20, my - 2), (cx0 - 20, my - 2)], (0.40, 0.29, 0.19), 1.6)
            st.poly(k, [(cx0 - 24, my - 2), (cx0 + 24, my - 2), (cx0 + 26, my + 10), (cx0 - 26, my + 10)], (0.50, 0.37, 0.24), 1.4)
        sc_ = 1.15 if not PANEL[0] else 1.7
        c.save(); c.translate(mx, my); c.scale(sc_ * 30, sc_ * 7); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.85, 0.80, 0.68, 0.9); c.set_line_width(2.4); c.stroke()
        if PANEL[0]:
            rev_panel(k); rev_sofa_back(k)
        else:
            rev_booth_back(k)
        if not PANEL[0]:
            rev_lamp(k)
    if layer in ("all", "front"):
        rev_front(k)
        if PANEL[0] and layer == "patrons":
            pass
        rev_spill(c)
        vignette(c)


def rev_frame(cam="R1", scale=1):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * scale, 960 * scale)
    c = cairo.Context(s); c.scale(scale, scale); view(c, *R_CAMS[cam]); rev_draw(c)
    return s


def mist(c):
    """The dream's haze in the spot's beam and over the room (thin)."""
    g = cairo.LinearGradient(0, 100, 0, 640)
    g.add_color_stop_rgba(0, 0.7, 0.72, 0.78, 0.0); g.add_color_stop_rgba(0.5, 0.7, 0.72, 0.78, 0.10); g.add_color_stop_rgba(1, 0.7, 0.72, 0.78, 0.0)
    c.set_source(g); c.rectangle(-40, 100, 620, 540); c.fill()


def vignette(c):
    g = cairo.RadialGradient(270, 520, 220, 270, 520, 640)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.set_source(g); c.rectangle(-60, -60, 660, 1080); c.fill()


def draw(c, t=0.0, chair_=False, layer="all"):
    """The clean set. layer "back": everything behind the people; "front": the booth's table and the vignette only."""
    from kit import Ctx
    k = Ctx(c, 0)
    if V2[0]:                                                  # v2: H1 sees the booth from behind (its people face the stage)
        if layer in ("all", "back"):
            shell(k); stage(k); pilasters(k); doors(k); mist(c)
            if PATRONS3[0]:                                    # v3: Mom's table and chair are nearer the stage: under the patrons
                mom_table(k); patrons(k)
            else:
                patrons(k); mom_table(k)
            if PANEL[0]:
                h1_table(k)
            if chair_:
                chair(k)
        if layer in ("all", "front"):
            booth_outer(k)
            if not NO_VIG[0]:
                vignette(c)
        return
    if layer in ("all", "back"):
        shell(k); stage(k); doors(k); mist(c); patrons(k); mom_table(k); booth_back(k); lamp(k)
        if chair_:
            chair(k)
    if layer in ("all", "front"):
        seat_front(k)
        booth_table(k)
        vignette(c)


def frame(cam="H1", scale=2, t=0.0):
    cam = CAMS[cam] if isinstance(cam, str) else cam
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * scale, 960 * scale); c = cairo.Context(s)
    c.scale(scale, scale); c.save(); view(c, *cam); draw(c, t); c.restore()
    return s


if __name__ == "__main__":
    import on5_board as ob
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    for cam in ("H1",):
        s = frame(cam); s.write_to_png("%s/on5_cabaret_%s.png" % (d, cam))
        ob.grey_layer(s, ob.SET_G, ob.SET_FLOOR, []); s.write_to_png("%s/on5_cabaret_%s_dream.png" % (d, cam))
    print("ok")
