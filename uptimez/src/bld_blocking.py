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


def beyond(place, cam, x, y):
    """the opening a person beyond a wall is seen through, or None."""
    if place == "lobby" and y > R.LOB["y1"]:
        return R.wall_rect("y", R.LOB["y1"], R.LOB["lift"] - 0.55, R.LOB["lift"] + 0.55, 0, 2.2)
    if place == "lobby" and y < 0 and cam.y > 0:
        return R.wall_rect("y", 0, 2.6, 4.4, 0, 2.5)
    if place == "landing" and x < 0:
        return R.wall_rect("x", 0, R.LAND["lift"] - 0.55, R.LAND["lift"] + 0.55, 0, 2.2)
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
    half = math.atan(270.0 / R.F)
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


def main():
    series = os.path.join(HERE, "..", "series")
    total = board(os.path.join(series, "bld_blocking_v1_board.png"))
    plans(os.path.join(series, "bld_blocking_v1_plans.png"))
    table(os.path.join(HERE, "..", "coming-to-the-meeting", "coming-to-the-meeting-blocking-v1.md"), total)
    print(f"total {total:.1f} s")


if __name__ == "__main__":
    main()
