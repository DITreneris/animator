"""Raises for Everyone v5: the whole film as stills, v4 | v5 side by side (plan step: the whole-film stills sheet before
any render). Each film in its own process (tg_anim5 patches on import). Also the seam: v5's last frame against frame 0.
  python3 tg5_film_sheet.py -> ../raises-for-everyone/regress/tg5_film_v4_v5_full.png"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "raises-for-everyone", "regress")
TIMES = [0.0, 0.13, 0.5, 0.85, 1.2, 1.5, 2.5, 3.2, 5.5, 7.9, 9.2, 10.4, 11.7, 14.5, 17.3, 17.9, 19.5, 21.1, 22.6,
         23.2, 23.6, 24.5, 27.6, 29.4, 30.7, 32.5, 35.6, 36.75, 37.2]


def worker(mod, path):
    sys.path.insert(0, HERE)
    import importlib
    import cairo
    import engine_v
    import kit
    m = importlib.import_module(mod)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, kit.W, kit.H)
    frames = [int(round(t * 30)) for t in TIMES] + [int(round(m.DURATION * 30)) - 1]
    ims = []
    for f in frames:
        engine_v.render(m, f, s)
        s.flush()
        ims.append(np.frombuffer(s.get_data(), np.uint8).reshape(kit.H, kit.W, 4)[:, :, :3].copy())
    np.save(path, np.stack(ims))


def main():
    import cv2
    got = {}
    for mod in ("tg_anim4", "tg_anim5"):
        p = "/tmp/tg5_sheet_%s.npy" % mod
        subprocess.run([sys.executable, __file__, "worker", mod, p], check=True, cwd=HERE)
        got[mod] = np.load(p)
    a, b = got["tg_anim4"], got["tg_anim5"]
    seam = float(np.abs(b[-1].astype(int) - b[0].astype(int)).mean())
    sc = 0.36
    cells = []
    for i, t in enumerate(TIMES + ["last"]):
        pair = []
        for im, tag in ((a[i], "v4"), (b[i], "v5")):
            im = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
            lab = "%s %s" % (tag, ("%.2f" % t) if t != "last" else "last")
            cv2.putText(im, lab, (6, 18), 0, 0.5, (0, 0, 200), 2)
            pair.append(im)
        sep = np.full((pair[0].shape[0], 4, 3), 255, np.uint8)
        cells.append(np.hstack([pair[0], sep, pair[1], np.full((pair[0].shape[0], 16, 3), 255, np.uint8)]))
    per = 4
    rows = []
    for r in range(0, len(cells), per):
        row = cells[r:r + per]
        while len(row) < per:
            row.append(np.full_like(cells[0], 255))
        rows.append(np.hstack(row))
        rows.append(np.full((12, rows[-1].shape[1], 3), 255, np.uint8))
    sheet = np.vstack(rows)
    out = os.path.join(OUT, "tg5_film_v4_v5_full_v3.png")
    cv2.imwrite(out, sheet)
    print(json.dumps({"sheet": out, "seam_last_vs_0_mean_abs": round(seam, 3), "shape": sheet.shape}))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worker":
        worker(sys.argv[2], sys.argv[3])
    else:
        main()
