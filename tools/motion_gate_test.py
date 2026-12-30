#!/usr/bin/env python3
"""The motion gate on planted films: a picture that stands, one that only sways, one that snaps from pose to pose must FAIL M4, one that code bends must FAIL M5; a figure that walks and one that leans over with a waving arm must pass.   python3 tools/motion_gate_test.py"""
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


def paper(path, at):
    """a figure with a pattern on it, cut from paper; at(i, figure, arm) -> the drawing on frame i"""
    rng = np.random.default_rng(5); bg = np.full((H, W, 3), (170, 190, 205), np.uint8); f = np.zeros((H, W, 4), np.uint8); arm = f.copy()
    cv2.ellipse(f, (270, 640), (85, 150), 0, 0, 360, (90, 110, 40, 255), -1); cv2.circle(f, (270, 440), 75, (150, 190, 235, 255), -1); cv2.rectangle(f, (225, 760), (315, 880), (40, 35, 35, 255), -1); cv2.ellipse(arm, (380, 560), (90, 22), -20, 0, 360, (120, 80, 200, 255), -1)
    for _ in range(170):
        for q in (f, arm):
            x, y = int(rng.integers(150, 480)), int(rng.integers(365, 880))
            if q[y, x, 3]: cv2.circle(q, (x, y), int(rng.integers(3, 8)), tuple(int(v) for v in rng.integers(0, 255, 3)) + (255,), -1)
    for _ in range(60): x, y = int(rng.integers(0, W)), int(rng.integers(0, H)); cv2.rectangle(bg, (x, y), (x + 40, y + 40), tuple(int(v) for v in rng.integers(90, 200, 3)), 2)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(N):
        a = bg.copy()
        for l in at(i, f, arm): a = np.where(l[..., 3:] > 127, l[..., :3], a)
        p.stdin.write(a.astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()


def bends(i, f, arm):                                          # the feet stay, the head goes: one smooth curve
    X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); u = np.clip((880 - Y) / 515, 0, 1); return [cv2.remap(f, X - 26 * math.sin(i / 5) * u ** 1.3, Y, cv2.INTER_LINEAR)]


def gestures(i, f, arm):                                       # the arm swings from the shoulder, the head tilts on the neck, the body stays
    t = lambda q, c, d: cv2.warpAffine(q, cv2.getRotationMatrix2D(c, d, 1), (W, H)); head = f.copy(); head[505:] = 0; body = f.copy(); body[:505] = 0; return [body, t(head, (270, 510), 10 * math.sin(i / 7)), t(arm, (310, 580), 38 * math.sin(i / 6))]


CASES = {"stands": (False, lambda i: (270, 600)), "sways": (False, lambda i: (270 + 4 * math.sin(i / 6), 600 + 2 * math.sin(i / 9))), "snaps": (False, lambda i: (200 if i < 40 else 330, 600)),
         "walks": (True, lambda i: (120 + 300 * min(1, max(0, (i - 15) / 40)), 600 - 20 * abs(math.sin(i / 4))))}
if __name__ == "__main__":
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for n, (want, at) in list(CASES.items()) + [("bends", (False, bends)), ("gestures", (True, gestures))]: f = os.path.join(d, n + ".mp4"); (film if n in CASES else paper)(f, at); got = G.acting_report(G.acting(f)); bad += got != want; print("TEST %-8s %s\n" % (n, "ok" if got == want else "WRONG"))
    print("SELF-TEST:", "FAIL" if bad else "PASS"); sys.exit(bad > 0)
