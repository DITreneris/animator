"""15b 7.2i (13 Dec, Tomas: "A"): the star pressed onto Don's bowed head, close. Row press_two (canon, 13 Dec): Pam out
of frame, her hand from the left edge, both pads ON the star, drawn after it (on10_press = uptimez hands_v11_press).
A still only. Usage: python3 da_72_insert_test.py OUT.png [t] [zoom] [w]"""
import sys
import math
sys.path.insert(0, ".")
import cairo
import kit
import da_split as D
D.CANON15[0] = True
D._setup()
import da_anim_s7 as S7
import da_anim_s6 as S6
import da_layouts as dl
import da_hand_gate as g
import pam_xmas
import on10_press
from da_layouts import ds
from da_motion import frame as mframe

fn = D._s72_fn()
ns = fn.__globals__
rig0, medal0, holes0 = ns["rig_hands"], S6.medal, S6.page_holes
SEEN = {}
HS = [2.6]
TIP = [5.0]              # world units from the star's middle toward her


def rig_nopam(k, draw, scale, jobs, sex="m", skin=dl.MALE):
    if sex != "f":
        return rig0(k, draw, scale, jobs, sex=sex, skin=skin)
    kk = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0)   # (Pam is out of the insert's frame:
    with g.paused():                                                              # measured, not drawn)
        return rig0(kk, draw, scale, jobs, sex=sex, skin=skin)


def medal(k, x, y, ang=None, prop=False):
    if not prop:                                                 # (the star on his head, or on her cardigan: his only)
        SEEN["world"] = (x, y); SEEN["dev"] = k.c.user_to_device(x, y); SEEN["ang"] = ang
        SEEN["s"] = k.c.user_to_device_distance(1, 0)[0]
    if SEEN.get("hide_pam") and not (prop is False and ang == 0.5):
        return
    return medal0(k, x, y, ang=ang, prop=prop)


def still(t, zoom=6.0, w=86.0, off=(-14, 26), hand=True):
    ns["rig_hands"], S6.medal, S6.page_holes = rig_nopam, medal, (lambda *a, **k_: None)
    SEEN.clear(); SEEN["hide_pam"] = True
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard():
            g.reset(); g.nohands()
            mframe(fn(t), D.camera_of("7.2")[0] if hasattr(D, "camera_of") else __import__("da_motion").camera_of("7.2")[0],
                   tag=True, clips=1, office=dict(client="seated", sofia=True, roll="held"))
            wx, wy = SEEN["world"]
            cam = (wx + off[0], wy + off[1], zoom)
            SEEN.clear(); SEEN["hide_pam"] = True
            surf = mframe(fn(t), cam, tag=True, clips=1, office=dict(client="seated", sofia=True, roll="held"))
    finally:
        ns["rig_hands"], S6.medal, S6.page_holes = rig0, medal0, holes0
    if hand:
        c = cairo.Context(surf); k = kit.Ctx(c, 0)
        sx, sy = SEEN["dev"]
        hs = HS[0]                                               # (the hand in the shot's own scale, so its outline is as
        ax, ay = math.cos(0.5), math.sin(0.5)                    # heavy as his: drawn at 1x it read as pasted on)
        tx, ty = sx - TIP[0] * ax * SEEN["s"], sy - TIP[0] * ay * SEEN["s"]   # the index pad on the strip's near third
        CA = sys.modules.get("da_canon_arms")
        if CA and CA.gem():                                      # (28 Dec) S63: made for this shot, her fingertip on the star
            CA.big(k, "pstar", (tx, ty), 14, 3.7, S6.CARDI, dl.FEMALE)
            return surf
        c.scale(hs, hs)
        on10_press.press_from_left(k, (tx / hs, ty / hs), dl.FEMALE, pam_xmas.CARDIGAN, w=w / hs)
    return surf


if __name__ == "__main__":
    a = sys.argv
    s = still(float(a[2]) if len(a) > 2 else 1.36, float(a[3]) if len(a) > 3 else 6.0, float(a[4]) if len(a) > 4 else 86.0)
    s.write_to_png(a[1]); print(SEEN)
