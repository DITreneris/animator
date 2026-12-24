"""One Star V33 acting (grill 23 Dec, Tomas: 'it still looks like a presentation'): body and head acting on a rig
layer, the hands staying in their Gemini poses and riding with the body (canon: hands are never coded).

bend(): the layer above a waist line turns about a pivot, the turn growing smoothly from 0 at y_lo (the hips) to the
full angle at y_hi, so the legs stay planted and the joint does not tear. The same for the head about the neck.
"""
import math

import cv2
import numpy as np
from PIL import Image


def _smooth(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


def bend(layer, pivot, deg, y_lo, y_hi, stretch=0.0, dx=0.0):
    """layer RGBA (1080 x 1920); pivot (x, y); deg > 0 turns counter-clockwise on screen (the top goes left);
    the turn ramps from 0 at y_lo up to full at y_hi (y_hi < y_lo); stretch > 0 lifts the part above y_lo
    (shoulders up) by that fraction of its height; dx shifts the top sideways (ramped the same way)"""
    if abs(deg) < 1e-3 and abs(stretch) < 1e-4 and abs(dx) < 1e-3:
        return layer
    a = np.asarray(layer.convert("RGBA"))
    H, W = a.shape[:2]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    w = _smooth((y_lo - ys) / max(1.0, (y_lo - y_hi))).astype(np.float32)
    th = np.radians(deg) * w
    px, py = pivot
    # inverse map: undo the shift, the stretch, then the turn
    x0 = xs - dx * w
    y0 = ys
    if stretch:
        y0 = np.where(ys < y_lo, y_lo - (y_lo - ys) / (1.0 + stretch * w), ys)
    c, s = np.cos(th), np.sin(th)
    rx, ry = x0 - px, y0 - py
    mx = (c * rx - s * ry + px).astype(np.float32)
    my = (s * rx + c * ry + py).astype(np.float32)
    out = cv2.remap(a, mx, my, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    return Image.fromarray(out, "RGBA")


def ease(t, keys):
    """keys: [(t, value), ...] in time order; smoothstep between keys, held outside"""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return keys[-1][1]


# 3.5 K0, "Is this a joke?" (1.1 s) on the CLIENT camera, then K1 throws. Client: head (527, 559) r 180, neck ~745,
# hips ~1200, feet 1820 (1080 px, measured on the split layer 23 Dec).
C35 = dict(neck=(527, 745), hip=(535, 1200), neck_y=745, hip_y=1200)
# beats: hold, cock the head on "Is this", lean in on "a joke?", wind up (lean back toward the raised arm,
# shoulders up, head back) into K1's throw; the head lags the body by ~2 frames (overlap)
K35_BODY = [(0.0, 0.0), (0.15, 0.0), (0.45, -1.5), (0.70, 3.0), (0.86, 3.4), (1.05, -4.0), (1.10, -4.5)]
K35_HEAD = [(0.0, 0.0), (0.20, 0.0), (0.42, 6.0), (0.62, 5.0), (0.78, -3.0), (0.92, -3.5), (1.10, 4.0)]
K35_LIFT = [(0.0, 0.0), (0.80, 0.0), (1.05, 0.025), (1.10, 0.03)]
K35_DX = [(0.0, 0.0), (0.45, 0.0), (0.70, -14.0), (0.86, -16.0), (1.10, 4.0)]   # the fist stays off the rail (x < 960)


def client35(layer, t):
    """the Client's acting on 3.5 K0 at time t (0..1.1 s)"""
    body, head = ease(t, K35_BODY), ease(t, K35_HEAD)
    lift, dx = ease(t, K35_LIFT), ease(t, K35_DX)
    l2 = bend(layer, C35["hip"], body, C35["hip_y"], C35["neck_y"], stretch=lift, dx=dx)
    # the head turns about the neck, carried where the body put it
    th = math.radians(body)
    nx, ny = C35["neck"]; hx, hy = C35["hip"]
    rx, ry = nx - hx, ny - hy
    nx2 = hx + math.cos(th) * rx + math.sin(th) * ry + dx
    ny2 = hy - math.sin(th) * rx + math.cos(th) * ry - (hy - ny) * lift
    return bend(l2, (nx2, ny2), head, ny2 + 20, ny2 - 240)


def body(layer, t, feet, head, body=None, head_k=None, lift=None, dx=None, whole=False, lag=0.0):
    """generic acting for any rig layer: feet (x, y) in 1080 px from _split, head dict in 540 units (x, y, r).
    body/head_k/lift/dx are ease() key lists (degrees, fraction, px). whole=True turns the whole layer about its feet
    (the robot rolls and rocks on its wheel); otherwise the bend is from the hips up and the head turns about the neck."""
    k = lambda keys: ease(t, keys) if keys else 0.0
    b, lf, sx = k(body), k(lift), k(dx)
    hd = ease(t - lag, head_k) if head_k else 0.0          # V33m: the head follows the body `lag` s late (overlap)
    fx, fy = feet
    if whole:
        return bend(layer, (fx, fy), b, fy + 2, fy - 2, stretch=0.0, dx=sx)
    hy, r = head["y"] * 2, head["r"] * 2
    hip_y = fy - (fy - hy) * 0.48
    neck_y = hy + 0.95 * r
    l2 = bend(layer, (fx, hip_y), b, hip_y, neck_y, stretch=lf, dx=sx)
    if not head_k:
        return l2
    th = math.radians(b)
    nx, ny = head["x"] * 2, neck_y
    rx, ry = nx - fx, ny - hip_y
    nx2 = fx + math.cos(th) * rx + math.sin(th) * ry + sx
    ny2 = hip_y - math.sin(th) * rx + math.cos(th) * ry - (hip_y - ny) * lf
    return bend(l2, (nx2, ny2), hd, ny2 + 20, ny2 - 1.3 * r)


# 4.4 FOUND BY: HUMAN (2.6 s; the robot's line 0.4-2.6, visor frozen 1.1 / dots 1.5 / HUMAN 1.9 / sad 2.3)
A44 = {
    "robot_step": dict(whole=True,                       # rolls up half a step, rocks, proud on HUMAN, droops on sad
                       dx=[(0.0, 18.0), (0.25, -6.0), (0.40, 0.0), (2.6, 0.0)],
                       body=[(0.0, 0.0), (0.18, 4.0), (0.32, -2.0), (0.45, 0.0), (0.9, 1.5), (1.3, -1.5), (1.7, 1.0),
                             (1.85, 0.0), (2.0, -3.0),
                             (2.25, -3.0), (2.40, 3.5), (2.6, 3.5)]),
    "client_stop": dict(body=[(0.0, 0.0), (0.6, 0.0), (1.0, -1.5), (1.6, -1.5), (1.92, -2.2), (2.08, 5.8), (2.2, 3.6),
                              (2.32, 4.2), (2.6, 4.0)], lag=0.08,   # V33m: dips (anticipation), recoils past, settles
                        lift=[(0.0, 0.0), (1.95, 0.0), (2.10, 0.025), (2.3, 0.015)],
                        head_k=[(0.0, 0.0), (0.7, 0.0), (1.05, 3.0), (1.6, 3.0), (1.9, 0.0), (2.0, 0.0), (2.2, -4.0),
                                (2.6, -4.0)]),
    "pam_door": dict(lag=0.08, body=[(0.0, 0.0), (0.9, 0.0), (1.15, -1.9), (1.28, -1.3), (1.6, -0.5), (1.9, -1.8),
                                     (2.6, -1.5)],  # leans in (past, settles), then
                     head_k=[(0.0, 0.0), (2.2, 0.0), (2.35, -5.0), (2.5, -1.0), (2.6, -1.5)]),  # one knowing nod
}

# 6.6a the clutch (1.2 s; its last drawing is frame 0, so every key ends at 0): Don sinks over the phone with the
# 1/5, shoulders down, head drops to one side, then straightens into the opening pose as the loop comes round
A66 = {"don": dict(body=[(0.0, 0.0), (1.2, 0.0)],     # V33g (Tomas "0:59 nenatūralus lingavimas"): no body turn,
                   # the slump is the drop (lift) and the head only
                   lift=[(0.0, 0.0), (0.12, 0.0), (0.45, -0.035), (0.80, -0.035), (1.12, 0.0), (1.2, 0.0)],
                   head_k=[(0.0, 0.0), (0.20, 0.0), (0.55, 3.0), (0.80, 3.0), (1.10, 0.0), (1.2, 0.0)])}


# V33l (Tomas 24 Dec "what frames are not moving?"): 5.2a Pam (0.6 s) leans in and tilts her head
A52A = {"pam_door": dict(lag=0.08, body=[(0.0, 0.0), (0.15, 0.0), (0.38, -2.3), (0.48, -1.6), (0.6, -1.8)],
                         head_k=[(0.0, 0.0), (0.2, 0.0), (0.40, 4.8), (0.50, 3.4), (0.6, 3.8)])}   # V33m: past, settle
# 6.5 Sofía after "Still one star." (1.7 s): head only (the pen arm is a Gemini cut laid over her), a dry little nod
A65 = {"sofia": dict(head_k=[(0.0, 0.0), (1.15, 0.0), (1.32, -3.0), (1.48, 1.0), (1.62, -1.0), (1.7, -1.0)])}

# V33m 1.4b-b (0.9 s before the snatch): Don stares, then pulls back a hair (anticipation) as the robot reads out
A14BB = {"don": dict(lag=0.08, body=[(0.0, 0.0), (0.55, 0.0), (0.82, -2.0), (0.9, -2.2)],
                     head_k=[(0.0, 0.0), (0.6, 0.0), (0.85, 2.5), (0.9, 2.5)],
                     lift=[(0.0, 0.0), (0.6, 0.0), (0.85, 0.012), (0.9, 0.012)])}
