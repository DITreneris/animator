"""THE BIG BANG (E17) P7b: 6.3 rebuilt (20 Dec, Tomas: "Robotas pakibęs, nesimato šešėlio, persidengia su kėde" -> A).

The board's 6.3 drew the robot IN FRONT of the throne it stands behind (robot_socket is at the back wall, the throne's
base nearer), with no shadow, and Pam outside camera P: the beat (the robot watches her feet, not the machine) did not
read. Now, continuing 5.2 exactly (bb_robot52: the robot at ROBOT_X/ROBOT_F behind the throne, the throne drawn again
over it, its shadow on the wall): a view widened to the right so Pam stands in it at the end of her crossing
(bb_cross62: END 645 on her line 520, looking at the Client), on the tape. The robot's face turns and its visor tilts
down to her shoes (0.15-0.45 s), its "?" from 5.2 gone; Pam's shadow on the floor. set_gate.body_faults per frame.
  python3 bb_shot63.py   ->  runway/shot63/bb_6_3_v1.mp4 (LEN s) and a still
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
import bb_robot52 as R52
import bb_cross62 as C62

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "shot63")
SID, CAM = "6.3", "P"
V = 2                     # v2 (20 Dec, continuity): Pam still carries the extinguisher
VIEW = (566.0, 372.0, 2.05)     # x 434-698, y 138-606 (world): the robot peeking past the throne's edge, Pam whole by the tape
LEN, FPS = 0.7, 30
T_TURN = (0.12, 0.45)
PEEK = 22.0                     # logical px it rolls right, out past the throne's edge (488)


def room(out):
    P.MACHINE[SID] = "red"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(VIEW, SID)
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


def throne(out):
    R52.VIEW = VIEW
    R52.throne_layer(out)


def _ext_on(pam, cam):
    """6.2 v7's extinguisher cut-out (its camera C62.VIEW, her body at EXT_T) moved into this camera, her body at END"""
    import numpy as np
    import cv2
    ex = C62._ext_cut()
    xE, yE, zE = C62.VIEW
    x2, y2, z2 = cam
    k = z2 / zE
    # her body's world shift from the paint's frame to the end of the walk (the step's rise is 0 at END)
    x = C62.START + (C62.END - C62.START) * C62.ease(C62.EXT_T, *C62.T_WALK)
    lx, rx, bc0, mover, u = C62._feet_at(x)
    bob0 = C62.BOB * (math.sin(math.pi * u) if mover else 0.0)
    bc1 = C62._feet_at(C62.END)[2]
    # E screen (1080): sx = (wx - xE) * zE * 2 + 540  ->  world  ->  this screen: (wx - x2) * z2 * 2 + 540
    ox = 540 - 540 * k + (xE - x2) * z2 * 2 + (bc1 - bc0) * z2 * 2
    oy = 960 - 960 * k + (yE - y2) * z2 * 2 + bob0 * C62.PAM_S * z2 * 2
    M = np.float32([[k, 0, ox], [0, k, oy]])
    sh = cv2.warpAffine(ex, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    pa = np.ndarray((1920, 1080, 4), np.uint8, pam.get_data())
    a_ = sh[..., 3:4].astype(np.float32) / 255.0
    src = np.dstack([sh[..., 2], sh[..., 1], sh[..., 0]]).astype(np.float32)
    pa[..., :3] = (pa[..., :3] * (1 - a_) + src * a_).astype(np.uint8)
    pa[..., 3] = np.maximum(pa[..., 3], sh[..., 3])
    pam.mark_dirty()


def ease(t, a, b):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def scene():
    import canon_enforce as ch
    ch.setup()
    import canon_hands
    import robot_ps as rp
    import set_gate as SG
    os.makedirs(OUT, exist_ok=True)
    rpng = os.path.join(OUT, "_room.png"); fpng = os.path.join(OUT, "_throne.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rpng], check=True)
    subprocess.run([sys.executable, os.path.abspath(__file__), "throne", fpng], check=True)
    base = cairo.ImageSurface.create_from_png(rpng)
    front = cairo.ImageSurface.create_from_png(fpng)
    cam = VIEW
    _rm = rp.dq.rm; _old = _rm.robot                      # no HR badge in E17 (as 5.2 v4)
    _rm.robot = lambda *a, **kw: _old(*a, **dict(kw, badge=False))
    pam = C62.pam_walk_layers(cam, C62.END, (1.0, 0.0), 99.0)     # her end pose, looking right at the Client
    if C62.EXT_ON[0]:                                     # continuity (20 Dec): she still carries the extinguisher
        _ext_on(pam, cam)
    wall_y = (S.F - cam[1]) * cam[2] * 2 + 960
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    s0 = 0.48
    arms = ((-8, 0), (R52.ARM[0], R52.ARM[1]))            # as 5.2 ends: the arm level, the telescope back in
    for i in range(int(round(LEN * FPS))):
        t = i / FPS
        u = ease(t, *T_TURN)
        look = (0.9 * (1 - u) + 0.8 * u, 0.25 * (1 - u) + 1.0 * u)   # from the plug (5.2's end) down-right to her shoes
        tilt = 0.07 * u                                   # its whole head-and-body leans toward her
        rx = R52.ROBOT_X + PEEK * u                       # it rolls a little out from behind the throne to see her
        bad = SG.body_faults(SID, R52.FOOTPRINTS, [("robot", rx, R52.ROBOT_F, 32, 13, "behind")])
        assert not bad, bad
        lay = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c = cairo.Context(lay); c.scale(2, 2); k = kit.Ctx(c, 0)
        c.save(); R.view(c, *cam)
        with canon_hands.people():
            rp.robot(k, rx, R52.ROBOT_F, s0, arms=arms, tilt=tilt, look=look)
        c.restore(); lay.flush()
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c = cairo.Context(out); c.set_source_surface(base, 0, 0); c.paint()
        c.save(); c.rectangle(0, 0, 1080, wall_y); c.clip()                     # the robot's shadow on the wall (5.2)
        dx, dy, dark = R52.SHADOW
        c.set_source_rgba(0.10, 0.08, 0.06, dark); c.mask_surface(lay, dx * cam[2] * 2, dy * cam[2] * 2)
        c.restore()
        c.set_source_surface(lay, 0, 0); c.paint()
        c.set_source_surface(front, 0, 0); c.paint()                            # the throne in front of it
        c.save(); c.scale(2, 2); R.view(c, *cam)                                # Pam's shadow on the floor under her
        c.translate(C62.END, C62.FEET + 2); c.scale(1, 0.22)
        c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.08, 0.06, 0.22); c.fill()
        c.restore()
        c.set_source_surface(pam, 0, 0); c.paint()
        out.write_to_png(os.path.join(fr, "f%03d.png" % i))
    mp = os.path.join(OUT, "bb_6_3_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-vf", "scale=540:960", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p",
                    mp], check=True)
    print("wrote", mp)


if __name__ == "__main__":
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
    elif sys.argv[1:2] == ["throne"]:
        throne(sys.argv[2])
    else:
        scene()
