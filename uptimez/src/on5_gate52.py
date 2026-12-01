"""Office Noir 5: the 5.2 v5 visibility gate (two outside reviews, 30 Nov: "her hands hide the parts that must read").

VISIBLE: each part of the bottle the beat needs (the skull, the neck, one shoulder, the lip) is drawn twice, with her
hand on top and without it (on5_board_b05.NO_REGRIP); the share of the part's disc the hand changes must stay under
the limit. It reads rendered pixels, not the numbers the hand was placed from. The plant (the fist up on the label,
GY52 = 14) must fail.

  python3 on5_gate52.py
"""
import sys
import numpy as np
from PIL import Image
import on5_board_b05 as b

CAM = (246, 668, 2.25)
LIMIT = {"skull": 0.25, "neck": 0.10, "shoulder": 0.30, "lip": 0.10}
NEED = {"a": ("skull", "neck", "shoulder"), "b": ("skull", "neck", "lip"), "c": ("skull", "neck", "lip")}


def px(wx, wy, scale=2):
    return ((wx - CAM[0]) * CAM[2] + 270) * scale, ((wy - CAM[1]) * CAM[2] + 480) * scale


def run(v=5):
    faults = []
    for beat in "abc":
        b.KEY52[:] = []; b.NO_REGRIP[0] = False
        b.shot52(beat, "/tmp/_g52_on.png", 2, v)
        keys = list(b.KEY52); b.NO_REGRIP[0] = True
        try:
            b.shot52(beat, "/tmp/_g52_off.png", 2, v)
        finally:
            b.NO_REGRIP[0] = False
        on = np.asarray(Image.open("/tmp/_g52_on.png").convert("L"), int); off = np.asarray(Image.open("/tmp/_g52_off.png").convert("L"), int)
        yy, xx = np.mgrid[0:on.shape[0], 0:on.shape[1]]
        for (bt, name, wx, wy, r) in keys:
            if name not in NEED[beat]:
                continue
            cx, cy = px(wx, wy); rr = r * CAM[2] * 2
            disc = (xx - cx) ** 2 + (yy - cy) ** 2 <= rr * rr
            cov = float((np.abs(on - off)[disc] > 12).mean())
            ok = cov <= LIMIT[name]
            print("  5.2%s %-8s covered %4.0f %%  (limit %2.0f %%)  %s" % (beat, name, cov * 100, LIMIT[name] * 100, "ok" if ok else "FAULT"))
            if not ok:
                faults.append((beat, name, cov))
    return faults


if __name__ == "__main__":
    f = run()
    b.GY52[0] = 14.0
    print("plant: the fist up on the label")
    try:
        p = run()
    finally:
        b.GY52[0] = 0.0
    print("VISIBLE:", "PASS" if not f else "FAIL %s" % f, "| plant", "fails (as it must)" if p else "PASSES: the gate is blind")
    sys.exit(1 if (f or not p) else 0)
