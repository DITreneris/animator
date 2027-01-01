"""The Double Agent 15b in two parts: the throne gags (30 Dec, Tomas "darom": out of the gag library, no new generations). STILLS stage.
  part 1  0:00   a_*   the tug: the armrest comes off in Don's fist (bloopers' armrest_snap: its idea and its splinters), he goes backwards with it
          0:24   m_*   through the mask's eye holes: Don beams, behind him Father turns round on Don's own throne (library throne_spin); cut to 0:00
  part 2  7.4    c_*   Don sits, his feet on the robot; the clip it wants was holding the seat (library seat_drop, da_drop15)
Opt-in: nothing of it is drawn by the 15b v9 build."""
import math
import os
import sys

import cairo

import kit

UP = os.environ.get("UPTIMEZ", "/home/claude/uptimez")
_T = {}


# ---- part 1, 0:00: the armrest ---------------------------------------------------------------------------------------------------
def _bits():
    if "bits" not in _T:
        import ast
        import random
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "blp_3.py")).read(); ns = {"np": __import__("numpy"), "cairo": cairo}
        for node in ast.parse(src).body:                      # its colours and the piece's drawing only (the module itself loads a film)
            if (isinstance(node, ast.FunctionDef) and node.name in ("bit", "torn")) or (isinstance(node, ast.Assign) and ast.unparse(node).startswith("(GOLD, LEA")) or (isinstance(node, ast.Assign) and ast.unparse(node).startswith("GOLD, LEA")):
                exec(compile(ast.Module([node], []), "<blp_3>", "exec"), ns)
        r = random.Random(7); P = []
        for kind, m, sz in (("gold", 9, (7, 13)), ("lea", 4, (6, 10)), ("foam", 5, (7, 11)), ("bolt", 3, (8, 10))):
            for _ in range(m):
                P.append(dict(kind=kind, vx=r.uniform(-240, 260), vy=-r.uniform(160, 520), r=r.uniform(*sz), sp=r.uniform(-14, 14), sh=[r.uniform(.65, 1.3) for _ in range(5)]))
        _T["bits"] = ns["bit"], P
    return _T["bits"]


def _loose_arm(k, R):
    """the armrest alone, in the throne's own units (dh_props.ceo_chair), its torn end down"""
    import dh_props as P
    c = k.c; tx, tf, ts = R.THRONE; c.save(); c.translate(tx, tf); c.scale(ts, ts); c.rotate(.04)
    kit.cut(k, [(80, -112), (84, -122), (87, -108), (91, -120), (94, -107), (98, -112), (100, -168), (88, -172)], P.GOLD, shadow=False, lw=2.2)
    kit.cut(k, [(72, -178), (114, -178), (116, -160), (74, -160)], P.LEATHER, lw=2.2); c.restore()


def armrest(D, face, mouth=None, throne=0.0, lean=0.0, dx=0.0, lift=0.0, bits=None, robot=0.0, strokes=False, bend=0.0, whole=False, cam=(1.12, 238, 470), rest=False, click=False, robx=0.0, pdx=None, rin=(0.0, 0.0), club=None):
    """one drawing on S8r's floor. throne: how far it has rolled off with the robot; lean, dx, lift: Don with the armrest, about his heels;
    bits: seconds after the break; cam: zoom and the floor's point at the frame's middle"""
    import da_robot15 as RB
    RB.install()
    import da_faces15 as F5
    import da_frame15 as FR
    import da_hand_gate as g
    import da_s8r as R
    import dh_props as P
    from da_layouts import ds
    R.V2[0] = True; R.use("v4"); R._SOLVED.clear(); sol = R.solve(); base = dict(R.LAYOUTS["v4"]); T0 = R.THRONE
    x, f = R.L["DON_X"], R.L["DON_FEET"]; heel = x + 34 * R.DON[2]
    keep = dict(held=R._don_held, cl=R.clutch_v4, chair=P.ceo_chair, pipe=R.pad_piping, arms=P.ARMS_ON[0], rob=R._robot_v2, roll=R.roll_on_floor, room=R.room)
    cam = _in(*cam)
    Mx = cairo.Matrix(cam[0], 0, 0, cam[0], 270 - cam[0] * cam[1], 480 - cam[0] * cam[2])

    def moved(k, fn):
        if bend:                                             # (31 Dec, "Donas krenta kaip lenta") he breaks at the belt; his legs stagger under him
            import da_hand_gate as g_
            c = k.c; s_ = R.DON[2]; hy = f - 98 * s_; px = x - 44 * s_; w = 60 * s_; c.save(); c.translate(heel + dx, f - lift); c.rotate(lean); c.translate(-heel, -f)
            try:
                c.save(); c.rectangle(x - w, hy - 9 * s_, 2 * w, 900); c.clip()
                with g_.paused():
                    g_.layer("his legs, then his top turned at the belt"); fn()
                c.restore(); c.save(); c.translate(px, hy); c.rotate(bend); c.translate(-px, -hy); c.set_antialias(1); c.set_fill_rule(1)
                c.rectangle(-3000, -3000, 6000, 6000); c.rectangle(x - w, hy + 1, 2 * w, 60 * s_); c.rectangle(-2900, hy + 1 + 60 * s_, 5800, 2000); c.clip(); c.set_antialias(0); c.set_fill_rule(0)
                try:
                    return fn()
                finally:
                    c.restore()
            finally:
                c.restore()
        c = k.c; c.save(); c.translate(heel + dx, f - lift); c.rotate(lean); c.translate(-heel, -f)
        try:
            return fn()
        finally:
            c.restore()

    def held(k, s_):
        if pdx is not None:                                  # the piece is in the robot's gripper now
            k.c.save(); k.c.translate(pdx, 0); _loose_arm(k, R); k.c.restore()
        if click or pdx is not None:                                            # empty-handed, pushed aside
            c = k.c; c.save(); c.translate(dx, 0); arms = (D.HANG01[0], D.HANG01[1]) + tuple(s_["don"][2:]); D._DOWN01[0] = True
            try:
                return D._don_free(R, k, arms, "hard", (-1, 0), mouth)
            finally:
                c.restore(); D._DOWN01[0] = False
        if whole:
            return keep["held"](k, s_)
        kit.MOUTH[0] = mouth

        def fn():
            if club:                                         # (da_gest15) the piece goes up with his fist, drawn by his arm
                return keep["held"](k, s_)
            _loose_arm(k, R); return keep["held"](k, s_)
        try:
            return moved(k, fn)
        finally:
            kit.MOUTH[0] = None

    rob_ = None

    def away(fn):
        def run(k, *a, **kw):
            k.c.save(); k.c.translate(-throne + (rin[0] if fn is rob_ else 0), rin[1] if fn is rob_ else 0)
            try:
                return fn(k, *a, **kw)
            finally:
                k.c.restore()
        return run
    def room(k):                                              # the same floor, wider than the frame, under this drawing's camera
        c = k.c; c.transform(Mx); c.set_source_rgb(*kit.WALL); c.rectangle(-400, -400, 1400, 400 + R.HZ); c.fill()
        kit.rect(k, -400, R.HZ - 14, 1400, 16, R.SKIRT, 5701, shadow=False, lw=1.8); c.set_source_rgb(*kit.FLOOR); c.rectangle(-400, R.HZ + 2, 1400, 900); c.fill(); R.tape(k)
        if rest:
            bit, Q = _bits()
            for q, (px, py, a) in zip([Q[i] for i in (0, 4, 9, 14, 18, 2, 15)], ((318, 34, .3), (286, 52, 2), (262, 26, 1), (338, 58, .6), (300, 74, 1.4), (356, 40, 2.6), (240, 60, .2))):
                bit(c, q, px, R.FEET + py, a)
    R.room = room
    if not whole and not click:
        P.ARMS_ON[0] = (-1,); R.pad_piping = lambda *a, **kw: None
    if click and not robx:                                   # the robot on the throne's other side: the same hold, turned over; its badge the right way round
        def turned(k, *a, **kw):
            c = k.c; c.save(); c.translate(2 * T0[0], 0); c.scale(-1, 1)
            try:
                return keep["rob"](k, *a, **kw)
            finally:
                c.restore(); c.save(); c.translate(2 * T0[0] - 64, 599); c.rotate(.12); c.scale(1.25, 1.25)
                kit.rect(k, -23, -18, 46, 37, (1, 1, 1), 5702, shadow=False, lw=1.8); c.set_source_rgb(.17, .71, .45); c.rectangle(-22, -17, 44, 8); c.fill()
                kit.text(k, "HR", 0, 5, 19, kit.INK); c.restore()
        R._robot_v2 = turned
    R._don_held = held; R.clutch_v4 = (lambda *a, **kw: None) if click or pdx is not None or club else (lambda k, *a: moved(k, lambda: keep["cl"](k, *a))) if not whole else keep["cl"]
    if robx:                                                 # (30 Dec) it has rolled round to Don: its gripper on the piece in his fist
        still_ = R._robot_v2

        def over(k, *a, **kw):
            k.c.save(); k.c.translate(robx, 0)
            try:
                return still_(k, *a, **kw)
            finally:
                k.c.restore()
        R._robot_v2 = over
    else:
        rob_ = R._robot_v2; R._robot_v2 = away(rob_)
    FR.AT[:] = ["b01", 0]; F5.DON["b01"] = [(0,) + tuple(face)]
    try:
        with ds.no_badges(), D.review_front(force=True):
            P.ceo_chair = away(P.ceo_chair); surf, _ = R.render("start", scale=1)
    finally:
        R._don_held, R.clutch_v4, P.ceo_chair, R.pad_piping, P.ARMS_ON[0], R._robot_v2, R.roll_on_floor, R.room = [keep[q] for q in ("held", "cl", "chair", "pipe", "arms", "rob", "roll", "room")]
        kit.MOUTH[0] = None
    c = cairo.Context(surf); c.transform(Mx); hx, hy = T0[0] + 90 * T0[2] - throne * .6, T0[1] - 118 * T0[2]
    if strokes:
        for a in (-2.3, -1.6, -.9, -.2, 2.6):
            for col, w in ((kit.INK, 7), ((1, .97, .88), 3.4)):
                c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.new_path(); c.move_to(hx + 24 * math.cos(a), hy + 24 * math.sin(a)); c.line_to(hx + 48 * math.cos(a), hy + 48 * math.sin(a)); c.stroke()
    if bits is not None:
        bit, Q = _bits()
        for q in Q:
            y = hy + q["vy"] * bits + 900 * bits * bits; fl = T0[1] + 6 + (q["r"] * 977 % 1) * 62
            bit(c, q, hx + 1.3 * q["vx"] * bits, min(y, fl), q["sp"] * bits if y < fl else .4 + q["sp"])
    R.use("v4"); R._SOLVED.clear()
    return surf


# ---- part 2, 7.4: the clip held the chair ----------------------------------------------------------------------------------------
def _face(c, x, y, r, eyes, mouth):
    """a library face over the take's own: his skin first"""
    import da_faces15 as F5
    c.save(); c.translate(x, y); c.scale(r / 50.0, r / 50.0); c.set_source_rgb(*kit.PEOPLE["DON"]["skin"]); c.save(); c.scale(41, 42); c.translate(0, .10); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill(); c.arc(33, -27, 11, 0, 7); c.fill()
    F5._E[0] = eyes; F5._paste(c, "don", 0, 4, eyes, 0, False); F5._paste(c, "don", 0, 4, mouth, 1, False); c.restore()


RIM = [1.13]


def rim(c, X, Y, Z, n):
    """the light rim round his bald head and on his curl, against the black chair back"""
    c.save(); c.set_line_cap(1); c.set_source_rgb(.50, .39, .30); c.set_line_width(2.1); c.new_path(); c.arc(X, Y, Z * RIM[0], math.radians(222 if n <= 64 else 200), math.radians(318 if n <= 64 else 340)); c.stroke()
    c.set_line_width(1.5); u_ = Z / 28.0; c.new_path(); c.move_to(X + 1 * u_, Y - 31 * u_); c.curve_to(X - 4 * u_, Y - 44 * u_, X + 12 * u_, Y - 50 * u_, X + 10 * u_, Y - 41 * u_); c.curve_to(X + 9 * u_, Y - 36 * u_, X + 3 * u_, Y - 39 * u_, X + 5 * u_, Y - 42 * u_); c.stroke(); c.restore()


ARM74 = []                                                   # his arm in each drawing, for da_gest15.gate
LOG74 = []                                                   # what was drawn where, for da_prop_gate
PIN = (-1.0, -31.0, 3.7, 0.0)                             # the clip through the post: from the throne's middle and floor; size; lying
PULLX = 25                                                   # from the gripper to the clip's middle


def clip74(D, n, face=None, robot="under", star=True, cam=None, shake=0.0, clip=True, dx=0, hop=(0.0, 0.0), rx=0.0, tilt=None, at=None, pin=None, behind=False, arm=None):
    """n: the library take's frame (62 feet up, 66-70 falling, 80 landed). robot: under (his footstool) / pull (down at the clip) / show (the clip up)"""
    import da_anim_s1 as A
    import da_anim_s7 as S7
    import da_drop15 as DP
    import da_layouts as L
    from da_motion import frame

    def clip_(k, x, y, s_, a):
        old = L.sd.CLIPS_V2[0]; L.sd.CLIPS_V2[0] = True
        try:
            L.sd.paperclip(k, x, y, L.CLIP_S * s_, a)
        finally:
            L.sd.CLIPS_V2[0] = old
        LOG74.append(("clip", x, y))
    TX0, F, TS = L.TX, L.F, L.TS; f0 = F + 26; s = TS * 1.0; TX, f = TX0 + hop[0], f0 - hop[1]          # hop: the throne with him on it, along and up

    def cast(k_):
        c = k_.c; h = {}; hub = (TX + 62 * TS, f - 2); rs = dict(under=TX + 172 * TS, pull=TX + 150 * TS, show=TX0 + 262 * TS)[robot] + rx
        L.shadow(k_, TX, f0 + 2, 96 * TS)
        if robot == "under":
            h["robot"] = A.robot_canon(k_, rs, f + 6, {}, tilt=0.0, look=(-1, -.3))
        if behind:                                           # it rolls round the back of the throne
            LOG74.append(("robot", rs, f0)); h["robot"] = A.robot_canon(k_, rs, f0 + 14, {-1: ("grip", (rs - 38, f0 - 104))}, tilt=0.0 if tilt is None else tilt, look=(-1, 0) if tilt else (1, -.2)); LOG74.append(("grip", rs - 38, f0 - 104)); clip_(k_, rs - 40, f0 - 112, 3.4, 1.2)
        if pin:                                              # (31 Dec, two reviews: a clip under a wheel holds no seat up) the pin through the seat's post
            clip_(k_, TX + PIN[0], f + PIN[1], PIN[2], PIN[3])
        LOG74.append(("don", TX, f)); ARM74.append(arm); DP.draw(k_, n, TX, f, s, arm)
        su, _, _, (hx, hy, r) = DP.frame(n); z = s / DP.PX
        X, Y, Z = TX + (hx - DP.BASE[0]) * z, f + (hy + r - DP.BASE[1]) * z, r * z; h["don"] = (X, Y, Z)
        if n >= 80 or n <= 64:                               # (both fresh viewers: "the black chair back reads as hair") a light rim round his bald head and on his curl
            rim(c, X, Y, Z, n)
        if face:
            _face(c, X, Y, Z, *face)
        if star:
            import da_anim_s6 as S6
            S6.medal(k_, *((X + 4, Y - Z * .92) if star is True else (TX0 + star[0], f0 + star[1])), ang=.3 if star is True else star[2])
        if robot != "under" and not behind:
            at_ = at or ((hub[0] + 6, hub[1] - 6) if robot == "pull" else (rs - 38, f0 - 104))
            h["robot"] = A.robot_canon(k_, rs, f0 + 14, {-1: ("grip", at_)}, tilt=(-.35 if robot == "pull" else 0.0) if tilt is None else tilt, look=(-1, .9 if robot == "pull" else 0))
            LOG74.append(("grip", at_[0], at_[1])); LOG74.append(("robot", rs, f0))
            if not pin:
                clip_(k_, at_[0] - (PULLX if robot == "pull" else 2), at_[1] - (0 if robot == "pull" else 8), PIN[2] if robot == "pull" else 3.4, PIN[3] if robot == "pull" else 1.2)
        return h
    if cam is None:
        cam = (TX + 52, F - 132, 2.0)
    q_ = _in(cam[2], cam[0], cam[1]); cam = (q_[1], q_[2], q_[0])
    H = {}

    def cast2(k_):
        H.update(cast(k_)); return H
    su = frame(cast2, cam, tag=False, clips=0, office=dict(client="seated", sofia=False, pam="with_plan"), throne_dx=5000)
    return su, H, cam


# ---- part 1's end: through the mask ----------------------------------------------------------------------------------------------
def spin(n):
    """the library's throne_spin, Pam out of it, our ticket's words on its blank card (only while it faces us)"""
    if ("sp", n) not in _T:
        import cv2
        import numpy as np
        sys.path.insert(0, os.path.join(UP, "src")); import gags; sys.path.pop(0)
        t = _T.setdefault("spin", gags.Take("throne_spin")); q = t.key(n).astype(np.float32); a = q[..., 3:] / 255; m = (q[..., 3] > 40).astype(np.uint8)
        cut = 716 if 24 < n < 84 else 690; m[:, cut:] = 0
        q[..., 3] *= m; a = q[..., 3:] / 255; px = np.ascontiguousarray(np.dstack([q[..., :3] * a, q[..., 3]]).round().astype(np.uint8))
        _T["sp", n] = cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]), px
    return _T["sp", n][0]


def mask(D, n, face=(97, None, 0), black=False, z=1.0):
    """what she sees through the holes: he beams at her, behind him Father goes round on Don's throne"""
    import da_faces15 as F5
    import da_frame15 as FR
    import da_layouts as L
    from da_motion import frame
    FR.AT[:] = ["b68", 0]; F5.DON["b68"] = [(0,) + tuple(face)]
    TX, F, TS = L.TX, L.F, L.TS

    su = frame(lambda k_: {}, (TX + 90, F - 170, 2.0), tag=False, clips=0, office=dict(client="stand", sofia=True), throne_dx=5000)
    c = cairo.Context(su); k = kit.Ctx(c, 0); q = .56
    c.save(); c.translate(398, 438); c.scale(q, q); c.set_source_surface(spin(n), -546, -330); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    if n < 32 or n > 82:                                      # the ticket's words on the library's blank card
        x, y = 398 + ((450 if n < 24 or n > 82 else 420) - 546) * q, 438 + (214 - 330) * q
        c.select_font_face(kit.FONT); c.set_source_rgb(.72, .08, .12); c.set_font_size(13)
        for t_, yy in (("REVIEW", -3), ("TOMORROW", 11)):
            c.set_font_size(13 if yy < 0 else 11); e = c.text_extents(t_); c.move_to(x - e.x_advance / 2, y + yy); c.show_text(t_)
    L.dp.don(k, 142, 428 + 302 * 1.75, 1.75, "stand", "happy", (1, 0), chin=1)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(out); c.set_source_surface(su, 0, 0); c.paint()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, 540, 960)
    H = ((137, 430, 128), (403, 430, 128))
    for x, y, r in H:
        c.new_sub_path(); c.arc(270 + (x - 270) * z, 420 + (y - 420) * z, r * z, 0, 7)
    c.set_source_rgb(.955, .945, .92); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.save(); c.translate(540, 0); c.scale(-1, 1); c.select_font_face(kit.FONT, 0, 1); c.set_source_rgba(.13, .11, .10, .16)             # the page from behind: its words the wrong way round
    for t_, yy, sz in (("AGENDA:", 190, 52), ("WITHOUT", 690, 78), ("HIM", 780, 78)):
        c.set_font_size(sz); e = c.text_extents(t_); c.move_to(270 - e.x_advance / 2, yy); c.show_text(t_)
    c.restore()
    for x, y, r in H:
        X, Y = 270 + (x - 270) * z, 420 + (y - 420) * z
        c.set_source_rgba(0, 0, 0, .20); c.set_line_width(9); c.new_path(); c.arc(X, Y, r * z - 4, 3.3, 5.6); c.stroke()
        c.set_source_rgb(*kit.INK); c.set_line_width(4.2); c.new_path(); c.arc(X, Y, r * z, 0, 7); c.stroke()
    return su, out


def say(su, text, head, mouth=None, mono=False, others=(), pin=None, aim=None, above=None, top=False, over=None):
    """a line of the film as the canon draws it, and its gate's faults"""
    import speech
    import speech_gate as sg
    c = cairo.Context(su); k = kit.Ctx(c, 0); before = sg.snapshot(su); speech.ROBOT[0] = bool(mono); speech.TOP_FIRST[0] = above is not None and top
    try:
        if over:                                              # row "overhead", its box off the button rail: right edge, bottom and widest row given
            rows, size, font, bw, bh = speech._metrics(k, text.upper() if mono else text, mono, over[2]); box, tip = (over[0] - bw, over[1] - bh, over[0], over[1]), above
            speech._paint(k, box, tip, rows, size, font, mono)
        else:
            box, tip = speech.draw(k, text, head, mouth=mouth, above=above, mono=mono, others=others, avoid=[sg.RAIL], pin=pin, aim=aim)
    finally:
        speech.ROBOT[0] = speech.TOP_FIRST[0] = False
    print("  ", text, "box", [round(v) for v in box], "tip", tip and [round(v) for v in tip], sg.check(su, box, tip, list(others) + [head], above=above, aim=aim, before=before, avoid=[sg.RAIL], fill=speech.TINT if mono else None))
    return su


# ---- the shots of v9 that stay: closer, with the library's faces (30 Dec) -------------------------------------------------------------
REF = {                                                      # (31 Dec, Tomas: "mes rodome short, kam statyti ant kojų visą filmą": who speaks fills the frame, from the waist; a face >= 20 mm on a phone, da_size_gate)
       "5.4": [(0, 2.25, .16, .245), (76, 2.5, .55, .205)], "6.1": [(0, 2.1, .01, .15)], "6.2": [(0, 2.7, .545, .235), (42, 2.3, .27, .23)], "6.3": [(0, 1.25, .13, .15)],
       "6.4": [(0, 1.6, .185, .205)], "6.4m": [(0, 1.3, 0, .2)], "6.5": [(0, 1.7, .205, .25)], "6.7": [(0, 1.45, .16, .26)],
       "6.8": [(0, 1.6, .05, .32), (20, 2.9, .07, .60), (35, 1.6, .05, .32), (68, 4.0, .645, .372)], "7.2": [(0, 1.6, .05, .375), (33, 1.0, 0, 0), (50, 1.6, .2, .375)],
       "7.3": [(0, 1.12, .03, .13), (40, 2.0, .5, .40), (52, 3.0, .26, .44), (64, 1.0, 0, 0), (98, 1.8, .28, .14)], "8.1h": [(0, 1.0, 0, 0)]}
# the shots with a camera of their own (part 1's opening, part 2's clip): the same crops, laid into that camera
CROP = [None]
C01 = [(0, 1.35, .26, .22), (41, 1.9, .385, .135), (77, 2.6, .06, .43), (110, 1.75, .60, .13), (138, 1.25, .17, .18)]
C74 = [(0, 1.35, .02, .22), (18, 2.2, .20, .50), (38, 1.35, .02, .22), (52, 2.3, .55, .42), (99, 1.9, .06, .27), (134, 2.3, .55, .42), (156, 1.3, -.175, .22)]


def at(rows, j):
    CROP[0] = [r for r in rows if r[0] <= j][-1][1:]


def _in(z0, x0, y0):
    """a camera (zoom, the world's point at the frame's middle) with the crop in it"""
    if not CROP[0]:
        return z0, x0, y0
    z, l, t_ = CROP[0]; return z0 * z, x0 + ((l + .5 / z) * 540 - 270) / z0, y0 + ((t_ + .5 / z) * 960 - 480) / z0


DON = {"5.4": [(0, 119, None, 0), (16, 105, (105, 70, 45), 0), (72, 101, None, 0), (100, 122, None, 0), (122, 115, None, 0)], "6.2": [(0, 94, None, 0)],
       "6.4": [(0, 92, None, 0), (12, 97, None, 0), (24, 97, (97, 70, 45), 0), (50, 105, None, 0)], "6.8": [(0, 97, None, 0)], "6.8b": [(0, 105, None, 0)],
       "7.2": [(0, 105, None, 0), (36, 99, None, 0), (50, 98, (98, 70, 45), 0), (74, 98, None, 0)]}


# ---- the gags in time (30 Dec): one drawing per two frames; the lines' windows are (start, end) in the shot's seconds ------------------
LINES01 = dict(don1=(1.50, 2.50), rob=(2.62, 3.60), don2=(3.72, 4.52)); LEN01 = 6.3; SAY01 = dict(b1=1.50, b2=2.62, b3=3.72)
LINES74 = dict(rob1=(1.75, 3.15), don=(3.30, 4.37), rob2=(4.45, 5.20)); LEN74 = 5.9; SAY74 = {"run:r3a": 1.75, "c3": 3.30, "c4": 4.45}
LEN_MASK = 1.5


def _tk(td, lid, at, eyes, shut):
    """the library mouth of the take itself: open where it sounds, two openings in turn, shut between the words"""
    import da_split as D
    return (eyes, (71, 70)[int(td * 15) % 2] if D.talk(lid, at, td + 1e-4) else shut, 0)


def s01(D, t):
    """the tug, the snap, he flies back with the piece; the two lines and "With who?"; the robot takes it off him and sets it back"""
    from da_motion import ease, ease_out, seg
    td = int(t * 15 + 1e-6) / 15.0; W = LINES01; e = lambda a, b: ease(seg(td, a, b))
    import da_gest15 as G15
    up_ = G15.club(td) if 1.35 <= td < 2.55 else None; G15.set_("0.1b" if td >= 3.6 and td < 4.59 else "0.1", td, {-1: up_})
    if td < 0.27:                                            # both pull: he leans into it (frame 0: upright)
        return armrest(D, (91, None, 0), whole=True, cam=(1.05, 255, 452)) if td < 0.10 else armrest(D, (60, 37, 0), throne=2 * (td - .07) / .13, lean=.05 * (td - .07) / .13, dx=3 * (td - .07) / .13, cam=(1.05, 255 + 11 * (td - .07) / .13, 452))
    if td < 1.35:
        u = td - 0.27; out = ease_out(seg(u, 0, .40)); up = e(0.95, 1.27)
        return armrest(D, (60, 37, 0) if td < 1.05 else (91, None, 0), throne=8 + 34 * out, lean=(.05 + .09 * out) * (1 - up), bend=max(.001, (.10 + .30 * out) * (1 - e(.80, 1.10)) - .10 * math.sin(math.pi * seg(td, 1.05, 1.35))), dx=8 + 14 * out,
                       lift=5 * abs(math.sin(math.pi * seg(u, 0, .40) * 2)), strokes=u < .14, bits=.05 + u, cam=(1.03 - .03 * out, 292 + 93 * out, 452))
    hop = lambda a, n, w=.2: abs(math.sin(math.pi * (td - a) / w)) if a <= td < a + n * w else 0.0
    if td < 2.55:                                            # close on him: he stamps it out, two stamps and a step at them
        return armrest(D, _tk(td, "b1", SAY01["b1"], 40, 69), throne=42, lean=_lean01(td), rest=True, dx=22 - 16 * e(1.5, 1.9), lift=5 * hop(1.5, 2, .2), cam=(1.25, 318, 470), club=up_)
    if td < 3.66:                                            # it glides in to its post, then bobs with its line
        return armrest(D, (40, 69, 0) if td < 3.2 else (101, 69, 0), throne=0, lean=0, rest=True, dx=10, rin=(-64 * (1 - e(2.53, 2.9)), -9 * hop(2.94, 3, .2)), cam=(.86, 213, 398))
    if td < 4.59:                                            # looks round for one: a step back
        return armrest(D, _tk(td, "b3", SAY01["b3"], 101, 69), throne=42, lean=0, rest=True, dx=22 + 10 * e(3.72, 4.0), lift=5 * hop(3.72, 2, .16), cam=(1.25, 318, 470))
    C = (1.12, 354, 480); go = e(4.59, 4.95); took = e(5.12, 5.38); snap = td >= 5.45
    if took <= 0:                                            # it rolls round the throne to him: its gripper on the piece in his fist
        return armrest(D, (101, 69, 0) if td < 4.87 else (91, None, 0), rest=True, dx=64, robx=1 + 243 * go, cam=C)
    if not snap:
        return armrest(D, (91, None, 0), rest=True, dx=64, robx=244 - 64 * took, pdx=64 * (1 - took), cam=C)
    return armrest(D, (119, None, 0), rest=True, click=True, dx=64 + 12 * e(5.45, 5.6), robx=180, strokes=td < 5.67, cam=C)


FALL74 = 1.27


def s74(D, t):
    """his feet on the robot; it wants its clip; the seat goes down; he hops after it, throne and all; it glides off"""
    from da_motion import ease, seg
    import da_layouts as L
    td = int(t * 15 + 1e-6) / 15.0; W = LINES74; e = lambda a, b: ease(seg(td, a, b)); f = L.F + 26; TS = L.TS
    C = (L.TX + 60, L.F - 128, 1.8); say_ = W["don"][0] <= td < W["don"][1]
    if td < 0.53:
        return clip74(D, 62, (97, 97) if td < .33 else (98, 98), "under", cam=C, pin=True)
    G = (L.TX + PIN[0] + PULLX, f + PIN[1])                  # the pin's end
    if td < FALL74:                                          # it goes down empty-handed, takes hold, draws it straight out, and nothing happens for a breath
        q = e(0.53, 0.87); out = 34 * e(1.0, 1.13); h0 = (L.TX + 172 * TS - 26, f - 62)
        return clip74(D, 64, (97, 97) if td < 1.13 else (91, 91), "pull", rx=22 * TS * (1 - q) + out, tilt=-.35 * q, at=(h0[0] + (G[0] - h0[0]) * q + out, h0[1] + (G[1] - h0[1]) * q), cam=C, pin=td < 1.0)
    u = int(round((td - FALL74) * 15)); fall = (66, 68, 70, 74, 76, 78, 80)
    back = -112 * TS * (1 - e(FALL74, FALL74 + .4))                   # it comes up with the clip and rolls clear
    if u < len(fall):
        q = (u + 1) / 7.0; return clip74(D, fall[u], None, "show", rx=back, star=(20 - 72 * max(0, q - .3) / .7, -290 + 302 * max(0, q - .3) / .7 if q > .3 else -230 - 60 * q / .3, 1.2 - 7 * q if q < 1 else .1), cam=C)
    a = W["don"][0]; n_ = 4; w = .25; v = max(0.0, min(n_, (td - a) / w)); k = int(v); fr = v - k
    x = 17 * (k + ease(fr)) if k < n_ else 17 * n_; up = 20 * math.sin(math.pi * fr) if 0 < v < n_ else 9 * abs(math.sin(math.pi * (td - 1.73) / .16)) if 1.73 <= td < 2.05 else 0.0
    run = 60 * e(a + .1, a + 1.0); gone = e(W["rob2"][1] - .02, W["rob2"][1] + .56); pan = 52 * e(a, a + 1.1)
    face = _tk(td, "c3", SAY74["c3"], 40, 69)[:2] if td >= a else (91, 91) if td < 2.6 else (40, 69)
    n = (80, 84, 88, 84)[int((td - a) * 7.5) % 4] if say_ else 88 if td >= W["don"][1] else 80
    q_ = int(round((td - a) * 15)); arm = None if td < a - .01 or td >= 4.98 else ("finger", -.10) if q_ == 0 else ("finger", .12) if q_ == 1 else ("point", (-.16, .06, .0, -.13, .07, .02)[min(q_ - 2, 5)] if q_ < 8 else (-.13, .07, .02)[min(q_ - 8, 2)] if q_ < 12 else 0.0)
    bob = 5 * abs(math.sin(math.pi * (td - W["rob1"][0]) / .24)) if W["rob1"][0] <= td < W["rob1"][0] + .96 else 0.0
    rs = L.TX + 262 * TS + run                               # it holds the clip out to him, up and down with its line
    return clip74(D, n, face, "show", star=(-52, 12, .1), hop=(x, up), arm=arm, rx=back + run, at=(rs - 38, f - 104 - 2.6 * bob), cam=(C[0] + pan, C[1], C[2])) if gone <= 0 else \
        clip74(D, n, face, "show", star=(-52, 12, .1), hop=(x, up), arm=arm, rx=back + run - 248 * gone, tilt=-.12 * math.sin(math.pi * gone), behind=True, cam=(C[0] + pan, C[1], C[2]))   # (round the back to his other side: there the next shot has it)


def s_mask(D, t):
    td = int(t * 15 + 1e-6) / 15.0
    return mask(D, 17 + int(td * 30))[1]


def _lean01(td):
    """"I'm not fine.": two stamps, then he thrusts himself at them, holds, comes back up"""
    from da_motion import ease, seg
    e = lambda a, b: ease(seg(td, a, b)); return .03 * e(1.37, 1.5) - .09 * e(1.72, 1.95) + .06 * e(2.27, 2.5)


def head01(t):
    """how far his head stands from its place at rest in the two close shots, frame units (the bubbles' tails go with it)"""
    from da_motion import ease, seg
    td = int(t * 15 + 1e-6) / 15.0; hop = lambda a, n, w=.2: abs(math.sin(math.pi * (td - a) / w)) if a <= td < a + n * w else 0.0
    if td < 2.55:
        return 1.25 * (-16 * ease(seg(td, 1.5, 1.9))) + 432 * math.sin(_lean01(td)), -1.25 * 5 * hop(1.5, 2, .2)
    return 1.25 * 10 * ease(seg(td, 3.72, 4.0)), -1.25 * 5 * hop(3.72, 2, .16)


def head74(t):
    """his head and the robot's in 7.4 against their places at 2.4 s"""
    from da_motion import ease, seg
    td = int(t * 15 + 1e-6) / 15.0; W = LINES74; a = W["don"][0]; n_, w = 4, .25; v = max(0.0, min(n_, (td - a) / w)); k = int(v); fr = v - k
    x = 17 * (k + ease(fr)) if k < n_ else 17 * n_; up = 20 * math.sin(math.pi * fr) if 0 < v < n_ else 0.0; e = lambda p, q: ease(seg(td, p, q))
    run = 60 * e(a + .1, a + 1.0); gone = e(W["rob2"][1] - .02, W["rob2"][1] + .56); pan = 52 * e(a, a + 1.1)
    return (1.8 * (x - pan), -1.8 * up), (1.8 * (run - pan), 0.0)
