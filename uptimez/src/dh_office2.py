"""DADDY'S HOME loop 2 in the canon office (plan: ../daddys-home/daddys-home-loop2-office-plan-v1.md, step 1; Tomas 23 Dec: 1A 2A 3B).
The room, the throne and the machine are loop 1's (dh_office), nothing of them moves; the machine works here. New: 13 setups, the
robot's wall screen on its canon place (set-16x9.md: 148, 48, 136 x 72), drawn for setup D only (its wall is bare since 9 Dec),
the front door shut for the knocks, the price tag as frame 0 and the push into it from the robot's eyes.
  room(k, setup, ..., door=)   dh_office.room under a loop 2 setup      tag(hi), push(u, hi)   surfaces, 540x960 * hi
  python3 dh_office2.py OUT_DIR   -> the empty stills and the push, with the checks"""
import os
import sys

import cairo
import numpy as np

import dh_office as DO
import dh_props as dp
import kit
import set_ob as st
from kit import Ctx

TAG = DO.SIGNS["price tag"]; TX, TY = (TAG[0] + TAG[2]) / 2.0, (TAG[1] + TAG[3]) / 2.0
CAMS = {
    "T": ((TX, TY, 6.2), "TAG, the end of PUSH"), "A": (DO.CAMS["B"][0], "2.2-2.3b, 2.5, 1.2, 1.3b, 10.3"), "B": ((552, 440, 2.45), "2.1, 1.3, 8.4a, 8.4c"),
    "C": (DO.CAMS["E3"][0], "2.4, 3.4, 11.4"), "D": ((200, 252, 2.10), "3.1, 3.2"), "E": (DO.CAMS["D"][0], "4.1-4.3"), "F": (DO.CAMS["J"][0], "8.2-8.3"),
    "G": (DO.CAMS["H"][0], "8.4b, 9.1r"), "H": ((125, 412, 1.70), "9.1-9.2'"), "I": ((196, 384, 2.10), "9.3, 9.4', 9.5"),
    "K": ((382, 459, 1.85), "10.2, 10.4a, 10.4a', 11.1"), "L": ((846, 372, 1.95), "9.6, 9.6', 10.4b"), "M": ((402, 427, 2.10), "10.5b, 10.6b, 10.6d, PUSH"),
}
CROP = {"T": ["crown"]}                                      # an insert: the price fills the frame
SCREEN = (148 + 68, 48 + 36, 136)                            # centre and width: star_screen's height is 0.62 of it
SCREEN_BOX = (SCREEN[0] - 68, SCREEN[1] - 43, SCREEN[0] + 68, SCREEN[1] + 43)
PRE = "l2_"
for _n, _c in CAMS.items():
    DO.CAMS[PRE + _n] = _c


def view_box(cam):
    cx, cy, z = cam; return cx - 270 / z, cy - 480 / z, cx + 270 / z, cy + 480 / z


def room(k, name, behind=(), front=(), machine="ok", throne=True, t=0.4, over=(), door=0.85, green=False, cam=None):
    keep, key = st.door, PRE + name; was = DO.CAMS[key]
    if cam:
        DO.CAMS[key] = (cam, "moving")
    if name == "D":
        behind = [lambda k_: dp.star_screen(k_, *SCREEN, green=green)] + list(behind)
    st.door = lambda k_, _open, *a, **kw: keep(k_, door, *a, **kw)
    try:
        DO.room(k, key, behind=behind, front=front, machine=machine, throne=throne, t=t, over=over)
    finally:
        st.door = keep; DO.CAMS[key] = was


def _surface(hi):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * hi, 960 * hi); c = cairo.Context(s); c.scale(hi, hi); return s, Ctx(c, 0)


def still(name, hi=2, **kw):
    s, k = _surface(hi); room(k, name, **kw); s.flush(); return s


# ---- the robot's eyes (dh_anim8's hr_cam and found, on this room's numbers)
def hr_cam(k, n=0, cam=None, name=True):
    """cam: the camera the frame is drawn under: the overlay stays still on the robot's eyes while they move in (its words are never cut)"""
    c = k.c; m = CAMS["M"][0]; x0, y0, x1, y1 = view_box(m); z = m[2]; cam = cam or m
    c.save(); c.translate(cam[0], cam[1]); c.scale(m[2] / cam[2], m[2] / cam[2]); c.translate(-m[0], -m[1])
    c.set_source_rgba(0.35, 0.75, 1.0, 0.10); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    c.set_source_rgba(0.05, 0.10, 0.15, 0.07); c.set_line_width(1.0); y = y0
    while y < y1:
        c.move_to(x0, y); c.line_to(x1, y); c.stroke(); y += 3.2
    ty = y0 + 128 / z
    if (n // 4) % 2 == 0:
        kit.ellipse(k, x0 + 26, ty, 4.2, 4.2, (0.92, 0.12, 0.12), 4400, shadow=False, lw=0)
    kit.text(k, "REC", x0 + 44, ty + 3.5, 9, (0.92, 0.12, 0.12))
    if name:                                                 # in the push the crown grows into its corner
        kit.text(k, "HR CAM", x1 - 34, ty + 3.5, 9, (0.20, 0.85, 0.40))
    c.restore()


def found(k, u=1.0):
    """the viewfinder closes on the price (u 0..1), then locks"""
    c = k.c; w, h = TAG[2] - TAG[0] + 14, TAG[3] - TAG[1] + 14; g = 1.0 + 1.6 * (1 - u); w, h = w * g, h * g
    c.set_source_rgb(0.20, 0.85, 0.40); c.set_line_width(3.4 if u >= 1 else 2.6); c.set_line_cap(1)
    if u >= 1:
        c.rectangle(TX - w / 2, TY - h / 2, w, h); c.stroke(); c.rectangle(TX - 34, TY - h / 2 - 20, 68, 17); c.fill()
        kit.text(k, "FOUND", TX, TY - h / 2 - 7.5, 11, (0.03, 0.10, 0.05)); return
    for sx in (-1, 1):
        for sy in (-1, 1):
            ex, ey = TX + sx * w / 2, TY + sy * h / 2; c.move_to(ex - sx * 12, ey); c.line_to(ex, ey); c.line_to(ex, ey - sy * 12); c.stroke()


# ---- frame 0 and the way back to it
def tag(hi=2):
    """frame 0 and the last frame: the same call"""
    return still("T", hi)


def push_cam(u):
    e = u * u * (3 - 2 * u); a, b = CAMS["M"][0], CAMS["T"][0]; z = a[2] * (b[2] / a[2]) ** e; w = (1 / a[2] - 1 / z) / (1 / a[2] - 1 / b[2])
    return a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w, z     # the price goes straight to the middle while it grows


def push(u, hi=2, front=(), n=0):
    """front: Don, sliding out of the way by u 0.4 (step 2); the robot's overlay goes at u 0.6"""
    if u >= 1:
        return tag(hi)
    over = [lambda k_: found(k_), lambda k_: hr_cam(k_, n, push_cam(u), u < 0.3)] if u < 0.6 else []
    return still("M", hi, front=front, over=over, cam=push_cam(u))


def arr(s):
    s.flush(); h, w = s.get_height(), s.get_width(); return np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].copy()


def checks():
    bad = []
    for n, (cam, _) in CAMS.items():
        cut = [q for q in DO.signs_cut(PRE + n) if q not in CROP.get(n, [])]
        if cut:
            bad.append((n, "cuts", cut))
        x0, y0, x1, y1 = view_box(cam); a, b, c, d = SCREEN_BOX; sees = not (c <= x0 or a >= x1 or d <= y0 or b >= y1); whole = a >= x0 and c <= x1 and b >= y0 and d <= y1
        if (n == "D" and not whole) or (n != "D" and sees):  # the screen is on the wall in D only: nobody else may look at its place
            bad.append((n, "the screen's place is in the frame" if n != "D" else "the screen is cut"))
    return bad


if __name__ == "__main__":
    import cv2
    import dh_film_v11 as fv
    fv.setup(); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    keep = CAMS["I"]; CAMS["I"] = ((196, 300, 2.10), ""); assert any(b[0] == "I" for b in checks()), "the plant passed"; CAMS["I"] = keep
    keep = DO.CAMS["l2_K"]; DO.CAMS["l2_K"] = ((410, 446, 1.95), ""); assert any(b[0] == "K" for b in checks()), "the plant passed"; DO.CAMS["l2_K"] = keep
    print("planted faults caught; faults:", checks())
    for n in CAMS:
        cv2.imwrite("%s/%s.png" % (out, n), arr(still(n)))
    cv2.imwrite(out + "/H_shut.png", arr(still("H", door=0.0))); cv2.imwrite(out + "/D_green.png", arr(still("D", green=True)))
    N = 10; P = [arr(push(i / (N - 1.0))) for i in range(N)]; [cv2.imwrite("%s/push%02d.png" % (out, i), p) for i, p in enumerate(P)]
    print("the last push drawing against frame 0: %d pixels differ" % int((P[-1] != arr(tag())).any(2).sum()), "| the one before it: %d" % int((P[-2] != P[-1]).any(2).sum()))
