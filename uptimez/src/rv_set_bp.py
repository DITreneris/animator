"""Approved. (episode 16): the set moved onto the canon room (14 Dec, Tomas "A) ir pasidarome visa kadruote ir kameras
susistatom, kitaip nebus").

Why: board v3 stood on animator's front desk v4 (fs_set4): a closed counter to the floor, Pam's head 53 units over its
top ("sulindusi i stala"), S6 cameras at zoom 1.9-2.7 at counter height, half the frame a flat beige wall, no floor and
no depth. The canon room is the Blueprint (DITreneris/uptimez the-blueprint/set-16x9.md, bp_set.py, locked; Tomas 9 Dec:
"yra stalas, musu kanonas"), seen in 9:16 through pt_room.view as Prompt Telephone and Saved to Cloud do.

The lock is kept: nothing of the room moves, nothing is added to its wall. This episode's props stand on its plan:
  MARKS      the throne, the tape line, Father's folding chair, the coffee machine and Pam's mug on the desk, the
             robot's station, the Client at the desk's front: world units of the Blueprint (F 400; planes BACK 418,
             MID 458, FRONT 500); the zones are the canon's (A 0-280, B 280-570, C 570-960)
  CAMS       the 9:16 setups (cx, cy, zoom), zoom >= 1.8 (below it the frame shows above the wall)
  python3 rv_set_bp.py   ->  ../the-review/rv_set_bp_v1.png (the plan with the camera frames, and each camera's still)
Day colours on this first sheet; the canon night (bp_frame's grade, bp_still_night) comes after the marks are approved.
"""
import math
import os

import cairo

import kit
from kit import Ctx
import bp_set as bs
import pt_room as R

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
F, BACK, MID = bs.F, bs.BACK, bs.MID
FRONT = 500                            # the plane (bp_set.FRONT is also the counter front colour, defined later in that file)

MARKS = {
    "throne": (430, 478, 0.60),          # zone B, the irony; Don's home (476, FRONT) beside it; under the portrait
    "tape": (603, F),                     # the line at the wall: between the shredder (556) and the desk's left end (658)
    "chair": (603, 470, 0.60),            # Father's folding chair ON the tape (decided 28 Nov: the owner straddles both)
    "machine": (800, bs.TOP_FRONT - 8, 0.62),   # on the desk, Mom's half (she is not in the episode), at Pam's elbow
    "mug": (752, bs.TOP_FRONT - 8),       # Pam's mustard mug, between her monitor and the machine
    "robot": (248, MID, 0.48),            # its station: the canon home, in A by the glass door
    "client": (640, MID, 0.52),           # the customer side, at the desk's left front
    "pam": (694, BACK, 0.62),             # the canon place (pt_loop.PAM_W: kit's Pam at 0.62 = the canon Pam's size)
}

CAMS = {                                  # name: ((cx, cy, z), its job)
    "W": ((470, 300, 1.80), "throne master: portrait, throne, Don's home, the tape, Father's chair"),
    "R": ((230, 300, 1.80), "the robot's corner: the glass door (the night cue), its station, the ficus"),
    "T": ((440, 360, 2.60), "throne close: Don and the throne, the ticket at the crown"),
    "L": ((520, 430, 2.20), "low, from Don's place on the floor: Father enters big over him"),
    "E": ((700, 320, 1.80), "desk end: the tape, the desk's left end, the Client in front, Pam, the machine"),
    "D": ((735, 262, 2.00), "the desk (Saved to Cloud's CAM_DESK, approved): Pam, her monitor, the machine, the mug"),
}


PROPS_V2 = [False]      # opt-in (14 Dec, props v2): rv_props2's chair and machine on their marks; False draws v1
PROPS_STATE = {"chair": "neutral", "needle": "green", "t": 0.4, "tag": "TODAY"}   # chair "none": not drawn (someone
EXTRA_BEHIND = []       # opt-in (board v4): draw(k) callables drawn with Pam, behind the front props (the robot behind the throne)


def props(k):
    """the episode's props on the canon plan, in the room's planes."""
    import dh_props as dhp
    import rv_props as pr
    import ps_set as pss
    import da_cups as cups
    back, front = [], []

    def tape(k_):
        keep = pss.LINE_X, pss.F
        pss.LINE_X, pss.F = MARKS["tape"][0], F
        try:
            pss.tape_line(k_)
        finally:
            pss.LINE_X, pss.F = keep

    def throne(k_):
        x, f, s = MARKS["throne"]
        R.contact(k_, x, f, 60)
        dhp.ceo_chair(k_, x, f, s, lean=PROPS_STATE.get("throne_lean", 0.0))   # opt-in (E16 1.1b): the seat tipped

    def chair(k_):
        x, f, s = MARKS["chair"]
        R.contact(k_, x, f, 34)
        if PROPS_V2[0]:
            import rv_props2 as p2
            if PROPS_STATE["chair"] == "none":                  # carries it, or sits on it (drawn by his pose)
                return
            p2.chair(k_, x, f, s, PROPS_STATE["chair"])
        else:
            pr.folding_chair(k_, x, f, s, "open")

    def machine(k_):
        x, y, s = MARKS["machine"]
        if PROPS_V2[0]:
            import rv_props2 as p2
            p2.machine(k_, x, y, s, PROPS_STATE["needle"], t=PROPS_STATE["t"])
        else:
            dhp.coffee_machine(k_, x, y, s, state="ok")

    def mug(k_):
        if PROPS_V2[0] and PROPS_STATE.get("mug") == "none":   # board v4: after 3.7 the mug is in the Client's fist
            return
        cups.install()
        cups.mug(k_, MARKS["mug"][0], MARKS["mug"][1], cups.MUG_FLOOR * 0.8, handle=-1, kind="mustard", state="rest")

    return dict(floor=[tape], on_desk=[mug, machine], front=[chair, throne])


def pam(k):
    import canon_hands
    import pam_mf as pm
    x, f, s = MARKS["pam"]
    R.contact(k, x, f, 28)
    with canon_hands.people():
        pm.pam(k, x, f, s, "stand", "stare", look=(-0.6, 0.4))


def scene(k, cam):
    """the room under cam with the props and Pam (the clean set: no one else)."""
    import dh_props as dhp
    import rv_board3 as b3                                       # the REVIEW ticket at the crown (D4 A), name badges off
    P = props(k)
    c = k.c
    c.save(); R.view(c, *cam)
    with b3.look(PROPS_STATE.get("tag", "TODAY") if PROPS_V2[0] else "TODAY"):
        keep = bs._ficus

        def ficus_then_tape(k_):                                # the tape lies on the floor: after the floor and the mat
            keep(k_)
            for fn in P["floor"]:
                fn(k_)
        bs._ficus = ficus_then_tape
        try:
            R.room(k, behind=[pam] + list(EXTRA_BEHIND), on_desk=P["on_desk"], front=P["front"], chairs=(True, False))
        finally:
            bs._ficus = keep
    c.restore()


def still(cam, out=None):
    import rv_scale
    s = rv_scale.surf(cairo.FORMAT_RGB24)                # 21 Dec: 540 x 960, or natively 2x for the master
    k = Ctx(cairo.Context(s), 0)
    k.c.set_source_rgb(1, 1, 1); k.c.paint()
    scene(k, cam)
    if out:
        s.write_to_png(out)
    return s


def plan(out):
    """the whole room (the canon's S0 span) with each camera's 9:16 frame drawn on it."""
    W, H = 1440, 900
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); k = Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    z = 1.4
    c.save(); c.translate(W / 2, 330); c.scale(z, z); c.translate(-480, -270)
    P = props(k)
    import rv_board3 as b3
    with b3.look("TODAY"):
        R.room(k, behind=[pam], on_desk=P["on_desk"], front=P["front"] + P["floor"], chairs=(True, False))
    cols = {"W": (0.85, 0.10, 0.10), "R": (0.10, 0.45, 0.85), "T": (0.85, 0.50, 0.05), "L": (0.55, 0.10, 0.65),
            "E": (0.05, 0.55, 0.25), "D": (0.10, 0.10, 0.10)}
    c.select_font_face(kit.FONT); c.set_font_size(15)
    for name, ((cx, cy, zz), _) in CAMS.items():
        w, h = 540 / zz, 960 / zz
        c.set_source_rgb(*cols[name]); c.set_line_width(2.2)
        c.rectangle(cx - w / 2, cy - h / 2, w, h); c.stroke()
        c.move_to(cx - w / 2 + 4, cy - h / 2 + 16); c.show_text(name)
    c.restore()
    s.write_to_png(out)


def sheet(out):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs("/tmp/rv_set_bp", exist_ok=True)
    plan("/tmp/rv_set_bp/plan.png")
    tiles = []
    for name, (cam, job) in CAMS.items():
        p = "/tmp/rv_set_bp/%s.png" % name
        still(cam, p); tiles.append((name, cam, job, p))
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
    except Exception:
        f = fb = ImageFont.load_default()
    pl = Image.open("/tmp/rv_set_bp/plan.png").convert("RGB").resize((1080, 675))
    tw, th = 300, 533
    S = Image.new("RGB", (max(1120, 20 + len(tiles) * (tw + 20)), 60 + 675 + 40 + th + 90), (246, 244, 238))
    d = ImageDraw.Draw(S)
    d.text((20, 18), "APPROVED. (E16) on the canon room (the Blueprint, locked): the plan, the 9:16 cameras, the props "
           "on their marks · day colours (night after the marks are approved) · v1", fill=(0, 0, 0), font=fb)
    S.paste(pl, (20, 52))
    y0 = 52 + 675 + 30
    for i, (name, cam, job, p) in enumerate(tiles):
        x = 20 + i * (tw + 20)
        S.paste(Image.open(p).convert("RGB").resize((tw, th)), (x, y0))
        d.text((x, y0 + th + 6), "%s  %s" % (name, cam), fill=(0, 0, 0), font=fb)
        import textwrap
        for j, ln in enumerate(textwrap.wrap(job, 40)[:3]):
            d.text((x, y0 + th + 30 + j * 17), ln, fill=(40, 40, 40), font=f)
    S.save(out); print("wrote", out)


if __name__ == "__main__" and len(__import__("sys").argv) == 1:
    import rv_board3 as b3
    b3.install()
    sheet(os.path.join(EP, "rv_set_bp_v1.png"))


# ---- cameras v2 (14 Dec, the camera audit 7/10, Tomas "proceed, rekvizitams reikes atskiro lapo") ---------------------
# The props stay on their v1 marks (their places get a sheet of their own); only the cameras' centres and zooms move,
# to the audit's first-try values; D stays locked. Every camera is judged WITH the cast: each person is the episode's
# own rig on his mark, painted as one dark silhouette (shape and size exact, hands not in question); Pam behind the
# desk stays in colour (she is the room's own). Measured on each frame: the cut edges, the headroom and the dead zones.
CAMS_V2 = {
    "W": ((450, 300, 1.80), "throne master"),
    "R": ((175, 300, 1.80), "the robot's corner"),
    "T": ((430, 375, 2.60), "throne close"),
    "L": ((485, 405, 2.20), "Father enters, low, over Don"),
    "E": ((735, 335, 2.00), "desk end: Client, Pam, Don at the machine"),
    "D": ((735, 262, 2.00), "the desk (locked)"),
}


def _don(x, f, pose="stand", look=(0, 0)):
    def d(k):
        import don_ps as dp
        return dp.don(k, x, f, 0.60, pose, "neutral", look)
    return d


def _father(x, f, look=(0, 0)):
    def d(k):
        import dh_cast as dc
        return dc.father(k, x, f, 0.581672, "stand", "hard", look)
    return d


def _robot(x, f):
    def d(k):
        import robot_ps as rp
        return rp.robot(k, x, f, 0.48)
    return d


def _client(x, f, look=(0, 0)):
    def d(k):
        import client_ps as cp
        return cp.client(k, x, f, 0.52, look=look)
    return d


def _don_floor(x, f):
    def d(k):
        import rv_poses as rpo
        return rpo.don_on_back(k, x, f, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))
    return d


CAST_V2 = {                                              # who stands where in each camera (marks: MARKS, the canon homes)
    "W": [("Don", _don(476, FRONT, look=(-0.4, 0)))],
    "R": [("robot", _robot(*MARKS["robot"][:2]))],
    "T": [("Don", _don(476, FRONT, look=(-0.6, -0.2)))],
    "L": [("Don", _don_floor(470, 520)), ("Father", _father(520, MID, look=(-0.6, 0.6)))],
    "E": [("Client", _client(*MARKS["client"][:2], look=(1, 0))), ("Don", _don(770, 484, look=(1, -0.2)))],
    "D": [],
}


def still_v2(name, out):
    """the camera with the room, the props, Pam, and the cast as silhouettes; returns the measured faults."""
    import numpy as np
    cam, _ = CAMS_V2[name]
    base = still(cam)
    sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    boxes = {}
    for who, fn in CAST_V2[name]:
        one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k = Ctx(cairo.Context(one), 0)
        k.c.save(); R.view(k.c, *cam)
        import canon_hands
        with canon_hands.people():
            fn(k)
        k.c.restore()
        a = np.ndarray((960, 540, 4), np.uint8, one.get_data())[:, :, 3]
        ys, xs = np.nonzero(a > 20)
        if len(xs):
            boxes[who] = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        c = cairo.Context(sil); c.set_source_surface(one, 0, 0); c.paint()
    a = np.ndarray((960, 540, 4), np.uint8, sil.get_data())[:, :, 3].copy()
    img = np.ndarray((960, 540, 4), np.uint8, base.get_data())
    m = a > 20
    img[m, 0], img[m, 1], img[m, 2] = 70, 52, 46                 # BGRx: a dark slate silhouette
    base.mark_dirty()
    base.write_to_png(out)
    faults = []
    for who, (x0, y0, x1, y1) in boxes.items():
        if x0 <= 1 or x1 >= 538:
            faults.append("%s cut at the %s edge" % (who, "left" if x0 <= 1 else "right"))
        if y0 <= 1:
            faults.append("%s cut at the top (no headroom)" % who)
        elif y0 < 0.05 * 960:
            faults.append("%s headroom %d px (< 5 %%)" % (who, y0))
        if y0 > 720:
            faults.append("%s in the bottom dead zone" % who)
        if x1 > 470 and y0 < 860 and y1 > 380 and (x1 - max(x0, 470)) > 0.3 * (x1 - x0):
            faults.append("%s in the button column (x > 470)" % who)
    return boxes, faults


def sheet_v2(out):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs("/tmp/rv_set_bp", exist_ok=True)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
    except Exception:
        f = fb = ImageFont.load_default()
    tw, th = 300, 533
    S = Image.new("RGB", (20 + len(CAMS_V2) * (tw + 20), 60 + th + 200), (246, 244, 238))
    d = ImageDraw.Draw(S)
    v3 = CAMS_V2.get("R", ((0, 0, 0),))[0][2] > 2
    d.text((20, 18), ("APPROVED. (E16) cameras v3 (polish of v2)" if v3 else "APPROVED. (E16) cameras v2: the audit's "
           "first-try centres") + " · the cast as silhouettes on their marks · props as v1 (their own sheet next) · day",
           fill=(0, 0, 0), font=fb)
    report = {}
    for i, (name, (cam, job)) in enumerate(CAMS_V2.items()):
        p = "/tmp/rv_set_bp/v2_%s.png" % name
        boxes, faults = still_v2(name, p)
        report[name] = (cam, boxes, faults)
        x = 20 + i * (tw + 20)
        im = Image.open(p).convert("RGB").resize((tw, th))
        dd = ImageDraw.Draw(im)                                  # the dead zones, faint
        dd.rectangle((0, int(720 * th / 960), tw, th), outline=(200, 60, 60))
        dd.rectangle((int(470 * tw / 540), int(380 * th / 960), tw, int(860 * th / 960)), outline=(200, 60, 60))
        S.paste(im, (x, 52))
        d.text((x, 52 + th + 6), "%s  %s" % (name, cam), fill=(0, 0, 0), font=fb)
        import textwrap
        rows = textwrap.wrap(job, 38)[:4]
        for j, ln in enumerate(rows):
            d.text((x, 52 + th + 30 + j * 17), ln, fill=(40, 40, 40), font=f)
        for j, ln in enumerate((faults or ["clean edges, headroom, zones"])[:4]):
            d.text((x, 52 + th + 34 + len(rows) * 17 + j * 17), ln[:42], fill=(170, 30, 30) if faults else (20, 110, 40), font=f)
    S.save(out); print("wrote", out)
    for name, (cam, boxes, faults) in report.items():
        print(name, cam, boxes, faults or "ok")


if __name__ == "__main__" and len(__import__("sys").argv) > 1 and __import__("sys").argv[1] == "v2":
    import rv_board3 as b3
    b3.install()
    sheet_v2(os.path.join(EP, "rv_cams_v2.png"))


# ---- cameras v3 (14 Dec, the v2 review 6.5/10: one polish cycle; the room, the props, the scale, the six cameras kept;
# only centres, zooms and where the cast stands in the frame change) ---------------------------------------------------
CAMS_V3 = {
    "W": ((450, 332, 1.80), "throne master: the logo out (top y 65), Don right of the throne's shape"),
    "R": ((218, 350, 2.15), "the robot's corner: closer (2.15), the robot bigger, less wall"),
    "T": ((436, 398, 2.60), "throne close: Don 6 % right, the portrait plate out of the top"),
    "L": ((545, 400, 1.70), "Father over Don (pick A): 1.70; Don flat along the bottom, Father behind him, clear of the throne"),
    "E": ((705, 330, 1.82), "desk end: wider, left: the Client whole, Pam's face clear, Don beside the machine"),
    "D": ((735, 262, 2.00), "the desk (locked)"),
}
CAST_V3 = {
    "W": [("Don", _don(505, FRONT, look=(-0.4, 0)))],
    "R": [("robot", _robot(*MARKS["robot"][:2]))],
    "T": [("Don", _don(488, FRONT, look=(-0.6, -0.2)))],
    "L": [("Father", _father(520, 470, look=(0.4, 1.0))), ("Don", _don_floor(560, 528))],
    "E": [("Client", _client(*MARKS["client"][:2], look=(1, 0))), ("Don", _don(738, 484, look=(1, -0.2)))],
    "D": [],
}


def sheet_v3(out):
    keep = dict(CAMS_V2), dict(CAST_V2)
    CAMS_V2.clear(); CAMS_V2.update(CAMS_V3); CAST_V2.clear(); CAST_V2.update(CAST_V3)
    try:
        sheet_v2(out)
    finally:
        CAMS_V2.clear(); CAMS_V2.update(keep[0]); CAST_V2.clear(); CAST_V2.update(keep[1])


if __name__ == "__main__" and len(__import__("sys").argv) > 1 and __import__("sys").argv[1] == "v3":
    import rv_board3 as b3
    b3.install()
    sheet_v3(os.path.join(EP, "rv_cams_v3.png"))


def sheet_props_v2(out):
    """cameras v3 as approved, the cast as silhouettes, with props v2 on their marks; then the prop beats: the chair
    neutral / tilt / fixed in E (Father's chair on the tape) and the needle green -> red in D."""
    from PIL import Image, ImageDraw, ImageFont
    PROPS_V2[0] = True
    tiles = []
    keep = dict(CAMS_V2), dict(CAST_V2)
    CAMS_V2.clear(); CAMS_V2.update(CAMS_V3); CAST_V2.clear(); CAST_V2.update(CAST_V3)
    try:
        for name in CAMS_V3:
            p = "/tmp/rv_pv2_%s.png" % name
            _, faults = still_v2(name, p)
            tiles.append((name + " " + str(CAMS_V3[name][0]), p, faults))
        CAST_V2["E"] = []
        for st in ("neutral", "tilt", "fixed"):
            PROPS_STATE["chair"] = st
            p = "/tmp/rv_pv2_E_%s.png" % st
            still_v2("E", p)
            tiles.append(("E · chair " + st, p, []))
        PROPS_STATE["chair"] = "neutral"
        for n in ("green", "red"):
            PROPS_STATE["needle"] = n
            p = "/tmp/rv_pv2_D_%s.png" % n
            still_v2("D", p)
            tiles.append(("D · needle " + n, p, []))
        PROPS_STATE["needle"] = "green"
    finally:
        CAMS_V2.clear(); CAMS_V2.update(keep[0]); CAST_V2.clear(); CAST_V2.update(keep[1])
        PROPS_V2[0] = False
    tw, th = 270, 480
    per = 6
    rows = (len(tiles) + per - 1) // per
    S = Image.new("RGB", (20 + per * (tw + 16), 60 + rows * (th + 70)), (246, 244, 238))
    d = ImageDraw.Draw(S)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18); f = ImageFont.truetype("DejaVuSans.ttf", 13)
    d.text((20, 18), "APPROVED. (E16) cameras v3 with props v2 on their marks (cast as silhouettes) · the prop beats",
           fill=(0, 0, 0), font=fb)
    for i, (lab, p, faults) in enumerate(tiles):
        x0, y0 = 20 + (i % per) * (tw + 16), 56 + (i // per) * (th + 70)
        S.paste(Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS), (x0, y0))
        d.text((x0, y0 + th + 6), lab, fill=(0, 0, 0), font=f)
        d.text((x0, y0 + th + 24), "; ".join(faults)[:40] or "clean edges, headroom, zones",
               fill=(170, 30, 30) if faults else (20, 110, 40), font=f)
    S.save(out)
    print("wrote", out)


if __name__ == "__main__" and len(__import__("sys").argv) > 1 and __import__("sys").argv[1] == "props2":
    import rv_board3 as b3
    b3.install()
    sheet_props_v2(os.path.join(EP, "rv_cams_props_v2.png"))


SHOTS_V1 = {   # the shot plan v1 (14 Dec): camera -> shots (the-review-shotplan-v1.md); I = inserts, no room camera
    "W": "2.1 2.3 5.10 6.1 6.8 6.9 7.1",
    "R": "2.5 2.6 5.1",
    "T": "1.1 1.7 5.7 5.8b 6.2 6.4 6.5 6.6 6.7 6.7b 6.10a 7.2",
    "L": "1.2 1.4a 1.4b 1.6 3.9 5.2 5.3 5.9 5.11 6.3 6.10b",
    "E": "3.1 3.2 3.4 3.6 3.7 4.2 4.2b",
    "D": "1.3 4.4",
}


def plan_v3(out):
    """the whole room with cameras v3's frames and the shots each one carries (shot plan v1)."""
    PROPS_V2[0] = True
    W, H = 1440, 1090
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); k = Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    z = 1.4
    c.save(); c.translate(W / 2, 330); c.scale(z, z); c.translate(-480, -270)
    P = props(k)
    import rv_board3 as b3
    with b3.look("TODAY"):
        R.room(k, behind=[pam], on_desk=P["on_desk"], front=P["front"] + P["floor"], chairs=(True, False))
    cols = {"W": (0.85, 0.10, 0.10), "R": (0.10, 0.45, 0.85), "T": (0.85, 0.50, 0.05), "L": (0.55, 0.10, 0.65),
            "E": (0.05, 0.55, 0.25), "D": (0.10, 0.10, 0.10)}
    c.select_font_face(kit.FONT, 0, 1); c.set_font_size(13)
    for i, (name, ((cx, cy, zz), _)) in enumerate(CAMS_V3.items()):
        w, h = 540 / zz, 960 / zz
        c.set_source_rgb(*cols[name]); c.set_line_width(2.2)
        c.rectangle(cx - w / 2, cy - h / 2, w, h); c.stroke()
        ly = max(cy - h / 2 + 16 + 15 * (i % 2), (60 - 330) / z + 270)   # under the title band (screen y 60)
        c.move_to(cx - w / 2 + 4, ly); c.show_text("%s (%d)" % (name, len(SHOTS_V1[name].split())))
    c.restore()
    c.set_source_rgb(1, 1, 1); c.rectangle(0, 900, W, H - 900); c.fill(); c.rectangle(0, 0, W, 44); c.fill()
    c.set_source_rgb(0, 0, 0); c.set_font_size(16)
    c.move_to(30, 30); c.show_text("APPROVED. (E16) shot plan v1 on cameras v3: the room, each camera's 9:16 frame, its shot count")
    c.set_font_size(13); c.select_font_face(kit.FONT, 0, 0)
    y = 930
    for name, shots in SHOTS_V1.items():
        c.set_source_rgb(*cols[name]); c.move_to(30, y); c.show_text("%s  %s" % (name, shots)); y += 22
    c.set_source_rgb(0, 0, 0)
    c.move_to(30, y); c.show_text("I  1.5 chair leg (paper) · 2.4 POSITION VACANT · 3.3 panel, needle GREEN · 3.5 needle YELLOW · "
                                  "3.8 glug · 5.4 invoice · 5.6 UPTIME · 5.8 SALARY $0 · 5.11b needle ORANGE · 6.9b needle RED")
    s.write_to_png(out)
    PROPS_V2[0] = False


if __name__ == "__main__" and len(__import__("sys").argv) > 1 and __import__("sys").argv[1] == "plan3":
    import rv_board3 as b3
    b3.install()
    plan_v3(os.path.join(EP, "rv_shotplan_v1.png"))


# camera LL (14 Dec, Tomas "daryk mažesnę kamerą žemą", then "įrašyk" on LL-b): the low camera for 1.4a only, Father's
# entrance over Don on the floor (lesson 6, docs/lessons.md 491); rv_cam_low.py drew the choice (rv_cam_LL_v1.png)
CAM_LL = ((520, 415, 1.85), "1.4a only: Father's entrance, low, over Don on the floor")
CAST_LL = [("Father", _father(470, 480, look=(0.6, 1.0))), ("Don", _don_floor(560, 528))]
