"""The staging test: the canon's cast on the UptimeZ building's floors (15 Dec, Tomas: "Proceed"; after an outside
audit: "character scale remains untested").

One scale for everyone: Don is 1.75 m; every other rig is drawn at Don's rig scale, so the canon's own sizes beside him
stay. A person stands with his feet on a floor point (metres, the place's own world) and gets the set's contact shadow.
The prequel's beats (Coming to the Meeting) as six frames, and the measurements that decide the staging.

  python3 bld_staging.py   -> ../series/bld_staging_v1_sheet.png and _<n>.png (540 x 960)
"""
import os

import cairo

import canon_enforce as ch
ch.setup()
import kit
import acts_ob
import dh_cast
import sofia_da
import pam_mf
import client_ob
import bld_rooms as R

DON_M, DON_PX1 = 1.75, 355.0       # Don's height in metres; his rig's height in px at s = 1 (measured: feet 650, top 295)
PX_PER_M1 = DON_PX1 / DON_M        # the canon's px per metre at s = 1

DRAW = {
    "don": lambda k, x, y, s: acts_ob.don(k, x, y, s),
    "father": lambda k, x, y, s: dh_cast.father(k, x, y, s),
    "guard": lambda k, x, y, s: dh_cast.guard(k, x, y, s),
    "guard_f": lambda k, x, y, s: dh_cast.guard(k, x, y, s, flip=True, seed=1610),
    "sofia": lambda k, x, y, s: sofia_da.sofia(k, x, y, s),
    "pam": lambda k, x, y, s: pam_mf.pam(k, x, y, s),
    "client": lambda k, x, y, s: client_ob.client(k, x, y, s),
}
WIDE_M = {"don": 0.62, "father": 0.62, "guard": 1.08, "guard_f": 1.08, "sofia": 0.62, "pam": 0.62, "client": 1.0}


def person_shadow(c, cam, x, y):
    """lighter than a prop's: the canon's contact under a foot is a soft brown, not a hole."""
    R.floor_ring_fill(c, cam, x + 0.05, y, 0.36, 0.26, R.SHADE, 0.16)
    R.floor_ring_fill(c, cam, x + 0.02, y, 0.26, 0.18, R.SHADE, 0.18)


def stand(c, cam, who, x, y, clip=None):
    """clip: a world polygon (a doorway) that a person beyond a wall is seen through."""
    v = cam.depth((x, y, 0.0))
    X, Y = cam.scr((x, y, 0.0))
    s = R.F / v / PX_PER_M1
    c.save()
    if clip is not None:
        sp = R._clip(cam, clip)
        c.new_path(); R._path(c, sp); c.clip()
    person_shadow(c, cam, x, y)
    DRAW[who](kit.Ctx(c, 0), X, Y, s)
    c.restore()
    return s


def scene(place, cam, people, **kw):
    def fn(c):
        place(c, cam, **kw)
        for p in sorted(people, key=lambda p: -cam.depth((p[1], p[2], 0))):
            stand(c, cam, *p)
    return fn


C = R.Cam
LIFT_HOLE = R.wall_rect("y", R.LOB["y1"], R.LOB["lift"] - 0.55, R.LOB["lift"] + 0.55, 0, 2.2)
FRAMES = [
    ("1 lobby: the lift is full", R.WARM_M,
     scene(R.lobby, C(3.4, 4.6, (0, 1)), [("guard", 3.12, 8.75, LIFT_HOLE), ("guard_f", 3.9, 8.75, LIFT_HOLE),
                                          ("father", 3.5, 7.6), ("sofia", 2.2, 7.25)], open_frac=1.0)),
    ("2 the car: Sofía and the Client", R.CAR_M,
     scene(R.car, C(0.9, -0.9, (0, 1)), [("sofia", 0.5, 1.0), ("client", 1.32, 1.22)], back=True)),
    ("3 the lift opens on 6", R.COOL_M,
     scene(R.landing, C(3.8, 2.9, (-1, 0)), [("father", 0.45, 2.9), ("guard", 1.3, 2.25)], open_frac=1.0)),
    ("4 landing: Pam at the doors", R.COOL_M,
     scene(R.landing, C(0.6, 3.6, (1, 0)), [("pam", 3.35, 3.0)])),
    ("5 the street door", R.BLUE_M,
     scene(R.entrance, C(3.5, -4.0, (0, 1)), [("sofia", 4.85, -0.5), ("client", 2.35, -1.1)])),
    ("6 lobby: the Client comes in", R.WARM_M,
     scene(R.lobby, C(3.5, 3.8, (0, -1)), [("client", 3.5, 1.3)])),
]


def measure():
    """what the set allows: door clearances and the car's width against who must ride."""
    lift_w, door_h, car_w = 1.1, 2.2, R.CAR["x1"] - R.CAR["x0"]
    rows = [f"lift door {lift_w} m wide, {door_h} m high; car {car_w} x {R.CAR['y1'] - R.CAR['y0']} m"]
    for who in ("guard", "father", "sofia", "client", "pam", "don"):
        rows.append(f"  {who}: {WIDE_M[who]:.2f} m wide -> through the lift door: "
                    f"{'yes' if WIDE_M[who] < lift_w else 'NO'} ({lift_w - WIDE_M[who]:+.2f} m)")
    ride = WIDE_M["guard"] * 2 + WIDE_M["father"]
    rows.append(f"  Father + two guards side by side: {ride:.2f} m in a {car_w} m car -> "
                f"{'fits' if ride <= car_w else 'does NOT fit side by side: one behind, or the car is full'}")
    two = WIDE_M["sofia"] + WIDE_M["client"]
    rows.append(f"  Sofía + the Client: {two:.2f} m in {car_w} m -> {'fits' if two <= car_w else 'tight'}")
    return rows


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series")
    tiles = []
    for i, (label, m, fn) in enumerate(FRAMES):
        s = R.render(fn, m)
        s.write_to_png(os.path.join(out, f"bld_staging_v1_{i + 1}.png"))
        tiles.append((label, s))
    R._sheet(tiles, "Staging test v1: the canon's cast on the building (Don 1.75 m, one scale)",
             os.path.join(out, "bld_staging_v1_sheet.png"))
    for r in measure():
        print(r)


if __name__ == "__main__":
    main()
