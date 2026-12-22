"""E16 1080 master check (21 Dec): every 2x frame scaled down (area) against its 540 frame: PSNR per frame, the
worst frames listed, and a fail below FLOOR (a drawing that differs, not antialiasing)."""
import os, sys
import cv2
import numpy as np
from rv_master import DIRS

FLOOR = 28.0


def act(a):
    d1, d2 = DIRS[a], "/tmp/rv_m2_act%d" % a
    fs = sorted(f for f in os.listdir(d1) if f.endswith(".png"))
    assert sorted(f for f in os.listdir(d2) if f.endswith(".png")) == fs, "act %d: frame lists differ" % a
    out = []
    for f in fs:
        x = cv2.imread(os.path.join(d1, f)).astype(np.float32)
        y = cv2.imread(os.path.join(d2, f))
        assert y.shape == (1920, 1080, 3), (a, f, y.shape)
        y = cv2.resize(y, (540, 960), interpolation=cv2.INTER_AREA).astype(np.float32)
        mse = float(((x - y) ** 2).mean())
        out.append((10 * np.log10(255 ** 2 / max(mse, 1e-9)), f))
    return out


if __name__ == "__main__":
    bad = 0
    for a in [int(v) for v in sys.argv[1:]] or range(1, 8):
        r = act(a)
        ps = [p for p, _ in r]
        worst = sorted(r)[:3]
        low = [f for p, f in r if p < FLOOR]
        bad += len(low)
        print("act %d: %d frames, PSNR min %.1f median %.1f | worst %s%s" % (
            a, len(r), min(ps), float(np.median(ps)), ", ".join("%s %.1f" % (f, p) for p, f in worst),
            " | FAIL %d below %.0f" % (len(low), FLOOR) if low else ""))
    sys.exit(1 if bad else 0)
