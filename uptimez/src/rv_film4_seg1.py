"""Approved. (E16): animation segment 1, 0:00-0:03.3 (process P5 (1): the seam and the fall), 20 Dec, Tomas "Darom".

Code first (Tomas: "Pradžioj darom kodu, jei nesigaus, Runway"), from board v4's own shot specs: each drawing is a
board v4 still (rv_board4_act6.still, night, gates, the Gemini hands laid as on the board) with the shot's moving
parts set for that instant. Drawings 15 a second, frames 30 fps (rv_motion's rate). Hands, as the motion table v1:
1.1a/1.1c/1.1b hold (D-sleep, D-back ride the body), 1.2 the locked coded fist raises the cup (C).

  1.1a  0.40  frame 0 held (K1), nothing moves (the seam's hold)
  1.1c  0.35  push-in T -> the close; the robot leans out from behind the throne, then presses the lever
  1.1b1 0.20  the seat tips (LEAN_B), Don thrown off its right side (the b1 turn, eased in)
  1.1b2 0.28  landed: a small bounce; the seat rocks back
  1.2   2.06  a beat, then the cup goes straight up (the locked fist), held

  python3 rv_film4_seg1.py  ->  ../the-review/rv_film4_seg1_v1.mp4 and _v1_10fps.png (540x960 test)
"""
import math
import os
import shutil
import subprocess
import sys

from PIL import Image

import rv_board4  # noqa: F401  (the opt-ins)
import rv_board4_all as ALL
import rv_board4_act1 as A1
import rv_poses as rpo
import rv_props2 as p2
import rv_board4 as B

A6 = ALL.A6
EP = B.EP
FPS, DRAW = 30, 15
V = "v5"
SPANS = [("1.1a", 0.40), ("1.1c", 0.55), ("1.1b1", 0.20), ("1.1b2", 0.28), ("1.2", 1.86)]


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def seg(t, a, b):
    return min(1.0, max(0.0, (t - a) / (b - a)))


def lerp(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def spec_11c(u):
    sp = A1.s11c()
    cam0 = (A1.CAM_11C[0], A1.CAM_11C[1] + 90, 2.8)   # v1b: a push from T itself cut the crown's card (EDGE gate);
    sp["cam"] = lerp(cam0, A1.CAM_11C, ease(seg(u, 0.0, 0.40)))  # from lower and wider, the card stays out
    lean_out = ease(seg(u, 0.0, 0.36))
    press = 2 * ease(seg(u, 0.75, 1.0))             # v2 (Tomas "mini pauzė po fokuso į robotą"): out, looks at Don
                                                    # 0.2 s, then presses
    x, f, s, tilt = A1.ROBOT_PEEK
    keep = A1.ROBOT_PEEK

    def behind(k):
        A1.ROBOT_PEEK = (x + 26 * (1 - lean_out), f, s, tilt * lean_out)
        try:
            A1.robot_peek(k)
        finally:
            A1.ROBOT_PEEK = keep
        A1.gripper(k, 0.0, press=press)
    sp["behind"] = [behind]
    return sp


def spec_11b1(u, v_fn=None):
    sp = A1.s11b1()
    v = 0.56 + 0.44 * ease_out(u) if v_fn is None else v_fn(u)   # v1b: the cut lands mid-throw (from 0 his head was cut
                                                     # by L's edge); v_fn: opt-in (E16 v11) another throw curve
    lean = A1.LEAN_B * ease_out(0.5 + 0.5 * u)
    sp["state"] = dict(sp["state"], throne_lean=lean)
    sp["behind"] = [lambda k: A1.gripper(k, lean, press=3)]

    def draw(k):
        c = k.c
        px, py = A1.THRONE[0] + 50, A1.SEAT_NEW
        c.save(); c.translate(px + 84 * v, py + 52 * v); c.rotate(-0.50 * v); c.translate(-px, -py)
        o = A1.moved(k, A1.OLD2NEW[0], A1.DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=False))
        m = c.get_matrix()
        c.restore()
        dev = m.transform_point(o["head"][0] + A1.OLD2NEW[0], o["head"][1] + A1.DY_SEAT)
        inv = c.get_matrix(); inv.invert()
        return {"don": inv.transform_point(*dev)}
    sp["draw"] = draw
    return sp


def spec_11b2(u, warp=None):
    """warp: opt-in (E16 v11): fn(k, draw) drawing Don's landing through a smooth vertical warp (head and legs late)"""
    sp = A1.s11b()
    lean = A1.LEAN_B * math.exp(-4.0 * u) * math.cos(9.0 * u)   # the seat rocks back toward level
    sp["state"] = dict(sp["state"], throne_lean=lean)
    sp["behind"] = [lambda k: A1.gripper(k, lean, press=3 * (1 - u))]
    bounce = -7 * math.sin(math.pi * seg(u, 0.0, 0.45))

    def draw(k):
        if warp is not None:
            p2.report(k, B.DON_FLOOR[0] + 70, B.DON_FLOOR[1] + 4, 0.45, u=0.0)
            return warp(k, lambda k_: {"don": rpo.don_on_back(k_, *B.DON_FLOOR, 0.60, "B", cup=False,
                                                                arm=(-8, 0, 8, 0))["head"]})
        k.c.save(); k.c.translate(0, bounce)
        try:
            p2.report(k, B.DON_FLOOR[0] + 70, B.DON_FLOOR[1] + 4, 0.45, u=0.0)
            o = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))
        finally:
            k.c.restore()
        return {"don": (o["head"][0], o["head"][1] + bounce)}
    sp["draw"] = draw
    return sp


KEY12_CUT = 0.45                    # s into 1.2: the cut to the mug up ("Pam!")
HOLD_12 = [True]                    # v3: 1.2 is the board's approved still, held (the cup already up in his locked
                                    # fist); False = v2's coded rise


def drawing(sid, u, dur):
    if sid == "1.1a":
        return None                                  # the board's own still
    if sid == "1.1c":
        return spec_11c(u)
    if sid == "1.1b1":
        return spec_11b1(u)
    if sid == "1.1b2":
        return spec_11b2(u)
    if sid == "1.2" and HOLD_12[0]:                  # v4 (grill A): two Gemini keys, cut on "Pam!": the mug on the floor
        if u * dur < KEY12_CUT:                      # by his hand (D-back + mug), then 1.2's mug up (D-12)
            sp = A1.s12()

            def draw(k):
                p2.report(k, B.DON_FLOOR[0] + 70, B.DON_FLOOR[1] + 4, 0.45, u=0.0)
                o = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))
                return {"don": o["head"]}
            sp["draw"] = draw
            return sp
        return None
    if sid == "1.2":
        keep = A1.ARM_UP
        t = u * dur
        r = ease(seg(t, 0.45, 0.85))
        A1.ARM_UP = (9 + (keep[0] - 9) * r, keep[1] * r)
        sp = A1.s12()
        sp["_restore"] = keep
        return sp
    raise KeyError(sid)


def render_one(sid, u, dur):
    import rv_film4_life as L
    t = u * dur
    sp = drawing(sid, u, dur)
    keep_fn = A1.SHOTS[sid]
    restore = None
    if sp is None:
        sp = keep_fn()
    restore = sp.pop("_restore", None)
    if LIFE[0]:                                                # v5 (Tomas "statiška"): drift, breathing, blinks
        sp = L.drift(sp, sid, t, dur)
    A1.SHOTS[sid] = lambda sp=sp: sp
    try:
        if LIFE[0]:
            with L.alive(GLOBAL_T[0] + t):
                im, faults, _ = A6.still(sid)
        else:
            im, faults, _ = A6.still(sid)
    finally:
        A1.SHOTS[sid] = keep_fn
        if restore is not None:
            A1.ARM_UP = restore
    return im.convert("RGB"), faults


LIFE = [True]
GLOBAL_T = [0.0]


def main():
    out_dir = "/tmp/rv_seg1"
    shutil.rmtree(out_dir, ignore_errors=True); os.makedirs(out_dir)
    n = 0
    log = []
    cache = {}
    t0 = 0.0
    for sid, dur in SPANS:
        GLOBAL_T[0] = t0; t0 += dur
        frames = int(round(dur * FPS))
        if LIFE[0]:
            import rv_film4_life as L
            base = set(render_one(sid, 0.0, dur)[1] and [str(x) for x in render_one(sid, 0.0, dur)[1]] or [])
            L.choose_sign(sid, lambda: [x for x in render_one(sid, 1.0, dur)[1] if str(x) not in base])
        for i in range(frames):
            j = i - i % (FPS // DRAW)                  # a new drawing every 2 frames
            u = j / max(1, frames - 1)
            key = (sid, j) if (LIFE[0] or not (sid == "1.1a" or (sid == "1.2" and HOLD_12[0]))) else \
                (sid, 0 if sid == "1.1a" else int(j / FPS >= KEY12_CUT))
            if key not in cache:
                im, faults = render_one(sid, u, dur)
                cache = {key: im}
                if faults:
                    log.append((sid, round(u, 2), faults))
            cache[key].save(os.path.join(out_dir, "f%04d.png" % n)); n += 1
    mp4 = os.path.join(EP, "rv_film4_seg1_%s.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out_dir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", mp4], check=True)
    # a 10 fps strip of the encoded file
    sdir = out_dir + "_strip"; shutil.rmtree(sdir, ignore_errors=True); os.makedirs(sdir)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp4, "-vf", "fps=10,scale=180:-1", os.path.join(sdir, "s%03d.png")],
                   check=True)
    tiles = [Image.open(os.path.join(sdir, f)) for f in sorted(os.listdir(sdir))]
    cols = 11
    rows = (len(tiles) + cols - 1) // cols
    S = Image.new("RGB", (cols * 184, rows * 324), "white")
    for i, t in enumerate(tiles):
        S.paste(t, ((i % cols) * 184, (i // cols) * 324))
    S.save(os.path.join(EP, "rv_film4_seg1_%s_10fps.png" % V))
    print(mp4, n, "frames; faults:", log)


if __name__ == "__main__":
    main()
