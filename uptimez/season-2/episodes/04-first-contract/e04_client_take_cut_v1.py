"""E04 7.1: the Client takes the pen without looking (MCU), from the reusable Runway take P10
(runway/reusable/sign-and-pen, takes.py). Span IN-OUT at real speed, pushed like the still 7.1
(e04_client_mcu_v1: 1.32x about the left edge, y 545) so Don's face is out past the button rail.
Writes three stills, and the clip on --video only (Tomas: video on his word).
  python3 e04_client_take_cut_v1.py [--video]"""
import os, sys, subprocess
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "runway/reusable/sign-and-pen"))
import takes
from e04_client_mcu_v1 import ZOOM, AY, W, H

IN, OUT_T = 0.3, 2.5
M = np.float32([[ZOOM, 0, 0], [0, ZOOM, AY * 2 * (1 - ZOOM)]])


def frames():
    for f in takes.frames("p10", IN, OUT_T):
        yield cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


if __name__ == "__main__":
    out = os.path.join(HERE, "s2-e04")
    fs = list(frames())
    for t in (0.3, 1.2, 1.9, 2.5):
        k = int(round((t - IN) / (OUT_T - IN) * (len(fs) - 1)))
        cv2.imwrite(os.path.join(out, f"71_take_{t:.1f}s.png"), fs[k])
    if "--video" in sys.argv:
        p = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(takes.FPS),
                              "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                              os.path.join(out, "71_take_v1.mp4")], stdin=subprocess.PIPE)
        for f in fs: p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait()
    print("frames", len(fs))
