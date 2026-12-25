"""Mom alive in the hall (25 Dec, Tomas: "Mom doesn't move while the Client walks, a dead frame"; his pick: code).

On the painted hall plate she stretches up and settles (an excited bounce on the shout's rhythm, feet planted) and
her raised hand jabs up with it. A displacement field on her own pixels: her mask (hall/ftm_mom_mask_v1.png) weights
it, the weight falls to 0 at her feet so the shoes stay on the floor; the warped Mom is laid back over the frame by
the warped mask, so whatever was drawn behind her (the Client walking behind) stays behind.
"""
import os
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FEET_Y, HAND = 1810, (624, 1090)
BOUNCE, JAB, RATE = 9.0, 16.0, 1.6          # px at 1080; bounces per second
_g = {}


def _grid():
    if "xx" not in _g:
        yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
        m = cv2.imread(os.path.join(HERE, "hall", "ftm_mom_mask_v1.png"), 0).astype(np.float32) / 255.0
        md = cv2.GaussianBlur(cv2.dilate(m, np.ones((25, 25), np.uint8)), (0, 0), 8)
        up = np.clip((FEET_Y - yy) / 650.0, 0, 1)                    # 0 at the feet, 1 from the waist up
        hand = np.exp(-((xx - HAND[0]) ** 2 + (yy - HAND[1]) ** 2) / (2 * 55.0 ** 2))
        _g.update(xx=xx, yy=yy, m=m, wb=(md * up).astype(np.float32), wh=hand.astype(np.float32))
    return _g


def alive(img, base, t):
    """img: the frame so far; base: the picture Mom is taken from (her own shot, or the plate). t in seconds."""
    g = _grid()
    ph = 2 * np.pi * RATE * t
    b = BOUNCE * 0.5 * (1 - np.cos(ph))                              # up and back to rest, never below rest
    j = JAB * max(0.0, np.sin(ph + 0.6))                             # the hand jabs on the way up
    dy = (b * g["wb"] + j * g["wh"] * g["wb"].clip(0, 1)).astype(np.float32)
    mapy = g["yy"] + dy                                              # sample from below: the picture moves up
    warped = cv2.remap(base, g["xx"], mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.remap(g["m"], g["xx"], mapy, cv2.INTER_LINEAR)
    a = cv2.GaussianBlur(a, (0, 0), 1.0)[..., None]
    return (img * (1 - a) + warped * a).astype(np.uint8)
