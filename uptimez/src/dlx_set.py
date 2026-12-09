"""Downloads Expedition loop: the set, above and below (9 Dec 2026; Tomas: "reikia pasidaryti scenas virsuje ir
apacioje, taip pat gylius, apsvietimus").

ABOVE is the canon office (the Blueprint through pt_room, as in the Prompt Telephone loop). Nothing is built: Don's
door is the door into the unknown (grill 9 Dec), its gold plate reads DOWNLOADS, and it can open on the cave.
BELOW is new: a shaft of old paper under that door, in five planes with parallax, lit by two sources only: the
door's shaft from above and RUSH's lamp. office(...) and cave(...) are what the film's bars will call.
Sheet: python3 dlx_set.py OUT.png"""
import math
import random
import sys
import cairo
import kit
from kit import INK, rect, cut, text, file_sheet
import bp_set as bs
import pt_room as R
import canon_hands

DOOR = bs.DOOR                                   # (888, 204, 44, 196), world
RUSH_MARK = (906, 406, 0.52)                     # v2: on the threshold, at the wall plane (0.60 at the front plane was
                                                 # wider than the door he goes through); frame 0, his back to us
RUSH_FRONT = (884, 452, 0.60)                    # bars 5-8: back in the front plane, beside Don
DON_MARK = (776, 452, 0.60)                      # bars 7-8: beside the desk's right end
PAM_MARK = (694, bs.BACK, 0.62)                  # her place behind the desk (pt_loop.PAM_W)
CAM_DOOR = (892, 286, 3.0)                       # frame 0 and the last frame: the door, the plate, the desk leg with the rope, RUSH
CAM_OFFICE = (800, 300, 1.8)                     # bars 5-8: Pam, the desk's end, Don, RUSH, the door
PAPER = (0.95, 0.93, 0.86)
BLACK = (0.07, 0.07, 0.085)
WARM = (1.0, 0.95, 0.62)
CAVE_H = 2400                                    # the shaft's height in frame units; cave(cam_y) looks at a part of it
LEDGE_Y, PILE_Y = 1010, 2150
ANCHOR = (829, 388)                              # the rope is tied round the desk's right leg (world)
SILL = (DOOR[0] + DOOR[2] * 0.5, DOOR[1] + DOOR[3])  # where it goes over the threshold                     # KEVIN's ledge (level -1) and the bottom (level -2)


class downloads_plate:
    """Don's gold plate with one word (grill: A), 15 % smaller (set review: 'oversized'). bp_set._ceo_door draws the
    plate with rect(seed 806) and writes two lines through _fit."""
    def __enter__(self):
        self.keep, self.keep_rect = bs._fit, bs.rect

        def fit(c, s, x, y, w, size, col):
            if s == "DON · CEO":
                return self.keep(c, "DOWNLOADS", x + w * 0.075, y + 7.5, w * 0.85, 7.4, col)
            if s == "VISIONARY":
                return
            return self.keep(c, s, x, y, w, size, col)

        def rect_(k, x, y, w, h, fill, seed=0, **kw):
            if seed == 806:
                x, y, w, h = x + w * 0.075, y + h * 0.22, w * 0.85, h * 0.72
            return self.keep_rect(k, x, y, w, h, fill, seed, **kw)
        bs._fit, bs.rect = fit, rect_

    def __exit__(self, *a):
        bs._fit, bs.rect = self.keep, self.keep_rect


def rope_anchor(to=None, taut=False):
    """World callable: the knot round the desk's right leg, and the rope along the floor to `to` (world), or over the
    sill and down when taut."""
    def d(k):
        c = k.c
        ax, ay = ANCHOR
        end = SILL if taut or to is None else to
        for col, lw in ((INK, 3.6), ((0.60, 0.51, 0.40), 2.0)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
            c.move_to(ax, ay)
            if taut:
                c.line_to(end[0], end[1] - 1)
            else:                                                           # lying on the floor, with a little slack
                c.curve_to(ax + 14, bs.F + 12, end[0] - 30, bs.F + 14, end[0], end[1])
            c.stroke()
            c.arc(ax - 3, ay, 3.4, 0, 2 * math.pi); c.stroke()               # the knot round the leg
    return d


def door_open(amt):
    """World callable: the canon door open (amt > 0.5) on the dark. Its hinge is on the right, as the canon's ajar leaf
    has it, and it swings toward us; beyond the sill there is no floor and no light: flat black."""
    def d(k):
        if amt <= 0.5:
            return
        x, y, w, h = DOOR
        c = k.c
        rect(k, x, y, w, h, BLACK, 4801, shadow=False, lw=1.4)             # the opening: completely black
        lx = x + w - 3
        cut(k, [(lx, y + 3), (lx + 15, y - 5), (lx + 15, y + h + 10), (lx, y + h - 2)], bs.WOOD, shadow=False, lw=2)
        cut(k, [(lx + 3, y + 30), (lx + 12, y + 25), (lx + 12, y + h - 12), (lx + 3, y + h - 20)], bs.WOOD_DARK, shadow=False, lw=1.1)
        kit.ellipse(k, lx + 11, y + h * 0.56, 2.6, 3.2, (0.85, 0.72, 0.38), 4812, shadow=False, lw=1)
    return d


def sill(k):
    """World callable: the threshold, a metal strip where the office floor stops."""
    x, y, w, h = DOOR
    rect(k, x - 3, y + h - 2, w + 6, 4.5, (0.62, 0.62, 0.64), 4802, shadow=False, lw=1.1)


def office(k, cam, behind=(), on_desk=(), front=(), door=0.0, chairs=(True, False)):
    """The canon room under cam (world callables in behind/on_desk/front), the DOWNLOADS plate, the door open by door."""
    c = k.c
    c.save(); R.view(c, *cam)
    with downloads_plate():
        R.room(k, behind=[door_open(door), sill] + list(behind), on_desk=on_desk, front=front, chairs=chairs)
    c.restore()


# ------------------------------------------------------------------------------------------------ below
def _sheet(c, x, y, w, h, rot, tone, line=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgb(PAPER[0] * tone, PAPER[1] * tone, PAPER[2] * tone); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    if line:
        c.set_source_rgb(0.03, 0.03, 0.04); c.set_line_width(line); c.rectangle(-w / 2, -h / 2, w, h); c.stroke()
    c.restore()


PLANES = (("L0", "the dark", 0.30), ("L1", "the far wall: faint strata", 0.50),
          ("L2", "the inner walls, a few loose sheets", 0.75), ("L3", "the walls, the ledge, the pile, the rope, the people", 1.0),
          ("L4", "near sheets: big, dark, at the edges", 1.35))
LOOSE = 7                                        # set review: only a few sheets are loose; the rest is compacted


def _edge(side, wy, ledge=True):
    """The shaft wall's inner edge (frame x) at depth wy in the action plane: ragged, and on the right it steps out
    under KEVIN, so his ledge is the wall itself, not a platform."""
    if side == 0:
        return 118 + 20 * math.sin(wy / 170.0) + 12 * math.sin(wy / 61.0 + 1)
    x = 424 - 18 * math.sin(wy / 150.0 + 2) - 10 * math.sin(wy / 53.0)
    if ledge and wy >= LEDGE_Y:
        d = wy - LEDGE_Y
        step = 132 * (1.0 if d < 300 else max(0.0, 1 - (d - 300) / 260.0))   # 132 out for 300 down, then back into the wall
        x -= step
    return x


def _strata(c, side, cam_y, par, tone, seed, inset=0.0, line=True, ledge=True, lo=-200, hi=CAVE_H + 300, vis=(-30, 990)):
    """One wall as compacted paper: thin sheets lying on each other, edge-on, each a little longer or shorter."""
    r = random.Random(seed)
    wy = lo
    while wy < hi:
        h = r.uniform(4.5, 9.5)
        e = _edge(side, wy, ledge) + (inset if side == 0 else -inset) + r.uniform(-11, 11) * (1 if side == 0 else -1)
        tn = tone * r.uniform(0.91, 1.06)                                   # polish: less line noise in the walls
        y = wy - cam_y * par
        if vis[0] < y < vis[1]:
            c.set_source_rgb(PAPER[0] * tn, PAPER[1] * tn, PAPER[2] * tn)
            if side == 0:
                c.rectangle(-40, y, e + 40, h + 0.6)
            else:
                c.rectangle(e, y, 600 - e, h + 0.6)
            c.fill()
            if line:
                c.set_source_rgba(0.03, 0.03, 0.04, 0.26); c.set_line_width(0.7)
                c.move_to(-40 if side == 0 else e, y + h); c.line_to(e if side == 0 else 600, y + h); c.stroke()
                c.move_to(e, y); c.line_to(e, y + h); c.stroke()
        wy += h


def cave(k, cam_y=0.0, planes=(0, 1, 2, 3, 4), shaft=True, lamp=None, dark=0.72, action_dark=None, flat=False,
         action=None, rope=None, beam=0.20, vis=(-30, 990)):
    """The shaft at depth cam_y (frame units; 0 = just under the sill). v2 (set review, 9 Dec): the walls are compacted
    paper with a clear corridor between them, the ledge and the pile are parts of the walls, little is loose.
    lamp = (source, target): a narrow, soft cone; outside it the far planes go nearly black and the action plane
    darkens by action_dark (default 0.6 x dark; 1.3 x dark hides KEVIN before he is found).
    action(k, y3) draws the people in the action plane; y3(world_y) is a depth's screen y there.
    rope = list of (x, world_y) points: taut between them, slack after the last; None = a straight rope."""
    c = k.c
    W, H = 540, 960
    c.set_source_rgb(*BLACK); c.paint()
    yo = lambda wy, par: wy - cam_y * par
    if 1 in planes:                                                         # L1: the far wall, across the corridor
        r = random.Random(71)
        wy = -200
        while wy < CAVE_H:
            h = r.uniform(10, 22)
            c.set_source_rgba(*PAPER, r.uniform(0.025, 0.055)); c.rectangle(-20, yo(wy, 0.50), W + 40, h * 0.5); c.fill()
            wy += h
    if 2 in planes:                                                         # L2: inner walls, and the few loose sheets
        for side in (0, 1):
            _strata(c, side, cam_y, 0.75, 0.30, 720 + side, inset=46, line=False, ledge=False, vis=vis)
        r = random.Random(72)
        for i in range(LOOSE):
            _sheet(c, r.uniform(170, 370), yo(r.uniform(100, CAVE_H * 0.8), 0.75), 40, 28, r.uniform(-0.8, 0.8), 0.40)
    cone = None
    if lamp and not flat:
        (sx, sy), (tx, ty) = lamp
        ang = math.atan2(ty - sy, tx - sx); L = math.hypot(tx - sx, ty - sy) + 230
        nx, ny = -math.sin(ang), math.cos(ang); ex, ey = sx + math.cos(ang) * L, sy + math.sin(ang) * L
        cone = lambda f: [(sx + nx * 5, sy + ny * 5), (ex + nx * beam * L * f, ey + ny * beam * L * f),
                          (ex - nx * beam * L * f, ey - ny * beam * L * f), (sx - nx * 5, sy - ny * 5)]

    def darken(a):                                                          # outside the cone, in three soft steps
        if flat or a <= 0:
            return
        for f in (1.0, 1.35, 1.8):
            c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-4000, -4000, 9000, 9000)
            if cone:
                kit._poly(c, cone(f))
            c.set_source_rgba(0.02, 0.02, 0.03, 1 - (1 - min(0.97, a)) ** (1 / 3.0)); c.fill(); c.restore()
    darken(dark)
    if 3 in planes:
        y3 = lambda wy: yo(wy, 1.0)
        for side in (0, 1):
            _strata(c, side, cam_y, 1.0, 0.60, 730 + side, vis=vis)
        rf = random.Random(75)                                              # the bottom: the same compacted paper, wall to wall
        wy = PILE_Y - 14
        while wy < CAVE_H + 300:
            h = rf.uniform(5, 10); tn = 0.60 * rf.uniform(0.91, 1.06)
            c.set_source_rgb(PAPER[0] * tn, PAPER[1] * tn, PAPER[2] * tn); c.rectangle(-40, y3(wy), 640, h + 0.6); c.fill()
            c.set_source_rgba(0.03, 0.03, 0.04, 0.26); c.set_line_width(0.7); c.move_to(-40, y3(wy) + h); c.line_to(600, y3(wy) + h); c.stroke()
            wy += h
        r3 = random.Random(73)
        for i in range(5):                                                  # the ledge's top: sheets lying flat on the step
            ex_ = _edge(1, LEDGE_Y + 4)
            file_sheet(k, ex_ + 46 + i * 44 + r3.uniform(-8, 8), y3(LEDGE_Y) + r3.uniform(-3, 3), 96, 15, "", 7300 + i,
                       rot=r3.uniform(-0.05, 0.05))
        for i in range(46):                                                 # the bottom: the walls' own paper, slumped
            px = r3.uniform(60, 480)
            hgt = 210 * math.exp(-((px - 280) / 170.0) ** 2)
            file_sheet(k, px, y3(PILE_Y) - r3.uniform(0, hgt), 96, 64, "", 7400 + i, rot=r3.uniform(-0.45, 0.45))
        pts = rope if rope is not None else [(270, -80), (270, PILE_Y - 300)]
        for col, lw in (() if rope == [] else ROPE_PASSES):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1)
            c.move_to(pts[0][0], y3(pts[0][1]))
            for px, py in pts[1:]:
                c.line_to(px, y3(py))
            if rope is not None:                                            # below his lower hand it hangs slack
                lx_, ly_ = pts[-1][0], y3(pts[-1][1])
                c.curve_to(lx_ - 10, ly_ + 70, lx_ + 16, ly_ + 150, lx_ + 4, ly_ + 250)
            c.stroke()
        if action:
            action(k, y3)
        darken(dark * 0.6 if action_dark is None else action_dark)
    if shaft and not flat:                                                  # light 1: the door, strong at the sill, soon gone
        top = yo(-80, 1.0)
        g = cairo.LinearGradient(0, top, 0, top + 950)
        g.add_color_stop_rgba(0, *WARM, 0.26); g.add_color_stop_rgba(0.45, *WARM, 0.07); g.add_color_stop_rgba(1, *WARM, 0.0)
        c.set_source(g)
        c.move_to(236, top); c.line_to(304, top); c.line_to(372, top + 950); c.line_to(168, top + 950); c.close_path(); c.fill()
    if cone:                                                                # light 2: his lamp, warm on what it touches
        kit._poly(c, cone(1.0)); c.set_source_rgba(*WARM, 0.07); c.fill()
    if 4 in planes:
        r = random.Random(74)
        for i in range(8):
            side = i % 2
            x = r.uniform(-70, 20) if side == 0 else r.uniform(520, 610)
            wy = r.uniform(0, CAVE_H * 1.3)
            _sheet(c, x, yo(wy, 1.35), 210, 150, r.uniform(-0.5, 0.5), 0.09 if not flat else 0.20, line=2.0)


ROPE_PASSES = ((INK, 6.5), ((0.60, 0.51, 0.40), 4.0))


def rope_through(c, top_x, hands, s=1.0):
    """The rope in screen units: taut from above the frame to his upper hand, across to his lower hand, slack below
    (his weight is on it: he does not float beside it)."""
    hi, lo = sorted(hands, key=lambda p: p[1])
    for col, lw in ROPE_PASSES:
        c.set_source_rgb(*col); c.set_line_width(lw * s); c.set_line_cap(1); c.set_line_join(1)
        c.move_to(top_x, -40); c.line_to(hi[0], hi[1]); c.line_to(lo[0], lo[1])
        c.curve_to(lo[0] - 12 * s, lo[1] + 80 * s, lo[0] + 18 * s, lo[1] + 170 * s, lo[0] + 2 * s, lo[1] + 280 * s)
        c.stroke()


def lamp_of(x, feet, s):
    """Where RUSH's lamp is, for cave(lamp=(lamp_of(...), target))."""
    hy = -300 * kit.PEOPLE["RUSH"]["h"] + 78 - 44
    return (x, feet + (hy - 60) * s)


kit.ARM_POSES["abseil"] = (165, -50, -30, -100)               # one fist above his head, one at his chest, both on the rope;
                                                              # elbows inside the canon range (a straight arm is a pole)
kit.ARM_POSES["dig"] = (-12, 40, 62, 48)                      # at the bottom: one arm down, one reaching into the paper


# ------------------------------------------------------------------------------------------------ the sheet
def sheet(out):
    import pt_canon_sheets as ls
    import rush_dlx as RX
    import kevin_v3 as KV
    import pam_mf as pm
    import don_v4 as dv
    t, wrap, box, GREY = ls.t, ls.wrap, ls.box, ls.GREY
    RED = (0.75, 0.15, 0.15)
    surf, c, k = ls.base("THE SET", "Downloads Expedition loop · corporate archaeology, not an adventure · v2")
    c.set_source_rgb(*ls.PAPER); c.rectangle(ls.W - 320, 20, 320, 24); c.fill()
    t(c, "UPTIMEZ INC. · SET SHEET", ls.W - 300, 34, 9, bold=True, col=GREY)

    def frame(x, y, w, fn, label=None):
        h = w * 16 / 9.0
        c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); c.scale(w / 540.0, w / 540.0); fn(k); c.restore()
        c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()
        if label:
            t(c, label, x, y + h + 12, 8.2, col=GREY)

    def kevin_on_ledge(k_, y3, s=0.8, x=404):
        k_.c.save(); k_.c.translate(x, y3(LEDGE_Y) - 5); k_.c.rotate(math.radians(4)); k_.c.translate(-x, -(y3(LEDGE_Y) - 5))
        KV.kevin(k_, x, y3(LEDGE_Y) - 5, s, "sit")                         # leaning back into the wall, 4 degrees
        k_.c.restore()

    def rush_on_rope(k_, x, feet, s, face, look):
        with canon_hands.people(left="fist", right="fist"):
            o = RX.rush_x(k_, x, feet, s, "abseil", face, look=look, rope=False)
        rope_through(k_.c, o["hands"][0][0] if o["hands"][0][1] < o["hands"][1][1] else o["hands"][1][0], o["hands"], s)
        return o

    # ---- above
    def f_door0(k_):
        def rush(k__):
            with canon_hands.people():
                RX.rush_x_back(k__, *RUSH_MARK)
        office(k_, CAM_DOOR, behind=[rope_anchor(to=(RUSH_MARK[0] + 16, RUSH_MARK[1] - 2)), rush], door=0.0)

    def f_door1(k_):
        office(k_, CAM_DOOR, behind=[rope_anchor(taut=True)], door=1.0)

    def f_office(k_):
        def pam(k__):
            with canon_hands.people():
                pm.pam(k__, *PAM_MARK, "stand", "stare", look=(0.9, 0.3))

        def people(k__):
            with canon_hands.people():
                dv.don(k__, *DON_MARK, "stand", "neutral", look=(1, 0))
                RX.rush_x(k__, *RUSH_FRONT, "stand", "dlx_after", look=(-1, 0), beard=1, lamp=0.0)
        office(k_, CAM_OFFICE, behind=[pam], front=[people], door=0.0)

    # ---- the section
    t(c, "SECTION", 20, 92, 10, bold=True)
    sc = 0.19
    frame(20, 100, 108, f_door1)
    c.save(); c.rectangle(20, 292, 108, CAVE_H * sc); c.clip(); c.translate(20, 292); c.scale(sc, sc)
    cave(k, cam_y=0, action=lambda k_, y3: kevin_on_ledge(k_, y3), planes=(0, 1, 2, 3), dark=0.35, vis=(-100, 2700))
    c.restore()
    c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(1); c.rectangle(20, 292, 108, CAVE_H * sc); c.stroke()
    for lbl, wy in (("0 · the sill", 0), ("-1 · KEVIN's ledge", LEDGE_Y), ("-2 · the bottom", PILE_Y - 120)):
        yy = 292 + wy * sc
        c.set_source_rgb(*INK); c.set_line_width(1); c.move_to(128, yy + 6); c.line_to(138, yy + 6); c.stroke()
        t(c, lbl, 140, yy + 9, 8.5, bold=True)
    for lbl, cy in (("bar 2", 600), ("bars 3-4", 1440)):
        c.set_source_rgb(0.85, 0.2, 0.2); c.set_line_width(1.2); c.set_dash([4, 3])
        c.rectangle(20, 292 + cy * sc, 108, 960 * sc); c.stroke(); c.set_dash([])
        t(c, lbl, 140, 292 + cy * sc + 12, 8, col=RED)
    t(c, "bars 1, 5-8", 140, 200, 8, col=RED)
    t(c, "the rope: tied to the", 140, 240, 8, col=RED); t(c, "desk leg, over the sill", 140, 251, 8, col=RED)

    t(c, "ABOVE · the canon office, untouched: the plate's word, a sill, a knot", 260, 92, 10, bold=True)
    frame(260, 100, 150, f_door0, "frame 0 = the last frame · CAM_DOOR")
    frame(424, 100, 150, f_door1, "he is in: black, the rope taut")
    frame(588, 100, 150, f_office, "bars 5-8 · CAM_OFFICE: nobody notices")
    wrap(c, "ABOVE — The office is the canon's and stays as it is. Changed from v1: the plate is 15 % smaller; the door "
            "has a metal sill where the floor stops, and beyond it the opening is flat black (no paper, no glow); the "
            "leaf swings toward us on its right hinge, as the canon hangs it; RUSH stands ON the sill at the wall's "
            "plane (scale 0.52), so he fits the door he goes through; CAM_DOOR is closer (z 3.0), less empty wall.",
         760, 104, 9.5, 420)
    wrap(c, "PHYSICS — One rope, one story. It is tied round the desk's right leg, lies slack on the floor to him in "
            "frame 0, runs taut over the sill once he is in, comes down the shaft's middle to his upper fist, crosses "
            "to his lower fist, and hangs slack below him: his weight is on it. KEVIN's ledge is a step of the wall. "
            "At the bottom he stands shin-deep, sheets in front of his legs. He comes back up the same rope.",
         760, 218, 9.5, 420)
    wrap(c, "LIGHT, ABOVE — the canon's day office, the same in the first frame and the last. Don and Pam never look at "
            "the door.", 760, 332, 9.5, 420)

    # ---- below
    t(c, "BELOW · an archive, not a cave: compacted paper walls, a clear corridor, two lights", 260, 400, 10, bold=True)

    def f_planes(k_):
        cave(k_, cam_y=600, flat=True, action=lambda k__, y3: kevin_on_ledge(k__, y3))

    def f_down(k_):
        def act(k__, y3):
            rush_on_rope(k__, 262, y3(760), 1.2, "dlx_flat", (0, 1))
        cave(k_, cam_y=80, action=act, rope=[], dark=0.55, lamp=(lamp_of(262, 760 - 80, 1.2), (290, 1050)))

    def f_before(k_):
        def act(k__, y3):
            kevin_on_ledge(k__, y3)
            rush_on_rope(k__, 210, y3(LEDGE_Y) + 130, 0.95, "dlx_flat", (0, 1))
        cave(k_, cam_y=600, action=act, rope=[], action_dark=0.90,
             lamp=(lamp_of(210, LEDGE_Y + 130 - 600, 0.95), (200, LEDGE_Y - 600 + 420)))

    def f_reveal(k_):
        k_.c.save(); k_.c.translate(270, 480); k_.c.scale(1.32, 1.32); k_.c.translate(-306, -350)

        def act(k__, y3):
            kevin_on_ledge(k__, y3)
            rush_on_rope(k__, 210, y3(LEDGE_Y) + 130, 0.95, "dlx_stare", (1, -0.2))
        cave(k_, cam_y=600, action=act, rope=[], planes=(0, 1, 2, 3), action_dark=0.62,
             lamp=(lamp_of(210, LEDGE_Y + 130 - 600, 0.95), (404, LEDGE_Y - 600 - 110)), beam=0.36)
        k_.c.restore()

    def f_pile(k_):
        def act(k__, y3):
            with canon_hands.people(right="fist"):
                RX.rush_x(k__, 200, y3(PILE_Y) - 70, 0.95, "reach_r", "dlx_flat", look=(1, 0.6))
            r = random.Random(5)
            for i in range(6):                                              # sheets in front of his shins: he is in it
                file_sheet(k__, 150 + i * 22 + r.uniform(-6, 6), y3(PILE_Y) - 84 + r.uniform(-10, 14), 92, 60, "", 7600 + i,
                           rot=r.uniform(-0.4, 0.4))
        cave(k_, cam_y=1500, action=act, rope=[(270, -80), (262, PILE_Y - 330)],
             lamp=(lamp_of(200, PILE_Y - 70 - 1500, 0.95), (360, PILE_Y - 1500 - 110)))
    for i, (fn, lbl) in enumerate(((f_planes, "the planes, evenly lit"), (f_down, "bar 1 · down the rope"),
                                   (f_before, "bar 2 · before: he is there, unseen"), (f_reveal, "bar 2 · found; hold"),
                                   (f_pile, "bars 3-4 · the bottom"))):
        frame(260 + i * 142, 408, 132, fn, lbl)
    for lbl, yy in (("L1", 428), ("L2", 470), ("L3", 540), ("L4", 620)):
        c.set_source_rgba(1, 1, 1, 0.9); c.rectangle(262, yy - 8, 16, 11); c.fill()
        t(c, lbl, 264, yy, 7.5, bold=True, col=RED)
    X0 = 978
    yy = 412
    t(c, "DEPTH, BELOW", X0, yy, 9.5, bold=True)
    for code, what, par in PLANES:
        yy += 13
        t(c, code, X0, yy, 8.5, bold=True, col=RED)
        wrap(c, what + " · x%.2f" % par, X0 + 20, yy, 8.5, 190)
        yy += 11 if len(what) > 34 else 0
    wrap(c, "Three kinds of paper: compacted (the walls, still), loose (%d sheets in the whole shaft), near (dark, "
            "cropped). The walls stay on their planes; at the reveal the camera stops and so does everything." % LOOSE,
         X0, yy + 16, 8.8, 205)
    wrap(c, "LIGHT, BELOW — two warm sources. The door's light is gone a little way down. His lamp is a narrow soft "
            "cone that turns with his head; it lights what it touches and nothing else. Before it finds him KEVIN is "
            "a shape in the dark; after, his face and FINAL (3) read. The room never brightens.", X0, yy + 92, 8.8, 205)
    t(c, "COLOURS", 260, 712, 10, bold=True)
    sw = (("the dark", BLACK), ("inner wall", tuple(v * 0.30 for v in PAPER)), ("wall", tuple(v * 0.60 for v in PAPER)),
          ("paper", PAPER), ("light", WARM), ("plate", (0.85, 0.70, 0.30)), ("door", bs.WOOD), ("sill", (0.62, 0.62, 0.64)))
    for i, (nm, col) in enumerate(sw):
        x = 260 + i * 60
        c.set_source_rgb(*col); c.rectangle(x, 720, 52, 24); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 720, 52, 24); c.stroke()
        t(c, nm, x, 756, 8.2, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 767, 7.2, col=GREY)
    wrap(c, "RULES — Above nothing is invented. Below: paper, the rope, KEVIN, the dark. No rock, no machines, no signs, "
            "no warning stripes, no floating platforms, no flying paper, no third light, no colour but the office's own "
            "warmth. An ordinary office whose Downloads folder got deep.", 760, 722, 9.3, 420)
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "dlx_set_v2.png")
