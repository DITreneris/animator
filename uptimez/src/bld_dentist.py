"""Dr. Otto's practice on the ground floor of the UptimeZ building (S2, Tomas's grill 22 Dec,
../season-2/location-pack/dentist/dentist-set-grill-v1.md).

Same camera model, lens and drawing as bld_rooms.py (the lobby of *Coming to the Meeting*), in the lobby's own
metres: the lobby is x 0..7; the practice lies west of it, through a door in the lobby's west wall beside the lift.

  front room  x -5.0..0.0, y 3.8..8.0   reception counter (north), waiting chairs (south), surgery door (west)
  surgery     x -9.5..-5.0, y 3.8..8.0  reclined chair, ceiling TV over it, lamp, drill unit, stool, counter

Work frames for Gemini repaints (no people; the patient is a blue sheet with grey slots for the swappable head and
shoes):  python3 bld_dentist.py  -> ../season-2/location-pack/dentist/work/*.png and a sheet.
"""
import math
import os

import cairo

import bld_rooms as R
from bld_rooms import C, Cam, INK, quad, box, line, rod, wall_rect, holed, room, contact, light_pool, paste

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "season-2", "location-pack", "dentist", "work")
H = 3.2
DOOR_LOBBY = (5.7, 6.7)          # the practice's street-side door: lobby west wall x = 0
DOOR_SURG = (5.3, 6.3)           # front room west wall x = -5.0 / surgery east wall
FR = (-5.0, 0.0, 3.8, 8.0)
SU = (-9.5, -5.0, 3.8, 8.0)
# the practice's own colours (lesson 244: not the lobby's blue-grey): mint-white walls, pale floor, teal accents
P = dict(wall=(0.80, 0.88, 0.85), wall_s=(0.70, 0.79, 0.77), ceil=(0.86, 0.89, 0.88), floor=(0.78, 0.79, 0.77),
         tile=(0.70, 0.71, 0.70), skirt=(0.36, 0.50, 0.50), teal=(0.20, 0.55, 0.56), teal_d=(0.14, 0.42, 0.44),
         door=(0.94, 0.93, 0.89), door_d=(0.80, 0.79, 0.75), frost=(0.78, 0.86, 0.88), sheet=(0.36, 0.58, 0.82),
         sheet_d=(0.27, 0.46, 0.70), chair=(0.94, 0.95, 0.93), chair_d=(0.74, 0.77, 0.76), slot=(0.62, 0.62, 0.62),
         screen=(0.70, 0.86, 0.96), wood=(0.78, 0.60, 0.40), wood_d=(0.64, 0.47, 0.30))


class _Palette:
    """swap the building's wall, floor and ceiling colours for the practice's while a room is drawn."""
    KEYS = ("wall", "wall_s", "ceil", "floor", "tile", "skirt")

    def __enter__(self):
        self.old = {k: C[k] for k in self.KEYS}
        C.update({k: P[k] for k in self.KEYS})

    def __exit__(self, *a):
        C.update(self.old)


# ------------------------------------------------------------------------------------------------ the sign
_IMG = {}


def sign_img():
    """a tooth and one word (season map: Otto's door sign), white plate."""
    if "sign" in _IMG:
        return _IMG["sign"]
    w, h = 420, 150
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    c.set_source_rgb(0.98, 0.98, 0.96); c.paint()
    # the tooth: a molar crown with two roots
    c.save(); c.translate(70, 75); c.scale(1.0, 1.0)
    c.new_path()
    c.move_to(-34, -30)
    c.curve_to(-30, -52, -10, -48, 0, -40); c.curve_to(10, -48, 30, -52, 34, -30)
    c.curve_to(38, -8, 28, 4, 24, 20); c.curve_to(20, 44, 10, 50, 6, 30)
    c.curve_to(4, 18, -4, 18, -6, 30); c.curve_to(-10, 50, -20, 44, -24, 20)
    c.curve_to(-28, 4, -38, -8, -34, -30); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(*P["teal_d"]); c.set_line_width(7); c.set_line_join(1); c.stroke()
    c.restore()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(58)
    e = c.text_extents("DENTIST")
    c.move_to(130 - e.x_bearing, 75 + e.height / 2); c.set_source_rgb(*P["teal_d"]); c.show_text("DENTIST")
    c.set_source_rgb(*INK); c.set_line_width(6); c.rectangle(3, 3, w - 6, h - 6); c.stroke()
    _IMG["sign"] = s
    return s


def _wall_paste(c, cam, axis, const, a0, a1, z0, z1, inward, img):
    """paste img on a wall rect, oriented so it reads left-to-right on screen whichever side the camera is on."""
    off = 0.025 * inward
    quad(c, cam, wall_rect(axis, const, a0, a1, z0, z1, off * 0.6), (1, 1, 1), shadow=True)
    k = const + off
    if axis == "x":
        A, B = (k, a0, 0.0), (k, a1, 0.0)
    else:
        A, B = (a0, k, 0.0), (a1, k, 0.0)
    if cam.scr((A[0], A[1], (z0 + z1) / 2))[0] > cam.scr((B[0], B[1], (z0 + z1) / 2))[0]:
        A, B = B, A
    paste(c, cam, img, [(A[0], A[1], z1), (B[0], B[1], z1), (B[0], B[1], z0), (A[0], A[1], z0)])


def door(c, cam, axis, const, a0, a1, inward, sign=False, glass=True, ajar=0.0):
    """a practice door in its frame: white leaf, a frosted strip, a lever handle."""
    off = 0.02 * inward
    quad(c, cam, wall_rect(axis, const, a0 - 0.07, a1 + 0.07, 0, 2.27, off * 0.5), P["teal_d"], shadow=True)
    if ajar > 0:   # the leaf open into the far room: the gap shows its lit floor
        quad(c, cam, wall_rect(axis, const, a0, a1, 0, 2.2, off * 0.8), (0.96, 0.97, 0.94), lw=1.2)
    quad(c, cam, wall_rect(axis, const, a0, a1, 0, 2.2, off), P["door"])
    if glass:
        m = 0.22
        quad(c, cam, wall_rect(axis, const, a0 + m, a1 - m, 1.15, 1.95, off * 1.6), P["frost"], lw=1.2)
    # the lever on the leaf's lock side (toward the lift for the lobby door)
    ha = a1 - 0.12
    p0 = (const + off * 2.5, ha, 1.02) if axis == "x" else (ha, const + off * 2.5, 1.02)
    p1 = (const + off * 2.5, ha - 0.14, 1.02) if axis == "x" else (ha - 0.14, const + off * 2.5, 1.02)
    rod(c, cam, p0, p1, 0.018, R.C["steel"])
    if sign:
        _wall_paste(c, cam, axis, const, a0 - 0.25, a1 + 0.25, 2.36, 2.86, inward, sign_img())


def lobby_door(c, cam):
    door(c, cam, "x", 0.0, *DOOR_LOBBY, +1, sign=True)


# ------------------------------------------------------------------------------------------------ props
def counter(c, cam, x0, x1, y0, y1):
    """the reception counter: a teal front, a pale top with a raised lip toward the waiting side."""
    contact(c, cam, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * 0.5)
    box(c, cam, x0, x1, y0, y1, 0, 0.78, P["chair"], P["teal"])
    box(c, cam, x0, x1, y0, y0 + 0.18, 0.78, 1.08, P["chair"], P["teal_d"])
    # the monitor and the bell
    box(c, cam, x0 + 0.5, x0 + 0.95, y0 + 0.3, y0 + 0.36, 0.80, 1.18, INK, (0.18, 0.20, 0.24), lw=1.2)
    bx, by = x1 - 0.45, y0 + 0.09
    v = cam.depth((bx, by, 1.1))
    if v > R.NEAR:
        X, Y = cam.scr((bx, by, 1.1)); r = 0.07 * cam.f / v
        c.new_path(); c.arc(X, Y, r, math.pi, 0); c.close_path()
        c.set_source_rgb(0.86, 0.72, 0.36); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()


def wait_chair(c, cam, x, y, face=+1):
    """a waiting chair: seat 0.45, its back toward the wall (face +1: sits facing +y)."""
    w, d = 0.48, 0.46
    contact(c, cam, x, y, w)
    for lx in (x - w / 2 + 0.03, x + w / 2 - 0.06):
        for ly in (y - d / 2 + 0.03, y + d / 2 - 0.06):
            box(c, cam, lx, lx + 0.03, ly, ly + 0.03, 0, 0.42, INK, R.C["metal"], lw=1.0)
    by0 = y - d / 2 if face > 0 else y + d / 2 - 0.05
    box(c, cam, x - w / 2, x + w / 2, by0, by0 + 0.05, 0.45, 0.92, P["teal_d"], P["teal"])
    box(c, cam, x - w / 2, x + w / 2, y - d / 2, y + d / 2, 0.40, 0.46, P["teal"], P["teal_d"])


def side_table(c, cam, x, y):
    box(c, cam, x - 0.22, x + 0.22, y - 0.2, y + 0.2, 0, 0.5, P["wood"], P["wood_d"])


def _extrude(c, cam, prof, y0, y1, top, side):
    """a profile in (x, z) extruded along y (y0 near, y1 far): its upper surfaces, then the near face."""
    quad(c, cam, [(x, y0, z) for x, z in prof] + [(x, y1, z) for x, z in reversed(prof)], top, ink=False)
    for k, (x, z) in enumerate(prof):        # ink only the far edge and the ends
        if k:
            line(c, cam, (prof[k - 1][0], y1, prof[k - 1][1]), (x, y1, z), INK, 1.6)
    for x, z in (prof[0], prof[-1]):
        line(c, cam, (x, y0, z), (x, y1, z), INK, 1.6)
    face = [(x, y0, z) for x, z in prof]
    return face


def _smooth(prof, n=6):
    """cosine-interpolated points between the profile's points (a soft, not boxy, outline)."""
    out = []
    for (xa, za), (xb, zb) in zip(prof[:-1], prof[1:]):
        for i in range(n):
            t = i / n; k = (1 - math.cos(math.pi * t)) / 2
            out.append((xa + (xb - xa) * t, za + (zb - za) * k))
    out.append(prof[-1])
    return out


def dental_chair(c, cam, y=6.4):
    """the reclined chair on its pedestal, head to the west: a padded head rest, the back, the seat, the leg rest,
    an arm rest on the near side. Returns the patient's head and shoe points."""
    y0, y1 = y - 0.29, y + 0.29
    contact(c, cam, -7.35, y, 1.2)
    box(c, cam, -7.8, -6.9, y - 0.35, y + 0.35, 0, 0.06, P["chair_d"], P["chair_d"], lw=1.4)
    box(c, cam, -7.5, -7.2, y - 0.14, y + 0.14, 0.06, 0.46, R.C["steel"], R.C["steel_d"], lw=1.4)
    top = _smooth([(-8.22, 0.90), (-7.55, 0.66), (-7.0, 0.64), (-6.5, 0.52), (-6.2, 0.46)])
    bot = _smooth([(-6.2, 0.34), (-6.5, 0.40), (-7.0, 0.50), (-7.55, 0.52), (-8.22, 0.78)])
    _extrude(c, cam, top, y0, y1, P["chair"], P["chair_d"])
    quad(c, cam, [(x, y0, z) for x, z in top + bot], P["chair_d"], lw=1.8)
    # the head rest: a round pad on a short neck, narrower than the back
    rod(c, cam, (-8.2, y, 0.86), (-8.38, y, 0.94), 0.04, R.C["steel_d"])
    pad = [(-8.66 + 0.16 * math.cos(a) * 1.4, 0.0, 1.00 + 0.09 * math.sin(a)) for a in
           [2 * math.pi * i / 24 for i in range(24)]]
    quad(c, cam, [(x + 0.12, y + 0.17, z) for x, _, z in pad], P["chair_d"], lw=1.4)
    quad(c, cam, [(x + 0.12, y - 0.17, z) for x, _, z in pad], P["chair"], lw=1.8)
    # the arm rest on a post, near side
    rod(c, cam, (-7.25, y0 - 0.06, 0.56), (-7.25, y0 - 0.06, 0.78), 0.025, R.C["steel_d"])
    box(c, cam, -7.6, -6.95, y0 - 0.12, y0 - 0.01, 0.76, 0.84, P["chair"], P["chair_d"], lw=1.4)
    return (-8.5, y, 1.1), (-6.28, y, 0.62)


def spittoon(c, cam, y=6.4):
    """the assistant's side: a post with a bowl and the suction hoses hanging from it (reads 'dentist')."""
    px, py = -7.6, y + 0.62
    contact(c, cam, px, py, 0.3)
    rod(c, cam, (px, py, 0.0), (px, py, 0.86), 0.05, P["chair_d"])
    bx, by, bz = px - 0.08, py - 0.1, 0.92
    quad(c, cam, R.ring(bx, by, bz, 0.15, 20), P["chair_d"], lw=1.6)
    quad(c, cam, R.ring(bx, by, bz + 0.005, 0.10, 20), (0.55, 0.78, 0.86), lw=1.0)
    rod(c, cam, (bx + 0.12, by, bz), (bx + 0.12, by, bz + 0.28), 0.012, R.C["steel"])
    rod(c, cam, (bx + 0.12, by, bz + 0.28), (bx + 0.02, by, bz + 0.25), 0.012, R.C["steel"])
    for dx, col in ((0.18, (0.30, 0.32, 0.36)), (0.24, (0.80, 0.80, 0.78))):
        a = (px + dx, py - 0.05, 0.80)
        for k in range(8):
            t0, t1 = k / 8, (k + 1) / 8
            p0 = (a[0] + 0.12 * t0, a[1] - 0.05 * t0, 0.80 - 0.55 * math.sin(math.pi * t0) + 0.1 * t0)
            p1 = (a[0] + 0.12 * t1, a[1] - 0.05 * t1, 0.80 - 0.55 * math.sin(math.pi * t1) + 0.1 * t1)
            line(c, cam, p0, p1, INK, 5.0)
            line(c, cam, p0, p1, col, 2.6)


def sheet(c, cam, y=6.4):
    """the blue sheet from the neck to the knees: the body's mound on the chair, draped over the near edge."""
    y0, y1 = y - 0.34, y + 0.34
    prof = _smooth([(-8.28, 1.04), (-8.0, 1.16), (-7.75, 1.12), (-7.45, 0.98), (-7.15, 0.94), (-6.92, 1.00),
                    (-6.72, 0.88), (-6.58, 0.70)], 5)
    quad(c, cam, [(x, y0 + 0.06, z - 0.03) for x, z in prof] + [(x, y1 - 0.06, z - 0.03) for x, z in reversed(prof)],
         P["sheet_d"], lw=1.4)
    # the near drape: down past the seat edge, a wavy hem
    hem = _smooth([(-6.58, 0.48), (-6.9, 0.40), (-7.2, 0.45), (-7.5, 0.41), (-7.85, 0.62), (-8.28, 0.84)], 4)
    quad(c, cam, [(x, y0, z) for x, z in prof] + [(x, y0, z) for x, z in hem], P["sheet"], lw=1.8)
    for x in (-7.65, -7.25, -6.95):    # folds
        line(c, cam, (x, y0 - 0.005, 0.92), (x + 0.06, y0 - 0.005, 0.47), (0.20, 0.36, 0.58), 1.3)


def slot(c, cam, p, r_m, label):
    """a swappable layer's place: a grey disc with a dashed rim (the head) or a pill (the shoes)."""
    v = cam.depth(p)
    if v < R.NEAR:
        return
    X, Y = cam.scr(p); r = r_m * cam.f / v
    c.new_path(); c.arc(X, Y, r, 0, 2 * math.pi)
    c.set_source_rgba(*P["slot"], 0.85); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.set_dash([5, 4]); c.stroke(); c.set_dash([])
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(max(9, r * 0.55))
    e = c.text_extents(label); c.move_to(X - e.width / 2 - e.x_bearing, Y + e.height / 2)
    c.set_source_rgb(1, 1, 1); c.show_text(label)


def lamp_arm(c, cam, y=6.4):
    """the operating lamp: a post behind the chair, an arm, the head over the mouth."""
    px, py = -8.35, y + 0.95
    contact(c, cam, px, py, 0.3)
    rod(c, cam, (px, py, 0.0), (px, py, 1.95), 0.035, R.C["steel"])
    rod(c, cam, (px, py, 1.95), (-8.1, y + 0.45, 1.95), 0.03, R.C["steel"])
    rod(c, cam, (-8.1, y + 0.45, 1.95), (-8.25, y + 0.15, 1.72), 0.03, R.C["steel"])
    hx, hy, hz = -8.3, y + 0.08, 1.62
    v = cam.depth((hx, hy, hz))
    X, Y = cam.scr((hx, hy, hz)); s = cam.f / v
    c.new_path(); c.save(); c.translate(X, Y); c.scale(0.34 * s, 0.14 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*P["chair_d"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    c.new_path(); c.save(); c.translate(X, Y + 0.05 * s); c.scale(0.25 * s, 0.07 * s); c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore(); c.set_source_rgb(*R.C["lamp"]); c.fill()
    R.glow(c, X, Y + 0.5 * s, 0.6 * s, 0.6 * s, R.C["warm"], 0.18)


def drill_unit(c, cam, y=6.4):
    """the drill unit on its own arm on the far side: a tray, three hand pieces in holders (R5: the drill jumps)."""
    tx0, tx1, ty0, ty1, tz = -7.0, -6.45, y + 0.48, y + 0.82, 1.02
    rod(c, cam, (-6.72, ty1 - 0.05, 0.0), (-6.72, ty1 - 0.05, tz - 0.06), 0.03, R.C["steel_d"])
    box(c, cam, tx0, tx1, ty0, ty1, tz - 0.06, tz, P["chair"], P["chair_d"], lw=1.4)
    for i, x in enumerate((-6.9, -6.75, -6.6)):
        rod(c, cam, (x, ty0 + 0.04, tz + 0.02), (x - 0.03, ty0 + 0.02, tz + 0.22), 0.012, (0.92, 0.92, 0.90))
        line(c, cam, (x, ty0 + 0.04, tz + 0.02), (x + 0.02, ty0 - 0.02, 0.62), INK, 1.3)


def stool(c, cam, x, y):
    contact(c, cam, x, y, 0.45)
    rod(c, cam, (x, y, 0.08), (x, y, 0.5), 0.025, R.C["steel_d"])
    for k in range(5):
        a = 2 * math.pi * k / 5
        line(c, cam, (x, y, 0.06), (x + 0.22 * math.cos(a), y + 0.22 * math.sin(a), 0.04), INK, 2.0)
    sp = quad(c, cam, R.ring(x, y, 0.56, 0.2, 20), P["teal"])
    quad(c, cam, R.ring(x, y, 0.5, 0.2, 20), P["teal_d"], lw=1.0)


SCREENS = {}


def ceiling_tv(c, cam, cx=-7.25, cy=6.35, cz=2.22, w=0.92, h=0.54, screen=True, key=None):
    """the TV on a ceiling mount over the chair, its screen turned down toward the head end and the camera."""
    quad(c, cam, R.ring(cx, cy + 0.12, H - 0.01, 0.14, 16), R.C["metal"], lw=1.4)
    rod(c, cam, (cx, cy + 0.12, H), (cx, cy + 0.12, cz + 0.12), 0.035, R.C["metal"])
    n = (-0.45, -0.55, -0.70)                        # the screen's normal: west, south and down
    L = math.sqrt(sum(k * k for k in n)); n = tuple(k / L for k in n)
    rv = (n[1], -n[0], 0.0); Lr = math.hypot(rv[0], rv[1]); rv = (rv[0] / Lr, rv[1] / Lr, 0.0)
    up = (n[1] * rv[2] - n[2] * rv[1], n[2] * rv[0] - n[0] * rv[2], n[0] * rv[1] - n[1] * rv[0])
    if up[2] < 0:
        up = tuple(-k for k in up)

    def P_(a, b, inset=0.0, push=0.0):
        o = (cx, cy, cz)
        return tuple(o[k] + rv[k] * a * (w / 2 - inset) + up[k] * b * (h / 2 - inset) + n[k] * push for k in range(3))
    back = [P_(-1, 1, push=-0.06), P_(1, 1, push=-0.06), P_(1, -1, push=-0.06), P_(-1, -1, push=-0.06)]
    quad(c, cam, back, R.C["metal"], lw=1.4)
    quad(c, cam, [P_(-1, 1), P_(1, 1), P_(1, -1), P_(-1, -1)], INK, lw=1.8)
    pts = [P_(-1, 1, 0.04, 0.005), P_(1, 1, 0.04, 0.005), P_(1, -1, 0.04, 0.005), P_(-1, -1, 0.04, 0.005)]
    if key:
        SCREENS[key] = [tuple(round(v * 2, 1) for v in cam.scr(p)) for p in pts]   # at 1080 x 1920
    sp = quad(c, cam, pts, P["screen"], lw=1.0) if screen else []
    if sp:
        X = sum(p[0] for p in sp) / 4; Y = sum(p[1] for p in sp) / 4
        R.glow(c, X, Y, 70, 50, (0.70, 0.86, 0.96), 0.12)


def wall_counter(c, cam, x0, x1, y0, y1):
    contact(c, cam, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0)
    box(c, cam, x0, x1, y0, y1, 0, 0.86, P["chair"], P["teal"])
    box(c, cam, x0, x1, y0, y1, 0.86, 0.92, P["chair"], P["chair_d"], lw=1.4)
    # the sink and its tap
    quad(c, cam, [(x0 + 0.3, y0 + 0.12, 0.925), (x0 + 0.75, y0 + 0.12, 0.925), (x0 + 0.75, y1 - 0.12, 0.925),
                  (x0 + 0.3, y1 - 0.12, 0.925)], R.C["steel_d"], lw=1.2)
    rod(c, cam, (x0 + 0.52, y1 - 0.08, 0.92), (x0 + 0.52, y1 - 0.08, 1.15), 0.015, R.C["steel"])
    rod(c, cam, (x0 + 0.52, y1 - 0.08, 1.15), (x0 + 0.52, y1 - 0.25, 1.12), 0.015, R.C["steel"])


# ------------------------------------------------------------------------------------------------ rooms
def front_room(c, cam, picture=True):
    x0, x1, y0, y1 = FR
    with _Palette():
        room(c, cam, x0, x1, y0, y1, H,
             holes={"E": [wall_rect("x", x1, *DOOR_LOBBY, 0, 2.2)], "W": [wall_rect("x", x0, *DOOR_SURG, 0, 2.2)]})
    R.depth_shade(c)
    light_pool(c, cam, -2.5, 5.9, 1.6, col=(1.0, 0.97, 0.90), a=0.10)
    # the surgery beyond its door, ajar: a slice of its lit wall
    door(c, cam, "x", x0, *DOOR_SURG, +1, glass=True)
    door(c, cam, "x", x1, *DOOR_LOBBY, -1, glass=True)
    # the south wall: a picture over the chairs (what it shows is open)
    if picture:                                   # 22 Dec: the poster (a prop layer) takes this wall in v3
        R.picture(c, cam, "y", y0, -3.9, -2.4, 1.25, 1.95, +1)
    R.ceiling_lamp(c, cam, -2.5, 5.9, H, r=0.36, drop=0.12)
    things = [((-2.85, 7.0), lambda: counter(c, cam, -3.7, -2.0, 6.85, 7.4)),
              ((-3.6, 4.15), lambda: wait_chair(c, cam, -3.6, 4.15)),
              ((-3.0, 4.15), lambda: wait_chair(c, cam, -3.0, 4.15)),
              ((-2.4, 4.15), lambda: wait_chair(c, cam, -2.4, 4.15)),
              ((-1.85, 4.15), lambda: side_table(c, cam, -1.85, 4.12)),
              ((-4.55, 7.55), lambda: R.plant(c, cam, -4.55, 7.55, size=0.9))]
    for _, fn in sorted(things, key=lambda t: -cam.depth((t[0][0], t[0][1], 0))):
        fn()


def surgery(c, cam, patient=True, key=None):
    x0, x1, y0, y1 = SU
    with _Palette():
        room(c, cam, x0, x1, y0, y1, H, holes={"E": [wall_rect("x", x1, *DOOR_SURG, 0, 2.2)]}, skip=("S",))
    R.depth_shade(c)
    light_pool(c, cam, -7.6, 6.4, 1.4, col=(1.0, 0.97, 0.90), a=0.12)
    door(c, cam, "x", x1, *DOOR_SURG, -1, glass=True)
    things = [((-6.0, 7.7), lambda: wall_counter(c, cam, -6.9, -5.3, 7.4, 7.98)),
              ((-7.75, 7.15), lambda: lamp_arm(c, cam)),
              ((-6.75, 7.0), lambda: drill_unit(c, cam)),
              ((-7.6, 7.02), lambda: spittoon(c, cam)),
              ((-8.95, 6.75), lambda: stool(c, cam, -8.95, 6.75))]
    for _, fn in sorted(things, key=lambda t: -cam.depth((t[0][0], t[0][1], 0))):
        fn()
    head, shoes = dental_chair(c, cam)
    if patient:
        slot(c, cam, shoes, 0.09, "SHOES")
        sheet(c, cam)
        slot(c, cam, head, 0.17, "HEAD")
    ceiling_tv(c, cam, key=key)


# ------------------------------------------------------------------------------------------------ shots
MOOD = ((0.98, 0.95, 0.88), 0.04)
SHOTS = [
    ("lobby_door", "lobby: Otto's door beside the lift", R.WARM_M,
     lambda c: R.lobby(c, Cam(5.6, 2.2, (-0.65, 0.76)))),
    ("front_room", "front room: reception right, waiting left", MOOD,
     lambda c: front_room(c, Cam(-0.1, 5.75, (-1, 0), f=330.0))),
    ("surgery_wide", "surgery: chair, ceiling TV, patient slots", MOOD,
     lambda c: surgery(c, Cam(-7.6, 3.85, (0, 1)), key="surgery_wide")),
    ("surgery_empty", "surgery: the clean plate (no patient)", MOOD,
     lambda c: surgery(c, Cam(-7.6, 3.85, (0, 1)), patient=False, key="surgery_empty")),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    R.WALL_HOOKS[:] = [lobby_door]
    tiles = []
    for name, label, m, fn in SHOTS:
        s = R.render(fn, m)
        s.write_to_png(os.path.join(OUT, f"dentist_work_v2_{name}.png"))
        tiles.append((label, s))
    R.WALL_HOOKS[:] = []
    import json
    json.dump(SCREENS, open(os.path.join(OUT, "dentist_v2_tv_screen_corners_1080.json"), "w"), indent=1)
    R._sheet(tiles, "Dr. Otto's practice v2: work frames (one camera scale with the CtM lobby)",
             os.path.join(OUT, "dentist_work_v2_sheet.png"), cols=4)


if __name__ == "__main__":
    main()
