"""Approved. (E16): board v4, act I on the canon room (14 Dec, Tomas "darom"). The shots around Father's 1.4a and 1.6:
1.1 a/b, 1.2, 1.3, 1.4b, 1.5 a/b, 1.7 a/b. Same machine as rv_board4 (night v2, props v2, canon hands, the gates).

Reused, not drawn again: rv_poses.don_sprawl (K1's "asleep across the throne", 28 Nov, silhouette B 2/2) and
don_on_back B (1.2's silhouette 2/2), rv_keys' robot arm and the card wedge, board v3's 1.3 notebook, 1.5 insert and
1.7 two keys. Old-room drawings are moved onto the canon marks by one translation: the old throne (452, 808, 0.60)
onto the canon throne (430, 478, 0.60): same scale, so no rig is rescaled.

  python3 rv_board4_act1.py   ->  ../the-review/rv_board4_act1_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import math
import os
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

import rv_board4 as B
import rv_set_bp as S
import rv_props as pr
import rv_props2 as p2
import rv_hands as rh
import rv_poses as rpo
import rv_keys as rk
import dh_cast as dc
import kit
import canon_enforce as CE
CE.setup()                           # CLAUDE.md: a new drawing script arms STRICT (canon_hands.setup + hooks)
for _job in ("quiet", "fist", "clutch", "pinch"):
    CE.job(_job)                     # the rows this act uses (rules-hands-and-phones, jobs table)

EP = B.EP
CS = B.CS
OLD2NEW = (430 - 452, None)          # x shift; y shift is per layer (the seat or the floor), below
SEAT_NEW = 478 - 98 * 0.60           # ceo_chair's seat top (dh_props: the seat at -98 units)
DY_SEAT = SEAT_NEW - 742             # old seat (rv_keys.SEAT) to the canon seat
DY_FLOOR = 478 - 808                 # old throne floor to the canon throne floor
CAM_T = S.CAMS_V3["T"][0] if isinstance(S.CAMS_V3["T"][0], tuple) else S.CAMS_V3["T"]
CAM_D = (735, 262, 2.0)
CHAIR = S.MARKS["chair"]
PAM_READ = [False]


def _cam(name):
    v = S.CAMS_V3[name]
    return v[0] if isinstance(v[0], tuple) else v


def moved(k, dx, dy, fn):
    k.c.save(); k.c.translate(dx, dy)
    try:
        return fn()
    finally:
        k.c.restore()


# ---- 1.1: frame 0 and its key b (Tomas's grill, 14 Dec, all A): the robot, hidden behind the throne, presses the
# throne's red lever; the seat tips and springs back; the card stays on the crown; only the gripper shows ----------------
THRONE = S.MARKS["throne"]
KNOB = (122, -69)                    # dh_props.ceo_chair's lever knob, chair units (radius 11)
LEAN_B = 0.14                        # key b: the seat tipped toward screen right, where Don lands (DON_FLOOR)


def knob(lean=0.0):
    x, y = KNOB[0] * THRONE[2], KNOB[1] * THRONE[2]
    ca, sa = math.cos(lean), math.sin(lean)
    return (THRONE[0] + x * ca - y * sa, THRONE[1] + x * sa + y * ca)


def gripper(k, lean=0.0, press=0.0, jaw=0.0):
    """the robot's own arm style (rv_keys: thin grey segments, a round joint, small jaws), short: out from behind the
    throne's column, under the seat, its jaws closed on the red knob from above. Drawn in the layer behind the throne,
    so the column hides its root; press pushes the knob down (key b)."""
    c = k.c
    kx, ky = knob(lean)
    tip = (kx + 1, ky - 7 + press)
    root = (THRONE[0] + 40, THRONE[1] - 70)                 # try 2: from behind the back's lower right edge (try 1 came
    elbow = (kx + 18, ky - 16)                              # under the seat, behind Don's shin: the knob unread)
    for (ax, ay), (bx, by) in ((root, elbow), (elbow, (tip[0] - 2, tip[1] - 6))):
        for col, wdt in ((kit.INK, 9), (rk.STEEL, 5.5)):
            c.set_source_rgb(*col); c.set_line_width(wdt); c.set_line_cap(1)
            c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
    kit.ellipse(k, elbow[0], elbow[1], 5.5, 5.5, rk.STEEL_D, 3, shadow=False, lw=1.5)
    for dx, sd in ((-6, -1), (3, 1)):                        # the two jaws, down on the knob's top; jaw > 0 (21 Dec,
        o = sd * 4.5 * jaw                                   # motion, opt-in): spread open before the grip
        kit.cut(k, [(tip[0] + dx + o * 0.4, tip[1] - 6), (tip[0] + dx + 3 + o * 0.4, tip[1] - 6), (tip[0] + dx + 3 + o, tip[1] + 2),
                    (tip[0] + dx + o, tip[1] + 2)], rk.STEEL, lw=1.2, shadow=False)


def s11a():
    def draw(k):
        o = moved(k, OLD2NEW[0], DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=True))
        return {"don": (o["head"][0] + OLD2NEW[0], o["head"][1] + DY_SEAT)}
    return dict(cam=_cam("T"), state=dict(tag="TOMORROW", chair="none"), behind=[lambda k: gripper(k)], draw=draw,
                hands="don: quiet, quiet",
                note="frame 0 (K1): Don asleep across the throne, the report over him; the ticket on the crown; from "
                "behind the throne the robot's gripper closes on the red lever's knob")


ROBOT_PEEK = (466, S.MID, 0.48, 0.30)  # behind the throne (MID plane), leaning screen-right about its wheel: the
                                        # screen out past the back's right edge (x 485 at y 340)
CAM_11C = (500, 392, 4.0)


def robot_peek(k):
    """the robot behind the throne, its screen out past the back's right edge, looking down at Don; drawn only above
    the throne's arm line (y < 380): below it, it is behind the seat and the arm."""
    import robot_ps as rp
    x, f, s, tilt = ROBOT_PEEK
    c = k.c
    c.save(); c.rectangle(0, 0, 2000, 376); c.clip()
    rp.robot(k, x, f, s, arms=((-8, 0), (-8, 0)), tilt=tilt, look=(-1.0, 0.6))
    c.restore()


def s11c():
    def behind(k):
        robot_peek(k)
        gripper(k, 0.0, press=2)

    def draw(k):
        o = moved(k, OLD2NEW[0], DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=True))
        return {"don": (o["head"][0] + OLD2NEW[0], o["head"][1] + DY_SEAT)}
    return dict(cam=CAM_11C, state=dict(tag="TOMORROW", chair="none"), behind=[behind], draw=draw, insert=True,
                hands="don: quiet, -",                     # his other hand is out of the close
                note="close-up: the robot puts its screen out from behind the throne's side, looks at the sleeping "
                "Don, and presses the red lever")


def s11b1():
    """mid-fall: the seat tipped (LEAN_B), the gripper on the pressed knob; Don, still in his sleeping sprawl, thrown off
    the seat's right side: the same rig turned about the seat's right edge and dropped toward his landing mark."""
    def draw(k):
        c = k.c
        px, py = THRONE[0] + 50, SEAT_NEW                   # the seat's right edge
        c.save(); c.translate(px + 84, py + 52); c.rotate(-0.50); c.translate(-px, -py)   # try 3: right, his head inside L; try 2: toward lying
                                                            # head-left (try 1 turned him upright: "standing")
        o = moved(k, OLD2NEW[0], DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=False))
        m = c.get_matrix()
        c.restore()
        dev = m.transform_point(o["head"][0] + OLD2NEW[0], o["head"][1] + DY_SEAT)
        inv = c.get_matrix(); inv.invert()
        return {"don": inv.transform_point(*dev)}
    return dict(cam=B.CAM_L, state=dict(tag="TOMORROW", chair="none", throne_lean=LEAN_B),
                behind=[lambda k: gripper(k, LEAN_B, press=3)], draw=draw,
                hands="don: quiet, quiet; " + B.PAM,
                note="cut to wide (L), mid-fall: the seat tipped, Don thrown off its right side, still asleep")


def s11b():
    def draw(k):
        p2.report(k, B.DON_FLOOR[0] + 70, B.DON_FLOOR[1] + 4, 0.45, u=0.0)
        o = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))
        return {"don": o["head"]}
    return dict(cam=B.CAM_L, state=dict(tag="TOMORROW", chair="none", throne_lean=LEAN_B),
                behind=[lambda k: gripper(k, LEAN_B, press=3)], draw=draw,
                hands="don: quiet, quiet; " + B.PAM,
                note="landed (L, 1.2's frame): the lever pressed, the seat tipped toward him; Don on the floor where it "
                "threw him, the report with him")


ARM_UP = (100, -45)                  # try 3: the fist below the lever (try 2 sat on its rod); 14 Dec: _fit_up() picks
                                     # a pose whose forearm is level at the top (the handle grip's wrist anchor is level)


def _fit_up():
    """Don on his back: the raised arm's pose with the hand high and the forearm level (dry draws)."""
    import cairo
    best = None
    for sh in range(70, 150, 8):
        for el in (-90, -75, -60, 60, 75, 90):
            k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
            got = {}

            def hold(k_, h):
                got["h"] = rh._local(k_, h)
            rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, sh, el), hold=hold)
            x, y, d, w = got["h"]
            n = math.hypot(*d) or 1.0
            score = y + 120 * abs(d[1] / n)
            if x > 470 and (best is None or score < best[0]):           # right of the throne's lever area
                best = (score, (sh, el))
    return best[1]                   # the rig turned a quarter: its right arm out = straight up


# ---- 1.2: Don on his back, the empty cup straight up (canon: a glass along the forearm, `fist`) ----------------------
def s12():
    def draw(k):
        import rv_gemini_hands as gh
        if "D-12" in gh.POSES_ON:                            # 20 Dec (Tomas grill A): his raised cup = the Gemini paint,
            p2.report(k, B.DON_FLOOR[0] + 70, B.DON_FLOOR[1] + 4, 0.45, u=0.0)   # both hands and the mug one cut-out
            o = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, ARM_UP[0], ARM_UP[1]))
            return {"don": o["head"]}
        import da_cups as cups
        import hands_ps as hp
        cups.install()
        p2.report(k, B.DON_FLOOR[0] + 70, B.DON_FLOOR[1] + 4, 0.45, u=0.0)
        def hold(k_, h):                                     # the mug first, then the canon fist round its body
            x, y, d, w = rh._local(k_, h)                    # (Tomas 14 Dec: "Don already held it well lying down":
            fx, fy = x + d[0] * 0.55 * w, y + d[1] * 0.55 * w  # kept, restored after the handle attempt)
            cups.mug(k_, fx, fy + 15 * 0.85, 0.85, handle=1, kind="blue", state="held")   # 4.2's size
            rh.prop(k_, "the empty mug", fx - 14, fy - 8, 28, 28)
            hp.draw(k_, "fist", x, y, w, h["skin"], d, h["arm"])
        o = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, ARM_UP[0], ARM_UP[1]), hold=hold)
        return {"don": o["head"]}
    return dict(cam=B.CAM_L, state=dict(tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands="don: quiet, fist; " + B.PAM, vessel_fist=True,   # Tomas 14 Dec: his fist hold stays                # grill: the seat sprang back, the card on the crown
                note="Don on his back, eyes shut; the empty cup straight up in his fist; the folded report beside him")


# ---- 1.3: Pam reads at the desk; the machine green ------------------------------------------------------------------
def s13():
    def notebook(k):                                        # board v3's plain open notebook (MY GARAGES 3/3 unread)
        c = k.c; x0, y0 = 690, 334
        for sx in (-1, 1):
            kit.cut(k, [(x0, y0 - 9), (x0 + sx * 19, y0 - 11), (x0 + sx * 20, y0 + 10), (x0, y0 + 12)],
                    (0.98, 0.97, 0.92), shadow=False, lw=1.4)
            c.set_source_rgb(0.45, 0.45, 0.5); c.set_line_width(0.7)
            for j in range(4):
                c.move_to(x0 + sx * 4, y0 - 5 + j * 4); c.line_to(x0 + sx * 17, y0 - 6 + j * 4); c.stroke()
    return dict(cam=_cam("D"), state=dict(tag="TOMORROW", chair="none", needle="green"), behind=[], draw=lambda k: (notebook(k), {})[1],
                pam_look=(-0.1, 1.0), pam_face="neutral",
                hands="pam: quiet, quiet", note="Pam reads a plain notebook in her monitor's glow; her mug by the "
                "machine, needle green")


# ---- 1.4b: Father opens the cheap chair on the tape; it rocks on its short leg; Don, flat, looks up at him -------------
FATHER_14B = (545, 476)


def _corner():
    """the top of the chair's back at its screen-left post, in the tilt state (rotated about the left foot)."""
    lx, ly = -34.0, -150.0
    px, py = p2.FOOT_L
    ca, sa = math.cos(p2.TILT), math.sin(p2.TILT)
    rx, ry = px + (lx - px) * ca - (ly - py) * sa, py + (lx - px) * sa + (ly - py) * ca
    return (CHAIR[0] + rx * CS, CHAIR[1] + ry * CS)


def _fit_clutch(target):
    """Father's x and right-arm angles that bring the clutch point onto target (a dry draw; the rig unscaled)."""
    import cairo
    best = None
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
    for sh in range(0, 75, 5):
        for el in (20, 30, 40):                       # try 2: a bent elbow (POLE)
            pose = (-10, 0, sh, el)
            o, held = rh.without_hands(k, lambda: dc.father(k, FATHER_14B[0], FATHER_14B[1], B.F_S, pose=pose), (1,))
            P = rh.clutch(k, held[1])
            dx, dy = target[0] - P[0], target[1] - P[1]
            if best is None or abs(dy) < best[0]:
                best = (abs(dy), FATHER_14B[0] + dx, pose)
    return best[1], best[2]


def s14b():
    fx, pose = _fit_clutch(_corner())                         # a dry fit, before the gate's log opens

    def draw(k):
        h = {}
        B.contact(k, fx, FATHER_14B[1], 34)
        B.contact(k, CHAIR[0], CHAIR[1], 34)
        p2.chair(k, CHAIR[0], CHAIR[1], CS, "tilt")             # on its mark: the thing first
        import rv_gemini_hands as gh
        gem = "F2" in gh.POSES_ON                              # 20 Dec (step 7, G5): both hands = the Gemini paint
        o_f, held = rh.without_hands(k, lambda: dc.father(k, fx, FATHER_14B[1], B.F_S, pose=pose, look=(0.8, 0.6)),
                                     (0, 1) if gem else (1,))
        import canon_hands as ch
        h1 = held[1]
        P = _corner()
        x_, y_, d_, w_ = rh._local(k, h1)
        rh.prop(k, "the chair's back", P[0] - 6, P[1] - 4, 44 * CS, 30)
        if gem:
            gh.lay(k, "F2", fx, FATHER_14B[1], B.F_S)
        else:
            ch.clutch(k, P[0], P[1], w_, h1["skin"], h1["arm"])
        h["father"] = o_f["head"]
        o_d = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0), face="neutral",
                              look=(1.0, 0.6))
        h["don"] = o_d["head"]
        return h
    return dict(cam=B.CAM_L, state=dict(tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands="father: quiet, clutch; don: quiet, quiet; " + B.PAM,
                note="Father opens the cheap chair on the tape by its back; it rocks on the short leg; Don, flat, "
                "looks up at him")


# ---- 1.5 a/b: the insert at the short leg (board v3's 1.5: the Client's hand from the edge, the folded sheet) ---------
LEG = (CHAIR[0] + 38 * CS, CHAIR[1])                          # the short (right) front foot


def _arm_to(k, hand, w, rows, ln=46, a2=8, a1=245.0):
    """the canon tapered arm (arm_taper) from off the frame's bottom-right to `hand`; its hand by kit.HAND."""
    import arm_taper
    import canon_hands as ch
    import client_ob as co
    t1, t2 = math.radians(a1), math.radians(a1 + a2)
    sx = hand[0] - ln * (math.sin(t1) + math.sin(t2)); sy = hand[1] - ln * (math.cos(t1) + math.cos(t2))
    with ch.people(*rows):
        arm_taper.arm(k, sx, sy, a1, a2, co.SKIN, co.SKIN, 7, ln=ln, w=w)


def s15(key):
    import da_cups as cups
    import ob_hands as oh
    w = oh.rig_w("client") * 0.52                          # 14 Dec: the Client's one size (was hand_w(0.52) * 0.8)

    def draw(k):
        if key == "a":                                         # the wedge in the pinch, going in under the leg
            c = k.c
            c.save(); c.translate(LEG[0] + 6, LEG[1] - 2); c.rotate(-0.10)
            p2.wedge(k, 0, 0, CS); c.restore()
            rh.prop(k, "the folded sheet", LEG[0] - 4, LEG[1] - 12, 26, 14)
            import rv_gemini_hands as gh
            if gh.lay_here(k, "C3", "client"):                 # 20 Dec: his push = the Gemini paint (hand and sheet)
                return {}
            _arm_to(k, (LEG[0] + 26, LEG[1] - 2), w, ("pinch", "pinch"))   # try 2: the pinch on the sheet's end,
                                                                          # pushing left along the floor
        else:                                                  # the leg down on the wedge, the hand gone
            p2.wedge(k, LEG[0], LEG[1], CS)
        return {}
    return dict(cam=(LEG[0] + 6, LEG[1] - 40, 6.0), state=dict(tag="TOMORROW", chair="neutral" if key == "a" else "fixed"),
                behind=[], draw=draw, insert=True,
                hands="client: -, pinch" if key == "a" else "client: -, -",
                note=("insert a: the gap under the short leg; the Client's hand from the edge, the folded sheet in "
                      "its pinch" if key == "a" else "insert b: the sheet under the leg, the leg down on it, the hand gone"))


# ---- 1.7 (Tomas B): Father pulls the ticket down by its cord to his height and turns it -----------------------------
CORD_PT = (THRONE[0] - 52 * THRONE[2], THRONE[1] - (404 + 24 * 0.885) * THRONE[2])   # rv_board3.crown's ticket point
FATHER_17 = (492, 478)                 # try 2: left, his right arm in (try 1: cut by the right edge)
POSE_17 = (-120, -30, 4, 0)


def _tip17():
    """a dry draw: where his pinch closes on the cord (user units)."""
    import cairo
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
    o, held = rh.without_hands(k, lambda: dc.father(k, FATHER_17[0], FATHER_17[1], B.F_S, pose=POSE_17), (0,))
    x, y, d, w = rh._local(k, held[0])
    n = math.hypot(*d)
    return (x + d[0] / n * 0.45 * w, y + d[1] / n * 0.45 * w)


def cord_on_crown(tip):
    """the crown's ticket hook drawing the cord instead of the ticket (a prop, part of the throne: try 2, the cord
    drawn with the cast counted as the cast's headroom): from the cord point, taut, to his fingers."""
    import da_layouts as dl
    tx, ty = (tip[0] - THRONE[0]) / THRONE[2], (tip[1] - THRONE[1]) / THRONE[2]

    def ticket(k, style, seed):
        c = k.c
        for col, lw in ((kit.INK, 5.6), (dl.TAG_CORDS["A"][0], 3.0)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
            c.move_to(-52, -404 - 24 * 0.885); c.line_to(tx, ty); c.stroke()
    return ticket


# try 4 (outside review, Tomas "proceed"): the pinch v9 grip closes on the ticket's RIGHT EDGE at mid-height, the palm
# outside the card (the words whole); a hop of ~18 px; the whole figure leaned 4 degrees toward the ticket, about his
# feet; deadpan. Knees, anticipation and the landing are motion (no crouch row in rules-legs): the animation step.
HOP_TARGET = (427, 266)
HOP_LEAN = -0.07                     # radians, toward screen left (the ticket)


def _hop_fit():
    """search the arm pose whose contact point, with the lean, needs a hop nearest 18 px and comes in most from the
    side; then the x that puts the contact on HOP_TARGET (dry draws)."""
    import cairo
    import hands_v9_pinch as h9
    best = None
    for sh in range(-80, -150, -5):
        for el in (-35, -30, -25):                            # try 4c: bent enough for POLE, not over his head (-50..-70)
            pose = (sh, el, 4, 0)
            k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
            c = k.c
            c.translate(FATHER_17[0], FATHER_17[1]); c.rotate(HOP_LEAN); c.translate(-FATHER_17[0], -FATHER_17[1])
            o, held = rh.without_hands(k, lambda: dc.father(k, FATHER_17[0], FATHER_17[1], B.F_S, pose=pose), (0,))
            hx, hy = held[0]["dev"]
            d = held[0]["d"]; n = math.hypot(*d); w = held[0]["w"]
            cx, cy = hx + d[0] / n * h9.RIM_X * w, hy + d[1] / n * h9.RIM_X * w
            lift = cy - HOP_TARGET[1]
            side = abs(d[0] / n)                               # 1: comes in from the side
            score = abs(lift - 18) - 20 * side
            if lift > 8 and (best is None or score < best[0]):
                best = (score, FATHER_17[0] + (HOP_TARGET[0] - cx), lift, pose)
    return best[1], best[2], best[3]


def s17h():
    """the hop (legs row `hop`): the stand legs lifted whole, leaned toward the ticket, the shadow left on the floor;
    deadpan; the canon pinch v9 (grip) on the ticket's right edge."""
    fx, lift, pose = _hop_fit()

    def draw(k):
        import canon_hands as ch
        c = k.c
        B.contact(k, fx, FATHER_17[1], 34 * 0.7)
        import rv_gemini_hands as gh
        gem = "F3h" in gh.POSES_ON                         # 20 Dec (step 7, G1): both hands = the Gemini paint, laid last
        c.save(); c.translate(fx, FATHER_17[1]); c.rotate(HOP_LEAN); c.translate(-fx, -FATHER_17[1])
        o_f, held = rh.without_hands(k, lambda: dc.father(k, fx, FATHER_17[1] - lift, B.F_S, pose=pose,
                                                          look=(-0.8, -0.6)), (0, 1) if gem else (0,))
        if gem:
            rh.prop(k, "the ticket", 370, 229, 57, 53)
            if not gh.DRY[0] and gh.paste_pose(k, "F3h", fx, FATHER_17[1] - lift, B.F_S):
                gh.PASTED.append(("father", "F3h"))
            c.restore()
            return {"father": o_f["head"]}
        c.restore()
        h = held[0]
        x, y, d, w = rh._local(k, h)
        rh.prop(k, "the ticket", 370, 229, 57, 53)
        ch.pinch(k, x, y, w, h["skin"], d, h["arm"], pose="grip")
        import da_hand_gate as g_                               # canon_hands.pinch draws v9 itself: logged as its row
        import hands_v9_pinch as h9
        n = math.hypot(*d)
        tip = (x + d[0] / n * h9.RIM_X * w, y + d[1] / n * h9.RIM_X * w)   # the contact between the two pads
        g_.HANDS.append(dict(g="pinch", at=g_._f(c, x, y), d=d, d_user=d, arm=h["arm"],
                             w=w * c.get_matrix()[0] / g_.S[0], contacts={"pads": g_._f(c, *tip)}))
        return {"father": o_f["head"]}
    return dict(cam=_cam("T"), state=dict(tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands="father: pinch, quiet",
                note="h: one small deadpan hop (%d px), leaned to the ticket; thumb and index on its right edge, the "
                "words whole" % round(lift))


def s17(word):
    tip_ = _tip17()

    def draw(k):
        import hands_ps as hp
        c = k.c
        B.contact(k, FATHER_17[0], FATHER_17[1], 34)
        import rv_gemini_hands as gh
        gem = "F3" in gh.POSES_ON                          # 20 Dec (step 7, G1): both hands = the Gemini paint, laid last
        o_f, held = rh.without_hands(k, lambda: dc.father(k, FATHER_17[0], FATHER_17[1], B.F_S, pose=POSE_17,
                                                          look=(-0.8, -0.2)), (0, 1) if gem else (0,))
        h = held[0]
        x, y, d, w = rh._local(k, h)
        n = math.hypot(*d); ux, uy = d[0] / n, d[1] / n
        tip = (x + ux * 0.45 * w, y + uy * 0.45 * w)       # where thumb and index meet, on the cord
        ts = 0.885 * THRONE[2]
        pr.review_tag(k, tip[0], tip[1] - 20 * ts, ts, word)   # the ticket hangs from his pinch (its loop at the tip)
        rh.prop(k, "the ticket's cord", tip[0] - 8, tip[1] - 8, 16, 16)
        if gem:
            if not gh.DRY[0] and gh.paste_pose(k, "F3", FATHER_17[0], FATHER_17[1], B.F_S):
                gh.PASTED.append(("father", "F3"))
        else:
            hp.draw(k, "pinch", x, y, w, h["skin"], d, h["arm"])
        return {"father": o_f["head"]}
    return dict(cam=_cam("T"), state=dict(tag=None, chair="none"), behind=[], draw=draw,
                crown_fn=cord_on_crown(tip_), hands="father: pinch, quiet",
                note=("a: landed, he yanks the cord: the ticket down at his height: TOMORROW" if word == "TOMORROW" else "b: he has turned it: TODAY; the cord still "
                      "taut to the crown"))


SHOTS = {"1.1a": s11a, "1.1c": s11c, "1.1b1": s11b1, "1.1b2": s11b, "1.2": s12, "1.3": s13, "1.4b": s14b,
         "1.5a": lambda: s15("a"), "1.5b": lambda: s15("b"),
         "1.7h": s17h, "1.7a": lambda: s17("TOMORROW"), "1.7b": lambda: s17("TODAY")}
CAMS = {"1.1a": "T", "1.1c": "T push-in", "1.1b1": "L cut", "1.1b2": "L", "1.2": "L", "1.3": "D", "1.4b": "L", "1.5a": "I", "1.5b": "I", "1.7h": "T", "1.7a": "T", "1.7b": "T"}


def still(sid):
    spec = SHOTS[sid]()
    keep_marks, keep_pam = dict(S.MARKS), S.pam
    S.MARKS.update(spec.get("marks", {}))
    if spec.get("pam_look") or spec.get("after_pam"):
        def pam(k):
            import canon_hands
            import pam_mf as pm
            x, f, s = S.MARKS["pam"]
            S.R.contact(k, x, f, 28)
            with canon_hands.people():
                pm.pam(k, x, f, s, "stand", spec.get("pam_face", "stare"), look=spec.get("pam_look", (-0.6, 0.4)))
            for fn in spec.get("after_pam", []):
                fn(k)
        S.pam = pam
    B.SHOTS[sid] = lambda: spec
    import da_hand_gate as g_
    keep_vf = g_.VESSEL_FIST[0]
    g_.VESSEL_FIST[0] = bool(spec.get("vessel_fist", keep_vf))
    import rv_board3 as b3
    import contextlib
    keep_crown = b3.crown
    if spec.get("crown_fn"):
        @contextlib.contextmanager
        def crown(word):
            import dh_props as dhp
            k0 = dhp._price_tag
            dhp._price_tag = spec["crown_fn"]
            try:
                yield
            finally:
                dhp._price_tag = k0
        b3.crown = crown
    import bp_set as bps
    keep_ficus = bps._ficus
    if spec.get("plant_fade"):                         # opt-in (21 Dec, E16 5.1/2.5): the plant painted at less contrast
        a_ = spec["plant_fade"]

        def ficus(k, *a, **kw):
            c = k.c
            c.push_group()
            try:
                return keep_ficus(k, *a, **kw)
            finally:
                c.pop_group_to_source(); c.paint_with_alpha(a_)
        bps._ficus = ficus
    try:
        return B.still(sid)
    finally:
        S.MARKS.clear(); S.MARKS.update(keep_marks); S.pam = keep_pam; b3.crown = keep_crown; bps._ficus = keep_ficus
        g_.VESSEL_FIST[0] = keep_vf
        B.SHOTS.pop(sid, None)


def sheet(out, sids, title="act I v1"):
    tiles = []
    for sid in sids:
        im, faults, note = still(sid)
        im.save("/tmp/rv_b4_%s.png" % sid)
        tiles.append((sid, im, faults, note))
        print(sid, "faults:", faults or "none")
    tw, th = 270, 480
    n = len(tiles)
    Sh = Image.new("RGB", (20 + n * (tw + 16), 56 + th + 150), (246, 244, 238))
    d = ImageDraw.Draw(Sh)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 16); f = ImageFont.truetype("DejaVuSans.ttf", 11)
    d.text((20, 16), "APPROVED. (E16) board v4 · %s · night" % title + " canon room, real cast, canon hands", fill=(0, 0, 0), font=fb)
    for i, (sid, im, fl, note) in enumerate(tiles):
        x0 = 20 + i * (tw + 16)
        Sh.paste(im.resize((tw, th), Image.LANCZOS), (x0, 50))
        d.text((x0, 50 + th + 6), "%s · %s" % (sid, CAMS[sid]), fill=(0, 0, 0), font=fb)
        for j, ln in enumerate(textwrap.wrap(note, 44)[:5]):
            d.text((x0, 50 + th + 28 + 14 * j), ln, fill=(60, 60, 60), font=f)
        for j, ln in enumerate(textwrap.wrap("; ".join(fl), 44)[:3] or ["gates clear"]):
            d.text((x0, 50 + th + 102 + 14 * j), ln, fill=(170, 30, 30) if fl else (20, 110, 40), font=f)
    Sh.save(out)
    print("wrote", out)


if __name__ == "__main__":
    sids = sys.argv[1:] or list(SHOTS)
    sheet(os.path.join(EP, "rv_board4_act1_v1.png"), sids)
