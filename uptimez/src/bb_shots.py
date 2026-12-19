"""THE BIG BANG (episode 17): the shot plan v2 (19 Dec; v1 frozen as bb_shots_v1.py). v1 began 17 Dec ( Tomas: "padarom aiškią kadruotę ir kameras išdėliojam, kiek
filmui reikės, geriausios praktikos"). A planning module, between P3 (the takes) and P4 (the talking board).

Best practice, from CLAUDE.md "The set" and the gates:
  * plan in three sheets: the clean set with every mark, the camera plan (setups + table), the blocking of the hardest
    beat (5.1-5.4);
  * one camera per job, reused: the fewest setups that cover the film; a camera that sees the same place before and
    after (B1: Don at the machine -> his shoes) carries the absence;
  * tighter as the tension rises (M2 two-shot -> B1 close on Don -> B2 insert);
  * every shot an action shot or a reaction shot, with size and eyeline (G2); reactions face their target;
  * the same cast on both sides of a cut; a person off their mark only where a walk or a move is written (set_gate);
  * cast drawn as silhouettes here, on E16's canon room (rv_set_bp) and the locked terrace (tr_set): no hand is drawn.

  python3 bb_shots.py   -> ../the-big-bang/shots/bb_shots_plan_v3.png      the room, every room camera, every mark, the cord
                           ../the-big-bang/shots/bb_shots_sheet_v3.png     all 33 shots at their camera, cast placed
                           ../the-big-bang/the-big-bang-shots-v3.md        the table (generated)
Timing from bb_timing_v2.json (script v4 with the takes). v2 (19 Dec): aligned to script v4 (the cigar insert, no 1.4/1.5,
the wide exterior with the smoke at the end); the three staging picks (Tomas "taip": the socket left of the tape, Pam
starts on Don's side, the robot at its station until 5.2); the machine's state per shot, the destroyed machine after the
bang; the cord drawn from the machine to the socket in every room frame that sees the back wall; the G2 reaction column;
M2 and E closer; CCTV as two feeds over the full frame. The script's camera names (T, L, R, I) are remapped here: §MAP in the table.
"""
import os
import json
import cairo
import numpy as np

import kit
import pt_room as R
import rv_set_bp as S
from rv_set_bp import Ctx, FRONT, MID, BACK

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
OUT = os.path.join(EP, "shots")
GEM = os.path.join(EP, "gemini")

# ---- the marks (x, feet plane). Canon from E16 unless marked NEW ---------------------------------------------------
M = {
    "throne": (430, 478),                 # canon
    "tape": (603, None),                  # canon: the yellow line, wall to front, x 603. Don's side = left (throne, DON arrow)
    "tear": (618, FRONT),                 # NEW 2.1: Don tears the FRONT stretch of the tape (his end); the back end stays
    "don": (780, FRONT),                  # E17 (16 Dec): his mark at the machine, closest to it
    "machine": (800, None),               # canon: on Pam's desk
    "socket": (522, BACK),                # NEW (proposal): the machine's wall socket, LEFT of the tape at the back wall;
                                          # its cord runs along the wall across the line: the one thing joining both sides
                                          # (Tomas, 19 Dec: "taip")
    "chair1": (548, BACK),                # E17 (v1 sheet: E16's place ON the tape put Don's tear in front of him): at the back,
                                          # Don's side, by the tape: Father watches from behind his son's line
    "chair2": (462, BACK),                # NEW 3.3: "a metre farther" from the machine, same pose
    "client": (652, MID),                 # E17: the customer side, between the tape and Don (690 hid him behind Don in M2)
    "client_tape": (628, BACK),           # NEW 5.1: he walks to the back end of the tape and stops at it
    "robot": (248, MID),                  # canon: its station by the glass door; it stays there until 5.2 (v1 sheet: five
                                          # people at the machine end in 4.1); its 2.3 line comes from its screen, off frame
    "robot_socket": (492, BACK),          # NEW 5.2: at the socket, gripper an inch from the plug
    "robot_throne": (500, MID),           # NEW 9.5: turned to the empty throne
    "pam_start": (395, MID),              # NEW (proposal): Pam starts on DON's side (beside his throne): her crossing (6.2)
                                          # needs a side to leave. Her canon desk (694, BACK) is on the Client's side
    "pam_cross": (700, BACK),             # NEW 6.2: the Client's side, after the tape, by him at its back end
    "sofia": (290, FRONT),                # E16 5.1's place (SOF_25), approved: she holds her card up to the robot at its station
    "door": (150, None),                  # canon: the glass door, left; the landing and the portrait beyond it
}

# ---- the cameras: (cx, cy, z) in the room's 960x540 world; terrace and exterior are their own sets ----------------
CAMS = {
    # terrace (tr_set, locked 16 Dec)
    "T0": ("terrace", "the two-shot at the rail: frame 0 and the last frame"),
    "T1": ("terrace", "insert: the cigar lit from the burning invoice; the burning invoice over the rail"),
    # exterior (bb_establish)
    "EXT_W": ("ext", "the film's only exterior, at the end: the building from above, the smoke from the 6th floor"),
    # the room (rv_set_bp)
    "W": ((450, 332, 1.80), "throne master (E16 CAMS_V3): the throne, the tape, the chair; the aftermath's icon"),
    "E": ((700, 345, 2.10), "desk end (E16 CAMS_V3's place, v2 closer: 1.82 -> 2.10): the tape's back end, the Client, the machine"),
    "M2": ((708, 392, 2.35), "NEW: the two-shot at the machine (v2 closer: 2.15 -> 2.35): the Client and Don; the offer"),
    "B1": ((788, 395, 2.60), "E17 blast: Don at the machine, the dial over his shoulder; later his shoes"),
    "B2": ((802, 330, 3.40), "E17 blast: the machine alone: the dial (amber, red) and the burst"),
    "R": ((218, 350, 2.15), "the robot's corner (E16 CAMS_V3, its 5.1 with Sofía approved): the robot at its station"),
    "C": ((540, 360, 2.10), "NEW (replaces E16's L): Father's chair, both chair marks in one frame: the move is a cut"),
    "P": ((548, 432, 3.00), "NEW insert: the socket, the tape's back end, the robot's gripper, Pam's shoes"),
    "T": ((436, 398, 2.60), "throne close (E16 CAMS_V3): the robot and the empty throne"),
    "CCTV": ((480, 270, 1.00), "two feeds over the full frame: CAM 1 the room mid-blow, CAM 2 the gold throne untouched"),
    "BD": ((150, 330, 1.70), "E17 blast: the blown glass door, the landing, the portrait"),
}

# ---- the shots: cam, size, cast [(who, mark, look)], eyeline / note -------------------------------------------
# size: XW extreme wide · W wide · MW medium wide · M medium · MC medium close · CU close · INS insert
SH = {
    "1.1a": ("T0", "MW", [("Father", "t_f", 0), ("Client", "t_c", 0)], "frame 0: both to camera, hands empty, no smoke"),
    "1.1b": ("T1", "INS", [], "the cigar lit from the burning $80 UNPAID invoice; Father's face out of frame"),
    "1.2":  ("T0", "MW", [("Father", "t_f", 0), ("Client", "t_c", 0)], "v5: the burning invoice drops on the Client's shoe; his hem catches; he stamps it out, not looking"),
    "1.3":  ("T0", "MW", [("Father", "t_f", 0), ("Client", "t_c", 0)], "both look DOWN after the burning paper; Father, cigar in, never turns to him"),
    "2.1":  ("C", "MW", [("Don", "tear", (-1, 0)), ("Father", "chair1", (1, 0))],
             "Father's camera: Don tears the front stretch, looks LEFT-back to Father ('Watch me, Dad.'), exits RIGHT to his "
             "mark with the wad (dropped at 780 off frame; seen in 9.2)"),
    "2.2":  ("M2", "MW", [("Client", "client", (1, 0)), ("Don", "don", (-1, 0))], "background: the steam; the Client leans, no look"),
    "2.3":  ("M2", "MW", [("Client", "client", (1, 0)), ("Don", "don", (-1, 0))],
             "the hand-over: Client -> Don; the robot's line from its station, off frame (a quoted card, no tail)"),
    "2.4":  ("M2", "MW", [("Client", "client", (1, 0)), ("Don", "don", (-1, 0.3))],
             "Don's eyes: page -> LEFT (Father, off frame) -> page; the Client: watch"),
    "3.1":  ("E", "W", [("Client", "client", (1, 0)), ("Don", "don", (0, 0.4))], "the machine shudders; both in their places"),
    "3.1i": ("B2", "INS", [], "the dial: green -> amber"),
    "3.2":  ("C", "M", [("Father", "chair1", (1, 0))], "Father seated, looking RIGHT at Don (off frame)"),
    "3.3":  ("C", "M", [("Father", "chair2", (1, 0))], "same camera, same pose; the chair at mark 2 (the cut is the joke)"),
    "4.1":  ("R", "MW", [("Sofía", "sofia", (-1, 0)), ("robot", "robot", None)],
             "Sofía faces LEFT to the robot at its station, card up; it examines it, turns RIGHT, back toward Don (off frame)"),
    "5.1":  ("E", "W", [("Client", "client_tape", (-1, 0)), ("Don", "don", (0, 0.4))],
             "the Client walks to the tape's back end, stops, points LEFT at the socket"),
    "5.2":  ("P", "INS", [("robot", "robot_socket", None)],
             "the robot has rolled from its station; the gripper stops an inch from the plug"),
    "5.3":  ("B1", "MC", [("Don", "don", (0, 0.4))], "Don, eyes DOWN on the page, one finger up"),
    "5.4":  ("B1", "MC", [("Don", "don", (-1, 0))], "the signature line: eyes LEFT to Father, then back to page one"),
    "5.5":  ("B2", "INS", [], "the dial in the red"),
    "6.2":  ("E", "W", [("Pam", "pam_cross", (-1, 0)), ("Client", "client_tape", (-1, 0)), ("Don", "don", (0, 0.4))],
             "Pam (from Don's side, left) looks RIGHT at Don once, crosses the tape to the Client"),
    "6.3":  ("P", "INS", [("robot", "robot_socket", None), ("Pam", "pam_cross", (0, 0))],
             "the robot, still at the socket, tilts its visor down to her shoes by the tape"),
    "7.1":  ("B1", "MC", [("Don", "don", (0, 0.4))], "he signs; no line"),
    "7.2":  ("B1", "MC", [("Don", "don", (-1, -0.2))], "his eyes come up LEFT: looking for Father"),
    "7.3":  ("C", "M", [("Father", "chair2", (-1, 0))], "Father at mark 2 looks LEFT, away from Don (D9)"),
    "8.1":  ("B2", "INS", [], "key 1: the burst"),
    "8.2":  ("B1", "MC", [("Don", "don", (0, 0))], "key 2: the flash takes Don (code)"),
    "8.3":  ("CCTV", "XW", [], "key 3: the whole room mid-blow, 16:9 in the frame"),
    "9.1":  ("W", "W", [("Sofía", "sofia_w", (0, 0))], "the gold throne untouched, the page lands on it; Sofía sooty, card up"),
    "9.2":  ("B1", "INS", [], "the SAME camera as Don's last shot: his smoking shoes on his mark, the burnt wad"),
    "9.3":  ("W", "W", [("Pam", "pam_w", (1, 0))], "Pam through the smoke, spraying, the only one moving"),
    "9.4":  ("BD", "W", [("Client", "bd_c", (-1, 0)), ("Father", "bd_f", (-1, 0))],
             "the Client looks at the shoes (RIGHT, off frame), turns his head to Father, leads him out LEFT through the door"),
    "9.5":  ("T", "M", [("robot", "robot_throne", None)], "the robot turns LEFT to the empty throne"),
    "10.1": ("EXT_W", "XW", [], "the only exterior: the building from above, the smoke from one blown 6th-floor pane; the men small on the roof"),
    "10.2": ("T0", "MW", [("Father", "t_f", 0), ("Client", "t_c", 0)], "T0 = frame 0 + the smoke behind; neither turns"),
}
# extra marks used only inside one shot's frame (the aftermath and the door)
M.update({"sofia_w": (560, FRONT), "pam_w": (515, MID), "bd_c": (205, MID), "bd_f": (165, MID)})
# G2: who reacts to each beat, and where we see it (same shot / the next shot / off frame). v2 (the audit: "reaction
# coverage insufficient"): every beat names its reaction; the ones only heard or off frame are the board's candidates.
REACT = {
    "1.1b": "the Client watches the cigar lit: 1.3 (same two-shot)", "1.2": "the Client does not look down (the joke): same shot",
    "1.3": "Father does not turn to the Client (the reaction is the not-reacting): same shot",
    "2.1": "Father watches Don tear the tape: same shot (C, both in frame)",
    "2.2": "nobody sees the dodge (the joke): none, on purpose",
    "2.3": "**candidate: the robot's screen insert** (its line is off frame)",
    "2.4": "the Client checks his watch: same shot", "3.1": "Don reads on: same shot (no reaction is the joke)",
    "3.1i": "nobody looks at the dial: none, on purpose", "3.2": "Father's move: 3.3 (the cut)",
    "4.1": "the robot turns away from her card: same shot; Sofía alone: same shot",
    "5.1": "Don raises one finger: 5.3; the robot rolls: 5.2", "5.2": "the Client waits at the tape: same shot",
    "5.3": "**candidate: the Client looks at Don, then at Father** (not in v4)", "5.4": "Father looks away: 7.3",
    "6.2": "Don does not look up: same shot; the robot looks at her shoes: 6.3",
    "7.2": "Father is looking away: 7.3", "8.3": "everyone mid-blow: same shot",
    "9.1": "Sofía still holds her card up: same shot", "9.2": "the Client sees the shoes: 9.4",
    "9.3": "Pam alone moves: same shot", "9.4": "Pam watches them go: same shot",
    "9.5": "the throne does not answer: same shot", "10.2": "Father does not look at the smoke: same shot",
}
MACHINE = {}               # per shot: ok / amber / red / destroyed (filled in main from the shot order)
SCRIPT_CAM = {}            # filled from bb_scenes: the script's camera name per shot


def _cast_fn(who, mark, look):
    x, f = M[mark]
    lk = look if isinstance(look, tuple) else (0, 0)
    if who == "Don":
        return S._don(x, f, look=lk)
    if who == "Father":
        if mark.startswith("chair"):
            def d(k):
                import rv_poses as rpo
                import rv_props2 as p2
                return rpo.father_folding(k, x, f, 0.581672, "C", chair_s=0.60, look=lk,
                                          chair_fn=lambda k_, x_, f_: p2.chair(k_, x_, f_, 0.60, "fixed"))
            return d
        return S._father(x, f, look=lk)
    if who == "Client":
        return S._client(x, f, look=lk)
    if who == "robot":
        return S._robot(x, f)
    if who == "Pam":
        def d(k):
            import pam_mf as pm
            return pm.pam(k, x, f, 0.62, "stand", "stare", look=lk)
        return d
    if who == "Sofía":
        def d(k):
            import rv_props as pr
            return pr.sofia_ceo(k, x, f, 0.47, "stand", "knowing", look=lk)
        return d
    raise ValueError(who)


SIL = {"Don": (150, 40, 40), "Father": (110, 30, 50), "Client": (40, 70, 110), "robot": (90, 90, 90),
       "Pam": (60, 110, 60), "Sofía": (150, 90, 20)}


def _still_with_cord(cam, sid):
    """S.still with the cord drawn between the set and the cast: from the machine down the desk leg, along the back wall's
    floor line, across the tape, to the socket (a plate on the wall). Burnt away after the bang."""
    keep = R.room

    def room_cord(k, *a, **kw):
        keep(k, *a, **kw)
        c = k.c; sx, _ = M["socket"]
        c.save(); c.set_line_width(2.2); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgb(0.12, 0.12, 0.13) if MACHINE[sid] != "destroyed" else c.set_source_rgb(0.25, 0.22, 0.2)
        c.move_to(782, 372); c.curve_to(778, 386, 776, 398, 770, 401); c.line_to(sx + 10, 401); c.stroke()
        c.set_source_rgb(0.95, 0.95, 0.93); c.rectangle(sx - 8, 388, 16, 12); c.fill()
        c.set_source_rgb(0.3, 0.3, 0.3); c.set_line_width(1); c.rectangle(sx - 8, 388, 16, 12); c.stroke()
        c.set_source_rgb(0.1, 0.1, 0.1); c.rectangle(sx + 2, 392, 8, 6); c.fill()      # the plug in the socket
        c.restore()
    R.room = room_cord
    try:
        return S.still(cam)
    finally:
        R.room = keep


def room_still(sid, w=540, h=960):
    cam_name, _, cast, _ = SH[sid]
    cam = CAMS[cam_name][0]
    keep, kv2, kst = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE)
    S.pam = lambda k: None                       # E17's Pam is not at her desk: she has her own marks (pam_start, pam_cross)
    order = list(SH)
    needle = {"ok": "green", "amber": "orange", "red": "red", "destroyed": "red"}[MACHINE[sid]]
    S.PROPS_V2[0] = True                         # E16's final props: the tag TOMORROW (as E16 left it), the needle per shot,
    S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle=needle)   # Father's chair drawn with him, on its E17 mark
    try:
        base = _still_with_cord(cam, sid)
    finally:
        S.pam, S.PROPS_V2[0] = keep, kv2
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    img = np.ndarray((960, 540, 4), np.uint8, base.get_data())
    import canon_hands
    for who, mark, look in sorted(cast, key=lambda w: M[w[1]][1]):     # back to front: the farther plane first
        one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k = Ctx(cairo.Context(one), 0)
        k.c.save(); R.view(k.c, *cam)
        with canon_hands.people():
            _cast_fn(who, mark, look)(k)
        k.c.restore()
        a = np.ndarray((960, 540, 4), np.uint8, one.get_data())[:, :, 3]
        m = a > 20
        b, g, r = SIL[who][2], SIL[who][1], SIL[who][0]
        img[m, 0], img[m, 1], img[m, 2] = b, g, r
    base.mark_dirty()
    c = cairo.Context(base); c.save(); R.view(c, *cam)
    if MACHINE[sid] == "destroyed":              # sketch only: the destroyed machine is an asset after the board
        c.set_source_rgba(0.08, 0.07, 0.07, 0.92); c.rectangle(752, 300, 100, 80); c.fill()
        c.select_font_face(kit.FONT, 0, 1); c.set_font_size(9); c.set_source_rgb(1, 0.6, 0.2)
        c.move_to(756, 345); c.show_text("DESTROYED")
    c.restore()
    return base


def _from_png(path):
    s = cairo.ImageSurface.create_from_png(path)
    if s.get_width() == 540:
        return s
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
    c = cairo.Context(out); sc = 540.0 / s.get_width()
    c.scale(sc, sc); c.set_source_surface(s, 0, 0); c.paint()
    return out


def shot_still(sid):
    cam_name = SH[sid][0]
    if cam_name in ("T0", "T1"):
        import tr_set
        p = "/tmp/bb_tr_%s.png" % cam_name
        if not os.path.exists(p):
            tr_set.still_v2(cam_name, p)
        if sid == "10.2":
            return _from_png(os.path.join(GEM, "t0_smoke16_00.png"))
        return _from_png(p)
    if cam_name == "EXT_W":
        out = _from_png(os.path.join(GEM, "est_wide_work.png"))          # the smoke is an asset after the board
        c = cairo.Context(out); c.select_font_face(kit.FONT, 0, 1); c.set_font_size(26); c.set_source_rgb(0.85, 0.1, 0.1)
        c.move_to(30, 60); c.show_text("+ SMOKE from the 6th floor (asset)"); return out
    if cam_name == "CCTV":
        return cctv_still()
    return room_still(sid)


def cctv_still():
    """two feeds stacked over the full 9:16 frame: CAM 1 the room mid-blow (the work frame), CAM 2 the gold throne
    untouched (T camera, greyed). The audit: the single 16:9 feed left two thirds of the frame black."""
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(out)
    c.set_source_rgb(0.05, 0.05, 0.06); c.paint()
    w = cairo.ImageSurface.create_from_png(os.path.join(GEM, "work_cctv_16x9_work.png"))
    sc = 540.0 / w.get_width(); h1 = int(w.get_height() * sc)
    feed1 = 380
    c.save(); c.translate(0, 60); c.scale(sc * feed1 / 304.0, sc * feed1 / 304.0); c.translate(-(w.get_width() * (feed1 / 304.0 - 1) / 2) / (feed1 / 304.0), 0)
    c.set_source_surface(w, 0, 0); c.paint(); c.restore()
    keep_v2, keep_st = S.PROPS_V2[0], dict(S.PROPS_STATE)
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    try:
        t = S.still((436, 360, 1.7))
    finally:
        S.PROPS_V2[0] = keep_v2; S.PROPS_STATE.clear(); S.PROPS_STATE.update(keep_st)
    c.save(); c.rectangle(0, 500, 540, 380); c.clip(); c.translate(0, 500 - 290); c.set_source_surface(t, 0, 0); c.paint(); c.restore()
    c.set_source_rgba(0.3, 0.35, 0.3, 0.35); c.rectangle(0, 500, 540, 380); c.fill()
    c.select_font_face("monospace", 0, 1); c.set_font_size(20); c.set_source_rgb(0.9, 0.9, 0.9)
    for y, lab in ((84, "CAM 1  ROOM"), (524, "CAM 2  THRONE")):
        c.move_to(16, y); c.show_text(lab)
    c.set_source_rgb(0.9, 0.1, 0.1); c.arc(510, 78, 7, 0, 6.3); c.fill(); c.arc(510, 518, 7, 0, 6.3); c.fill()
    return out


def sheet(out, timing):
    ids = list(SH)
    cols, tw, th = 7, 180, 320
    rows = (len(ids) + cols - 1) // cols
    W, H = cols * tw + (cols + 1) * 10, rows * (th + 62) + 70
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.96, 0.95, 0.92); c.paint()
    c.select_font_face(kit.FONT, 0, 1); c.set_font_size(22); c.set_source_rgb(0.1, 0.1, 0.1)
    c.move_to(10, 36); c.show_text("THE BIG BANG · shot plan v3 · %d shots · %d setups · %.1f s (takes)" % (len(ids),
                                   len({SH[i][0] for i in ids}), timing["total"]))
    tl = {r["shot"]: r for r in timing["shots"]}
    for n, sid in enumerate(ids):
        x0 = 10 + (n % cols) * (tw + 10); y0 = 60 + (n // cols) * (th + 62)
        im = shot_still(sid)
        c.save(); c.translate(x0, y0); c.scale(tw / 540.0, th / 960.0); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(1); c.rectangle(x0, y0, tw, th); c.stroke()
        cam, size, _, _ = SH[sid]
        r = tl[sid]
        c.select_font_face(kit.FONT, 0, 1); c.set_font_size(15); c.set_source_rgb(0.1, 0.1, 0.1)
        c.move_to(x0, y0 + th + 18); c.show_text("%s  %s  %s  · %s" % (sid, cam, size, MACHINE[sid]))
        c.select_font_face(kit.FONT, 0, 0); c.set_font_size(12); c.set_source_rgb(0.3, 0.3, 0.3)
        c.move_to(x0, y0 + th + 34); c.show_text("%.1f s%s" % (r["len"], ("  · " + r["lines"][0]["text"][:20]) if r["lines"] else ""))
        if SCRIPT_CAM.get(sid) and SCRIPT_CAM[sid] != cam and not cam.startswith("EXT"):
            c.set_source_rgb(0.75, 0.1, 0.1); c.move_to(x0, y0 + th + 50); c.show_text("script: %s" % SCRIPT_CAM[sid])
    s.write_to_png(out)


def plan(out):
    W, H = 1440, 960
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); k = Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    c.save(); c.translate(W / 2, 330); c.scale(1.4, 1.4); c.translate(-480, -270)
    P = S.props(k)
    import rv_board3 as b3
    with b3.look("TOMORROW"):
        R.room(k, behind=[], on_desk=P["on_desk"], front=P["front"] + P["floor"], chairs=(True, False))
    cols = {"W": (0.10, 0.45, 0.85), "E": (0.05, 0.55, 0.25), "M2": (0.85, 0.45, 0.0), "B1": (0.85, 0.10, 0.10),
            "B2": (0.95, 0.55, 0.55), "C": (0.45, 0.20, 0.65), "R": (0.2, 0.2, 0.6), "P": (0.0, 0.6, 0.6), "T": (0.6, 0.5, 0.0),
            "BD": (0.55, 0.10, 0.65), "CCTV": (0.4, 0.4, 0.4)}
    c.select_font_face(kit.FONT, 0, 1); c.set_font_size(15)
    for name, (cam, _) in CAMS.items():
        if not isinstance(cam, tuple):
            continue
        cx, cy, zz = cam
        w, h = 540 / zz, 960 / zz
        if name == "CCTV":
            w, h = 960, 540
        c.set_source_rgb(*cols[name]); c.set_line_width(2.2)
        c.set_dash([6, 4] if name in ("CCTV", "T", "BD") else [])
        c.rectangle(cx - w / 2, cy - h / 2, w, h); c.stroke(); c.set_dash([])
        c.move_to(cx - w / 2 + 4, cy - h / 2 + 16); c.show_text(name)
    c.set_font_size(11); c.select_font_face(kit.FONT, 0, 0)
    for name, (x, f) in M.items():
        if f is None:
            continue
        new = name not in ("throne", "don", "chair1", "client")
        c.set_source_rgb(0.85, 0.1, 0.1) if new else c.set_source_rgb(0.1, 0.1, 0.1)
        c.new_sub_path(); c.arc(x, f, 4.5, 0, 6.3); c.fill()
        c.move_to(x + 6, f + 4); c.show_text(name)
    c.set_source_rgb(0.85, 0.1, 0.1); c.set_line_width(2)
    sx, sf_ = M["socket"]; c.move_to(800, 330); c.line_to(800, 395); c.line_to(sx, 395); c.line_to(sx, sf_ - 12); c.stroke()
    c.restore()
    c.select_font_face(kit.FONT, 0, 1); c.set_font_size(20); c.set_source_rgb(0.1, 0.1, 0.1)
    c.move_to(20, H - 40); c.show_text("E17 shot plan v2 · the room: 11 setups (W E M2 B1 B2 C P R T CCTV BD) · red = NEW mark · "
                                       "red line = the cord to the socket, across the tape (picked 19 Dec)")
    s.write_to_png(out)


def table(out, timing):
    tl = {r["shot"]: r for r in timing["shots"]}
    used = {}
    for sid, (cam, *_r) in SH.items():
        used.setdefault(cam, []).append(sid)
    L = ["# The Big Bang: shot plan v3 (GENERATED by `src/bb_shots.py`; do not edit by hand)", "",
         "19 Dec · script v5, the takes (`bb_timing_v3.json`, **%.2f s**) · before P4 (the talking board). Sheets: "
         "`shots/bb_shots_plan_v3.png` (the room, every room camera and mark, the cord), `shots/bb_shots_sheet_v3.png` "
         "(all %d shots, cast as silhouettes, the machine's state under each). v1 is frozen (`bb_shots_v1.py`, script v3)." %
         (timing["total"], len(SH)), "",
         "**v3 against v2:** script v5: 1.2 is the T0 two-shot (the Client catches fire and stamps it out). "
         "**v2 against v1:** aligned to script v4 (T1 cigar insert; 1.4, 1.5 cut; 10.1 the wide exterior with the smoke); "
         "the three staging picks closed (Tomas, 19 Dec: \"taip\"); the machine's state per shot (ok → amber → red → "
         "destroyed); the cord in every room frame that sees the back wall; a G2 reaction column; M2 ×2.15 → 2.35 and E "
         "×1.82 → 2.10; CCTV as two feeds over the full frame. Assets marked \"(asset)\" come after the board (rule 18).", "",
         "**Rules followed:** the fewest setups, each with one job; the same camera before and after carries an absence "
         "(B1: Don → his shoes; C: the chair → the chair moved; T0: no smoke → smoke); tighter as the tension rises "
         "(M2 → B1 → B2); every reaction faces its target; the same cast on both sides of a cut.", "",
         "## The setups (%d)" % len(used), "", "| Cam | Where | Job | Shots | n |", "|---|---|---|---|---|"]
    for name, (cam, job) in CAMS.items():
        where = "(%d, %d) ×%.2f" % cam if isinstance(cam, tuple) else cam
        L.append("| **%s** | %s | %s | %s | %d |" % (name, where, job, ", ".join(used.get(name, [])), len(used.get(name, []))))
    L += ["", "## The marks", "", "| Mark | (x, plane) | Note |", "|---|---|---|"]
    notes = {"tear": "NEW 2.1", "socket": "**picked 19 Dec**: left of the tape, on the back wall left of the file cabinet (v2: at 575 the cabinet hid it); the cord crosses the line",
             "chair1": "E17: at the back, Don's side (E16's was on the tape)", "chair2": "NEW 3.3: a metre farther", "client_tape": "NEW 5.1", "robot": "canon station; stays until 5.2",
             "robot_socket": "NEW 5.2", "robot_throne": "NEW 9.5", "pam_start": "**NEW, proposal**: Pam starts on Don's side",
             "pam_cross": "NEW 6.2", "sofia": "NEW 4.1", "sofia_w": "9.1 only", "pam_w": "9.3 only",
             "bd_c": "9.4 only", "bd_f": "9.4 only", "client": "E17: 652 (E16 640)", "don": "E17 (16 Dec)"}
    for name, (x, f) in M.items():
        L.append("| %s | (%s, %s) | %s |" % (name, x, f if f is not None else "—", notes.get(name, "canon")))
    L += ["", "## The shots", "", "| Shot | Start | Len | Cam | Size | Machine | In frame | Eyeline / action | Reaction (G2) | Script cam |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for sid, (cam, size, cast, note) in SH.items():
        r = tl[sid]
        who = ", ".join(w for w, _, _ in cast) or "—"
        sc = SCRIPT_CAM.get(sid, "")
        L.append("| %s | %d:%04.1f | %.2f | **%s** | %s | %s | %s | %s | %s | %s |" % (sid, r["t"] // 60, r["t"] % 60, r["len"],
                 cam, size, MACHINE[sid], who, note, REACT.get(sid, "—"),
                 ("~~%s~~ → %s" % (sc, cam)) if sc and sc != cam and not cam.startswith("EXT") else sc))
    L += ["", "## Closed (Tomas, 19 Dec: \"taip\")", "",
          "1. **The socket** left of the tape at the back wall; the cord runs along the wall across the line (drawn in "
          "every room frame that sees the back wall).",
          "2. **Pam starts on Don's side** (pam_start, by the throne) and crosses to the Client (6.2).",
          "3. **The robot stays at its station** until 5.2; its 2.3 line is off frame (the board tries a screen insert).",
          "", "## For the board (P4), not decided here", "",
          "- **Two reaction candidates** (REACT, bold): the robot's screen insert at 2.3; the Client looking at Don, then "
          "at Father, at 5.3. The board shows them; S3 decides. The script stays frozen unless the board fails.",
          "- **The script's camera names** are read from this file at P4 (rule 20): T → M2/B1, L → C, R → E, I → B2/P.",
          "- **Assets after the board** (rule 18): the cigar insert, the wide exterior with the smoke (a Gemini brief), the "
          "destroyed machine, CCTV's two feeds as drawn."]
    open(out, "w").write("\n".join(L) + "\n")


def main():
    import bb_scenes as b
    b.times()
    SCRIPT_CAM.update({s["id"]: s["cam"].replace("EXT push", "EXT_P").replace("EXT wide", "EXT_W") for s in b.S})
    assert set(SH) == set(SCRIPT_CAM), set(SH) ^ set(SCRIPT_CAM)
    timing = json.load(open(os.path.join(EP, "bb_timing_v3.json")))
    order = list(SH)
    for sid in order:
        k = order.index(sid)
        MACHINE[sid] = ("ok" if k < order.index("3.1i") else "amber" if k < order.index("5.5")
                        else "red" if k < order.index("8.1") else "destroyed")
    for sid in ("1.1a", "1.1b", "1.2", "1.3", "10.1", "10.2"):
        MACHINE[sid] = "—"
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "bb_shots_plan_v3.png"))
    sheet(os.path.join(OUT, "bb_shots_sheet_v3.png"), timing)
    table(os.path.join(EP, "the-big-bang-shots-v3.md"), timing)
    print("setups:", len({v[0] for v in SH.values()}), "shots:", len(SH))


if __name__ == "__main__":
    main()
