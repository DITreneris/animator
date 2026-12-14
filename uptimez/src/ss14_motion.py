"""Secret Santa v14: the live layer on board v2's poses (Tomas 14 Dec, /grill-me "full animation": Q1 "A", Q2 "A").

Poses, hands, the mirror and the card stay board v2's (their gates passed). On top, at v13's time s (seconds of v13,
the clock ss_anim6 and the sound run on):
  mouths    v13's visemes (ss_visemes_v1.json, made from the same takes) moved line by line from v1's placement to
            v13's (ss_lips_v1.json -> ss_lips_v6.json); Pam, Sofía, Don as ss_anim draws them (_pam/_sofia/_don);
            the robot's screen talks while it has a viseme
  blinks    ss_anim.blinking (two drawings closed per period), sway ss_anim.sway (0.6 % breathing)
  drawings  on twos, 15 a second (v13's rhythm)
  bubbles   pop in over 0.12 s with the first word, gone 0.3 s after the last (Q2 "A")
  THUNK     xmas_bubbles.burst's own pop
Off (TIME[0] is None) the board draws exactly as before.

Accents (Tomas 14 Dec "darom" to the motion audit, within Q1 "A": no arm, hand or head drawn anew):
  no idle sway   ss_anim.sway is off in the room shots (the audit: no constant sine, no shared breathing)
  Pam, L1        a look: at us, then her eyes go to Sofía, a small lift on "nude?", then still, waiting
  Don, L5        the whole figure (card and hands with it, rigid) about his feet: lower before "Secret", up on it,
                 a small overshoot and settle, up again on "HR", a dip on "approved!", settled and still
  HR, THUNK      rigid: still, up, down hard on the impact frame (= the THUNK sound, ss14_sound.THUNK_V13), a rebound
                 and a smaller one, then still; the tick does not change; the word 70 -> 115 -> 103 -> 100 %, gone
                 nine frames after the impact
The rigs' returned points (head, hands, screen) are moved by the same transform, so the bubble and hand gates read
where things are drawn.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
import math

TIME = [None]                 # v13 seconds while animating; None = board stills
BUBBLE = [None]               # (first word, last word) of the shot's line, v13 seconds
POP, TAIL = 0.12, 0.30


def _retimed_visemes():
    v1 = json.load(open(os.path.join(HERE, "ss_visemes_v1.json")))
    a = json.load(open(os.path.join(HERE, "ss_lips_v1.json")))["lines"]
    b = json.load(open(os.path.join(HERE, "ss_lips_v6.json")))["lines"]
    n = int(44 * 12)
    out = {w: [""] * n for w in v1}
    for la, lb in zip(a, b):
        who, t1, t13, end13 = la[0], la[2], lb[2], lb[3]
        assert la[1] == lb[1], (la, lb)
        for i in range(int(t13 * 12), int(end13 * 12) + 3):
            j = i - int(round((t13 - t1) * 12))
            if 0 <= i < n and 0 <= j < len(v1[who]):
                out[who][i] = v1[who][j]
    return out


VIS13 = _retimed_visemes()
# Don's "Sofía." (v13 18.03-18.86) is now the 0.56 s word from on_voices/don_sofia.wav (ss14_sound.TAKE_V14): his mouth
# rests from the new word's end (rules-lipsync 2: back to rest within 3 frames of the line's end)
for _i in range(int((18.03 + 0.56) * 12) + 1, int(18.86 * 12) + 3):
    VIS13["DON"][_i] = ""


def drawn_time():
    """the drawing's time: on twos (15 a second)"""
    return int(TIME[0] * 15) / 15.0


def bubble_scale():
    """None: no bubble this frame; else 0..1 (the pop)."""
    if TIME[0] is None or BUBBLE[0] is None:
        return 1.0
    a, b = BUBBLE[0]
    t = TIME[0]
    if t < a or t > b + TAIL:
        return None
    return min(1.0, (t - a) / POP)


PX = 1.0 / 2.0                # the audit's px are 1080-wide; the room is drawn at 540


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _track(t, keys):
    """piecewise eased value from [(t, v), ...]"""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * _ease((t - t0) / (t1 - t0))
    return keys[-1][1]


# Don, L5 (v13 seconds; his line 8.65-10.78): the head's lift in 1080 px (- up)
DON_L5 = (8.35, 10.85, [(8.35, 5.0), (8.67, 5.0), (8.90, -2.0), (9.15, 0.0), (9.25, -2.0), (9.35, 0.0), (9.65, 0.0),
                        (9.95, -3.0), (10.10, 5.0), (10.25, 0.0), (10.50, 0.0)])     # halved: the arm and card carry it now
# Don, L5 gesture (grill Q2): his wide arm's shoulder angle (don_ss POSE_WIDE_CARD's -112), lower before "Secret",
# up in an arc on it, a small overshoot on "Santa!", settled; the card hand's IK target (rig units, - up) lifted on "HR"
DON_ARM = [(8.35, -98.0), (8.67, -98.0), (8.90, -110.0), (9.15, -116.0), (9.35, -112.0)]
DON_CARD = [(8.35, 0.0), (9.65, 0.0), (9.95, -4.0), (10.10, -3.0), (10.25, -3.5)]   # -7 touched the shout (gate)
# Sofía, L2 gesture (her line 3.97-4.92): she checks her lips in the mirror on "lips": the mirror turns toward her
# (ss_hands6.MIRROR_TILT, hand and mirror together, about the grip) and her eyes go down into it, then back to Pam.
# (A lift was tried first: the raised mirror ran into her box's wall at once, the gate stopped it.)
SOF_L2 = (3.90, 5.30, [(3.90, 0.0), (5.30, 0.0)])   # Tomas 14 Dec "A": the mirror stays; only her glance (two tilts hit the box)
SOF_L2_LOOK = [(3.90, (1.0, 0.1)), (4.15, (1.0, 0.1)), (4.30, (-0.9, 0.8)), (4.75, (-0.9, 0.8)), (4.95, (1.0, 0.1))]
# Leans (degrees about the feet, rig's own `lean`; + = the head to screen-right), per line window, v13 seconds
LEANS = {          # extra tilt (degrees about the feet, rigid, + = head to screen-right) on top of the board's pose
    "PAM": [((1.30, 3.90), [(1.30, 0.0), (2.35, 0.0), (2.65, 2.5), (3.25, 2.0), (3.55, 1.5)]),          # L1 head tilts
            ((5.30, 6.75), [(5.30, 0.0), (5.95, 0.0), (6.20, 2.5), (6.60, 2.0)]),                      # L3 on "notice?"
            ((15.15, 17.70), [(15.15, 0.0), (16.30, 0.0), (16.60, 3.0), (17.30, 2.0)]),                # L7 hopeful
            ((35.34, 37.65), [(35.34, 0.0), (36.90, 0.0), (37.20, 2.5), (37.60, 2.0)])],               # L11 "get it?"
    "SOFIA": [],        # L4's tilt pushed her box into the mirror's clear zone (gate): third try at her spot, held back
    "DON": [((17.70, 18.95), [(17.70, 0.0), (17.95, 0.0), (18.15, -2.5), (18.80, -2.0)])],           # L8 "Sofía." to her
}
# Don, L9 (19.38-20.89): "full-length": his right hand, open (palm), up to his chest, then down his length, back
DON_L9 = (18.95, 21.34, [(18.95, None), (19.45, None), (19.65, (88, 72)), (19.95, (90, 72)), (20.35, (80, 125)),   # peak lower: at 30 the upper arm ran under the box
                         (20.75, (60, 120)), (21.15, None)])
# Robot head tilt (robot_mf head_rot, radians): L10 on "Anonymizing.", L12 on "He won't."
ROB_TILT = [((26.94, 30.14), [(26.94, 0.0), (27.50, 0.0), (27.72, 1.4), (27.95, 1.0), (28.70, 1.0), (28.95, 2.0),
                              (29.80, 1.5)]),        # 14 Dec: a nod on "Personal" too (the gate: 36 frames still)      # + : -2 took its box out of the safe area     # degrees, rigid about
            ((37.65, 39.10), [(37.65, 0.0), (37.85, 2.0), (38.30, 1.5)]),
            ((41.10, 41.85), [(41.10, 0.0), (41.42, 0.0), (41.50, -0.4), (41.62, 2.4), (41.74, 1.8)])]   # its nod at her glance                     # the wheel (head_rot's
#   screen point is not turned with it: the tail missed the screen)
# The two slow pushes (grill Q3 "A"): +6 % over the line, toward the speaker's face
PUSH = {}   # 14 Dec: L11's push broke the frame with her point (gate); the gesture carries the line   # L5 dropped: its frame has no room (the DON.CEO plate is cut from x1.02, a hand at x1.01)


# rules-motion 2 "no hold is frozen": breath, torso scale Y 1-2 % on a 90-120 frame sine, a phase per character
# (the rigid scale about the feet; its points are moved with it, so tails and boxes follow)
BREATH = {"PAM": (3.5, 0.0, 0.012), "SOFIA": (3.9, 1.4, 0.012), "DON": (3.3, 2.3, 0.010), "ROBOT": (4.0, 0.8, 0.012)}   # 0.006 was under the rule's 1-2 %


def breath(who):
    if TIME[0] is None or who not in BREATH:
        return 1.0
    per, ph, amp = BREATH[who]
    return 1.0 + amp * math.sin(2 * math.pi * (TIME[0] / per) + ph)      # on ones: a breath is not a drawing


def _anticipate(keys, share=0.15, lead=0.22):
    """rules-motion 1: a pose change is anticipation, action, overshoot, settle. The keys already overshoot and
    settle; before the first move, 15 % of the travel the other way over the 0.22 s before it (5-8 frames)."""
    for i, ((t0, v0), (t1, v1)) in enumerate(zip(keys, keys[1:])):
        if v1 != v0:
            if t1 - t0 < lead + 0.05:
                return keys
            dip = (t1 - lead, v0 - share * (v1 - v0))
            return keys[:i + 1] + [(t1 - lead - 0.05, v0), dip] + keys[i + 1:]
    return keys


def lean_of(who):
    if TIME[0] is None:
        return None
    for (a, b), ks in LEANS.get(who, ()):
        if a <= TIME[0] < b:
            return _track(drawn_time(), _anticipate(ks))
    return None


def push_z(lab):
    if TIME[0] is None or lab not in PUSH:
        return 1.0
    a, b = PUSH[lab]
    return 1.0 + 0.04 * _ease((drawn_time() - a) / (b - a))     # 6 % broke the frame's rules (L5)


# Pam, L1 (her line 1.65-3.82): where she looks
PAM_L1 = (1.30, 3.90, [(1.30, (0.0, 0.1)), (1.50, (0.0, 0.1)), (1.65, (-1.0, 0.0)), (3.25, (-1.0, 0.0)),
                       (3.40, (-1.0, -0.3)), (3.55, (-1.0, -0.15))])
# HR, THUNK (shot 10.85-11.40): body offset in 1080 px by frame from the shot's start (+ down)
THUNK_AT = 10.85
THUNK_IMPACT = 3                          # frame 3 = 10.95 s, the THUNK sound (ss14_sound.THUNK_V13)
THUNK_BODY = [0, 0, -3, 14, 14, 14, 12, -6, -2, 3, 2, 0]   # rules-motion 4: hit-stop, 3 frames held on contact
THUNK_SHAKE = {3: 20, 4: -13, 5: 8, 6: -4, 7: 2}          # the camera along the blow (down), 1080 px, gone in 5 frames
THUNK_WORD = {3: 0.70, 4: 1.15, 5: 1.03}  # then 1.0 to frame 12, gone from 13


def pre_frame():
    """Set what is read when a shot opens (ss_hands6 reads MIRROR_POSE as it patches): call before each room frame."""
    import ss_hands6 as sh
    sh.MIRROR_POSE = (-10, -80, 8, 0)
    if TIME[0] is not None and SOF_L2[0] <= TIME[0] < SOF_L2[1]:
        sh.MIRROR_TILT = _track(drawn_time(), SOF_L2[2])
    else:
        sh.MIRROR_TILT = 0.0


def shake_px():
    """the room camera's shake this frame, in 540 px (+ down); 0 outside the THUNK"""
    if TIME[0] is None or not (THUNK_AT <= TIME[0] < THUNK_AT + 0.6):
        return 0.0
    return THUNK_SHAKE.get(thunk_frame(), 0) * PX


def thunk_frame():
    return int(round((TIME[0] - THUNK_AT) * 30))


def thunk_word_scale():
    if TIME[0] is None:
        return 1.0
    n = thunk_frame()
    if n < THUNK_IMPACT or n > THUNK_IMPACT + 9:
        return None
    return THUNK_WORD.get(n, 1.0)


def _within(win):
    return TIME[0] is not None and win[0] <= TIME[0] < win[1]


def _transformed(k, out, m):
    """out's points (rig space = the context's user space) moved by the cairo matrix m applied about nothing"""
    def mv(p):
        return m.transform_point(*p)
    o = dict(out)
    for key in ("head", "screen"):
        if key in o and o[key] is not None:
            o[key] = mv(o[key])
    if "hands" in o:
        o["hands"] = [mv(p) for p in o["hands"]]
    return o


# Tomas 14 Dec ("reikia ir robot lip sinc padaryti nes atrodo nebylus"): the robot's screen mouth (waiter_kit
# screen_face's talking mouth, its openness `talk`) from its own visemes (VIS13 "ROB", the Day One codes, rules-lipsync 1),
# shut on M/B/P, two frames ahead of the sound; its "proud" face (robot_ss) had no talking mouth: one is drawn there too
ROB_TALK = {"M": 0.0, "F": 0.2, "U": 0.3, "C": 0.35, "E": 0.5, "O": 0.75, "A": 1.0}
LEAD = 2 / 30.0


def _proud_talks():
    import robot_ss as rs
    import waiter_kit as w
    if getattr(rs, "_talk14", False):
        return
    o_screen = rs.screen

    def screen(k, state, look=(0, 0), talk=0.0, side=1, seed=0, t=0.0):
        o_screen(k, state, look, talk, side, seed, t)
        if TIME[0] is None or state != "proud" or talk <= 0.05:
            return
        c = k.c
        c.save()
        c.set_source_rgb(*w.SCREEN); c.save(); c.translate(0, 15); c.scale(10, 7); c.arc(0, 0, 1, 0, 2 * math.pi)
        c.restore(); c.fill()                                    # its smile off ...
        c.set_source_rgb(*w.GLOW)
        wd, h = 16, 4 + 12 * talk                                # ... the talking mouth of screen_face
        c.rectangle(-wd / 2, 11, wd, h); c.fill()
        c.restore()
    rs.screen = screen
    rs._talk14 = True


# ---------------------------------------------------------------- grill 14 Dec (B: the canon minimum + the missing gestures)
# Each gesture is an amount u (0 rest .. 1 the gesture) on four phases (rules-motion 1): anticipation 12 % the other
# way, action, overshoot 10 %, settle; and back. Times in v13 seconds (the lines' own windows).
def _phases(a, b, out_at, back_at, back_end):
    """keys for u: anticipate at a, reach (1.10) at b, settle 1.0, hold, back from back_at to 0 at back_end"""
    return [(a - 0.20, 0.0), (a, -0.12), (b, 1.10), (b + 0.18, 0.97), (b + 0.30, 1.0), (back_at, 1.0),
            (back_end, 0.0)]


# the robot (Tomas A): L10 "Personal data detected." its front arm up, the STOP palm (lesson 172); L12 "He won't." its
# near arm out to screen-left, toward Pam, and down. Arm angles in waiter_kit's convention (0 down, + toward +x).
ROB_STOP = ((26.94, 30.14), _phases(27.60, 27.90, None, 29.55, 29.95), (20, 0), (70, 95))      # upper arm out, forearm up     # far arm: up, palm out
ROB_PUMP = ((28.55, 29.30), [(28.55, 0.0), (28.70, -0.15), (28.84, 1.1), (28.98, 0.9), (29.12, 0.15), (29.30, 0.0)],
            (82, 68))      # 14 Dec: on "Anonymizing." the STOP palm pushes out once (the held arm read as still)
ROB_POINT = ((37.65, 39.10), _phases(37.78, 38.02, None, 38.55, 38.90), (-20, 0), (-78, -8))   # near arm: out left
# Pam (Tomas A): L7 a hopeful rise onto her toes (rigid, as Don's L5 lift); L11 "Will Don get it?" her right index
# to her gift on the counter behind her (canon `point`, the hand `quiet` while the arm rises, rules-hands row 32)
PAM_RISE = ((15.15, 17.70), [(15.15, 0.0), (15.90, 0.0), (16.02, 3.0), (16.22, -20.0), (16.40, -16.0), (17.20, -16.0),
                             (17.55, 0.0)])     # 1080 px, - up
PAM_POINT = ((35.34, 37.65), _phases(36.45, 36.72, None, 37.30, 37.62), (84, -36))   # out from her head (row 32)           # right hand target (body)


# rules-lipsync 2: "the loudest syllable of a phrase: a head nod of 2-4 degrees", eased over 3-4 frames. Measured on
# each line's own loudness (ss_lips_v6.json, v13 frames); the nod is rigid about the feet, on top of the lean.
def _nods():
    d = json.load(open(os.path.join(HERE, "ss_lips_v6.json")))
    who_of = {"PAM": "PAM", "SOF": "SOFIA", "DON": "DON"}
    out = {"PAM": [], "SOFIA": [], "DON": []}
    for who, txt, t0, t1 in d["lines"]:
        if who not in who_of:
            continue
        env = d[who][int(t0 * 30):int(t1 * 30) + 1]
        if not env:
            continue
        pk = t0 + (max(range(len(env)), key=env.__getitem__)) / 30.0
        out[who_of[who]].append(pk - 2 / 30.0)                   # with the mouth: two frames before the sound
    return out


NODS = _nods()
NOD_DEG = {"PAM": 3.0, "SOFIA": -2.5, "DON": -2.5}                # sign: toward the one they talk to


def nod_of(who):
    if TIME[0] is None:
        return 0.0
    t = drawn_time()
    for pk in NODS.get(who, ()):
        if pk - 0.25 <= t < pk + 0.45:
            a = NOD_DEG[who]
            return _track(t, [(pk - 0.25, 0.0), (pk - 0.12, -0.15 * a), (pk, a), (pk + 0.14, 0.2 * a),
                              (pk + 0.28, 0.05 * a), (pk + 0.45, 0.0)])
    return 0.0


# the last wide (41.10-41.85, 96 % still in v14l): Pam's eyes go from the floor to the robot (rules-motion 2: a gaze
# change in 3-4 frames)
PAM_END_LOOK = ((41.10, 41.85), [(41.10, (0.2, 1.0)), (41.38, (0.2, 1.0)), (41.50, (1.0, 0.1)), (41.85, (1.0, 0.1))])


def gest_u(win_keys):
    (a, b), ks = win_keys[0], win_keys[1]
    if TIME[0] is None or not (a <= TIME[0] < b):
        return None
    return _track(drawn_time(), ks)


def _mix(p0, p1, u):
    return tuple(x + (y - x) * u for x, y in zip(p0, p1))


def install():
    """Wrap ss14_board's rig helpers so that, while TIME is set, they draw through ss_anim's live versions."""
    import ss14_board as B
    import ss_anim as SA
    if getattr(B, "_motion", False):
        return
    _proud_talks()
    o_pam, o_sofia, o_don, o_robot = B.pam, B.sofia, B.don, B.robot
    S = B.S

    def live(fn):
        """v13's own frames keep v13's visemes; the room shots read VIS13, at the drawing's time; no idle sway."""
        o_vis, o_cur, o_sway = SA.VIS, SA.CUR[0], SA.sway
        SA.VIS, SA.CUR[0] = VIS13, drawn_time()
        SA.sway = lambda k_, x_, f_, s_, ph_, fn_: fn_()
        try:
            return fn()
        finally:
            SA.VIS, SA.CUR[0], SA.sway = o_vis, o_cur, o_sway

    def about_feet(k, x, f, sy, rot, fn):
        """the whole rig, rigid, scaled and turned about its feet; its points moved the same way"""
        import cairo
        c = k.c
        c.save()
        c.translate(x, f); c.rotate(rot); c.scale(1.0, sy); c.translate(-x, -f)
        m = cairo.Matrix(*c.get_matrix())
        try:
            out = fn()
        finally:
            c.restore()
        base = cairo.Matrix(*c.get_matrix()); base.invert()
        rel = cairo.Matrix(*m).multiply(base)                 # user->device after, then device->user before
        return _transformed(k, out, rel)


    def pam(k, mark="PAM", pose="stand", face="neutral", **kw):
        if TIME[0] is None:
            return o_pam(k, mark, pose, face, **kw)
        x, f = S.MARK[mark]
        kw.pop("mouth", None)
        if _within(PAM_END_LOOK[0]):                           # the last wide: from the floor to the robot (a reaction)
            ks = PAM_END_LOOK[1]
            kw["look"] = (_track(drawn_time(), [(t, v[0]) for t, v in ks]),
                          _track(drawn_time(), [(t, v[1]) for t, v in ks]))
        if _within(PAM_L1):
            ks = PAM_L1[2]
            kw["look"] = (_track(drawn_time(), [(t, v[0]) for t, v in ks]),
                          _track(drawn_time(), [(t, v[1]) for t, v in ks]))
        ln = (lean_of("PAM") or 0.0) + nod_of("PAM")
        import pam_mf as pm_
        import pam_ss as ps_
        gest = None
        u = gest_u(PAM_POINT)
        if u is not None and pose == ps_.POSE_SHY:
            pose = _mix(ps_.POSE_SHY, ps_.POSE_SHY[:2] + pm_.ik(1, PAM_POINT[2][0], pm_.BT + PAM_POINT[2][1]), u)
            gest = "point" if u > 0.6 else None

        def go():
            import hands_ps as hp_
            o = hp_.GEST[0]
            if gest:
                hp_.GEST[0] = (o[0], gest)
            try:
                return live(lambda: SA._pam(k, x, f, B.SC["PAM"], pose, face, **kw))
            finally:
                hp_.GEST[0] = o
        sy = breath("PAM")
        if _within(PAM_RISE[0]):
            lift = _track(drawn_time(), PAM_RISE[1]) * PX
            z = k.c.get_matrix()[3] or 1.0
            sy *= 1.0 - (lift / z) / (300 * B.SC["PAM"])
        return about_feet(k, x, f, sy, math.radians(ln), go)

    def sofia(k, pose="stand", face="neutral", **kw):
        if TIME[0] is None:
            return o_sofia(k, pose, face, **kw)
        x, f = S.MARK["SOFIA"]
        kw.pop("mouth", None)
        if TIME[0] is not None and SOF_L2[0] <= TIME[0] < SOF_L2[1]:
            t = drawn_time()
            kw["look"] = (_track(t, [(a, v[0]) for a, v in SOF_L2_LOOK]), _track(t, [(a, v[1]) for a, v in SOF_L2_LOOK]))
        ln = (lean_of("SOFIA") or 0.0) + nod_of("SOFIA")
        go = lambda: live(lambda: SA._sofia(k, x, f, B.SC["SOFIA"], pose, face, seed=95, **kw))
        return about_feet(k, x, f, breath("SOFIA"), math.radians(ln), go)

    def don(k, mark="DON", pose="stand", face="smug", **kw):
        if TIME[0] is None:
            return o_don(k, mark, pose, face, **kw)
        x, f = S.MARK[mark]
        import don_ss as ds_
        if _within(DON_L5) and pose == ds_.POSE_WIDE_CARD:
            t = drawn_time()
            cy = _track(t, DON_CARD)
            pose = (_track(t, DON_ARM), -18) + ds_.dm.ik(1, 72, ds_.BT - 26 + cy)
        ln = lean_of("DON")
        gest = None
        if _within(DON_L9) and pose == "stand":
            t = drawn_time()
            ks = DON_L9[2]
            for (t0, p0), (t1, p1) in zip(ks, ks[1:]):
                if t0 <= t <= t1:
                    u = _ease((t - t0) / (t1 - t0))
                    rest = ds_.dm.ik(1, 40 + 8, ds_.BT + 14 + 95)          # near the stand pose's hand
                    a0 = ds_.dm.ik(1, p0[0], ds_.BT + p0[1]) if p0 else rest
                    a1 = ds_.dm.ik(1, p1[0], ds_.BT + p1[1]) if p1 else rest
                    if p0 or p1:
                        pose = (-8, 0, a0[0] + (a1[0] - a0[0]) * u, a0[1] + (a1[1] - a0[1]) * u)
                        gest = "palm"
                    break
        def draw():
            import hands_ps as hp_
            if gest:
                o = hp_.GEST[0]
                hp_.GEST[0] = (o[0], gest)
            try:
                return live(lambda: SA._don(k, x, f, B.SC["DON"], pose, face, **kw))
            finally:
                if gest:
                    hp_.GEST[0] = o
        sy = breath("DON")
        if _within(DON_L5):
            lift = _track(drawn_time(), DON_L5[2]) * PX           # 540 px, - up
            z = k.c.get_matrix()[3] or 1.0                        # the camera's zoom (room -> 540)
            tall = 302 * B.SC["DON"]
            sy *= 1.0 - (lift / z) / tall
        return about_feet(k, x, f, sy, math.radians((ln or 0.0) + nod_of("DON")), draw)

    def robot(k, mark="ROBOT", pose="stand", face="eager", **kw):
        if TIME[0] is None:
            return o_robot(k, mark, pose, face, **kw)
        tilt = None
        for (a, b), ks in ROB_TILT:
            if TIME[0] is not None and a <= TIME[0] < b:
                tilt = _track(drawn_time(), _anticipate(ks))

        for spec in (ROB_STOP, ROB_POINT):
            u = gest_u(spec)
            if u is not None and pose == "stand":
                import waiter_kit as w_
                t0, cr, dr, near, far = w_.POSES["stand"]
                if spec is ROB_STOP:
                    far = _mix(spec[2], spec[3], u)
                    p = gest_u(ROB_PUMP)
                    if p:
                        far = _mix(far, ROB_PUMP[2], p)
                else:
                    near = _mix(spec[2], spec[3], u)
                pose = (t0, cr, dr, near, far)

        def go():
            keep = SA.CUR[0]                                  # rules-lipsync 2: the mouth leads the sound by 2 frames
            SA.CUR[0] = keep + LEAD
            try:
                cd = SA.code("ROB")
            finally:
                SA.CUR[0] = keep
            kw["talk"] = ROB_TALK.get(cd, 0.4) if cd else 0.0
            kw["t"] = drawn_time()
            return o_robot(k, mark, pose, face, **kw)
        n = thunk_frame()
        if 0 <= n < 17 and mark == "ROBOT_DOOR" and face == "tick" and TIME[0] < THUNK_AT + 0.6:
            dy = (THUNK_BODY[n] if n < len(THUNK_BODY) else 0) * PX     # 540 px, + down
            z = k.c.get_matrix()[3] or 1.0
            import cairo
            c = k.c
            c.save(); c.translate(0, dy / z)
            m = cairo.Matrix(*c.get_matrix())
            try:
                out = live(go)
            finally:
                c.restore()
            base = cairo.Matrix(*c.get_matrix()); base.invert()
            return _transformed(k, out, cairo.Matrix(*m).multiply(base))
        x, f = S.MARK[mark]
        return about_feet(k, x, f, breath("ROBOT"), math.radians(tilt or 0.0), lambda: live(go))

    B.pam, B.sofia, B.don, B.robot = pam, sofia, don, robot
    B._motion = True
