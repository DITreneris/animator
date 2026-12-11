"""Day One v4 in the Blueprint office, one system (plan v2, sizes v1, 9 Dec): every piece and person drawn at its own
floor point on the canon's planes, at its own scale (heights measured against the canon). Stills only.
- The room: day1_bp_layers.py in the uptimez checkout (canon bp_set), back and desk layers.
- Pam at home behind the canon desk (694, 418, 0.498), the desk layer over her.
- The coffee corner: cabinet and machine through the gag's geometry about Sofía's machine mark (638, 424), at
  Sofía's scale 0.484; with the opening's frame (mt.frame, ROOM hook) when she is there.
- Zone B about Don (384, 452, 0.624): his desk, the railway and the train as v3 placed them about him.
  DON 2.0 (492, 452, 0.399) on its own; the partition (452-530, feet 470, 174 high) on its own, sliding right.
- Sofía away from the machine and Pam out front: v3's floor points mapped about Don, drawn at their own scales.
python3 day1_bp_room.py out_dir"""
import os
import sys
import math
import cairo
import kit
import anim
import day1_anim_v4 as film
import day1_kit as dk
import day1_sb_v3 as sb
import day1_bp_sheets as bps
import canon_hands
import hands_ps as hp
from charsheets import corp, wrap

# Don's hands are the canon's (Tomas 9 Dec: "plastakas reikia daryti DON"). Rows of docs/rules-hands-and-phones.md:
#   at rest            quiet    hands_ps
#   the press (down)   point_t  hands_ps   fingertip on the cap's top, the forearm solved by two bones of 48
#   train shot, free   palm     hands_ps   palm mid-chest (bt+44, 14 to the arm's side), elbow low
canon_hands.setup(edition="2026-12-10")
import day1_sofia_hands as sofh                      # Sofía's canon hands (Tomas 9 Dec, "tobulinam")
_SOF_RIG = film.mt.SofProxy.sofia


def _sofia_canon(k, x, feet, *a, **kw):
    return sofh.sofia(_SOF_RIG, k, x, feet, *a, **kw)


film.mt.SofProxy.sofia = staticmethod(_sofia_canon)


def gag_jobs(f):
    """Her hands through the opening (the motion test's frame numbers): the press, the hit, the rest."""
    mt = film.mt
    if f < mt.RELEASE0:
        return ("point", "quiet")
    if f < mt.HIT - 1:
        return ("palm", "quiet")                          # let go, on its way back
    if f < mt.END0:
        return ("palm", "palm")                           # both up to her chest
    return ("quiet", "quiet")


TIP = 38.0                         # point_t's fingertip from its wrist point, along the forearm (measured at kit scale 1)
HW = 17 * 1.15                     # the hand width kit.arm passes to its hook (w * 1.15)


def ik_low(shoulder, target, l1=48.0, l2=48.0, side=0):
    """canon_hands.arm_ik: fixed bones, out of reach pulled in to 0.97. side 0: elbow "low"; side +-1: elbow "out",
    away from the body on that screen side (9 Dec, Tomas: the pressing elbows bent in, toward the body). Returns (elbow, hand)."""
    sx, sy = shoulder
    dx, dy = target[0] - sx, target[1] - sy
    r = math.hypot(dx, dy) or 1e-6
    d = min(r, 0.97 * (l1 + l2))
    ux, uy = dx / r, dy / r
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    cands = [(sx + ux * a - uy * h * sg, sy + uy * a + ux * h * sg) for sg in (1, -1)]
    pick = (lambda p: p[1]) if side == 0 else (lambda p: p[0] * side)
    return max(cands, key=pick), (sx + ux * d, sy + uy * d)


def arm_to(k, shoulder, wrist, gest, side, col, skin, seed, hand_dir=None, elbow_out=False):
    """Two bones to the wrist; the canon hand `gest` at its end, along hand_dir if given (a bent wrist), else along
    the forearm. Returns (elbow, wrist, the hand's direction)."""
    e, w = ik_low(shoulder, wrist, side=side if elbow_out else 0)
    a1 = math.degrees(math.atan2(e[0] - shoulder[0], e[1] - shoulder[1]))
    a2 = math.degrees(math.atan2(w[0] - e[0], w[1] - e[1])) - a1
    old = kit.HAND[0]
    kit.HAND[0] = lambda k_, hx, hy, ww, sk, sd, d, sg: hp.draw(k_, gest, hx, hy, ww * 1.25, sk, hand_dir or d, side)
    try:
        kit.arm(k, shoulder[0], shoulder[1], a1, a2, col, skin, seed)
    finally:
        kit.HAND[0] = old
    fx, fy = w[0] - e[0], w[1] - e[1]; n = math.hypot(fx, fy) or 1.0
    return e, w, hand_dir or (fx / n, fy / n)

mt = film.mt
# Tomas, 9 Dec (grill, pick B): Day One scales people by depth, farther = smaller. The canon's rule ("depth is the
# feet line, not a new scale") stays in bp_set; this is Day One's own. The scale follows the canon floor's own
# perspective: bp_set._floor's seams narrow to 0.58 at y 403 from 1.0 at y 668, which puts the horizon at y ~37.
HORIZON = 37.0
H1 = {"DON": 354, "SOFIA": 339, "PAM": 328, "ROBOT": 371}            # rigs at 1.0, measured. PAM: the canon Pam
# (acts_ob / pam_bc in the uptimez checkout, Tomas 9 Dec: "Kanon Pam"), drawn there by day1_bp_layers.py pam
# Heights from the Day One cast's own canon sheet (characters/uptimez-sofia-v4-sheet.png, HEIGHT LINE-UP):
# PAM 1.02, SOFIA 1.02 (same as Pam), DON 1.12. Don anchors the room: 221 at the Blueprint front plane (500).
V4 = {"DON": 1.12, "SOFIA": 1.02, "PAM": 1.02}
REF = {"DON": (221, 500), "SOFIA": (221 * V4["SOFIA"] / V4["DON"], 500), "PAM": (221 * V4["PAM"] / V4["DON"], 500),
       "ROBOT": (148, 500)}


def scale(who, feet):
    h, y0 = REF[who]
    return h / H1[who] * (feet - HORIZON) / (y0 - HORIZON)


SC = {"DON": scale("DON", 452), "SOFIA": scale("SOFIA", 450), "PAM": scale("PAM", 418), "ROBOT": scale("ROBOT", 452)}
DON_AT = (359, 452)                         # 25 left of plan v2: the partition clears the coffee cabinet (512-580)
ROB_AT = (467, 452)
PAM_HOME = (694, 418)
SOF_MACH = (620, 450)                       # clear of Pam's desk (658); off the wall so she is not small (161)
PART = (427, 505, 470, 0)                   # x0, x1, feet, height (set below: hides DON 2.0 with a margin)
PART_TRAVEL = 330
PART = PART[:3] + (round(H1["ROBOT"] * SC["ROBOT"] + (PART[2] - 452) + 10),)


def about_don(x, y):
    s = SC["DON"]
    return DON_AT[0] + s * (x - sb.DON[0]), DON_AT[1] + s * (y - sb.DON[1])


def don_space(c):
    s = SC["DON"]
    c.translate(*DON_AT); c.scale(s, s); c.translate(-sb.DON[0], -sb.DON[1])


def setup_gag():
    bps.S = SC["SOFIA"]
    bps.SOF_MACH = SOF_MACH
    bps.CAB_FEET = 446                      # the cabinet stands free of the wall, on the floor, just behind her feet


def coffee_corner(k, st):
    c = k.c
    c.save(); bps.apply_G(c)
    bps.cabinet(k)
    film.machine(k, film.m.MX, sb.COUNTER, 1.0, st["cm"])
    c.restore()


PAM_OUT = []
# opt-ins for the film after the cold test of 9 Dec (defaults draw as before)
DESK_CANON = [False]           # opt-in: Don's desk in the Blueprint desks' colours (bp_set TOP / FRONT), the same shape
NO_FOLDER = [False]            # Tomas 9 Dec grill A: the folder is out; the mug is the one prop
DON_HX = [None]                # opt-in (any value): his hands' rows by drawing order (the hook's hx is local; a crossed arm has hx < 0). None: as before
DON_JOBS = {}                  # don_pose -> (screen-left job, screen-right job) for his hands; default quiet
ROB_JOBS = {}                  # rob_pose -> (left, right) canon rows for DON 2.0's hands
MUG = [None]                   # (scale, colour): Pam's mug, drawn UNDER her canon layer so her fingers are over it
MUG_D = [(0.98, -0.17)]       # the giving forearm's direction on screen (the film's give pose)
MUG_FN = [None]                # opt-in: fn(k, wrist_x, wrist_y, d, w, skin, arm, s): the canon mug in a CUP_GRIP (da_cups)
PALM_THUMB = -1                # the hand on his chest: thumb UP (Tomas 9 Dec: "nyksti zemyn, turi buti aukstyn"); +1 drew it down
ROB_EVENING = (385, 440)        # room: behind the right end of Don's desk (Tomas 9 Dec: robot hidden by Don and the car)
TRAIN_ONLY_TO_PRESS = True     # the tall APPROVAL car comes in for the 9:00 DING and the 17:00 press only
TRAIN_GONE = (11.2, 22.8)      # v3 seconds: after the morning DING's shot, until it rolls in at 17:00
NO_PARTITION = True   # Tomas, 9 Dec: "ismesk" - the partition is out; DON 2.0 stands beside Don from frame 0


# The railway, in v3's coordinates inside don_space: moved forward (9 Dec, Tomas: "the train drives through the robot")
# so it runs on the open floor in front of Don's desk and in front of DON 2.0's feet: centre at room (380, 500).
TRACK_BP = (468, 926, 170, 36)
MORNING_SHIFT = 0.26                 # rad: v3's 9:00 stop (1.75) left the cap out of reach; with the canon point_t
                                     # (a finger 38 long) this leaves the arm at about 0.8 of its length: bent, not folded
EVENING_STEP = 26                    # 17:00: Don stands this much further from the button (v3 units): the same reason
BUTTON_Y = sb.DESK_TOP + 20           # the car's roof (v3 units): a little under the desk top, so his arm
                                     # reaches down to it bent, not folded at the shoulder (press check v2)
HAND_ABOVE = 7                       # the hand ball's centre above the cap's top: touching it (ball radius ~5 + line)
PRESS_LOG = []                       # what the last frame's pressing arms did (for the press check sheet)


def cap_at(ang, pressed):
    """Where train_c puts the button cap's centre at angle ang (v3 coordinates): the same numbers train_c uses."""
    tx, ty, trx, tryy = TRACK_BP
    bx = tx + math.cos(ang - 0.66) * trx
    roof = BUTTON_Y + 2
    return bx, roof - 5 - (3 if pressed else 10)


def zone_b(k, st):
    c = k.c
    if NO_PARTITION:
        st = dict(st, part=1.0)                    # the railway is there from the start, nothing slides
    tx, ty, trx, tryy = TRACK_BP
    if st["train"] is not None and st["don_x"] == sb.DON[0]:
        st = dict(st, train=st["train"] + MORNING_SHIFT)   # 9:00: the car stops within reach of his right hand
    elif st["don_x"] != sb.DON[0]:
        st = dict(st, don_x=st["don_x"] + EVENING_STEP)
    c.save(); don_space(c)
    if st["part"] > 0.5:
        dk.railway(k, tx, ty, trx, tryy, front=False)
    c.restore()
    s = SC["ROBOT"]
    rx, ry = st["rob"]                                      # v3 moves the robot toward Sofía at the machine: she was on its LEFT
    dx, dy = SC["DON"] * (rx - sb.ROB[0]), SC["DON"] * (ry - sb.ROB[1])
    rob_at = (min(ROB_AT[0] - dx, 478), ROB_AT[1] + dy)    # here she is on its RIGHT: the same move, mirrored in x,
                                                            # stopping short of the cabinet so the machine stays in view
    if st["don_x"] != sb.DON[0]:                            # 17:00: Don steps out to the button; DON 2.0 stands behind
        rob_at = ROB_EVENING                                # him, left and deeper, clear of him and of the cabinet
    if st.get("rob_room"):                                  # opt-in: the film places DON 2.0 in room units
        rob_at = st["rob_room"]
    old_rh = kit.HAND[0]
    rj = ROB_JOBS.get(st["rob_pose"])
    if rj:
        def rob_hand(k_, hx, hy, ww, sk, sd, d, sg):
            job = rj[0 if hx < 0 else 1]
            if job == "rest":                               # CANON.md: the robot has two hands, at rest and the gripper
                return kit.ellipse(k_, hx, hy, ww / 1.15 * 0.6, ww / 1.15 * 0.6, sk, sd, shadow=False, lw=2)   # kit's own ball
            if job == "grip":                               # the canon gripper (bp_hand_sheet._robot_grip), along the forearm,
                import bp_hand_sheet as bh_                  # without the sheet's own arm (the rig's forearm is there)
                c_ = k_.c
                c_.save(); c_.translate(hx, hy); c_.rotate(math.atan2(d[1], d[0])); c_.scale(ww / 22.0, ww / 22.0)
                c_.rectangle(1, -60, 120, 120); c_.clip()
                bh_._robot_grip(c_, -6, 0)
                c_.restore()
                return None
            return hp.draw(k_, job, hx, hy, ww * 1.25, sk, d, -1 if hx < 0 else 1)
        kit.HAND[0] = rob_hand
    try:
        dk.robot(k, rob_at[0], rob_at[1], scale("ROBOT", rob_at[1]), st["rob_pose"], st["rob_eyes"], look=st["rob_look"], tilt=st["rob_tilt"],
                 talk=st["rob_talk"], paper=st["rob_paper"], badge="DON 2.0")
    finally:
        kit.HAND[0] = old_rh
    # Don is drawn in v3's own coordinates inside don_space (his scale), so his pressing arm can reach the button on
    # the train the way v3 drew it; the rig's own arm on that side is hidden (9 Dec: three arms). Cold test 9 Dec:
    # without the pressing arm, his "hand still on the button as the train leaves" read as a "ta-da".
    c.save(); don_space(c)
    press = st.get("don_press_am") or st["don_press"]
    old_fn = kit.ARM_FN[0]
    side = 1 if st.get("don_press_am") else -1
    hide = {side} | ({1} if st.get("don_palm_chest") else set())

    def one_arm(k_, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        if (1 if sx > 0 else -1) in hide and press:
            d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
            return sx + (d(a1)[0] + d(a1 + a2)[0]) * ln, sy + (d(a1)[1] + d(a1 + a2)[1]) * ln
        kit.ARM_FN[0] = old_fn
        try:
            return kit.arm(k_, sx, sy, a1, a2, col, skin, seed, ln, w)
        finally:
            kit.ARM_FN[0] = one_arm
    if press:
        kit.ARM_FN[0] = one_arm
    old_hand = kit.HAND[0]
    hx0 = st["don_x"] if DON_HX[0] is None else 1e9
    n_ = [0]

    def side_(hx):                                          # as before, or (opt-in) by drawing order: left arm, then right
        if DON_HX[0] is None:
            return hx > hx0
        n_[0] += 1
        return n_[0] >= 2
    dj = st.get("don_jobs") or DON_JOBS.get(st["don_pose"], ("quiet", "quiet"))   # don_jobs: opt-in, set by the film
    kit.HAND[0] = lambda k_, hx, hy, ww, sk, sd, d, sg: (lambda rt: hp.draw(k_, dj[1 if rt else 0], hx, hy, ww * 1.25, sk, d, 1 if rt else -1))(side_(hx))
    try:
        film.person(k, "DON", st["don_x"], sb.DON[1], 1.0, pose=st["don_pose"], face=st["don_face"], look=st["don_look"], seed=500)
    finally:
        kit.ARM_FN[0] = old_fn
        kit.HAND[0] = old_hand
    if DESK_CANON[0]:
        TOP, FRONT, DARK = (0.93, 0.89, 0.80), (0.50, 0.44, 0.38), (0.38, 0.33, 0.29)    # as bps.cabinet (bp_set's desks)
        kit.rect(k, 320, sb.DESK_TOP, 200, 26, TOP, 501)
        kit.rect(k, 326, sb.DESK_TOP + 24, 188, 116, FRONT, 502)
        kit.rect(k, 326, sb.DESK_TOP + 24, 188, 9, DARK, 503, shadow=False, lw=1.8)
    else:
        kit.desk(k, 320, sb.DESK_TOP, 200, 501)
        kit.rect(k, 326, sb.DESK_TOP + 24, 188, 116, (0.55, 0.40, 0.28), 502)
    btn = None
    if st["part"] > 0.5:
        dk.railway(k, tx, ty, trx, tryy, front=True)
        if st["train"] is not None:
            dk.STYLE[0] = "C"                           # prop sheet pick C v2 (9 Dec)
            try:
                btn = dk.train(k, tx, ty, trx, tryy, st["train"], button_y=BUTTON_Y, pressed=st["pressed"], plaque=True)
            finally:
                dk.STYLE[0] = None
    p = kit.PEOPLE["DON"]
    # His hand on the button, solved, not typed (Tomas 9 Dec: "the press is never checked, though the coordinates and
    # the force changed"): two bones of 48 from the shoulder to just above the cap; the cap sinks 7 when pressed, so
    # the hand goes down with it. In the train shot the hand stays where the cap was when he pressed (pressing air).
    body_top = sb.DON[1] - 300 * p["h"] + 78
    PRESS_LOG.clear()
    for on, side in ((st.get("don_press_am") and btn is not None, 1), (st["don_press"], -1)):
        if not on:
            continue
        if side == 1:
            tgt = cap_at(st["train"], st["pressed"])
        else:
            at_mark = st["train"] is not None and abs(st["train"] - sb.TRAIN_5PM) < 1e-6
            tgt = cap_at(sb.TRAIN_5PM, st["pressed"] if at_mark else True)
        sx_, sy_ = st["don_x"] + side * 40, body_top + 14
        tip = (tgt[0], tgt[1] - 6.0)                         # the cap's top
        # the finger presses DOWN: the hand mostly vertical, a little along the forearm (a bent wrist, not a pole)
        wrist0 = (tip[0], tip[1] - TIP)
        e0, w0 = ik_low((sx_, sy_), wrist0, side=side)
        fx, fy = w0[0] - e0[0], w0[1] - e0[1]; n = math.hypot(fx, fy) or 1.0
        hx_, hy_ = 0.3 * fx / n, 0.3 * fy / n + 0.7; m_ = math.hypot(hx_, hy_); hand_d = (hx_ / m_, hy_ / m_)
        wrist = (tip[0] - TIP * hand_d[0], tip[1] - TIP * hand_d[1])
        dist = math.hypot(wrist[0] - sx_, wrist[1] - sy_)
        e, w_, d = arm_to(k, (sx_, sy_), wrist, "point_t", side, film.don_v4.SHIRT, p["skin"], 508 if side == 1 else 509, hand_d, elbow_out=True)
        got_tip = (w_[0] + TIP * d[0], w_[1] + TIP * d[1])
        hx, hy = tip
        end = got_tip
        ang = math.degrees(math.atan2(d[0], d[1]))          # 0 = straight down
        PRESS_LOG.append(dict(side=side, reach=dist, target=(hx, hy), hand=end, cap=tgt, finger_angle=ang,
                              elbow_out=(e[0] - sx_) * side > 0))
    if st.get("don_palm_chest") and st["don_press"]:
        arm_to(k, (st["don_x"] + 40, body_top + 14), (st["don_x"] + 14, body_top + 44), "palm", PALM_THUMB, film.don_v4.SHIRT, p["skin"], 510)
    c.restore()
    if st["part"] < 1 and not NO_PARTITION:
        off = PART_TRAVEL * anim.ease(st["part"])
        x0, x1, feet, h = PART
        dk.partition(k, x0 + off, x1 + off, feet - h, feet)


def people_front(k, st, sof_here):
    c = k.c
    if sof_here:
        if tuple(st["sof"]) == tuple(sb.SOF_A):
            sx, sf = SOF_MACH
        else:
            sx, sf = about_don(*st["sof"])
            if tuple(st["sof"]) == tuple(film.SOF_B4):
                sx -= 25                                    # 9:02: outside the railway's left end, not on the track
            if st["sof"][0] > 400:                          # at the robot in v3: here she stands on its right, in front of the
                sx = 525                                    # coffee cabinet, clear of Don and of DON 2.0
        bps.cabinet  # noqa
        P = mt.SofProxy
        P.BADGE_HOOK = lambda k_, bt, seed: sb.day1_sticker(k_, 2, bt + 30)
        try:
            folder = "tuck" if st["sof_named"] in ("stand", "tuck", "mug") else ("offer" if st["sof_named"] == "offer" else "none")
            if NO_FOLDER[0]:
                folder = "none"
            sof = P.sofia(k, sx, sf, scale("SOFIA", sf), st["sof_pose"], st["sof_face"], look=st["sof_look"], lag=st["sof_lag"], seed=7, folder=folder,
                          mug=bool(st["sof_mug"]) and (st["sof_pose"] == "mug" or ((MUG[0] or MUG_FN[0]) and st["sof_pose"] == anim.key(film.mt.s4.POSES["mug"]))))
        finally:
            P.BADGE_HOOK = None
        if st["sof_mug"] and st["sof_pose"] != "mug" and not ((MUG[0] or MUG_FN[0]) and st["sof_pose"] == anim.key(film.mt.s4.POSES["mug"])) and MUG_FN[0]:
            hx, hy = sof["hands"][sofh.MUG_HAND[0]]                # (her arm on its way: the canon grip at that wrist)
            s_ = scale("SOFIA", sf)
            c.save(); c.translate(hx, hy); c.scale(s_, s_)
            MUG_FN[0](k, 0, 0, (-1.0, 0.0), 15 * 1.15 * 1.25, sofh.SKIN, 1, 1.7); c.restore()
        elif st["sof_mug"] and st["sof_pose"] != "mug" and not MUG_FN[0] and not (MUG[0] and st["sof_pose"] == anim.key(film.mt.s4.POSES["mug"])):
            hx, hy = sof["hands"][sofh.MUG_HAND[0]]
            ms, mcol = MUG[0] if MUG[0] else (1.0, (1, 1, 1))
            c.save(); c.translate(hx, hy); c.scale(scale("SOFIA", sf), scale("SOFIA", sf)); dk.mug(k, 4 if not MUG[0] else -19.5 * ms + 1.5, 8 if not MUG[0] else 13 * ms, ms, steam=1.0, col=mcol, rim=bool(MUG[0])); c.restore()
    PAM_OUT.clear()
    px, pf = st["pam"]
    if px != sb.PAM[0]:
        PAM_OUT.append(about_don(px, pf))                   # drawn by frame() as the canon layer, in front


def pam_pose(st):
    """Day One's Pam poses as the canon rig's arms: typing = the canon's "empty" (hands on the desk)."""
    name = st["pam_pose"]
    if name == "type":
        return "empty"
    if name in kit.ARM_POSES:
        return list(kit.ARM_POSES[name])
    return "stand"


def pam_canon(W, H, cam, x, feet, st):
    """The canon Pam for this frame, from the uptimez checkout: (surface, hands in pixels)."""
    import json, subprocess, tempfile
    d = tempfile.mkdtemp(prefix="pam_")
    spec = dict(x=x, feet=feet, s=scale("PAM", feet), pose=pam_pose(st), face=st["pam_face"], look=list(st["pam_look"]))
    if st.get("pam_mouth"):
        spec["mouth"] = st["pam_mouth"]                     # opt-in: a viseme for her one word
    if st.get("pam_jobs"):
        spec["jobs"] = list(st["pam_jobs"])                 # opt-in: her canon rows (left, right), e.g. a point
    if st.get("pam_mug") and MUG_FN[0]:
        spec["hide"] = "right"                              # her mug hand is the canon CUP_GRIP, drawn by the film
    open(os.path.join(d, "spec.txt"), "w").write(json.dumps(dict(cam=list(cam), spec=spec)))
    subprocess.run(["python3", bps.LAYERS, "pam", d, str(W), str(H), str(bps.HI[0]), os.path.join(d, "spec.txt")], check=True,
                   env=dict(os.environ, UPTIMEZ_SRC=bps.UPTIMEZ_SRC), capture_output=True)
    return bps.hi(cairo.ImageSurface.create_from_png(os.path.join(d, "pam_0.png"))), json.load(open(os.path.join(d, "pam_hands.json")))[0]


def frame(W, H, cam, lay, t, gag_f=None, st_over=None, mach=None, sof_pose=None):
    """gag_f: the opening's frame number when Sofía is at the machine (drawn by mt.frame), else None.
    st_over: state keys to replace (the ending's shots); mach: film.MACH keys for this frame; sof_pose: a press pose."""
    setup_gag()
    back, desk = lay
    with film.Looks():
        st = dict(film.av2.state(t))
    if TRAIN_ONLY_TO_PRESS and TRAIN_GONE[0] <= t < TRAIN_GONE[1]:
        st["train"] = None                                  # between the presses the train is off shot (Tomas 9 Dec, A)
    if st_over:
        st.update(st_over)
    old_mach = dict(film.MACH)
    if mach:
        film.MACH.update(mach)
    old_press = film.mt.s4.POSES["press"]
    if sof_pose:
        film.mt.s4.POSES["press"] = sof_pose
        sofh.JOBS[0] = ("palm", "quiet")                  # E2: the hand that reaches for the cup, then lets go
    s = bps.hi(cairo.ImageSurface(cairo.FORMAT_ARGB32, W * bps.HI[0], H * bps.HI[0]))
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    old = (kit.BADGE_HOOK,)
    kit.BADGE_HOOK = sb.person_badge
    try:
        if st["pam"][0] == sb.PAM[0]:
            ps_, _ = pam_canon(W, H, cam, PAM_HOME[0], PAM_HOME[1], st)
            c.set_source_surface(ps_, 0, 0); c.paint()
        c.set_source_surface(desk, 0, 0); c.paint()
        if st["pam"][0] == sb.PAM[0] and not st.get("pam_mug"):
            c.save(); bps.room_cam(c, W, H, cam); c.translate(742, 330); c.scale(SC["PAM"], SC["PAM"])
            dk.thermos(k, 0, 0); c.restore()
        if gag_f is not None:
            sofh.JOBS[0] = gag_jobs(gag_f)
            try:
                bps.draw_gag(s, W, H, cam, gag_f)
            finally:
                sofh.JOBS[0] = None                  # the cabinet, the machine, Sofía, the arm: the opening's own frame
        else:
            c.save(); bps.room_cam(c, W, H, cam); coffee_corner(k, st); c.restore()
        c.save(); bps.room_cam(c, W, H, cam)
        with film.Looks():
            zone_b(k, st)
            people_front(k, st, gag_f is None)
        c.restore()
        if PAM_OUT:
            x, f = PAM_OUT[0]
            ps_, hands = pam_canon(W, H, cam, x, f, st)
            if st.get("pam_mug") and MUG_FN[0]:
                c.set_source_surface(ps_, 0, 0); c.paint()          # her layer (that hand left out), then the canon hold
                (hx, hy) = max(hands, key=lambda h: h[0])
                sc = scale("PAM", f) * cam[2]
                MUG_FN[0](k, hx, hy, MUG_D[0], 15 * 1.15 * 1.25 * sc, kit.PEOPLE["PAM"]["skin"], 1, 1.7 * sc)
                ps_ = None
            elif st.get("pam_mug") and MUG[0]:
                (hx, hy) = max(hands, key=lambda h: h[0])           # the hand toward Sofía
                sc = scale("PAM", f) * cam[2]
                ms, mcol = MUG[0]
                c.save(); c.translate(hx, hy); c.scale(-sc, sc)     # mirrored: the handle in her hand, the mug toward Sofía
                dk.mug(k, -19.5 * ms, 13 * ms, ms, steam=1.0, col=mcol, rim=True); c.restore()
            if ps_ is not None and st.get("pam_step") is not None:     # opt-in: she arrives on the `front` row (rules-legs)
                import on4_scenes as o4_
                z_ = cam[2]
                sx_, sy_ = W / 2 + (x - cam[0]) * z_, H / 2 + (f - cam[1]) * z_
                s_ = scale("PAM", f) * z_ * 0.25                        # 0.25: the row's bob a quarter (no pop when she stops)

                def paint_(fy):
                    c.set_source_surface(ps_, 0, fy - sy_); c.paint()
                o4_.stepped(paint_, k, sx_, sy_, s_, 0.40 * H1["PAM"] / 0.25, st["pam_step"], lift=9.0 / 0.25)
            elif ps_ is not None:
                c.set_source_surface(ps_, 0, 0); c.paint()
            if st.get("pam_mug") and not MUG[0] and not MUG_FN[0]:
                (hx, hy) = hands[0]
                sc = scale("PAM", f) * cam[2]
                c.save(); c.translate(hx, hy); c.scale(sc, sc); dk.mug(k, -6, 8, 1.0, steam=1.0); c.restore()
    finally:
        kit.BADGE_HOOK = old[0]
        film.MACH.clear(); film.MACH.update(old_mach)
        film.mt.s4.POSES["press"] = old_press
        sofh.JOBS[0] = None
    return s


def sheets(d):
    os.makedirs(d, exist_ok=True)
    out = []
    W, H = 960, 540
    cam = (480, 270, 1.0)
    lay = bps.layers(W, H, [cam])[0]
    f = frame(W, H, cam, lay, 4.0, gag_f=0)
    Z = 1.2
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * Z) + 40, int(H * Z) + 140)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · heights from the v4 sheet (Pam = Sofía, Don x1.10)", 20, 50, 28, kit.INK, True)
    wrap(c, "9:00, frame 0. No partition: DON 2.0 beside Don from the start. Scales follow the canon floor's perspective (horizon y 37): Don %d at his desk (452), "
            "Sofía %d at the machine (450) and %d at 9:02 (508), Pam %d behind her desk, DON 2.0 %d."
            % (H1["DON"] * SC["DON"], H1["SOFIA"] * SC["SOFIA"], H1["SOFIA"] * scale("SOFIA", 508), H1["PAM"] * SC["PAM"],
               H1["ROBOT"] * SC["ROBOT"]), 20, 82, 16, int(W * Z))
    c.save(); c.translate(20, 118); c.scale(Z, Z); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
    p = os.path.join(d, "day1_bp_room_v6.png"); s.write_to_png(p); out.append(p)
    W, H = 540, 960
    setup_gag()
    gx, gy = bps.G(mt.CAM[0], mt.CAM[1])
    shots = [("CAM01 · coffee, 9:00", (622, 360, 2.6), 4.0, 0),
             ("CAM02 · the gag at contact", (gx, gy, mt.CAM[2] / SC["SOFIA"]), 4.0, mt.HIT - 1),
             ("CAM03 · 9:02 Sofía and Don", (335, 380, 2.6), 4.0, None),
             ("CAM04 · 9:10 Pam points at DON 2.0", (528, 330, 1.24), 9.8, None)]
    lays = bps.layers(W, H, [cm for _, cm, _, _ in shots])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4 * 270 + 5 * 14, 480 + 84)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "Four cameras, 270 px (feed size)", 14, 30, 20, kit.INK, True)
    for i, ((lbl, cm, t, gf), lay) in enumerate(zip(shots, lays)):
        f = frame(W, H, cm, lay, t, gag_f=gf)
        f.write_to_png(os.path.join(d, "day1_bp_cam%d_540.png" % (i + 1)))
        x = 14 + i * (270 + 14)
        c.save(); c.translate(x, 70); c.scale(0.5, 0.5); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(12); c.move_to(x, 58); c.show_text(lbl)
    p = os.path.join(d, "day1_bp_cams_v6.png"); s.write_to_png(p); out.append(p)
    return out


if __name__ == "__main__":
    for p in sheets(sys.argv[1] if len(sys.argv) > 1 else "."):
        print(p)
