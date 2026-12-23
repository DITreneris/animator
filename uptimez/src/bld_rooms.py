"""The UptimeZ building's inside places (15 Dec, Tomas: "tvarkom"; plan and rules: ../series/building-set.md).

One perspective camera for every place (eye 1.6 m, one focal length), so a person is the same size at the same
distance in the lobby, the lift and the landing. Each place is one small world in metres; a camera is a position and
one of four directions. Drawn flat in the base frame's look (bld_set.py: ink outlines, flat night colours).

  python3 bld_rooms.py   -> ../series/bld_rooms_v1_<shot>.png (540 x 960) and ../series/bld_rooms_v1_sheet.png
"""
import math
import os

import cairo

import kit
from bld_set import INK, glow

WF, HF = 540, 960
F = 430.0              # focal length in px: one for every place
HZ = 470.0             # the horizon (eye height) on screen
EYE = 1.6
NEAR = 0.12
V = "v2"
STYLE = [True]          # v2: the canon's look (contact and cast shadows, light pools, grain, rough ink). False = v1
LW_V2 = 2.2
SHADE = (0.10, 0.08, 0.12)
STREET_OPEN = [False]   # opt-in: the street doors' right leaf is open (drawn by street_leaf), its pane gone
LIFT_LIT = [None]       # opt-in: the floor the lobby's display shows (None = 1, as v2)
WALL_HOOKS = []         # opt-in (22 Dec): callables (c, cam) drawn on the lobby's walls before its props. Empty = v2
LAYERS = set()          # opt-in set gags (building-set.md G1): "directory", "portrait", "ribbon". Empty = v2 exactly   # night shadow: the canon's SHADE taken to the blue night

C = dict(
    wall=(0.50, 0.54, 0.63), wall_s=(0.44, 0.48, 0.57), ceil=(0.40, 0.43, 0.52), floor=(0.60, 0.62, 0.67),
    tile=(0.50, 0.52, 0.58), skirt=(0.32, 0.35, 0.43),
    steel=(0.60, 0.62, 0.66), steel_d=(0.48, 0.50, 0.55), frame=(0.66, 0.67, 0.70),
    lamp=(0.99, 0.89, 0.63), warm=(1.0, 0.82, 0.50),
    slat=(0.56, 0.38, 0.24), slat_d=(0.45, 0.30, 0.19), bench=(0.80, 0.48, 0.22), bench_d=(0.62, 0.36, 0.16),
    metal=(0.22, 0.22, 0.26), pot=(0.86, 0.84, 0.80), pot_d=(0.70, 0.68, 0.64), leaf=(0.33, 0.52, 0.27),
    leaf_d=(0.24, 0.40, 0.20), pic=(0.90, 0.88, 0.84), pic_a=(0.46, 0.52, 0.64), pic_b=(0.66, 0.70, 0.78),
    mat=(0.42, 0.38, 0.36), disp=(0.15, 0.15, 0.18), glass=(0.20, 0.27, 0.40),
    sky=(0.13, 0.18, 0.31), city=(0.20, 0.24, 0.34), city_b=(0.25, 0.29, 0.40), win=(0.98, 0.84, 0.52),
    road=(0.20, 0.23, 0.31), walk=(0.36, 0.40, 0.48), kerb=(0.29, 0.32, 0.40), dash=(0.62, 0.64, 0.68),
    front=(0.55, 0.59, 0.67), dark_win=(0.17, 0.21, 0.30), plate=(0.98, 0.86, 0.55),
    car=(0.16, 0.20, 0.30), car_g=(0.30, 0.38, 0.50), office=(0.17, 0.20, 0.28), desk=(0.30, 0.27, 0.27),
    mirror=(0.62, 0.70, 0.80),
)


class Cam:
    def __init__(self, x, y, d, eye=EYE, f=None):
        self.x, self.y, self.eye = x, y, eye
        self.f = F if f is None else f          # v3: a lens per camera (default: the one lens of v1/v2)
        self.dx, self.dy = d
        self.rx, self.ry = d[1], -d[0]      # facing +y: right is +x

    def uv(self, p):
        x, y = p[0] - self.x, p[1] - self.y
        return x * self.rx + y * self.ry, x * self.dx + y * self.dy

    def scr(self, p):
        u, v = self.uv(p)
        return WF / 2 + self.f * u / v, HZ - self.f * (p[2] - self.eye) / v

    def depth(self, p):
        return self.uv(p)[1]


def _clip(cam, pts):
    """clip a world polygon at the near plane, return screen points (or [] when all is behind)."""
    vs = [cam.depth(p) for p in pts]
    out = []
    n = len(pts)
    for i in range(n):
        a, b, va, vb = pts[i], pts[(i + 1) % n], vs[i], vs[(i + 1) % n]
        if va >= NEAR:
            out.append(a)
        if (va >= NEAR) != (vb >= NEAR):
            t = (NEAR - va) / (vb - va)
            out.append(tuple(a[k] + t * (b[k] - a[k]) for k in range(3)))
    return [cam.scr(p) for p in out]


def _path(c, sp):
    c.move_to(*sp[0])
    for q in sp[1:]:
        c.line_to(*q)
    c.close_path()


def _rough(sp):
    """the paper cut's slightly uneven edge: a fixed, tiny wobble per corner (seeded by the corner itself)."""
    if not STYLE[0]:
        return sp
    out = []
    for x, y in sp:
        h = math.sin(x * 12.9898 + y * 78.233) * 43758.5453
        h2 = math.sin(x * 39.346 + y * 11.135) * 24634.6345
        out.append((x + (h - math.floor(h) - 0.5) * 1.2, y + (h2 - math.floor(h2) - 0.5) * 1.2))
    return out


def quad(c, cam, pts, col, ink=True, lw=1.8, alpha=1.0, shadow=False):
    sp = _clip(cam, pts)
    if len(sp) < 3:
        return []
    sp = _rough(sp)
    if STYLE[0]:
        lw = lw * LW_V2 / 1.8
        if shadow:
            # the canon's cast: down and to the right, a thin thing close to its wall
            v = max(NEAR, sum(cam.depth(p) for p in pts) / len(pts))
            d = min(5.0, 0.06 * cam.f / v)
            c.new_path(); _path(c, [(x + d, y + d * 1.15) for x, y in sp])
            c.set_source_rgba(*SHADE, 0.30); c.fill()
    c.new_path(); _path(c, sp)
    c.set_source_rgba(*col, alpha)
    if ink:
        c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
    else:
        c.fill()
    return sp


def holed(c, cam, outer, holes, col, lw=1.8):
    """a wall with openings (doors, windows): filled even-odd, every edge inked."""
    so = _clip(cam, outer)
    if len(so) < 3:
        return
    c.new_path(); _path(c, so)
    for h in holes:
        sh = _clip(cam, h)
        if len(sh) >= 3:
            _path(c, sh)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)


def line(c, cam, a, b, col, lw=1.4):
    va, vb = cam.depth(a), cam.depth(b)
    if va < NEAR and vb < NEAR:
        return
    if va < NEAR:
        t = (NEAR - va) / (vb - va); a = tuple(a[k] + t * (b[k] - a[k]) for k in range(3))
    if vb < NEAR:
        t = (NEAR - vb) / (va - vb); b = tuple(b[k] + t * (a[k] - b[k]) for k in range(3))
    c.new_path(); c.move_to(*cam.scr(a)); c.line_to(*cam.scr(b))
    c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1); c.stroke()


def rod(c, cam, a, b, r_m, col):
    """a round bar (handrail): an inked thick line whose width follows depth."""
    v = max(NEAR, (cam.depth(a) + cam.depth(b)) / 2)
    w = max(2.0, 2 * r_m * cam.f / v)
    line(c, cam, a, b, INK, w + 2.6)
    line(c, cam, a, b, col, w)


def wall_rect(axis, const, a0, a1, z0, z1, off=0.0):
    """a rectangle on a wall: axis 'x' = the wall x=const (a along y), 'y' = the wall y=const (a along x)."""
    if axis == "x":
        k = const + off
        return [(k, a0, z0), (k, a1, z0), (k, a1, z1), (k, a0, z1)]
    k = const + off
    return [(a0, k, z0), (a1, k, z0), (a1, k, z1), (a0, k, z1)]


def box(c, cam, x0, x1, y0, y1, z0, z1, top, side, lw=1.8):
    """an upright box: only the faces turned to the camera."""
    cx, cy = cam.x, cam.y
    faces = []
    if cam.eye > z1:
        faces.append(([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top))
    if cy < y0:
        faces.append(([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], side))
    if cy > y1:
        faces.append(([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], side))
    if cx < x0:
        faces.append(([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], side))
    if cx > x1:
        faces.append(([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side))
    for pts, col in faces:
        quad(c, cam, pts, col, lw=lw)


def ring(cx, cy, z, r, n=28):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]


def floor_ring_fill(c, cam, x, y, rx, ry, col, a):
    sp = _clip(cam, [(x + rx * math.cos(2 * math.pi * i / 32), y + ry * math.sin(2 * math.pi * i / 32), 0.005)
                     for i in range(32)])
    if len(sp) >= 3:
        c.new_path(); _path(c, sp); c.set_source_rgba(*col, a); c.fill()


CONTACT_K = [1.0]       # opt-in (16 Dec, CtM 1.7 review: "the large oval"): props' contact strength; 1.0 = before


def contact(c, cam, x, y, w):
    """the canon's contact shadow: a soft spread and a tight core where a thing meets the floor."""
    if not STYLE[0]:
        return
    k = CONTACT_K[0]
    floor_ring_fill(c, cam, x + 0.06 * w, y - 0.04 * w, 0.62 * w, 0.5 * w, SHADE, 0.22 * k if k != 1.0 else 0.22)
    floor_ring_fill(c, cam, x + 0.03 * w, y, 0.46 * w, 0.36 * w, SHADE, 0.30 * k if k != 1.0 else 0.30)


def light_pool(c, cam, x, y, r, col=None, a=0.07):
    """warm light on the floor under a lamp: a few soft rings."""
    if not STYLE[0]:
        return
    col = col or C["warm"]
    if cam.depth((x, y, 0)) - r < 0.6:      # a pool under the camera's own feet: no lamp is drawn there either
        return
    sp = _clip(cam, [(x + r * math.cos(2 * math.pi * i / 32), y + r * math.sin(2 * math.pi * i / 32), 0.005)
                     for i in range(32)])
    if len(sp) < 3:
        return
    xs = [p[0] for p in sp]; ys = [p[1] for p in sp]
    X, Y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    c.save(); c.new_path(); _path(c, sp); c.clip()
    glow(c, X, Y, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2, col, a * 3.2)
    c.restore()


def mood(c, col, a):
    if STYLE[0]:
        c.set_source_rgba(*col, a); c.rectangle(0, 0, WF, HF); c.fill()


def depth_shade(c):
    """the ceiling darker as it goes up, the floor darker toward the camera: the room's depth."""
    if not STYLE[0]:
        return
    g = cairo.LinearGradient(0, 0, 0, HZ - 60)
    g.add_color_stop_rgba(0, *SHADE, 0.30); g.add_color_stop_rgba(1, *SHADE, 0.0)
    c.set_source(g); c.rectangle(0, 0, WF, HZ - 60); c.fill()
    g = cairo.LinearGradient(0, HZ + 200, 0, HF)
    g.add_color_stop_rgba(0, *SHADE, 0.0); g.add_color_stop_rgba(1, *SHADE, 0.22)
    c.set_source(g); c.rectangle(0, HZ + 200, WF, HF - HZ - 200); c.fill()


def glass_streak(c, cam, pts):
    """the canon's pane: one pale diagonal reflection inside the glass."""
    if not STYLE[0]:
        return
    sp = _clip(cam, pts)
    if len(sp) < 3:
        return
    xs = [p[0] for p in sp]; ys = [p[1] for p in sp]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    c.save(); c.new_path(); _path(c, sp); c.clip()
    w = x1 - x0
    for off, lw, a in ((0.15, 0.16, 0.16), (0.42, 0.06, 0.12)):
        c.new_path(); c.move_to(x0 + w * off, y1); c.line_to(x0 + w * (off + 0.55), y0)
        c.set_source_rgba(0.90, 0.95, 0.97, a); c.set_line_width(max(2, w * lw)); c.stroke()
    c.restore()


def paste(c, cam, img, corners, n=10):
    """an image laid on a wall rectangle in perspective, piecewise affine (n x n cells).
    corners: world points top-left, top-right, bottom-right, bottom-left."""
    tl, tr, br, bl = corners
    W_, H_ = img.get_width(), img.get_height()

    def wpt(u, v):
        top = [tl[k] + (tr[k] - tl[k]) * u for k in range(3)]
        bot = [bl[k] + (br[k] - bl[k]) * u for k in range(3)]
        return tuple(top[k] + (bot[k] - top[k]) * v for k in range(3))
    for i in range(n):
        for j in range(n):
            u0, u1, v0, v1 = i / n, (i + 1) / n, j / n, (j + 1) / n
            P = [wpt(u0, v0), wpt(u1, v0), wpt(u1, v1), wpt(u0, v1)]
            if min(cam.depth(p) for p in P) < NEAR:
                continue
            S = [cam.scr(p) for p in P]
            (x0, y0), (x1, y1), (x3, y3) = S[0], S[1], S[3]
            sx0, sy0, sw, sh = u0 * W_, v0 * H_, (u1 - u0) * W_, (v1 - v0) * H_
            m = cairo.Matrix((x1 - x0) / sw, (y1 - y0) / sw, (x3 - x0) / sh, (y3 - y0) / sh, x0, y0)
            mx_, my_ = sum(p[0] for p in S) / 4, sum(p[1] for p in S) / 4
            G = [(x + (0.8 if x > mx_ else -0.8), y + (0.8 if y > my_ else -0.8)) for x, y in S]
            c.save(); c.set_antialias(cairo.ANTIALIAS_NONE); c.new_path(); _path(c, G); c.clip()
            c.set_antialias(cairo.ANTIALIAS_DEFAULT)
            # grow the clip a hair so cells do not leave seams
            c.transform(m); c.translate(-sx0, -sy0)
            c.set_source_surface(img, 0, 0)
            c.rectangle(sx0 - 1, sy0 - 1, sw + 2, sh + 2); c.fill()
            c.restore()


_IMG = {}
DIRECTORY_X = [4.85]    # opt-in (CtM ledger 128): 1.55 = left of the lift (at 4.85 the lift cameras cut it at "6 U")


def directory_img():
    """the building's directory board: five small grey tenants, UptimeZ on 6 in gold and twice the size."""
    if "dir" in _IMG:
        return _IMG["dir"]
    w, h = 260, 340
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s_)
    c.set_source_rgb(0.20, 0.21, 0.25); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1)

    def row(y, hh, num, name, bg, fg, size):
        c.rectangle(14, y, w - 28, hh); c.set_source_rgb(*bg); c.fill()
        c.set_font_size(size); c.set_source_rgb(*fg)
        e = c.text_extents(num); c.move_to(26, y + hh / 2 + e.height / 2); c.show_text(num)
        size2 = size
        while size2 > 8:
            c.set_font_size(size2)
            if c.text_extents(name).width < w - 90:
                break
            size2 -= 1
        e = c.text_extents(name); c.move_to(62, y + hh / 2 + e.height / 2); c.show_text(name)
    row(14, 104, "6", "UPTIMEZ", (0.96, 0.80, 0.42), (0.16, 0.11, 0.09), 40)
    c.set_font_size(13); c.set_source_rgb(0.16, 0.11, 0.09)
    e = c.text_extents("GLOBAL HEADQUARTERS"); c.move_to(w / 2 - e.width / 2 + 16, 108); c.show_text("GLOBAL HEADQUARTERS")
    for i, (num, name) in enumerate([("5", "DENTIST"), ("4", "NOTARY"), ("3", "TAX ADVISOR"), ("2", "YOGA"),
                                     ("1", "LOBBY")]):
        row(132 + i * 40, 32, num, name, (0.30, 0.31, 0.36), (0.80, 0.80, 0.78), 17)
    _IMG["dir"] = s_
    return s_


PORTRAIT_CARD = [False]   # opt-in (CtM, Tomas 17 Dec): no name badge on Don in the portrait, "DON, FOUNDER" under it


def portrait_img():
    key = "don_nb" if PORTRAIT_CARD[0] else "don"
    if key not in _IMG:
        _IMG[key] = cairo.ImageSurface.create_from_png(os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "series",
            "bld_asset_don_portrait_nobadge.png" if PORTRAIT_CARD[0] else "bld_asset_don_portrait.png"))
    return _IMG[key]


def plaque_img():
    if "plaque" not in _IMG:
        _IMG["plaque"] = cairo.ImageSurface.create_from_png(os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "series", "bld_asset_plaque_don_founder.png"))
    return _IMG["plaque"]


def directory(c, cam):
    """G2: on the lobby's back wall, right of the lift and its call button."""
    a0, a1, z0, z1 = DIRECTORY_X[0], DIRECTORY_X[0] + 1.3, 1.0, 2.7
    quad(c, cam, wall_rect("y", LOB["y1"], a0 - 0.06, a1 + 0.06, z0 - 0.06, z1 + 0.06, -0.02), C["metal"],
         shadow=True)
    sgn = 1 if cam.rx > 0 else -1
    ya = LOB["y1"] - 0.03
    pts = [(a0, ya, z1), (a1, ya, z1), (a1, ya, z0), (a0, ya, z0)] if sgn > 0 else \
        [(a1, ya, z1), (a0, ya, z1), (a0, ya, z0), (a1, ya, z0)]
    paste(c, cam, directory_img(), pts)


# 17 Dec (Coming to the Meeting ledger 189, Tomas "A"): the 6th floor told apart from the ground floor, opt-in.
# LAND6: the company's floor: a carpet, the UptimeZ lockup on its walls instead of the two pictures, no plants,
# and Don's portrait raised above head height (no head of anyone standing under it overlaps it).
LAND6 = [False]


def logo_img():
    if "logo" not in _IMG:
        _IMG["logo"] = cairo.ImageSurface.create_from_png(
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand", "uptimez-lockup-dark.png"))
    return _IMG["logo"]


FLOORSIGN = [False]   # 17 Dec (ledger 189, Tomas): a big FLOOR 1 / FLOOR 6 plate beside each lift door, opt-in


def sign_img(n):
    k = "floor%s" % n
    if k not in _IMG:
        _IMG[k] = cairo.ImageSurface.create_from_png(
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series", "bld_asset_floor_%s.png" % n))
    return _IMG[k]


def floor_sign(c, cam, axis, const, a0, a1, z0, z1, inward, n):
    logo_panel(c, cam, axis, const, a0, a1, z0, z1, inward, img=sign_img(n), m=0.0)


def logo_panel(c, cam, axis, const, a0, a1, z0, z1, inward, img=None, m=0.05):
    """the lockup on a white panel on a wall (axis "x": an east/west wall at x = const)"""
    off = 0.02 * inward
    quad(c, cam, wall_rect(axis, const, a0, a1, z0, z1, off), (1, 1, 1), shadow=True)
    xa = const + 2.5 * off
    if axis == "x":
        ccw = ((cam.ry < 0) == (inward < 0)) != (inward > 0)
        pts = [(xa, a1 - m, z1 - m), (xa, a0 + m, z1 - m), (xa, a0 + m, z0 + m), (xa, a1 - m, z0 + m)] if ccw else \
            [(xa, a0 + m, z1 - m), (xa, a1 - m, z1 - m), (xa, a1 - m, z0 + m), (xa, a0 + m, z0 + m)]
    else:
        ya = const + 2.5 * off
        pts = [(a0 + m, ya, z1 - m), (a1 - m, ya, z1 - m), (a1 - m, ya, z0 + m), (a0 + m, ya, z0 + m)]
        if (cam.rx < 0) != (inward > 0):
            pts = [pts[1], pts[0], pts[3], pts[2]]
    paste(c, cam, img or logo_img(), pts)


def portrait(c, cam, ribbon=False):
    """G5: Don in a gold frame on the landing's east wall beside the office doors, over the bench (whoever waits,
    waits under him); seen from the corridor and from the lift's side."""
    a0, a1, z0, z1 = 4.55, 5.85, 1.05, 2.75          # y along the east wall (x = 4)
    if LAND6[0]:                                      # raised over every head, the same proportions
        a0, a1, z0, z1 = 4.72, 5.68, 1.78, 2.92
    xw = LAND["x1"]
    quad(c, cam, wall_rect("x", xw, a0 - 0.12, a1 + 0.12, z0 - 0.12, z1 + 0.12, -0.02), (0.85, 0.66, 0.28),
         shadow=True)
    quad(c, cam, wall_rect("x", xw, a0 - 0.05, a1 + 0.05, z0 - 0.05, z1 + 0.05, -0.025), (0.62, 0.45, 0.18), lw=1.2)
    xa = xw - 0.03
    # the image's left edge is the frame's edge on the camera's left
    pts = [(xa, a1, z1), (xa, a0, z1), (xa, a0, z0), (xa, a1, z0)] if cam.ry < 0 else \
        [(xa, a0, z1), (xa, a1, z1), (xa, a1, z0), (xa, a0, z0)]
    paste(c, cam, portrait_img(), pts)
    # a small brass plate under it: DON, no title (shape reads, words don't need to)
    if PORTRAIT_CARD[0]:                              # the brass plate as wide as the frame, its words on it
        b0, b1, h0, h1 = a0 + 0.02, a1 - 0.02, z0 - 0.36, z0 - 0.16
        quad(c, cam, wall_rect("x", xw, b0, b1, h0, h1, -0.03), C["plate"], lw=1.0, shadow=True)
        xp = xw - 0.035
        pts = [(xp, b1, h1), (xp, b0, h1), (xp, b0, h0), (xp, b1, h0)] if cam.ry < 0 else \
            [(xp, b0, h1), (xp, b1, h1), (xp, b1, h0), (xp, b0, h0)]
        paste(c, cam, plaque_img(), pts)
    else:
        quad(c, cam, wall_rect("x", xw, 4.95, 5.45, z0 - 0.32, z0 - 0.18, -0.03), C["plate"], lw=1.0)
    if ribbon:
        # the black ribbon across the frame's upper corner (after E17)
        tl = (xw - 0.04, a1 + 0.12 if cam.ry < 0 else a0 - 0.12, z1 + 0.12)
        d = -1 if cam.ry < 0 else 1
        r = [(xw - 0.045, tl[1] + d * 0.0, z1 - 0.30), (xw - 0.045, tl[1] + d * 0.0, z1 - 0.10),
             (xw - 0.045, tl[1] + d * 0.42, z1 + 0.12), (xw - 0.045, tl[1] + d * 0.62, z1 + 0.12)]
        quad(c, cam, r, (0.08, 0.08, 0.09), lw=1.4, shadow=True)


def ceiling_lamp(c, cam, x, y, h, r=0.32, drop=0.35):
    if cam.depth((x, y, h)) < 2.2:      # a lamp right over the camera fills the frame: leave it out
        return
    line(c, cam, (x, y, h), (x, y, h - drop + 0.12), INK, 2.0)
    side = ring(x, y, h - drop + 0.12, r)
    quad(c, cam, side, C["metal"])
    sp = quad(c, cam, ring(x, y, h - drop, r), C["lamp"])
    if sp:
        X = sum(p[0] for p in sp) / len(sp); Y = sum(p[1] for p in sp) / len(sp)
        s = cam.f / cam.depth((x, y, h))
        glow(c, X, Y + 0.6 * s, 1.6 * s, 1.0 * s, C["warm"], 0.16)


def tiles(c, cam, x0, x1, y0, y1, step=1.0, z=0.0):
    k = x0
    while k <= x1 + 1e-6:
        line(c, cam, (k, y0, z), (k, y1, z), C["tile"], 1.2); k += step
    k = y0
    while k <= y1 + 1e-6:
        line(c, cam, (x0, k, z), (x1, k, z), C["tile"], 1.2); k += step


def room(c, cam, x0, x1, y0, y1, h, holes=None, skip=(), wall=None):
    """the inside of a box room. holes: {'N'|'S'|'E'|'W': [hole rects]}; skip: walls not drawn (the 4th wall)."""
    holes = holes or {}
    wall = wall or C["wall"]
    quad(c, cam, [(x0, y0, h), (x1, y0, h), (x1, y1, h), (x0, y1, h)], C["ceil"])
    quad(c, cam, [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], C["floor"])
    tiles(c, cam, x0, x1, y0, y1)
    walls = {"N": wall_rect("y", y1, x0, x1, 0, h), "S": wall_rect("y", y0, x0, x1, 0, h),
             "W": wall_rect("x", x0, y0, y1, 0, h), "E": wall_rect("x", x1, y0, y1, 0, h)}
    # side walls a shade darker than the wall the camera faces
    if abs(cam.dy) >= abs(cam.dx):                  # v3: any direction (a three-quarter camera); the wall it
        facing = "N" if cam.dy > 0 else "S"          # faces most is the lit one
    else:
        facing = "E" if cam.dx > 0 else "W"
    for k in ("W", "E", "S", "N"):
        if k in skip:
            continue
        col = wall if k == facing else C["wall_s"]
        holed(c, cam, walls[k], holes.get(k, []), col)
    # the floor darker along every wall (the canon's three bands at the wall line)
    if STYLE[0]:
        for k, band in (("N", lambda d: [(x0, y1 - d, .004), (x1, y1 - d, .004), (x1, y1, .004), (x0, y1, .004)]),
                        ("S", lambda d: [(x0, y0, .004), (x1, y0, .004), (x1, y0 + d, .004), (x0, y0 + d, .004)]),
                        ("W", lambda d: [(x0, y0, .004), (x0 + d, y0, .004), (x0 + d, y1, .004), (x0, y1, .004)]),
                        ("E", lambda d: [(x1 - d, y0, .004), (x1, y0, .004), (x1, y1, .004), (x1 - d, y1, .004)])):
            if k in skip:
                continue
            for d, a in ((0.9, 0.06), (0.45, 0.08), (0.18, 0.10)):
                sp = _clip(cam, band(d))
                if len(sp) >= 3:
                    c.new_path(); _path(c, sp); c.set_source_rgba(*SHADE, a); c.fill()
    # skirting along the floor
    for k, (a, b) in {"N": ((x0, y1), (x1, y1)), "S": ((x0, y0), (x1, y0)),
                      "W": ((x0, y0), (x0, y1)), "E": ((x1, y0), (x1, y1))}.items():
        if k not in skip:
            line(c, cam, (*a, 0.08), (*b, 0.08), C["skirt"], 1.6)


# ------------------------------------------------------------------------------------------------- props
def plant(c, cam, x, y, pot_w=0.45, pot_h=0.6, size=1.0):
    contact(c, cam, x, y, pot_w * 1.3)
    box(c, cam, x - pot_w / 2, x + pot_w / 2, y - pot_w / 2, y + pot_w / 2, 0, pot_h, C["pot_d"], C["pot"])
    v = cam.depth((x, y, pot_h))
    if v < NEAR:
        return
    X, Y = cam.scr((x, y, pot_h))
    s = cam.f / v * size
    leaves = [(-60, 0.95), (-35, 1.15), (-12, 1.25), (12, 1.2), (36, 1.1), (62, 0.9), (-80, 0.7), (82, 0.7)]
    for i, (ang, ln) in enumerate(leaves):
        a = math.radians(ang - 90)
        bx, by = X, Y - 0.05 * s
        tx, ty = bx + math.cos(a) * ln * s, by + math.sin(a) * ln * s
        nx, ny = -math.sin(a) * 0.13 * s, math.cos(a) * 0.13 * s
        mx, my = (bx + tx) / 2, (by + ty) / 2
        c.new_path(); c.move_to(bx, by)
        c.curve_to(mx + nx, my + ny, tx + nx * 0.3, ty + ny * 0.3, tx, ty)
        c.curve_to(tx - nx * 0.3, ty - ny * 0.3, mx - nx, my - ny, bx, by)
        c.set_source_rgb(*(C["leaf"] if i % 2 else C["leaf_d"])); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.8 if STYLE[0] else 1.5); c.stroke()
        if STYLE[0]:
            # the midrib and a lit edge on the side toward the light (the canon's ficus)
            c.new_path(); c.move_to(bx, by); c.line_to(mx * 0.3 + tx * 0.7, my * 0.3 + ty * 0.7)
            c.set_source_rgba(0.12, 0.22, 0.14, 0.8); c.set_line_width(0.9); c.stroke()
            c.new_path(); c.move_to(mx + nx * 0.6, my + ny * 0.6); c.line_to(tx + nx * 0.2, ty + ny * 0.2)
            c.set_source_rgba(0.62, 0.78, 0.48, 0.55); c.set_line_width(1.4); c.stroke()


def bench(c, cam, x0, x1, y0, y1):
    """seat 0.45 high on two metal frames."""
    contact(c, cam, (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) * 0.9)
    for xl in (x0 + 0.08, x1 - 0.12):
        box(c, cam, xl, xl + 0.04, y0 + 0.05, y1 - 0.05, 0, 0.36, C["metal"], C["metal"], lw=1.2)
    box(c, cam, x0, x1, y0, y1, 0.36, 0.48, C["bench"], C["bench_d"])


def picture(c, cam, axis, const, a0, a1, z0, z1, inward):
    off = 0.02 * inward
    quad(c, cam, wall_rect(axis, const, a0, a1, z0, z1, off), C["metal"], shadow=True)
    m = 0.06
    quad(c, cam, wall_rect(axis, const, a0 + m, a1 - m, z0 + m, z1 - m, off * 1.5), C["pic"], lw=1.2)
    w = a1 - a0 - 4 * m
    quad(c, cam, wall_rect(axis, const, a0 + 2 * m, a0 + 2 * m + w * 0.55, z0 + 2 * m, z1 - 2 * m, off * 2),
         C["pic_a"], ink=False)
    quad(c, cam, wall_rect(axis, const, a0 + 2 * m + w * 0.35, a1 - 2 * m, z0 + 2 * m, (z0 + z1) / 2, off * 2.2),
         C["pic_b"], ink=False)


def slats(c, cam, axis, const, a0, a1, h, inward, n=None):
    off = 0.03 * inward
    quad(c, cam, wall_rect(axis, const, a0, a1, 0, h, off * 0.5), C["slat_d"])
    step = 0.16
    a = a0 + 0.04
    while a + 0.09 < a1:
        quad(c, cam, wall_rect(axis, const, a, a + 0.09, 0.02, h - 0.02, off), C["slat"], lw=1.0)
        a += step


def text_on(c, cam, p, s_m, txt, col, bold=True):
    """text centred at world point p, height s_m metres (front-on walls only)."""
    v = cam.depth(p)
    if v < NEAR:
        return
    X, Y = cam.scr(p)
    c.select_font_face("DejaVu Sans", 0, 1 if bold else 0)
    c.set_font_size(max(4.0, s_m * cam.f / v))
    e = c.text_extents(txt)
    c.move_to(X - e.width / 2 - e.x_bearing, Y + e.height / 2)
    c.set_source_rgb(*col); c.show_text(txt)


def floor_display(c, cam, axis, const, mid, z, inward, lit, w=0.9, h=0.2):
    off = 0.03 * inward
    quad(c, cam, wall_rect(axis, const, mid - w / 2, mid + w / 2, z, z + h, off), C["disp"], shadow=True)
    sgn = 1
    if axis == "y":
        sgn = 1 if cam.rx > 0 else -1
    else:
        sgn = 1 if cam.ry > 0 else -1
    for i in range(6):
        a = mid + sgn * (-w / 2 + w * (i + 0.5) / 6)
        p = (const + off * 1.4, a, z + h / 2) if axis == "x" else (a, const + off * 1.4, z + h / 2)
        if i + 1 == lit:
            cell = 0.11
            r = wall_rect(axis, const, a - cell / 2 * sgn, a + cell / 2 * sgn, z + 0.03, z + h - 0.03, off * 1.2)
            quad(c, cam, r, C["lamp"], lw=1.0)
            text_on(c, cam, p, 0.12, str(i + 1), INK)
        else:
            text_on(c, cam, p, 0.12, str(i + 1), (0.86, 0.85, 0.80))


def call_button(c, cam, axis, const, a, z, inward):
    off = 0.02 * inward
    quad(c, cam, wall_rect(axis, const, a - 0.06, a + 0.06, z - 0.12, z + 0.12, off), C["steel_d"], lw=1.2,
         shadow=True)
    p = (const + off * 2, a, z + 0.04) if axis == "x" else (a, const + off * 2, z + 0.04)
    v = cam.depth(p)
    if v > NEAR:
        X, Y = cam.scr(p); r = 0.035 * cam.f / v
        c.new_path(); c.arc(X, Y, r, 0, 2 * math.pi); c.set_source_rgb(*C["lamp"]); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()


def lift_doors(c, cam, axis, const, mid, inward, open_frac, w=1.1, h=2.2, car=None):
    """the lift's frame and two sliding leaves; car(c, cam) draws the lit car behind when open."""
    a0, a1 = mid - w / 2, mid + w / 2
    hole = wall_rect(axis, const, a0, a1, 0, h)
    if open_frac > 0 and car is not None:
        c.save(); sp = _clip(cam, hole)
        if len(sp) >= 3:
            c.new_path(); _path(c, sp); c.clip(); car(c, cam)
            c.new_path(); _path(c, sp); c.set_source_rgba(*C["warm"], 0.10 if STYLE[0] else 0.22); c.fill()
            if STYLE[0]:
                # the car's own side walls in shade at both edges of the opening, a dark line at the sill: depth
                xs = [p[0] for p in sp]; ys = [p[1] for p in sp]
                x0_, x1_, y0_, y1_ = min(xs), max(xs), min(ys), max(ys)
                ww = x1_ - x0_
                for gx0, gx1 in ((x0_, x0_ + ww * 0.22), (x1_, x1_ - ww * 0.22)):
                    g = cairo.LinearGradient(gx0, 0, gx1, 0)
                    g.add_color_stop_rgba(0, *SHADE, 0.45); g.add_color_stop_rgba(1, *SHADE, 0.0)
                    c.set_source(g); c.rectangle(min(gx0, gx1), y0_, abs(gx1 - gx0), y1_ - y0_); c.fill()
                g = cairo.LinearGradient(0, y0_, 0, y0_ + (y1_ - y0_) * 0.25)
                g.add_color_stop_rgba(0, *SHADE, 0.30); g.add_color_stop_rgba(1, *SHADE, 0.0)
                c.set_source(g); c.rectangle(x0_, y0_, ww, (y1_ - y0_) * 0.25); c.fill()
        c.restore()
    elif open_frac > 0:
        quad(c, cam, hole, C["lamp"])
    off = 0.03 * inward
    fw = 0.12
    quad(c, cam, wall_rect(axis, const, a0 - fw, a0, 0, h + fw, off), C["frame"])
    quad(c, cam, wall_rect(axis, const, a1, a1 + fw, 0, h + fw, off), C["frame"])
    quad(c, cam, wall_rect(axis, const, a0 - fw, a1 + fw, h, h + fw, off), C["frame"])
    leaf = w / 2 * (1 - open_frac)
    if leaf > 0.005:
        quad(c, cam, wall_rect(axis, const, a0, a0 + leaf, 0, h, off * 0.5), C["steel"])
        quad(c, cam, wall_rect(axis, const, a1 - leaf, a1, 0, h, off * 0.5), C["steel"])
    if open_frac > 0:
        # warm light spilling onto the floor in front of the open doors
        g0 = (a0 + 0.1, const, 0.0) if axis == "y" else (const, a0 + 0.1, 0.0)
        p = (mid, const + inward * 0.9, 0.0) if axis == "y" else (const + inward * 0.9, mid, 0.0)
        v = cam.depth(p)
        if v > NEAR:
            X, Y = cam.scr(p); s = cam.f / v
            glow(c, X, Y, 0.9 * s * open_frac + 0.2 * s, 0.35 * s, C["warm"], 0.35)


def car_inside(depth=1.6, w=1.8, h=2.4, axis="y", const=0.0, mid=0.0, inward=1):
    """the lit lift car seen through its open doors: a box room beyond the wall."""
    def draw(c, cam):
        if axis == "y":
            x0, x1 = mid - w / 2, mid + w / 2
            y0, y1 = (const - depth, const) if inward > 0 else (const, const + depth)
        else:
            y0, y1 = mid - w / 2, mid + w / 2
            x0, x1 = (const - depth, const) if inward > 0 else (const, const + depth)
        old = dict(C)
        if STYLE[0]:
            # v2: a lit warm box (the audit: "it resembles a cupboard")
            C["wall"], C["wall_s"], C["ceil"], C["floor"], C["tile"] = (0.80, 0.72, 0.58), (0.68, 0.60, 0.48), \
                (0.88, 0.80, 0.62), (0.60, 0.55, 0.50), (0.52, 0.47, 0.43)
        else:
            C["wall"], C["wall_s"], C["ceil"], C["floor"] = C["steel"], C["steel_d"], (0.85, 0.74, 0.52), \
                (0.62, 0.60, 0.58)
        room(c, cam, x0, x1, y0, y1, h)
        C.update(old)
        if STYLE[0]:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            quad(c, cam, [(cx_ - 0.5, cy_ - 0.4, h - 0.01), (cx_ + 0.5, cy_ - 0.4, h - 0.01),
                          (cx_ + 0.5, cy_ + 0.4, h - 0.01), (cx_ - 0.5, cy_ + 0.4, h - 0.01)], C["lamp"], lw=1.2)
            light_pool(c, cam, cx_, cy_, 0.7, a=0.08)
            # the sill: a steel strip across the doorway
            if axis == "y":
                quad(c, cam, [(mid - 0.55, const - 0.06, 0.01), (mid + 0.55, const - 0.06, 0.01),
                              (mid + 0.55, const + 0.06, 0.01), (mid - 0.55, const + 0.06, 0.01)], C["frame"], lw=1.2)
            else:
                quad(c, cam, [(const - 0.06, mid - 0.55, 0.01), (const + 0.06, mid - 0.55, 0.01),
                              (const + 0.06, mid + 0.55, 0.01), (const - 0.06, mid + 0.55, 0.01)], C["frame"], lw=1.2)
        if axis == "y":
            far = y0 if inward > 0 else y1
            rod(c, cam, (x0 + 0.1, far + 0.04 * inward, 0.95), (x1 - 0.1, far + 0.04 * inward, 0.95), 0.025,
                C["frame"])
        else:
            far = x0 if inward > 0 else x1
            rod(c, cam, (far + 0.04 * inward, y0 + 0.1, 0.95), (far + 0.04 * inward, y1 - 0.1, 0.95), 0.025,
                C["frame"])
        X, Y = cam.scr(((x0 + x1) / 2, (y0 + y1) / 2, h))
        glow(c, X, Y + 40, 90, 70, C["warm"], 0.45)
    return draw


# --------------------------------------------------------------------------------------- outside backdrops
def night_city(c, cam, d_far, along, axis, sign, seed=3, z_top=30):
    """a plain city at night far beyond a window: blocks of varied height, a few lit windows. No landmark."""
    import random
    rnd = random.Random(seed)
    a = along[0]
    while a < along[1]:
        bw = rnd.uniform(8, 18); bh = rnd.uniform(6, z_top)
        col = C["city"] if rnd.random() < 0.5 else C["city_b"]
        y = d_far + rnd.uniform(0, 15)
        if axis == "y":
            pts = [(a, y * sign, -20), (a + bw, y * sign, -20), (a + bw, y * sign, bh), (a, y * sign, bh)]
        else:
            pts = [(y * sign, a, -20), (y * sign, a + bw, -20), (y * sign, a + bw, bh), (y * sign, a, bh)]
        quad(c, cam, pts, col, lw=1.2)
        for k in range(rnd.randint(1, 4)):
            wa = a + rnd.uniform(1, bw - 2); wz = rnd.uniform(-10, bh - 3)
            if axis == "y":
                wp = [(wa, y * sign - 0.1 * sign, wz), (wa + 1.4, y * sign - 0.1 * sign, wz),
                      (wa + 1.4, y * sign - 0.1 * sign, wz + 1.8), (wa, y * sign - 0.1 * sign, wz + 1.8)]
            else:
                wp = [(y * sign - 0.1 * sign, wa, wz), (y * sign - 0.1 * sign, wa + 1.4, wz),
                      (y * sign - 0.1 * sign, wa + 1.4, wz + 1.8), (y * sign - 0.1 * sign, wa, wz + 1.8)]
            quad(c, cam, wp, C["win"], ink=False)
        a += bw + rnd.uniform(-2, 3)


def sky(c, top=0, bottom=HF):
    c.rectangle(0, top, WF, bottom - top); c.set_source_rgb(*C["sky"]); c.fill()


def street_lamp(c, cam, x, y, h=5.0):
    v = cam.depth((x, y, h))
    if v < NEAR:
        return
    rod(c, cam, (x, y, 0), (x, y, h), 0.07, C["metal"])
    X, Y = cam.scr((x, y, h)); s = cam.f / v
    c.new_path(); c.arc(X, Y, 0.35 * s, math.pi, 2 * math.pi); c.close_path()
    c.set_source_rgb(*C["metal"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.5); c.stroke()
    c.new_path(); c.arc(X, Y, 0.22 * s, 0, math.pi); c.set_source_rgb(*C["lamp"]); c.fill()
    glow(c, X, Y + 2.0 * s, 1.6 * s, 2.6 * s, C["warm"], 0.22)


def car_side(c, cam, x0, x1, y, lights_toward=+1):
    """a parked dark sedan seen from its side (the street's long axis is x)."""
    body = [(x0, y, 0.25), (x1, y, 0.25), (x1, y, 0.8), (x0, y, 0.8)]
    quad(c, cam, body, C["car"])
    L = x1 - x0
    cab = [(x0 + 0.28 * L, y, 0.8), (x0 + 0.72 * L, y, 0.8), (x0 + 0.62 * L, y, 1.3), (x0 + 0.36 * L, y, 1.3)]
    quad(c, cam, cab, C["car"])
    quad(c, cam, [(x0 + 0.33 * L, y - 0.01, 0.84), (x0 + 0.49 * L, y - 0.01, 0.84), (x0 + 0.49 * L, y - 0.01, 1.24),
                  (x0 + 0.39 * L, y - 0.01, 1.24)], C["car_g"], lw=1.2)
    quad(c, cam, [(x0 + 0.51 * L, y - 0.01, 0.84), (x0 + 0.68 * L, y - 0.01, 0.84), (x0 + 0.6 * L, y - 0.01, 1.24),
                  (x0 + 0.51 * L, y - 0.01, 1.24)], C["car_g"], lw=1.2)
    for wx in (x0 + 0.2 * L, x0 + 0.8 * L):
        v = cam.depth((wx, y, 0.3))
        if v > NEAR:
            X, Y = cam.scr((wx, y - 0.02, 0.3)); r = 0.3 * cam.f / v
            c.new_path(); c.arc(X, Y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
            c.new_path(); c.arc(X, Y, r * 0.45, 0, 2 * math.pi); c.set_source_rgb(0.5, 0.52, 0.56); c.fill()
    hx = x1 if lights_toward > 0 else x0
    v = cam.depth((hx, y, 0.6))
    if v > NEAR:
        X, Y = cam.scr((hx, y - 0.02, 0.62)); s = cam.f / v
        c.new_path(); c.rectangle(X - 0.08 * s, Y - 0.07 * s, 0.16 * s, 0.14 * s)
        c.set_source_rgb(*C["lamp"]); c.fill()
        glow(c, X + lights_toward * 0.8 * s, Y, 1.2 * s, 0.5 * s, C["warm"], 0.3)


def street_out(c, cam, lob_x_to_bld):
    """what stands across the front street, seen from the lobby (lobby coordinates; the front wall is y=0)."""
    sky(c)
    xs = (-40, 50)
    night_city(c, cam, 40, xs, "y", -1, seed=11, z_top=22)
    # the block across the street: a dark facade at y=-16 with a few lit windows
    quad(c, cam, [(xs[0], -16, 0), (xs[1], -16, 0), (xs[1], -16, 14), (xs[0], -16, 14)], (0.22, 0.25, 0.32))
    import random
    rnd = random.Random(5)
    for fx in range(-30, 45, 4):
        for fz in (1.2, 4.6, 8.0, 11.4):
            lit = rnd.random() < 0.18
            quad(c, cam, [(fx, -15.95, fz), (fx + 1.8, -15.95, fz), (fx + 1.8, -15.95, fz + 2.0),
                          (fx, -15.95, fz + 2.0)], C["win"] if lit else C["dark_win"], lw=1.0)
    quad(c, cam, [(xs[0], -16, 0.0), (xs[1], -16, 0.0), (xs[1], -12, 0.0), (xs[0], -12, 0.0)], C["walk"], lw=1.2)
    quad(c, cam, [(xs[0], -12, 0.0), (xs[1], -12, 0.0), (xs[1], -3, 0.0), (xs[0], -3, 0.0)], C["road"], ink=False)
    for x in range(xs[0], xs[1], 6):
        line(c, cam, (x, -7.5, 0.01), (x + 2.6, -7.5, 0.01), C["dash"], 2.2)
    quad(c, cam, [(xs[0], -3, 0.0), (xs[1], -3, 0.0), (xs[1], 0, 0.0), (xs[0], 0, 0.0)], C["walk"], lw=1.2)
    line(c, cam, (xs[0], -3, 0.02), (xs[1], -3, 0.02), C["kerb"], 2.0)
    street_lamp(c, cam, lob_x_to_bld(-1.2), -2.4)
    car_side(c, cam, 0.3, 4.6, -3.6, lights_toward=+1)


# --------------------------------------------------------------------------------------------- places
# The lobby: x 0..7 (building x 4.5..11.5), y 0 (the street front) .. 8, h 3.2.
LOB = dict(x0=0.0, x1=7.0, y0=0.0, y1=8.0, h=3.2, door=(2.6, 4.4, 2.5), lift=3.5)


def _lob_x(bx):
    return bx - 4.5


def lobby(c, cam, open_frac=0.0, outside=True):
    L = LOB
    d0, d1, dh = L["door"]
    if outside and cam.y > 0:
        street_out(c, cam, _lob_x)
    room(c, cam, L["x0"], L["x1"], L["y0"], L["y1"], L["h"], holes={"S": [wall_rect("y", 0, d0, d1, 0, dh)]})
    depth_shade(c)
    light_pool(c, cam, 3.5, 2.6, 1.5); light_pool(c, cam, 3.5, 5.6, 1.5)
    # the street doors (inside face): frame, glass tint, handles
    if cam.y > 0:
        street_doors(c, cam, 0.0, +1)
        quad(c, cam, [(d0 + 0.1, 0.05, 0.0), (d1 - 0.1, 0.05, 0.0), (d1 - 0.1, 1.0, 0.0), (d0 + 0.1, 1.0, 0.0)],
             C["mat"], lw=1.4)
    # east wall: wood slats and the bench; west wall: the picture
    slats(c, cam, "x", L["x1"], 0.6, 3.2, L["h"], -1)
    picture(c, cam, "x", L["x0"], 3.6, 4.8, 1.3, 2.2, +1)
    for hook in WALL_HOOKS:              # opt-in (22 Dec, S2 dentist): extra wall things drawn before the props
        hook(c, cam)
    # the back wall: the lift, its display, the call button
    lift_doors(c, cam, "y", L["y1"], L["lift"], -1, open_frac,
               car=car_inside(axis="y", const=L["y1"], mid=L["lift"], inward=-1))
    floor_display(c, cam, "y", L["y1"], L["lift"], 2.5, -1, lit=LIFT_LIT[0] or 1)
    if FLOORSIGN[0]:
        floor_sign(c, cam, "y", L["y1"], L["lift"] + 1.1, L["lift"] + 1.61, 1.26, 1.72, -1, "1")
    call_button(c, cam, "y", L["y1"], L["lift"] + 0.95, 1.15, -1)
    if "directory" in LAYERS:
        directory(c, cam)
    ceiling_lamp(c, cam, 3.5, 2.6, L["h"]); ceiling_lamp(c, cam, 3.5, 5.6, L["h"])
    # free things, far to near
    things = [(8.0 - 0.5, lambda: plant(c, cam, 1.9, 7.4)),
              (5.0, lambda: bench(c, cam, 6.4, 6.95, 4.0, 5.9)),
              (1.0, lambda: plant(c, cam, 0.5, 0.6, size=1.15))]
    for d, fn in sorted(things, key=lambda t: -cam.depth((3.5, t[0], 0)) if True else 0):
        fn()


def street_leaf(c, cam, ang_deg=95.0, x1=4.4, w=0.9, h=2.5):
    """the right leaf of the street doors swung out onto the pavement about its hinge at x1 (opt-in, the blocking)."""
    a = math.radians(ang_deg)
    hx, hy = x1, 0.0
    ex, ey = hx - w * math.cos(a), hy - w * math.sin(a)
    pts = [(hx, hy, 0), (ex, ey, 0), (ex, ey, h), (hx, hy, h)]
    quad(c, cam, pts, C["glass"], ink=False, alpha=0.38)
    glass_streak(c, cam, pts)
    fw = 0.08
    for t0, t1, z0, z1 in ((0, 1, 0, fw), (0, 1, h - fw, h), (0, fw / w, 0, h), (1 - fw / w, 1, 0, h)):
        p0 = (hx + (ex - hx) * t0, hy + (ey - hy) * t0); p1 = (hx + (ex - hx) * t1, hy + (ey - hy) * t1)
        quad(c, cam, [(p0[0], p0[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], z1), (p0[0], p0[1], z1)], C["metal"],
             lw=1.2)
    hp = (hx + (ex - hx) * 0.85, hy + (ey - hy) * 0.85)
    rod(c, cam, (hp[0], hp[1], 0.85), (hp[0], hp[1], 1.45), 0.02, C["frame"])


def street_doors(c, cam, y, inward, x0=2.6, x1=4.4, h=2.5):
    if STREET_OPEN[0]:
        x1 = (x0 + x1) / 2 + 0.04          # only the left leaf stays in the frame
    off = 0.02 * inward
    quad(c, cam, wall_rect("y", y, x0, x1, 0, h, off), C["glass"], ink=False, alpha=0.28)
    glass_streak(c, cam, wall_rect("y", y, x0, x1, 0, h, off))
    fw = 0.08
    for a0, a1, z0, z1 in [(x0, x0 + fw, 0, h), (x1 - fw, x1, 0, h), ((x0 + x1) / 2 - fw / 2, (x0 + x1) / 2 + fw / 2, 0, h),
                           (x0, x1, h - fw, h), (x0, x1, 0, fw)]:
        quad(c, cam, wall_rect("y", y, a0, a1, z0, z1, off * 1.5), C["metal"], lw=1.2)
    m = (x0 + x1) / 2
    for hx in (m - 0.16, m + 0.16):
        rod(c, cam, (hx, y + off * 4, 0.85), (hx, y + off * 4, 1.45), 0.02, C["frame"])


# The lift car: x 0..1.8, y 0 (its doors) .. 1.6, h 2.4. Inside, facing the doors: the panel on the right (low x),
# the mirror on the left side wall (x=1.8).
CAR = dict(x0=0.0, x1=1.8, y0=0.0, y1=1.6, h=2.4, door=(0.45, 1.35))


def car(c, cam, lit_floor=1, back=False):
    """the camera stands where the removed wall would be (the sitcom's 4th wall); the side walls run on to it."""
    K = CAR
    old = dict(C)
    C["wall"], C["wall_s"], C["floor"] = C["steel"], C["steel_d"], (0.55, 0.56, 0.60)
    if back:
        room(c, cam, K["x0"], K["x1"], min(K["y0"], cam.y - 0.6), K["y1"], K["h"], skip=("S",))
    else:
        room(c, cam, K["x0"], K["x1"], K["y0"], max(K["y1"], cam.y + 0.6), K["h"], skip=("N",))
    C.update(old)
    depth_shade(c)
    light_pool(c, cam, 0.9, 0.8, 0.9, a=0.08)
    # the light panel in the ceiling
    quad(c, cam, [(0.35, 0.35, 2.39), (1.45, 0.35, 2.39), (1.45, 1.25, 2.39), (0.35, 1.25, 2.39)], C["lamp"])
    # vertical panel seams on the walls
    for xs in ((0.6, 1.2) if back else ()):          # the back wall's seams only where the back wall is drawn
        line(c, cam, (xs, 1.59, 0.1), (xs, 1.59, 2.38), C["steel_d"], 1.2)
    for ys in (0.55, 1.05):
        line(c, cam, (0.01, ys, 0.1), (0.01, ys, 2.38), C["steel_d"], 1.2)
        line(c, cam, (1.79, ys, 0.1), (1.79, ys, 2.38), C["steel_d"], 1.2)
    # the mirror on the east side wall
    quad(c, cam, wall_rect("x", 1.8, 0.3, 1.3, 1.05, 2.05, -0.02), C["frame"])
    quad(c, cam, wall_rect("x", 1.8, 0.36, 1.24, 1.11, 1.99, -0.03), C["mirror"], lw=1.2)
    if STYLE[0]:
        glass_streak(c, cam, wall_rect("x", 1.8, 0.36, 1.24, 1.11, 1.99, -0.03))
    else:
        line(c, cam, (1.765, 0.5, 1.95), (1.765, 0.9, 1.2), (0.80, 0.86, 0.92), 3.0)
    # handrails: both side walls and the back wall
    rod(c, cam, (0.05, 0.15, 0.95), (0.05, 1.45, 0.95), 0.025, C["frame"])
    rod(c, cam, (1.75, 0.15, 0.95), (1.75, 1.45, 0.95), 0.025, C["frame"])
    if not back:
        # the doors (inside), the display over them, the button panel on their right
        d0, d1 = K["door"]
        quad(c, cam, wall_rect("y", 0, d0 - 0.06, d1 + 0.06, 0, 2.16, 0.01), C["frame"])
        quad(c, cam, wall_rect("y", 0, d0, (d0 + d1) / 2, 0, 2.1, 0.02), C["steel"])
        quad(c, cam, wall_rect("y", 0, (d0 + d1) / 2, d1, 0, 2.1, 0.02), C["steel"])
        floor_display(c, cam, "y", 0, (d0 + d1) / 2, 2.18, +1, lit=lit_floor, w=0.8, h=0.16)
        quad(c, cam, wall_rect("y", 0, 0.12, 0.36, 0.9, 1.6, 0.02), C["steel_d"])
        for i in range(6):
            p = (0.24, 0.035, 1.0 + i * 0.1)
            v = cam.depth(p)
            X, Y = cam.scr(p); r = 0.035 * cam.f / v
            c.new_path(); c.arc(X, Y, r, 0, 2 * math.pi)
            c.set_source_rgb(*(C["lamp"] if i + 1 == lit_floor else C["disp"])); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()
            text_on(c, cam, p, 0.045, str(i + 1), INK if i + 1 == lit_floor else (0.9, 0.9, 0.85))
    else:
        rod(c, cam, (0.15, 1.55, 0.95), (1.65, 1.55, 0.95), 0.025, C["frame"])
        X, Y = cam.scr((0.9, 0.8, 2.4))
        glow(c, X, Y + 60, 160, 120, C["warm"], 0.22)


# The landing (6th floor): x 0..4, y 0..7, h 3. The lift on the west wall, the office doors on the east wall, the tall
# window at the north end.
LAND = dict(x0=0.0, x1=4.0, y0=0.0, y1=7.0, h=3.0, lift=2.9, office=(2.6, 4.2), win=(0.6, 3.4, 0.4, 2.8))


def office_beyond(c, cam):
    """the dim office behind the landing's glass doors: desks, chairs, one desk lamp on."""
    old = dict(C)
    C["wall"], C["wall_s"], C["ceil"], C["floor"], C["tile"] = (0.22, 0.25, 0.33), (0.19, 0.22, 0.30), \
        (0.18, 0.20, 0.27), (0.24, 0.26, 0.33), (0.21, 0.23, 0.30)
    room(c, cam, 4.0, 12.0, -2.0, 9.0, 3.0)
    C.update(old)
    for (x, y0) in [(7.0, 1.2), (7.0, 4.4), (10.0, 1.2), (10.0, 4.4)]:
        box(c, cam, x - 0.4, x + 0.4, y0, y0 + 1.6, 0.0, 0.75, C["desk"], (0.24, 0.22, 0.22), lw=1.2)
        box(c, cam, x - 1.0, x - 0.55, y0 + 0.6, y0 + 1.0, 0.0, 1.0, C["metal"], C["metal"], lw=1.0)
        box(c, cam, x - 0.1, x + 0.05, y0 + 0.5, y0 + 1.1, 0.75, 1.15, C["metal"], (0.30, 0.34, 0.44), lw=1.0)
    p = (7.0, 5.6, 1.1)
    X, Y = cam.scr(p); s = cam.f / cam.depth(p)
    glow(c, X, Y + 0.2 * s, 1.0 * s, 0.6 * s, C["warm"], 0.5)
    c.new_path(); c.arc(X, Y, 0.1 * s, math.pi, 2 * math.pi); c.close_path()
    c.set_source_rgb(*C["metal"]); c.fill()


def landing(c, cam, open_frac=0.0):
    L = LAND
    w0, w1, wz0, wz1 = L["win"]
    o0, o1 = L["office"]
    # beyond the openings first: the city through the window, the office through the glass doors
    if cam.depth((2.0, 30.0, 1.5)) > 1.0:
        c.save(); sp = _clip(cam, wall_rect("y", 7.0, w0, w1, wz0, wz1))
        if len(sp) >= 3:
            c.new_path(); _path(c, sp); c.clip(); sky(c)
            night_city(c, cam, 45, (-60, 60), "y", +1, seed=7, z_top=6)
        c.restore()
    if cam.x < 4.0:
        c.save(); sp = _clip(cam, wall_rect("x", 4.0, o0, o1, 0, 2.6))
        if len(sp) >= 3:
            c.new_path(); _path(c, sp); c.clip(); office_beyond(c, cam)
        c.restore()
    room(c, cam, L["x0"], L["x1"], L["y0"], L["y1"], L["h"],
         holes={"N": [wall_rect("y", 7.0, w0, w1, wz0, wz1)], "E": [wall_rect("x", 4.0, o0, o1, 0, 2.6)]})
    if LAND6[0]:                                      # the company's carpet, a border round it
        quad(c, cam, [(0.0, 0.0, 0.004), (4.0, 0.0, 0.004), (4.0, 7.0, 0.004), (0.0, 7.0, 0.004)], (0.24, 0.27, 0.36), ink=False)
    depth_shade(c)
    light_pool(c, cam, 2.0, 1.6, 1.2); light_pool(c, cam, 2.0, 4.6, 1.2)
    if STYLE[0]:
        # the window's cool moonlight laid on the floor in front of it
        sp = _clip(cam, [(w0, 7.0, .006), (w1, 7.0, .006), (w1 + 0.3, 5.2, .006), (w0 - 0.3, 5.2, .006)])
        if len(sp) >= 3:
            c.new_path(); _path(c, sp); c.set_source_rgba(0.55, 0.67, 0.73, 0.12); c.fill()
    # window frame and mullion; office door frames, glass, handles
    for a0, a1, z0, z1 in [(w0, w1, wz0, wz0 + 0.08), (w0, w1, wz1 - 0.08, wz1), (w0, w0 + 0.08, wz0, wz1),
                           (w1 - 0.08, w1, wz0, wz1), ((w0 + w1) / 2 - 0.04, (w0 + w1) / 2 + 0.04, wz0, wz1)]:
        quad(c, cam, wall_rect("y", 7.0, a0, a1, z0, z1, -0.02), C["metal"], lw=1.0)
    quad(c, cam, wall_rect("x", 4.0, o0, o1, 0, 2.6, -0.02), C["glass"], ink=False, alpha=0.3)
    glass_streak(c, cam, wall_rect("x", 4.0, o0, o1, 0, 2.6, -0.02))
    for a0, a1, z0, z1 in [(o0, o0 + 0.08, 0, 2.6), (o1 - 0.08, o1, 0, 2.6), ((o0 + o1) / 2 - 0.04, (o0 + o1) / 2 + 0.04, 0, 2.6),
                           (o0, o1, 2.52, 2.6), (o0, o1, 2.1, 2.16)]:
        quad(c, cam, wall_rect("x", 4.0, a0, a1, z0, z1, -0.03), C["metal"], lw=1.0)
    m = (o0 + o1) / 2
    for hy in (m - 0.15, m + 0.15):
        rod(c, cam, (3.93, hy, 0.85), (3.93, hy, 1.45), 0.02, C["frame"])
    # the lift (west wall)
    lift_doors(c, cam, "x", 0.0, L["lift"], +1, open_frac,
               car=car_inside(axis="x", const=0.0, mid=L["lift"], inward=+1))
    floor_display(c, cam, "x", 0.0, L["lift"], 2.45, +1, lit=6)
    call_button(c, cam, "x", 0.0, L["lift"] + 0.95, 1.15, +1)
    if LAND6[0]:
        pass                                          # the west wall: the FLOOR 6 plate only (the lockup was cut by 1.6's frame)
    if FLOORSIGN[0]:
        floor_sign(c, cam, "x", 0.0, 1.72, 2.23, 1.26, 1.72, +1, "6")
        logo_panel(c, cam, "x", 4.0, 5.85, 6.9, 1.45, 1.78, -1)
    else:
        picture(c, cam, "x", 0.0, 4.6, 5.6, 1.3, 2.2, +1)
        picture(c, cam, "x", 4.0, 1.0, 1.9, 1.3, 2.2, -1)
    if "portrait" in LAYERS:
        portrait(c, cam, ribbon="ribbon" in LAYERS)
    else:
        picture(c, cam, "x", 4.0, 5.0, 5.9, 1.3, 2.2, -1)
    ceiling_lamp(c, cam, 2.0, 1.6, L["h"]); ceiling_lamp(c, cam, 2.0, 4.6, L["h"])
    things = [((0.55, 1.6), lambda: plant(c, cam, 0.55, 1.6)),
              ((3.45, 6.4), lambda: plant(c, cam, 3.45, 6.4)),
              ((3.7, 5.0), lambda: bench(c, cam, 3.4, 3.95, 4.5, 5.9))]
    if LAND6[0]:
        things = things[2:]
    for p, fn in sorted(things, key=lambda t: -cam.depth((t[0][0], t[0][1], 0))):
        if cam.depth((p[0], p[1], 0)) > 1.6:
            fn()


# The entrance from the street (lobby coordinates; the front wall y=0 seen from y<0).
def entrance(c, cam):
    sky(c)
    # the lobby inside first, through the glass
    c.save(); sp = _clip(cam, wall_rect("y", 0, 2.6, 4.4, 0, 2.5))
    if len(sp) >= 3:
        c.new_path(); _path(c, sp); c.clip()
        old = dict(C)
        C["wall"], C["wall_s"], C["ceil"] = (0.62, 0.62, 0.66), (0.56, 0.57, 0.62), (0.70, 0.66, 0.58)
        lobby(c, cam, outside=False)
        C.update(old)
        glow(c, WF / 2, HZ, 200, 200, C["warm"], 0.25)
    c.restore()
    # the facade with the door and ground-floor windows; upper floors' windows dark
    xs0, xs1 = -6.0, 13.0
    holes = [wall_rect("y", 0, 2.6, 4.4, 0, 2.5)]
    holed(c, cam, wall_rect("y", 0, xs0, xs1, 0, 12.0), holes, C["front"])
    for wx0, wx1 in [(-4.6, -1.4), (6.0, 9.4), (10.4, 12.6)]:
        quad(c, cam, wall_rect("y", 0, wx0, wx1, 0.5, 2.9, -0.02), C["dark_win"])
    for fz in (4.4, 8.4):
        line(c, cam, (xs0, -0.02, fz - 0.5), (xs1, -0.02, fz - 0.5), INK, 1.2)
        for wx in (-4.6, -1.8, 1.0, 3.8, 6.6, 9.4):
            quad(c, cam, wall_rect("y", 0, wx, wx + 2.0, fz, fz + 2.2, -0.02), C["dark_win"])
    line(c, cam, (xs0, -0.02, 3.5), (xs1, -0.02, 3.5), INK, 1.4)
    street_doors(c, cam, 0.0, -1)
    # canopy with two downlights, the step
    box(c, cam, 2.2, 4.8, -1.2, 0.0, 2.75, 2.95, C["front"], (0.40, 0.44, 0.52))
    for dx in (2.9, 4.1):
        p = (dx, -0.6, 2.74); X, Y = cam.scr(p); s = cam.f / cam.depth(p)
        c.new_path(); c.save(); c.translate(X, Y); c.scale(1, 0.35); c.arc(0, 0, 0.14 * s, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*C["lamp"]); c.fill()
        glow(c, X, Y + 0.5 * s, 0.4 * s, 0.6 * s, C["warm"], 0.12)
    box(c, cam, 2.4, 4.6, -0.5, 0.0, 0.0, 0.15, (0.62, 0.64, 0.68), (0.50, 0.53, 0.59))
    # the plate (lit by itself), the intercom under it
    quad(c, cam, wall_rect("y", 0, 4.8, 5.85, 1.55, 1.95, -0.03), C["plate"])
    p = (5.325, -0.04, 1.75); X, Y = cam.scr(p); s = cam.f / cam.depth(p)
    glow(c, X, Y, 0.9 * s, 0.6 * s, C["warm"], 0.25)
    text_on(c, cam, p, 0.2, "UPTIMEZ", INK)
    quad(c, cam, wall_rect("y", 0, 5.15, 5.5, 0.95, 1.4, -0.03), C["steel_d"])
    q = (5.325, -0.05, 1.05); X, Y = cam.scr(q); r = 0.04 * cam.f / cam.depth(q)
    c.new_path(); c.arc(X, Y, r, 0, 2 * math.pi); c.set_source_rgb(*C["lamp"]); c.fill()
    # pavement, kerb, road
    quad(c, cam, [(xs0, -3.0, 0), (xs1, -3.0, 0), (xs1, 0, 0), (xs0, 0, 0)], C["walk"], lw=1.2)
    for k in range(-6, 14, 2):
        line(c, cam, (k, -3.0, 0.01), (k, 0, 0.01), C["kerb"], 1.0)
    quad(c, cam, [(xs0, -9.0, 0), (xs1, -9.0, 0), (xs1, -3.0, 0), (xs0, -3.0, 0)], C["road"], lw=1.4)


# ------------------------------------------------------------------------------------------------ shots
WARM_M, COOL_M, BLUE_M = ((1.0, 0.82, 0.50), 0.04), ((0.55, 0.67, 0.73), 0.07), ((0.13, 0.18, 0.31), 0.06)
CAR_M = ((1.0, 0.82, 0.50), 0.08)

SHOTS = [
    ("lobby_lift", "lobby → the lift (wide)", WARM_M, lambda c: lobby(c, Cam(3.5, 0.9, (0, 1)))),
    ("lobby_lift_med", "lobby → the lift (medium)", WARM_M, lambda c: lobby(c, Cam(3.4, 4.8, (0, 1)))),
    ("lift_lobby_open", "the lift open, lobby", WARM_M, lambda c: lobby(c, Cam(3.5, 4.6, (0, 1)), open_frac=1.0)),
    ("lobby_street", "lobby → the street (wide)", WARM_M, lambda c: lobby(c, Cam(3.5, 7.3, (0, -1)))),
    ("lobby_street_med", "lobby → the street (medium)", WARM_M, lambda c: lobby(c, Cam(3.5, 3.6, (0, -1)))),
    ("car_doors", "the car → its doors", CAR_M, lambda c: car(c, Cam(0.9, 2.5, (0, -1)), lit_floor=1)),
    ("car_back", "the car → its back wall (two-shot)", CAR_M, lambda c: car(c, Cam(0.9, -0.9, (0, 1)), back=True)),
    ("landing_along", "landing (6) along", COOL_M, lambda c: landing(c, Cam(2.0, 0.2, (0, 1)))),
    ("landing_lift", "landing: the lift opens on 6", COOL_M,
     lambda c: landing(c, Cam(3.8, 2.9, (-1, 0)), open_frac=0.55)),
    ("landing_office", "landing → the office doors (wide)", COOL_M, lambda c: landing(c, Cam(0.25, 3.4, (1, 0)))),
    ("landing_office_med", "landing → the office doors (medium)", COOL_M,
     lambda c: landing(c, Cam(1.7, 3.4, (1, 0)))),
    ("entrance", "the entrance from the street", BLUE_M, lambda c: entrance(c, Cam(3.5, -4.0, (0, 1)))),
]
DOOR_STATES = (0.0, 0.25, 0.5, 0.75, 1.0)


class _K:
    def __init__(self, c):
        self.c, self.boil = c, 0


def render(fn, m=None):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, WF, HF)
    c = cairo.Context(s)
    c.set_source_rgb(*C["sky"]); c.paint()
    fn(c)
    if STYLE[0]:
        if m:
            mood(c, *m)
        kit.grain(_K(c), 0.06)
    return s


def _sheet(tiles, title, path, cols=3):
    tw, th, pad, lab = 270, 480, 10, 22
    rows = (len(tiles) + cols - 1) // cols
    sh = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + pad) + pad, rows * (th + lab + pad) + pad + 30)
    c = cairo.Context(sh)
    c.set_source_rgb(0.95, 0.94, 0.91); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(15); c.set_source_rgb(*INK)
    c.move_to(pad, 22); c.show_text(title)
    for i, (label, s) in enumerate(tiles):
        x = pad + (i % cols) * (tw + pad); y = 30 + pad + (i // cols) * (th + lab + pad)
        c.save(); c.translate(x, y + lab); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*INK); c.set_font_size(13); c.move_to(x, y + 15); c.show_text(label)
    sh.write_to_png(path)


def main(out=None):
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series")
    tiles = []
    for name, label, m, fn in SHOTS:
        s = render(fn, m)
        s.write_to_png(os.path.join(out, f"bld_rooms_{V}_{name}.png"))
        tiles.append((label, s))
    _sheet(tiles, f"UptimeZ building: inside places {V} (270 px tiles, one camera scale)",
           os.path.join(out, f"bld_rooms_{V}_sheet.png"))
    doors = [(f"lift doors {int(f * 100)}%", render(lambda c, f=f: lobby(c, Cam(3.5, 4.6, (0, 1)), open_frac=f), WARM_M))
             for f in DOOR_STATES]
    lay = []
    for label, layers, fn in [
        ("directory: lobby wide", {"directory"}, lambda c: lobby(c, Cam(3.5, 0.9, (0, 1)))),
        ("directory: lobby medium", {"directory"}, lambda c: lobby(c, Cam(4.6, 4.8, (0, 1)))),
        ("portrait: landing along", {"portrait"}, lambda c: landing(c, Cam(2.0, 0.2, (0, 1)))),
        ("portrait: office doors (wide)", {"portrait"}, lambda c: landing(c, Cam(0.25, 4.1, (1, 0)))),
        ("portrait + ribbon (after E17)", {"portrait", "ribbon"}, lambda c: landing(c, Cam(0.25, 4.1, (1, 0)))),
        ("portrait: office doors (medium)", {"portrait"}, lambda c: landing(c, Cam(1.7, 4.3, (1, 0))))]:
        LAYERS.clear(); LAYERS.update(layers)
        s = render(fn, WARM_M if "lobby" in label else COOL_M)
        s.write_to_png(os.path.join(out, "bld_layers_v1_" + label.split(":")[0].split(" ")[0] + "_" +
                                    str(len(lay)) + ".png"))
        lay.append((label, s))
    LAYERS.clear()
    _sheet(lay, "Set gags as layers v1 (off by default): the directory, Don's portrait",
           os.path.join(out, "bld_layers_v1_sheet.png"))
    _sheet(doors, f"The lift doors, lobby side ({V}): one layer, any opening 0..1", 
           os.path.join(out, f"bld_rooms_{V}_lift_states.png"), cols=5)


if __name__ == "__main__":
    main()
