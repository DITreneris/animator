"""The Double Agent 15a 3.3 (30 Dec, Tomas: "PAM pagrobimas turi ivykti"): the Client's hand takes PAM herself, not her mug.
The hold is the library's own cell for this job, D15 (client_library_D_basic.png): his fist round an upright bar. The bar is
her upper arm; its near edge is the line at x 895, his fingers and thumb over its front.  build: python3 da_grab15.py <uptimez>
Tomas animated two pictures of it on green (uptimez gag library, `pam_snatch`: first.png, grabbed.png); da_snatch15 plays his clip."""
import math
import os

import da_canon_mug as M

N = "cgrab"
PTS = [(873.8, 1139.5), (875, 1137.5), (875, 1131), (876.8, 1126), (880, 1121), (884, 1117.4), (889, 1115.2), (893, 1115), (897, 1116), (901, 1118.2),
       (906, 1116), (912, 1115.2), (917, 1115.7), (921, 1118), (923.8, 1122), (924.5, 1126), (923.4, 1130), (925, 1134), (925.6, 1138), (924.2, 1142.2),
       (925.6, 1146), (924.6, 1150), (923.7, 1152), (924.6, 1156), (923.6, 1161), (920.5, 1165), (915, 1167), (908, 1167.3), (902, 1166), (897.6, 1162.8),
       (896.6, 1168), (890, 1168.2), (886, 1167), (882.2, 1169.3), (878.6, 1163), (875.4, 1155), (873.8, 1147)]
W0 = (877.4, 1153.6)
M.CELLS[N] = M._c(S=W0, sd=W0, E=(W0[0] - 50, W0[1] + 15), w0=W0, ang=-17.0, wide=28.5, unit=PTS)
BAR = (895.5, 1141)                                          # where the edge of what he holds runs, between thumb and fingers


def build(lib):
    import json
    keep = dict(M.CELLS); f = os.path.join(M.OUT, "mug_bank.json"); old = json.load(open(f))
    M.CELLS.clear(); M.CELLS[N] = keep[N]
    try:
        M.build(os.path.join(lib, "the-blueprint", "rough_work", "pic_hands"))
        new = json.load(open(f))
    finally:
        M.CELLS.clear(); M.CELLS.update(keep)
    old.update(new); json.dump(old, open(f, "w"))


def grab(k, at, ang, z, skin):
    """his fist on something upright: `at` on its near edge, his forearm along `ang` (180: from screen right), z units a sheet px"""
    e = M.CELLS[N]; c = k.c; a = math.radians(ang); fl = math.cos(a) < 0; q = -1 if fl else 1
    d = (BAR[0] - W0[0], BAR[1] - W0[1]); b = math.atan2(math.sin(a), math.cos(a) * q); r = b - math.radians(e["ang"])
    o = (d[0] * math.cos(r) - d[1] * math.sin(r), d[0] * math.sin(r) + d[1] * math.cos(r))
    c.save(); c.translate(*at); c.scale(z, z); c.translate(-o[0] * q, -o[1])
    w = c.user_to_device(0, 0)
    M.bent(k, N, fl, 0, 0, skin, skin, W=(0.001, 0), E=(-300 * math.cos(b), -300 * math.sin(b)), ); c.restore()
    return c.device_to_user(*w)


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
