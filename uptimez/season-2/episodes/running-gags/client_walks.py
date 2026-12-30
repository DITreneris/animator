"""The Client walking with the money bag: three reusable walk cycles.

Runway walks in place (25 Dec 2026), cut off magenta by client_walks_build.py.
The Client is Father's money courier from Follow the Money on, so these come back.

  side        side view, walking right (mirror=True walks left). 32 frames, 1.33 s.
  back_diag   from behind, diagonal away, up and to the left (mirror: up-right). 63 frames.
  front_diag  from the front, diagonal toward the camera. 48 frames. The angle
              drifts a little inside the loop (Runway); fine at film size.

Use:
  import client_walks as CW
  CW.over(img, "side", t, foot=(x, y), height=520)          # one frame onto a BGR image
  CW.path("side", t, start=(x0, y0), height=520)           # where the feet are at t
  CW.over(img, "back_diag", t, foot=CW.path("back_diag", t, start, end=..., dur=...), height=h)

foot = the ground point between the shoes, in the target image's pixels.
height = his height on screen in px (head top to sole). The clip is scaled to it.
The side walk travels at its own measured speed so the planted shoe does not
slide (speed_px_per_frame at 24 fps, scaled with height). The diagonal walks
move mostly in depth: give start and end and let him shrink (away) or grow
(toward) along the way with height_end.
"""
import json, os
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "client_walks")
with open(os.path.join(DIR, "meta.json")) as _f:
    META = json.load(_f)
FPS = META["fps"]
_cache = {}


def frames(name):
    if name not in _cache:
        n = META["clips"][name]["frames"]
        _cache[name] = [cv2.imread(os.path.join(DIR, name, "f%03d.webp" % i), cv2.IMREAD_UNCHANGED)
                        for i in range(n)]
    return _cache[name]


def index(name, t, phase=0):
    """Frame of the loop at time t (seconds). phase shifts the cycle in frames."""
    n = META["clips"][name]["frames"]
    return (int(t * FPS) + phase) % n


def scale_for(name, height):
    return height / META["clips"][name]["figure_height"]


def speed(name, height, mirror=False):
    """Screen px per second for the feet not to slide (side walk)."""
    sx, sy = META["clips"][name]["speed_px_per_frame"]
    k = scale_for(name, height) * FPS
    return (-sx * k if mirror else sx * k), sy * k


def path(name, t, start, height=None, mirror=False, end=None, dur=None):
    """Foot point at time t. Side walk: from start at its own speed.
    With end and dur: a straight line start -> end over dur seconds (diagonals)."""
    if end is not None and dur:
        u = min(max(t / dur, 0.0), 1.0)
        return (start[0] + (end[0] - start[0]) * u, start[1] + (end[1] - start[1]) * u)
    vx, vy = speed(name, height, mirror)
    return (start[0] + vx * t, start[1] + vy * t)


def sprite(name, t, height, mirror=False, phase=0):
    """(BGRA image, anchor xy) scaled to height."""
    m = META["clips"][name]
    im = frames(name)[index(name, t, phase)]
    k = scale_for(name, height)
    ax, ay = m["anchor"]
    if mirror:
        im = im[:, ::-1]
        ax = im.shape[1] - 1 - ax
    if abs(k - 1) > 1e-3:
        im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
    return im, (ax * k, ay * k)


def over(img, name, t, foot, height, mirror=False, phase=0, height_end=None, dur=None):
    """Paste one frame onto a BGR image in place, feet at foot. With height_end and
    dur the height eases from height to height_end (walking away or toward)."""
    if height_end is not None and dur:
        u = min(max(t / dur, 0.0), 1.0)
        height = height + (height_end - height) * u
    sp, (ax, ay) = sprite(name, t, height, mirror, phase)
    x0 = int(round(foot[0] - ax)); y0 = int(round(foot[1] - ay))
    H, W = img.shape[:2]; h, w = sp.shape[:2]
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X0 >= X1 or Y0 >= Y1:
        return img
    s = sp[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    a = s[..., 3:4].astype(np.float32) / 255.0
    roi = img[Y0:Y1, X0:X1]
    roi[:] = (s[..., :3] * a + roi * (1 - a)).astype(np.uint8)
    return img
