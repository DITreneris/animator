"""One Star v32, stage 2: the canon room in episode 11's state, the marks and the cameras
(customer-success/one-star-plan-v32.md, stage 2). Proposed: locked only by Tomas's word on the stills.

The room is the Blueprint's (DITreneris/uptimez the-blueprint/set-16x9.md; bp_set.py is a byte copy of the canon), drawn
by pt_room.room, the Prompt Telephone loop's approved 9:16 view of it (reused as it is). Episode 11's state, from
episode 10 (First Search v39) as built:

  the portrait     OUR FIRST CLIENT, healed (fs_set.PSTATE "clean": First Search v39 ends with the glass whole)
  the calendar     the series' one calendar, First Search's drawing (cs_cal.wall -> fs_film30.calendar, called, not
                   copied: lesson 104), right of the portrait as in episodes 10 and 11, scaled by the portrait's own
                   ratio (canon room 0.72 / front desk 1.12); THU 11 -> FRI 12 (Tomas 21 Nov)
  Mom              not in this episode (D3 = B): her chair and her desk things off (pt_room.desk_things has none)
  the shredder     on its canon mark (Pam found the strips there, episode 9)
  everything else  as pt_room.room draws it (the glass front door with its blind, the ficus, the logo, the office
                   glass, the CEO door, the FILES cabinet, Pam's desk and monitor)

Nothing in bp_set, pt_room, fs_set, cs_cal or fs_film30 is changed: this module calls them, and restores every flag it
sets (os32_regress LEAK checks it).

World units are the Blueprint's (960 x 540, floor F 400; planes BACK 418, MID 458, FRONT 500).
  python3 os32_set.py OUTDIR      the room stills per camera (room only, marks drawn) and the world elevation
"""
import math
import os
import sys

import kit
import bp_set as bs
import fs_set as fs
import pt_room as R

F, BACK, MID = bs.F, bs.BACK, bs.MID
FRONT = 500                                   # Don's line (bp_set.FRONT is also a colour, defined later in bp_set)

# --------------------------------------------------------------------------------------------------- the calendar
CAL_AT = (600, 150)                           # right of the portrait (508, 128), clear of the office glass (643)
CAL_S = 0.72 / 1.12                           # the portrait's ratio canon room / front desk: the calendar keeps its size
                                              # next to the portrait it had in episode 10


CAL_V2 = [True]                               # 2b v2 (Tomas 21 Dec 15:31): the calendar v2 (cal_tear_v2: the rings and the
                                              # header stay on the pad, the nail's string, perforation, curl, shadow)


def calendar(k, day=None, fall=None, t=0.0):
    import cs_cal
    day = day or cs_cal.THU
    if CAL_V2[0]:
        import cal_tear_v2
        cal_tear_v2.calendar(k, CAL_AT[0], CAL_AT[1], CAL_S, day[0], day[1], fall, t)
        return
    cs_cal.wall(k, day=day, fall=fall, t=t, x=CAL_AT[0], y=CAL_AT[1], s=CAL_S)


# --------------------------------------------------------------------------------------------------- the marks
# (x, feet y, scale). Proposed for stage 2; the cast's scales come from the line-up at stage 3 (scaled by depth).
MARKS = {
    "don": (476, FRONT, 0.60),       # his canon home (bp_set.DON), under the portrait
    "robot": (410, 420, 0.48),       # beside Don, screen left (2a v4, the audit: apart from Sofía and Don in WIDE; a step further back: WIDE is held by the logo and calendar, so the gaps come from depth); 2a v2: 18 further
                                     # left so the two read apart (audit: "Don ir Robot siluetai beveik susiliečia")
    "pam": (730, BACK, 0.62),        # behind her desk at E16's size (0.62: at line-up size her chin met the counter,
                                     # E16's "sunk into the counter"); 2a v2: 36 right, her head clear of the monitor
    "sofia": (343, MID, 0.47),       # zone A, between the front door and Don: in the Client's eyeline as he enters
    "client_door": (86, F + 4, 0.52),   # in the front door (R1 starts, R2 ends)
    "client": (320, 520, 0.52),      # act 3, 2a v2 (Tomas 21 Dec 15:14: "taip"): zone A, the empty wall between the
                                     # ficus and the portrait: no edge behind his head. The desk end (735) crossed the
                                     # monitor, the glass or the counter top at every height on the floor (which ends
                                     # at 540); near the door his turn to leave (R3) is two steps
    "don_present": (440, 495, 0.60), # 3.3 (Tomas 21 Dec: "Donas prieina prie Kliento"): Don steps to him with the
                                     # printout; his face clear of the Client's shoulder (OTS)
    "pam_door": (270, MID, 0.54),    # 4.1, 2a v2: 32 right, her head clear of the ficus
    "client_turn": (296, 505, 0.52), # R3 (stop 3, Tomas 21 Dec 20:52 "proceed" on option 1): two steps toward the
                                     # door before Pam cuts in; never held with Pam on her mark (he would cover her)
    "robot_step": (470, 480, 0.48),  # 4.4 (Tomas 22 Dec "1"): one roll forward and right of the Client, clear of him
    "client_stop": (372, 495, 0.52), # where R3's turn ends: Pam in his way, a line nearer than her; 2a v2: 42 right,
                                     # the two apart (audit: "siluetai liečiasi")
}
# the scales are E16's (da_layouts.SC); stage 3 sets them from the line-up, scaled by depth
SET_WALKS = {                        # walks the set gate allows, by shot (stage 5 lists them per shot)
    "R1": ("client_door", "client"),
    "R2": ("client_stop", "client_door"),   # stop 3 (21 Dec): he leaves from where 6.1 left him
    "R3": ("client", "client_turn"),       # he heads for the door (left)
    "R3b": ("client_turn", "client_stop"), # Pam in his way, "Wait." and the STOP palm: he steps back (right)
    "4.4": ("robot", "robot_step"),  # 22 Dec: the robot rolls a step before its line (FOUND BY: HUMAN)
    "3.3": ("don", "don_present"),   # Don walks to the Client with the printout (3.1 -> 3.3), and back after 3.5b  # he turns for the door; Pam steps into his way at pam_door with the roll
}

# --------------------------------------------------------------------------------------------------- the cameras
# (cx, cy, z) into the 540 x 960 frame. Three sizes only (Day One v4): x1.5 wide, x2.5 medium, x3.5 close; one
# in-between for the door (the walk needs the door and the room). Each camera keeps every sign whole or out (G3):
# the portrait's plate, the calendar, the logo and the FILES cabinet were cut by v1's first frames, so the cameras
# were moved until they were not.
CAMS_V1 = {
    # the biggest face at da_layouts.R_TARGET's sizes: W 30 px, M 50, MC 78, C 110 (at 540): x1.45 / x2.5 / x3.5
    "WIDE": ((460, 306, 1.62), ("the wide after the gag and the end (1.1, 6.6): the logo, the portrait, the calendar, "
                                "the cabinet and the shredder whole; Sofía, the robot, Don; Pam at her desk out (x1.45 took "
                                "her in, and every face shrank)")),
    "DON": ((425, 380, 2.70), "Don and the robot (1.1 open, 1.4, 2.1, 3.1, 3.5b, 6.6a)"),
    "DOOR": ((215, 330, 1.80), "the front door and zone A: R1, R2, R3 and the roll at the door (3.1b)"),
    "OTS": ((560, 395, 2.50), "over the Client's back onto Don presenting (3.3); his back at the frame's right edge"),
    "CLIENT": ((690, 350, 3.50), "the Client close at his mark (3.4b, 3.5, 4.3a)"),
    "AT_DOOR": ((275, 300, 2.50), "by the door after R3: Pam and the Client (4.1, 4.2b, 4.4, 5.1, 6.1 before R2)"),
    "PAM": ((238, 294, 3.50), "Pam close at the door (5.2a)"),
    "DESK": ((712, 291, 3.20), "Pam back at her desk (6.3)"),
    "SOFIA": ((345, 347, 3.50), "Sofía close (6.5)"),
}

# 2a v2 (21 Dec, after the outside camera audit, Tomas: "tvarkom"): solved by os32_cams.py from the cast at line-up
# size (Day One v4's rule), with headroom, the signs, the subjects' widths and the backdrop tangents checked; three CUs
# added. Sizes: W the establishing wide (kept), FS a full shot (the figure 78 % of the height), C a close-up (the face
# about 65 % of the width), M the over-the-shoulder.
CAMS = {
    "WIDE": ((460, 306, 1.62), "W: frame 0's wide and the end (1.1, 6.6); the audit's 8/10, kept"),
    "DON": ((455.3, 389.4, 3.188), "FS: Don and the robot (1.1 open, 1.4, 2.1, 3.1, 3.5b, 6.6a); 12 right so his raised phone hand is whole (22 Dec)"),
    "DON_CU": ((476.0, 341.8, 6.878), "C: Don's face (the horror at 0:01, 'Customer success.', the clutch)"),
    "ROBOT_CU": ((392.0, 352.8, 10.054), "C: the robot's visor (1/5, the tick, 99 %)"),
    "DOOR": ((86.0, 313.4, 4.131), "FS: the Client in the front door (R1's start, R2's end)"),
    "OTS": ((438.0, 379.1, 2.983), "M: over the Client's back onto Don presenting (3.3); his shoulder at the left edge"),
    "CLIENT": ((320.0, 387.1, 3.139), "FS: the Client at his act-3 mark (3.4b, 3.5)"),
    "CLIENT_CU": ((320.0, 338.6, 7.562), "C: the Client's face (the red rising, 'Is this a joke?', the 7)"),
    "AT_DOOR": ((334.6, 337.3, 2.368), "FS: Pam and the Client by the door (4.1, 4.2b, 4.4, 5.1)"),
    "PAM": ((270.0, 366.5, 4.092), "FS: Pam at the door (5.2a)"),
    "DESK": ((730.0, 316.6, 3.693), "FS: Pam back at her desk (6.3)"),
    "SOFIA": ((345.0, 366.5, 4.092), "FS: Sofía (6.5)"),
    "PAM_ROBOT": ((368.0, 443.0, 2.0), "FS: Pam, the Client and the robot one step forward (4.4: FOUND BY: HUMAN, its "
                  "arrow at Pam; Tomas 22 Dec 06:37 '1': the robot rolls to robot_step, at its own mark the Client hid it)"),
    "DON_PRINT": ((432.0, 362.0, 3.02), "FS: Don, the robot and its printout on the floor; headroom over the robot for its "
                  "line (3.1p, grill 22 Dec: the robot prints the plan)"),
    "DON_LOW": ((455.3, 372.0, 3.188), "FS: DON 17 down: headroom for 2.1's line over his crown (beside him it sat on the robot); 12 right so his phone hand is whole (22 Dec)"),
    "DESK_LOW": ((730.0, 278.0, 3.693), "FS: DESK 39 down: headroom for Pam's line over her head (6.3b, Tomas's 4.2b way)"),
    "SOFIA_MS": ((350.0, 328.0, 4.2), "M: Sofía showing the clipboard toward Don (6.5, review 22 Dec 1e; 4.2 and 12 left on 22 Dec 17:39: never cut in half); headroom for her line over her head (Tomas 10:19)"),
    "AT_DOOR_51": ((363.5, 337.3, 1.86), "AT_DOOR out to 1.86 and right for 5.1 V33: the Client's palm-up hand (OS-C6c) "
                   "whole and off the button rail, Pam whole on the left (Tomas 23 Dec)"),
    "PAM_ROBOT_SAFE": ((376.8, 443.0, 1.69), "PAM_ROBOT out to 1.69 and right: the robot's HUMAN visor left of the "
                       "TikTok/Shorts button column (x <= 960), Pam's back still whole (dead zones, Tomas 23 Dec)"),
    "SOFIA_MS_SAFE": ((359.8, 328.0, 3.94), "SOFIA_MS out to 3.94 and right: the 1/5 clipboard left of the button "
                      "column, her hair whole (dead zones, Tomas 23 Dec)"),
    "CLIENT_STOP": ((372.0, 384.0, 3.139), "FS: the Client at client_stop (6.1, phone at his chest; CLIENT is his act-3 "
                    "mark and cut him at x 372)"),
    "CLIENT_PIECE": ((321.3, 356.2, 3.376), "M: the Client with the 7 up (4.3a, 4.3s): OS-C5's frame, Tomas's 4.3a "
                     "Gemini frames drawn on it (stop 3, 21 Dec: CLIENT_CU showed no hand)"),
}

# --------------------------------------------------------------------------------------------------- the room
def room(k, day=None, fall=None, t=0.0, behind=(), on_desk=(), front=()):
    """The canon room in episode 11's state. behind / on_desk / front: callables(k) in those planes (as pt_room)."""
    keep = fs.PSTATE[0]
    fs.PSTATE[0] = "clean"
    try:
        R.room(k, behind=[lambda k_: calendar(k_, day, fall, t)] + list(behind), on_desk=on_desk, front=front,
               chairs=(True, False))
    finally:
        fs.PSTATE[0] = keep


SIGNS = {                              # world boxes of the signs in the room (measured from their drawings, 21 Dec)
    "logo": (330, 492, 18, 57), "portrait": (451, 551, 79, 200), "calendar": (578, 623, 122, 178),
    "cabinet": (537, 600, 307, 415), "shredder": (529, 601, 411, 513), "ceo_plate": (876, 946, 162, 406),
}


def sign_faults(cam):
    """G3: every sign whole in the camera's frame or out of it. Returns the names cut by the frame's edge."""
    (cx, cy, z), _ = CAMS[cam]
    x0, x1, y0, y1 = cx - 270 / z, cx + 270 / z, cy - 480 / z, cy + 480 / z
    cut = []
    for n, (a, b, c, d) in SIGNS.items():
        inside = a >= x0 and b <= x1 and c >= y0 and d <= y1
        outside = b < x0 or a > x1 or d < y0 or c > y1
        if not (inside or outside):
            cut.append(n)
    return cut


def sign_selftest():
    """The plant: a camera that cuts the cabinet must fail."""
    CAMS["_plant"] = ((452, 351, 2.50), "plant")
    try:
        return "cabinet" in sign_faults("_plant")
    finally:
        del CAMS["_plant"]


def regress_touch():
    """os32_regress LEAK: draw one frame of this module, so a flag left set would show in the other films' stills."""
    import cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    k = kit.Ctx(cairo.Context(s), 0)
    k.c.save(); R.view(k.c, *CAMS["WIDE"][0]); room(k); k.c.restore()


# --------------------------------------------------------------------------------------------------- stills
def _marks(c):
    for name, (x, y, s) in MARKS.items():
        c.set_source_rgba(0.85, 0.1, 0.1, 0.9); c.set_line_width(2)
        c.move_to(x - 8, y); c.line_to(x + 8, y); c.move_to(x, y - 8); c.line_to(x, y + 8); c.stroke()
        c.set_font_size(10); c.move_to(x + 6, y - 6); c.show_text(name)


CAST_V1 = {                           # who is in each camera (stage 2's camera check; silhouettes, not hands)
    "WIDE": ("sofia", "robot", "don"),
    "DON": ("robot", "don"),
    "DOOR": ("client_door", "sofia"),
    "OTS": ("don", "client"),
    "CLIENT": ("client",),
    "AT_DOOR": ("pam_door", "client_stop"),
    "PAM": ("pam_door",),
    "DESK": ("pam",),
    "SOFIA": ("sofia",),
}


def _rig(mark):
    """The cast's rig for a mark: canon rigs (E16's): don_ps, robot_ps, client_ps, pam_mf, sofia_da."""
    x, f, sc = MARKS[mark]
    who = mark.split("_")[0]
    def d(k):
        if who == "don":
            import don_ps; return don_ps.don(k, x, f, sc, "stand", "neutral", (0, 0))
        if who == "robot":
            import robot_ps; return robot_ps.robot(k, x, f, sc)
        if who == "client":
            import client_ps; return client_ps.client(k, x, f, sc)
        if who == "pam":
            import pam_mf; return pam_mf.pam(k, x, f, sc, "stand", "stare")
        if who == "sofia":
            import sofia_da; return sofia_da.sofia(k, x, f, sc, "hold", "smile")
    return f, d


def silhouettes(c, cam):
    """The camera's cast as flat grey shapes in depth order (feet further back first): a camera check only."""
    import cairo
    for f, d in sorted(_rig(m) for m in CAST_V1.get(cam, ())):
        c.push_group()
        d(kit.Ctx(c, 0))
        pat = c.pop_group()
        c.set_source_rgba(0.30, 0.30, 0.34, 0.92); c.mask(pat)


def still(cam, path, hi=2, marks=True, cast=False, **kw):
    import cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * hi, 960 * hi)
    c = cairo.Context(s); c.scale(hi, hi)
    k = kit.Ctx(c, 0)
    c.save(); R.view(c, *CAMS[cam][0]); room(k, **kw)
    if cast:
        silhouettes(c, cam)
    if marks:
        _marks(c)
    c.restore()
    s.write_to_png(path)
    return path


def elevation(path, hi=2):
    """The whole room in world units with the marks, the floor lines and the cameras' frames."""
    import cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960 * hi, 540 * hi)
    c = cairo.Context(s); c.scale(hi, hi)
    k = kit.Ctx(c, 0)
    room(k)
    for y, l in ((F, "F 400"), (BACK, "BACK 418"), (MID, "MID 458"), (FRONT, "FRONT 500")):
        c.set_source_rgba(0.1, 0.2, 0.8, 0.5); c.set_line_width(1); c.move_to(0, y); c.line_to(960, y); c.stroke()
        c.set_font_size(9); c.move_to(4, y - 2); c.show_text(l)
    _marks(c)
    for i, (name, ((cx, cy, z), _)) in enumerate(CAMS.items()):
        w, h = 540 / z, 960 / z
        col = [(0.9, 0.5, 0.0), (0.0, 0.6, 0.3), (0.5, 0.0, 0.7), (0.0, 0.4, 0.8)][i % 4]
        c.set_source_rgba(*col, 0.85); c.set_line_width(1.4); c.set_dash([5, 3])
        c.rectangle(cx - w / 2, cy - h / 2, w, h); c.stroke(); c.set_dash([])
        c.set_font_size(10); c.move_to(cx - w / 2 + 3, cy - h / 2 + 12 + 11 * (i % 2)); c.show_text(name)
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/os32_set"
    os.makedirs(out, exist_ok=True)
    print("sign check plant:", "caught" if sign_selftest() else "MISSED")
    for cam in CAMS:
        print("signs", cam, sign_faults(cam) or "whole or out")
    print(elevation(os.path.join(out, "os32_room_elevation_v1.png")))
    for cam in CAMS:
        print(still(cam, os.path.join(out, "os32_cam_%s_v1.png" % cam)))
        print(still(cam, os.path.join(out, "os32_cam_%s_cast_v1.png" % cam), marks=False, cast=True))
