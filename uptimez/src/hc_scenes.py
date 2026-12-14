"""Happy Compliance v12: the scene file, the one source for the shot list, the board and later the film (stage 5,
happy-compliance-plan-v1.md; the rows of happy-compliance-shot-list-v1.md, Tomas "tinka" 14 Dec).

Room: hc_room (dressing v2), setups and marks: hc_stage2, cast and canon hands: hc_canon (edition 2026-12-13, Sofía's
pinch with the thumb out), the 0:01 joke: hc_stage4 (A1, motion v4), the long arm: hc_robot_arm (T), bubbles:
speech.draw in the series look (speech.series_look).

  python3 hc_scenes.py board   ->  ../happy-compliance/hc_board_v2.png (+ _app: the same under the app mock)
"""
import math
import os
import sys

import cairo

import kit
import speech
import hc_canon as hc
import hc_room as HR
import hc_stage2 as S
import hc_stage4 as J

OUT = os.path.join(os.path.dirname(__file__), "..", "happy-compliance")
W, H = 540, 960
SETUP = {st[0]: st for st in S.SETUPS}
HEAD_R = {"DON": 66, "SOFIA": 74, "PAM": 70, "ROBOT": 70}      # rig units: the head with its hair / hat, measured on the board

# a figure: (who, mark, kw for the rig, hc_canon jobs, extras); extras: "bars" on Sofía's baubles, "orn" for Pam
D = dict
SHOTS = [
    D(n=1, t=(0.00, 1.33), cam="S1", key="joke", line=None),
    D(n=2, t=(1.33, 3.30), cam="S1", key="don_sorry", line=("DON", "Sorry. Getting ready for the ball.")),
    D(n=3, t=(3.30, 4.0333), cam="S2", fig=[("SOFIA", "SOFIA", D(face="neutral", look=(1, 0)), None, ()),
                                         ("PAM", "PAM", D(face="neutral", look=(1, 0)), None, ())]),
    D(n=4, t=(4.0333, 4.8333), cam="S3", fig=[("SOFIA", "SOFIA", D(face="unimpressed", look=(1, 0)), None, ()),
                                         ("PAM", "PAM", D(face="neutral", look=(1, 0)), None, ())],
      line=("SOFIA", "Eww.")),
    D(n=5, t=(4.8333, 5.6333), cam="S3", fig=[("SOFIA", "SOFIA", D(face="neutral", look=(1, 0)), None, ()),
                                         ("PAM", "PAM", D(face="neutral", look=(1, 0)), None, ())],
      line=("PAM", "Eww.")),
    D(n=6, t=(5.6333, 6.4333), cam="S4", fig=[("PAM", "PAM", D(face="neutral", look=(1, 0)), None, ()),
                                         ("DON", "DON", D(face="neutral", look=(-1, 1)), None, ("clutch",))]),
    D(n=7, t=(6.4333, 9.0333), cam="S4", fig=[("PAM", "PAM", D(face="hard", look=(1, 0)), None, ()),
                                          ("DON", "DON", D(face="smug", look=(-1, 0)), None, ("raised",))],
      line=("DON", "Nice balls. I've got two for you.")),
    D(n=8, t=(9.0333, 11.0333), cam="S3", fig=[("SOFIA", "SOFIA", D(face="furious", look=(1, 0)), None, ()),
                                           ("PAM", "PAM", D(face="hard", look=(1, 0)), ("fist", "fist"), ("fists",))]),
    D(n=9, t=(11.0333, 12.3333), cam="S5", fig=[("DON", "DON", D(face="confused", look=(1, 0)), None, ("clutch",)),
                                           ("ROBOT", "ROBOT_SCAN", D(pose="travel", face="eager", side=-1, dx=22), None, ())]),
    D(n=10, t=(12.3333, 14.4333), cam="S5", fig=[("DON", "DON", D(face="shock", look=(1, 0)), None, ("clutch",)),
                                            ("ROBOT", "ROBOT_SCAN", D(pose="lock", face="eager", side=-1), None, ("scan",))],
      line=("ROBOT", "INAPPROPRIATE BALLS DETECTED.")),
    D(n=11, t=(14.4333, 15.4333), cam="S5", fig=[("DON", "DON", D(face="pleased", look=(1, 0)), None, ("clutch",)),
                                            ("ROBOT", "ROBOT_SCAN", D(pose="stand", face="eager", side=-1), None, ("tick",))]),
    D(n=12, t=(15.4333, 17.4333), cam="S6a", censored=range(4),
      fig=[("ROBOT", "ROBOT_TREE", D(pose="lift", face="eager", side=1), None, ())]),
    D(n=13, t=(17.4333, 19.4333), cam="S6b", censored=range(8), key="sofia_barred"),
    D(n=14, t=(19.4333, 21.0333), cam="S6a", censored=range(8),
      fig=[("ROBOT", "ROBOT_TREE", D(pose="stand", face="eager", side=1), None, ())],
      line=("ROBOT", "Violation resolved.")),
    D(n=15, t=(21.0333, 22.0333), cam="S4", fig=[("PAM", "PAM", D(face="hard", look=(1, 0)), None, ()),
                                            ("DON", "DON", D(face="pleased", look=(0, 0)), None, ("thumb",))]),
    D(n=16, t=(22.0333, 23.2333), cam="S3", censored=range(8),
      fig=[("SOFIA", "SOFIA", D(face="furious", look=(1, 0)), None, ("bars",)),
           ("PAM", "PAM", D(face="neutral", look=(-1, 0)), None, ())],
      line=("SOFIA", "Get him.")),
    D(n=17, t=(23.2333, 24.4333), cam="S3", key="handover"),
    D(n=18, t=(24.4333, 26.0333), cam="S3", key="mask", line=("PAM", "Human in the loop.")),
    D(n=19, t=(26.0333, 27.2333), cam="S3", key="merry", line=("SOFIA", "Merry Christmas, Don.")),
    D(n=20, t=(27.2333, 28.1333), cam="S7", key="windup"),
    D(n="20b", t=(28.1333, 29.0333), cam="S7", key="throw"),
    D(n=21, t=(29.0333, 31.4333), cam="S8", censored=range(8),
      fig=[("ROBOT", "ROBOT_END", D(pose="stand", face="eager", side=-1), None, ())],
      line=("ROBOT", "Happy compliance!")),
    D(n=22, t=(31.4333, 32.1633), cam="S8", censored=range(1, 8), key="bar_out",
      fig=[("ROBOT", "ROBOT_END", D(pose="stand", face="eager", side=-1, look=(1, -1)), None, ())]),
]


FAULTS = []
# the film (hc_film, stage 7) sets these per frame; their defaults draw the board exactly as before
MOUTH = {}           # who -> a spoken mouth code (iwry_mouths: M C E A O U F), drawn over the rig's face
SCAN_U = [None]      # shot 10: the beam's place down Don, 0 head .. 1 feet (None: the board's band at 0.55)
TICK_S = [1.0]       # shot 11: the tick's pop scale
LAST_HEADS = {}      # the last shot_frame's faces (device x, y, r)
SCALE = [1]          # 2 for the 1080 master (stage 8); the gates run on the 540 film
PIN = {}             # the film: shot -> (box, tip) of its line's first drawing
PIN_ON = [False]
FACE = {}            # the film: a face for a special shot's figure this frame (a blink)
HANDOVER = [None]    # shot 17 in the film: "out" (her arm out, Pam not yet), "palm", "grip"; None: the board
MASK = [None]        # shot 18: "up" before Pam pulls it down (None: the board's "down")
BLANK_LABELS = ("S3",)     # the FILES cabinet's labels cut by the frame edge in S3 (board v2 check): blank cards there
HAND_OFF = [(400, 400)]
WINDUP_HAND = (-72, -70)   # shot 20 and the throw's frame 0: her right hand up by her head (Pam units, y from BT)
THROW_FROM = [None]
ARM_LOG = []               # the arm rule's faults per frame of a motion strip        # Pam's throwing hand in shot 20b (world units)    # where Sofía holds the bauble out (shot 17), for Pam's palm


class Frame:
    def __init__(self, shot):
        self.shot = shot
        name, size, (cx, cy), *_ = SETUP[shot["cam"]]
        self.z = S.ZOOM[size]
        if shot.get("view"):                              # the film: a camera move (shot 3's push-in) sets the view
            cx, cy, self.z = shot["view"]
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SCALE[0], H * SCALE[0])
        self.s.set_device_scale(SCALE[0], SCALE[0])        # the 1080 master: the same 540 drawing at 2x (CLAUDE.md G5)
        self.c = cairo.Context(self.s); self.c.set_source_rgb(1, 1, 1); self.c.paint()
        self.k = kit.Ctx(self.c, 0)
        self.cx, self.cy = cx, cy
        self.heads = {}

    def head(self, who, out, sc):
        hx, hy = out["head"]
        dx, dy = self.c.user_to_device(hx, hy)
        self.heads[who] = (dx, dy, HEAD_R[who] * sc * self.z)


def snatch_pose():
    """A1's pose (hc_stage4): the razor at the jaw, the fist on the shut robe's edge below the badge. Replaces
    don_xmas.POSE_CLUTCH (both hands on the lapels: the elbows fold to 26 degrees, the arm rule's FOLD)."""
    import don_xmas as dx
    import pam_mf as pm
    bt = -300 * kit.PEOPLE["DON"]["h"] + 78
    a2, b2 = pm.ik(1, J.edge_at(1.0, bt, dx.HEM, bt + 92) + 2, bt + 92)
    return (dx.POSE_JAW[0], dx.POSE_JAW[1], a2, b2)


def _scale(who, f):
    return S.height(who, f) / S.H1[who]


def figure(fr, who, mark, kw, jobs, extras):
    import don_xmas as dx
    import pam_xmas3 as px
    import sofia_xmas as sxm
    import santa_robot as sr
    k, c = fr.k, fr.c
    x, f = S.MARKS[mark]
    kw = dict(kw)
    x += kw.pop("dx", 0)
    sc = _scale(who, f)
    if who == "SOFIA":
        with hc.jobs(SOFIA=("pinch", "pinch")):
            out = sxm.sofia(k, x, f, sc, pose="hold2", orn="two", face_kind=kw.get("face", "neutral"),
                            look=kw.get("look", (0, 0)))
        if "bars" in extras:
            import hc_robot_arm as ra
            HR.bar(k, ra.BAUBLES[0], ra.BAUBLES[1], ra.BAR[0], ra.BAR[1], rot=0.0, seed=1433)
    elif who == "PAM":
        pose = px.POSE_FISTS if "fists" in extras else "stand"
        with hc.jobs(PAM=jobs or ("quiet", "quiet")):
            out = px.pam(k, x, f, sc, pose=pose, face=kw.get("face", "neutral"), look=kw.get("look", (0, 0)),
                         mask=kw.get("mask", "up"), mouth=MOUTH.get("PAM") or None)
    elif who == "DON":
        pose = snatch_pose() if "clutch" in extras else (dx.POSE_LINE if "raised" in extras else
                                                           ((-40, -120, 8, 0) if "thumb" in extras else dx.POSE_JAW))
        hands = (("thumb", "handle_grip") if "thumb" in extras else
                 ("handle_grip", "clutch" if "clutch" in extras else "quiet"))
        J.ROBE_SHUT[0] = 1.0
        out = J.don(k, x, f, sc, pose, kw.get("face", "neutral"), kw.get("look", (0, 0)), 1.0, hands)
        J.ROBE_SHUT[0] = False
    else:
        talk = {"A": 1.0, "O": 0.85, "E": 0.6, "U": 0.5, "C": 0.4, "F": 0.3, "M": 0.12}.get(MOUTH.get("ROBOT"), 0.0)
        out = sr.robot(k, x, f, sc, pose=kw.get("pose", "stand"), face=kw.get("face", "eager"),
                       look=kw.get("look", (0, 0)), side=kw.get("side", 1), talk=talk,
                       head_rot=kw.get("head_rot"), wobble=kw.get("wobble", 0.0))
        if "scan" in extras:                            # the scan beam: a red band across Don, head to toe
            dxx, dff = S.MARKS["DON"]
            hd = S.height("DON", dff)
            yb = dff - hd * 0.55 if SCAN_U[0] is None else dff - hd + hd * SCAN_U[0]
            c.save(); c.set_source_rgba(0.95, 0.15, 0.15, 0.30)
            c.rectangle(dxx - 30, yb, 60, 8); c.fill()
            c.set_source_rgba(0.95, 0.15, 0.15, 0.85); c.set_line_width(1.2)
            c.move_to(x - 30 * sc, out["head"][1]); c.line_to(dxx + 28, yb); c.stroke()
            c.restore()
        if "tick" in extras:                            # the green tick beside Don, whole in the frame
            dxx, dff = S.MARKS["DON"]
            tx, ty = dxx - 2, dff - S.height("DON", dff) * 1.08           # board v2: big, over his head, a halo of rays
            c.save(); c.translate(tx, ty); c.scale(TICK_S[0], TICK_S[0]); c.translate(-tx, -ty)
            c.set_source_rgba(0.18, 0.66, 0.34, 0.5); c.set_line_width(1.6); c.set_line_cap(1)
            for a in range(8):
                aa = a * math.pi / 4
                c.move_to(tx + math.cos(aa) * 21, ty + math.sin(aa) * 21); c.line_to(tx + math.cos(aa) * 28, ty + math.sin(aa) * 28)
                c.stroke()
            kit.ellipse(k, tx, ty, 17, 17, (0.18, 0.66, 0.34), 77, shadow=False, lw=2.0)
            c.set_source_rgb(1, 1, 1); c.set_line_width(4.5); c.set_line_cap(1)
            c.move_to(tx - 8, ty); c.line_to(tx - 2, ty + 7); c.line_to(tx + 9, ty - 7); c.stroke()
            c.restore()
    _mouth(k, who, out, sc)
    fr.head(who, out, sc)
    return out


def _mouth(k, who, out, sc):
    """the film: a spoken mouth (rules-lipsync: the Day One shapes, drawn after the face) for Sofía and Don; Pam
    takes hers through the rig (pam_xmas3 mouth=), the robot through talk="""
    code = MOUTH.get(who)
    if not code or who not in ("SOFIA", "DON"):
        return
    import iwry_mouths as im
    hx, hy = out["head"]
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(sc, sc)
    (im.sof_mouth if who == "SOFIA" else im.don_mouth)(k, (0, 0), code)
    c.restore()


def _poses():
    import sofia_xmas as sxm
    sxm.POSES.setdefault("give_short", (-8, 0, 58, 24))     # board v2: her hand stops between them (the handover)


def pam_first(sof, pam):
    """the handover: Sofía draws first only to find where her bauble hangs (in a throwaway group), then Pam with her
    palm under it, then Sofía again over her: her hand and the bauble in front of Pam"""
    def both(k_):
        c_ = k_.c
        c_.push_group(); sof(k_); c_.pop_group()
        pam(k_)
        sof(k_)
    return both


def special(fr, key, front):
    """The shots that are not a plain line-up."""
    import sofia_xmas as sxm
    import pam_xmas3 as px
    import don_xmas as dx
    k, c = fr.k, fr.c
    if key == "sofia_barred":
        import hc_robot_arm as ra

        def sof(k_):
            x, f = S.MARKS["SOFIA"]
            with hc.jobs(SOFIA=("pinch", "pinch")):
                out = sxm.sofia(k_, x, f, _scale("SOFIA", f), pose="hold2", orn="two", face_kind="surprised",
                                look=(0, 1))
            fr.head("SOFIA", out, _scale("SOFIA", f))
        front += [sof, lambda k_: ra.arm2(k_, "T")]
    elif key in ("handover", "mask", "merry"):
        def sof(k_):
            x, f = S.MARKS["SOFIA"]
            if key == "handover":
                with hc.jobs(SOFIA=("quiet", "pinch")):
                    out = sxm.sofia(k_, x, f, _scale("SOFIA", f), pose="give_short", orn="right",
                                    face_kind=FACE.get("SOFIA", "unimpressed"), look=(1, 1))
                (dxo, dyo), dr = hc.LAST_ORN[0]
                inv = k_.c.get_matrix(); inv.invert()
                ox, oy = inv.transform_point(dxo, dyo)
                orr = dr / fr.z
                HAND_OFF[0] = (ox, oy + orr)                       # under the bauble
                import hc_robot_arm as ra                       # 14 Dec (Tomas): the bauble she hands over is the
                HR.bar(k_, ox + 4 * _scale("SOFIA", f), oy + 4 * _scale("SOFIA", f),   # censored one: the same bar, the
                       ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25, seed=1434)        # same size as Pam throws it
            else:
                with hc.jobs(SOFIA=("pinch", "pinch")):
                    out = sxm.sofia(k_, x, f, _scale("SOFIA", f), pose="hold2", orn="two",
                                    face_kind=FACE.get("SOFIA", "smile" if key == "merry" else "unimpressed"),
                                    look=(1, 0))
                import hc_robot_arm as ra
                HR.bar(k_, ra.BAUBLES[0], ra.BAUBLES[1], ra.BAR[0], ra.BAR[1], rot=0.0, seed=1433)
            _mouth(k_, "SOFIA", out, _scale("SOFIA", f))
            fr.head("SOFIA", out, _scale("SOFIA", f))

        def pam(k_):
            x, f = S.MARKS["PAM"]
            sc = _scale("PAM", f)
            if key == "handover":                                   # board v2: her palm under the bauble
                import pam_mf as pmf
                bx, by = HAND_OFF[0]
                tx, ty = (bx - x) / sc, (by + 6 - f) / sc
                a1, a2 = pmf.ik(-1, tx, ty)
                if HANDOVER[0] == "out":                           # the film: her palm not yet under it
                    with hc.jobs(PAM=("quiet", "quiet")):
                        out = px.pam(k_, x, f, sc, pose="stand", face="neutral", look=(-1, 1), mask="up")
                else:
                    with hc.jobs(PAM=("wrap_palm" if HANDOVER[0] == "grip" else "palm", "quiet")):
                        out = px.pam(k_, x, f, sc, pose=(a1, a2, 8, 0), face="neutral", look=(-1, 1), mask="up")
            else:
                with hc.jobs(PAM=("quiet", "quiet")):
                    out = px.pam(k_, x, f, sc, pose="stand", face="over" if key == "mask" else "neutral",
                                 look=(0, 0) if key == "mask" else (1, 0),
                                 mask=(MASK[0] or "down") if key == "mask" else "up", orn=True,
                                 mouth=MOUTH.get("PAM") or None)
                hx, hy = out["hands"][1]                       # 14 Dec (Tomas): the bauble in her hand keeps its bar
                import hc_robot_arm as ra                      # (pam_xmas hangs it at hand + (2, 22)), from the
                HR.bar(k_, hx + 6 * sc, hy + 26 * sc, ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25,   # handover to
                       seed=1434)                                                                     # the throw
            fr.head("PAM", out, sc)
        front += ([pam_first(sof, pam)] if key == "handover" else [sof, pam])
    elif key == "windup":
        def pam(k_):
            x, f = S.MARKS["PAM"]
            sc = _scale("PAM", f)
            import pam_mf as pmf
            hc.PAM_TOP[0] = -1
            try:
                with hc.jobs(PAM=("wrap_palm", "palm")):
                    out = px.pam(k_, x, f, sc, pose=pmf.ik(-1, WINDUP_HAND[0], pmf.BT + WINDUP_HAND[1]) + (8, 0),
                                 face="fury", look=(1, 0), mask="down")
            finally:
                hc.PAM_TOP[0] = 0
            hx, hy = out["hands"][0]
            sxm.ornament(k_, hx, hy - 6 * sc, 17 * sc, 90)                         # the bauble, wound up
            import hc_robot_arm as ra
            HR.bar(k_, hx + 4 * sc, hy + 4 * sc, ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25, seed=1434)
            fr.head("PAM", out, sc)

        def don(k_):
            x, f = S.MARKS["DON"]
            sc = _scale("DON", f)
            out = J.don(k_, x, f, sc, snatch_pose(), "pleased", (-1, 0), 1.0, ("handle_grip", "clutch"))
            fr.head("DON", out, sc)
        front += [pam, don]
    elif key == "throw":
        def pam(k_):
            x, f = S.MARKS["PAM"]
            sc = _scale("PAM", f)
            with hc.jobs(PAM=("quiet", "palm")):
                out = px.pam(k_, x, f, sc, pose=px.POSE_TAKE, face="hard", look=(1, 0), mask="down")
            THROW_FROM[0] = out["hands"][1]
            fr.head("PAM", out, sc)

        def don(k_):
            x, f = S.MARKS["DON"]
            sc = _scale("DON", f)
            J.ROBE_SHUT[0] = 1.0
            c_ = k_.c
            c_.save(); c_.translate(x, f); c_.rotate(0.08); c_.translate(-x, -f)        # the hit: knocked back
            out = J.don(k_, x, f, sc, snatch_pose(), "shock", (-1, -1), 1.0, ("handle_grip", "clutch"))
            hx, hy = out["head"]
            bx_, by_ = hx - 34 * sc, hy - 20 * sc
            if THROW_FROM[0]:                                     # board v2.1: the flight, an arc from her hand
                c_.restore(); c_.save()
                (ax, ay) = THROW_FROM[0]
                c_.set_source_rgba(0.15, 0.13, 0.12, 0.55); c_.set_line_cap(1)
                for i, off in enumerate((-3, 0, 3)):
                    c_.set_line_width(1.2 - 0.3 * abs(i - 1))
                    c_.move_to(ax + 4, ay - 4 + off)
                    c_.curve_to(ax + 20, ay - 60 + off, bx_ - 30, by_ - 40 + off, bx_ - 14 * sc, by_ - 4 + off)
                    c_.stroke()
                c_.restore(); c_.save()
                c_.translate(x, f); c_.rotate(0.08); c_.translate(-x, -f)
            sxm.ornament(k_, bx_, by_, 17 * sc, 88)                                       # the bauble on his head
            c_.set_source_rgb(*kit.INK); c_.set_line_width(1.4); c_.set_line_cap(1)
            for a in (-2.6, -2.0, -1.4, 3.0):
                c_.move_to(hx - 34 * sc + math.cos(a) * 26 * sc, hy - 20 * sc + math.sin(a) * 26 * sc)
                c_.line_to(hx - 34 * sc + math.cos(a) * 36 * sc, hy - 20 * sc + math.sin(a) * 36 * sc); c_.stroke()
            c_.restore()
            J.ROBE_SHUT[0] = False
            fr.head("DON", out, sc)
        front += [pam, don]
    elif key == "bar_out":
        def bar(k_):                                                # board v2: off the tree, a trail from it
            tx_, ty_ = HR.TREE
            c_ = k_.c
            c_.set_source_rgba(0.15, 0.13, 0.12, 0.55); c_.set_line_width(1.2); c_.set_line_cap(1)
            for i in (-4, 0, 4):
                c_.move_to(tx_ + 10, ty_ - 70 + i); c_.curve_to(tx_ + 70, ty_ - 120 + i, tx_ + 120, ty_ - 150 + i, 430, 248 + i)
                c_.stroke()
            HR.bar(k_, 446.3, 228.0, HR.DOOR_BAR[0], HR.DOOR_BAR[1], rot=-1.15, seed=1440)   # = S1's F08, on screen
        front += [bar]


def shot_frame(shot, app=False):
    import canon_hands as ch
    import hands_lr
    ch.frame()
    hands_lr.LOG.clear()                                   # a cut: the thumb-side memory starts again
    fr = Frame(shot)
    c, k = fr.c, fr.k
    front = []
    for who, mark, kw, jobs, extras in shot.get("fig", []):
        front.append(lambda k_, a=(who, mark, kw, jobs, extras): figure(fr, *a))
    if shot.get("key") and shot["key"] not in ("joke", "don_sorry"):
        special(fr, shot["key"], front)
    if shot.get("key") in ("joke", "don_sorry"):
        return joke_frame(shot, app)
    import bp_set as bs
    fit0 = bs._fit
    if shot["cam"] in BLANK_LABELS or shot.get("blank_labels"):                       # a sign whole or out (F7): cut by the edge here, so blank
        bs._fit = lambda c_, s_, *a, **kw: None if s_ in ("FILES", "LOST FILES") else fit0(c_, s_, *a, **kw)
    try:
        c.save(); HR.view(c, fr.cx, fr.cy, fr.z)
        HR.room(k, censored=shot.get("censored", ()), front=front)
        c.restore()
    finally:
        bs._fit = fit0
    bubble(fr, shot)
    LAST_HEADS.clear(); LAST_HEADS.update(fr.heads)       # the film: where each face was drawn (mouth boxes)
    zones(fr, shot)
    hf = ch.faults()
    af = [str(a[-1]) for a in hands_lr.check_arms() if a and a[0] == hands_lr._FRAME[0]]
    if hf or af:
        FAULTS.append((shot["n"], "hands", hf + af))
    if app:
        S.mock_app(c)
    return fr.s


def joke_frame(shot, app):
    """shots 1-2 from hc_stage4 (A1, motion v4): shot 1 its F20 (the robe pulled), shot 2 its F36 + the line"""
    import don_xmas as dx
    n = 12 if shot["n"] == 1 else 36
    path = "/tmp/hc/joke_motion/f%03d.png" % n
    s = cairo.ImageSurface.create_from_png(path)
    if shot["n"] == 2:
        fr = Frame(shot)
        fr.c.set_source_surface(s, 0, 0); fr.c.paint()
        x, f = S.MARKS["DON_DOOR"]
        sc = _scale("DON", f)
        fr.c.save(); HR.view(fr.c, fr.cx, fr.cy, fr.z)
        hy = f - S.height("DON", f) * 0.80
        dxv, dyv = fr.c.user_to_device(x, hy)
        fr.c.restore()
        fr.heads["DON"] = (dxv, dyv, HEAD_R["DON"] * sc * fr.z)
        bubble(fr, shot)
        if app:
            S.mock_app(fr.c)
        return fr.s
    if app:
        c = cairo.Context(s); S.mock_app(c)
    return s


def bubble(fr, shot):
    line = shot.get("line")
    if not line:
        return
    who, text = line
    head = fr.heads.get(who)
    if head is None:
        return
    others = [v for kk, v in fr.heads.items() if kk != who]
    import speech_gate as sg
    before = sg.snapshot(fr.s) if hasattr(sg, "snapshot") and SCALE[0] == 1 else None
    hx, hy, r = head
    above = None if shot["n"] == 2 else (hx, hy - r - 12)     # the two-shots: place `above` (rules-bubbles), wall over heads
    speech.TOP_FIRST[0] = above is not None
    key = shot["n"]
    try:
        if PIN.get(key):                                  # the film: the box and tail of the line's first drawing,
            box, tip = PIN[key]                           # kept still while the line is spoken (gates: a bubble's box
            rows, size, font, _bw, _bh = speech._metrics(fr.k, text.upper() if who == "ROBOT" else text,
                                                         who == "ROBOT", max(48, box[2] - box[0] - 28))
            speech._paint(fr.k, box, tip, rows, size, font)   # stays still; the talking bob is a few px)
        else:
            if PIN_ON[0]:                                 # placed on a scratch copy, then pinned 6 px further from
                scratch = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SCALE[0], H * SCALE[0])
                scratch.set_device_scale(SCALE[0], SCALE[0])          # the tip: the talking bob moves the
                sc_ = cairo.Context(scratch); sc_.set_source_surface(fr.s); sc_.paint()   # face ~4 px, and the
                box, tip = speech.draw(kit.Ctx(sc_, 0), text, head, others=others, mono=(who == "ROBOT"),
                                       above=above)                              # tail must stay 10-20 px
                x0, y0, x1, y1 = box
                if tip[1] > y1:                                                  # above the speaker: up
                    box = (x0, y0 - 6, x1, y1 - 6)
                elif tip[0] < x0:
                    box = (x0 + 6, y0, x1 + 6, y1)
                elif tip[0] > x1:
                    box = (x0 - 6, y0, x1 - 6, y1)
                PIN[key] = (box, tip)
                rows, size, font, _bw, _bh = speech._metrics(fr.k, text.upper() if who == "ROBOT" else text,
                                                             who == "ROBOT", max(48, box[2] - box[0] - 28))
                speech._paint(fr.k, box, tip, rows, size, font)
            else:
                box, tip = speech.draw(fr.k, text, head, others=others, mono=(who == "ROBOT"), above=above)
    finally:
        speech.TOP_FIRST[0] = False
    if SCALE[0] != 1:                                     # the master: speech_gate reads 540 pixels; it ran on the 540
        return
    faults = sg.check(fr.s, box, tip, [head] + others, before=before, above=above,
                      fill=speech.TINT if who == "ROBOT" else None)
    FAULTS.append((shot["n"], who, faults))


def zones(fr, shot):
    """faces where the rig drew them: out of y > 720 and the rail (x > 470, y 380-860), and inside the frame"""
    for who, (x, y, r) in fr.heads.items():
        bad = []
        if y + 0.4 * r > 720:
            bad.append("face under y 720")
        if x + 0.6 * r > 470 and 380 < y < 860:
            bad.append("face in the rail")
        if x - 0.6 * r < 0 or x + 0.6 * r > 540:
            bad.append("face cut by the frame")
        if bad:
            FAULTS.append((shot["n"], who, bad))


def board(path, app=False):
    cols = 6
    fw, fh = 270, 480
    rows = (len(SHOTS) + 2 + cols - 1) // cols
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (fw + 20) + 20, 90 + rows * (fh + 70))
    c = cairo.Context(sheet); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "HAPPY COMPLIANCE v12 · board v2 · %d shots, %.1f s%s" % (len(SHOTS), SHOTS[-1]["t"][1],
            " · under the app mock" if app else ""), 20, 40, 24)
    S.label(c, "Each shot at its key moment, 540x960 drawn, shown at 270. Last: the loop (the last frame beside "
               "frame 0).", 20, 68, 15, bold=False)
    frames = []
    os.makedirs("/tmp/hc/board", exist_ok=True)
    for sh in SHOTS:
        frames.append(shot_frame(sh, app))
        frames[-1].write_to_png("/tmp/hc/board/%s%s.png" % ("app_" if app else "", str(sh["n"]).zfill(2)))
    loop = [frames[-1], cairo.ImageSurface.create_from_png("/tmp/hc/joke_motion/f000.png")]
    items = [(f, "%s  %s  %.2f-%.2f" % (sh["n"], sh["cam"], *sh["t"])) for f, sh in zip(frames, SHOTS)]
    items += [(loop[0], "LOOP: last frame (22)"), (loop[1], "-> frame 0 (shot 1)")]
    for i, (f, lab) in enumerate(items):
        r, col = divmod(i, cols)
        x, y = 20 + col * (fw + 20), 90 + r * (fh + 70)
        S.paste(c, f, x, y + 26, fw)
        c.set_source_rgb(*S.INK); c.set_line_width(1); c.rectangle(x, y + 26, fw, fh); c.stroke()
        S.label(c, lab, x, y + 18, 14)
        line = SHOTS[i]["line"] if i < len(SHOTS) and SHOTS[i].get("line") else None
        if line:
            S.label(c, "%s: %s" % line, x, y + 26 + fh + 18, 12, bold=False)
    sheet.write_to_png(path)
    return frames


def main():
    S._measure()
    speech.series_look()
    hc.enable()
    _poses()
    try:
        for app, name in ((False, "hc_board_v2.png"), (True, "hc_board_v2_app.png")):
            FAULTS.clear()
            board(os.path.join(OUT, name), app)
        for n, who, f in FAULTS:
            print("shot", n, who, "OK" if not f else f)
    finally:
        hc.disable()


if __name__ == "__main__":
    main()


# ------------------------------------------------------------------------------------------- stage 6: motion strips
def throw_motion(outdir="/tmp/hc/throw", n_frames=48):
    """Shots 20-20b as motion (happy-compliance-dynamics-v1.md): the wind-up 0-8, held 9-10, the whip 11-14 (release
    on 14), the flight 14-17 (an arc, a trail), the hit on 17 (cause and effect in one frame), the flinch 17-20, the
    hold 20-38 (0.6 s, the bauble on his head), the fall 38-59 (his face kept above y 720)."""
    import don_xmas as dx
    import pam_xmas3 as px
    import sofia_xmas as sxm
    import hc_robot_arm as ra
    os.makedirs(outdir, exist_ok=True)
    S._measure(); speech.series_look(); hc.enable(); _poses()
    lerp = lambda a, b, u: a + (b - a) * u
    ease = lambda u: u * u * (3 - 2 * u)
    shot = dict(n="20m", cam="S7")
    import pam_mf as pmf
    BT = pmf.BT
    xP, fP = S.MARKS["PAM"]; scP = _scale("PAM", fP)
    xD, fD = S.MARKS["DON"]; scD = _scale("DON", fD)
    state = {}
    # v3 (Tomas 14 Dec: an angry overhand throw with HER RIGHT hand, screen-left; it must not go under the other
    # arm's armpit). The right arm, steered by its hand (pam_mf.ik, elbow out): up behind her own shoulder, held,
    # whipped in on her own side and released beside her head (the hand never crosses the face), then the
    # follow-through swings down and across her belly to the far hip. The throwing arm is drawn over the other arm the whole time (hc_canon.PAM_TOP).
    # Frame 0 is shot 20's wound-up arm (WINDUP_HAND, the same point): a raise from her side would have to go out
    # of the frame or fold the elbow, so the motion starts wound up, pulls back once and whips.
    # v3b (Tomas picked A): angry. A short hold, a pull-back with the body leaning back (3-9), the whip with a lean
    # forward, release on 12, then the follow-through diagonally down across the chest under the chin toward Don
    # (13, one smear frame: the elbow folds past the canon there, a written exception) to the far hip.
    # A1 (Tomas 14 Dec): a short hold (0-3, shaking), a visible cock-back (the hand dips by her ear, the body leans
    # back, 4-8), the whip up with a lean forward (9-11), release above her head on 12; on 13 the arm is already
    # down across her belly and speed lines carry the path toward Don (no in-between over her face).
    keys = [(0, WINDUP_HAND), (3, WINDUP_HAND), (7, (-72, -48)), (8, (-72, -48)), (10, (-64, -74)), (11, (-62, -73)),
            (12, (-58, -72)), (13, (-8, 64)), (15, (14, 84)), (26, (12, 86)), (31, (-18, 96)), (36, (-44, 108)),
            (99, (-44, 108))]
    keys = [(n_, (x_, BT + y_)) for n_, (x_, y_) in keys]

    def hand_at(n):
        for (n0, p0), (n1, p1) in zip(keys, keys[1:]):
            if n0 <= n <= n1:
                u = ease((n - n0) / float(n1 - n0)) if n1 > n0 else 0.0
                return lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)
        return keys[-1][1]
    ARM_LOG.clear()
    for n in range(n_frames):
        tx, ty = hand_at(n)
        if n <= 3:                                        # the hold shakes with rage, not a freeze
            tx += (2.5, -2.5)[n % 2]; ty += 2.0
        arm = pmf.ik(-1, tx, ty)
        import canon_hands as ch
        ch.frame()
        held = n < 12
        hit = n >= 17
        lean = 0.0
        if hit:
            lean = 0.06 + 0.06 * min(1.0, (n - 17) / 3.0)
        if n >= 38:                                       # he starts to topple; the cut comes before he leaves the
            u = min(1.0, (n - 38) / 9.0)                  # frame (a fall to the floor would put his face under y 720
            lean = 0.12 + 0.05 * u * u                    # and in the rail: v11's F2): the thud lands on the next shot
        fr = Frame(shot)
        c, k = fr.c, fr.k

        def pam(k_):
            c_ = k_.c
            lean_p = (-0.012 * ease(min(1.0, max(0.0, (n - 3) / 5.0))) if n < 10 else
                      0.05 if n <= 13 else 0.05 * max(0.0, 1 - (n - 13) / 8.0))
            c_.save(); c_.translate(xP, fP); c_.rotate(lean_p); c_.translate(-xP, -fP)
            hc.PAM_TOP[0] = -1
            try:
                with hc.jobs(PAM=("wrap_palm" if held else "palm", "quiet")):
                    out = px.pam(k_, xP, fP, scP, pose=(arm[0], arm[1], 8, 0), face="fury" if n < 20 else "hard",
                                 look=(1, 0), mask="down")
            finally:
                hc.PAM_TOP[0] = 0
            hx, hy = out["hands"][0]
            if n <= 12:
                state["hand"] = c_.user_to_device(hx, hy)     # the flight starts where she let go (outside the lean)
            if held:
                sxm.ornament(k_, hx, hy - 6 * scP, 17 * scP, 90)
                HR.bar(k_, hx + 4 * scP, hy - 2 * scP, ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25, seed=1434)
            if n in (13, 14):                                 # speed lines: the hand's path from her shoulder down
                al = 0.85 if n == 13 else 0.35                # across her chest toward Don (never over her face)
                c_.set_source_rgba(0.15, 0.13, 0.12, al); c_.set_line_cap(1)
                for i, off in enumerate((-8, 0, 8)):
                    c_.set_line_width((1.3, 1.9, 1.3)[i])
                    sx0, sy0 = hx - 52 * scP + off * scP * 0.7, hy - 74 * scP - off * scP * 0.5   # by her shoulder,
                    c_.move_to(sx0, sy0)                                                         # left of her face
                    c_.curve_to(sx0 + 4 * scP, sy0 + 34 * scP, hx - 30 * scP + off * scP * 0.6, hy - 8 * scP,
                                hx - 12 * scP + off * scP * 0.3, hy - 2 * scP - off * scP * 0.4)
                    c_.stroke()
            fr.head("PAM", out, scP)
            c_.restore()

        def don(k_):
            c_ = k_.c
            c_.save(); c_.translate(xD, fD); c_.rotate(lean); c_.translate(-xD, -fD)
            out = J.don(k_, xD, fD, scD, snatch_pose(), "shock" if hit else "pleased",
                        (-1, -1) if hit else (-1, 0), 1.0, ("handle_grip", "clutch"))
            hx, hy = out["head"]
            state["head"] = c_.user_to_device(hx - 34 * scD, hy - 20 * scD)
            if hit:                                           # the same bauble she threw: its size and its bar
                bx0, by0 = hx - 34 * scD, hy - 20 * scD
                sxm.ornament(k_, bx0, by0, 17 * scP, 88)
                HR.bar(k_, bx0 + 4 * scP, by0 + 4 * scP, ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25, seed=1434)
                if n <= 20:
                    c_.set_source_rgb(*kit.INK); c_.set_line_width(1.4); c_.set_line_cap(1)
                    for a in (-2.6, -2.0, -1.4, 3.0):
                        bx, by = hx - 34 * scD, hy - 20 * scD
                        c_.move_to(bx + math.cos(a) * 26 * scD, by + math.sin(a) * 26 * scD)
                        c_.line_to(bx + math.cos(a) * 36 * scD, by + math.sin(a) * 36 * scD); c_.stroke()
            fr.head("DON", out, scD)                              # where it is drawn: inside the lean
            c_.restore()

        def flight(k_):
            if not (12 <= n < 17) or "hand" not in state or "head" not in state:
                return
            c_ = k_.c
            inv = c_.get_matrix(); inv.invert()
            hx2, hy2 = inv.transform_point(*state["head"])
            ax, ay = inv.transform_point(*state["hand"])
            u = (n - 12 + 1) / 5.0                            # 5 frames in the air (the cold test: 3 nearly teleported)
            bx = lerp(ax, hx2, u); by = lerp(ay, hy2, u) - 30 * math.sin(math.pi * u)
            c_.set_source_rgba(0.15, 0.13, 0.12, 0.5); c_.set_line_width(1.1); c_.set_line_cap(1)
            c_.move_to(ax, ay)
            c_.curve_to(lerp(ax, bx, 0.4), lerp(ay, by, 0.4) - 18, lerp(ax, bx, 0.8), by - 8, bx, by); c_.stroke()
            sxm.ornament(k_, bx, by, 17 * scP, 91)
            HR.bar(k_, bx + 4 * scP, by + 4 * scP, ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25 + u, seed=1434)
        c.save(); HR.view(c, fr.cx, fr.cy, fr.z)
        HR.room(k, front=[pam, don, flight])
        c.restore()
        zones(fr, dict(n="20m/%d" % n))
        import hands_lr
        for a_ in hands_lr.check_arms():
            if a_ and a_[0] == hands_lr._FRAME[0]:
                ARM_LOG.append((n, a_[-1]))
        S.mock_app(c)
        fr.s.write_to_png(os.path.join(outdir, "f%03d.png" % n))
    hc.disable()


def censor_motion(outdir="/tmp/hc/censor", n_frames=60):
    """Shot 13 as motion (happy-compliance-dynamics-v1.md, 14 Dec review: only the robot's arm, in, place, let go,
    out, then her reaction). The T arm slides in from off the left edge 0-12 (ease-out) with the bar in its gripper,
    held a little above her baubles; lifts and slaps it down on 18 (settle 18-22); the gripper opens 22-25; the arm
    draws back out 26-38 (ease-in), the bar stays. Sofia: pleased 0-7, looks down at it 8-37 (surprised), up at the
    empty edge where the arm left 38-44, furious from 46."""
    import sofia_xmas as sxm
    import hc_robot_arm as ra
    import canon_hands as ch
    import hands_lr
    os.makedirs(outdir, exist_ok=True)
    S._measure(); speech.series_look(); hc.enable(); _poses()
    lerp = lambda a, b, u: a + (b - a) * u
    ease = lambda u: u * u * (3 - 2 * u)
    shot = dict([s_ for s_ in SHOTS if s_["n"] == 13][0])
    sx_, sy_ = ra.robot_shoulder(184.3)
    ex_, ey_ = ra.T_END
    p_out = 0.0                                           # where the tip is off the frame's left edge (found below)
    ARM_LOG.clear(); FAULTS.clear()
    for n in range(n_frames):
        ch.frame(); hands_lr.LOG.clear()
        if n <= 7:                                        # cold test: the bar flew in alone for 6 frames; the arm
            u = 1 - (1 - n / 7.0) ** 2                    # now comes in fast (ease-out), the gripper in by frame 3
            p = lerp(p_out, 1.0, u); lift = -5
        elif n <= 13:
            p = 1.0; lift = -5                           # held over her baubles, a beat
        elif n <= 18:
            p = 1.0; lift = lerp(-5, 0, ease((n - 13) / 5.0))   # one press down, the slap on 18 (no up and down)
        elif n <= 23:
            p = 1.0; lift = 0
        elif n <= 38:
            u = (n - 23) / 15.0                   # cold test: the hold 20-28 stalled, the exit rushed
            p = lerp(1.0, p_out, u * u); lift = 0     # ease-in
        else:
            p = p_out; lift = 0
        opn = 0.0 if n < 20 else min(1.0, (n - 20) / 3.0)
        settle = {18: (1.5, 0.02), 19: (-0.8, -0.01), 20: (0.4, 0.0)}.get(n, (0.0, 0.0))
        tip = (lerp(sx_, ex_, p), lerp(sy_, ey_, p) + lift)
        if n < 18:
            bar = ra.bar_held(tip); rot = -0.06 * max(0.0, 1 - n / 8.0)
        else:
            bar = (ra.BAUBLES[0], ra.BAUBLES[1] + settle[0]); rot = settle[1]
        if n < 5:                                         # cold test: the unimpressed lids read sultry; one line
            face, look = "smile", (0, 0)                  # now: pleased, surprised at the arm, horrified as it
        elif n < 20:                                      # sticks, a look at the edge it left by, furious
            face, look = "surprised", (0.2, 1)
        elif n < 38:
            face, look = "horrified", (0.1, 1)
        elif n < 42:
            face, look = "horrified", (-1, -0.3)
        else:
            face, look = "furious", (-1, -0.2)
        fr = Frame(shot)
        c, k = fr.c, fr.k

        def sof(k_):
            x, f = S.MARKS["SOFIA"]
            with hc.jobs(SOFIA=("pinch", "pinch")):
                out = sxm.sofia(k_, x, f, _scale("SOFIA", f), pose="hold2", orn="two", face_kind=face, look=look)
            fr.head("SOFIA", out, _scale("SOFIA", f))

        def arm(k_):
            if n <= 38:
                ra.arm_T(k_, tip, opn)
            HR.bar(k_, bar[0], bar[1], ra.BAR[0], ra.BAR[1], rot=rot, seed=1433)
        c.save(); HR.view(c, fr.cx, fr.cy, fr.z)
        if n == 0:                                        # the tip's start: just off the left edge, on the arm's line
            for q in [i / 100.0 for i in range(100, -1, -1)]:
                dx_, _ = c.user_to_device(lerp(sx_, ex_, q) + ra.BAR[0] + 10, lerp(sy_, ey_, q))
                if dx_ < -10:
                    p_out = q; break
            tip = (lerp(sx_, ex_, p_out), lerp(sy_, ey_, p_out) - 10); bar = ra.bar_held(tip)
        HR.room(k, censored=shot.get("censored", ()), front=[sof, arm])
        c.restore()
        zones(fr, dict(n="13m/%d" % n))
        hf = ch.faults()
        for a_ in hands_lr.check_arms():
            if a_ and a_[0] == hands_lr._FRAME[0]:
                ARM_LOG.append((n, a_[-1]))
        for h_ in hf:
            ARM_LOG.append((n, "hand: %s" % h_))
        S.mock_app(c)
        fr.s.write_to_png(os.path.join(outdir, "f%03d.png" % n))
    hc.disable()


def _screen_to_world(cam, sx, sy):
    """A screen point (540x960) of camera setup `cam` in room units."""
    name, size, (cx, cy), *_ = SETUP[cam]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); c = cairo.Context(s)
    HR.view(c, cx, cy, S.ZOOM[size])
    return c.device_to_user(sx, sy)


def _world_to_screen(cam, x, y):
    name, size, (cx, cy), *_ = SETUP[cam]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); c = cairo.Context(s)
    HR.view(c, cx, cy, S.ZOOM[size])
    return c.user_to_device(x, y)


def bar_out_motion(outdir="/tmp/hc/bar_out", n_frames=22):
    """Shot 22 as motion (happy-compliance-dynamics-v1.md): the tree's first bar peels off (its right end lifts about
    the left 0-6), comes off and grows to the hero size 6-12, and flies up over the robot's hat and out at the top
    right 6-20 (ease-in, a trail). On 20 it is where S1's F08 has it on the screen (same place, size, angle), on 21
    where S1's F07 has it (half out), gone on 22: the exit here and the entry at F07-08 are one flight across the
    seam. The robot's eyes follow it. 14 Dec (Tomas): the shot ends on 21, as soon as the bar is out (the hold 22-38 cut:
    ~25 frames without the bar across the seam were the cold viewers' biggest risk)."""
    import xmas_set as xs
    os.makedirs(outdir, exist_ok=True)
    S._measure(); speech.series_look(); hc.enable(); _poses()
    lerp = lambda a, b, u: a + (b - a) * u
    shot = dict([s_ for s_ in SHOTS if s_["n"] == 22][0]); shot.pop("key", None)
    dummy = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    x0, base = HR.TREE
    ox, oy = xs.tree(kit.Ctx(dummy, 0), x0, base, HR.TREE_S, censored=(), seed=950)[0]
    # S1's F08 and F07 (hc_stage4 path), on the screen, put into this camera's room units
    import hc_stage4 as s4
    # 14 Dec (Tomas): screen direction. In S1 the bar comes in at the RIGHT edge moving left (F07 -> F08), so here it
    # leaves through the LEFT edge moving left: up off the tree and out at the top left, at F07's angle and the hero
    # size. (v1 matched F08's screen place instead and so left at the right: the flight reversed across the cut.)
    t20 = _screen_to_world("S8", -60, 250); r20 = -1.0          # fully out past the left edge on 20
    t21 = t20; r21 = r20
    tw, th = HR.BAR_HERO[0] * HR.BAR_TREE, HR.BAR_HERO[1] * HR.BAR_TREE
    p_lift = (ox - tw / 2 * math.cos(0.08), oy - tw / 2 * math.sin(0.08))   # the left end it turns about
    rx, ry = S.MARKS["ROBOT_END"]
    up = _screen_to_world("S8", 120, 300)                       # it rises over the tree's left side first
    c1 = (ox + 6, up[1] + 20); c2 = (up[0] - 10, up[1] - 30)
    bez = lambda u: tuple((1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c_ + u ** 3 * d
                          for a, b, c_, d in zip((ox, oy), c1, c2, t20))
    hist = []
    FAULTS.clear(); ARM_LOG.clear()
    for n in range(n_frames):
        import canon_hands as ch
        ch.frame()
        size = 1.0
        if n <= 6:                                       # the corner lifts: the bar turns about its left end
            a = lerp(0.08, -0.55, (n / 6.0) ** 1.5)
            pos = (p_lift[0] + tw / 2 * math.cos(a), p_lift[1] + tw / 2 * math.sin(a)); rot = a; size = 0.0
        elif n <= 20:
            u = ((n - 6) / 14.0) ** 1.6                  # ease-in
            pos = bez(u); rot = lerp(-0.55, r20, u); size = min(1.0, (n - 6) / 6.0)
        elif n == 21:
            pos, rot = t21, r21
        else:
            pos = None
        if pos is not None:
            hist.append(pos)
        sc_ = lerp(HR.BAR_TREE, 1.0, size)
        if n < 6:
            look = (-1, 0.4)
        elif n <= 22:
            sx_, sy_ = pos if pos is not None else t21
            dx_, dy_ = sx_ - rx, sy_ - (ry - 120)
            m = max(abs(dx_), abs(dy_)) or 1
            look = (dx_ / m, dy_ / m)
        else:
            look = (1, -1)
        fr = Frame(shot)
        c, k = fr.c, fr.k
        fig = shot["fig"][0]
        kw = dict(fig[2]); kw["look"] = look
        front = [lambda k_, a=(fig[0], fig[1], kw, fig[3], fig[4]): figure(fr, *a)]

        def bar(k_):
            c_ = k_.c
            if 7 <= n <= 21 and len(hist) >= 2:          # a trail along where it has just been
                c_.set_source_rgba(0.15, 0.13, 0.12, 0.5); c_.set_line_width(1.2); c_.set_line_cap(1)
                pts = hist[-4:]
                for i in (-3, 0, 3):
                    c_.move_to(pts[0][0], pts[0][1] + i)
                    for p_ in pts[1:]:
                        c_.line_to(p_[0], p_[1] + i)
                    c_.stroke()
            if pos is not None:
                HR.bar(k_, pos[0], pos[1], HR.BAR_HERO[0] * sc_, HR.BAR_HERO[1] * sc_, rot=rot, seed=1440)
        front.append(bar)
        c.save(); HR.view(c, fr.cx, fr.cy, fr.z)
        HR.room(k, censored=range(1, 8), front=front)
        c.restore()
        zones(fr, dict(n="22m/%d" % n))
        S.mock_app(c)
        fr.s.write_to_png(os.path.join(outdir, "f%03d.png" % n))
    hc.disable()
    return t20, t21
