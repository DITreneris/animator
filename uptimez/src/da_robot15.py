"""The Double Agent 15a (30 Dec, Tomas: "atidziai, kaip robotas laiko kede"; his Gemini variant 1): the robot's gripper round the
throne's arm post in 1.1h / 1.1. The hand is the painted one (one jaw before the post, one behind it, the canon's D15 shape),
kept in the THRONE's units, so it never slides off the post; the arm is the rig's, bent (elbow down) to its wrist.
Opt-in: only while da_frame15.ON.   build: python3 da_robot15.py <the painted picture>"""
import json
import math
import os

import cairo
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../the-double-agent/canon_arms")
F_ = os.path.join(OUT, "robot_post")
PX = 2048 / 300.0                                            # the picture's px per frame unit; its top is y 415
TH = (232, 708, 1.0, 0.04)                                   # the throne in the picture (S8r v4)
BOX = (780, 900, 1140, 1150)                                 # the gripper in the picture
SEED = ((960, 1080), (1080, 1013))                           # the palm with its front jaw; the back jaw's end past the post
METAL = (0.565, 0.605, 0.665)
WRIST = (-111, -134)                                         # inside the palm (throne units)
_S = {}


def build(src):
    import cv2
    im = cv2.imread(src)
    assert im.shape[:2] == (2048, 2048), im.shape
    x0, y0, x1, y1 = BOX
    u = im[y0:y1, x0:x1].astype(int)
    B, G, R = u[..., 0], u[..., 1], u[..., 2]
    met = ((R + G + B) / 3 > 105) & (abs(R - G) < 28) & (B - R > 4) & (B - R < 45)
    n, lab = cv2.connectedComponents(met.astype(np.uint8), connectivity=4)
    ids = {lab[sy - y0, sx - x0] for sx, sy in SEED}
    assert 0 not in ids and len(ids) == 2, ids
    m = np.isin(lab, list(ids)).astype(np.uint8)
    U = 2
    m = (cv2.GaussianBlur(cv2.resize(m * 255, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), 2.2) > 127).astype(np.uint8)
    r = int(15 * U)                                          # the picture's line: 15 px
    ink = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2))
    soft = lambda q: cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.2)
    a, t = soft(ink), soft(m)[..., None]
    col = np.array(METAL[::-1]) * t + np.array((0.09, 0.12, 0.16)) * (1 - t)
    cv2.imwrite(F_ + ".png", np.dstack([col * 255, a * 255]).round().astype(np.uint8))
    json.dump(dict(at=[x0 / PX, 415 + y0 / PX], px=PX * U), open(F_ + ".json", "w"))


def _surf():
    if "s" not in _S:
        import cv2
        import kit
        im = cv2.imread(F_ + ".png", -1).astype(np.float32) / 255
        t = np.clip((im[..., 2] - .16) / (METAL[0] - .16), 0, 1)[..., None]      # the film's own ink
        a = im[..., 3:]
        rgb = np.array(METAL[::-1]) * t + np.array(kit.INK[::-1]) * (1 - t)
        b = np.ascontiguousarray((np.dstack([rgb * a, a]) * 255).round().astype(np.uint8))
        _S["b"] = b
        _S["s"] = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0], b.shape[1] * 4)
        _S["j"] = json.load(open(F_ + ".json"))
    return _S["s"], _S["j"]


def _throne(c):
    import da_s8r as r8
    tx, tf, ts = r8.THRONE
    c.translate(tx, tf); c.scale(ts, ts); c.rotate(TH[3])


def robot(k, heads, sol):
    """da_s8r._robot_v2 with the front arm bent to the post and the painted gripper on it"""
    import da_hand_gate as g
    import da_s8r as r8
    import kit
    c = k.c; rx, rf, rs = r8.ROBOT
    m0 = BASE[0] or c.get_matrix()                           # the throne's space (without the robot's own rock and hop)
    r8.s4.shadow(k, rx, rf + 2, 60)
    c.save(); c.set_matrix(m0); _throne(c); T = c.user_to_device(*WRIST); c.restore()
    W, orig = [], kit.arm

    def arm(k_, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        if len(W) == 1:
            x, y = k_.c.device_to_user(*T); dx, dy = x - sx, y - sy
            d = math.hypot(dx, dy); REACH[0] = d / (2.0 * ln); d = min(d, 2 * ln - .5)
            h = math.degrees(math.acos(d / (2 * ln))); a1, a2 = math.degrees(math.atan2(dx, dy)) - h, 2 * h
        o = orig(k_, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
        e, f = math.radians(a1), math.radians(a1 + a2)
        W.append((k_.c.get_matrix(), o, (math.sin(f), math.cos(f)), w, (sx + ln * math.sin(e), sy + ln * math.cos(e))))
        return o
    kit.arm = arm
    try:
        o = r8.rp.robot(k, rx, rf, rs, arms=sol["robot"], tilt=-0.16, look=(1, 0))
    finally:
        kit.arm = orig
    heads["robot"] = o.get("head") if isinstance(o, dict) else None
    for i, (m, (hx, hy), d, w, (ex, ey)) in enumerate(W[:2]):
        c.save(); c.set_matrix(m)
        c.new_path(); c.arc(ex, ey, 8 * w / 22.0, 0, 2 * math.pi); c.set_source_rgb(*kit.INK); c.fill()
        if i == 0:
            g.robot_rest(k, hx, hy, d, w)
        elif g._real(c):
            g.ROBOT.append(dict(job="robot_grip", at=g._f(c, hx, hy)))
        c.restore()
    s, j = _surf()
    c.save(); c.set_matrix(m0); _throne(c)
    c.rotate(-TH[3]); c.scale(1 / TH[2], 1 / TH[2]); c.translate(-TH[0], -TH[1])      # throne units -> the picture's frame
    c.translate(*j["at"]); c.scale(1 / j["px"], 1 / j["px"])
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


BASE, REACH = [None], [0.0]


def install():
    import da_frame15 as FR
    import da_s8r as r8
    if getattr(r8._robot_v2, "_r15", False):
        return
    old = r8._robot_v2

    def f(k, heads, sol):
        return (robot if FR.ON[0] and r8.L["name"] == "v4" else old)(k, heads, sol)
    f._r15 = True
    r8._robot_v2 = f


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
