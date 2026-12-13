"""Day One v4: MOTION TEST of the one shot (540x960, silent, ~2.2 s). Not the film.
Press -> pressure -> hatch -> fist up -> wind-up -> anticipation -> strike (3 frames) -> hold -> recoil ->
retraction -> the machine sits there. The arm runs at 30 fps; the paper boil at 12.
Usage: python3 day1_motion_test.py out.mp4"""
import math, subprocess, sys
import cairo
import sofia_v4 as s4
import day1_kit as dk
import day1_sb_v3 as sb
import day1_anim_v2 as av2
import day1_machine_sheet_v5 as m
from kit import Ctx, grain, INK

N = 66
PRESS_F, OPEN_F, UP0, UP1, WIND1, ANT1, HIT, HOLD1, REC1, RET1 = 4, 8, 11, 17, 27, 32, 35, 37, 43, 51
WIND, ANT, REC = (22, -224), (16, -229), (40, -204)
RISE0, RISE1 = (42, -150), (42, -176.5)


def ez(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def bez(a, c_, b, u): return lerp(lerp(a, c_, u), lerp(c_, b, u), u)


def _sign():
    best = None
    for sg in (-1, 1):
        (ex, ey), _ = m.solve(m.STRIKE, sign=sg)
        if best is None or m.STRIKE[0] - ex > best[1]:
            best = (sg, m.STRIKE[0] - ex)
    return best[0]


SIGN = _sign()                                             # one elbow side for the whole move: no flip


def fist_at(f):
    if f < OPEN_F or f >= RET1: return None
    if f < UP0: return RISE0
    if f < UP1: return lerp(RISE0, RISE1, ez((f - UP0) / (UP1 - UP0)))
    if f < WIND1: return bez(RISE1, (44, -215), WIND, ez((f - UP1) / (WIND1 - UP1 - 1)))
    if f < ANT1:
        u = (f - WIND1) / (ANT1 - WIND1)
        p = lerp(WIND, ANT, ez(u)); return (p[0] + math.sin(f * 2.4) * 1.2, p[1])          # it trembles
    if f < HIT: return bez(ANT, (10, -150), m.STRIKE, ((f - ANT1 + 1) / (HIT - ANT1)) ** 2)   # slow in, slams
    if f < HOLD1: return m.STRIKE
    if f < REC1: return bez(m.STRIKE, (78, -178), REC, ez((f - HOLD1 + 1) / (REC1 - HOLD1)))
    u = ez((f - REC1 + 1) / (RET1 - REC1))
    return bez(REC, (44, -200), RISE0, u)


def frame(f, surf):
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    k = Ctx(c, int(f / 30 * 12) % 3)
    hit_t = (f - (HIT - 1)) / 30.0
    fist = fist_at(f)
    needle = 2.6 if f < PRESS_F else (2.6 - 1.4 * ez((f - PRESS_F) / 6) if f < UP0 else
             (1.2 - 0.9 * ez((f - UP0) / (ANT1 - UP0)) if f < HIT - 1 else (0.12 if f < HOLD1 else 0.12 + 2.48 * ez((f - HOLD1) / 12))))
    cup = (abs(math.sin(f * 1.9)) * 2.5 if WIND1 - 4 <= f < HIT - 1 else 0) if hit_t < 0 else max(0, 10 * (1 - hit_t / 0.2)) * (1 if hit_t < 0.2 else 0)
    lamp = PRESS_F <= f < RET1
    pu = ez((f - 0) / PRESS_F)
    st = dict(sb.state(0.45))
    face, look, lag = "neutral", (-1, 0.4), (0, 0)
    if f >= UP0: look = (-1, 0.4 - 1.0 * ez((f - UP0) / 8))
    if hit_t >= 0: face, look, lag = "surprised", (-1, 0.1), (6 * math.exp(-hit_t / 0.15), 0)
    if f >= RET1 + 2: face, look = "eyebrow", (-0.6 + 0.6 * ez((f - RET1 - 2) / 5), 0.2 * (1 - ez((f - RET1 - 2) / 5)))
    st.update(sof=sb.SOF_A, sof_pose="press", sof_face=face, sof_look=look, cm="waiting", sof_named="press", sof_lag=lag,
              don_mouth="", sof_mouth="", sof_blink=False, stream=False, rob_talk=0.0)
    old = av2.sf, dk.coffee_maker, s4.POSES["press"]
    av2.sf = s4
    s4.POSES["press"] = tuple(a + (b - a) * pu for a, b in zip((-30, 20, 8, 0), m.PRESS))
    dk.coffee_maker = lambda k_, x, y, s=1.0, state="waiting", **kw: m.machine(k_, m.MX, y, needle, cup, lamp, pressed=f >= PRESS_F)
    if hit_t >= 0:                                         # the hoop: a damped pendulum on its hook
        th = 1.0 * math.exp(-hit_t / 0.45) * math.cos(2 * math.pi * 2.6 * hit_t)
        s4.HOOP_KICK[0] = (s4.HOOP_R * math.sin(th) * 1.1, -s4.HOOP_R * (1 - math.cos(th)))
    cam = m.JOIN_CAM
    sh = 5 * math.exp(-hit_t / 0.06) * math.cos(hit_t * 90) if hit_t >= 0 else 0
    c.save(); c.translate(270 + sh, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    try:
        av2.world(k, st)
    finally:
        av2.sf, dk.coffee_maker, s4.POSES["press"] = old
        s4.HOOP_KICK[0] = None
    c.save(); c.translate(m.MX, sb.COUNTER); m.arm(k, fist, sign=SIGN); c.restore()
    if 0 <= hit_t < 0.1:
        c.set_source_rgb(*INK); c.set_line_width(2.8); c.set_line_cap(1)
        px, py = m.HOOP[0] + 12, m.HOOP[1] + 18
        for a in (0.1, 0.7, 1.3):
            c.move_to(px + math.cos(a) * 9, py + math.sin(a) * 9); c.line_to(px + math.cos(a) * 23, py + math.sin(a) * 23); c.stroke()
    c.restore()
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
    prev = None; worst = 0
    for f in range(OPEN_F, RET1):                           # the elbow must not jump
        p = fist_at(f)
        if p and not (p[1] > m.SHOULDER[1] - 30 and abs(p[0] - m.SHOULDER[0]) < 8):
            e = m.solve(p, sign=SIGN)[0]
            if prev: worst = max(worst, math.hypot(e[0] - prev[0], e[1] - prev[1]))
            prev = e
    print(f"elbow's biggest step in one frame: {worst:.1f} units; strike travel per frame:",
          [round(math.hypot(fist_at(f)[0] - fist_at(f - 1)[0], fist_at(f)[1] - fist_at(f - 1)[1]), 1) for f in range(ANT1, HIT + 1)])
