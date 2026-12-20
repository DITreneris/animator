"""THE BIG BANG (episode 17): 5.2, the robot rolls to the wall socket on Don's side; its gripper reaches the plug and
stops an inch short, held (D13). In code (Tomas 19 Dec: priority 3 without Runway).

Camera P (the insert: the socket, the tape's back end). The room in its own process at 2x (bb_exit's method); the robot
`robot_ps.robot` (its canon: a ball at rest; working, the grey grip at the hand, as robot_ps's own sheet draws it at the
plug's cord), arms set by angle, the reach found by search so the grip stops GAP short of the plug.

  python3 bb_robot52.py work    ->  ../the-big-bang/runway/robot52/work_5_2.png (rest at the mark + the reach)
  python3 bb_robot52.py scene   ->  ../the-big-bang/runway/robot52/bb_5_2_v1.mp4
"""
import math
import os
import subprocess
import sys

import cairo
import kit
import pt_room as R
import bb_shots as P
import rv_set_bp as S
import bb_burst

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "robot52")
SID, CAM = "5.2", "P"
VIEW = (488.0, 385.0, 3.2)      # P re-aimed for this shot (P stays as it is for 6.3): the robot whole, its face, the socket
                                # and the plug in the upper half, the tape at the right edge
GAP = 6.0                       # logical px between the grip and the plug: "an inch short", readable at 270 px (checked)


def room(out):
    cam = VIEW
    P.MACHINE[SID] = "amber"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="orange")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(cam, SID)
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


def throne_layer(out):
    """the throne alone on a clear layer, in this view at 2x (the occluder: drawn after the robot)"""
    import dh_props as dhp
    import rv_set_bp as S_
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(s); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *VIEW)
    x, f, sc = S_.MARKS["throne"]
    dhp.ceo_chair(k, x, f, sc, lean=0.0)
    c.restore(); s.write_to_png(out)


def plug():
    sx, sf = P.M["socket"]
    return sx + 6, 395.0                  # the plug in the socket plate (bb_shots._still_with_cord: rect sx+2..sx+10, y 392-398)


def robot_draw(k, x, arms, grip=False):
    import robot_ps as rp
    o = rp.robot(k, x, P.M["robot_socket"][1], 0.48, arms=arms)
    if grip:
        hx, hy = o["hands"][1]
        kit.ellipse(k, hx, hy, 9 * 0.48 / 0.48, 9, (0.60, 0.62, 0.66), 4742, shadow=False, lw=1.8)
    return o


def reach_angles(k_probe, x):
    """search the screen-right arm's (upper, fore) so its hand lands GAP short of the plug, coming from the left"""
    px, py = plug()
    best = None
    for up in range(-10, 150, 3):
        for fo in range(-90, 90, 3):
            o = robot_draw(k_probe, x, ((-8, 0), (up, fo)))
            hx, hy = o["hands"][1]
            d = math.hypot(hx - (px - GAP - 9), hy - py)
            if best is None or d < best[0]:
                best = (d, up, fo)
    return best


V = 4                           # v4: no HR badge; v3: the clip the board used until 20 Dec
ROBOT_X, ROBOT_F = 478.0, 418.0  # v2 (19 Dec, an outside review: v1 at 462 was drawn OVER the throne it
                                # stood behind). The path runs along the back strip (feet 418, between the wall at 400 and
                                # the throne's base at 438-478), the throne drawn again over it (occlusion); it stops with
                                # its right side out past the throne's edge (488) and the socket plate (514) left clear.
                                # In front (feet 500) its head hid the plug: tried, rejected. set_gate.body_faults per frame.
FOOTPRINTS = {"throne": (430, 478, 58, 40),     # measured on this view: the throne reaches x 488, its base at 470-478
              "shredder": (550, 445, 24, 30)}   # ARCHIVE, in front of the cabinet
ARM = (0, -36)                   # the screen-right arm down at its side, the hand level with the plug (searched); the
                                # telescope shoots out of the hand sideways


T_ROLL = (0.0, 1.15)            # v3: a slow roll behind the throne; it eases out as it peeks past the edge
T_LOOK = (1.15, 1.35)           # its face turns to the plug
T_ARM = (1.35, 1.55)            # the arm rises level with the plug
T_REACH = (1.55, 1.80)          # the telescope out, the jaws open, a hard stop GAP short
T_TWITCH = 2.00                 # one small push (it wants to), then still; the chime and the "?" on its screen
SHADOW = (40.0, -8.0, 0.20)     # its shadow on the wall: offset (logical) and darkness; the wall only (above the floor line)


def ease(t, a, b):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def ease_out(t, a, b):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return 1 - (1 - u) ** 3


def scene(dur=2.2, fps=30):
    import canon_enforce as ch
    ch.setup()
    import canon_hands
    import robot_ps as rp
    import set_gate as SG
    os.makedirs(OUT, exist_ok=True)
    rpng = os.path.join(OUT, "_room_5_2.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rpng], check=True)
    fpng = os.path.join(OUT, "_throne_5_2.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "throne", fpng], check=True)
    base = cairo.ImageSurface.create_from_png(rpng)
    front = cairo.ImageSurface.create_from_png(fpng)
    cam = VIEW
    px, py = plug()
    wall_y = (S.F - cam[1]) * cam[2] * 2 + 960            # the floor line on screen (device px): the shadow stays above it
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    s0 = 0.48
    if V >= 4:                                            # v4 (20 Dec, Tomas): no HR badge in E17 (Sofía has it, E16 2.5)
        _rm = rp.dq.rm; _old = _rm.robot                  # rv_keys._no_hr_badge, inline (its imports clash here)
        _rm.robot = lambda *a, **kw: _old(*a, **dict(kw, badge=False))
    for i in range(int(dur * fps)):
        t = i / fps
        x = 360 + (ROBOT_X - 360) * ease_out(t, *T_ROLL)
        moving = t < T_ROLL[1]
        tilt = 0.06 * (1 - ease(t, T_ROLL[1] - 0.35, T_ROLL[1])) if moving else \
            -0.04 * math.sin((t - T_ROLL[1]) * 16) * math.exp(-(t - T_ROLL[1]) * 7)
        lk = ease(t, *T_LOOK)
        look = (0.9 * lk, 0.25 * lk)
        au = ease(t, *T_ARM)
        arms = ((-8, 0), (8 + (ARM[0] - 8) * au, ARM[1] * au))
        visor = "ask" if t >= T_TWITCH + 0.05 else None
        bad = SG.body_faults(SID, FOOTPRINTS, [("robot", x, ROBOT_F, 32, 13, "behind")])
        assert not bad, (t, bad)
        lay = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)       # the robot on its own layer
        c = cairo.Context(lay); c.scale(2, 2); k = kit.Ctx(c, 0)
        c.save(); R.view(c, *cam)
        with canon_hands.people():
            o = rp.robot(k, x, ROBOT_F, s0, arms=arms, tilt=tilt, look=look, visor=visor)
            hx, hy = o["hands"][1]
            jx, jy = P.M["socket"][0] + 2 - GAP, py
            ang = math.atan2(jx - hx, -(jy - hy))
            tx, ty = jx - 12 * math.sin(ang), jy + 12 * math.cos(ang)
            need = math.hypot(tx - hx, ty - hy) / (230 * s0)
            tw = 0.04 * math.sin(math.pi * min(1.0, max(0.0, (t - T_TWITCH) / 0.16)))
            u = need * ease_out(t, *T_REACH) + (tw if t > T_TWITCH else 0)
            gx, gy = (rp.telescope(k, hx, hy, s0, u, angle=ang) if u > 0.001 else (hx, hy))
            if u > 0.001:
                kit.ellipse(k, gx, gy, 6, 6, (0.60, 0.62, 0.66), 4742, shadow=False, lw=1.6)   # the grip (robot_ps's)
                op = ease(t, T_REACH[0] + 0.1, T_REACH[1])                   # the jaws open as it arrives
                c.set_source_rgb(0.17, 0.17, 0.19); c.set_line_width(2.2)
                for sgn in (-1, 1):
                    c.move_to(gx + 6 * math.sin(ang), gy - 6 * math.cos(ang) + sgn * 2)
                    c.line_to(gx + 12 * math.sin(ang), gy - 12 * math.cos(ang) + sgn * (2 + 5 * op)); c.stroke()
        c.restore()
        lay.flush()
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c = cairo.Context(out); c.set_source_surface(base, 0, 0); c.paint()
        c.save(); c.rectangle(0, 0, 1080, wall_y); c.clip()                 # its shadow on the wall, ahead of it
        dx, dy, dark = SHADOW
        c.set_source_rgba(0.10, 0.08, 0.06, dark)
        c.mask_surface(lay, dx * cam[2] * 2, dy * cam[2] * 2)
        c.restore()
        c.set_source_surface(lay, 0, 0); c.paint()
        c.set_source_surface(front, 0, 0); c.paint()                        # the throne in front of both
        out.write_to_png(os.path.join(fr, "f%03d.png" % i))
    wav = os.path.join(OUT, "_sound.wav"); sound(wav, dur)
    mp = os.path.join(OUT, "bb_5_2_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(fr, "f%03d.png"),
                    "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", mp], check=True)
    print("wrote", mp)


def sound(path, dur, sr=48000):
    """the script's sound: a servo (the roll and the reach), a polite chime when it stops"""
    import wave
    import numpy as np
    n = int(dur * sr); tt = np.arange(n) / sr
    out = np.zeros(n)
    for a, b, f0, f1 in ((0.0, 1.15, 170, 225), (1.35, 1.80, 320, 520)):
        m = (tt >= a) & (tt < b)
        f = f0 + (f1 - f0) * (tt[m] - a) / (b - a)
        ph = 2 * np.pi * np.cumsum(f) / sr
        env = np.sin(np.pi * (tt[m] - a) / (b - a)) ** 0.5
        out[m] += 0.10 * env * (np.sign(np.sin(ph)) * 0.4 + np.sin(ph))
    for t0, f in ((2.05, 1318.5), (2.17, 1046.5)):          # ding-dong, small
        m = tt >= t0
        out[m] += 0.12 * np.sin(2 * np.pi * f * (tt[m] - t0)) * np.exp(-(tt[m] - t0) * 5)
    pan = np.clip(tt / 1.15, 0, 1)                          # heard from the left before it is seen, then centred
    L, Rr = out * (1 - 0.35 * pan) * 1.0, out * (0.3 + 0.7 * pan)
    st = (np.clip(np.stack([L, Rr], 1), -1, 1) * 32767 * 0.8).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())


if __name__ == "__main__":
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
    if sys.argv[1:2] == ["throne"]:
        throne_layer(sys.argv[2])
    if sys.argv[1:] == ["scene"]:
        scene()
