"""v5.3 (13 Dec, Tomas: "pakelta ranka su tušinuku, kurią tvarkėme"): s_dropped only. The macho raises his right
forearm in front of his chest and holds Pam's pen up between two fingertips, the little finger out: the traced hand
(bc_pen_hand, from his Gemini reference), upright, drawn over the shirt with the forearm narrowing to the wrist.
Because the raised hand stands where the bubble stood: the bubble goes up onto the clear wall, its tail a little
higher on the cheek, past the pen; the VISITOR sticker moves left so the hand never cuts it (a sign is whole or out).
Everything else in the film is unchanged."""
import math
import cand_bc as cb
import kit
import bc_pen_hand as PH

POSE_UP = (cb.POSES_MACHO["pinch_near"][0], cb.POSES_MACHO["pinch_near"][1], 20.0, -158.0)
WRIST = (218, 700)                         # in the trace
AXIS = math.atan2(300 - 700, 250 - 218)    # wrist -> knuckles in the trace
HAND_ANGLE = math.radians(-90)             # the hand stands upright, as on the sheet
SCALE = 0.13
WRIST_TAPER = 0.55                         # the forearm narrows to this at the wrist, which ends under the palm
BADGE_DX = -14
BUBBLE_DY, TAIL_DY = -115, -14
ON = [False]                               # set by the shot: "up" (s_dropped) or "give" (s_thanks)
GIVE_BEND = -80.0                           # s_thanks: the hand turned this many degrees from the forearm's line


def setup(A, B):
    _macho = cb.macho
    late = []

    def macho(k, x, feet, s=1.0, pose="stand", *a, **kw):
        if not ON[0]:
            return _macho(k, x, feet, s, pose, *a, **kw)
        n = [0]
        old = kit.HAND[0]
        _vis = cb.visitor

        def hook(kk, hx, hy, w, skin, sd, d, side):
            n[0] += 1
            if n[0] == 1:                                          # his left hand: the rig's own
                kit.ellipse(kk, hx, hy, cb.M_HAND, cb.M_HAND, skin, sd, shadow=False, lw=2)
                return
            if ON[0] == "up" and d[1] > -0.5:                                        # still swinging up: the rig's own fist, no pen yet
                kit.ellipse(kk, hx, hy, cb.M_HAND, cb.M_HAND, skin, sd, shadow=False, lw=2)
                return
            late.append((kk, kk.c.get_matrix(), hx, hy, d))       # his right, raised: drawn in front, after the body

        kit.HAND[0] = hook
        cb.visitor = lambda kk, vx, vy, *va, **vk: _vis(kk, vx + BADGE_DX, vy, *va, **vk)
        del late[:]
        kw["pen"] = False                                          # the rig's palm pen: not with this hand
        if isinstance(pose, str):                                  # a named pinch pose draws the rig's own finger
            pose = cb.POSES_MACHO[pose]                            # ovals; the same angles as a tuple do not
        try:
            r = _macho(k, x, feet, s, pose, *a, **kw)
            for kk, m, hx, hy, d in late:
                c = kk.c
                c.save(); c.set_matrix(m)
                ex, ey = hx - d[0] * cb.M_LN2, hy - d[1] * cb.M_LN2
                nx, ny = -d[1] * 31 / 2, d[0] * 31 / 2
                qx, qy = hx - d[0] * 6, hy - d[1] * 6
                if ON[0] == "up":                                  # in front of the chest: the forearm again, over it
                    kit.cut(kk, [(ex + nx, ey + ny), (qx + nx * WRIST_TAPER, qy + ny * WRIST_TAPER),
                                 (qx - nx * WRIST_TAPER, qy - ny * WRIST_TAPER), (ex - nx, ey - ny)],
                            cb.M_SKIN, shadow=False, lw=2)
                c.translate(hx, hy); c.rotate((HAND_ANGLE if ON[0] == "up" else math.atan2(d[1], d[0]) + math.radians(GIVE_BEND)) - AXIS); c.scale(SCALE, SCALE)
                c.translate(-WRIST[0], -WRIST[1])
                PH.hand(c)
                c.restore()
            return r
        finally:
            kit.HAND[0] = old
            cb.visitor = _vis

    cb.macho = macho

    _meas = B.measure

    def measure(who):
        ms = _meas(who)
        if ON[0] and who == "macho" and ms.get("ok"):
            ms = dict(ms); ms["m"] = (ms["m"][0], ms["m"][1] + TAIL_DY)
        return ms
    B.measure = measure

    seg, back, lerp, S = A.seg, A.back, A.lerp, A.S

    def a_dropped(k):
        x = back(seg(0.05, 0.38))
        p = lerp(cb.POSES_MACHO["stand"], POSE_UP, x)

        def d():
            S.backdrop(k, 0.0, "idle")
            B.macho(k, p, "warm", look=(0.9, 0.3))
        ON[0] = "up"
        try:
            B.world(k, "loom_say", d)
            B.say(k, "s_dropped", dy=BUBBLE_DY)
        finally:
            ON[0] = False

    A.ANIM["s_dropped"] = a_dropped

    _thanks = A.ANIM["s_thanks"]

    def a_thanks(k):
        ON[0] = "give"
        try:
            _thanks(k)
        finally:
            ON[0] = False
    A.ANIM["s_thanks"] = a_thanks
