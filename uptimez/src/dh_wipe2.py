"""DADDY'S HOME loop 2, step 7b: Mom wipes the throne (Runway take rw_wipe2_v1, 160 credits). The take's colours brought back to our drawing, one slow push in over the whole shot.
  python3 dh_wipe2.py TAKE WORK_FRAME OUT.mp4"""
import subprocess
import sys

import cv2
import numpy as np

END = (100.0, 0.0, 1.32)      # the last framing: left, top (px of 1080), zoom: both faces, the cloth, the price and the crown whole


def take(path, work):
    v = cv2.VideoCapture(path); F = []
    while True:
        ok, f = v.read()
        if not ok:
            break
        F.append(f)
    a = cv2.GaussianBlur(F[0], (0, 0), 2)[::6, ::6].reshape(-1, 3).astype(np.float64); b = cv2.GaussianBlur(work, (0, 0), 2)[::6, ::6].reshape(-1, 3).astype(np.float64)
    M = np.linalg.lstsq(np.c_[a, np.ones(len(a))], b, rcond=None)[0].T       # 3x4: the take's first frame to our drawing
    return [cv2.transform(f, M) for f in F]


def push(f, u):
    """u 0..1, eased only a little at both ends: it never stops, never jerks"""
    e = u + (u * u * (3 - 2 * u) - u) * 0.6; z = 1 + (END[2] - 1) * e; x, y = END[0] * e, END[1] * e
    return cv2.warpAffine(f, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


if __name__ == "__main__":
    w = cv2.imread(sys.argv[2]); F = take(sys.argv[1], w); print("colour left", np.abs(F[0].reshape(-1, 3).mean(0) - w.reshape(-1, 3).mean(0)).round(2)); N = int(len(F) / 24 * 30)
    p = subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 16 -movflags +faststart".split() + [sys.argv[3]], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(cv2.cvtColor(push(F[min(len(F) - 1, int(i * 24 / 30))], i / (N - 1)), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); sys.exit(p.wait())
