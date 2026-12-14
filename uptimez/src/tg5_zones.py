"""Raises for Everyone v5: the apps' dead zones on every engine step (12 fps), measured where things are drawn
(lessons 124-126, 170; CLAUDE.md G3 / Text):
  faces   every kit.face_draw (Don, Pam, Sofia) and the robot's screen, after the camera: not y > 720 (the bottom
          quarter: caption, likes) and not x > 470 between y 380 and 860 (the button rail)
  text    every xmas_bubbles box: inside SAFE (18, 96, 522, 820), off the rail; and inside the three apps' common
          area (lesson 170: x 30-480, y 105-800 at 540x960)
  props   Don's sticky note in the inserts (tg_props5.sticky_note) and the held leg: off the bottom quarter and the rail
  python3 tg5_zones.py   -> a list by shot, and regress/tg5_zones_overlay.png (the worst frame of each shot under a
                            mock of the apps' top bar, button rail and caption block)"""
import collections
import math
import sys

import cairo
import numpy as np

import engine_v
import kit
import tg_anim5 as M
import xmas_bubbles as xb
import tg_props5 as tp
import robot_tg as rt
import tg_anim as ta

BOTTOM, RAIL = 720, (470, 380, 860)
SAFE = (18, 96, 522, 820)
COMMON = (30, 105, 480, 800)
LOG = []
EDGE = 3.0                                  # px of slack, as uz_check's EDGE: a 1-3 px graze is not a hidden prop
EXCEPT = {("s7", "prop form"): "the form pushed back out of frame at the bottom right (Pam's refusal): an exit under "
                               "0.6 s (/grill-me 3A, Tomas 13 Dec)",
          ("s11", "prop form"): "the form slid along the table to the robot: an exit under 0.6 s, whole in the s11b "
                                "insert right after (/grill-me 3A)",
          ("s11", "prop leg"): "the leg in his hand as he rises from the slump to block the robot (0.5 s): it leaves "
                               "the bottom quarter with the rise (/grill-me 3A, the same move)"}
FRAME = [None]                      # the engine's surface: a scratch draw (tg_sb s11's hand finder) is not the frame


def _on_frame(c):
    return FRAME[0] is None or c.get_target() == FRAME[0]


def _dev(c, x, y):
    return c.user_to_device(x, y)


def install():
    f0 = kit.face_draw

    def face(k, x, y, *a, **kw):
        if _on_frame(k.c):
            LOG.append(("face", _dev(k.c, x, y)))
        return f0(k, x, y, *a, **kw)
    kit.face_draw = face
    r0 = xb._round_rect

    def rr(c, x, y, w, h, r):
        pts = [_dev(c, px, py) for px, py in ((x, y), (x + w, y + h))]
        LOG.append(("text", (pts[0][0], pts[0][1], pts[1][0], pts[1][1])))
        return r0(c, x, y, w, h, r)
    xb._round_rect = rr
    n0 = tp.sticky_note

    def note(k, x, y, size=150.0, ang=0.10, text=True):
        h = size / 2
        pts = [_dev(k.c, px, py) for px, py in ((x - h, y - h), (x + h, y + h))]
        LOG.append(("prop note", (pts[0][0], pts[0][1], pts[1][0], pts[1][1])))
        return n0(k, x, y, size, ang, text)
    tp.sticky_note = note

    import don_tg as dt
    import tg_set as ts
    import tg_a5 as A
    IN_TURKEY = [0]
    t0 = ts.turkey

    def turkey(*a, **kw):                       # the legs on the bird are not held props
        IN_TURKEY[0] += 1
        try:
            return t0(*a, **kw)
        finally:
            IN_TURKEY[0] -= 1
    ts.turkey = turkey
    l0 = dt.turkey_leg

    def leg(k, x, y, s=1.0, ang=0.0, *a, **kw):
        if not IN_TURKEY[0] and _on_frame(k.c):          # the drawing's own outline: bone -13..26, meat to 72, +-21
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            pts = [_dev(k.c, x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
                   for px, py in ((-13, -9), (72, -21), (72, 21), (-13, 9), (40, -21), (40, 21))]
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            LOG.append(("prop leg", (min(xs), min(ys), max(xs), max(ys))))
        return l0(k, x, y, s, ang, *a, **kw)
    dt.turkey_leg = leg
    ff0 = ts.form_flat

    def form(k, x, y, s=1.0, ang=-0.1):
        if _on_frame(k.c):
            pts = [_dev(k.c, px, py) for px, py in ((x - 34 * s, y - 12 * s), (x + 34 * s, y + 12 * s))]
            LOG.append(("prop form", (pts[0][0], pts[0][1], pts[1][0], pts[1][1])))
        return ff0(k, x, y, s, ang)
    ts.form_flat = form
    s0 = A.star

    def star(k, x, y, r, *a, **kw):
        if _on_frame(k.c):
            pts = [_dev(k.c, px, py) for px, py in ((x - r, y - r), (x + r, y + r))]
            LOG.append(("prop star", (pts[0][0], pts[0][1], pts[1][0], pts[1][1])))
        return s0(k, x, y, r, *a, **kw)
    A.star = star

    def robot_rec(o):
        def robot(k, *a, **kw):
            out = o(k, *a, **kw)
            if isinstance(out, dict) and out.get("head") and _on_frame(k.c):
                LOG.append(("face robot", _dev(k.c, *out["head"])))
            return out
        return robot
    ta._robot0 = robot_rec(ta._robot0)
    rt.robot = robot_rec(rt.robot)


def faults(rows):
    out = []
    for kind, v in rows:
        if kind.startswith("face"):
            x, y = v
            if not (0 <= x <= 540 and 0 <= y <= 960):
                continue                                  # off the frame
            if y > BOTTOM:
                out.append((kind, "bottom quarter (y %.0f)" % y))
            elif y < 110:
                out.append((kind, "under the top bar (y %.0f)" % y))
            elif x > RAIL[0] and RAIL[1] < y < RAIL[2]:
                out.append((kind, "button rail (x %.0f, y %.0f)" % (x, y)))
        else:
            x0, y0, x1, y1 = v
            if x1 < 0 or x0 > 540 or y1 < 0 or y0 > 960:
                continue
            if kind == "text":
                if x0 < SAFE[0] - 1 or y0 < SAFE[1] - 1 or x1 > SAFE[2] + 1 or y1 > SAFE[3] + 1:
                    out.append((kind, "outside SAFE (%.0f,%.0f,%.0f,%.0f)" % v))
                elif x1 > RAIL[0] and y1 > RAIL[1] and y0 < RAIL[2]:
                    out.append((kind, "button rail (%.0f,%.0f,%.0f,%.0f)" % v))
                elif x0 < COMMON[0] - 2 or x1 > COMMON[2] + 2 or y0 < COMMON[1] - 2 or y1 > COMMON[3] + 2:
                    out.append((kind + " (3 apps)", "outside x30-480 y105-800 (%.0f,%.0f,%.0f,%.0f)" % v))
            else:
                if y1 > BOTTOM + EDGE:
                    out.append((kind, "bottom quarter (y to %.0f)" % y1))
                if x1 > RAIL[0] + EDGE and y1 > RAIL[1] and y0 < RAIL[2]:
                    out.append((kind, "button rail (x to %.0f)" % x1))
    return out


def overlay(img):
    """the apps over the frame: top bar, the right-hand buttons, the caption block (lesson 126)"""
    im = img.copy()
    over = im.copy()
    over[:96] = (40, 40, 40)
    over[RAIL[1]:RAIL[2], RAIL[0]:] = (40, 40, 40)
    over[BOTTOM:] = (40, 40, 40)
    return (0.55 * im + 0.45 * over).astype(np.uint8)


def main():
    import cv2
    install()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, kit.W, kit.H)
    FRAME[0] = s
    n = int(round(M.DURATION * 30))
    seen, by_shot, worst = set(), collections.OrderedDict(), {}
    for f in range(n):
        t = int(f / 30 * 12) / 12.0
        if t in seen:
            continue
        seen.add(t)
        name = next((fn.__name__ for t0, t1, fn in M.PANELS if t0 <= f / 30 < t1), "end")
        LOG.clear()
        engine_v.render(M, f, s)
        fs = [f for f in faults(list(LOG)) if (name, f[0]) not in EXCEPT]
        import tg_room
        fs += [("sign", w) for w in tg_room.sign_faults()] if name not in ("s2", "s11b", "tail") else []
        if fs:
            d = by_shot.setdefault(name, collections.Counter())
            for k_, w in fs:
                d[(k_, w.split(" (")[0])] += 1
            if name not in worst or len(fs) > worst[name][0]:
                s.flush()
                worst[name] = (len(fs), t, np.frombuffer(s.get_data(), np.uint8).reshape(kit.H, kit.W, 4)[:, :, :3].copy(), fs)
    print("steps", len(seen))
    for (sh, kind), why in EXCEPT.items():
        print("  allowed %-4s %-9s %s" % (sh, kind, why))
    for name, d in by_shot.items():
        print("%-10s" % name, "; ".join("%s %s x%d" % (k_[0], k_[1], v) for k_, v in d.items()),
              "| e.g. %.2f %s" % (worst[name][1], worst[name][3][0][1]))
    if worst:
        ims = []
        for name, (_n, t, im, _fs) in worst.items():
            o = cv2.resize(overlay(im), (216, 384))
            cv2.putText(o, "%s %.2f" % (name, t), (4, 16), 0, 0.45, (0, 0, 255), 1)
            ims.append(o)
        rows = [np.hstack(ims[i:i + 6] + [np.full_like(ims[0], 255)] * (6 - len(ims[i:i + 6]))) for i in range(0, len(ims), 6)]
        cv2.imwrite("../raises-for-everyone/regress/tg5_zones_overlay.png", np.vstack(rows))
    return 1 if by_shot else 0


if __name__ == "__main__":
    sys.exit(main())
