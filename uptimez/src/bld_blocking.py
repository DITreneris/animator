"""Coming to the Meeting: the blocking of the building's part (15 Dec, Tomas: "padarom aiškias kadruotes, kur kokie
personažai stovės ir kada, susitatome visas kameras, kaip įeis į liftą, kaip išeis, kaip bus prie durų, vestibiulyje,
iš to darysim gag").

One source for three outputs (lesson 628: the set map, the camera map and the blocking apart):
  MARKS    every place's named floor points (metres in that place's own world, bld_rooms.py)
  CAMS     the camera setups (the set's own positions)
  SHOTS    scene, shot, camera, seconds, who stands on which mark, the lift doors' state, what happens

  python3 bld_blocking.py -> ../series/bld_blocking_v1_plans.png   top-down: walls, doors, marks, paths, cameras
                             ../series/bld_blocking_v1_board.png   each shot with the cast on its marks
                             ../coming-to-the-meeting/coming-to-the-meeting-blocking-v1.md (the table)
Lines C1 (Father) and C2 (Pam) are Tomas's; they are marked, not written.
"""
import math
import os

import cairo
import numpy as np

import bld_rooms as R
import bld_staging as ST

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------------------------------------- marks
MARKS = {
    "street": {"S1": ((4.9, -0.5), "at the intercom, under the plate"),
               "S2": ((2.9, -1.3), "the pavement, coming from the car"),
               "S3": ((2.0, -0.9), "behind Father, toward the door")},
    "lobby": {"L1": ((3.5, 0.9), "inside the street door, on the mat"),
              "L2": ((3.5, 4.0), "the middle of the lobby"),
              "L3": ((3.5, 7.2), "in front of the lift"),
              "L4": ((2.2, 7.1), "beside the lift, left (the one left out)"),
              "L5": ((4.9, 3.7), "by the bench"),
              "LIN": ((3.5, 8.6), "inside the car (seen through the doors)")},
    "car": {"K1": ((0.5, 1.15), "back left"), "K2": ((1.3, 1.2), "back right"), "K3": ((0.9, 0.45), "by the doors")},
    "landing": {"G1": ((0.45, 2.9), "the lift's doorway"),
                "G2": ((1.6, 3.2), "the corridor"),
                "G3": ((3.25, 3.4), "at the office doors"),
                "G4": ((3.35, 5.3), "the bench, under Don's portrait"),
                "G5": ((2.8, 6.3), "by the window and the plant")},
}

CAMS = {
    "D1": ("street", R.Cam(3.5, -4.0, (0, 1)), "the entrance from the street"),
    "A1": ("lobby", R.Cam(3.5, 0.9, (0, 1)), "lobby → the lift, wide"),
    "A2": ("lobby", R.Cam(3.4, 4.6, (0, 1)), "lobby → the lift, medium"),
    "A3": ("lobby", R.Cam(3.5, 7.3, (0, -1)), "lobby → the street, wide"),
    "A4": ("lobby", R.Cam(3.5, 3.8, (0, -1)), "lobby → the street, medium"),
    "B1": ("car", R.Cam(0.9, 2.5, (0, -1)), "the car → its doors"),
    "B2": ("car", R.Cam(0.9, -0.9, (0, 1)), "the car → its back wall (two-shot)"),
    "C1": ("landing", R.Cam(2.0, 0.2, (0, 1)), "landing along"),
    "C2": ("landing", R.Cam(3.8, 2.9, (-1, 0)), "landing → the lift"),
    "C3": ("landing", R.Cam(0.25, 4.1, (1, 0)), "landing → the office doors, wide"),
    "C4": ("landing", R.Cam(1.7, 4.0, (1, 0)), "landing → the office doors, medium"),
}

# ------------------------------------------------------------------------------------------------- shots
# people: (who, mark or (x, y)); a mark beyond a wall is seen through its opening (clipped)
SHOTS = [
    # scene 1: Father's party takes the lift; Sofía is left outside
    dict(id="1.1", cam="D1", t=2.0, who=[("sofia", "S1"), ("father", "S2"), ("guard", "S3")],
         what="Sofía at the door, invitation in hand. Behind her Father's party gets out of the car"),
    dict(id="1.2", cam="A4", t=2.0, who=[("guard", (4.35, 0.6)), ("father", (3.6, 1.5)), ("sofia", (2.75, -0.6))],
         what="A guard holds the street door; Father walks in first; Sofía waits outside the glass"),
    dict(id="1.3", cam="A2", t=2.5, open=1.0,
         who=[("guard", (3.12, 8.75)), ("guard_f", (3.9, 8.75)), ("father", "L3"), ("sofia", (2.4, 6.9))],
         what="Lift open: both guards step in and fill it (2.78 m of men for a 1.8 m car)"),
    dict(id="1.4", cam="A2", t=3.0, open=0.45,
         who=[("guard", (3.12, 8.75)), ("guard_f", (3.9, 8.75)), ("father", (3.5, 8.1)), ("sofia", "L4")],
         what="Father squeezes in last, on the sill. To Sofía: [C1, Tomas] … \"See you soon.\" Doors closing"),
    dict(id="1.5", cam="A1", t=1.5, open=0.0, who=[("sofia", "L3")],
         what="Sofía alone in front of shut doors; the display climbs 1 → 6"),
    dict(id="1.6", cam="C2", t=2.0, open=1.0, who=[("guard", (1.3, 2.1)), ("guard_f", (1.3, 3.7)), ("father", "G1")],
         what="Floor 6: the guards come out first, one each way, sweeping the landing"),
    dict(id="1.7", cam="C3", t=2.5, layers={"portrait"},
         who=[("guard", (3.2, 3.0)), ("guard_f", (3.25, 3.85)), ("father", "G4")],
         what="The guards at the office doors, checking; Father waits under Don's portrait and looks at it"),
    # scene 2: Sofía and the Client ride together
    dict(id="2.1", cam="A3", t=2.0, who=[("client", "L1"), ("sofia", "L5")],
         what="The Client comes in; Sofía already waiting on the bench. They see each other"),
    dict(id="2.2", cam="A2", t=1.5, open=1.0, who=[("sofia", (3.05, 7.2)), ("client", (3.95, 7.25))],
         what="The lift opens; both step for it at once"),
    dict(id="2.3", cam="B2", t=4.0, who=[("sofia", "K1"), ("client", "K2")],
         what="The ride: they measure each other, both look down at the guards' marks on the floor, one nod"),
    dict(id="2.4", cam="C2", t=2.0, open=1.0, who=[("sofia", (0.4, 2.62)), ("client", (0.42, 3.2))],
         what="Floor 6, the ding: both step out first and jam the 1.1 m doorway (1.62 m together)"),
    dict(id="2.5", cam="C3", t=1.5, layers={"portrait"}, who=[("sofia", (3.15, 3.0)), ("client", (3.2, 3.85))],
         what="At the office doors side by side; into scene 3 (the office, the canon room)"),
]

PLACE_FN = {"street": R.entrance, "lobby": R.lobby, "car": R.car, "landing": R.landing}
COLS = {"father": (0.55, 0.10, 0.14), "guard": (0.10, 0.10, 0.12), "guard_f": (0.10, 0.10, 0.12),
        "sofia": (0.86, 0.66, 0.16), "client": (0.32, 0.45, 0.24), "pam": (0.45, 0.30, 0.62), "don": (0.20, 0.27, 0.45)}
INITIAL = {"father": "F", "guard": "G", "guard_f": "G", "sofia": "S", "client": "C", "pam": "P", "don": "D"}


def where(place, m):
    return MARKS[place][m][0] if isinstance(m, str) else m


def beyond(place, cam, x, y, gap=1.0):
    """the opening a person beyond a wall is seen through, or None. gap: the lift doors' opening (0..1; the
    animatic passes the doors' state so they hide whoever is in the car as they close)."""
    if place == "lobby" and y > R.LOB["y1"]:
        return R.wall_rect("y", R.LOB["y1"], R.LOB["lift"] - 0.55 * gap, R.LOB["lift"] + 0.55 * gap, 0, 2.2)
    if place == "lobby" and y < 0 and cam.y > 0:
        return R.wall_rect("y", 0, 2.6, 4.4, 0, 2.5)
    if place == "landing" and x < 0:
        return R.wall_rect("x", 0, R.LAND["lift"] - 0.55 * gap, R.LAND["lift"] + 0.55 * gap, 0, 2.2)
    return None


def shot_fn(sh):
    place, cam, _ = CAMS[sh["cam"]]
    kw = {}
    if place in ("lobby", "landing"):
        kw["open_frac"] = sh.get("open", 0.0)
    if place == "car":
        kw["back"] = cam.dy > 0

    def fn(c):
        R.LAYERS.clear(); R.LAYERS.update(sh.get("layers", ()))
        PLACE_FN[place](c, cam, **kw)
        ppl = [(w, *where(place, m)) for w, m in sh["who"]]
        for w, x, y in sorted(ppl, key=lambda p: -cam.depth((p[1], p[2], 0))):
            if cam.depth((x, y, 0)) < 0.6:
                continue
            ST.stand(c, cam, w, x, y, clip=beyond(place, cam, x, y))
        R.LAYERS.clear()
    return fn


MOOD = {"street": R.BLUE_M, "lobby": R.WARM_M, "car": R.CAR_M, "landing": R.COOL_M}


def board(out):
    tiles, t0 = [], 0.0
    for sh in SHOTS:
        place = CAMS[sh["cam"]][0]
        s = R.render(shot_fn(sh), MOOD[place])
        c = cairo.Context(s)
        # the shot's id and time in the title-bar zone, small (a board, not the film)
        c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(0, 0, 540, 40); c.fill()
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(20); c.set_source_rgb(1, 1, 1)
        c.move_to(12, 28); c.show_text(f"{sh['id']}  {sh['cam']}  {t0:.1f}–{t0 + sh['t']:.1f} s")
        tiles.append((f"{sh['id']} {sh['cam']}: " + ", ".join(INITIAL[w] + (m if isinstance(m, str) else "")
                                                              for w, m in sh["who"]), s))
        t0 += sh["t"]
    R._sheet(tiles, f"Coming to the Meeting: blocking v1, the building ({t0:.1f} s)", out, cols=4)
    return t0


# ------------------------------------------------------------------------------------------- top-down plans
PX = 46.0


def _plan_place(c, ox, oy, place, title):
    """walls and things from above; ox, oy = screen point of world (0, 0); y grows up the page."""
    def P(x, y):
        return ox + x * PX, oy - y * PX

    def rect(x0, y0, x1, y1, fill, lw=1.6, a=1.0):
        (a0, b0), (a1, b1) = P(x0, y0), P(x1, y1)
        c.rectangle(min(a0, a1), min(b0, b1), abs(a1 - a0), abs(b1 - b0))
        c.set_source_rgba(*fill, a); c.fill_preserve(); c.set_source_rgb(*R.INK); c.set_line_width(lw); c.stroke()

    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(15); c.set_source_rgb(*R.INK)
    if place == "lobby":
        rect(-1.0, -3.0, 8.0, 0.0, (0.80, 0.80, 0.82), lw=0.8)                   # the pavement (street)
        rect(0, 0, 7, 8, (0.92, 0.91, 0.88), lw=3)
        rect(2.6, -0.08, 4.4, 0.08, (0.62, 0.78, 0.92))                       # street doors
        rect(2.95, 8.0, 4.05, 9.6, (0.96, 0.86, 0.62))                        # the car (lift shaft)
        rect(2.95, 7.95, 4.05, 8.05, (0.55, 0.57, 0.62))                      # lift doors
        rect(6.4, 4.0, 6.95, 5.9, (0.80, 0.48, 0.22))                         # bench
        rect(6.9, 0.6, 7.0, 3.2, (0.56, 0.38, 0.24))                          # slats
        rect(4.85, 7.9, 6.15, 8.0, (0.96, 0.80, 0.42))                        # directory
        for px_, py_ in ((1.9, 7.4), (0.5, 0.6)):
            rect(px_ - 0.23, py_ - 0.23, px_ + 0.23, py_ + 0.23, (0.33, 0.52, 0.27))
        rect(4.8, -0.06, 5.85, -0.0, (0.98, 0.86, 0.55))                      # plate (outside)
        c.set_source_rgb(*R.INK); c.move_to(*P(-0.8, -2.6)); c.show_text("STREET")
        c.move_to(*P(4.3, 9.3)); c.show_text("LIFT")
    elif place == "car":
        rect(0, 0, 1.8, 1.6, (0.96, 0.86, 0.62), lw=3)
        rect(0.45, -0.06, 1.35, 0.06, (0.55, 0.57, 0.62))
        rect(1.76, 0.3, 1.8, 1.3, (0.62, 0.70, 0.80))                         # mirror
        rect(0.12, -0.04, 0.36, 0.0, (0.3, 0.3, 0.3))                         # panel
        c.set_source_rgb(*R.INK); c.move_to(*P(0.2, -0.5)); c.show_text("doors")
    else:
        rect(0, 0, 4, 7, (0.90, 0.91, 0.94), lw=3)
        rect(-1.6, 2.35, 0.0, 3.45, (0.96, 0.86, 0.62))                       # the car beyond
        rect(-0.05, 2.35, 0.05, 3.45, (0.55, 0.57, 0.62))                     # lift doors
        rect(3.95, 2.6, 4.05, 4.2, (0.62, 0.78, 0.92))                        # office doors
        rect(4.05, 1.5, 6.0, 5.5, (0.80, 0.80, 0.84), lw=0.8)                 # the office beyond
        rect(0.6, 6.95, 3.4, 7.05, (0.62, 0.78, 0.92))                        # window
        rect(3.4, 4.5, 3.95, 5.9, (0.80, 0.48, 0.22))                         # bench
        rect(3.96, 4.55, 4.0, 5.85, (0.85, 0.66, 0.28))                       # Don's portrait
        for px_, py_ in ((0.55, 1.6), (3.45, 6.4)):
            rect(px_ - 0.23, py_ - 0.23, px_ + 0.23, py_ + 0.23, (0.33, 0.52, 0.27))
        c.set_source_rgb(*R.INK); c.move_to(*P(4.3, 4.9)); c.show_text("OFFICE")
        c.move_to(*P(-1.5, 3.7)); c.show_text("LIFT")
    c.set_font_size(18); c.set_source_rgb(*R.INK); c.move_to(*P(-1.0 if place != "car" else -0.6,
                                                                  {"lobby": 10.4, "car": 2.4, "landing": 8.0}[place]))
    c.show_text(title)
    return P


def _cam_icon(c, P, cam, label, col=(0.75, 0.12, 0.12)):
    x, y = P(cam.x, cam.y)
    ang = math.atan2(-cam.dy, cam.dx)
    half = math.atan(270.0 / getattr(cam, "f", R.F))
    L = 1.3 * PX
    c.move_to(x, y)
    c.line_to(x + L * math.cos(ang - half), y + L * math.sin(ang - half))
    c.line_to(x + L * math.cos(ang + half), y + L * math.sin(ang + half))
    c.close_path(); c.set_source_rgba(*col, 0.16); c.fill()
    c.new_path(); c.arc(x, y, 7, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    c.set_font_size(14); c.select_font_face("DejaVu Sans", 0, 1)
    c.move_to(x + 9, y + 18); c.show_text(label)


def _mark(c, P, x, y, name):
    X, Y = P(x, y)
    c.new_path(); c.arc(X, Y, 4, 0, 2 * math.pi); c.set_source_rgb(*R.INK); c.fill()
    c.set_font_size(11); c.select_font_face("DejaVu Sans", 0, 0); c.move_to(X + 5, Y - 4); c.show_text(name)


def _person(c, P, who, x, y, n):
    X, Y = P(x, y)
    c.new_path(); c.arc(X, Y, 10, 0, 2 * math.pi); c.set_source_rgb(*COLS[who]); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(1.5); c.stroke()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(11)
    e = c.text_extents(INITIAL[who]); c.move_to(X - e.width / 2 - e.x_bearing, Y + e.height / 2)
    c.show_text(INITIAL[who])
    c.set_source_rgb(*R.INK); c.set_font_size(10); c.move_to(X + 11, Y + 12); c.show_text(n)


def plans(out):
    W_, H_ = 1500, 760
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W_, H_)
    c = cairo.Context(s)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(20); c.set_source_rgb(*R.INK)
    c.move_to(20, 32); c.show_text("Coming to the Meeting: blocking v1 from above (1 m = 46 px; red: cameras; "
                                   "dots: people at each shot, numbered)")
    origins = {"lobby": (110, 610), "car": (720, 610), "landing": (1050, 610)}
    Ps = {}
    for place, title in (("lobby", "STREET + LOBBY"), ("car", "THE CAR"), ("landing", "LANDING, FLOOR 6")):
        Ps[place] = _plan_place(c, *origins[place], place, title)
    for place in ("lobby", "car", "landing"):
        for name, ((x, y), _) in MARKS[place].items():
            _mark(c, Ps[place], x, y, name)
    for name, ((x, y), _) in MARKS["street"].items():
        _mark(c, Ps["lobby"], x, y, name)
    for k, (place, cam, _) in CAMS.items():
        P = Ps["lobby" if place == "street" else place]
        _cam_icon(c, P, cam, k)
    # every shot's people, numbered by shot id, joined per person into a path
    track = {}
    for sh in SHOTS:
        place = CAMS[sh["cam"]][0]
        P = Ps["lobby" if place == "street" else place]
        for w, m in sh["who"]:
            x, y = where(place, m)
            _person(c, P, w, x, y, sh["id"])
            key = (sh["id"][0], w)
            track.setdefault(key, []).append((place, P(x, y)))
    for (scene, w), pts in track.items():
        c.set_source_rgba(*COLS[w], 0.45); c.set_line_width(2.2); c.set_dash([6, 4])
        for (pl0, a), (pl1, b) in zip(pts, pts[1:]):
            if pl0 == pl1 or {pl0, pl1} == {"street", "lobby"}:
                c.move_to(*a); c.line_to(*b); c.stroke()
        c.set_dash([])
    s.write_to_png(out)


def table(out, total):
    rows = ["# Coming to the Meeting: blocking v1 (the building)", "",
            "Written by `src/bld_blocking.py` from the same data as the plans and the board "
            "(`../series/bld_blocking_v1_plans.png`, `../series/bld_blocking_v1_board.png`). Change the data, not this file.",
            "", f"Total: **{total:.1f} s** for scenes 1–2 and the arrival of 3 (the office part is the canon room).", "",
            "## Marks", "", "| Place | Mark | Where |", "|---|---|---|"]
    for place, ms in MARKS.items():
        for k, ((x, y), d) in ms.items():
            rows.append(f"| {place} | {k} | {d} ({x:.2f}, {y:.2f}) |")
    rows += ["", "## Cameras", "", "| Cam | Place | What it sees |", "|---|---|---|"]
    for k, (place, cam, d) in CAMS.items():
        rows.append(f"| {k} | {place} | {d} |")
    rows += ["", "## Shots", "", "| Shot | Cam | Time | Who, where | Lift doors | What happens |", "|---|---|---|---|---|---|"]
    t0 = 0.0
    for sh in SHOTS:
        who = ", ".join(f"{w.replace('_f', '')} {m if isinstance(m, str) else '(%.2f, %.2f)' % m}" for w, m in sh["who"])
        door = {None: "—", 0.0: "shut", 1.0: "open"}.get(sh.get("open"), f"{int(sh.get('open', 0) * 100)}%")
        rows.append(f"| {sh['id']} | {sh['cam']} | {t0:.1f}–{t0 + sh['t']:.1f} s | {who} | {door} | {sh['what']} |")
        t0 += sh["t"]
    rows += ["", "## What the set measured (bld_staging.measure)", ""] + [f"- {r.strip()}" for r in ST.measure()]
    rows += ["", "## Open", "", "- C1 Father's line before \"See you soon.\" (1.4), C2 Pam's line (scene 3): Tomas.",
             "- The cast's backs: shots seen from behind (in the car facing the doors, B1) need the canon's back views "
             "(`backs_on5.father_back`, `client_back`); not used in v1.",
             "- Gags: next, from these marks and measurements."]
    open(out, "w").write("\n".join(rows) + "\n")


# ================================================================================================ blocking v2
# The five gags (/grill-me 15 Dec, J1-J5 all A), eye targets, cameras per beat, door states, the audit.
# who: (who, (x, y), eye target) - the target a world point (x, y, z) or "cam" (deadpan, into the lens).
CAMS2 = dict(CAMS)
CAMS2.update({
    "D1b": ("street", R.Cam(3.9, -3.6, (0, 1)), "the street door and the intercom, medium (J1)"),
    "A2b": ("lobby", R.Cam(3.2, 5.3, (0, 1)), "the lift, closer (the bounce)"),
    "A5": ("lobby", R.Cam(4.05, 6.35, (0, 1)), "the call button and the display, medium close (J3)"),
    "A6": ("lobby", R.Cam(3.3, 6.6, (0, -1)), "lobby → the street door from the lift, wide"),
    "A7": ("lobby", R.Cam(3.4, 4.9, (0, -1)), "lobby → the street door, medium (Father coming at us)"),
    "B3": ("car", R.Cam(0.3, 0.45, (0, -1), eye=1.3), "insert: the panel, button 6 (J4)"),
    "C3b": ("landing", R.Cam(1.0, 4.4, (1, 0)), "the portrait and the office doors, medium (J5)"),
})

BTN6 = (0.24, 0.035, 1.5)                    # the car's button 6 (bld_rooms.car: buttons from z 1.0, 0.1 apart)
CALL = (R.LOB["lift"] + 0.95, R.LOB["y1"], 1.15)
DISP = (R.LOB["lift"], R.LOB["y1"], 2.6)
PORTRAIT = (4.0, 5.2, 1.9)
OFFICE = (5.0, 3.4, 1.5)

SHOTS2 = [
    dict(id="1.1", cam="D1b", t=1.5, street_open=True, leaf=150,
         who=[("sofia", (4.85, -0.14), (4.9, 0.0, 1.2)), ("guard", (3.6, -1.2), (4.9, -0.4, 1.2)),
              ("father", (3.2, -1.6), (3.5, 3.0, 1.6))],
         gag="J1", what="0:00 Sofía's finger on the intercom; 0:01 the guard throws the door open for Father and she "
                         "is pinned behind the glass leaf. Father walks in, eyes front",
         door="street: right leaf shut → open 95° in 4 frames (0:00.8-0:01.0)",
         hands="Sofía: point, level, on the intercom; guard: handle_grip on the leaf's bar"),
    dict(id="1.2", cam="A7", t=2.0, street_open=True,
         who=[("guard", (4.9, 1.2), (1.0, 4.0, 1.6)), ("father", (3.75, 2.5), (3.5, 8.0, 1.6)),
              ("sofia", (2.8, -0.6), (3.75, 2.5, 1.6))],
         what="Father strides toward the lift (toward us), the guard ahead scans the empty lobby; Sofía still "
              "behind the glass, watching him go", door="street: open", hands="quiet"),
    dict(id="1.3", cam="A2", t=2.0, open=1.0,
         who=[("guard", (4.25, 7.5), CALL), ("guard_f", (3.45, 8.85), (3.5, 9.6, 1.6)),
              ("father", (2.95, 6.8), DISP), ("sofia", (2.45, 7.0), (2.95, 6.8, 1.7))],
         gag="(J2 set-up)", what="One guard has pressed the plain call button like a ceremony; the other checks the "
                                 "empty car; Father looks up at the display; Sofía behind him, eyes on him",
         door="lift: open", hands="guard 1: point, level, the call button"),
    dict(id="1.4a", cam="A2b", t=2.0, open=0.3,
         who=[("guard", (3.12, 8.75), "cam"), ("guard_f", (3.9, 8.75), "cam"), ("father", (3.5, 8.08), "cam"),
              ("sofia", (2.55, 7.3), (3.5, 8.08, 1.7))],
         gag="J2", what="Doors closing; they hit a guard's shoulder and bounce back. Nobody moves. Deadpan to the lens",
         door="lift: 1 → 0.3 (hits the shoulder) → 1", hands="quiet"),
    dict(id="1.4b", cam="A2b", t=2.5, open=0.18,
         who=[("guard", (3.12, 8.75), "cam"), ("guard_f", (3.9, 8.75), "cam"), ("father", (3.5, 8.08),
                                                                                   (2.55, 7.3, 1.6)),
              ("sofia", (2.55, 7.3), (3.5, 8.08, 1.7))],
         gag="J2", what="Father, to Sofía: [C1, Tomas] … \"See you soon.\" The doors close the second time",
         door="lift: 1 → 0 (closes on the line)", hands="quiet"),
    dict(id="1.5", cam="A5", t=2.0, open=0.0, lit=3,
         who=[("sofia", (3.75, 7.35), DISP)],
         gag="J3", what="Sofía alone jabs the call button again and again; the display climbs on, unhurried, 1 → 6",
         door="lift: shut; display 1 → 6", hands="Sofía: point, level, the call button (repeated)"),
    dict(id="1.6", cam="C2", t=2.0, open=1.0,
         who=[("guard", (1.3, 2.05), (2.0, 0.3, 1.6)), ("guard_f", (1.3, 3.75), (2.0, 6.5, 1.6)),
              ("father", (0.45, 2.9), "cam")],
         gag="J5 (first)", what="Floor 6: the guards come out first and sweep the landing, one each way; Father steps "
                                "out between them, unhurried", door="lift: open", hands="quiet"),
    dict(id="1.7", cam="C3b", t=2.0, layers={"portrait"},
         who=[("father", (3.3, 5.0), PORTRAIT), ("guard", (3.2, 3.55), OFFICE)],
         gag="J5", what="Father stops under Don's portrait, gives it half a second, unimpressed; the guards at the "
                         "office doors look in through the glass", door="—", hands="quiet"),
    dict(id="2.1", cam="A6", t=2.0,
         who=[("client", (3.6, 2.2), (2.3, 4.4, 1.6)), ("sofia", (2.4, 4.6), (3.6, 2.2, 1.9))],
         what="The Client comes in out of the night; Sofía, waiting, turns to him. They size each other up",
         door="street: shut", hands="quiet"),
    dict(id="2.2", cam="A2", t=1.5, open=1.0,
         who=[("sofia", (2.95, 7.25), (4.05, 7.4, 1.9)), ("client", (4.05, 7.4), (2.95, 7.25, 1.6))],
         what="The lift opens; both step for it at the same moment and stop, eyes on each other",
         door="lift: open", hands="quiet"),
    dict(id="2.3a", cam="B2", t=1.5,
         who=[("sofia", (0.5, 0.95), (1.3, 1.25, 1.9)), ("client", (1.3, 1.25), (0.5, 0.95, 1.6))],
         what="In the car: she a step ahead, he behind (they do not fit abreast, 2.02 m in 1.8). A look",
         door="—", hands="quiet"),
    dict(id="2.3b", cam="B3", t=1.5, who=[],
         gag="J4", what="Insert: two fingers reach for 6 at once and meet; both pull back. (The hands: the silhouette "
                         "test first, `bld_blocking_v2_j4_silhouettes.png`)",
         door="—", hands="Sofía + the Client: tap_insert, both, from the bottom edge (new pairing: silhouettes)"),
    dict(id="2.3c", cam="B2", t=1.5,
         who=[("sofia", (0.5, 0.95), (0.24, 0.0, 1.5)), ("client", (1.3, 1.25), (0.5, 0.95, 1.6))],
         gag="J4", what="He nods: after you. She presses. Respect, no words", door="—", hands="quiet"),
    dict(id="2.4", cam="C2", t=2.0, open=1.0,
         who=[("sofia", (0.32, 2.55), (0.4, 3.3, 1.9)), ("client", (0.42, 3.3), (0.32, 2.55, 1.6))],
         gag="J5 (second)", what="The same camera as 1.6: both step out first and jam the 1.1 m doorway, shoulder "
                                 "to shoulder, faces both seen, eyes on each other", door="lift: open",
         hands="quiet"),
    dict(id="2.5", cam="C3b", t=1.5, layers={"portrait"},
         who=[("client", (3.3, 5.0), PORTRAIT), ("sofia", (3.35, 3.9), OFFICE)],
         gag="J5", what="The Client under the same portrait: he tilts his head at it, puzzled. Sofía is already at "
                         "the doors. Into scene 3 (the office)", door="—", hands="quiet"),
]


def look_at(cam, x, y, who, target):
    """the rig's eye offset from its eye target: the screen direction from the head to the target."""
    if target == "cam" or target is None:
        return (0.0, 0.0)
    eye_z = ST.TALL_M[who] * 0.86
    hx, hy = cam.scr((x, y, eye_z))
    if cam.depth(target) < R.NEAR:
        tx, ty = hx + (1 if cam.uv(target)[0] > 0 else -1) * 400, hy
    else:
        tx, ty = cam.scr(target)
    dx, dy = tx - hx, ty - hy
    n = max(1e-6, math.hypot(dx, dy))
    return (round(dx / n, 2), round(dy / n * 0.7, 2))


def shot2_fn(sh):
    place, cam, _ = CAMS2[sh["cam"]]
    kw = {}
    if place in ("lobby", "landing"):
        kw["open_frac"] = sh.get("open", 0.0)
    if place == "car":
        kw["back"] = cam.dy > 0

    def fn(c):
        R.LAYERS.clear(); R.LAYERS.update(sh.get("layers", ()))
        R.STREET_OPEN[0] = bool(sh.get("street_open"))
        R.LIFT_LIT[0] = sh.get("lit")
        PLACE_FN[place](c, cam, **kw)
        ppl = sorted(sh["who"], key=lambda p: -cam.depth((p[1][0], p[1][1], 0)))
        leaf_done = not (sh.get("street_open") and place == "street")
        for w, (x, y), tgt in ppl:
            if not leaf_done and cam.depth((x, y, 0)) < cam.depth((4.0, -0.45, 0)):
                R.street_leaf(c, cam, sh.get("leaf", 95)); leaf_done = True
            if cam.depth((x, y, 0)) < 0.6:
                continue
            ST.stand(c, cam, w, x, y, clip=beyond(place, cam, x, y), look=look_at(cam, x, y, w, tgt))
        if not leaf_done:
            R.street_leaf(c, cam, sh.get("leaf", 95))
        R.LAYERS.clear(); R.STREET_OPEN[0] = False; R.LIFT_LIT[0] = None
    return fn


def audit2(sh):
    """faces hidden by a nearer person, and the G3 zones (title bar, dead zone, the right rail), from the projection."""
    place, cam, _ = CAMS2[sh["cam"]]
    out, heads = [], []
    for w, (x, y), _ in sh["who"]:
        v = cam.depth((x, y, 0))
        if v < 0.6:
            continue
        X, Yf = cam.scr((x, y, 0)); Xh, Yh = cam.scr((x, y, ST.TALL_M[w] * 0.84))
        r = 0.16 * R.F / v
        half = ST.WIDE_M[w] / 2 * R.F / v
        heads.append((w, v, Xh, Yh, r, (X - half, cam.scr((x, y, ST.TALL_M[w]))[1], X + half, Yf)))
    for w, v, Xh, Yh, r, _ in heads:
        cover = 0.0
        for w2, v2, _, _, _, (x0, y0, x1, y1) in heads:
            if v2 < v - 0.05:
                ox = max(0.0, min(Xh + r, x1) - max(Xh - r, x0)); oy = max(0.0, min(Yh + r, y1) - max(Yh - r, y0))
                cover = max(cover, ox * oy / (4 * r * r))
        size = ST.TALL_M[w] * R.F / v / 960
        tag = []
        if cover > 0.35:
            tag.append(f"FACE {int(cover * 100)}% HIDDEN")
        if Yh - r < 96:
            tag.append("face under the title bar")
        if Yh > 720 or (Xh > 470 and 380 < Yh < 860):
            tag.append("face in a dead zone")
        if Xh < 0 or Xh > 540:
            tag.append("face out of frame")
        out.append(f"{w.replace('_f', '')}: {int(size * 100)}% of the frame's height" +
                   (" · " + ", ".join(tag) if tag else ""))
    return out


def j4_silhouettes(out):
    """J4's two hands at button 6 as black silhouettes, three variants, 270 px tiles (rules: a new pairing is tested
    as silhouettes before it is drawn). The canon row is tap_insert v10 for each hand."""
    import kit
    import canon_hands as chh
    variants = [("X: both from below, the pads meet on 6", (("bottom", -9, 0.0), ("bottom", 9, 0.0))),
                ("Y: both from below, a finger apart", (("bottom", -22, 0.0), ("bottom", 22, 0.0))),
                ("Z: hers from below, his from the right", (("bottom", -6, 0.0), ("right", 18, -4.0)))]
    tiles = []
    for label, hands in variants:
        for sil in (True, False):
            s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 540); c = cairo.Context(s_)
            c.set_source_rgb(1, 1, 1) if sil else c.set_source_rgb(*R.C["steel"]); c.paint()
            # the panel: six round buttons, 6 at the top (lit)
            c.set_source_rgb(0.75, 0.75, 0.75) if sil else c.set_source_rgb(*R.C["steel_d"])
            c.rectangle(210, 60, 120, 430); c.fill()
            for i in range(6):
                yb = 440 - i * 66
                c.new_path(); c.arc(270, yb, 24, 0, 2 * math.pi)
                c.set_source_rgb(*((0.55, 0.55, 0.55) if sil else (R.C["lamp"] if i == 5 else R.C["disp"]))); c.fill()
            k = kit.Ctx(c, 0)
            for (edge, dx, dy), (skin, cuff, wd) in zip(hands, (((0.93, 0.76, 0.65), (0.10, 0.13, 0.22), 74),
                                                                ((0.85, 0.66, 0.52), (0.32, 0.45, 0.24), 92))):
                col = (0, 0, 0) if sil else skin
                cf = (0.25, 0.25, 0.25) if sil else cuff
                chh.tap_insert(k, 270 + dx, 110 + dy, edge, wd, col, cf, arm=-1 if dx < 0 else 1)
            tiles.append(((label + (" (silhouette)" if sil else " (colour)")), s_))
    tw, th, pad, lab = 270, 270, 10, 22
    sh_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * (tw + pad) + pad, 2 * (th + lab + pad) + 40)
    c = cairo.Context(sh_); c.set_source_rgb(0.95, 0.94, 0.91); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(14); c.set_source_rgb(*R.INK)
    c.move_to(pad, 22); c.show_text("J4: two hands at button 6 (canon tap_insert v10 x2), 270 px. Which reads "
                                    "\"both reach at once\"?")
    for i, (label, s_) in enumerate(tiles):
        col_, row_ = i // 2, i % 2
        x = pad + col_ * (tw + pad); y = 36 + row_ * (th + lab + pad)
        c.save(); c.translate(x, y + lab); c.scale(0.5, 0.5); c.set_source_surface(s_, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*R.INK); c.set_font_size(10); c.move_to(x, y + 15); c.show_text(label)
    sh_.write_to_png(out)


def board2(out):
    tiles, t0, rows = [], 0.0, []
    for sh in SHOTS2:
        place = CAMS2[sh["cam"]][0]
        s_ = R.render(shot2_fn(sh), MOOD[place])
        c = cairo.Context(s_)
        c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(0, 0, 540, 40); c.fill()
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(20); c.set_source_rgb(1, 1, 1)
        c.move_to(12, 28); c.show_text(f"{sh['id']}  {sh['cam']}  {t0:.1f}-{t0 + sh['t']:.1f} s  {sh.get('gag', '')}")
        tiles.append((f"{sh['id']} {sh['cam']} {sh.get('gag', '')}", s_))
        rows.append((sh, t0, audit2(sh)))
        t0 += sh["t"]
    R._sheet(tiles, f"Coming to the Meeting: blocking v2, the building ({t0:.1f} s; gags J1-J5)", out, cols=5)
    return t0, rows, tiles


def compare(out, tiles2):
    """v1 over v2 for the shots both have (same id or its first part)."""
    v1 = {sh["id"]: R.render(shot_fn(sh), MOOD[CAMS[sh["cam"]][0]]) for sh in SHOTS}
    pairs = []
    for label, s2 in tiles2:
        sid = label.split(" ")[0]
        base = sid.rstrip("abc")
        s1 = v1.get(sid) or v1.get(base)
        pairs.append((sid, s1, s2))
    cols = 5
    tw, th, pad, lab = 135, 240, 8, 18
    rows_ = (len(pairs) + cols - 1) // cols
    sh_ = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (2 * tw + 3 * pad), rows_ * (th + lab + pad) + 40)
    c = cairo.Context(sh_); c.set_source_rgb(0.95, 0.94, 0.91); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(14); c.set_source_rgb(*R.INK)
    c.move_to(8, 22); c.show_text("v1 (left) / v2 (right), each shot")
    for i, (sid, s1, s2) in enumerate(pairs):
        x = 8 + (i % cols) * (2 * tw + 3 * pad); y = 34 + (i // cols) * (th + lab + pad)
        c.set_source_rgb(*R.INK); c.set_font_size(12); c.move_to(x, y + 13); c.show_text(sid)
        for j, s_ in enumerate((s1, s2)):
            if s_ is None:
                continue
            c.save(); c.translate(x + j * (tw + pad), y + lab); c.scale(0.25, 0.25)
            c.set_source_surface(s_, 0, 0); c.paint(); c.restore()
    sh_.write_to_png(out)


def plans2(out):
    """v1's plans with v2's people, each with an eye line to its target."""
    W_, H_ = 1500, 760
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, W_, H_)
    c = cairo.Context(s_)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(18); c.set_source_rgb(*R.INK)
    c.move_to(20, 30); c.show_text("Blocking v2 from above (1 m = 46 px): cameras red with their 64° field; people at "
                                   "each shot, numbered; a thin line = where they look")
    origins = {"lobby": (110, 610), "car": (720, 610), "landing": (1050, 610)}
    Ps = {}
    for place, title in (("lobby", "STREET + LOBBY"), ("car", "THE CAR"), ("landing", "LANDING, FLOOR 6")):
        Ps[place] = _plan_place(c, *origins[place], place, title)
    used = {sh["cam"] for sh in SHOTS2}
    for k, (place, cam, _) in CAMS2.items():
        if k in used:
            _cam_icon(c, Ps["lobby" if place == "street" else place], cam, k)
    for sh in SHOTS2:
        place = CAMS2[sh["cam"]][0]
        P = Ps["lobby" if place == "street" else place]
        for w, (x, y), tgt in sh["who"]:
            X, Y = P(x, y)
            if tgt != "cam" and tgt is not None:
                tx, ty = P(tgt[0], tgt[1])
                d = math.hypot(tx - X, ty - Y) or 1
                L = min(34.0, d)
                c.set_source_rgba(*COLS[w], 0.85); c.set_line_width(1.6)
                c.move_to(X, Y); c.line_to(X + (tx - X) / d * L, Y + (ty - Y) / d * L); c.stroke()
                ax, ay = X + (tx - X) / d * L, Y + (ty - Y) / d * L
                ang = math.atan2(ty - Y, tx - X)
                c.move_to(ax, ay); c.line_to(ax - 7 * math.cos(ang - 0.45), ay - 7 * math.sin(ang - 0.45))
                c.move_to(ax, ay); c.line_to(ax - 7 * math.cos(ang + 0.45), ay - 7 * math.sin(ang + 0.45)); c.stroke()
            _person(c, P, w, x, y, sh["id"])
    s_.write_to_png(out)


def table2(out, total, rows):
    L = ["# Coming to the Meeting: blocking v2 (the building)", "",
         "Written by `src/bld_blocking.py` (SHOTS2) with the board, the plans, the v1/v2 comparison and the J4 "
         "silhouettes (`../series/bld_blocking_v2_*.png`). Change the data, not this file.", "",
         f"Total **{total:.1f} s**. Gags from Tomas's /grill-me (15 Dec): J1 the door pins Sofía (0:01), J2 the lift "
         "doors bounce off a guard, J3 Sofía jabs the call button, J4 two fingers at 6, J5 two arrivals on one "
         "camera and Don's portrait.", "",
         "## Shots", "", "| Shot | Cam | Time | Gag | Who (mark → eye target) | Doors | What happens |",
         "|---|---|---|---|---|---|---|"]
    for sh, t0, _ in rows:
        who = "; ".join(f"{w.replace('_f', '')} ({x:.2f}, {y:.2f}) → " +
                        ("lens" if t == "cam" else f"({t[0]:.1f}, {t[1]:.1f}, {t[2]:.1f})") for w, (x, y), t in sh["who"])
        L.append(f"| {sh['id']} | {sh['cam']} | {t0:.1f}-{t0 + sh['t']:.1f} s | {sh.get('gag', '')} | {who} | "
                 f"{sh.get('door', '')} | {sh['what']} |")
    L += ["", "## New cameras", "", "| Cam | Place | What it sees |", "|---|---|---|"]
    for k, (place, cam, d) in CAMS2.items():
        if k not in CAMS:
            L.append(f"| {k} | {place} | {d} |")
    L += ["", "Every camera has the same lens: 64° horizontal field (F = 430 px on a 540 px frame).", "",
          "## Hand jobs (before any hand is drawn)", "", "| Shot | Who, which hand | Job | Canon row |",
          "|---|---|---|---|"]
    for sh, _, _ in rows:
        if sh.get("hands") and sh["hands"] != "quiet":
            L.append(f"| {sh['id']} | {sh['hands']} | {sh.get('gag', '')} | see the rules table |")
    L += ["", "## The audit (from the projection: faces hidden, size, the G3 zones)", ""]
    for sh, _, a in rows:
        L.append(f"- **{sh['id']}**: " + ("; ".join(a) if a else "no people"))
    L += ["", "## What the set measured (rigs measured at s = 1)", ""] + [f"- {r.strip()}" for r in ST.measure()]
    L += ["", "## Open", "",
          "- **The lift door is 2.2 m; the guards and the Client are 2.20-2.22 m.** They clear it by 0 cm (they would "
          "brush the frame): either the door goes to 2.4 m (the set), or it stays and the giants duck (a gag). Tomas.",
          "- J4's hands: Tomas picks X, Y or Z from the silhouettes; then two cold viewers.",
          "- The rigs face the lens; a body turned away (the backs) is not used yet: eyes carry the direction in v2.",
          "- C1 (Father's line), C2 (Pam's line): Tomas."]
    open(out, "w").write("\n".join(L) + "\n")


# ================================================================================================ blocking v3
# Tomas, 15 Dec, after three audits: a lens per camera (yes), the portrait gag on purpose (align the heads), the lift
# door stays 2.2 m and the giants duck, J4 = Z. WIDE = the old 64°; MED = 48° horizontal (77° vertical, not 96°).
WIDE, MED = R.F, 270.0 / math.tan(math.radians(24.0))
PM = (3.35, 5.2)                             # the portrait's mark: under the frame's centre (y 4.55-5.85)
CAR_DISP = (0.9, -0.05, 2.25)

CAMS3 = {
    "D1": ("street", R.Cam(3.9, -3.6, (0, 1), f=WIDE), "the street door and the intercom (J1)"),
    "A1": ("lobby", R.Cam(3.4, 5.9, (0, -1), f=MED), "lobby → the street door, medium"),
    "A2": ("lobby", R.Cam(3.4, 3.7, (0, 1), f=MED), "lobby → the lift, medium"),
    "A3": ("lobby", R.Cam(3.55, 5.9, (0, 1), f=MED), "the lift doors, close two-shot over Sofía's shoulder"),
    "A4": ("lobby", R.Cam(3.95, 5.5, (0, 1), f=MED), "the call button and the display (J3)"),
    "A5": ("lobby", R.Cam(6.0, 6.4, (-0.55, -0.835), f=WIDE), "three-quarter: the lobby from its lift corner"),
    "B1": ("car", R.Cam(0.9, -1.7, (0, 1), f=MED), "the car, its back wall (two-shot)"),
    "B2": ("car", R.Cam(0.3, 0.45, (0, -1), eye=1.3, f=WIDE), "insert: the panel, button 6 (J4)"),
    "B3": ("car", R.Cam(0.9, -0.55, (0, 1), f=MED), "the car, closer: the faces"),
    "B4": ("car", R.Cam(0.75, 1.6, (0, -1), eye=1.5, f=WIDE), "J4 insert v2: over Sofía's back to the panel (the "
                                                               "Gemini work frame's camera)"),
    "C1": ("landing", R.Cam(3.95, 2.9, (-1, 0), f=MED), "landing → the lift (J5, both arrivals)"),
    "C2": ("landing", R.Cam(0.05, PM[1], (1, 0), f=MED), "landing → Don's portrait and the office doors (J5)"),
}

SHOTS3 = [
    dict(id="1.1", cam="D1", t=1.5, street_open=True, leaf=150, patch_v4="hands_1_1_final.png",
         who=[("sofia", (4.85, -0.14), (4.9, 0.0, 1.2)), ("guard", (3.6, -1.2), (4.9, -0.4, 1.2)),
              ("father", (3.2, -1.6), (3.5, 3.0, 1.6))],
         gag="J1", what="0:00 her finger on the intercom; 0:01 the guard flings the glass leaf open for Father and "
                         "pins her behind it. Father walks in, eyes front", door="street: right leaf shut → 150° open"),
    dict(id="1.2", cam="A1", t=1.6, street_open=True,
         who=[("guard", (4.9, 1.2), (1.0, 4.0, 1.6)), ("father", (3.75, 2.5), (3.5, 8.0, 1.6)),
              ("sofia", (2.8, -0.6), (3.75, 2.5, 1.6)), ("guard_f", (2.35, 1.4), (3.4, 8.0, 1.6))],
         what="Father strides in toward the lift; the guard ahead sweeps the empty lobby as if it were a bank vault; "
              "Sofía still behind the glass", door="street: open"),
    dict(id="1.3", cam="A2", t=2.0, open=1.0,
         who=[("guard_f", (3.05, 8.85), (3.5, 9.6, 1.6), 0.96), ("guard", (3.75, 8.05), (3.8, 9.0, 1.6), 0.92),
              ("father", (2.7, 7.0), DISP), ("sofia", (4.05, 6.3), (2.7, 7.0, 1.7))],
         gag="J2 set-up", what="The guards duck under the 2.2 m door into the car and fill it; Father waits, eyes on "
                               "the display; Sofía right behind him", door="lift: open"),
    dict(id="1.4a", cam="A2", t=2.0, open=0.3, doors_hide=True,      # guards 3.12/3.9 -> 2.98/4.04 (16 Dec, ledger 124:
         who=[("guard", (2.98, 8.75), "cam", 0.96), ("guard_f", (4.04, 8.75), "cam", 0.96),  # their hands read as on his shoulders)
              ("father", (3.5, 8.08), "cam"), ("sofia", (4.15, 7.0), (3.5, 8.08, 1.7))],
         gag="J2", what="Father squeezes onto the sill; the doors close, hit a guard's shoulder, bounce open. Nobody "
                         "moves: three faces to the lens", door="lift: 1 → 0.3 (the shoulder) → 1"),
    dict(id="1.4b", cam="A3", t=2.5, open=0.55, doors_hide=True,
         who=[("guard", (2.98, 8.75), "cam", 0.96), ("guard_f", (4.04, 8.75), "cam", 0.96),
              ("father", (3.5, 8.08), (4.6, 6.8, 1.6))],
         gag="J2", what="Closer on Father between the guards: he turns his eyes to Sofía (off, right). [C1, Tomas] … \"See you soon.\" "
                         "The doors close on his face", door="lift: 1 → 0 on the line"),
    dict(id="1.5", cam="A4", t=2.0, open=0.0, lit=5, patch_v4="hands_1_5_final.png",
         who=[("sofia", (3.85, 7.35), DISP)],
         gag="J3", what="Alone: she jabs the call button: click, click, CLICK (the third held a beat longer), her "
                         "professional smile on (`tight`); the display climbs, stalls on 5, and only after the third "
                         "press goes on to 6 (lines v3: the stall, not a reversal: 1.6 arrives on 6)",
         door="lift: shut; display 1 → 5 (stalls) → 6 after the third press"),
    dict(id="1.6", cam="C1", t=1.7, open=1.0,
         who=[("guard", (1.3, 2.05), (2.0, 0.3, 1.6)), ("guard_f", (1.3, 3.75), (2.0, 6.5, 1.6)),
              ("father", (0.45, 2.9), (3.0, 4.5, 1.6))],
         gag="J5 (first)", what="Floor 6: the guards come out first and sweep the landing, one each way, as if under "
                                "fire; Father steps out between them", door="lift: open"),
    dict(id="1.7", cam="C2", t=2.0, layers={"portrait"},
         who=[("father", PM, (4.0, 5.2, 2.3))],
         gag="J5", what="Father stops on the portrait's mark: Don's painted face sits right above his head, two "
                         "bosses stacked. Half a second, unimpressed."),
    dict(id="2.1", cam="A5", t=2.0,
         who=[("client", (3.5, 1.9), (5.3, 3.6, 1.6)), ("sofia", (5.3, 3.6), (3.5, 1.9, 1.9))],
         what="Three-quarter: the Client walks in out of the night; Sofía, waiting, turns to him", door="street: shut"),
    dict(id="2.2", cam="A2", t=1.5, open=1.0,
         who=[("sofia", (3.0, 7.15), (3.95, 7.25, 1.9)), ("client", (3.95, 7.25), (3.0, 7.15, 1.6))],
         what="The lift opens; both step for it at the same moment and stop, eyes on each other", door="lift: open"),
    dict(id="2.3a", cam="B1", t=1.2,
         who=[("sofia", (0.5, 0.95), CAR_DISP), ("client", (1.3, 1.25), CAR_DISP)],
         what="In the car (she a step ahead: 2.02 m of them for 1.8): the awkward silence, both watching the display"),
    dict(id="2.3b", cam="B4", t=1.5, who=[], lit_floor=6, patch="j4_final_v2.png",
         gag="J4", what="Insert over her back: her arm from her shoulder, his green sleeve from the right: they meet on 6. 0.7 s of nobody "
                         "withdrawing, then both pull back at once"),
    dict(id="2.3c", cam="B3", t=2.2, lit_floor=3,
         who=[("sofia", (0.5, 0.95), (0.24, 0.0, 1.5)), ("client", (1.3, 1.25), (0.5, 0.95, 1.6))],
         gag="J4", what="Closer: he gives the smallest nod. CLIENT: \"After you.\" SOFÍA: \"I know.\" She presses on "
                         "the word, without breaking his look (lines v3)"),
    dict(id="2.4", cam="C1", t=2.8, open=1.0,
         who=[("sofia", (0.32, 2.5), (0.42, 3.4, 1.9)), ("client", (0.42, 3.4), (0.32, 2.5, 1.6), 0.97)],
         gag="J5 (second)", what="The same camera as 1.6: no sweep, no formation; both step out at once and jam the "
                                 "1.1 m doorway (the Client ducks too); both stop, both make room, both step again and jam "
                                 "again. CLIENT: \"After you.\" SOFÍA: \"I know.\" (the rule of three: now neither "
                                 "yields; lines v3)", door="lift: open"),
    dict(id="2.5", cam="C2", t=2.0, layers={"portrait"},
         who=[("client", PM, (4.0, 5.2, 2.3)), ("sofia", (3.0, 6.15), OFFICE)],
         gag="J5", what="The Client stops on the same mark, and he is tall enough to cover Don's painted face "
                         "entirely: a new head on the old boss (season 2). He tilts his head. Hold"),
]
AXIS_PAIRS = {"1": ("sofia", "father"), "2": ("sofia", "client")}


def _who3(p):
    w, xy, tgt = p[0], p[1], p[2]
    duck = p[3] if len(p) > 3 else 1.0
    return w, xy, tgt, duck


def shot3_fn(sh):
    place, cam, _ = CAMS3[sh["cam"]]
    kw = {}
    if place in ("lobby", "landing"):
        kw["open_frac"] = sh.get("open", 0.0)
    if place == "car":
        kw["back"] = cam.dy > 0
        if sh.get("lit_floor"):
            kw["lit_floor"] = sh["lit_floor"]

    def fn(c):
        R.LAYERS.clear(); R.LAYERS.update(sh.get("layers", ()))
        R.STREET_OPEN[0] = bool(sh.get("street_open"))
        R.LIFT_LIT[0] = sh.get("lit")
        ST.SMALL_SHADOW[0] = True
        PLACE_FN[place](c, cam, **kw)
        ppl = sorted((_who3(p) for p in sh["who"]), key=lambda p: -cam.depth((p[1][0], p[1][1], 0)))
        leaf_done = not (sh.get("street_open") and place == "street")
        for w, (x, y), tgt, duck in ppl:
            if not leaf_done and cam.depth((x, y, 0)) < cam.depth((4.0, -0.45, 0)):
                R.street_leaf(c, cam, sh.get("leaf", 95)); leaf_done = True
            if cam.depth((x, y, 0)) < 0.6:
                continue
            gap = max(0.001, sh.get("open", 1.0)) if sh.get("doors_hide") else 1.0
            ST.stand(c, cam, w, x, y, clip=beyond(place, cam, x, y, gap), look=look_at(cam, x, y, w, tgt), duck=duck)
        if not leaf_done:
            R.street_leaf(c, cam, sh.get("leaf", 95))
        if sh.get("hands_z"):
            _j4_z(c, cam)
        R.LAYERS.clear(); R.STREET_OPEN[0] = False; R.LIFT_LIT[0] = None; ST.SMALL_SHADOW[0] = False
    return fn


def _j4_z(c, cam):
    """J4 = Z (Tomas): her hand from the bottom edge, his from the right, the pads meeting on button 6
    (canon tap_insert v10 for each; the row's own shape, only placed)."""
    import kit
    import canon_hands as chh
    X, Y = cam.scr(BTN6)
    v = cam.depth(BTN6)
    ws, wc = 0.085 * cam.f / v, 0.105 * cam.f / v
    k = kit.Ctx(c, 0)
    chh.tap_insert(k, X - 0.08 * ws, Y, "bottom", ws, (0.93, 0.76, 0.65), (0.10, 0.13, 0.22), -1)
    chh.tap_insert(k, X + 0.20 * wc, Y - 0.045 * wc, "right", wc, (0.85, 0.66, 0.52), (0.32, 0.45, 0.24), 1)


def axis_check():
    """consecutive shots of one scene: does the pair keep its screen order? (the 180° line)"""
    out, prev = [], {}
    for sh in SHOTS3:
        sc = sh["id"][0]
        a, b = AXIS_PAIRS[sc]
        _, cam, _ = CAMS3[sh["cam"]]
        pos = {p[0]: p[1] for p in sh["who"]}
        if a in pos and b in pos:
            xa = cam.scr((pos[a][0], pos[a][1], 1.5))[0]; xb = cam.scr((pos[b][0], pos[b][1], 1.5))[0]
            order = "left" if xa < xb else "right"
            if sc in prev and prev[sc][1] != order:
                out.append(f"{sh['id']}: {a} on the {order} of {b}, was {prev[sc][1]} in {prev[sc][0]} (crosses the line)")
            prev[sc] = (sh["id"], order)
    return out


def audit3(sh):
    place, cam, _ = CAMS3[sh["cam"]]
    rows, heads = [], []
    for p in sh["who"]:
        w, (x, y), _, duck = _who3(p)
        v = cam.depth((x, y, 0))
        if v < 0.6:
            continue
        X, Yf = cam.scr((x, y, 0)); Xh, Yh = cam.scr((x, y, ST.TALL_M[w] * 0.84 * duck))
        r = 0.16 * cam.f / v
        half = ST.WIDE_M[w] / 2 * cam.f / v
        heads.append((w, v, Xh, Yh, r, (X - half, cam.scr((x, y, ST.TALL_M[w] * duck))[1], X + half, Yf)))
    for w, v, Xh, Yh, r, _ in heads:
        cover = 0.0
        for w2, v2, _, _, _, (x0, y0, x1, y1) in heads:
            if v2 < v - 0.05:
                ox = max(0.0, min(Xh + r, x1) - max(Xh - r, x0)); oy = max(0.0, min(Yh + r, y1) - max(Yh - r, y0))
                cover = max(cover, ox * oy / (4 * r * r))
        size = ST.TALL_M[w] * cam.f / v / 960
        tag = []
        if cover > 0.35:
            tag.append(f"FACE {int(cover * 100)}% HIDDEN")
        if Yh - r < 96:
            tag.append("face under the title bar")
        if Yh > 720 or (Xh > 470 and 380 < Yh < 860):
            tag.append("face in a dead zone")
        if Xh < 0 or Xh > 540:
            tag.append("face out of frame")
        rows.append(f"{w.replace('_f', '')} {int(size * 100)}%" + (" · " + ", ".join(tag) if tag else ""))
    if sh.get("open") is not None and place == "lobby":
        for p in sh["who"]:
            w, (x, y), _, duck = _who3(p)
            if y > R.LOB["y1"] - 0.1 and ST.TALL_M[w] * duck > 2.2:
                rows.append(f"{w.replace('_f', '')} {ST.TALL_M[w] * duck:.2f} m under a 2.2 m door: DUCK MORE")
    return rows


def plan_tiles(out):
    """one small top-down plan per shot: the camera and its real field, everyone with a facing arrow, a path from
    where they stood in the shot before (same place), and the action axis (the pair, dashed green)."""
    global PX
    old_px = PX
    last = {}
    tiles = []
    for sh in SHOTS3:
        place, cam, cdesc = CAMS3[sh["cam"]]
        pl = "lobby" if place == "street" else place
        PX = {"lobby": 24.0, "car": 80.0, "landing": 36.0}[pl]
        s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 270, 330)
        c = cairo.Context(s_)
        c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
        o = {"lobby": (60, 262), "car": (90, 220), "landing": (110, 300)}[pl]
        P = _plan_place(c, *o, pl, "")
        _cam_icon(c, P, cam, sh["cam"])
        pos = {}
        for p in sh["who"]:
            w, (x, y), tgt, _ = _who3(p)
            key = (pl, w)
            X, Y = P(x, y)
            if key in last and last[key] != (x, y):
                X0, Y0 = P(*last[key])
                c.set_source_rgba(*COLS[w], 0.55); c.set_line_width(2.0); c.set_dash([5, 3])
                c.move_to(X0, Y0); c.line_to(X, Y); c.stroke(); c.set_dash([])
            if tgt not in ("cam", None):
                tx, ty = P(tgt[0], tgt[1]); d = math.hypot(tx - X, ty - Y) or 1
            else:
                tx, ty = P(cam.x, cam.y); d = math.hypot(tx - X, ty - Y) or 1
            L = 22.0
            c.set_source_rgb(*COLS[w]); c.set_line_width(2.0)
            ax, ay = X + (tx - X) / d * L, Y + (ty - Y) / d * L
            c.move_to(X, Y); c.line_to(ax, ay); c.stroke()
            _person(c, P, w, x, y, "")
            last[key] = (x, y); pos[w] = (X, Y)
        a, b = AXIS_PAIRS[sh["id"][0]]
        if a in pos and b in pos:
            (x1, y1), (x2, y2) = pos[a], pos[b]
            dx, dy = x2 - x1, y2 - y1
            c.set_source_rgba(0.15, 0.55, 0.25, 0.9); c.set_line_width(1.5); c.set_dash([3, 3])
            c.move_to(x1 - dx * 1.5, y1 - dy * 1.5); c.line_to(x2 + dx * 1.5, y2 + dy * 1.5); c.stroke(); c.set_dash([])
        c.set_source_rgb(*R.INK); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(13)
        c.move_to(8, 18); c.show_text(f"{sh['id']}  {sh['cam']}  {int(round(2 * math.degrees(math.atan(270 / cam.f))))}°")
        c.set_font_size(10); c.move_to(8, 322); c.show_text(sh.get("gag", ""))
        tiles.append(s_)
    PX = old_px
    cols = 5
    rows_ = (len(tiles) + cols - 1) // cols
    sh_ = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * 280 + 10, rows_ * 340 + 50)
    c = cairo.Context(sh_); c.set_source_rgb(0.92, 0.91, 0.88); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(15); c.set_source_rgb(*R.INK)
    c.move_to(10, 24); c.show_text("Blocking v3, one plan per shot: camera (red, its real field), facing (short line), "
                                   "path from the shot before (dashed), the action axis (green)")
    for i, t in enumerate(tiles):
        c.set_source_surface(t, 10 + (i % cols) * 280, 40 + (i // cols) * 340); c.paint()
    sh_.write_to_png(out)


def board3(out, title="blocking v3"):
    tiles, t0, rows = [], 0.0, []
    for sh in SHOTS3:
        place = CAMS3[sh["cam"]][0]
        pfile = sh.get("patch") or (sh.get("patch_v4") if ST.CANON_PEOPLE[0] else None)
        if pfile:
            # the Gemini-painted frame (Tomas's pick, patched on our work frame by bld_j4_patch_tool.py)
            from PIL import Image
            im = Image.open(os.path.join(HERE, "..", "coming-to-the-meeting", "gemini", pfile)).convert("RGB")
            im = im.resize((540, 960), Image.LANCZOS)
            a = np.dstack([np.asarray(im)[..., ::-1], np.full((960, 540), 255, np.uint8)]).copy()
            s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
            np.ndarray((960, s_.get_stride() // 4, 4), np.uint8, s_.get_data())[:, :540] = a
            s_.mark_dirty()
        else:
            s_ = R.render(shot3_fn(sh), MOOD[place])
        c = cairo.Context(s_)
        c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(0, 0, 540, 40); c.fill()
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(20); c.set_source_rgb(1, 1, 1)
        c.move_to(12, 28); c.show_text(f"{sh['id']}  {sh['cam']}  {t0:.1f}-{t0 + sh['t']:.1f} s  {sh.get('gag', '')}")
        tiles.append((f"{sh['id']} {sh['cam']} {sh.get('gag', '')}", s_))
        rows.append((sh, t0, audit3(sh)))
        t0 += sh["t"]
    R._sheet(tiles, f"Coming to the Meeting: {title}, the building ({t0:.1f} s)", out, cols=5)
    return t0, rows, tiles


def compare23(out, tiles3):
    v2 = {sh["id"]: R.render(shot2_fn(sh), MOOD[CAMS2[sh["cam"]][0]]) for sh in SHOTS2}
    pairs = [(label.split(" ")[0], v2.get(label.split(" ")[0]), s3) for label, s3 in tiles3]
    cols, tw, th, pad, lab = 5, 135, 240, 8, 18
    rows_ = (len(pairs) + cols - 1) // cols
    sh_ = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (2 * tw + 3 * pad), rows_ * (th + lab + pad) + 40)
    c = cairo.Context(sh_); c.set_source_rgb(0.95, 0.94, 0.91); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(14); c.set_source_rgb(*R.INK)
    c.move_to(8, 22); c.show_text("v2 (left) / v3 (right)")
    for i, (sid, s2, s3) in enumerate(pairs):
        x = 8 + (i % cols) * (2 * tw + 3 * pad); y = 34 + (i // cols) * (th + lab + pad)
        c.set_source_rgb(*R.INK); c.set_font_size(12); c.move_to(x, y + 13); c.show_text(sid)
        for j, s_ in enumerate((s2, s3)):
            if s_ is None:
                continue
            c.save(); c.translate(x + j * (tw + pad), y + lab); c.scale(0.25, 0.25)
            c.set_source_surface(s_, 0, 0); c.paint(); c.restore()
    sh_.write_to_png(out)


def table3(out, total, rows, axis):
    L = ["# Coming to the Meeting: blocking v3 (the building)", "",
         "Written by `src/bld_blocking.py` (SHOTS3) with the board, the per-shot plans and the v2/v3 comparison "
         "(`../series/bld_blocking_v3_*.png`). Change the data, not this file.", "",
         f"Total **{total:.1f} s**. Tomas's picks after three audits (15 Dec): a lens per camera; the portrait gag "
         "on purpose (the heads aligned under Don's painted face); the lift door stays 2.2 m, the giants duck; J4 = Z.",
         "", "## Lenses", "",
         f"- WIDE: 64° horizontal (F {WIDE:.0f} px on 540): the street, the three-quarter lobby, the panel insert.",
         f"- MED: 48° horizontal (F {MED:.0f} px), 77° vertical: every medium and close shot. (v2's one lens was 96° "
         "vertical in 9:16: the empty ceiling and floor the audits saw.)", "",
         "## Shots", "", "| Shot | Cam | Lens | Time | Gag | Who (mark → eye target) | Doors | What happens |",
         "|---|---|---|---|---|---|---|---|"]
    for sh, t0, _ in rows:
        _, cam, _ = CAMS3[sh["cam"]]
        who = "; ".join(f"{_who3(p)[0].replace('_f', '')} ({_who3(p)[1][0]:.2f}, {_who3(p)[1][1]:.2f})" +
                        (f" ducks {_who3(p)[3]:.2f}" if _who3(p)[3] != 1.0 else "") + " → " +
                        ("lens" if _who3(p)[2] == "cam" else "({:.1f}, {:.1f}, {:.1f})".format(*_who3(p)[2]))
                        for p in sh["who"])
        lens = f"{int(round(2 * math.degrees(math.atan(270 / cam.f))))}°"
        L.append(f"| {sh['id']} | {sh['cam']} | {lens} | {t0:.1f}-{t0 + sh['t']:.1f} s | {sh.get('gag', '')} | {who} | "
                 f"{sh.get('door', '—')} | {sh['what']} |")
    L += ["", "## Cameras", "", "| Cam | Place | Position, direction | What it sees |", "|---|---|---|---|"]
    for k, (place, cam, d) in CAMS3.items():
        L.append(f"| {k} | {place} | ({cam.x:.2f}, {cam.y:.2f}), eye {cam.eye:.2f} m, toward ({cam.dx:.2f}, "
                 f"{cam.dy:.2f}) | {d} |")
    L += ["", "## Audits", "", "**Faces (hidden, size, the G3 zones), from the projection:**", ""]
    for sh, _, a in rows:
        L.append(f"- **{sh['id']}**: " + ("; ".join(a) if a else "no people"))
    L += ["", "**The action axis (who stays on which side, consecutive shots of a scene):**", ""]
    L += [f"- {r}" for r in axis] if axis else ["- no crossing: Sofía keeps her side of Father (scene 1) and of the "
                                                 "Client (scene 2) in every cut"]
    L += ["", "## Hand jobs", "",
          "| Shot | Who | Job | Canon row |", "|---|---|---|---|",
          "| 1.1 | Sofía, the intercom | finger on the button | `point`, level |",
          "| 1.1 | the guard, the door leaf | pulls the bar | `handle_grip` |",
          "| 1.5 | Sofía, the call button | jabs, repeated | `point`, level |",
          "| 2.3b | Sofía (from below) + the Client (from the right) on 6 | J4 = Z | `tap_insert` v10, each (placed, "
          "not reshaped: the row is a canon file; a shorter finger would be a canon change in uptimez) |",
          "", "Every other hand: the rig's own `quiet`. Drawn on the board only in 2.3b (the insert); the others are "
          "posed when the shots are built.", "",
          "## What the set measured", ""] + [f"- {r.strip()}" for r in ST.measure()]
    L += ["", "## Open", "", "- C1 (Father's line), C2 (Pam's line): Tomas.",
          "- The bodies face the lens; direction is carried by the eyes (no canon side views for everyone).",
          "- Motion: the door bounce, the J4 freeze (0.7 s), the ducking and the timing are judged in the animatic, "
          "not on stills."]
    open(out, "w").write("\n".join(L) + "\n")


def main():
    series = os.path.join(HERE, "..", "series")
    total = board(os.path.join(series, "bld_blocking_v1_board.png"))
    plans(os.path.join(series, "bld_blocking_v1_plans.png"))
    table(os.path.join(HERE, "..", "coming-to-the-meeting", "coming-to-the-meeting-blocking-v1.md"), total)
    print(f"total {total:.1f} s")
    t2, rows, tiles2 = board2(os.path.join(series, "bld_blocking_v2_board.png"))
    plans2(os.path.join(series, "bld_blocking_v2_plans.png"))
    compare(os.path.join(series, "bld_blocking_v2_compare.png"), tiles2)
    j4_silhouettes(os.path.join(series, "bld_blocking_v2_j4_silhouettes.png"))
    table2(os.path.join(HERE, "..", "coming-to-the-meeting", "coming-to-the-meeting-blocking-v2.md"), t2, rows)
    print(f"v2 total {t2:.1f} s")
    t3, rows3, tiles3 = board3(os.path.join(series, "bld_blocking_v3_board.png"))
    plan_tiles(os.path.join(series, "bld_blocking_v3_plans.png"))
    compare23(os.path.join(series, "bld_blocking_v3_compare.png"), tiles3)
    ax = axis_check()
    table3(os.path.join(HERE, "..", "coming-to-the-meeting", "coming-to-the-meeting-blocking-v3.md"), t3, rows3, ax)
    print(f"v3 total {t3:.1f} s")
    ST.CANON_PEOPLE[0] = True; ST.CLIENT_POSE[0] = "stand"; ST.SOFIA_TABLET[0] = "none"
    board3(os.path.join(series, "bld_blocking_v4_board.png"), title="blocking v4 (v3 + the canon's hands at rest)")
    ST.SOFIA_POSE[0] = "stand"; ST.SOFIA_INVITE[0] = True
    board3(os.path.join(series, "bld_blocking_v5_board.png"), title="blocking v5 (continuity: the invitation, the "
                                                                    "second guard, the doors' layer)")
    print("CONTINUITY v5", continuity_report(os.path.join(HERE, "..", "coming-to-the-meeting",
                                                            "coming-to-the-meeting-continuity-v2.md")))
    ST.SOFIA_POSE[0] = "hold"; ST.SOFIA_INVITE[0] = False
    ST.CANON_PEOPLE[0] = False; ST.CLIENT_POSE[0] = "arrive"; ST.SOFIA_TABLET[0] = "auto"
    for sh, _, a in rows3:
        print("V3", sh["id"], "; ".join(a))
    print("AXIS", ax)
    for sh, _, a in rows:
        print(sh["id"], "; ".join(a))




# ============================================================================== J4 insert v2: Sofía's back (15 Dec)
# Tomas: "Sofía's arm at the button is too long; make her back pressing it so she reaches; the Client we know by his
# green sleeve." The rules' close-up row: mid-frame the owner is in the shot (from behind is fine), arms from the
# shoulders, both elbows in frame. Sofía's colours sampled from her rig (sofia_da at s 1.6).
SOF_HAIR, SOF_HAIR_D = (0.98, 0.87, 0.56), (0.86, 0.72, 0.40)
SOF_JACKET, SOF_JACKET_D, SOF_SKIN = (0.30, 0.31, 0.35), (0.22, 0.23, 0.27), (0.87, 0.67, 0.52)
GOLD = (0.85, 0.64, 0.22)
CLIENT_SKIN, CLIENT_CUFF = (0.85, 0.66, 0.52), (0.32, 0.45, 0.24)
SOF_AT = (0.6, 0.45)                          # where she stands in the car, her back to us, facing the doors (-y)


def _poly(c, pts, col, lw=2.2):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*R.INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()


def _limb(c, a, b, wa, wb, col):
    """a tapered limb segment from a to b, half widths wa, wb (screen px), with round ends."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n, dx / n
    _poly(c, [(a[0] + nx * wa, a[1] + ny * wa), (b[0] + nx * wb, b[1] + ny * wb),
              (b[0] - nx * wb, b[1] - ny * wb), (a[0] - nx * wa, a[1] - ny * wa)], col)
    for p, w in ((a, wa), (b, wb)):
        c.new_path(); c.arc(p[0], p[1], w, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()


def sofia_back_press(c, cam, at=SOF_AT, reach=BTN6):
    """Sofía from behind, her right arm to the button (her right is the camera's right: she faces -y)."""
    import hands_v10_insert as h10
    x0, y0 = at
    P = lambda x, y, z: cam.scr((x, y, z))
    v = cam.depth((x0, y0, 1.4)); k = cam.f / v
    # the jacket's back: shoulders at 1.42 m, down past the frame
    shl, shr = P(x0 + 0.19, y0, 1.42), P(x0 - 0.19, y0, 1.42)
    hipl, hipr = P(x0 + 0.17, y0, 0.70), P(x0 - 0.17, y0, 0.70)
    # her left arm hangs (screen left), the elbow in frame
    el_l = P(x0 + 0.24, y0 + 0.02, 1.12); wr_l = P(x0 + 0.25, y0 - 0.02, 0.86)
    _limb(c, shl, el_l, 0.055 * k, 0.047 * k, SOF_JACKET)
    _limb(c, el_l, wr_l, 0.038 * k, 0.03 * k, SOF_SKIN)
    _poly(c, [shl, (shl[0] + 0.03 * k, shl[1] - 0.04 * k), (shr[0] - 0.03 * k, shr[1] - 0.04 * k), shr, hipr, hipl],
          SOF_JACKET)
    c.set_source_rgb(*SOF_JACKET_D); c.set_line_width(max(1.5, 0.012 * k))                     # the back seam
    mid_top, mid_bot = P(x0, y0, 1.40), P(x0, y0, 0.72)
    c.move_to(*mid_top); c.line_to(*mid_bot); c.stroke()
    # the neck and the head from behind: all hair, the high ponytail falling to her left (screen left)
    nk = P(x0, y0, 1.47); hd = P(x0, y0, 1.6); hr = 0.105 * cam.f / cam.depth((x0, y0, 1.6))
    _poly(c, [(nk[0] - 0.045 * k, nk[1] + 0.03 * k), (nk[0] + 0.045 * k, nk[1] + 0.03 * k),
              (nk[0] + 0.04 * k, nk[1] - 0.08 * k), (nk[0] - 0.04 * k, nk[1] - 0.08 * k)], SOF_SKIN)
    for sx in (-1, 1):                                                       # the gold hoops' outer edges
        c.new_path(); c.arc(hd[0] + sx * hr * 1.02, hd[1] + hr * 0.55, hr * 0.28, 0, 2 * math.pi)
        c.set_source_rgb(*R.INK); c.set_line_width(max(3, hr * 0.12)); c.stroke()
        c.new_path(); c.arc(hd[0] + sx * hr * 1.02, hd[1] + hr * 0.55, hr * 0.28, 0, 2 * math.pi)
        c.set_source_rgb(*GOLD); c.set_line_width(max(2, hr * 0.08)); c.stroke()
    c.new_path(); c.arc(hd[0], hd[1], hr, 0, 2 * math.pi)
    c.set_source_rgb(*SOF_HAIR); c.fill_preserve(); c.set_source_rgb(*R.INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgba(*SOF_HAIR_D, 0.9); c.set_line_width(max(1.2, hr * 0.04))                  # combed back
    for t in (-0.55, -0.2, 0.2, 0.55):
        c.move_to(hd[0] + t * hr, hd[1] - hr * 0.9); c.curve_to(hd[0] + t * hr * 1.1, hd[1], hd[0] + t * hr * 0.6,
                                                                 hd[1] + hr * 0.6, hd[0], hd[1] - hr * 0.55)
    c.stroke()
    tie = (hd[0], hd[1] - hr * 0.55)
    pony = [(tie[0] - hr * 0.18, tie[1]), (tie[0] - hr * 0.55, tie[1] + hr * 0.6), (tie[0] - hr * 0.95, tie[1] + hr * 1.9),
            (tie[0] - hr * 0.75, tie[1] + hr * 2.3), (tie[0] - hr * 0.35, tie[1] + hr * 1.5), (tie[0] + hr * 0.12, tie[1] + hr * 0.2)]
    _poly(c, pony, SOF_HAIR)
    c.new_path(); c.arc(tie[0], tie[1], hr * 0.16, 0, 2 * math.pi); c.set_source_rgb(*GOLD); c.fill_preserve()
    c.set_source_rgb(*R.INK); c.set_line_width(1.6); c.stroke()
    # her right arm: two bones of fixed length from the shoulder to the pad on 6 (canon_hands.arm_ik)
    import canon_hands as chh
    vb = cam.depth(reach); kb = cam.f / vb
    w = 0.095 * kb
    X6, Y6 = cam.scr(reach)
    dirx, diry = X6 - shr[0], Y6 - shr[1]
    n = math.hypot(dirx, diry) or 1
    d = (dirx / n, diry / n)
    hx, hy = h10.tap_hand_point(X6, Y6, d, w, 1)
    km = (k + kb) / 2
    elbow, hand = chh.arm_ik(shr, (hx - d[0] * 0.55 * w, hy - d[1] * 0.55 * w), 0.30 * km, 0.27 * km, "low", 1)
    _limb(c, shr, elbow, 0.055 * k, 0.046 * km, SOF_JACKET)
    _limb(c, elbow, hand, 0.034 * km, 0.026 * kb, SOF_SKIN)
    h10.tap_draw(kit_ctx(c), hx, hy, w, SOF_SKIN, d, 1)
    return dict(shoulder=shr, elbow=elbow, wrist=hand, pad=(X6, Y6), w=w,
                inner=chh.inner_angle(shr, elbow, hand), reached=math.hypot(hand[0] - hx + d[0] * 0.55 * w,
                                                                           hand[1] - hy + d[1] * 0.55 * w) < 2)


def kit_ctx(c):
    import kit
    return kit.Ctx(c, 0)


def client_sleeve_press(c, cam, reach=BTN6):
    """the Client: only his green sleeve and hand, from the right edge, the pad meeting hers on 6 (J4 = Z)."""
    import canon_hands as chh
    X, Y = cam.scr(reach)
    w = 0.11 * cam.f / cam.depth(reach)
    chh.tap_insert(kit_ctx(c), X + 0.22 * w, Y - 0.06 * w, "right", w, CLIENT_SKIN, CLIENT_CUFF, 1)


J4_CAMS = {"A": R.Cam(0.78, 1.25, (0, -1), eye=1.55, f=MED), "B": R.Cam(0.75, 1.6, (0, -1), eye=1.5, f=WIDE)}


def j4_back_sheet(out):
    tiles, info = [], []
    for name, cam in J4_CAMS.items():
        def fn(c, cam=cam):
            R.car(c, cam, lit_floor=6)
            m = sofia_back_press(c, cam)
            client_sleeve_press(c, cam)
            info.append((name, m))
        s_ = R.render(fn, R.CAR_M)
        s_.write_to_png(out.replace(".png", f"_{name}.png"))
        tiles.append((f"J4 {name}: " + ("medium lens, over her shoulder" if name == "A" else "wide, both elbows"), s_))
    R._sheet(tiles, "J4 insert v2: Sofía's back presses 6 (arm from her shoulder), the Client = the green sleeve",
             out, cols=2)
    return info


def gemini_kits():
    """work frames at 1080 for the shots whose working hands are painted by Gemini (the J4 method): 1.1 and 1.5."""
    import kit
    out = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    ST.CANON_PEOPLE[0] = True; ST.CLIENT_POSE[0] = "stand"; ST.SOFIA_TABLET[0] = "none"
    try:
        for sid in ("1.1", "1.5"):
            sh = [x for x in SHOTS3 if x["id"] == sid][0]
            place = CAMS3[sh["cam"]][0]
            s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s_); c.scale(2, 2)
            c.set_source_rgb(*R.C["sky"]); c.paint()
            shot3_fn(sh)(c)
            R.mood(c, *MOOD[place]); kit.grain(R._K(c), 0.06)
            s_.write_to_png(os.path.join(out, f"hands_{sid.replace('.', '_')}_work.png"))
    finally:
        ST.CANON_PEOPLE[0] = False; ST.CLIENT_POSE[0] = "arrive"; ST.SOFIA_TABLET[0] = "auto"


# ============================================================================ continuity and props (15 Dec)
# Tomas: "sutikrink consistency ir rekvizitus". Read from the data, not from looking: who is in which shot, what each
# carries and how, the doors and displays from shot to shot. The Gemini patches are counted as what they painted.
PATCHED = {   # what Tomas's Gemini paints show (looked at, 15 Dec)
    "1.1": {"sofia": {"invitation": "her right hand, at the hip", "bracelet": "her right wrist (moved there, "
                                                                             "bld_hands_patch_tool.fix_1_1_bracelet)",
                      "nails": "red"},
            "guard": {"hand": "handle on the leaf's bar"}},
    "1.5": {"sofia": {"invitation": "her right hand, at the hip", "bracelet": "her right wrist (the invitation hand)",
                      "nails": "red"}},
    "2.3b": {"sofia": {"invitation": "not seen (in front of her, from behind)", "bracelet": "her right wrist (pressing)",
                       "nails": "red"}},
}
RIG_PROPS = {"father": {"ring": "the rig's red ring in his left hand"}}


def continuity():
    rows, issues = [], []
    shots = SHOTS3
    ids = [sh["id"] for sh in shots]
    cast = {sh["id"]: {p[0].replace("_f", "2") for p in sh["who"]} for sh in shots}
    # 1 who must be there
    must = {"1.1": {"sofia", "father", "guard"}, "1.2": {"father", "guard", "guard2", "sofia"},
            "1.3": {"father", "guard", "guard2", "sofia"}, "1.4a": {"father", "guard", "guard2", "sofia"},
            "1.4b": {"father", "guard", "guard2"}, "1.5": {"sofia"}, "1.6": {"father", "guard", "guard2"},
            "1.7": {"father"}, "2.1": {"sofia", "client"}, "2.2": {"sofia", "client"},
            "2.3a": {"sofia", "client"}, "2.3c": {"sofia", "client"}, "2.4": {"sofia", "client"},
            "2.5": {"sofia", "client"}}
    for sid, need in must.items():
        have = set(cast[sid]) | ({"sofia", "client"} if sid == "2.3b" else set())
        miss = need - have
        if miss:
            issues.append((sid, "cast", f"missing: {', '.join(sorted(miss))}"))
    off = {"1.1": "the second guard still at the car (off left); he comes in behind Father in 1.2",
           "1.4b": "Sofía off right (Father looks to her)", "1.7": "the guards gone ahead to the office doors (off)"}
    # 2 Sofía's invitation, bracelet, nails, in every shot she is in
    for sh in shots:
        sid = sh["id"]
        if "sofia" in cast[sid] or sid == "2.3b":
            p = PATCHED.get(sid, {}).get("sofia")
            if p is None and ST.SOFIA_INVITE[0]:
                rows.append((sid, "Sofía's invitation", "the one cut-out at her right wrist (from 1.5's paint), "
                                                        "bracelet and red nail in it"))
                continue
            if p is None:
                issues.append((sid, "prop", "Sofía without the invitation (the rig's hands at rest, nothing held)"))
            else:
                if "PRESSING" in p.get("bracelet", ""):
                    issues.append((sid, "prop", "Sofía's bracelet on the wrong wrist (Gemini put it on the pressing "
                                                "hand; the rig and 1.5 wear it on her right)"))
    # 3 the Client carries nothing (v4: pose "stand"); Father's ring
    rows.append(("all", "the Client", "pose \"stand\" from v4: no tube, the left hand in his pocket (heel showing)"))
    rows.append(("all", "Father", RIG_PROPS["father"]["ring"] + " (the rig's own; unchanged in the 1.1 patch)"))
    # 4 doors and displays, per place, in story order
    lobby = [(sid, sh.get("open"), sh.get("lit") or 1) for sid, sh in zip(ids, shots) if CAMS3[sh["cam"]][0] == "lobby"]
    rows.append(("lobby lift", "doors / display", " → ".join(f"{sid}: {'—' if o is None else o} / {l}"
                                                            for sid, o, l in lobby)))
    prev = None
    for sid, o, l in lobby:
        if prev and prev[1] == 0.0 and o == 1.0 and sid.startswith("2"):
            rows.append((sid, "lobby lift", "shut at 1.5, open at 2.2: the car came back down for them (fine; the "
                                            "display shows 1 on arrival)"))
        prev = (sid, o, l)
    land = [(sid, sh.get("open")) for sid, sh in zip(ids, shots) if CAMS3[sh["cam"]][0] == "landing"]
    rows.append(("landing lift", "doors", " → ".join(f"{sid}: {'—' if o is None else o}" for sid, o in land)))
    # 5 the order of floors: Father arrives on 6 (1.6) after the lobby display reaches 6 (1.5)
    i15, i16 = ids.index("1.5"), ids.index("1.6")
    rows.append(("1.5 → 1.6", "floors", "the display climbs to 6 in 1.5, Father arrives on 6 in 1.6: in order"
                 if i15 < i16 else "OUT OF ORDER"))
    # 6 the car's own display during the ride
    car = [(sh["id"], sh.get("lit_floor", 1)) for sh in shots if CAMS3[sh["cam"]][0] == "car"]
    for sid, lf in car:
        if sid in ("2.3a", "2.3c"):
            rows.append((sid, "car display", f"shows {lf}: the car has not left the lobby yet"
                         if lf == 1 else f"shows {lf}"))
    if dict(car).get("2.3c", 1) == 1:
        issues.append(("2.3c", "display", "after 6 is pressed (2.3b) the car still shows 1: show it moving (2, 3 …) "
                                          "or keep 2.3c before the press"))
    # 7 the guards' duck and the doors' layer on the board
    for sh in shots:
        if CAMS3[sh["cam"]][0] in ("lobby", "landing") and sh.get("open") not in (None, 1.0) \
                and not sh.get("doors_hide"):
            if any(p[1][1] > R.LOB["y1"] for p in sh["who"]) and CAMS3[sh["cam"]][0] == "lobby":
                issues.append((sh["id"], "layers", "people in the car are drawn over the closing doors on the board "
                                                   "(the animatic hides them; the board does not)"))
    return rows, issues, off


def continuity_report(out):
    rows, issues, off = continuity()
    L = ["# Coming to the Meeting: continuity and props (v1, 15 Dec)", "",
         "Written by `src/bld_blocking.py` `continuity()` from the shot data (blocking v4) and what Tomas's Gemini "
         "paints show. Change the data, not this file.", "", f"**{len(issues)} faults.**", "",
         "## Faults", "", "| Shot | Kind | Fault |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c} |" for a, b, c in issues]
    L += ["", "## Off on purpose", ""] + [f"- {k}: {v}" for k, v in off.items()]
    L += ["", "## Checked and in order", "", "| Where | What | State |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c} |" for a, b, c in rows]
    open(out, "w").write("\n".join(L) + "\n")
    return issues


if __name__ == "__main__":
    main()
