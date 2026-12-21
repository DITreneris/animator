"""One Star v32, stage 2b: the prop sheets (plan v32 stage 2 step 4; Tomas 21 Dec 15:14 "taip, taip" on 2a).

Four props, each drawn by the film's own code, called, not copied (nothing in cs_*, fs_*, pt_room is changed):
  1. the wall calendar in the canon room (os32_set.calendar -> cs_cal.wall -> fs_film30.calendar): THU 11, the
     page tearing off, FRI 12;
  2. the crumpled printout (F6, "a blue gem"): v31's ball (cs_v15b.ball) beside two paper balls, A and B;
  3. the printout's roll running the floor and bumping the front door (3.1b), now in the room, not an insert;
  4. the taped plan's empty bay 7 (A5): v31's 4.2 beside the slot stressed (the rest darker, the hole's contrast up,
     the red ring round 7).
Each: the thing at film size in its camera, at 270 px (the feed), and the ball also as a black silhouette.

  python3 os32_props.py [outdir]   ->  os32_props_<n>.png
"""
import math
import os
import sys
import cairo
import kit
from kit import INK, ellipse
import os32_set as S
import pt_room as R

HI = 2
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/os32_props"
CAL_CAM = (S.CAL_AT[0] + 2, S.CAL_AT[1] + 2, 10.0)      # close on the calendar (the 2.2/3.2a insert, in the room)
ROLL_CAM = (128, 380, 3.2)                         # low at the front door: the door, the floor to it (F 400 .. 540)
CLIENT_CAM = S.CAMS["CLIENT"][0]


def _surf(w=540, h=960):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * HI, h * HI)
    c = cairo.Context(s); c.scale(HI, HI)
    return s, c, kit.Ctx(c, 0)


def _room_still(cam, extra=None, **kw):
    s, c, k = _surf()
    c.save(); R.view(c, *cam); S.room(k, **kw)
    if extra:
        extra(k)
    c.restore()
    return s


def _label(c, x, y, t, size=15, col=(0, 0, 0)):
    c.select_font_face("Inter", 0, 1); c.set_font_size(size); c.set_source_rgb(*col); c.move_to(x, y); c.show_text(t)


def _sheet(title, tiles, tw=270, gap=14, extra_h=0):
    """tiles: [(label, surface)], each 540x960 at HI; shown at 270 px (the feed) and at 540 (full) in two rows."""
    n = len(tiles)
    W = gap + n * (540 + gap)
    H = 46 + 960 + 30 + 480 + 40 + extra_h
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(out); c.set_source_rgb(1, 1, 1); c.paint()
    _label(c, gap, 30, title, 20)
    for i, (lab, s) in enumerate(tiles):
        x = gap + i * (540 + gap)
        c.save(); c.translate(x, 46); c.scale(1 / HI, 1 / HI); c.set_source_surface(s, 0, 0)
        c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
        _label(c, x, 46 + 960 + 22, lab + "  (full)")
        c.save(); c.translate(x, 46 + 960 + 30); c.scale(tw / (540 * HI), tw / (540 * HI)); c.set_source_surface(s, 0, 0)
        c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
        _label(c, x + tw + 10, 46 + 960 + 60, "270 px")
    return out, c


# ------------------------------------------------------------------------------------------------ 1. the calendar
def calendar_sheet(p):
    import cs_cal
    fri, thu = cs_cal.FRI, cs_cal.THU
    tiles = [("THU 11", _room_still(CAL_CAM, day=thu)),
             ("tearing u 0.15", _room_still(CAL_CAM, day=fri, fall=(thu[0], thu[1], 0.15), t=0.3)),
             ("tearing u 0.45", _room_still(CAL_CAM, day=fri, fall=(thu[0], thu[1], 0.45), t=0.3)),
             ("FRI 12", _room_still(CAL_CAM, day=fri)),
             ("in WIDE", _room_still(S.CAMS["WIDE"][0], day=fri))]
    out, c = _sheet("1. The calendar v2 (cal_tear_v2): rings and header stay on the pad, the nail's string, perforation, curl, shadow", tiles)
    out.write_to_png(p)


# ------------------------------------------------------------------------------------------------ 2. the ball
PAPER_BLUE = ((0.42, 0.64, 0.95), (0.30, 0.52, 0.88), (0.22, 0.42, 0.78))
WHITE = (0.97, 0.98, 1.0)


def ball_paper(k, x, y, rad, seed=0, back=False):
    """A crumpled sheet that reads as paper, not a stone: the outline is many small lumps (rounded bulges, no long
    straight facet), three sheet corners poke out as sharp little points, the inside is a few soft panels with many
    short crease lines (no rays to one centre), a white sheet edge shows. back=True: crumpled printed side in, so the
    white back shows with the blue print peeping out of the folds."""
    c = k.c
    rnd = __import__("random").Random(seed)
    n = 18
    pts = []
    for i in range(n):
        a = i * 2 * math.pi / n
        q = 1.0 + (0.10 if i % 2 else -0.06) + rnd.uniform(-0.05, 0.05)
        if i in (2, 8, 13):
            q += 0.32                                                               # three corners poke out
        pts.append((x + math.cos(a) * rad * q, y + math.sin(a) * rad * q * 0.92))

    def path():
        c.new_path(); c.move_to(*pts[0])
        for i in range(1, n + 1):
            p0, p1 = pts[i - 1], pts[i % n]
            if (i % n) in (2, 8, 13) or ((i - 1) % n) in (2, 8, 13):
                c.line_to(*p1); continue                                             # sharp at a corner
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2                        # a rounded lump between points
            ox, oy = mx - x, my - y; d = math.hypot(ox, oy) or 1
            bulge = rad * 0.10
            c.curve_to(mx + ox / d * bulge, my + oy / d * bulge, mx + ox / d * bulge, my + oy / d * bulge, *p1)
        c.close_path()
    light, mid, dark = (WHITE, (0.86, 0.89, 0.95), (0.74, 0.79, 0.88)) if back else PAPER_BLUE
    path(); c.set_source_rgb(*light); c.fill()
    c.save(); path(); c.clip()
    for (cx_, cy_, r_, col) in ((x + rad * 0.35, y + rad * 0.30, rad * 0.75, mid), (x - rad * 0.45, y + rad * 0.45, rad * 0.45, dark),
                                (x + rad * 0.55, y - rad * 0.45, rad * 0.35, mid)):
        c.new_path(); c.arc(cx_, cy_, r_, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()  # soft shaded hollows
    if back:
        for (cx_, cy_, r_) in ((x - rad * 0.1, y - rad * 0.15, rad * 0.32), (x + rad * 0.45, y + rad * 0.5, rad * 0.25)):
            c.new_path(); c.arc(cx_, cy_, r_, 0, 2 * math.pi); c.set_source_rgb(*PAPER_BLUE[1]); c.fill()
    else:                                                                            # the white back on a turned corner
        p = pts[2]
        c.new_path(); c.move_to(*p); c.line_to(x + (pts[1][0] - x) * 0.6, y + (pts[1][1] - y) * 0.6)
        c.line_to(x + (pts[3][0] - x) * 0.6, y + (pts[3][1] - y) * 0.6); c.close_path(); c.set_source_rgb(*WHITE); c.fill()
    c.set_source_rgb(*((0.40, 0.48, 0.66) if back else (0.10, 0.24, 0.55)))         # short creases, every way
    c.set_line_width(max(0.5, rad * 0.055)); c.set_line_cap(1); c.set_line_join(1)
    for _ in range(9):
        ax, ay = x + rnd.uniform(-0.7, 0.7) * rad, y + rnd.uniform(-0.65, 0.65) * rad
        ang = rnd.uniform(0, math.pi); L = rad * rnd.uniform(0.22, 0.42)
        c.move_to(ax, ay); c.line_to(ax + math.cos(ang) * L, ay + math.sin(ang) * L)
        c.line_to(ax + math.cos(ang + 0.9) * L * 1.5, ay + math.sin(ang + 0.9) * L * 1.5)
    c.stroke()
    c.restore()
    path(); c.set_source_rgb(*INK); c.set_line_width(max(1.0, rad * 0.10)); c.set_line_join(1); c.stroke()


def ball_sheet(p):
    import cs_v15b
    import os32_printout as PO
    kinds = [("v31 (cs_v15b.ball)", lambda k, x, y, r: cs_v15b.ball(k, x, y, r, seed=3)),
             ("B (21 Dec)", lambda k, x, y, r: ball_paper(k, x, y, r, seed=1, back=True)),
             ("B+ (os32_printout.ball)", lambda k, x, y, r: PO.ball(k, x, y, r))]
    import os32_cams as OC
    cl = S.MARKS["client"]
    tiles = []
    for name, fn in kinds:
        def extra(k, fn=fn, v31=name.startswith("v31")):                            # beside his head, for size:
            OC._draw("client", k, cl[0], cl[1], cl[2])                              # v31's size; A/B a fist's size
            fn(k, cl[0] + 30, 300, 7.5 if v31 else 9.5)                             # (a crumpled printout is as big
        tiles.append((name, _room_still(CLIENT_CAM, extra)))                         # as the hand round it)
    out, c = _sheet("2. The crumpled printout B+ (Tomas 21 Dec): in CLIENT at film size and at 270 px",
                    tiles, extra_h=300)
    y0 = 46 + 960 + 30 + 480 + 40                                                    # big and as a black silhouette
    for i, (name, fn) in enumerate(kinds):
        x = 14 + i * 554
        c.set_source_rgb(0.90, 0.86, 0.78); c.rectangle(x, y0, 260, 260); c.fill()
        fn(kit.Ctx(c, 0), x + 130, y0 + 130, 90)
        c.push_group(); fn(kit.Ctx(c, 0), x + 400, y0 + 130, 90); pat = c.pop_group()
        c.set_source_rgb(0, 0, 0); c.mask(pat)
        _label(c, x + 300, y0 + 250, "silhouette", 13)
    out.write_to_png(p)


# ------------------------------------------------------------------------------------------------ 3. the roll
BLUE = (0.20, 0.45, 0.85)


ROLL_PATH = [(430.0, 446.0), (300.0, 448.0), (176.0, 446.0), (128.0, 426.0), (106.0, 409.0)]  # from the robot's side,
                                                  # along the floor, over the doormat (y 402-447) to the glass (y 402)


def _along(v):
    L = [math.dist(ROLL_PATH[i], ROLL_PATH[i + 1]) for i in range(len(ROLL_PATH) - 1)]
    d = v * sum(L)
    for i, l in enumerate(L):
        if d <= l or i == len(L) - 1:
            f = min(1.0, d / l)
            (x0, y0), (x1, y1) = ROLL_PATH[i], ROLL_PATH[i + 1]
            return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        d -= l


def roll(k, u, phase="run", streaks=False):
    """v2 (the audit: "a tape measure"): the printout's band (os32_printout.band: the AI plan's blue, its numbered
    squares, the white back at the edge) and the roll as an open paper spiral. phase: run (u 0-1 along the path),
    impact (squashed on the glass, the band behind it bunched into a wave), rebound (half a diameter back, the band
    slack), settle (stopped, a last quarter turn back)."""
    import os32_printout as PO
    c = k.c
    depth = lambda y: 0.75 + 0.25 * (y - 402) / 45.0
    end = 1.0 if phase != "run" else u
    pts = [_along(end * i / 80.0) for i in range(81)]
    r_full = 10.0 * depth(pts[-1][1])
    back = {"run": 0.0, "impact": 0.0, "rebound": r_full, "settle": r_full * 0.9}[phase]
    if back:                                                                          # the roll back along its path
        L = 0.0; i = len(pts) - 1
        while i > 0 and L < back:
            L += math.dist(pts[i], pts[i - 1]); i -= 1
        tail = pts[i:]
        pts = pts[:i + 1]
        wave = 2.2 if phase == "rebound" else 1.0                                     # the slack: a hump in the band
        n = len(pts)
        pts = [(x, y - wave * math.sin(math.pi * j / max(1, n // 6)) if j > n - n // 6 else y) for j, (x, y) in enumerate(pts)]
    if phase == "impact":                                                             # the band piles up behind it
        n = len(pts)
        pts = [(x, y - (5.5 * abs(math.sin((j - (n - 22)) / 22.0 * 2 * math.pi)) if j > n - 22 else 0)) for j, (x, y) in enumerate(pts)]
    w = 13.0 * depth(pts[-1][1])
    PO.band(c, pts, w)
    x, y = pts[-1]
    r = (10.0 + 2.0 * (1 - end)) * depth(y)                                  # it stays big enough to read
    turn = -end * 9.0 + (0.6 if phase == "settle" else 0.0)
    sq = 0.55 if phase == "impact" else 0.0
    PO.roll_end(c, x - (r * 0.1 if sq else 0), y - r * (1 + 0.1 * sq), r, turn, sq)
    if streaks:                                                                       # speed lines behind it
        c.set_source_rgba(*INK, 0.6); c.set_line_width(0.8); c.set_line_cap(1)
        for dy in (-0.7, 0.0, 0.7):
            c.move_to(x + r * 1.4, y - r + dy * r); c.line_to(x + r * 3.2, y - r + dy * r * 1.2); c.stroke()
    if phase == "impact":
        import cs_board
        c.save(); c.translate(x - r * 1.1, y - r); c.scale(0.22, 0.22); cs_board.impact(c, 0, 0, 34); c.restore()


def roll_sheet(p):
    tiles = [("1 approach (fast)", _room_still(ROLL_CAM, lambda k: roll(k, 0.82, streaks=True))),
             ("2 impact: squash, the band waves", _room_still(ROLL_CAM, lambda k: roll(k, 1.0, "impact"))),
             ("3 rebound: half a diameter back", _room_still(ROLL_CAM, lambda k: roll(k, 1.0, "rebound"))),
             ("4 settle: a last turn, still", _room_still(ROLL_CAM, lambda k: roll(k, 1.0, "settle")))]
    out, c = _sheet("3. The roll v2 (one printout look): approach, impact, rebound, settle at the front door (3.1b)", tiles)
    out.write_to_png(p)


# ------------------------------------------------------------------------------------------------ 4. bay 7
def plan_still(stress):
    import cs_scene4 as s4
    s, c, k = _surf()
    keep = s4.HI[0]; s4.HI[0] = HI
    try:
        s4._desk(k)
        c.set_source_surface(s4._plan_surface("before"), 0, 0); c.paint()          # its device scale is HI already
    finally:
        s4.HI[0] = keep
    if stress:
        gx, gy = s4.GAP_AT
        hw, hh = 48, 86                                                  # the hole's box round GAP_AT (measured on v31 4.2)
        c.save()                                                         # the rest darker
        c.rectangle(0, 0, 540, 960); c.rectangle(gx - hw, gy - hh, 2 * hw, 2 * hh)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(0.05, 0.04, 0.03, 0.42); c.fill()
        c.restore()
        c.set_source_rgba(0.02, 0.03, 0.08, 0.35); c.rectangle(gx - hw + 6, gy - hh + 6, 2 * hw - 12, 2 * hh - 12)
        c.fill()                                                         # the hole's contrast up
        c.set_source_rgb(0.86, 0.12, 0.10); c.set_line_width(5)          # the red ring round 7
        c.save(); c.translate(gx + 2, gy + 2); c.scale(1.0, 1.70); c.arc(0, 0, hw + 14, 0, 2 * math.pi); c.restore(); c.stroke()
    return s


def plan_sheet(p):
    import os32_printout as PO
    def a6():
        s_, c, k = _surf(); PO.plan_a6(k, HI); return s_
    def fit():                                                       # the piece beside the hole, and dropped into it
        s_, c, k = _surf(); whole = PO.plan_a6(k, HI)
        c.set_source_rgba(1, 1, 1, 0.85); c.rectangle(300, 700, 230, 250); c.fill()
        PO.piece7(k, whole, 410, 820, 1.0, a=0.12)
        return s_
    def into():
        s_, c, k = _surf(); whole = PO.plan_a6(k, HI)
        hole = PO.tear7_frame(); cx = sum(p[0] for p in hole) / len(hole); cy = sum(p[1] for p in hole) / len(hole)
        PO.piece7(k, whole, cx, cy, 1.0)
        return s_
    tiles = [("v31 4.2", plan_still(False)), ("A6: the hole", a6()), ("the piece (his pocket)", fit()),
             ("the piece in the hole: one outline", into())]
    out, c = _sheet("4. The taped plan A6: no ring, the rest muted, the hole torn (TEAR7), nothing printed through it", tiles)
    out.write_to_png(p)


if __name__ == "__main__":
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    import os32_cams as OC
    OC._measure(); OC.hands_setup()
    os.makedirs(OUT, exist_ok=True)
    for n, fn in (("1_calendar", calendar_sheet), ("2_ball", ball_sheet), ("3_roll", roll_sheet), ("4_bay7", plan_sheet)):
        q = os.path.join(OUT, "os32_props_%s.png" % n); fn(q); print(q)
