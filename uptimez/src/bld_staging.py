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

SOFIA_POSE = ["hold"]     # the rig's default; the prequel from v5: "stand" (both arms down, for the invitation hand)
SOFIA_INVITE = [False]    # v5 (Tomas "B"): her right hand holding the invitation, one Gemini cut-out at her wrist
SOFIA_TABLET = ["auto"]   # v1-v3: her clipboard; the prequel from v4: "none" (she holds the invitation: Gemini, E16's row)
CLIENT_POSE = ["arrive"]  # v1-v3 boards: "arrive" (the blueprint tube); the prequel from v4: "stand" (nothing carried)
DRAW = {
    "don": lambda k, x, y, s, look=(0, 0): acts_ob.don(k, x, y, s, look=look),
    "father": lambda k, x, y, s, look=(0, 0): dh_cast.father(k, x, y, s, look=look),
    "guard": lambda k, x, y, s, look=(0, 0): dh_cast.guard(k, x, y, s, flip=look[0] > 0.3),
    "guard_f": lambda k, x, y, s, look=(0, 0): dh_cast.guard(k, x, y, s, flip=not look[0] < -0.3, seed=1610),
    "sofia": lambda k, x, y, s, look=(0, 0): sofia_da.sofia(k, x, y, s, pose=SOFIA_POSE[0], look=look,
                                                             tablet_kind=SOFIA_TABLET[0]),
    "pam": lambda k, x, y, s, look=(0, 0): pam_mf.pam(k, x, y, s, look=look),
    "client": lambda k, x, y, s, look=(0, 0): client_ob.client(k, x, y, s, pose=CLIENT_POSE[0], look=look),
}
WIDE_M = {"don": 0.63, "father": 0.63, "guard": 1.07, "guard_f": 1.06, "sofia": 0.72, "pam": 0.63, "client": 1.30}
TALL_M = {"don": 1.75, "father": 1.77, "guard": 2.20, "guard_f": 2.20, "sofia": 1.72, "pam": 1.61, "client": 2.22}
# measured 15 Dec from each rig's drawn pixels at s = 1 (blocking v2); v1 had guessed the widths


SMALL_SHADOW = [False]   # v3 blocking: the shadow only under the shoes (audits: "the ovals read as platforms")


PERSON_SHADOW_K = [1.0]  # opt-in (16 Dec, CtM 1.7 review): the floor shadow's strength; 1.0 = the drawing before


def person_shadow(c, cam, x, y, w=0.6):
    """lighter than a prop's: the canon's contact under a foot is a soft brown, not a hole."""
    k = PERSON_SHADOW_K[0]
    if SMALL_SHADOW[0]:
        R.floor_ring_fill(c, cam, x + 0.03, y + 0.02, 0.42 * w, 0.12, R.SHADE, 0.14 * k if k != 1.0 else 0.14)
        R.floor_ring_fill(c, cam, x + 0.02, y + 0.01, 0.30 * w, 0.06, R.SHADE, 0.20 * k if k != 1.0 else 0.20)
        return
    R.floor_ring_fill(c, cam, x + 0.05, y, 0.36, 0.26, R.SHADE, 0.16 * k if k != 1.0 else 0.16)
    R.floor_ring_fill(c, cam, x + 0.02, y, 0.26, 0.18, R.SHADE, 0.18 * k if k != 1.0 else 0.18)


CANON_PEOPLE = [False]   # opt-in (15 Dec): every rig inside canon_hands.people() with E16's switches (rest = quiet v8)


def _canon_draw(fn):
    import contextlib
    import canon_hands as chh
    import sofia_da as sd_
    import pam_mf as pm_
    sv = (sd_.CANON_HANDS_V5[0], pm_.HAND_SCALE[0], client_ob.CANON_HANDS[0])
    sd_.CANON_HANDS_V5[0] = True
    pm_.HAND_SCALE[0] = 15.0 / 17.0
    client_ob.CANON_HANDS[0] = ("quiet", "quiet")
    try:
        with chh.people():
            fn()
    finally:
        sd_.CANON_HANDS_V5[0], pm_.HAND_SCALE[0], client_ob.CANON_HANDS[0] = sv


_INV = {}


def _invite_cut():
    if not _INV:
        import json
        import numpy as np
        from PIL import Image
        g = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "coming-to-the-meeting", "gemini")
        im = np.asarray(Image.open(os.path.join(g, "invite_cut.png")).convert("RGBA")).astype(np.float32)
        im[..., :3] *= im[..., 3:4] / 255.0
        bgra = im[..., [2, 1, 0, 3]].astype(np.uint8).copy()
        h, w = bgra.shape[:2]
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :w] = bgra
        surf.mark_dirty()
        _INV.update(json.load(open(os.path.join(g, "invite_cut.json"))), surf=surf)
    return _INV


def _with_invite(c, fn):
    """draw Sofía with her right (screen-left) hand left out and the invitation cut-out laid at that wrist, turned
    with her forearm and sized by the rig's own hand width (one hand per wrist)."""
    import math
    import ob_hands as oh
    got = {}
    orig = sofia_da._canon_arm

    def arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
        hx, hy = orig(k, sx, sy, a1, a2, seed, ln, w)
        if sx < 0:
            d = (math.sin(math.radians(a1 + a2)), math.cos(math.radians(a1 + a2)))
            got["wrist"] = k.c.user_to_device(hx, hy)
            got["dir"] = k.c.user_to_device_distance(*d)
            got["w"] = math.hypot(*k.c.user_to_device_distance(sofia_da.F_W * 1.15, 0))
        return hx, hy
    old_row = oh.SIDE_ROW.get(-1)
    oh.SIDE_ROW[-1] = "none"
    sofia_da._canon_arm = arm
    try:
        fn()
    finally:
        sofia_da._canon_arm = orig
        if old_row is None:
            oh.SIDE_ROW.pop(-1, None)
        else:
            oh.SIDE_ROW[-1] = old_row
    if "wrist" in got:
        cut = _invite_cut()
        (wx, wy), (dx, dy) = got["wrist"], got["dir"]
        ang = math.atan2(dy, dx) - math.atan2(cut["forearm"][1], cut["forearm"][0])
        k_ = got["w"] / cut["hand_w"]
        c.save(); c.identity_matrix(); c.translate(wx, wy); c.rotate(ang); c.scale(k_, k_)
        c.translate(-cut["wrist"][0], -cut["wrist"][1])
        c.set_source_surface(cut["surf"], 0, 0); c.paint(); c.restore()
    return got


def stand(c, cam, who, x, y, clip=None, look=None, duck=1.0):
    """clip: a world polygon (a doorway) that a person beyond a wall is seen through."""
    v = cam.depth((x, y, 0.0))
    X, Y = cam.scr((x, y, 0.0))
    s = getattr(cam, "f", R.F) / v / PX_PER_M1
    c.save()
    if clip is not None:
        sp = R._clip(cam, clip)
        c.new_path(); R._path(c, sp); c.clip()
    person_shadow(c, cam, x, y, WIDE_M.get(who, 0.6))
    if duck != 1.0:
        # the giants duck under the lift door (Tomas, 15 Dec): a stoop drawn as a vertical squash about the feet
        c.translate(X, Y); c.scale(1.0, duck); c.translate(-X, -Y)
    if look is None:
        f = lambda: DRAW[who](kit.Ctx(c, 0), X, Y, s)
    else:
        f = lambda: DRAW[who](kit.Ctx(c, 0), X, Y, s, look=look)
    if who == "sofia" and SOFIA_INVITE[0]:
        g = f
        f = lambda: _with_invite(c, (lambda: _canon_draw(g)) if CANON_PEOPLE[0] else g)
        f()
    elif CANON_PEOPLE[0]:
        _canon_draw(f)
    else:
        f()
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
    """what the set allows: door clearances and the car's width against who must ride (measured rigs)."""
    lift_w, door_h, car_w = 1.1, 2.2, R.CAR["x1"] - R.CAR["x0"]
    rows = [f"lift door {lift_w} m wide, {door_h} m high; car {car_w} x {R.CAR['y1'] - R.CAR['y0']} m"]
    for who in ("guard", "client", "father", "sofia", "pam", "don"):
        rows.append(f"  {who}: {WIDE_M[who]:.2f} m wide, {TALL_M[who]:.2f} m tall -> the lift door: "
                    f"width {lift_w - WIDE_M[who]:+.2f} m, head {door_h - TALL_M[who]:+.2f} m")
    ride = WIDE_M["guard"] * 2 + WIDE_M["father"]
    rows.append(f"  Father + two guards side by side: {ride:.2f} m in a {car_w} m car -> "
                f"{'fits' if ride <= car_w else 'does NOT fit side by side: the car is full'}")
    two = WIDE_M["sofia"] + WIDE_M["client"]
    rows.append(f"  Sofía + the Client side by side: {two:.2f} m in {car_w} m -> "
                f"{'fits' if two <= car_w else 'does NOT fit abreast: one a step ahead'}; through the door together: "
                f"{'yes' if two <= lift_w else 'no (the jam)'}")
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
