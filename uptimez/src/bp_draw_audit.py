"""16:9 drawing audit for The Blueprint. Opt-in. Exits 1 on a miss.

A camera is (cx, cy, zoom). view() centres it on the 960x540 frame.
A head or a motion mark outside that visible world fails the shot.

Marks are read from bp_scenes, so the audit follows the drawing.
--plant puts back the coordinates and cameras of 25 Nov 2026, before the geometry pass.
It must fail with the same eight rows:
  shot 03 the shred sheet and Pam's finger below SHRED
  shot 05 SHRED does not hold Pam
  shot 11 COUNTER does not hold the Client, and the pocket is below the frame
  shot 13 the stamp page below S0

frame_fall stays inside S0. A change that fails shot 01 is a bad check.
This file does not draw, and it does not edit the set.

--hands checks the picture pass: on the middle shred frame the sheet meets Don's hand and that hand meets an arm
that reaches him; on the last pocket frame the card meets Pam's hand the same way. --hands --plant drops the hand,
then drops the arm. Both of those must fail, and the command exits 1. A hand with no arm is still a fail.

--grips calls bp_picture.grips. Live exits 0 on the hand stills. --grips --plant exits 1 when today's picture
logs a sleeve stroke, a second point, and a phone rectangle.


--lines checks the rough with sound (bp_scenes.timeline). For every insert or hold a line overlaps, the speaker's head
is inside that camera; no line touches a silent insert (a crop, the shred, the pocket, the stamp); each line keeps
0.5 s from the shot's edges and 0.25 s from the line before. Shot 10's two off-screen speakers are listed as OPEN by
name until Tomas decides. --lines --plant moves "Can you make the zero green?" into shot 07's ZERO crop: it must fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bp_frame as fr
import bp_set as room

W, H = fr.W, fr.H

# Feet minus this is the head point layouts() already uses for Sofía and Pam.
HEAD_DROP = {
    "client": 70,
    "robot": 70,
    "sofia": 70,
    "don": 80,
    "pam": 80,
    "mom": 80,
}

# Who the shot is about. Their heads must land inside the assigned camera.
REQUIRE = {
    "05": ("sofia", "pam"),
    "11": ("client", "pam"),
    "13": ("robot",),
}

# The room before the geometry pass. Only --plant uses these.
OLD_MARKS = {
    "01": ((440, 250), (440, 392)),
    "03": ((514, 705), (514, 741), (532, 724)),
    "11": ((140, 640), (756, 600)),
    "13": ((196, 748),),
}
OLD_CAMS = {"05": "SHRED", "11": "COUNTER"}

# Pam is outside SHRED. The shot does not draw her finger.
OPEN = ("03 finger: not drawn. Pam is outside SHRED, and a finger with no arm is a stray.",)


def live_marks(bp_scenes):
    return {
        "01": ((440, 250), (440, 392)),
        "03": (bp_scenes.SHEET_FROM, bp_scenes.SHEET_TO),
        "11": (bp_scenes.POCKET_FROM, bp_scenes.POCKET_TO),
        "13": (bp_scenes.STAMP_PAGE,
               (bp_scenes.STAMP_PAGE[0], bp_scenes.STAMP_PAGE[1] - bp_scenes.STAMP_DROP)),
    }


def span(cam):
    cx, cy, z = cam
    hw, hh = (W / 2.0) / z, (H / 2.0) / z
    return cx - hw, cy - hh, cx + hw, cy + hh


def inside(rect, x, y):
    x0, y0, x1, y1 = rect
    return x0 <= x <= x1 and y0 <= y <= y1


def homes():
    return {
        "client": room.CLIENT,
        "robot": room.ROBOT,
        "sofia": room.SOFIA,
        "don": room.DON,
        "pam": room.PAM,
        "mom": room.MOM,
    }


def head(name, place):
    x, feet, _scale = place
    return x, feet - HEAD_DROP[name]


WHO = {"CLIENT": "client", "ROBOT": "robot", "SOFIA": "sofia", "DON": "don", "PAM": "pam", "MOM": "mom"}
# COUNTER shows world x 426..1034. The Client (x 132) and the robot (x 248) talk from outside it. Tomas decides at
# Stop 2: S0 or PUSH for shot 10, off-screen voices, or a quoted card.
OFFSCREEN = {"cs_1.2": "the Client, outside COUNTER", "cs_1.4r": "the robot, outside COUNTER"}


def lines(plant, picture=False):
    import bp_scenes
    rows = bp_scenes.timeline()
    if plant:
        for r in rows:
            if r["key"] == "fs_4.1":
                r["t1"], r["t0"] = round(1.0 + r["t1"] - r["t0"], 3), 1.0
    by = {s["id"]: s for s in bp_scenes.SHOTS}
    fails, opens = [], []
    prev = {}
    for r in rows:
        shot = by[r["shot"]]
        tag = "%s %-8s %-6s %6.2f-%6.2f" % (r["shot"], r["key"], r["who"], r["t0"], r["t1"])
        if r["t0"] < bp_scenes.EDGE - 1e-6 or r["t1"] > shot["dur"] - bp_scenes.EDGE + 1e-6:
            fails.append("%s within %.1f s of the shot edge" % (tag, bp_scenes.EDGE))
        p = prev.get(r["shot"])
        if p and r["t0"] - p["t1"] < bp_scenes.MIN_GAP - 1e-6:
            fails.append("%s starts %.2f s after %s" % (tag, r["t0"] - p["t1"], p["key"]))
        prev[r["shot"]] = r
        for t0, t1, kind, cam in bp_scenes.segments(shot):
            if t1 <= r["t0"] or t0 >= r["t1"]:
                continue
            if kind in bp_scenes.SILENT:
                fails.append("%s over the silent insert %s (%.2f-%.2f)" % (tag, kind, t0, t1))
            if picture and shot["id"] == "10" and cam == shot["cam"]:
                cam = "PUSH"
            rect = span(bp_scenes.CAM[cam])
            name = WHO[r["who"]]
            for t in (max(t0, r["t0"]), min(t1, r["t1"]) - 1e-3):
                x, y = head(name, homes()[name])
                if name == "client":
                    x = bp_scenes.client_x(shot, t)
                if not inside(rect, x, y):
                    row = "%s %s head (%.0f, %.0f) at %.2f s outside %s x %.0f..%.0f y %.0f..%.0f" % (
                        tag, name, x, y, t, cam, rect[0], rect[2], rect[1], rect[3])
                    off = r["key"] in OFFSCREEN and not plant and not picture
                    (opens if off else fails).append(row)
                    break
    print("mode     lines%s%s, %d lines" % (" picture (shot 10 on PUSH)" if picture else "",
                                           " plant (fs_4.1 moved into the ZERO crop)" if plant else "", len(rows)))
    print("fails %d" % len(fails))
    for row in fails:
        print("FAIL " + row)
    for row in opens:
        print("OPEN " + row)
    return 1 if fails else 0


def hands(plant=False):
    """The sheet and the card have to meet a hand, and the hand has to meet an arm. Exit 1 when a plant is on."""
    import bp_picture as pic

    live = pic.hand_faults()
    if not plant:
        print("mode     hands")
        print("fails %d" % len(live))
        for row in live:
            print("FAIL " + row)
        return 1 if live else 0
    bare = pic.hand_faults(hand=False)
    stray = pic.hand_faults(hand=True, arm=False)
    no_hand = any("sheet" in row for row in bare)
    no_arm = any("no arm" in row for row in stray)
    print("mode     hands plant")
    print("live     %s" % ("clean" if not live else "FAIL " + "; ".join(live)))
    print("plant: sheet with no hand  %s" % ("caught" if no_hand else "MISSED"))
    print("plant: a hand with no arm  %s" % ("caught" if no_arm else "MISSED"))
    return 1 if (not live and no_hand and no_arm) else 0


def main(argv):
    import bp_scenes

    plant = "--plant" in argv
    if "--grips" in argv:
        import bp_picture as pic
        return pic.grips(plant)
    if "--hands" in argv:
        return hands(plant)
    if "--lines" in argv:
        return lines(plant, picture="--picture" in argv)
    marks = OLD_MARKS if plant else live_marks(bp_scenes)
    require = {k: v for k, v in REQUIRE.items() if not (plant and k == "13")}

    fails = []
    print("mode     %s" % ("plant (25 Nov coordinates)" if plant else "live"))
    print("camera   x0     x1     y0     y1")
    rects = {}
    for name, cam in bp_scenes.CAM.items():
        rects[name] = span(cam)
        x0, y0, x1, y1 = rects[name]
        print("%-8s %6.0f %6.0f %6.0f %6.0f" % (name, x0, x1, y0, y1))

    print("")
    if not plant:
        plate = ((300, 78), (400, 78), (300, 196), (400, 196))
        for i, (x, y) in enumerate(plate):
            if not inside(rects["ZERO"], x, y):
                fails.append("ZERO poster corner %d (%.0f, %.0f) outside the plate camera" % (i, x, y))
        page = bp_scenes.STAMP_PAGE
        for i, (x, y) in enumerate(((page[0] - 26, page[1] - 33), (page[0] + 26, page[1] - 33),
                                    (page[0] - 26, page[1] + 33), (page[0] + 26, page[1] + 33))):
            if not inside(rects["STAMP"], x, y):
                fails.append("STAMP page corner %d (%.0f, %.0f) outside the stamp camera" % (i, x, y))
        hx, hy = head("robot", homes()["robot"])
        if not inside(rects["STAMP"], hx, hy):
            fails.append("STAMP robot head (%.0f, %.0f) outside the stamp camera" % (hx, hy))
        for i, (x, y) in enumerate(((698, 318), (718, 318), (698, 336), (718, 336))):
            if not inside(rects["PLAN"], x, y):
                fails.append("PLAN strip corner %d (%.0f, %.0f) outside the plan camera" % (i, x, y))

    for shot in bp_scenes.SHOTS:
        cam_name = OLD_CAMS.get(shot["id"], shot["cam"]) if plant else shot["cam"]
        rect = rects.get(cam_name)
        if rect is None:
            fails.append("%s camera %s is not in CAM" % (shot["id"], cam_name))
            continue
        for who in require.get(shot["id"], ()):
            x, y = head(who, homes()[who])
            if not inside(rect, x, y):
                fails.append(
                    "%s %s %s head (%.0f, %.0f) outside x %.0f..%.0f y %.0f..%.0f"
                    % (shot["id"], cam_name, who, x, y, rect[0], rect[2], rect[1], rect[3])
                )
        for i, (x, y) in enumerate(marks.get(shot["id"], ())):
            if not inside(rect, x, y):
                fails.append(
                    "%s %s mark %d (%.0f, %.0f) outside x %.0f..%.0f y %.0f..%.0f"
                    % (shot["id"], cam_name, i, x, y, rect[0], rect[2], rect[1], rect[3])
                )

    print("fails %d" % len(fails))
    for row in fails:
        print("FAIL " + row)
    if not plant:
        for row in OPEN:
            print("OPEN " + row)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
