"""Layout preview: the front room's props (poster, candy jar, tooth clock) on the 27b work frame, through the same
camera as bld_dentist (f 330). When Gemini's 27b comes back, the same quads go on it.  -> work/front_room_props_v1.jpg"""
import os, sys
import cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "..", "..", "src"))
import bld_rooms as R
from dentist_props_on_plate_v1 import put, P

CAM = R.Cam(-0.1, 5.75, (-1, 0), f=330.0); K = [2.0]          # plate width / 540 (1080 work frame, 1512 Gemini)


def scr(p):
    x, y = CAM.scr(p); return [x * K[0], y * K[0]]


def wall_quad(a, b, z0, z1):
    """a rectangle between floor points a and b on a wall; ordered left-to-right on screen."""
    if scr((*a, z0))[0] > scr((*b, z0))[0]:
        a, b = b, a
    return [scr((*a, z1)), scr((*b, z1)), scr((*b, z0)), scr((*a, z0))]


def upright(x, y, z0, h, img):          # a thing on the counter, facing the camera (+x)
    w = h * img.shape[1] / img.shape[0]
    return [scr((x, y - w / 2, z0 + h)), scr((x, y + w / 2, z0 + h)), scr((x, y + w / 2, z0)), scr((x, y - w / 2, z0))]


def build(base, jar_state="full"):
    K[0] = base.shape[1] / 540.0
    put(base, P("poster_tooth.png"), wall_quad((-3.75, 3.82), (-2.55, 3.82), 1.15, 2.15))
    put(base, P("x_tooth_clock.png"), wall_quad((-4.98, 4.25), (-4.98, 4.85), 1.75, 2.55))
    jar = P(f"jar_{jar_state}.png"); put(base, jar, upright(-3.45, 6.95, 1.08, 0.36, jar))
    return base


if __name__ == "__main__":
    b = build(cv2.imread(os.path.join(H, "gemini", "27b_front_room.jpg")))
    cv2.imwrite(os.path.join(H, "work", "front_room_props_v1.jpg"), b, [cv2.IMWRITE_JPEG_QUALITY, 90])
