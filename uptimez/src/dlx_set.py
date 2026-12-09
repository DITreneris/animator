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
RUSH_MARK = (884, 452, 0.60)                     # at the door, front plane (his back to us in frame 0)
DON_MARK = (776, 452, 0.60)                      # bars 7-8: beside the desk's right end
PAM_MARK = (694, bs.BACK, 0.62)                  # her place behind the desk (pt_loop.PAM_W)
CAM_DOOR = (900, 292, 2.6)                       # frame 0 and the last frame: the door, the plate, RUSH from behind
CAM_OFFICE = (800, 300, 1.8)                     # bars 5-8: Pam, the desk's end, Don, RUSH, the door
PAPER = (0.95, 0.93, 0.86)
BLACK = (0.07, 0.07, 0.085)
WARM = (1.0, 0.95, 0.62)
CAVE_H = 2400                                    # the shaft's height in frame units; cave(cam_y) looks at a part of it
LEDGE_Y, PILE_Y = 1010, 2150                     # KEVIN's ledge (level -1) and the bottom (level -2)


class downloads_plate:
    """Don's gold plate with one word (grill: A). bp_set._ceo_door writes two lines through _fit."""
    def __enter__(self):
        self.keep = bs._fit

        def fit(c, s, x, y, w, size, col):
            if s == "DON · CEO":
                return self.keep(c, "DOWNLOADS", x, y + 7, w, 8.2, col)
            if s == "VISIONARY":
                return
            return self.keep(c, s, x, y, w, size, col)
        bs._fit = fit

    def __exit__(self, *a):
        bs._fit = self.keep


def door_open(amt):
    """World callable: the canon door open by amt 0..1 on the dark. The leaf swings toward us on its right hinge."""
    def d(k):
        if amt <= 0:
            return
        x, y, w, h = DOOR
        c = k.c
        rect(k, x, y, w, h, BLACK, 4801, shadow=False, lw=1.4)             # the opening: no room behind it
        c.save(); c.rectangle(x + 1, y + 1, w - 2, h - 2); c.clip()
        r = random.Random(48)
        for i in range(9):                                                 # paper, far down, barely there
            px, py = x + r.uniform(2, w - 2), y + r.uniform(h * 0.25, h)
            c.save(); c.translate(px, py); c.rotate(r.uniform(-0.6, 0.6))
            c.set_source_rgba(*PAPER, 0.10 + 0.16 * (py - y) / h); c.rectangle(-6, -4, 12, 8); c.fill(); c.restore()
        g = cairo.LinearGradient(0, y, 0, y + h)                            # the office's light reaches a little way in
        g.add_color_stop_rgba(0, *WARM, 0.16); g.add_color_stop_rgba(0.45, *WARM, 0.0)
        c.set_source(g); c.paint(); c.restore()
        lw_ = (w - 17) * (1 - amt) + 9 * amt                                # the leaf, foreshortened as it opens
        lx = x + w - 3
        cut(k, [(lx, y + 3), (lx + 0.0001 - lw_ * (1 - amt) + 12 * amt, y + 5 - 9 * amt), (lx - lw_ * (1 - amt) + 12 * amt, y + h - 2 + 10 * amt),
                (lx, y + h - 2)], bs.WOOD, shadow=False, lw=2)
        c.set_source_rgba(0.05, 0.05, 0.07, 0.20 * amt)                     # the dark breathes out over the floor
        c.move_to(x, y + h); c.line_to(x + w, y + h); c.line_to(x + w + 30, y + h + 40); c.line_to(x - 60, y + h + 40); c.fill()
    return d


def office(k, cam, behind=(), on_desk=(), front=(), door=0.0, chairs=(True, False)):
    """The canon room under cam (world callables in behind/on_desk/front), the DOWNLOADS plate, the door open by door."""
    c = k.c
    c.save(); R.view(c, *cam)
    with downloads_plate():
        R.room(k, behind=[door_open(door)] + list(behind), on_desk=on_desk, front=front, chairs=chairs)
    c.restore()


# ------------------------------------------------------------------------------------------------ below
def _sheet(c, x, y, w, h, rot, tone, line=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgb(PAPER[0] * tone, PAPER[1] * tone, PAPER[2] * tone); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    if line:
        c.set_source_rgb(0.03, 0.03, 0.04); c.set_line_width(line); c.rectangle(-w / 2, -h / 2, w, h); c.stroke()
    c.restore()


PLANES = (("L0", "the dark, its strata", 0.30), ("L1", "far paper: small, 28 %, no line", 0.50),
          ("L2", "the walls: 55 %, a thin line", 0.75), ("L3", "the action plane", 1.0),
          ("L4", "near paper: big, dark, at the edges", 1.35))


def cave(k, cam_y=0.0, planes=(0, 1, 2, 3, 4), shaft=True, lamp=None, dark=0.62, flat=False, action=None, rope=True):
    """The shaft seen at depth cam_y (frame units; 0 = just under the door). Each plane slides by its own parallax.
    lamp = (source, target): everything outside that cone goes dark by `dark`. action(k, y_of) draws the L3 actors;
    y_of(world_y) gives a world depth's place on screen in the action plane. flat = evenly lit (the planes sheet)."""
    c = k.c
    W, H = 540, 960
    c.set_source_rgb(*BLACK); c.paint()
    yo = lambda wy, par: wy - cam_y * par                                   # world depth -> screen y in a plane
    if 0 in planes:                                                         # L0: strata, older and darker going down
        for i in range(12):
            wy = 150 + i * 210
            a = max(0.02, 0.085 - i * 0.006)
            c.set_source_rgba(*PAPER, a); c.rectangle(-20, yo(wy, 0.30), W + 40, 26); c.fill()
            c.set_source_rgba(*PAPER, a * 0.6); c.rectangle(-20, yo(wy, 0.30) + 40, W + 40, 6); c.fill()
    r = random.Random(71)
    if 1 in planes:
        for i in range(90):
            x, wy = r.uniform(0, W), r.uniform(-100, CAVE_H * 0.62)
            _sheet(c, x, yo(wy, 0.50), 30, 21, r.uniform(-0.7, 0.7), 0.28)
    r = random.Random(72)
    if 2 in planes:
        for i in range(120):
            side = i % 2
            x = r.uniform(-30, 130) if side == 0 else r.uniform(410, 570)
            wy = r.uniform(-60, CAVE_H * 0.86)
            _sheet(c, x, yo(wy, 0.75), 58, 41, r.uniform(-0.5, 0.5), 0.55 - 0.12 * (wy / CAVE_H), line=1.0)
    cone = None
    if lamp and not flat:
        (sx, sy), (tx, ty) = lamp
        ang = math.atan2(ty - sy, tx - sx); L = math.hypot(tx - sx, ty - sy) + 700
        nx, ny = -math.sin(ang), math.cos(ang); ex, ey = sx + math.cos(ang) * L, sy + math.sin(ang) * L
        sp = 0.30 * L
        cone = [(sx + nx * 6, sy + ny * 6), (ex + nx * sp, ey + ny * sp), (ex - nx * sp, ey - ny * sp), (sx - nx * 6, sy - ny * 6)]

    def darken(a):                                                          # everything outside the lamp's cone
        if flat or a <= 0:
            return
        c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-4000, -4000, 9000, 9000)
        if cone:
            kit._poly(c, cone)
        c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill(); c.restore()
    darken(dark * 0.75)                                                     # the far planes take most of the dark
    if 3 in planes:
        y3 = lambda wy: yo(wy, 1.0)
        if rope:
            for col, lw in ((INK, 6.5), ((0.60, 0.51, 0.40), 4.0)):
                c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(270, y3(-60)); c.line_to(270, y3(PILE_Y - 330)); c.stroke()
        r3 = random.Random(73)
        for i in range(26):                                                 # KEVIN's ledge: a shelf of paper off the right wall
            file_sheet(k, 330 + r3.uniform(0, 230), y3(LEDGE_Y) + r3.uniform(0, 70) + (i % 3) * 6, 92, 62, "", 7300 + i,
                       rot=r3.uniform(-0.18, 0.18))
        for i in range(70):                                                 # the pile: the bottom, wall to wall
            px = r3.uniform(-20, 560)
            hgt = 260 * math.exp(-((px - 250) / 210.0) ** 2)
            file_sheet(k, px, y3(PILE_Y) - r3.uniform(0, hgt), 100, 68, "", 7400 + i, rot=r3.uniform(-0.5, 0.5))
        if action:
            action(k, y3)
        darken(dark * 0.55)                                                 # the action plane keeps more of itself
    if shaft and not flat:                                                  # light 1: the door's shaft, from above
        top = yo(-80, 1.0)
        g = cairo.LinearGradient(0, top, 0, top + 1500)
        g.add_color_stop_rgba(0, *WARM, 0.30); g.add_color_stop_rgba(0.5, *WARM, 0.10); g.add_color_stop_rgba(1, *WARM, 0.0)
        c.set_source(g)
        c.move_to(228, top); c.line_to(312, top); c.line_to(470, top + 1500); c.line_to(70, top + 1500); c.close_path(); c.fill()
    if cone:                                                                # light 2: his lamp
        kit._poly(c, cone); c.set_source_rgba(*WARM, 0.14); c.fill()
    if 4 in planes:
        r = random.Random(74)
        for i in range(14):
            side = i % 2
            x = r.uniform(-60, 40) if side == 0 else r.uniform(500, 600)
            wy = r.uniform(0, CAVE_H * 1.3)
            _sheet(c, x, yo(wy, 1.35), 210, 150, r.uniform(-0.5, 0.5), 0.10 if not flat else 0.20, line=2.0)


def lamp_of(x, feet, s):
    """Where RUSH's lamp is, for cave(lamp=(lamp_of(...), target))."""
    hy = -300 * kit.PEOPLE["RUSH"]["h"] + 78 - 44
    return (x, feet + (hy - 60) * s)


# ------------------------------------------------------------------------------------------------ the sheet
def sheet(out):
    import pt_canon_sheets as ls
    import rush_dlx as RX
    import kevin_v3 as KV
    import pam_mf as pm
    import don_v4 as dv
    t, wrap, box, GREY = ls.t, ls.wrap, ls.box, ls.GREY
    W_ = ls.W
    surf, c, k = ls.base("THE SET", "Downloads Expedition loop · above: the canon office · below: the shaft · v1")

    c.set_source_rgb(*ls.PAPER); c.rectangle(W_ - 320, 20, 320, 24); c.fill()
    t(c, "UPTIMEZ INC. · SET SHEET", W_ - 300, 34, 9, bold=True, col=GREY)

    def frame(x, y, w, fn, label=None):
        h = w * 16 / 9.0
        c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); c.scale(w / 540.0, w / 540.0); fn(k); c.restore()
        c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()
        if label:
            t(c, label, x, y + h + 12, 8.5, col=GREY)

    def rush_back(k_):
        with canon_hands.people():
            RX.rush_x_back(k_, *RUSH_MARK)

    def f_door0(k_):
        office(k_, CAM_DOOR, front=[rush_back], door=0.0)

    def f_door1(k_):
        office(k_, CAM_DOOR, front=[rush_back], door=1.0)

    def f_office(k_):
        def pam(k__):
            with canon_hands.people():
                pm.pam(k__, *PAM_MARK, "stand", "stare", look=(0.9, 0.3))

        def people(k__):
            with canon_hands.people():
                dv.don(k__, *DON_MARK, "stand", "neutral", look=(1, 0))
                RX.rush_x(k__, RUSH_MARK[0] - 6, RUSH_MARK[1], RUSH_MARK[2], "stand", "dlx_after", look=(-1, 0), beard=1, lamp=0.0)
        office(k_, CAM_OFFICE, behind=[pam], front=[people], door=0.0)

    # the section: how above and below join
    t(c, "SECTION", 20, 92, 10, bold=True)
    sc = 0.19
    frame(20, 100, 108, f_door1)
    c.save(); c.rectangle(20, 292, 108, CAVE_H * sc); c.clip(); c.translate(20, 292); c.scale(sc, sc)

    def act_all(k_, y3):
        KV.kevin(k_, 430, y3(LEDGE_Y) + 8, 0.85, "sit")
    cave(k, cam_y=0, action=act_all, planes=(0, 1, 2, 3))
    c.restore()
    c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(1); c.rectangle(20, 292, 108, CAVE_H * sc); c.stroke()
    for lbl, wy in (("0 · the door", 0), ("-1 · KEVIN's ledge", LEDGE_Y), ("-2 · the pile", PILE_Y - 120)):
        yy = 292 + wy * sc
        c.set_source_rgb(*INK); c.set_line_width(1); c.move_to(128, yy + 6); c.line_to(138, yy + 6); c.stroke()
        t(c, lbl, 140, yy + 9, 8.5, bold=True)
    for lbl, cy in (("bar 2", 560), ("bars 3-4", 1440)):
        c.set_source_rgb(0.85, 0.2, 0.2); c.set_line_width(1.2); c.set_dash([4, 3])
        c.rectangle(20, 292 + cy * sc, 108, 960 * sc); c.stroke(); c.set_dash([])
        t(c, lbl, 140, 292 + cy * sc + 12, 8, col=(0.75, 0.15, 0.15))
    t(c, "bars 1, 5-8", 140, 200, 8, col=(0.75, 0.15, 0.15))

    # above
    t(c, "ABOVE · the canon office (Blueprint, pt_room): only the plate's word is new", 260, 92, 10, bold=True)
    frame(260, 100, 150, f_door0, "frame 0 = the last frame · CAM_DOOR")
    frame(424, 100, 150, f_door1, "the door open on the dark")
    frame(588, 100, 150, f_office, "bars 5-8 · CAM_OFFICE")
    for lbl, wx, wy in (("wall", 880, 120), ("back plane", PAM_MARK[0], 300), ("desk", 800, 352), ("front plane", DON_MARK[0], 470)):
        X = 588 + (270 + CAM_OFFICE[2] * (wx - CAM_OFFICE[0])) * 150 / 540.0
        Y = 100 + (480 + CAM_OFFICE[2] * (wy - CAM_OFFICE[1])) * 150 / 540.0
        c.set_source_rgba(1, 1, 1, 0.85); c.rectangle(X - 2, Y - 8, len(lbl) * 4.6 + 6, 11); c.fill()
        t(c, lbl, X, Y, 7.5, bold=True, col=(0.75, 0.15, 0.15))
    wrap(c, "DEPTH, ABOVE — four planes, as the canon has them: the wall (the blinds, the door, its gold plate); the back "
            "plane behind the desk (Pam, scale 0.62, feet at 418); the desk; the front plane (RUSH and Don, scale 0.60, "
            "feet at 452). RUSH's mark is at the door (x 884), Don's beside the desk's right end (x 776), Pam at her "
            "place (x 694). Two cameras only: CAM_DOOR (900, 292, z 2.6) for frame 0 and the last frame, CAM_OFFICE "
            "(800, 300, z 1.8) for the bars between. Contact shadows under every foot.", 760, 104, 9.5, 420)
    wrap(c, "LIGHT, ABOVE — the canon's day office, flat and warm, unchanged from the first frame to the last: nobody "
            "notices anything. The door's opening is the only dark thing in the room: the office light reaches a hand's "
            "width in and stops; a soft shadow spreads on the floor in front of it. His lamp is lit before he goes in "
            "and dead when he is back.", 760, 232, 9.5, 420)

    # below
    t(c, "BELOW · the shaft under the door: five planes, two lights", 260, 400, 10, bold=True)

    def f_planes(k_):
        cave(k_, cam_y=560, flat=True, action=lambda k__, y3: KV.kevin(k__, 430, y3(LEDGE_Y) + 8, 0.85, "sit"))

    def f_top(k_):
        def act(k__, y3):
            with canon_hands.people(right="fist"):
                RX.rush_x(k__, 244, y3(520), 0.8, "hold_up", "dlx_flat", look=(0, 1), rope=False)
        cave(k_, cam_y=60, action=act, dark=0.5, lamp=(lamp_of(244, 520 - 60, 0.8), (300, 1100)))

    def f_kevin(k_):
        def act(k__, y3):
            KV.kevin(k__, 430, y3(LEDGE_Y) + 8, 0.85, "sit")
            with canon_hands.people(right="fist"):
                RX.rush_x(k__, 236, y3(LEDGE_Y) + 70, 0.8, "hold_up", "dlx_stare", look=(1, 0.1), rope=False)
        cave(k_, cam_y=560, action=act, lamp=(lamp_of(236, LEDGE_Y + 70 - 560, 0.8), (430, LEDGE_Y - 560 - 150)))

    def f_pile(k_):
        def act(k__, y3):
            with canon_hands.people(right="fist"):
                RX.rush_x(k__, 150, y3(PILE_Y) - 40, 0.8, "reach_r", "dlx_flat", look=(1, 0.6))
        cave(k_, cam_y=1500, action=act, lamp=(lamp_of(150, PILE_Y - 40 - 1500, 0.8), (330, PILE_Y - 1500 - 60)))
    frame(260, 408, 150, f_planes, "the planes, evenly lit")
    frame(424, 408, 150, f_top, "bar 1 · the door's shaft")
    frame(588, 408, 150, f_kevin, "bar 2 · the lamp finds him")
    frame(752, 408, 150, f_pile, "bars 3-4 · the pile")
    for lbl, yy in (("L0", 430), ("L1", 470), ("L2", 520), ("L3", 590), ("L4", 650)):
        c.set_source_rgba(1, 1, 1, 0.9); c.rectangle(262, yy - 8, 16, 11); c.fill()
        t(c, lbl, 264, yy, 7.5, bold=True, col=(0.75, 0.15, 0.15))
    yy = 412
    t(c, "DEPTH, BELOW: planes slide at their own speed", 920, yy, 9.5, bold=True)
    for code, what, par in PLANES:
        yy += 15
        t(c, code, 920, yy, 9, bold=True, col=(0.75, 0.15, 0.15)); t(c, what + " · x%.2f" % par, 942, yy, 9)
    wrap(c, "Near is big, dark and at the edges; far is small, pale and without a line. Nothing in L4 crosses a face or "
            "FINAL (3).", 920, yy + 18, 9.5, 262)
    wrap(c, "LIGHT, BELOW — two sources, both warm. 1: the door's shaft from above, strong at the top, gone by KEVIN's "
            "ledge. 2: RUSH's lamp, a cone from his hat that turns with his head; outside it the far planes lose most of "
            "their light and the action plane (rope, RUSH, KEVIN's ledge, the pile) about a third. KEVIN is found by the cone crossing him; he does not move. "
            "No other light, no colour change, no flash.", 920, yy + 62, 9.5, 262)
    t(c, "COLOURS", 260, 712, 10, bold=True)
    sw = (("the dark", BLACK), ("far paper", tuple(v * 0.28 for v in PAPER)), ("mid paper", tuple(v * 0.55 for v in PAPER)),
          ("paper", PAPER), ("light", WARM), ("plate", (0.85, 0.70, 0.30)), ("door", bs.WOOD))
    for i, (nm, col) in enumerate(sw):
        x = 260 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 720, 58, 24); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 720, 58, 24); c.stroke()
        t(c, nm, x, 756, 8.5, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 767, 7.5, col=GREY)
    wrap(c, "RULES — Above, nothing is invented: the room, the desk, the door and the plate are the canon's. Below, "
            "nothing but paper, the rope, KEVIN and the dark: no rock, no machines, no signs with years.", 740, 722, 9.5, 440)
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "dlx_set_v1.png")
