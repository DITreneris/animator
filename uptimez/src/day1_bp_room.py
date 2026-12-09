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
from charsheets import corp, wrap

mt = film.mt
# Tomas, 9 Dec (grill, pick B): Day One scales people by depth, farther = smaller. The canon's rule ("depth is the
# feet line, not a new scale") stays in bp_set; this is Day One's own. The scale follows the canon floor's own
# perspective: bp_set._floor's seams narrow to 0.58 at y 403 from 1.0 at y 668, which puts the horizon at y ~37.
HORIZON = 37.0
H1 = {"DON": 354, "SOFIA": 339, "PAM": 329, "ROBOT": 371}            # Day One rigs at 1.0, measured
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


NO_PARTITION = True   # Tomas, 9 Dec: "ismesk" - the partition is out; DON 2.0 stands beside Don from frame 0


# The railway, in v3's coordinates inside don_space: moved forward (9 Dec, Tomas: "the train drives through the robot")
# so it runs on the open floor in front of Don's desk and in front of DON 2.0's feet: centre at room (380, 500).
TRACK_BP = (468, 926, 170, 36)
MORNING_SHIFT = 0.25                 # rad: v3's 9:00 stop (1.75) left the cap 114 from his shoulder, out of an arm of 96
HAND_ABOVE = 7                       # the hand ball's centre above the cap's top: touching it (ball radius ~5 + line)
PRESS_LOG = []                       # what the last frame's pressing arms did (for the press check sheet)


def cap_at(ang, pressed):
    """Where train_c puts the button cap's centre at angle ang (v3 coordinates): the same numbers train_c uses."""
    tx, ty, trx, tryy = TRACK_BP
    bx = tx + math.cos(ang - 0.66) * trx
    roof = sb.DESK_TOP - 16 + 2
    return bx, roof - 5 - (3 if pressed else 10)


def zone_b(k, st):
    c = k.c
    if NO_PARTITION:
        st = dict(st, part=1.0)                    # the railway is there from the start, nothing slides
    tx, ty, trx, tryy = TRACK_BP
    if st["train"] is not None and st["don_x"] == sb.DON[0]:
        st = dict(st, train=st["train"] + MORNING_SHIFT)   # 9:00: the car stops within reach of his right hand
    c.save(); don_space(c)
    if st["part"] > 0.5:
        dk.railway(k, tx, ty, trx, tryy, front=False)
    c.restore()
    s = SC["ROBOT"]
    rx, ry = st["rob"]                                      # v3 moves the robot toward Sofía at the machine: she was on its LEFT
    dx, dy = SC["DON"] * (rx - sb.ROB[0]), SC["DON"] * (ry - sb.ROB[1])
    rob_at = (min(ROB_AT[0] - dx, 478), ROB_AT[1] + dy)    # here she is on its RIGHT: the same move, mirrored in x,
                                                            # stopping short of the cabinet so the machine stays in view
    dk.robot(k, rob_at[0], rob_at[1], scale("ROBOT", rob_at[1]), st["rob_pose"], st["rob_eyes"], look=st["rob_look"], tilt=st["rob_tilt"],
             talk=st["rob_talk"], paper=st["rob_paper"], badge="DON 2.0")
    # Don is drawn in v3's own coordinates inside don_space (his scale), so his pressing arm can reach the button on
    # the train the way v3 drew it; the rig's own arm on that side is hidden (9 Dec: three arms). Cold test 9 Dec:
    # without the pressing arm, his "hand still on the button as the train leaves" read as a "ta-da".
    c.save(); don_space(c)
    press = st.get("don_press_am") or st["don_press"]
    old_fn = kit.ARM_FN[0]
    side = 1 if st.get("don_press_am") else -1

    def one_arm(k_, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        if sx * side > 0:
            d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
            return sx + (d(a1)[0] + d(a1 + a2)[0]) * ln, sy + (d(a1)[1] + d(a1 + a2)[1]) * ln
        kit.ARM_FN[0] = old_fn
        try:
            return kit.arm(k_, sx, sy, a1, a2, col, skin, seed, ln, w)
        finally:
            kit.ARM_FN[0] = one_arm
    if press:
        kit.ARM_FN[0] = one_arm
    try:
        film.person(k, "DON", st["don_x"], sb.DON[1], 1.0, pose=st["don_pose"], face=st["don_face"], look=st["don_look"], seed=500)
    finally:
        kit.ARM_FN[0] = old_fn
    kit.desk(k, 320, sb.DESK_TOP, 200, 501)
    kit.rect(k, 326, sb.DESK_TOP + 24, 188, 116, (0.55, 0.40, 0.28), 502)
    btn = None
    if st["part"] > 0.5:
        dk.railway(k, tx, ty, trx, tryy, front=True)
        if st["train"] is not None:
            dk.STYLE[0] = "C"                           # prop sheet pick C v2 (9 Dec)
            try:
                btn = dk.train(k, tx, ty, trx, tryy, st["train"], button_y=sb.DESK_TOP - 16, pressed=st["pressed"], plaque=True)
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
        hx, hy = tgt[0], tgt[1] - HAND_ABOVE
        dist = math.hypot(hx - sx_, hy - sy_)
        a0 = math.degrees(math.atan2(hx - sx_, hy - sy_)); b0 = math.degrees(math.acos(min(1.0, dist / 96.0)))
        a1, a2 = (a0 + b0, -2 * b0) if side == 1 else (a0 - b0, 2 * b0)
        end = kit.arm(k, sx_, sy_, a1, a2, film.don_v4.SHIRT, p["skin"], 508 if side == 1 else 509)
        PRESS_LOG.append(dict(side=side, reach=dist, target=(hx, hy), hand=end, cap=tgt))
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
            sof = P.sofia(k, sx, sf, scale("SOFIA", sf), st["sof_pose"], st["sof_face"], look=st["sof_look"], lag=st["sof_lag"], seed=7, folder=folder)
        finally:
            P.BADGE_HOOK = None
        if st["sof_mug"]:
            hx, hy = sof["hands"][1]
            c.save(); c.translate(hx, hy); c.scale(scale("SOFIA", sf), scale("SOFIA", sf)); dk.mug(k, 4, 8, 1.0, steam=1.0); c.restore()
    px, pf = st["pam"]
    if px != sb.PAM[0]:
        x, f = about_don(px, pf)
        pam = film.person(k, "PAM", x, f, scale("PAM", f), pose=st["pam_pose"], face=st["pam_face"], look=st["pam_look"], seed=44)
        if st.get("pam_mug"):
            hx, hy = pam["hands"][0]
            c.save(); c.translate(hx, hy); c.scale(scale("PAM", f), scale("PAM", f)); dk.mug(k, -6, 8, 1.0, steam=1.0); c.restore()


def frame(W, H, cam, lay, t, gag_f=None, st_over=None, mach=None, sof_pose=None):
    """gag_f: the opening's frame number when Sofía is at the machine (drawn by mt.frame), else None.
    st_over: state keys to replace (the ending's shots); mach: film.MACH keys for this frame; sof_pose: a press pose."""
    setup_gag()
    back, desk = lay
    with film.Looks():
        st = dict(film.av2.state(t))
    if st_over:
        st.update(st_over)
    old_mach = dict(film.MACH)
    if mach:
        film.MACH.update(mach)
    old_press = film.mt.s4.POSES["press"]
    if sof_pose:
        film.mt.s4.POSES["press"] = sof_pose
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    old = (kit.BADGE_HOOK,)
    kit.BADGE_HOOK = sb.person_badge
    try:
        c.save(); bps.room_cam(c, W, H, cam)
        if st["pam"][0] == sb.PAM[0]:
            film.person(k, "PAM", PAM_HOME[0], PAM_HOME[1], SC["PAM"], pose="type" if st["pam_pose"] == "type" else st["pam_pose"],
                        face=st["pam_face"], look=st["pam_look"], seed=44)
        c.restore()
        c.set_source_surface(desk, 0, 0); c.paint()
        if st["pam"][0] == sb.PAM[0] and not st.get("pam_mug"):
            c.save(); bps.room_cam(c, W, H, cam); c.translate(742, 330); c.scale(SC["PAM"], SC["PAM"])
            dk.thermos(k, 0, 0); c.restore()
        if gag_f is not None:
            bps.draw_gag(s, W, H, cam, gag_f)                  # the cabinet, the machine, Sofía, the arm: the opening's own frame
        else:
            c.save(); bps.room_cam(c, W, H, cam); coffee_corner(k, st); c.restore()
        c.save(); bps.room_cam(c, W, H, cam)
        with film.Looks():
            zone_b(k, st)
            people_front(k, st, gag_f is None)
        c.restore()
    finally:
        kit.BADGE_HOOK = old[0]
        film.MACH.clear(); film.MACH.update(old_mach)
        film.mt.s4.POSES["press"] = old_press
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
