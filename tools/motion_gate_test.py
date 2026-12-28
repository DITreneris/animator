#!/usr/bin/env python3
"""The motion gate on planted films: a picture that stands, one that only sways, one that snaps from pose to pose must FAIL M4; a figure that walks must pass.   python3 tools/motion_gate_test.py"""
import math, os, subprocess, sys, tempfile
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion_gate as G
W, H, N = 540, 960, 75


def film(path, at):
    rng = np.random.default_rng(3); bg = np.full((H, W, 3), (96, 70, 52), np.uint8)
    for _ in range(60): x, y = int(rng.integers(0, W)), int(rng.integers(0, H)); cv2.rectangle(bg, (x, y), (x + int(rng.integers(20, 90)), y + int(rng.integers(20, 90))), tuple(int(v) for v in rng.integers(40, 170, 3)), -1)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(N):
        a = bg.copy(); x, y = (int(v) for v in at(i)); cv2.ellipse(a, (x, y), (70, 110), 0, 0, 360, (60, 120, 220), -1); cv2.circle(a, (x, y - 150), 55, (150, 190, 235), -1); cv2.circle(a, (x - 18, y - 160), 8, (20, 20, 20), -1); p.stdin.write(a.tobytes())
    p.stdin.close(); p.wait()


CASES = {"stands": (False, lambda i: (270, 600)), "sways": (False, lambda i: (270 + 4 * math.sin(i / 6), 600 + 2 * math.sin(i / 9))), "snaps": (False, lambda i: (200 if i < 40 else 330, 600)),
         "walks": (True, lambda i: (120 + 300 * min(1, max(0, (i - 15) / 40)), 600 - 20 * abs(math.sin(i / 4))))}
if __name__ == "__main__":
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for n, (want, at) in CASES.items(): f = os.path.join(d, n + ".mp4"); film(f, at); got = G.acting_report(G.acting(f)); bad += got != want; print("TEST %-7s %s\n" % (n, "ok" if got == want else "WRONG"))
    print("SELF-TEST:", "FAIL" if bad else "PASS"); sys.exit(bad > 0)
