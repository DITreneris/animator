"""Day One v4 on the Blueprint office: the film's frames (Tomas 9 Dec grill: B wire then strip, A bubbles placed
by the speaker with a check, A the timing of rough cut 8).

The time map is day1_anim_v4's, unchanged (N 725): the opening (the gag), the middle at v3's times (KEEP), E1 the pour,
the train leaving with the button, E2 the note dropping, the tail. Each frame is day1_bp_room.frame on the room's own
layers, with the board's cameras (day1_bp_board), one fixed camera per shot (v3's 2.5 % push-in is gone: the canon
room is rendered as layers per camera).

Bubbles: v3's texts and times. The box goes where the speaker is in this frame: above the head or beside the mouth,
the first side that keeps it inside the frame and off every face and every other bubble. Cards (9:02, 9:05, 17:00):
the first of a few spots that is clear of faces and bubbles for the card's whole 0.7 s. LOG gets every frame whose
bubble or card could not be placed clear: the gate.
python3 day1_film_bp.py strip OUTDIR        the 10 fps / 4 fps sheets, no video"""
import math, os, sys
import cairo
import kit, anim
import day1_anim_v4 as film
import day1_bp_room as r
import day1_bp_sheets as bps
import day1_bp_board as board
import day1_sb_v3 as sb
from kit import grain

W, H = 540, 960
sb_ = sb
LOG = []
MUTE = [False]                                              # the cold test: no bubbles, cards or DING
_LAY = {}
_CARD = {}


# ------------------------------------------------------------------ what each film frame is
def shot_of(raw):
    for t0, t1, cam, bub, ding in film.SHOTS:
        if t0 <= raw < t1:
            return t0, t1, cam, bub, ding
    return None


# ------------------------------------------------------------------ the cold test's fixes (Tomas 9 Dec grill, all A)
import day1_sofia_hands as sofh
import hands_ps as hp_
SOF_ASK = anim.key((-8, 0, 28, 105))     # 9:05 "Can you help me?": her screen-right palm open toward DON 2.0, now on her right (row palm)
DON_CALL = anim.key((-8, 0, 118, 35))     # grill 19:53 + style test 2/2 (C of four): he hails Pam, arm high, open palm (row palm)
DON_CALL_OLD = anim.key((-8, 0, 55, 40))      # 9:02 "Pam?": his right arm points right and a little up, over DON 2.0's head, at Pam (row point)
ROB_905 = (590, 460)                     # 9:05: DON 2.0 has rolled to Sofía's right, in front of the coffee cabinet:
                                         # its point to Pam's desk crosses nobody (Tomas 9 Dec grill B)
ROB_PAM = (400, 440)                     # grill 18:44 A: after "Pam?" it rolls back behind Don (never across the machine)
ROB_PAM_OLD = (712, 446)                     # beside Pam's desk, past the ending's frame edge (x 659)
ROB_1700 = (535, 452)                    # 17:00: between Don and the cabinet, a little deeper (grill A): overhead line
PAM_GIVE_R = anim.key((-8, 0, 0, 100))  # Pam hands the mug with her screen-right arm bent, at chest height (not stretched)
DON_PROUD = anim.key((-8, 0, -10, -125))  # "Trained it myself.": a thumbs-up in front of his chest (row thumb), not the tie tug
STARTLE = (-8, 0, 38, 45)                 # after the hit: her machine-side arm stays down, the other palm opens out (not clasped, not toward the fist)
MUG_L = (-60, 100, 8, 0)                  # her screen-left hand up in front of her left chest, toward Pam: she takes it there
MUG_LOW = (-14, 40, 10, -62)              # her right forearm across at the waist: the mug held below the sticker
PAM_NEAR = (572, 948)                     # the handover: Pam one step closer to Sofía, so her arm is not stretched
PAM_PT = tuple(int(v) for v in os.environ.get('PAM_PT', '-30,-100,8,0').split(','))
ROB_PT_MIN = 30                          # point_r is (.., 50, 40): at > 60 its point row never drew (found 9 Dec)
PAM_IN = 0.75                            # seconds of her two steps in
PAM_POINT = anim.key(PAM_PT)    # Pam points left, the elbow bent ~40 deg
RED = (0.85, 0.30, 0.35)                 # Pam's thermos red: the mug is hers
ROB_DEEP = (490, 430)                    # 9:02: DON 2.0 a step deeper and right of v3's (467, 452): the point passes in front of it
PAM_CAM = (702, 336, 3.5)                # Pam's singles: her eyes on the upper third (grill A), less blind
TR_CAM = (440, 345, 3.0)                 # the 17:00 press and the train leaving: Don whole (he stands at room x 433), the car big


def _fixed_state(orig):
    def st(t):
        s = dict(orig(t))
        if s["sof_pose"] == "tuck":
            s["sof_pose"] = "stand"                         # no folder: her hands rest
        if s["sof_pose"] == "offer":
            s["sof_pose"] = SOF_ASK                         # she asks DON 2.0 with an open palm
        if s["don_pose"] == sb.DON_WAVE:
            s["don_pose"] = DON_CALL
        if 18.8 <= t < 19.6:
            s["pam_pose"] = PAM_GIVE_R
        if 18.8 <= t < 20.2 and s["pam"][0] != sb.PAM[0]:
            s["pam"] = PAM_NEAR
        if s["don_pose"] == sb.DON_TUG:
            s["don_pose"] = DON_PROUD                     # she stands on Sofía's LEFT here: the right arm goes to her
        if 12.2 <= t < 20.2:
            s["rob_room"] = ROB_905
        s.update(sof_mug=False, pam_mug=False)              # no mug in the film (cold test of rough cut 10: 3/3 confused; Tomas: A)
        if s["sof_pose"] in ("mug", SOF_ASK):
            s["sof_pose"] = "stand"                         # she asks with her words; a raised palm read as DON 2.0's hand (2/3)
        if 18.8 <= t < 20.2:
            s.update(pam_pose=PAM_POINT, pam_face="neutral", pam_jobs=("point", "quiet"))   # her help: the point at Don (the wink is her close-up's)
        if s.get("pam_pose") == "point_l":
            s.update(pam_pose="type")                       # grill 19:53 A: no raised arm in her singles (3/3: a rubber arm off the frame)
        if 18.8 <= t < 20.2:
            u_ = min(1.0, (t - 18.8) / PAM_IN)              # she arrives: two steps onto her mark (rules-legs row `front`)
            if u_ < 1.0:
                s.update(pam=(s["pam"][0] - 58 * (1 - u_), s["pam"][1]), pam_step=3 * math.pi * u_, pam_pose="stand",
                         pam_jobs=("quiet", "quiet"))
        if 17.95 <= t < 18.8:
            s.update(pam_face="wink", pam_look=(-1, 0))     # the close-up: a real one-eye wink with her "Don." (3/3 read a tired blink)
            d_ = t - PAM_LINE[0]                            # "Don.": D-o-n on her own lips (the take is 0.31 s)
            vis_ = "O" if 0.02 <= d_ < 0.14 else ("E" if 0.14 <= d_ < 0.22 else ("C" if 0.22 <= d_ < 0.30 else None))
            if vis_:
                s.update(pam_mouth=vis_)
        if 9.6 <= t < 9.9:
            s.update(train=0.3, pressed=False)
        if 9.7 <= t < 10.5:                                 # grill 19:53: it rolls in over 0.8 s, not 0.5 (2/3: 'the train jumps')
            s.update(train=0.3 + 1.45 * film.ez((t - 9.7) / 0.8))              # the train is there from the wide's first frame (it popped in at 9.9)
        if t >= 20.2:                                       # 17:00: says its line beside Don, then, told "Pam?", rolls off to
            u = film.ez(min(1.0, max(0.0, (t - 22.0) / 0.8)))   # Pam's desk (grill A, 9 Dec): out of the ending's frames
            s["rob_room"] = (ROB_1700[0] + (ROB_PAM[0] - ROB_1700[0]) * u, ROB_1700[1] + (ROB_PAM[1] - ROB_1700[1]) * u)
        if False and 5.6 <= t < 9.6 and not s.get("rob_room"):   # off: with the hail (not a point) DON 2.0 keeps its v3 mark         # back on its v3 mark after the Pam cutaway (the wide keeps it whole)
            s["rob_room"] = ROB_DEEP                        # grill 19:0x A: a step deeper, its head under Don's "Pam?" line
        if 7.6 <= t < 9.6:
            s["don_look"] = (1, 0.1)                        # he looks where he points: at Pam
        if s["rob_pose"] == "wave" and 12.2 <= t < 20.2:
            s.update(rob_pose="point_r", rob_tilt=0.0)      # DON 2.0 points her to Pam
        return s
    return st


def _cups():
    """da_cups as it is on main. Its da_set / da_props imports no longer load on main (client_of cannot patch today's
    client_ob), and the mug and the thumb need only kit: stand-ins carry da_set's mustard (329) and da_props' blue (94)."""
    import sys, types
    if "da_cups" in sys.modules:
        return sys.modules["da_cups"]
    keep = {n: sys.modules.get(n) for n in ("da_set", "da_props")}
    ds = types.ModuleType("da_set"); ds.MUG = (0.86, 0.66, 0.16); ds.MUG_V2 = [False]; ds.pam_mug = None
    dpr = types.ModuleType("da_props"); dpr.BLUE_MUG = (0.36, 0.62, 0.80); dpr.cup_and_saucer_v2 = None; dpr.bow_v2 = None
    sys.modules["da_set"], sys.modules["da_props"] = ds, dpr
    try:
        import da_cups
    finally:
        for n, m in keep.items():
            if m is None:
                sys.modules.pop(n, None)
            else:
                sys.modules[n] = m
    return da_cups


def canon_mug(k, wx, wy, d, w, skin, arm, s):
    """The canon's mug in the canon's hold (CANON.md: da_cups; rules-hands: a mug is held by its handle): Pam's
    mustard mug first, then the CUP_GRIP fist closed on its handle at this wrist, then the thumb along the handle's top
    (da_anim_s7's order). s: 1.7 x the holder's rig scale (da_cups MUG_K); w: cu.hand_w."""
    import hand_lib_v4 as hl
    import hands_lr as lr
    cu = _cups()
    n = math.hypot(*d) or 1.0
    d = (d[0] / n, d[1] / n)
    ang = math.atan2(d[1], d[0])
    side = lr.side(arm, d)
    gx, gy = hl.to_screen("CUP_GRIP", wx, wy, ang, w, side, hl.contact("CUP_GRIP", "handle"))
    away = (1 if d[0] > 0 else -1) if abs(d[0]) > 0.35 else arm
    handle = -away                                            # the mug beyond the hand, its handle toward it
    bx, by = gx - handle * cu.HC * s, gy + 15 * s
    cu.mug(k, bx, by, s, handle=handle, kind="mustard", state="held")
    c = k.c
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(2.2 * s); c.set_line_cap(1)
    for dx in (-6, 5):                                        # hot (da_anim_s7's steam, at this size)
        c.new_path(); c.move_to(bx + dx * s, by - 36 * s)
        c.curve_to(bx + (dx - 6) * s, by - 46 * s, bx + (dx + 6) * s, by - 56 * s, bx + dx * s, by - 68 * s); c.stroke()
    c.set_line_cap(0)
    hl.draw_lr(k, "CUP_GRIP", wx, wy, d, w, skin, arm)
    cu.thumb_on_handle(k, bx, by, s, handle, w, skin)


def _talk(P):
    """v3's mouths from the phonemes (day1_visemes.json) and Sofía's blinks, on this film's rigs: Don through
    av2's own face hook (kit.face_draw, seed 530), Sofía v4 through the same mouth on sofia_v4.face (her mouth sits at
    y + 29 as in v3). The room path had dropped them (rough cut 9: no lip sync). Returns the undo."""
    av2 = film.av2
    if P["kind"] != "mid":
        return lambda: None
    with film.Looks():
        st = av2.state(P["t"])
    av2.ACT.clear(); av2.ACT.update(don_mouth=st["don_mouth"], sof_mouth=st["sof_mouth"], sof_blink=st["sof_blink"])
    kf, s4f = kit.face_draw, film.s4.face

    def sof_face(k, x, y, kind="neutral", look=(0, 0), seed=0):
        s4f(k, x, y, kind, look, seed)
        c = k.c
        if av2.ACT.get("sof_blink") and kind not in ("knowing", "flirty", "closed"):
            for sx in (-17, 17):
                kit.ellipse(k, x + sx, y, 13.5, 13.5, film.s4.SKIN, seed + sx + 70, shadow=False, outline=False)
                c.set_source_rgb(*kit.INK); c.set_line_width(3.5)
                c.arc(x + sx, y - 3, 10, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
        code = av2.ACT.get("sof_mouth", "")
        if code:
            av2.mouth(k, x, y + 29, code, lip_col=film.s4.RED, inner=(0.45, 0.06, 0.08), skin=film.s4.SKIN, seed=seed)
    kit.face_draw = av2._don_face(kf)
    film.s4.face = sof_face

    def undo():
        kit.face_draw, film.s4.face = kf, s4f
        av2.ACT.clear()
    return undo


CAB = [None]


def cab_mug(c, k, cam):
    """Pam's mug, put down on the coffee cabinet before the end, so it stands there at frame 0 too (grill B):
    the canon's mug at rest (da_cups, one size: 1.7 in her units), front right of the cabinet's top."""
    cu = _cups()
    c.save(); c.identity_matrix(); bps.room_cam(c, W, H, cam); bps.apply_G(c)
    cu.mug(k, film.m.MX + 58, sb.COUNTER, 1.7, handle=1, state="rest")
    c.restore()


def gag_jobs(f):
    """Her hands in the opening: the press; then the pressing hand goes back to her side BEFORE the strike, so at the
    contact only her head and the hoop are near the fist (3/3 read 'it hits her hand'); then both palms to her chest."""
    mt = film.mt
    if f < mt.RELEASE0:
        return ("point", "quiet")
    if f < mt.HIT - 1:
        return ("quiet", "quiet")
    if f < mt.END0:
        return ("palm", "palm")
    return ("quiet", "quiet")


PAM_LINE = (18.05, 18.75, "Don.", "pam", "up")  # grill 19:37: Pam's one word, winking in her close-up (take: Secret Santa's "Don...")


def apply_fixes():
    film.sb_state = _fixed_state(film.sb_state)
    if not getattr(film.av2.state, "_wink", False):
        o_state = film.av2.state

        def state(t):                                       # no blink (v2's squint) through her wink: 3/3 read the
            s = o_state(t)                                  # squint there as a tired blink
            sb_ = film.sb_state(t)
            for kx in ("pam_jobs", "pam_step", "pam_mouth"):             # av2.state drops keys it does not know: her rows never arrived
                if sb_.get(kx) is not None:
                    s = dict(s, **{kx: sb_[kx]})
            if sb_.get("pam_step") is not None:
                s = dict(s, pam=sb_["pam"], pam_pose=sb_["pam_pose"])
            dj = r.DON_JOBS.get(film.sb_state(t)["don_pose"])   # the eased pose has its own key: the rows were never
            if dj:                                          # found, and his point and thumb drew as `quiet` (found 9 Dec)
                s = dict(s, don_jobs=dj)
            if 17.95 <= t < 20.2 and s.get("pam_face") == "squint":
                s["pam_face"] = "wink" if t < 18.8 else "neutral"
            return s
        state._wink = True
        film.av2.state = state
    for sh in film.SHOTS:
        if sh[0] == 17.8 and PAM_LINE not in sh[3]:
            sh[3].append(PAM_LINE)
    r.gag_jobs = gag_jobs
    import speech
    speech.series_look()                                   # the series' one bubble look (Tomas 9 Dec, A)
    film.mt.OFF = film.mt.REST                              # after the press: to her side, not across to the machine
    film.m.THICK[0] = True                                  # the fist's links thicker and darker
    r.NO_FOLDER[0] = True
    r.DESK_CANON[0] = True                                  # Don's desk in the Blueprint desks' colours (grill A)
    r.DON_JOBS[DON_CALL] = ("quiet", "palm")
    r.DON_JOBS[DON_PROUD] = ("quiet", "thumb")
    r.DON_HX[0] = 0                                        # the hand hook's x is local: with don_x every hand was the left one (`quiet`)
    film.mt.JUMP = STARTLE
    film.mt.HOOP_TAU[0] = 0.75                             # grill 19:53 A: the hoop answers longer (0/3 named the earring)
    film.mt.STAR[0] = (0.2, 19)                            # the star on the hoop itself, six frames
    film.mt.POSE_FN[0] = lambda f: join_pose(JOIN_K + 1 + f)   # the tail's two frames finish the rise into frame 0
    film.mt.HOOP_AMP[0] = 1.5                              # the hoop swings, but stays on her ear (2/3: 'it floats off')
    film.mt.s4.POSES["mug"] = MUG_LOW                     # the mug below her DAY 1 sticker: hand + sticker read as "a white name card"

    r.ROB_EVENING = ROB_1700
    import day1_kit as dk

    class _RobJobs(dict):                                   # av2 eases the robot's pose into "_anim": read its angles
        def get(self, name, default=None):
            a = dk.ROBOT_POSES.get(name)
            return ("rest", "grip") if a is not None and a[2] > ROB_PT_MIN else default   # the canon's two robot hands (CANON.md)
    r.ROB_JOBS = _RobJobs()
    r.MUG_FN[0] = canon_mug                                 # da_cups: Pam's mustard mug held by its handle (CUP_GRIP)
    sofh.MUG_FN[0] = canon_mug
    sofh.ASK[0] = (SOF_ASK, ("quiet", "palm"))
    board.OVERRIDE[22.8] = TR_CAM
    o_don = film.don_v4.don

    def don_cuffs(*a, **kw):                                # rules-legs `stand`: the figure's own (canon) legs, not the
        kw.setdefault("legs", "cuffs")                      # shipped trouser block (cold test: "a cardboard box")
        return o_don(*a, **kw)
    film.don_v4.don = don_cuffs
    board.TRAVEL = 1.45
    r.TRAIN_GONE = (11.6, 22.8)                             # hidden from the cut after the morning DING, not mid-shot (11.2)


apply_fixes()


JOIN_K = 10                     # grill 19:53 A: the ending's last frames walk into frame 0 (2/3 saw the arm jump)
E2_G = [0]                      # the E2 frame being drawn (set by plan)


def join_pose(i):
    """Step i of JOIN_K + 2 from her hanging arm to frame 0's reach (frame 0 itself is step JOIN_K + 3)."""
    mt = film.mt
    tgt = tuple(a + (b - a) * mt.ez(film.OPEN_F0 / mt.PRESS_F) for a, b in zip(mt.DOWN, mt.PRESS))
    w = (i / (JOIN_K + 3.0)) ** 1.8
    return tuple(a + (b - a) * w for a, b in zip(mt.DOWN, tgt))


def special(tag, u):
    so, mach, pose = board.special(tag, u)
    if tag == "TR":
        so = dict(so, don_palm_chest=False)                 # the free hand hangs: nothing on his chest to read as a cup
    if tag == "E2":                                         # the note falls over 6 frames and lands where it did (the slam)
        slam = min(1.0, max(0.0, (u - 0.37) / 0.17))
        mach = dict(state="waiting" if slam >= 1 else "approved", flap=1.0 - slam)
        if u >= 0.37:                                       # her hand leaves as the note starts to fall (3/3: her hand on the
            reach = (-78, 8, 8, 0)                          # falling note read as "she pulls the sign herself")
            v = film.ez(min(1.0, (u - 0.37) / 0.12))
            pose = tuple(a_ + (b_ - a_) * v for a_, b_ in zip(reach, film.mt.DOWN))
        if u >= 0.45:                                       # her face after the drop: shock, the eyebrow, then back to
            left = (film.E2_N - film.INS_N) - E2_G[0]       # frames to the end of E2
            so = dict(so, sof_face="surprised" if left > JOIN_K + 4 else ("eyebrow" if left > JOIN_K else "neutral"))   # frame 0's calm
            if left <= JOIN_K:
                pose = join_pose(JOIN_K + 1 - left)
    return so, mach, pose


def steam_after(c, cam, u):
    """E2: the poured cup is behind the note now; its steam goes on rising and fades (it was 'gone in one frame')."""
    a = max(0.0, 1.0 - (u - 0.54) / 0.33) if u >= 0.54 else 0.0
    if a <= 0:
        return
    c.save(); bps.room_cam(c, W, H, cam); bps.apply_G(c); c.translate(film.m.MX, sb.COUNTER)
    c.set_source_rgba(1, 1, 1, 0.85 * a); c.set_line_width(4.5); c.set_line_cap(1)
    for i, sx_ in enumerate((-14, 4, 22)):
        ph = u * 9 + i
        c.move_to(sx_, -168); c.curve_to(sx_ + 9 * math.sin(ph), -186, sx_ - 9 * math.sin(ph), -204, sx_ + 4, -224); c.stroke()
    c.restore()


def _unused():
    so = mach = pose = None
    return so, mach, pose


# reframes for the bubbles (rules-bubbles: no wall beside the mouth = move the camera), film only; the board stays
CAM_FIX = {12.2: (532, 415, 2.3),            # Sofía asks DON 2.0 on her right: both, her wall on the left
           14.4: (560, 400, 2.5),            # DON 2.0 points to Pam: the arm across open wall
           9.0: lambda t: PAM_CAM if t < 9.6 else None,
           17.8: PAM_CAM,   # v3's Pam single is back: she looks up at Don's "Pam?"
                                             # and points at DON 2.0 (the reaction in its own shot), then the wide
           22.8: TR_CAM,
           18.8: (484, 365, 3.0),           # the mug from Pam to Sofía: closer, both hands on the mug in frame
                      # "Can you help me?": Sofía centred, wall on her right (left was DON 2.0's face)
           16.8: None,                       # "Perfect." is DON's line (v3): v3's camera about Don, not the board's DON 2.0
           20.2: lambda t: cam_1700(t)}   # v3's switch at 21.9 kept: DON 2.0's
                                             # line in the wide; her "Pam?" closer, DON 2.0 still in frame (both speakers)            # 17:00: one wide with DON 2.0 (behind Don) and Sofía at the machine: both
                                             # speakers in frame for both lines (lesson 266, grill A)


def cam_1700(t):
    """17:00 (grill A): the one shot at x2.5, a slow push from Don + DON 2.0 (its line) to Sofia at the machine (her "Pam?")."""
    u = film.ez(min(1.0, max(0.0, (t - 21.2) / 1.2)))
    return (round(548 + (592 - 548) * u, 1), 372, 2.5)


def gag_cam():
    r.setup_gag()
    gx, gy = bps.G(film.mt.CAM[0], film.mt.CAM[1])
    return (gx, gy, film.mt.CAM[2] / r.SC["SOFIA"])


SIZES = (1.5, 2.5, 3.5)        # three camera sizes for the whole film (grill 18:07, A): outlines differ at most x2.3


def snap(cam):
    return (cam[0], cam[1], min(SIZES, key=lambda z: abs(z - cam[2])))


GRADE_K = 0.5                   # the 17:00 grade at half strength (grill A)


def plan(f):
    """film frame -> dict(kind, cam, t, gag_f, tag, u, grade, raw, shot)."""
    if f < film.OPEN_N:
        return dict(kind="gag", cam=gag_cam(), t=0.45, gag_f=film.OPEN_F0 + f, grade=0.0)
    if f >= film.E2_END:
        return dict(kind="gag", cam=gag_cam(), t=0.45, gag_f=f - film.E2_END, grade=0.0)
    if f >= film.E1_END:
        g = f - film.E1_END
        w = 1 - film.ez(max(0.0, g - film.INS_N) / (film.E2_N - film.INS_N))
        if g < film.INS_N:
            return dict(kind="end", cam=snap(TR_CAM), t=23.5, tag="TR", u=g / film.INS_N, grade=w)
        g2 = g - film.INS_N
        h0 = 30
        u = (g2 if g2 < h0 else (h0 if g2 < h0 + film.E2_HOLD else g2 - film.E2_HOLD)) / film.E2W
        return dict(kind="end", cam=gag_cam(), t=24.9, tag="E2", u=u, grade=w, g2=g2)
    if f >= film.MID_END:
        r.setup_gag()
        mx, my = bps.G(film.m.MX, 700)
        return dict(kind="end", cam=snap((mx + 10, my - 10, 3.0 / r.SC["SOFIA"])), t=24.9, tag="E1", u=(f - film.MID_END) / film.E1_N, grade=1.0)
    raw = film.MID_T[f - film.OPEN_N]
    t = max(math.floor(raw * 12) / 12.0, shot_of(raw)[0])
    t0, t1, cam, bub, ding = shot_of(raw)
    if t0 in CAM_FIX:
        rc = CAM_FIX[t0](t) if callable(CAM_FIX[t0]) else CAM_FIX[t0]
        if rc is None:
            rc = tuple(round(v, 2) for v in board.room_cam(cam(t) if callable(cam) else cam))
    elif t0 in board.OVERRIDE:
        rc = board.OVERRIDE[t0]
    else:
        c = cam(t) if callable(cam) else cam
        rc = tuple(round(v, 2) for v in board.room_cam(c))
    return dict(kind="mid", cam=snap(rc), t=t, raw=raw, shot=(t0, t1, bub, ding), grade=1.0 if raw >= 20.2 else 0.0)


def layers_for(cams):
    need = [c for c in dict.fromkeys(cams) if c not in _LAY]
    for i in range(0, len(need), 12):
        part = need[i:i + 12]
        for c, lay in zip(part, bps.layers(W, H, part)):
            _LAY[c] = lay


# ------------------------------------------------------------------ where the speakers' heads are, on screen
def _scr(cam, x, y):
    return W / 2 + (x - cam[0]) * cam[2], H / 2 + (y - cam[1]) * cam[2]


def heads(st, cam, sof_here=True):
    """who -> (face box (x0, y0, x1, y1), head top (x, y), mouth (x, y), half width), all on screen."""
    out = {}
    def put(who, x, top, h):
        z = cam[2]
        cx, ty = _scr(cam, x, top)
        hw = 0.19 * h * z
        out[who] = ((cx - hw, ty, cx + hw, ty + 0.34 * h * z), (cx, ty), (cx, ty + 0.22 * h * z), hw)
    dx = st["don_x"] + (r.EVENING_STEP if st["don_x"] != sb.DON[0] else 0)
    hx, ht = r.about_don(dx, sb.DON[1] - r.H1["DON"])
    put("don", hx, ht, r.H1["DON"] * r.SC["DON"])
    rx, ry = st["rob"]
    ddx, ddy = r.SC["DON"] * (rx - sb.ROB[0]), r.SC["DON"] * (ry - sb.ROB[1])
    ra = (min(r.ROB_AT[0] - ddx, 478), r.ROB_AT[1] + ddy)
    if st["don_x"] != sb.DON[0]:
        ra = r.ROB_EVENING
    if st.get("rob_room"):
        ra = st["rob_room"]
    h = r.H1["ROBOT"] * r.scale("ROBOT", ra[1])
    put("rob", ra[0], ra[1] - h, h)
    if sof_here:
        if tuple(st["sof"]) == tuple(sb.SOF_A):
            sx, sf = r.SOF_MACH
        else:
            sx, sf = r.about_don(*st["sof"])
            if tuple(st["sof"]) == tuple(film.SOF_B4):
                sx -= 25
            if st["sof"][0] > 400:
                sx = 525
        h = r.H1["SOFIA"] * r.scale("SOFIA", sf)
        put("sof", sx, sf - h, h)
    px, pf = st["pam"]
    pa = r.PAM_HOME if px == sb.PAM[0] else r.about_don(px, pf)
    h = r.H1["PAM"] * r.scale("PAM", pa[1])
    put("pam", pa[0], pa[1] - h, h)
    return out


def _box(k, s, anchor, side, size=30):
    c = k.c
    lines = s.split("\n")
    c.select_font_face(kit.FONT); c.set_font_size(size)
    tw = max(c.text_extents(l).x_advance for l in lines)
    bw, bh = tw + 44, size * 1.12 * len(lines) + 30
    mx, my = anchor
    if side in ("left", "right"):
        bx = mx + 34 if side == "right" else mx - 34 - bw
        by = my - bh / 2
    else:
        bx, by = mx - bw / 2, my - 30 - bh
    bx = anim.clamp(bx, 20, W * 0.88 - bw) if hasattr(anim, "clamp") else min(max(bx, 20), W * 0.88 - bw)
    by = min(max(by, H * 0.11), H * 0.84 - bh)
    return (bx, by, bx + bw, by + bh)


def _over(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


HEADS = {}                                                  # who -> (x, y, r) on screen, as the rig drew it this frame
R_LOCAL = {"don": 52, "sof": 50, "rob": 46}                 # head radius in each rig's own units (checked on crops)
MOUTH = {"don": 0.62,    # Don's mouth sits low: at 0.35 the tip landed on his headset (crop, frame 120)
         "sof": 0.33,    # Sofía: the tip on her cheek ABOVE the hoop earring (rules-bubbles side); the hoop starts ~0.47 r down
         "rob": 0.35,
         "pam": 0.40}    # Pam's head is her layer's (no rig hook): placed from heads()' estimate


def _hook():
    """Record where the rigs put their heads (device coordinates) while a frame is drawn."""
    import day1_kit as dk
    o_sof, o_per, o_rob = film.mt.SofProxy.sofia, film.person, dk.robot

    def rec(k, who, o, s):
        c = k.c
        x, y = c.user_to_device(*o["head"])
        rr = abs(c.user_to_device_distance(R_LOCAL[who] * s, 0)[0])
        HEADS[who] = (x, y, rr)

    def sof(k, x, feet, s=1.0, *a, **kw):
        if CAB[0] is not None:                              # Pam's mug on the cabinet: behind her, before she is drawn
            cab_mug(k.c, k, CAB[0])
        o = o_sof(k, x, feet, s, *a, **kw); rec(k, "sof", o, s); return o

    def per(k, name, x, feet, s=1.0, *a, **kw):
        o = o_per(k, name, x, feet, s, *a, **kw)
        if name == "DON" and o:
            rec(k, "don", o, s)
        return o

    def rob(k, x, feet, s=1.0, *a, **kw):
        o = o_rob(k, x, feet, s, *a, **kw); rec(k, "rob", o, s); return o
    film.mt.SofProxy.sofia = staticmethod(sof); film.person = per; dk.robot = rob
    return lambda: (setattr(film.mt.SofProxy, "sofia", staticmethod(o_sof)), setattr(film, "person", o_per), setattr(dk, "robot", o_rob))


PIN = {}


AIM_K = {"sof": 0.62, "pam": 0.86}      # how far out on the cheek the tip lands, in head radii (Pam: inside her hair panel)


def place_bubbles(k, st, cam, bub, t, draw=False, surf=None):
    """rules-bubbles.md: side for hair (Sofía); overhead for Don's scalp or the robot's antenna only with a face on each
    side of the speaker; a line that will not fit at 26 in 3 rows beside the face is reframe (a fault, not a smaller size).
    -> [(text, box)], faults, faces."""
    import speech, speech_gate
    hd = heads(st, cam)
    faces_est = [v[0] for w_, v in hd.items() if w_ not in HEADS and -50 < v[1][0] < W + 50 and 0 < v[1][1] < H]
    faces = [HEADS[w_] for w_ in HEADS] + [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, (b[2] - b[0]) / 2) for b in faces_est]
    HD = dict(HEADS)
    if "pam" in hd and "pam" not in HD:                     # Pam is drawn in her canon layer: her head from the estimate
        b_ = hd["pam"][0]
        HD["pam"] = ((b_[0] + b_[2]) / 2, b_[1] + 0.70 * (b_[3] - b_[1]), 0.31 * (b_[2] - b_[0]))   # measured on her close-up (frame 470)
        faces = [f for f in faces if not (abs(f[0] - (b_[0] + b_[2]) / 2) < 2 and abs(f[1] - (b_[1] + b_[3]) / 2) < 2)] + [HD["pam"]]
    placed, faults = [], []
    for b0, b1, txt, who, side in bub:
        if not b0 <= t < b1:
            continue
        txt1 = txt.replace("\n", " ")
        if who not in HD or not (0 < HD[who][0] < W and 0 < HD[who][1] < H):
            faults.append("%s's line '%s': speaker out of frame (card needed)" % (who, txt1)); continue
        head = HD[who]
        others = [f for f in faces if f is not head and abs(f[0] - head[0]) + abs(f[1] - head[1]) > 2]
        above = None
        if who in ("don", "rob"):
            lft = any(f[0] < head[0] - head[2] and abs(f[1] - head[1]) < 3 * head[2] for f in others)
            rgt = any(f[0] > head[0] + head[2] and abs(f[1] - head[1]) < 3 * head[2] for f in others)
            if who == "rob":                                # the frame edge closes a side as a face does (no wall there)
                lft = lft or head[0] - head[2] - 15 - 140 < 18 or any(head[0] - 220 < f[0] < head[0] and abs(f[1] - head[1]) < max(120, 4 * head[2]) for f in others)
                rgt = rgt or head[0] + head[2] + 15 + 140 > 470 or any(head[0] < f[0] < head[0] + 220 and abs(f[1] - head[1]) < max(120, 4 * head[2]) for f in others)
            if lft and rgt:
                above = (head[0], head[1] - head[2] * (1.0 if who == "don" else 1.25))
        if not draw:
            continue
        bodies = [(f[0] - 0.9 * f[2], f[1] + f[2], f[0] + 0.9 * f[2], f[1] + 4 * f[2]) for f in others]   # nobody's line on another's chest
        if who == "don" and txt1 == "Pam?":                 # his hailing arm rises on his right: the box clear of it
            bodies.append((head[0] + head[2], head[1] - 2.2 * head[2], head[0] + 4.2 * head[2], head[1] + 1.2 * head[2]))
        before = speech_gate.snapshot(surf)
        old_sf = speech.SIGNS_FIRST[0]; speech.SIGNS_FIRST[0] = True      # a narrower box rather than one in the rail or on a body
        old_mw = speech.MAX_W[0]
        if above is not None:
            speech.MAX_W[0] = 150                           # overhead between two heads: two short rows, not one wide one
        mono = who == "rob"
        kw = dict(mouth=(head[0], head[1] + MOUTH[who] * head[2]), above=above, mono=mono, others=others,
                  avoid=[speech_gate.RAIL] + bodies + [p[1] for p in placed], pin=PIN.get((b0, txt)))
        aim = None
        if who == "pam":           # her hair panels hang outside the cheeks: the tip on the cheek's skin just inside one
            toward = 1 if head[0] < W / 2 else -1
            aim = (head[0] + toward * AIM_K["pam"] * head[2], head[1] + MOUTH["pam"] * head[2])
            kw.pop("mouth")
        if who == "sof":           # hair panels cover the face's outline: aim on the cheek skin inside them (Sofía: above the hoop)
            toward = 1 if head[0] < W / 2 else -1
            ak = AIM_K[who]
            for sd in (toward, -toward):
                a_ = (head[0] + sd * ak * head[2], head[1] + MOUTH[who] * head[2])
                trial = bps.hi(cairo.ImageSurface(cairo.FORMAT_ARGB32, W * bps.HI[0], H * bps.HI[0]))
                tc = cairo.Context(trial); tc.set_source_surface(surf, 0, 0); tc.paint()
                b_, t_ = speech.draw(kit.Ctx(tc, 0), txt1, head, aim=a_, **{x: v for x, v in kw.items() if x != "mouth"})
                if not speech_gate.check(trial, b_, t_, [head] + others, aim=a_, before=speech_gate.snapshot(surf),
                                         avoid=[speech_gate.RAIL] + bodies) and (sd * ((b_[0] + b_[2]) / 2 - head[0]) > 0):
                    aim = a_; break
            if aim is None:
                aim = (head[0] + toward * ak * head[2], head[1] + MOUTH[who] * head[2])
            kw.pop("mouth")
        box, tip = speech.draw(k, txt1, head, aim=aim, **kw)
        speech.SIGNS_FIRST[0] = old_sf; speech.MAX_W[0] = old_mw
        PIN.setdefault((b0, txt), box)
        bad = speech_gate.check(surf, box, tip, [head] + others, above=above, aim=aim, before=before, avoid=[speech_gate.RAIL] + bodies,
                                fill=speech.TINT if (mono and speech.ROBOT[0]) else None)
        size = speech.MONO_SIZE[0] if mono else speech.SIZE[0]
        rows = round((box[3] - box[1] - 18) / (size * 1.15))
        if rows > 3:
            bad = bad + ["%d rows: that is reframe, not a narrower box (rules-bubbles)" % rows]
        for x in bad:
            faults.append("'%s' (%s, %s): %s" % (txt1, who, "overhead" if above else "side", x))
        placed.append((txt1, box))
    return placed, faults, faces


CARD_SPOTS = [(270, 160), (150, 160), (390, 160), (150, 300), (390, 300)]   # under the top bar (CLAUDE.md Text)


def _card_rect(k, text, p):
    c = k.c
    c.select_font_face(kit.FONT); c.set_font_size(76)
    w = c.text_extents(text).x_advance + 48
    return (p[0] - w / 2 - 6, p[1] - 60, p[0] + w / 2 + 6, p[1] + 44)


LAYOUT = {}                                                 # film frame -> (faces, bubble boxes), filled as frames are drawn


def card_spot(k, t0, text, f_now):
    """The first spot clear of the faces and bubbles of the card's frames drawn so far (a card's 0.7 s is drawn in order)."""
    frames = [f for f in range(film.OPEN_N, film.MID_END) if t0 <= film.MID_T[f - film.OPEN_N] < t0 + 0.7]
    for f in frames:
        if f not in LAYOUT:
            _draw(f, cards=False)
    best = None
    for p in CARD_SPOTS:
        rc = _card_rect(k, text, p)
        bad = 0
        for f in frames:
            fc, bx = LAYOUT[f]
            bad += sum(_over(rc, (x - r_, y - r_, x + r_, y + r_)) for x, y, r_ in fc) + sum(_over(rc, b_) for b_ in bx)
        if best is None or bad < best[0]:
            best = (bad, p)
        if bad == 0:
            break
    return best


# ------------------------------------------------------------------ the frame
def frame(f, surf=None):
    return _draw(f, cards=True, surf=surf)


def _draw(f, cards=True, surf=None):
    P = plan(f)
    layers_for([P["cam"]])
    lay = _LAY[P["cam"]]
    HEADS.clear()
    CAB[0] = None                                           # no mug on the cabinet (A)
    undo = _hook()
    talk = _talk(P)
    try:
        if P["kind"] == "gag":
            s = r.frame(W, H, P["cam"], lay, P["t"], gag_f=P["gag_f"])
        elif P["kind"] == "end":
            E2_G[0] = P.get("g2", 0)
            so, mach, pose = special(P["tag"], P["u"])
            s = r.frame(W, H, P["cam"], lay, P["t"], st_over=so, mach=mach, sof_pose=pose)
        else:
            film.av2.RAW_T = P["raw"]
            s = r.frame(W, H, P["cam"], lay, P["t"])
    finally:
        undo(); talk()
    c = cairo.Context(s); k = kit.Ctx(c, int(f / film.FPS * 12) % 3)

    faults = []
    if P["kind"] == "end" and P["tag"] == "E2":
        steam_after(c, P["cam"], P["u"])
    if P["kind"] == "mid" and not MUTE[0]:
        t = P["t"]; t0, t1, bub, ding = P["shot"]
        with film.Looks():
            st = dict(film.av2.state(t))
        placed, faults, faces = place_bubbles(k, st, P["cam"], bub, t, draw=True, surf=s)
        LAYOUT[f] = (faces, [b_ for _, b_ in placed])
        if st["train"] is not None and not (r.TRAIN_ONLY_TO_PRESS and r.TRAIN_GONE[0] <= t < r.TRAIN_GONE[1]):
            ang = st["train"] + (r.MORNING_SHIFT if st["don_x"] == sb.DON[0] else 0)
            bx, by = r.cap_at(ang, st.get("pressed", False))
            bs = _scr(P["cam"], *r.about_don(bx, by))
            if 0 < bs[0] < W and 0 < bs[1] < H:
                sb.ding(k, t, min(bs[0] + 90, 430), min(bs[1] + 70, 700), btn=bs, z=P["cam"][2] / 2.0 * r.SC["DON"])
        for ct0, lbl, _ in sb.CARDS:
            if cards and ct0 > 0 and ct0 <= t < ct0 + 0.7:
                bad, p = card_spot(k, ct0, lbl, f)
                if bad:
                    faults.append("card %s: no spot clear of faces and bubbles (%d px²)" % (lbl, bad))
                sc = max(0.02, anim.back_out(min(1.0, (t - ct0) / 0.18), 2.0))
                c.save(); c.translate(*p); c.rotate(-0.05); c.scale(sc, sc)
                c.select_font_face(kit.FONT); c.set_font_size(76); e = c.text_extents(lbl)
                kit.rect(k, -e.x_advance / 2 - 24, -54, e.x_advance + 48, 92, (1, 1, 1), 1400, lw=3)
                c.move_to(-e.x_advance / 2, 27); c.set_source_rgb(*kit.INK); c.show_text(lbl); c.restore()
    grain(k, 0.06)
    film.grade(s, P["grade"] * GRADE_K)
    if cards:
        for x in faults:
            LOG.append((f, x))
    if surf is not None:
        cc = cairo.Context(surf); cc.set_source_surface(s, 0, 0); cc.paint()
    return s


# ------------------------------------------------------------------ sheets (no video)
def stamp(f):
    return "%d · %.2f s" % (f, f / film.FPS)


def sheet(path, frames, tw, cols, title):
    th = int(tw * H / W)
    rows = (len(frames) + cols - 1) // cols
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * (tw + 8) + 8, rows * (th + 22) + 46)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(16); c.move_to(8, 26); c.show_text(title)
    for i, f in enumerate(frames):
        x, y = 8 + (i % cols) * (tw + 8), 40 + (i // cols) * (th + 22)
        img = _CACHE.get(f) or frame(f)
        _CACHE[f] = img
        c.save(); c.translate(x, y + 14); c.scale(tw / W, tw / W); c.set_source_surface(img, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 0); c.set_font_size(10); c.move_to(x, y + 10)
        c.show_text("%d. %s" % (i + 1, stamp(f)))
    s.write_to_png(path)
    return path


_CACHE = {}


def plan_all(frames):
    layers_for([plan(f)["cam"] for f in frames])


def strip(d):
    os.makedirs(d, exist_ok=True)
    every4 = list(range(0, film.N, 8))                       # ~4 fps (30/8)
    gag = list(range(0, 36, 3))                              # the first 1.2 s at 10 fps
    tr = list(range(film.E1_END, film.E1_END + film.INS_N, 3))
    seam = list(range(film.N - 30, film.N, 3)) + list(range(0, 15, 3))
    plan_all(every4 + gag + tr + seam)
    out = []
    half = len(every4) // 2
    out.append(sheet(os.path.join(d, "day1_film_4fps_a.png"), every4[:half], 180, 8, "DAY ONE v4 on the Blueprint office · the film at ~4 fps (1/2)"))
    out.append(sheet(os.path.join(d, "day1_film_4fps_b.png"), every4[half:], 180, 8, "DAY ONE v4 on the Blueprint office · the film at ~4 fps (2/2)"))
    out.append(sheet(os.path.join(d, "day1_film_10fps_gag_train_seam.png"), gag + tr + seam, 180, 12,
                     "10 fps: the gag (12) · the train leaves (8) · the seam: the last second, then frames 0-14 (15)"))
    out.append(sheet(os.path.join(d, "day1_film_feed.png"), every4[::2], 135, 12, "feed size (~2 fps)"))
    return out


def mute_sheets(d):
    """Neutral sheets for cold viewers: no text drawn, no titles that name anything."""
    os.makedirs(d, exist_ok=True)
    MUTE[0] = True; _CACHE.clear()
    every4 = list(range(0, film.N, 8))
    plan_all(every4 + list(range(0, 36, 4)))
    n = (len(every4) + 2) // 3
    out = []
    for i in range(3):
        out.append(sheet(os.path.join(d, "sheet_%d.png" % (i + 1)), every4[i * n:(i + 1) * n], 240, 8, "frames %d of 3, in order" % (i + 1)))
    out.append(sheet(os.path.join(d, "sheet_start_closer.png"), list(range(0, 36, 4)), 300, 9, "the first 1.2 seconds, 8 per second"))
    out.append(sheet(os.path.join(d, "sheet_phone_size.png"), every4, 135, 14, "the same frames at phone size"))
    MUTE[0] = False; _CACHE.clear()
    return out


def hires():
    """Native 1080 (CLAUDE.md G5: 2x by device scale, not an upscale): the same drawing in the same 540 x 960 logical
    space, every surface 2x (speech_gate reads a surface's device scale itself)."""
    bps.HI[0] = 2
    _LAY.clear(); _CACHE.clear()


def render_hi(out, wav):
    """The 1080 x 1920 film: as render(), at 2x."""
    import subprocess
    hires()
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1080x1920", "-r", "30", "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k",
           "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-t", str(film.DURATION), out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    boxes = {}
    for f in range(film.N):
        s = frame(f); s.flush(); ff.stdin.write(bytes(s.get_data()))
        boxes[f] = [[round(v, 1) for v in b_] for b_ in LAYOUT.get(f, ((), ()))[1]]
        if f % 50 == 0:
            print("frame", f, flush=True)
    ff.stdin.close(); ff.wait()
    import json
    json.dump(boxes, open(out + ".boxes.json", "w"))
    print("faults:", len(LOG))
    for f, x in LOG:
        print(" ", stamp(f), x)


def render(out, wav):
    """The 540 rough cut: film frames 0..N-1 into ffmpeg with the film's own mix (sound_day1_v5)."""
    import subprocess
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "540x960", "-r", "30", "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k",
           "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-t", str(film.DURATION), out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(film.N):
        s = frame(f); s.flush(); ff.stdin.write(bytes(s.get_data()))
        if f % 50 == 0:
            print("frame", f, flush=True)
    ff.stdin.close(); ff.wait()
    print("faults:", len(LOG))
    for f, x in LOG:
        print(" ", stamp(f), x)


if __name__ == "__main__":
    if sys.argv[1] == "strip":
        for p in strip(sys.argv[2]):
            print(p)
        print("faults:", len(LOG))
        for f, x in LOG:
            print(" ", stamp(f), x)
    elif sys.argv[1] == "render":
        render(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "mute":
        for p in mute_sheets(sys.argv[2]):
            print(p)
    elif sys.argv[1] == "render_hi":
        render_hi(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "one_hi":
        hires(); frame(int(sys.argv[2])).write_to_png(sys.argv[3]); print(LOG)
    elif sys.argv[1] == "one":
        frame(int(sys.argv[2])).write_to_png(sys.argv[3])
        print(LOG)

