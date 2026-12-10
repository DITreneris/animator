"""Day One v4: MOTION TEST v4. v1-v3 are kept.
Cold test 3 (3 of 3 named the earring, 60-75 % sure): "the hoop barely swings", "she pokes the sign", "the
close-up arrives with the star already there", "the last frames are a freeze", "her face is cut by the edge".
v4: the hoop is knocked out and up, away from her face, and swings; the insert starts two frames before the
contact; she pulls her hand back to her chest (not down across the sign); the camera is a little wider and to
the right; at the end she lowers her hands and looks at us.
(v3's notes follow.)
Day One v4: MOTION TEST v3. v1 and v2 are kept.
Cold test 2 (3 of 3): "it slaps her arm at the cuff", not the earring: her pressing arm, the cuff, the lock of
hair and the hoop all met at the contact point. v3 changes the STAGING, not the drawing:
- she presses and LETS GO: her arm is back at her side before the fist is up, so nothing but the hoop is there;
- at the contact the camera cuts in on the hoop for 0.3 s (fist, star, hoop, her eye), then back;
- the hoop is knocked toward her and swings back out, wide, without ever crossing her eye.
(v2's notes follow.)
Day One v4: MOTION TEST v2 of the one shot (540x960, silent, ~2.4 s). day1_motion_test.py (v1) is kept.
After cold test 1 (3/5: nobody could say what the fist hit; "a tangle of joints") and Tomas ("mazgalynė",
"zoom out truputį"):
- the hatch and the arm's axis move to the LEFT of the machine's top (the left cup is gone), bones 47 + 47,
  so the punch crosses the machine as one long diagonal and arrives nearly straight: no knot over the panel;
- a yellow impact star exactly between the knuckles and the hoop; the hoop is knocked through a big swing;
- she recoils: leans away, and her hand jumps off the button and stays off;
- the camera is pulled back: her whole face and the whole machine are in frame.
Usage: python3 day1_motion_test_v2.py out.mp4"""
import math, subprocess, sys
import cairo
import sofia_v4 as s4
import dh_props
import day1_kit as dk
import day1_sb_v3 as sb
import day1_anim_v2 as av2
import day1_machine_sheet_v5 as m
from kit import Ctx, cut, grain, INK
from day1_motion_test import ez, lerp, bez

N = 86
END0 = 60
RELEASE0, RELEASE1 = 10, 13                                # her hand leaves the button, arm back to her side
INS0, INS1 = 33, 42                                         # the insert on the hoop (frames, inclusive start)
PRESS_F, OPEN_F, UP0, UP1, WIND1, ANT1, HIT, HOLD1, REC1, RET1 = 5, 9, 12, 18, 28, 33, 36, 38, 44, 52
DX = -72                                                    # the arm's axis: m.SHOULDER moved 72 to the left
m.L1 = m.L2 = 47.0
CAM = (189, 628, 540 / 290)                                 # x 44..334: her whole face and both hoops
AX = (m.SHOULDER[0] + DX, m.SHOULDER[1])                    # (-30, -147) in machine units
HOOP_L = (m.HOOP[0] - m.MX, m.HOOP[1] - sb.COUNTER)
_dir = (HOOP_L[0] - AX[0], HOOP_L[1] - AX[1]); _n = math.hypot(*_dir); _dir = (_dir[0] / _n, _dir[1] / _n)
_reach = s4.HOOP_R + m.FIST_R - 3
STRIKE = (HOOP_L[0] - _dir[0] * _reach, HOOP_L[1] - _dir[1] * _reach)
HOOP_TAU = [0.3]                                            # opt-in: how long the swing lasts (s)
STAR = [None]                                               # opt-in: (seconds, radius) of a star ON the hoop; None = as before
POSE_FN = [None]                                            # opt-in: f -> her arm pose before the press (the loop's join), or None
HOOP_AMP = [2.6]                                            # opt-in: the hoop's swing (rad); the film lowers it
CAM_IN = (m.HOOP[0] - 6, m.HOOP[1] - 10, 3.6)               # the hoop, the knuckles, her eye
CONTACT = (HOOP_L[0] - _dir[0] * (s4.HOOP_R - 1), HOOP_L[1] - _dir[1] * (s4.HOOP_R - 1))
RISE0, RISE1 = (AX[0], -150), (AX[0], -176.5)
WIND, ANT, REC = (-40, -238), (-46, -241), (-22, -214)
PRESS, OFF, DOWN = m.PRESS, (-35, 130, 8, 0), (-30, 20, 8, 0)
REST = (-8, 0, 8, 0)                                        # sofia_v4 'stand'
JUMP = (-40, 120, 40, -120)                                 # both hands up to her chest


def _sign():
    a = {sg: m.solve((STRIKE[0] - DX, STRIKE[1]), sign=sg)[0][1] for sg in (-1, 1)}
    return min(a, key=a.get)                                # the elbow that is UP at the strike, kept for the whole move


SIGN = _sign()


def fist_at(f):
    if f < OPEN_F or f >= RET1: return None
    if f < UP0: return RISE0
    if f < UP1: return lerp(RISE0, RISE1, ez((f - UP0) / (UP1 - UP0)))
    if f < WIND1: return bez(RISE1, (-24, -230), WIND, ez((f - UP1) / (WIND1 - UP1 - 1)))
    if f < ANT1:
        p = lerp(WIND, ANT, ez((f - WIND1) / (ANT1 - WIND1))); return (p[0] + math.sin(f * 2.4) * 1.3, p[1])
    if f < HIT: return bez(ANT, (24, -222), STRIKE, ((f - ANT1 + 1) / (HIT - ANT1)) ** 2)
    if f < HOLD1: return STRIKE
    if f < REC1: return bez(STRIKE, (44, -190), REC, ez((f - HOLD1 + 1) / (REC1 - HOLD1)))
    return bez(REC, (AX[0], -205), RISE0, ez((f - REC1 + 1) / (RET1 - REC1)))


CUPS = [(4,)]                                               # the film sets () : no spare cup on top
LEAN = [0.0]
BASE_T = [0.45]
EXTRA = [{}]


class SofProxy:
    """sofia_v4 with a lean about her feet (the recoil). Everything else is sofia_v4."""
    POSES = s4.POSES; face = staticmethod(s4.face); BADGE_HOOK = None

    @staticmethod
    def sofia(k, x, feet, *a, **kw):
        s4.BADGE_HOOK = SofProxy.BADGE_HOOK
        k.c.save(); k.c.translate(x, feet); k.c.rotate(LEAN[0]); k.c.translate(-x, -feet)
        try:
            return s4.sofia(k, x, feet, *a, **kw)
        finally:
            k.c.restore(); s4.BADGE_HOOK = None


def star(k, x, y, r):
    pts = []
    for i in range(16):
        a = i * math.pi / 8
        rr = r if i % 2 == 0 else r * 0.5
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    cut(k, pts, (1.0, 0.86, 0.15), shadow=False, lw=2.4)


ROOM = [None]   # opt-in (Day One in the Blueprint office): {"cam": fn(c, shake), "world": fn(k, st)}; None draws as before


def frame(f, surf):
    c = cairo.Context(surf)
    if ROOM[0] is None:
        c.set_source_rgb(1, 1, 1); c.paint()
    k = Ctx(c, int(f / 30 * 12) % 3)
    ht = (f - (HIT - 1)) / 30.0                             # seconds since the contact frame
    fist = fist_at(f)
    needle = 2.6 if f < PRESS_F else (2.6 - 1.4 * ez((f - PRESS_F) / 6) if f < UP0 else
             (1.2 - 0.9 * ez((f - UP0) / (ANT1 - UP0)) if ht < 0 else (0.12 if f < HOLD1 else 0.12 + 2.48 * ez((f - HOLD1) / 12))))
    cup = (abs(math.sin(f * 1.9)) * 2.5 if WIND1 - 4 <= f and ht < 0 else 0) if ht < 0 else (10 * (1 - ht / 0.2) if ht < 0.2 else 0)
    lamp = PRESS_F <= f < RET1
    st = dict(sb.state(BASE_T[0])); st.update(EXTRA[0])        # the board draws the same shot from the 17:00 state
    face, look, lag = "neutral", (-1, 0.4), (0, 0)
    if f >= UP0: look = (-1, 0.4 - 1.1 * ez((f - UP0) / 8))
    pose = tuple(a + (b - a) * ez(f / PRESS_F) for a, b in zip(DOWN, PRESS))
    if POSE_FN[0] is not None and f < PRESS_F and POSE_FN[0](f) is not None:
        pose = POSE_FN[0](f)
    if f >= RELEASE0:
        pose = tuple(a + (b - a) * ez((f - RELEASE0) / (RELEASE1 - RELEASE0)) for a, b in zip(PRESS, OFF))                    # back to her chest, not down across the sign
    LEAN[0] = 0.0
    if ht >= 0:
        face, look = "surprised", (-1, 0.0)
        LEAN[0] = 0.085 * (1 - math.exp(-ht / 0.05)) * (0.45 + 0.55 * math.exp(-ht / 0.5))    # thrown back, settles half-way
        lag = (-9 * math.exp(-ht / 0.12), 0)
        pose = tuple(a + (b - a) * ez(ht / 0.1) for a, b in zip(OFF, JUMP))                  # both hands jump to her chest
    if f >= END0:                                           # the end: hands come down, she looks at us
        u = ez((f - END0) / 12)
        pose = tuple(a + (b - a) * u for a, b in zip(JUMP, REST))
        face, look = ("eyebrow" if f >= END0 + 8 else "neutral"), (-1 + u, 0.0)
        LEAN[0] *= (1 - u)
    st.update(sof=sb.SOF_A, sof_pose="press", sof_face=face, sof_look=look, cm="waiting", sof_named="press", sof_lag=lag,
              don_mouth="", sof_mouth="", sof_blink=False, stream=False, rob_talk=0.0)

    def machine(k_, x, y, s=1.0, state="waiting", **kw):
        dh_props.CUP_XS[0] = CUPS[0]
        try:
            m.machine(k_, m.MX, y, needle, cup, lamp, pressed=PRESS_F <= f < RELEASE0 + 1)
        finally:
            dh_props.CUP_XS[0] = (-30, 4)

    old = av2.sf, dk.coffee_maker, s4.POSES["press"]
    av2.sf, dk.coffee_maker, s4.POSES["press"] = SofProxy, machine, pose
    if ht >= 0:                                             # the hoop: knocked along the punch, then a damped pendulum
        th = -HOOP_AMP[0] * math.exp(-ht / HOOP_TAU[0]) * math.sin(2 * math.pi * 1.6 * ht)                 # out and up, away from her face, then back
        s4.HOOP_KICK[0] = (s4.HOOP_R * math.sin(th) * 1.1, -s4.HOOP_R * (1 - math.cos(th)))   # at most 5.4 up: clear of her eye
    sh = 6 * math.exp(-ht / 0.06) * math.cos(ht * 90) if ht >= 0 else 0
    cam = CAM_IN if INS0 <= f < INS1 else CAM
    c.save()
    if ROOM[0] is None:
        c.translate(270 + sh, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    else:
        ROOM[0]["cam"](c, sh)
    try:
        (av2.world if ROOM[0] is None else ROOM[0]["world"])(k, st)
    finally:
        av2.sf, dk.coffee_maker, s4.POSES["press"] = old
        s4.HOOP_KICK[0] = None
    c.save(); c.translate(m.MX + DX, sb.COUNTER)
    m.arm(k, None if fist is None else (fist[0] - DX, fist[1]), sign=SIGN)
    c.restore()
    if STAR[0] is not None:
        if 0 <= ht < STAR[0][0]:
            star(k, HOOP_L[0] + m.MX, HOOP_L[1] + sb.COUNTER, STAR[0][1] * (1 - 0.6 * ht / STAR[0][0]))
    elif 0 <= ht < 0.1:
        star(k, CONTACT[0] + m.MX, CONTACT[1] + sb.COUNTER, 13 - 30 * ht)
    c.restore()
    if ROOM[0] is None:
        grain(k, 0.06)


if __name__ == "__main__":
    out = sys.argv[1]
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "540x960", "-r", "30", "-i", "-",
                           "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                           "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    for f in range(N):
        frame(f, surf); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    (ex, ey), (wx, wy) = m.solve((STRIKE[0] - DX, STRIKE[1]), sign=SIGN)
    S = m.SHOULDER
    bend = math.degrees(math.acos(max(-1, min(1, ((S[0] - ex) * (wx - ex) + (S[1] - ey) * (wy - ey)) / (m.L1 * m.L2)))))
    fa = math.degrees(math.atan2(STRIKE[1] - ey, STRIKE[0] - DX - ex))
    z = CAM[2]
    fw = (STRIKE[0] + m.MX, STRIKE[1] + sb.COUNTER)
    to_face = math.hypot(sb.SOF_A[0] - fw[0], 628 - fw[1]) - 50 - (m.FIST_R + 2)
    print(f"strike: elbow bend {bend:.0f} deg (180 = a pole), the forearm arrives at {fa:.0f} deg below level")
    print(f"fist edge -> face skin {to_face * z:.0f} px at 540 ({to_face * z / 2:.0f} at 270); fist {2 * m.FIST_R * z:.0f} px, hoop {2 * s4.HOOP_R * z:.0f} px at 540")
    prev = None; flips = 0
    for f in range(UP1, RET1 - 3):
        e = m.solve((fist_at(f)[0] - DX, fist_at(f)[1]), sign=SIGN)[0]
        if prev and math.hypot(e[0] - prev[0], e[1] - prev[1]) > 45 and not (ANT1 <= f <= HIT): flips += 1; print("jump at frame", f)
        prev = e
    print("elbow jumps outside the strike:", flips)
