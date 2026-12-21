"""One Star v32, stage 2b v2: one look for the paper props (Tomas 21 Dec 15:31: "B+, kalendorių taisom ir kitame filme,
A6"; the outside prop audit: "visuose DI brėžinio rekvizituose ta pati mėlyna, balta nugarėlė, identiški fragmentai").

THE AI'S PRINTOUT is cs_props.ai_site, as drawn (D0): blue (0.20, 0.45, 0.85), a white grid at 10 %, the pale
driveway, small garages as white-outlined numbered squares. Printed on one side: its back is white paper. Every prop
made of it (the roll on the floor, the sheet in his hands, the crumpled ball) shows those same three things, and
nothing else: the blue, the white back, a numbered square.

PAM'S TAPED PLAN is acts_ob.plan_open (episode 10), its own blue and its garage houses; bay 7's torn-out piece is
cut by ONE outline (TEAR7) out of the whole plan, so the hole and the piece in his pocket are the same shape.

Nothing in cs_*, acts_ob, fs_* is changed: their drawings are called, and their flags restored.
"""
import math
import random
import cairo
import kit
from kit import INK, ellipse

PRINT_BLUE = (0.20, 0.45, 0.85)          # cs_props.ai_site's blue
PRINT_DARK = (0.13, 0.31, 0.66)
PRINT_DRIVE = (0.55, 0.72, 0.96)         # its pale driveway
BACK = (0.97, 0.97, 0.95)                # the paper's white back
BACK_SHADE = (0.84, 0.85, 0.86)


def square(c, x, y, w, n=None, lw=1.0, a=0.0):
    """one of the AI plan's garages: a white-outlined square and its number (ai_site's mark)"""
    c.save(); c.translate(x, y); c.rotate(a)
    c.set_source_rgb(1, 1, 1); c.set_line_width(lw); c.rectangle(-w / 2, -w / 2, w, w); c.stroke()
    if n is not None:
        c.select_font_face("Inter", 0, 1); c.set_font_size(w * 0.62); e = c.text_extents(str(n))
        c.move_to(-e.x_bearing - e.width / 2, -e.y_bearing - e.height / 2); c.show_text(str(n))
    c.restore()


# ------------------------------------------------------------------------------------------------ the roll
def band(c, pts, w, shadow=True):
    """the sheet run out along the floor: a wide blue band printed with the AI plan (grid, numbered squares, a bit
    of the pale drive), its white back showing as a thin curled edge along the far side; a contact shadow under it."""
    def path():
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
    c.set_line_join(1); c.set_line_cap(0)
    if shadow:
        c.save(); c.translate(0.8, 1.6); path(); c.set_source_rgba(0.20, 0.14, 0.08, 0.30); c.set_line_width(w + 1.5); c.stroke(); c.restore()
    path(); c.set_source_rgb(*INK); c.set_line_width(w + 2.0); c.stroke()
    path(); c.set_source_rgb(*BACK); c.set_line_width(w + 0.2); c.stroke()             # the white back: the far edge
    c.save(); c.translate(0, 0.9); path(); c.set_source_rgb(*PRINT_BLUE); c.set_line_width(w - 1.2); c.stroke(); c.restore()
    acc, k = 0.0, 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):                                       # the print along it
        l = math.hypot(x1 - x0, y1 - y0)
        if l == 0:
            continue
        acc += l
        if acc >= w * 1.35:
            acc = 0.0; k += 1
            a = math.atan2(y1 - y0, x1 - x0)
            if k % 3 == 1:                                                               # a numbered garage
                square(c, x0, y0 + 0.9, w * 0.48, n=(k // 3) % 12 + 1, lw=max(0.5, w * 0.07), a=a)
            elif k % 3 == 2:                                                             # the pale drive's edge
                c.save(); c.translate(x0, y0 + 0.9); c.rotate(a)
                c.set_source_rgb(*PRINT_DRIVE); c.rectangle(-w * 0.45, -w * 0.18, w * 0.9, w * 0.36); c.fill(); c.restore()


def roll_end(c, x, y, r, turn=0.0, squash=0.0):
    """the roll seen end-on: an open spiral of blue paper with its white back between the turns (a roll of printed
    paper, not a target). turn: radians it has rolled; squash 0-1: flattened against something on its left."""
    c.save(); c.translate(x, y); c.scale(1 - 0.28 * squash, 1 + 0.12 * squash)
    c.set_source_rgba(0.20, 0.14, 0.08, 0.30)
    c.save(); c.translate(0, r * 0.98); c.scale(1, 0.22); c.arc(0, 0, r * 1.15, 0, 2 * math.pi); c.fill(); c.restore()
    c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*BACK); c.fill()
    c.rotate(turn)
    c.set_source_rgb(*PRINT_BLUE); c.set_line_width(r * 0.20); c.set_line_cap(1)          # the spiral: paper turns
    c.new_path()
    for i in range(0, 181):
        t = i / 180.0
        a = t * 2.6 * 2 * math.pi
        rr = r * (0.18 + 0.74 * t)
        (c.move_to if i == 0 else c.line_to)(math.cos(a) * rr, math.sin(a) * rr)
    c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(max(0.5, r * 0.06))
    c.new_path()
    for i in range(0, 181):
        t = i / 180.0
        a = t * 2.6 * 2 * math.pi
        rr = r * (0.18 + 0.74 * t) + r * 0.10
        (c.move_to if i == 0 else c.line_to)(math.cos(a) * rr, math.sin(a) * rr)
    c.stroke()
    c.new_path(); c.arc(0, 0, r * 0.12, 0, 2 * math.pi); c.set_source_rgb(0.30, 0.24, 0.18); c.fill()   # the hollow core
    c.restore()
    c.save(); c.translate(x, y); c.scale(1 - 0.28 * squash, 1 + 0.12 * squash)
    c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(max(0.8, r * 0.12)); c.stroke()
    c.restore()


# ------------------------------------------------------------------------------------------------ the ball (B+)
def ball(k, x, y, rad, seed=4):
    """B+ (the audit): the sheet crumpled print side in. About 65 % white back, 35 % blue print showing in two open
    folds at the edge; one white numbered square readable on the blue; four strong folds that run IN from the edge
    and break (none meets a centre: rays read as a gem or a beach ball); one short paper corner poking up and out
    (a long low one read as a speech-bubble tail); the outline mixes short straight runs and small bumps."""
    c = k.c
    rnd = random.Random(seed)
    n = 14
    pts = []
    for i in range(n):
        a = i * 2 * math.pi / n - 0.2
        q = 1.0 + rnd.uniform(-0.09, 0.09)
        pts.append((x + math.cos(a) * rad * q, y + math.sin(a) * rad * q * 0.92))
    ci = 11                                                                              # the corner: up and right
    ca = ci * 2 * math.pi / n - 0.2 + math.pi / n
    corner = (x + math.cos(ca) * rad * 1.30, y + math.sin(ca) * rad * 1.26)

    def outline():
        c.new_path(); c.move_to(*pts[0])
        for i in range(1, n + 1):
            p0, p1 = pts[i - 1], pts[i % n]
            if i == ci + 1:
                c.line_to(*corner); c.line_to(*p1); continue
            if i % 2 == 0:                                                               # a small bump
                mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
                ox, oy = mx - x, my - y; d = math.hypot(ox, oy) or 1
                b_ = rad * 0.09
                c.curve_to(mx + ox / d * b_, my + oy / d * b_, mx + ox / d * b_, my + oy / d * b_, *p1)
            else:
                c.line_to(*p1)                                                           # a short straight run
        c.close_path()

    def wedge(i0, i1, depth_, col):                                                     # an open fold at the edge
        c.new_path(); c.move_to(*pts[i0])
        for i in range(i0 + 1, i1 + 1):
            c.line_to(*pts[i % n])
        mi = (i0 + i1) / 2.0
        ma = mi * 2 * math.pi / n - 0.2
        c.line_to(x + math.cos(ma) * rad * depth_, y + math.sin(ma) * rad * depth_ * 0.92)
        c.close_path(); c.set_source_rgb(*col); c.fill()

    outline(); c.set_source_rgb(*BACK); c.fill()
    c.save(); outline(); c.clip()
    wedge(4, 8, 0.05, PRINT_BLUE)                                                       # ~35 % blue, low left
    wedge(12, 14, 0.45, PRINT_DARK)
    wedge(0, 2, 0.55, BACK_SHADE)                                                       # the white in shade
    a7 = 6 * 2 * math.pi / n - 0.2                                                       # the readable garage
    square(c, x + math.cos(a7) * rad * 0.52, y + math.sin(a7) * rad * 0.48, rad * 0.46, n=3, lw=max(0.7, rad * 0.075), a=0.3)
    c.restore()
    c.new_path(); c.move_to(*corner); c.line_to(*pts[(ci + 1) % n])
    c.line_to(x + (corner[0] - x) * 0.55, y + (corner[1] - y) * 0.55); c.close_path()   # the corner's shaded side
    c.set_source_rgb(*BACK_SHADE); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(max(0.7, rad * 0.08)); c.set_line_cap(1); c.set_line_join(1)
    for i, l1, l2, bend in ((1, 0.55, 0.30, 0.5), (3, 0.62, 0.35, -0.6), (9, 0.60, 0.28, 0.6), (12, 0.50, 0.30, -0.4)):
        p = pts[i]                                                                       # in from the edge, then a kink
        ux, uy = (x - p[0]) / rad, (y - p[1]) / rad
        q1 = (p[0] + ux * rad * l1 * 0.6, p[1] + uy * rad * l1 * 0.6)
        q2 = (q1[0] + (ux * math.cos(bend) - uy * math.sin(bend)) * rad * l2,
              q1[1] + (ux * math.sin(bend) + uy * math.cos(bend)) * rad * l2)
        c.move_to(p[0] + ux * rad * 0.05, p[1] + uy * rad * 0.05); c.line_to(*q1); c.line_to(*q2)
    c.stroke()
    outline(); c.set_source_rgb(*INK); c.set_line_width(max(1.0, rad * 0.11)); c.stroke()


# ------------------------------------------------------------------------------------------------ bay 7 (A6)
def tear7():
    """The ONE outline of the piece torn out round bay 7, in the plan sheet's own units (acts_ob._bays: bay 7 at
    (-30.75, 8), 19 x 26; its number under it at y 43; the red marker ring r 14 x 17.5 round its centre): every
    edge ragged, so the hole and the piece in his hand are the same jigsaw shape."""
    rnd = random.Random(77)
    x0, x1, y0, y1 = -37.5, -4.5, 1.0, 47.5
    pts = []
    def edge(a, b, n, amp):
        for i in range(n):
            t = i / float(n)
            px, py = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            nx, ny = -(b[1] - a[1]), (b[0] - a[0]); l = math.hypot(nx, ny); nx, ny = nx / l, ny / l
            o = rnd.uniform(-amp, amp) if 0 < i else 0.0
            pts.append((px + nx * o, py + ny * o))
    edge((x0, y0), (x1, y0 - 1.5), 11, 1.6)
    edge((x1, y0 - 1.5), (x1 + 1.0, y1), 13, 1.4)
    edge((x1 + 1.0, y1), (x0 - 0.5, y1 + 1.0), 11, 1.6)
    edge((x0 - 0.5, y1 + 1.0), (x0, y0), 13, 1.4)
    return pts


PLAN_S, PLAN_X, PLAN_Y = 3.9, 270, 470     # cs_props.plan's place of the sheet in the 4.2 frame


def tear7_frame():
    return [(PLAN_X + px * PLAN_S, PLAN_Y + py * PLAN_S) for px, py in tear7()]


def _poly(c, pts):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


def _plan_whole(hi):
    """Pam's taped plan whole (the 6 still upside down), from cs_scene4's own surface, at its 4.2 place."""
    import cs_scene4 as s4
    keep = s4.HI[0]; s4.HI[0] = hi
    try:
        return s4._plan_surface("whole_notape", flip=math.pi)
    finally:
        s4.HI[0] = keep


def fibres(c, pts, inside=True):
    """white paper fibres along a torn edge: short white whiskers, the paper's core showing where it tore"""
    rnd = random.Random(5)
    c.set_source_rgb(*BACK); c.set_line_cap(1)
    n = len(pts)
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[(i + 1) % n]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        nx, ny = -(by - ay), (bx - ax); l = math.hypot(nx, ny) or 1; nx, ny = nx / l, ny / l
        s = 1 if inside else -1
        c.set_line_width(rnd.uniform(1.2, 2.4))
        c.move_to(ax, ay); c.line_to(bx, by); c.stroke()                                  # a white rim on the tear
        L = rnd.uniform(1.5, 4.0)
        c.set_line_width(0.9); c.move_to(mx, my); c.line_to(mx + nx * L * s, my + ny * L * s); c.stroke()


def plan_a6(k, hi, show_title=True):
    """4.2 as A6 (the audit): the desk and the AI's sheet slid down under Pam's plan (its 99 % CONFIDENT hidden by
    hers), her plan with the hole torn out by TEAR7 (desk shadow in it, no number through it, white fibres on the
    edge), the other garages muted ~25 %, MY GARAGES left bright, no red ring."""
    import cs_scene4 as s4
    c = k.c
    c.set_source_rgb(0.62, 0.54, 0.44); c.paint()                                       # the desk (cs_props' wood)
    x0, y0, w0, h0 = s4.PLAN_BOX                                                         # the AI's sheet under hers:
    c.save(); c.rotate(-0.012)                                                            # only its blank blue edge
    c.rectangle(x0 - 16, y0 - 18, w0 + 34, h0 + 34); c.set_source_rgb(*PRINT_BLUE); c.fill_preserve()   # shows (its
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()                             # title, squares and its
    c.set_source_rgba(1, 1, 1, 0.10); c.set_line_width(1)                                 # own 7 stay under hers)
    for i in range(0, int(w0 + 34), 24):
        c.move_to(x0 - 16 + i, y0 - 18); c.line_to(x0 - 16 + i, y0 + h0 + 16); c.stroke()
    c.restore()
    c.set_source_rgba(0.10, 0.08, 0.06, 0.38); c.paint()                                  # stepped back, as v31's 4.2
    whole = _plan_whole(hi)
    hole = tear7_frame()
    c.push_group()
    c.set_source_surface(whole, 0, 0); c.paint()
    c.set_operator(cairo.OPERATOR_CLEAR); _poly(c, hole); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    plan = c.pop_group()
    c.set_source(plan); c.paint()
    c.save(); _poly(c, hole); c.clip()                                                   # in the hole: the desk, in the
    c.set_source_rgb(0.34, 0.28, 0.22); c.paint()                                         # plan's shadow, nothing printed
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(10); _poly(c, hole); c.stroke()
    c.restore()
    c.save(); c.set_source_rgba(0.08, 0.06, 0.04, 0.25); c.mask(plan); c.restore()         # the rest muted 25 %
    if show_title:                                                                          # MY GARAGES back bright
        c.save(); c.rectangle(PLAN_X + (8 - 60) * PLAN_S, PLAN_Y + (-54 - 8) * PLAN_S, 120 * PLAN_S, 18 * PLAN_S); c.clip()
        c.set_source(plan); c.paint(); c.restore()
    fibres(c, hole)
    c.set_source_rgb(*INK); c.set_line_width(1.6); _poly(c, hole); c.stroke()
    return whole


def _seven_box(hole):
    xs = [p[0] for p in hole]; ys = [p[1] for p in hole]
    return min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)


def _seven_face(c, hole):
    """face="seven": print blue, one big white 7 a little left of centre (Gemini's OS-C5)"""
    x0, y0, w, h = _seven_box(hole)
    c.set_source_rgb(*PRINT_BLUE); c.paint()
    c.select_font_face("Inter", 0, 1); c.set_font_size(h * 0.78)
    e = c.text_extents("7")
    c.move_to(x0 + w * 0.47 - e.width / 2 - e.x_bearing, y0 + h * 0.50 - e.height / 2 - e.y_bearing)
    c.set_source_rgb(*BACK); c.show_text("7")


def _seven_tape(c, hole):
    """two grey tape strips over the left and right torn edges (it was taped into Pam's plan), a lighter fold end"""
    x0, y0, w, h = _seven_box(hole)
    for cx, cy, ang in ((x0 + w * 0.10, y0 + h * 0.46, -0.10), (x0 + w * 0.88, y0 + h * 0.56, 0.06)):
        c.save(); c.translate(cx, cy); c.rotate(ang)
        tw, th = w * 0.38, h * 0.15
        c.rectangle(-tw / 2, -th / 2, tw, th)
        c.set_source_rgba(0.74, 0.75, 0.77, 0.92); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(max(0.6, h * 0.014)); c.stroke()
        c.move_to(tw * 0.22, -th / 2); c.line_to(tw / 2, -th / 2); c.line_to(tw / 2, th * 0.2); c.close_path()
        c.set_source_rgba(0.93, 0.92, 0.88, 0.95); c.fill()
        c.restore()


def piece7(k, whole, x, y, s=1.0, a=0.0, back=False, face=None):
    """the torn-out piece, the same TEAR7 outline, cut from the same whole plan; drawn with its centre at (x, y).
    back=True: its blank side (plain blue paper back of Pam's plan... her plan is printed on blue stock).
    face="seven" (opt-in, 21 Dec, Tomas "1" on OS-C5): Gemini's reading of it, the TEAR7 outline in print blue
    with one big white 7 and two grey tape strips over its left and right edges, so it reads at 270 px (F6)."""
    c = k.c
    hole = tear7_frame()
    cx = sum(p[0] for p in hole) / len(hole); cy = sum(p[1] for p in hole) / len(hole)
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.translate(-cx, -cy)
    c.save(); _poly(c, hole); c.clip()
    if back:
        c.set_source_rgb(0.16, 0.36, 0.76); c.paint()
    elif face == "seven":
        _seven_face(c, hole)
    else:
        c.set_source_surface(whole, 0, 0); c.paint()
    c.restore()
    if face == "seven":
        _seven_tape(c, hole)
    fibres(c, hole, inside=False)
    c.set_source_rgb(*INK); c.set_line_width(1.6 / max(0.3, s)); _poly(c, hole); c.stroke()
    c.restore()
    return cx, cy
