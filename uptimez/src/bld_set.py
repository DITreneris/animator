"""The UptimeZ building, the base frame (15 Dec, Tomas: "paruošk man bazinį kadrą ir tada sugeneruosiu kitus shot";
plan: ../series/building-set.md).

A bird's-eye view of the street corner, 9:16, in the series' flat cut-out look: v1's composition (the building big,
6 storeys, the lit top floor one band) with v2's details (glass double doors and a lit UPTIMEZ plate, the car with its
lights on at the door, the café across the corner, the crossings) and a roof terrace for later episodes.

One parallel projection for everything: ground metres (x along the front, y back into the block, z up) to the 540 x 960
frame, so every later shot of this block can be drawn from the same numbers.

  python3 bld_set.py            -> ../series/bld_birdseye_v1_night.png, _day.png, and the sheet with the 270 px tiles
"""
import math
import os

import cairo

INK = (0.16, 0.11, 0.09)
LW = 2.0

K_ = 0.86                             # v1b: a little smaller, so the tower and the café come into the frame
O = (112.0, 600.0)                    # the building's front-bottom-left corner on screen
UX = (18.2 * K_, 4.6 * K_)            # one metre along the front (x)
UY = (9.8 * K_, -10.5 * K_)           # one metre back into the block (y)
UZ = (-0.9 * K_, -18.2 * K_)          # one metre up (z)

W, D, H, FLOOR = 16.0, 10.0, 24.0, 4.0   # the building: front 16 m, depth 10 m, 6 floors of 4 m
TOP_FLOOR = 5                             # UptimeZ: the 6th floor (index 5)


def P(x, y, z=0.0):
    return (O[0] + x * UX[0] + y * UY[0] + z * UZ[0], O[1] + x * UX[1] + y * UY[1] + z * UZ[1])


PAL = {
    "night": dict(bg=(0.16, 0.19, 0.26), road=(0.20, 0.23, 0.31), dash=(0.60, 0.62, 0.66), walk=(0.36, 0.40, 0.48),
                  kerb=(0.29, 0.32, 0.40),
                  front=(0.55, 0.59, 0.67), side=(0.45, 0.49, 0.57), roof=(0.25, 0.28, 0.36), win=(0.17, 0.21, 0.30),
                  lit=(0.97, 0.83, 0.55), frame=(0.40, 0.44, 0.52),
                  brick=(0.53, 0.28, 0.26), brick_s=(0.42, 0.21, 0.20), brick_r=(0.24, 0.20, 0.24),
                  tower=(0.31, 0.35, 0.44), tower_s=(0.25, 0.29, 0.37), tower_r=(0.20, 0.23, 0.30),
                  cafe=(0.19, 0.37, 0.40), cafe_s=(0.15, 0.29, 0.32), cafe_r=(0.20, 0.22, 0.28),
                  block=(0.22, 0.25, 0.32), block_r=(0.21, 0.24, 0.31),
                  deck=(0.36, 0.30, 0.27), rail=(0.52, 0.56, 0.62), plant=(0.22, 0.34, 0.27), box=(0.44, 0.47, 0.54),
                  car=(0.16, 0.20, 0.30), car_glass=(0.30, 0.38, 0.50), light=(1.0, 0.86, 0.55),
                  awning_a=(0.58, 0.30, 0.30), awning_b=(0.78, 0.74, 0.70), plate=(0.98, 0.86, 0.55)),
    "day": dict(bg=(0.80, 0.84, 0.88), road=(0.44, 0.46, 0.50), dash=(0.93, 0.93, 0.90), walk=(0.74, 0.73, 0.70),
                kerb=(0.62, 0.61, 0.59),
                front=(0.84, 0.86, 0.89), side=(0.72, 0.75, 0.80), roof=(0.55, 0.57, 0.61), win=(0.55, 0.69, 0.80),
                lit=(0.55, 0.69, 0.80), frame=(0.62, 0.65, 0.70),
                brick=(0.72, 0.40, 0.34), brick_s=(0.60, 0.32, 0.28), brick_r=(0.45, 0.38, 0.38),
                tower=(0.62, 0.66, 0.72), tower_s=(0.52, 0.56, 0.63), tower_r=(0.50, 0.53, 0.58),
                cafe=(0.30, 0.56, 0.58), cafe_s=(0.24, 0.46, 0.48), cafe_r=(0.50, 0.52, 0.55),
                block=(0.55, 0.57, 0.60), block_r=(0.52, 0.54, 0.58),
                deck=(0.64, 0.50, 0.40), rail=(0.80, 0.82, 0.85), plant=(0.36, 0.55, 0.38), box=(0.74, 0.76, 0.79),
                car=(0.20, 0.25, 0.38), car_glass=(0.55, 0.68, 0.80), light=None,
                awning_a=(0.78, 0.33, 0.32), awning_b=(0.95, 0.92, 0.88), plate=(0.85, 0.74, 0.40)),
}


def poly(c, pts, col, lw=LW, ink=True, alpha=1.0):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgba(*col, alpha)
    if ink:
        c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
    else:
        c.fill()


def quad_ground(x0, y0, x1, y1, z=0.0):
    return [P(x0, y0, z), P(x1, y0, z), P(x1, y1, z), P(x0, y1, z)]


def box(c, x0, y0, x1, y1, h, front, side, top, z0=0.0):
    """a block seen from the front-left-above: its top, front (y0) and right (x1) faces."""
    poly(c, [P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z0 + h), P(x0, y0, z0 + h)], front)
    poly(c, [P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z0 + h), P(x1, y0, z0 + h)], side)
    poly(c, quad_ground(x0, y0, x1, y1, z0 + h), top)


def face_rect(face, a0, a1, z0, z1, const):
    """a rectangle on the front face (face 'f': a along x at y=const) or the right face ('r': a along y at x=const)."""
    if face == "f":
        return [P(a0, const, z0), P(a1, const, z0), P(a1, const, z1), P(a0, const, z1)]
    return [P(const, a0, z0), P(const, a1, z0), P(const, a1, z1), P(const, a0, z1)]


def glow(c, x, y, rx, ry, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, max(rx, ry))
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.save(); c.translate(x, y); c.scale(1, ry / rx); c.translate(-x, -y)
    c.set_source(g); c.arc(x, y, rx, 0, 2 * math.pi); c.fill(); c.restore()


# ---------------------------------------------------------------------------------------------------- the ground
def ground(c, pal, night):
    c.set_source_rgb(*pal["bg"]); c.paint()
    poly(c, quad_ground(-60, -60, 80, 60), pal["road"], ink=False)
    # pavements: round the building's block, and the blocks across both streets
    for q in [(-60, -3, 19, 30), (28, -60, 80, -15), (-60, -60, 19, -12), (28, -3, 80, 60)]:
        poly(c, quad_ground(*q), pal["walk"], lw=1.6)
    # the kerb's edge as a thin darker band on the street side (the corner's curve is cut as a chamfer)
    # lane dashes: the front street (along x at y -7.5) and the cross street (along y at x 23.5)
    c.set_source_rgb(*pal["dash"]); c.set_line_width(2.2)
    for x in range(-40, 70, 6):
        if 17 < x < 30:
            continue
        a, b = P(x, -7.5), P(x + 2.6, -7.5)
        c.move_to(*a); c.line_to(*b)
    for y in range(-50, 60, 6):
        if -14 < y < -1:
            continue
        a, b = P(23.5, y), P(23.5, y + 2.6)
        c.move_to(*a); c.line_to(*b)
    c.stroke()
    # the crossings (zebra) on both streets at the corner
    c.set_source_rgba(*pal["dash"], 0.85)
    for i in range(6):
        x = 20.0 + i * 1.35
        poly(c, quad_ground(x, -11.4, x + 0.7, -3.6), pal["dash"], ink=False, alpha=0.8)
        y = -2.4 + i * 1.35
        poly(c, quad_ground(28.4 - 7.8, y, 28.4 - 0.4, y + 0.7), pal["dash"], ink=False, alpha=0.0)
    for i in range(6):
        y = -1.0 + i * 1.35
        poly(c, quad_ground(19.6, y, 27.4, y + 0.7), pal["dash"], ink=False, alpha=0.8)


def lamp(c, pal, night, x, y, side=1):
    base, top = P(x, y, 0), P(x, y, 6.2)
    arm = P(x + 1.4 * side, y, 6.4)
    if night:
        gx, gy = P(x + 1.4 * side, y, 0)
        glow(c, gx, gy, 46, 22, pal["light"], 0.30)
    c.set_source_rgb(*INK); c.set_line_width(4.2); c.set_line_cap(1)
    c.move_to(*base); c.line_to(*top); c.line_to(*arm); c.stroke()
    c.set_source_rgb(*(0.30, 0.33, 0.40)); c.set_line_width(2.4)
    c.move_to(*base); c.line_to(*top); c.line_to(*arm); c.stroke()
    hx, hy = arm
    c.new_path(); c.arc(hx, hy + 2, 4.2, 0, 2 * math.pi)
    c.set_source_rgb(*(pal["light"] if night else (0.82, 0.84, 0.86))); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    if night:
        glow(c, hx, hy + 4, 18, 18, pal["light"], 0.45)


# ---------------------------------------------------------------------------------------------------- neighbours
def far_blocks(c, pal, night):
    """the city behind: low blocks with dark roofs, each its own colour (lesson 244), a few lit windows at night."""
    rows = [(-34, 14, -16, 28, 12, pal["brick_s"]), (-14, 14, 4, 28, 16, pal["tower_s"]),
            (31, 4, 48, 20, 14, pal["brick_s"]), (31, 24, 50, 40, 20, pal["block"]),
            (-36, -2, -14, 11, 10, pal["tower_s"]), (20, 34, 32, 48, 24, pal["tower_s"])]
    for x0, y0, x1, y1, h, col in rows:
        box(c, x0, y0, x1, y1, h, col, tuple(v * 0.85 for v in col), pal["block_r"])
        if night:
            for k in range(2):
                a = x0 + 2.0 + k * 5.0
                if a + 1.4 < x1:
                    poly(c, face_rect("f", a, a + 1.4, h - 5.0, h - 3.6, y0), pal["lit"], lw=1.0)


def tower(c, pal, night):
    x0, y0, x1, y1, h = 5, 13, 17, 25, 34
    box(c, x0, y0, x1, y1, h, pal["tower"], pal["tower_s"], pal["tower_r"])
    # its own window type: tall narrow strips (not the office's grid, lesson 244)
    for k in range(7):
        a = x0 + 1.4 + k * 2.1
        poly(c, face_rect("f", a, a + 0.8, 2.0, h - 2.0, y0), pal["win"], lw=1.2)
    lit = [(1, 3), (4, 6)] if night else []
    for k in range(4):
        a = y0 + 1.2 + k * 2.6
        for f in range(7):
            col = pal["lit"] if (k, f) in lit else pal["win"]
            poly(c, face_rect("r", a, a + 1.4, 2.5 + f * 4.6, 5.0 + f * 4.6, x1), col, lw=1.1)


def brick_shop(c, pal, night):
    x0, y0, x1, y1, h = -13, 0.2, 0, 10, 9
    box(c, x0, y0, x1, y1, h, pal["brick"], pal["brick_s"], pal["brick_r"])
    for k in range(3):                                   # first-floor windows
        a = x0 + 1.4 + k * 4.0
        poly(c, face_rect("f", a, a + 2.0, 5.6, 7.8, y0), pal["win"], lw=1.3)
    poly(c, face_rect("f", x0 + 1.0, x1 - 1.4, 0.0, 3.4, y0), pal["win"], lw=1.4)   # the shop window
    # the striped awning over it, sloping out over the pavement
    n = 8
    for i in range(n):
        a0 = x0 + 0.8 + (x1 - x0 - 1.8) * i / n
        a1 = x0 + 0.8 + (x1 - x0 - 1.8) * (i + 1) / n
        poly(c, [P(a0, y0, 4.4), P(a1, y0, 4.4), P(a1, y0 - 1.8, 3.4), P(a0, y0 - 1.8, 3.4)],
             pal["awning_a"] if i % 2 == 0 else pal["awning_b"], lw=1.2)


def cafe(c, pal, night):
    x0, y0, x1, y1, h = 30, -30, 44, -16.5, 5
    box(c, x0, y0, x1, y1, h, pal["cafe"], pal["cafe_s"], pal["cafe_r"])
    # its lit windows face the corner: on its top-left (y1) face we do not see; the shop front is the front (y0) face
    # out of frame, so the café shows its corner window on the right face toward the camera's street? It shows its
    # roof and its left wall to the corner: a lit window on the face at x0 (seen from the corner) is drawn as a front
    # patch on the visible front face nearest the corner.
    win = face_rect("f", x0 + 1.0, x0 + 7.0, 0.8, 3.6, y0) if False else None
    # the café's corner window and awning are on its back face (y1), which faces the crossing: draw it as a panel
    pts = [P(x0, y1, 0.6), P(x0 + 8.5, y1, 0.6), P(x0 + 8.5, y1, 3.6), P(x0, y1, 3.6)]
    if night:
        cx, cy = P(x0 + 4.2, y1 - 2.5)
        glow(c, cx, cy, 70, 30, pal["light"], 0.30)


def block_front(c, pal, night):
    box(c, -40, -40, 14, -15.5, 4.5, pal["block"], tuple(v * 0.85 for v in pal["block"]), pal["block_r"])
    bx, by = P(4, -20, 4.5)
    poly(c, [P(2, -22, 4.5), P(5.5, -22, 4.5), P(5.5, -19, 4.5), P(2, -19, 4.5)], pal["box"], lw=1.4)  # a roof unit


# ---------------------------------------------------------------------------------------------------- the building
def building(c, pal, night):
    front, side = pal["front"], pal["side"]
    box(c, 0, 0, W, D, H, front, side, pal["roof"])
    # floor bands (a cornice under the top floor, a plinth over the ground floor)
    for z in (FLOOR, H - FLOOR):
        poly(c, face_rect("f", 0, W, z - 0.25, z + 0.25, 0), pal["frame"], lw=1.2)
        poly(c, face_rect("r", 0, D, z - 0.25, z + 0.25, W), pal["frame"], lw=1.2)
    # floors 1..4: dark windows; 5 cols on the front, 3 on the side
    for f in range(1, TOP_FLOOR):
        z0 = f * FLOOR + 1.0
        for k in range(5):
            a = 1.0 + k * 3.0
            poly(c, face_rect("f", a, a + 2.0, z0, z0 + 2.2, 0), pal["win"], lw=1.4)
        for k in range(3):
            a = 1.0 + k * 3.0
            poly(c, face_rect("r", a, a + 2.0, z0, z0 + 2.2, W), pal["win"], lw=1.4)
    # the top floor: UptimeZ, one glass band, lit at night
    zt = TOP_FLOOR * FLOOR + 0.8
    poly(c, face_rect("f", 0.6, W - 0.6, zt, zt + 2.6, 0), pal["lit"], lw=1.6)
    poly(c, face_rect("r", 0.6, D - 0.6, zt, zt + 2.6, W), pal["lit"], lw=1.6)
    c.set_source_rgb(*INK); c.set_line_width(1.2)
    for k in range(1, 8):
        a = 0.6 + (W - 1.2) * k / 8
        c.move_to(*P(a, 0, zt)); c.line_to(*P(a, 0, zt + 2.6))
    for k in range(1, 5):
        a = 0.6 + (D - 1.2) * k / 5
        c.move_to(*P(W, a, zt)); c.line_to(*P(W, a, zt + 2.6))
    c.stroke()
    if night:                                                 # a desk lamp and a chair in the band (v1's silhouette)
        lx, ly = P(10.6, 0, zt + 0.2)
        c.set_source_rgb(*INK)
        c.rectangle(lx - 8, ly - 9, 18, 3); c.fill()
        c.set_line_width(1.6); c.move_to(lx + 6, ly - 9); c.line_to(lx + 3, ly - 20); c.line_to(lx + 9, ly - 24); c.stroke()
        c.arc(lx + 10, ly - 23, 2.6, 0, 2 * math.pi); c.fill()
        cx_, cy_ = P(8.8, 0, zt + 0.2)
        c.rectangle(cx_ - 3, cy_ - 15, 6, 8); c.fill(); c.rectangle(cx_ - 1, cy_ - 7, 2, 6); c.fill()
    # the ground floor: glass double doors with a canopy and a step, two shop windows, the lit plate
    for a0, a1 in ((1.0, 5.6), (11.0, 15.0)):
        poly(c, face_rect("f", a0, a1, 0.6, 3.2, 0), pal["win"], lw=1.4)
    poly(c, face_rect("r", 1.0, 9.0, 0.6, 3.2, W), pal["win"], lw=1.4)
    door_l, door_r = 7.0, 9.6
    poly(c, [P(door_l - 0.5, -0.9, 0), P(door_r + 0.5, -0.9, 0), P(door_r + 0.5, 0, 0), P(door_l - 0.5, 0, 0)],
         pal["frame"], lw=1.2)                                                         # the step
    poly(c, face_rect("f", door_l, door_r, 0.0, 3.0, 0), pal["win"] if not night else (0.30, 0.34, 0.42), lw=1.6)
    c.set_source_rgb(*INK); c.set_line_width(1.2)
    m = (door_l + door_r) / 2
    c.move_to(*P(m, 0, 0)); c.line_to(*P(m, 0, 3.0)); c.stroke()
    poly(c, [P(door_l - 0.6, 0, 3.2), P(door_r + 0.6, 0, 3.2), P(door_r + 0.6, -1.1, 3.0), P(door_l - 0.6, -1.1, 3.0)],
         pal["frame"], lw=1.3)                                                         # the canopy
    pl = face_rect("f", door_r + 0.8, door_r + 1.9, 1.5, 2.3, 0)
    if night:
        px, py = P(door_r + 1.35, 0, 1.9)
        glow(c, px, py, 12, 9, pal["light"], 0.6)
    poly(c, pl, pal["plate"], lw=1.0)
    # the roof: parapet, the lift's machine box with the stair door, the terrace
    roof(c, pal, night)


def roof(c, pal, night):
    z = H
    # the parapet: a thin rim all round (drawn as the roof's inner edge)
    poly(c, quad_ground(0.5, 0.5, W - 0.5, D - 0.5, z), pal["roof"], lw=1.0)
    # the lift's machine box at the back left, its stair door facing the terrace
    box(c, 1.0, 5.0, 5.4, 9.4, 3.0, pal["box"], pal["side"], pal["roof"], z0=z)
    poly(c, face_rect("r", 6.0, 8.2, z, z + 2.2, 5.4), pal["frame"], lw=1.2)            # the door
    if night:
        dx, dy = P(5.4, 7.1, z + 1.1)
        glow(c, dx + 4, dy, 10, 8, pal["light"], 0.25)
    # the terrace: a deck on the front-right two thirds of the roof
    poly(c, quad_ground(6.2, 1.0, W - 1.0, D - 1.0, z), pal["deck"], lw=1.4)
    c.set_source_rgba(*INK, 0.35); c.set_line_width(0.9)
    for k in range(1, 9):
        a = 6.2 + (W - 7.2) * k / 9
        c.move_to(*P(a, 1.0, z)); c.line_to(*P(a, D - 1.0, z))
    c.stroke()
    # planters along the back edge
    for a in (7.0, 10.0, 13.0):
        box(c, a, 7.6, a + 2.2, 8.8, 0.8, pal["plant"], pal["plant"], pal["plant"], z0=z)
    # two round tables with chairs and a folded umbrella
    for tx, ty in ((9.0, 3.4), (13.0, 4.6)):
        cx, cy = P(tx, ty, z)
        for dxm, dym in ((-1.1, 0), (1.1, 0), (0, 1.1)):
            sx, sy = P(tx + dxm, ty + dym, z + 0.45)
            c.rectangle(sx - 3, sy - 3, 6, 5); c.set_source_rgb(*pal["rail"]); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()
        tx_, ty_ = P(tx, ty, z + 0.75)
        c.save(); c.translate(tx_, ty_); c.scale(1, 0.55); c.arc(0, 0, 6.5, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*pal["box"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()
        ux, uy = P(tx, ty, z + 3.0)
        c.set_source_rgb(*INK); c.set_line_width(1.6); c.move_to(tx_, ty_); c.line_to(ux, uy); c.stroke()
        c.new_path(); c.move_to(ux - 2.2, uy + 4); c.line_to(ux, uy - 1); c.line_to(ux + 2.2, uy + 4); c.close_path()
        c.set_source_rgb(*pal["awning_a"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()
    # the railing along the front and the right edge (posts and a top rail)
    c.set_line_cap(1)
    for edge in (((0.6, 0.6), (W - 0.6, 0.6)), ((W - 0.6, 0.6), (W - 0.6, D - 0.6))):
        (xa, ya), (xb, yb) = edge
        n = 10
        c.set_source_rgb(*INK); c.set_line_width(2.6)
        c.move_to(*P(xa, ya, z + 1.1)); c.line_to(*P(xb, yb, z + 1.1)); c.stroke()
        c.set_source_rgb(*pal["rail"]); c.set_line_width(1.4)
        c.move_to(*P(xa, ya, z + 1.1)); c.line_to(*P(xb, yb, z + 1.1)); c.stroke()
        for i in range(n + 1):
            u = i / n
            x, y = xa + (xb - xa) * u, ya + (yb - ya) * u
            c.set_source_rgb(*INK); c.set_line_width(1.2)
            c.move_to(*P(x, y, z)); c.line_to(*P(x, y, z + 1.1)); c.stroke()
    # string lights from the machine box to the far corner (off by day, a few warm dots at night)
    a, b = P(5.4, 5.0, z + 2.8), P(W - 0.6, 0.6, z + 1.9)
    c.set_source_rgba(*INK, 0.7); c.set_line_width(0.9)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 10
    c.move_to(*a); c.curve_to(mx, my, mx, my, *b); c.stroke()
    for i in range(1, 9):
        t = i / 9
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mx + t * t * b[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * my + t * t * b[1]
        c.new_path(); c.arc(x, y + 1.5, 1.6, 0, 2 * math.pi)
        c.set_source_rgb(*((1.0, 0.88, 0.60) if night else (0.85, 0.86, 0.84))); c.fill()


def car(c, pal, night):
    """the dark saloon at the door, nose toward the corner, its lights on at night (an arrival)."""
    x0, x1, y0, y1 = 3.0, 7.6, -5.4, -3.6
    box(c, x0, y0, x1, y1, 1.0, pal["car"], pal["car"], pal["car"], z0=0.35)
    box(c, x0 + 1.1, y0 + 0.15, x1 - 1.3, y1 - 0.15, 0.7, pal["car_glass"], pal["car_glass"], pal["car"], z0=1.35)
    for wx in (x0 + 0.9, x1 - 0.9):
        cx, cy = P(wx, y0, 0.35)
        c.new_path(); c.arc(cx, cy, 3.4, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    if night:
        for yy in (y0 + 0.35, y1 - 0.35):
            hx, hy = P(x1, yy, 0.9)
            c.new_path(); c.arc(hx, hy, 1.8, 0, 2 * math.pi); c.set_source_rgb(*pal["light"]); c.fill()
        gx, gy = P(x1 + 3.5, (y0 + y1) / 2, 0)
        glow(c, gx, gy, 34, 14, pal["light"], 0.30)


def face_text(c, txt, a, y_face, z, size_m, col, bold=True):
    """text painted on a front face (y = y_face), its baseline at height z, starting at a (metres)."""
    x0, y0 = P(a, y_face, z)
    c.save()
    c.transform(cairo.Matrix(UX[0], UX[1], -UZ[0], -UZ[1], x0, y0))
    c.select_font_face("DejaVu Sans", 0, 1 if bold else 0); c.set_font_size(size_m)
    c.move_to(0, 0); c.set_source_rgb(*col); c.show_text(txt)
    c.restore()


def cafe_corner(c, pal, night):
    """DOWNTIME, the café across the corner (Tomas, 15 Dec: "adopt cafeteria near"; Gemini picture
    ../series/building-gemini-cafe-downtime-v1.png): a one-storey teal shop, a fascia with a cup and DOWNTIME in cream,
    a big lit window with two pendant lamps and a table, the door at its right end with a lit glass panel."""
    x0, y0, x1, y1, h = 29.0, -19.6, 41, -14.8, 5.0
    box(c, x0, y0, x1, y1, h, pal["cafe"], pal["cafe_s"], pal["cafe_r"])
    poly(c, face_rect("f", x0, x1, 3.4, 4.7, y0), pal["cafe_s"], lw=1.3)                    # the fascia
    poly(c, face_rect("f", x0, x1, 3.25, 3.45, y0), (0.80, 0.72, 0.55), lw=0.9)            # its cream sill
    face_text(c, "DOWNTIME", x0 + 2.6, y0, 3.65, 0.95, (0.95, 0.88, 0.70))
    cx, cz = x0 + 1.5, 3.95                                                                # the cup
    poly(c, face_rect("f", cx - 0.45, cx + 0.35, cz - 0.40, cz + 0.30, y0), (0.95, 0.88, 0.70), lw=0.8)
    hx, hy = P(cx + 0.52, y0, cz - 0.02)
    c.new_path(); c.arc(hx, hy, 2.4, -math.pi / 2, math.pi / 2); c.set_source_rgb(0.95, 0.88, 0.70)
    c.set_line_width(1.4); c.stroke()                                                     # its handle
    win = face_rect("f", x0 + 0.7, x0 + 7.6, 0.5, 3.0, y0)
    poly(c, win, pal["lit"] if night else pal["win"], lw=1.4)
    for la in (x0 + 2.6, x0 + 5.4):                                                        # pendant lamps
        tx, ty = P(la, y0, 3.0); bx, by = P(la, y0, 2.3)
        c.set_source_rgb(*INK); c.set_line_width(0.8); c.move_to(tx, ty); c.line_to(bx, by); c.stroke()
        c.new_path(); c.arc(bx, by + 1.2, 2.2, math.pi, 2 * math.pi); c.close_path(); c.fill()
    tx, ty = P(x0 + 4.0, y0, 1.1)                                                          # the table and two chairs
    c.set_source_rgb(*INK); c.rectangle(tx - 5, ty - 1, 10, 1.6); c.fill(); c.rectangle(tx - 0.6, ty, 1.2, 5); c.fill()
    for dx in (-8, 8):
        c.rectangle(tx + dx - 1.4, ty - 3, 2.8, 8); c.fill()
    door = face_rect("f", x0 + 8.6, x0 + 10.4, 0.0, 3.0, y0)
    poly(c, door, pal["cafe_s"], lw=1.3)
    poly(c, face_rect("f", x0 + 8.9, x0 + 10.1, 1.6, 2.7, y0), pal["lit"] if night else pal["win"], lw=0.9)
    poly(c, face_rect("r", y0 + 0.8, y1 - 0.8, 0.8, 3.0, x1), pal["lit"] if night else pal["win"], lw=1.2)  # side window
    if night:
        gx, gy = P(x0 + 4.0, y0 - 2.2)
        glow(c, gx, gy, 56, 20, pal["light"], 0.32)


def scene(c, look="night"):
    pal, night = PAL[look], look == "night"
    ground(c, pal, night)
    block_front_back = None
    far_blocks(c, pal, night)
    tower(c, pal, night)
    brick_shop(c, pal, night)
    building(c, pal, night)
    lamp(c, pal, night, -1.2, -2.5, 1)
    lamp(c, pal, night, 17.8, 9.0, 1)
    car(c, pal, night)
    block_front(c, pal, night)
    cafe_corner(c, pal, night)
    lamp(c, pal, night, 18.2, -2.4, 1)


def render(look="night", scale=2):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * scale, 960 * scale)
    s.set_device_scale(scale, scale)
    scene(cairo.Context(s), look)
    return s


def sheet(out_dir="../series"):
    from PIL import Image
    paths = {}
    for look in ("night", "day"):
        p = os.path.join(out_dir, "bld_birdseye_v1_%s.png" % look)
        render(look).write_to_png(p)
        paths[look] = p
    a, b = (Image.open(paths[k]).convert("RGB") for k in ("night", "day"))
    S = Image.new("RGB", (540 * 2 + 20 + 270 * 2 + 20, 960), (246, 244, 238))
    S.paste(a.resize((540, 960), Image.LANCZOS), (0, 0)); S.paste(b.resize((540, 960), Image.LANCZOS), (560, 0))
    S.paste(a.resize((270, 480), Image.LANCZOS), (1120, 0)); S.paste(b.resize((270, 480), Image.LANCZOS), (1410, 0))
    sp = os.path.join(out_dir, "bld_birdseye_v1_sheet.png")
    S.save(sp)
    return sp


if __name__ == "__main__":
    print(sheet())
