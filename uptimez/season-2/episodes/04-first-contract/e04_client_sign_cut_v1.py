"""E04 7.2: the Client signs, unread (insert, G5). From the reusable Runway take P1 (runway/reusable/sign-and-pen/
p1_take_v1.mp4, 4 s, 24 fps, 720x1280): the stroke runs about 1.45-2.85 s; the shot is that span sped to SHOT seconds,
scaled to 1080x1920, with the contract's words laid on the paper by e04_sign_insert_v1.overlay (no X: the flourish
starts where the X would be). Writes stills, and the clip on --video only (Tomas: video on his word).
  python3 e04_client_sign_cut_v1.py [--video]"""
import os, sys, subprocess
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_sign_insert_v1 as SI

TAKE = os.path.join(HERE, "..", "..", "runway/reusable/sign-and-pen/p1_take_v1.mp4")
IN, OUT_T, SHOT, FPS = 1.45, 2.85, 1.0, 30


def frames():
    cap = cv2.VideoCapture(TAKE); src_fps = cap.get(5)
    n = int(round(SHOT * FPS))
    for i in range(n):
        t = IN + (OUT_T - IN) * i / (n - 1)
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * src_fps)))
        ok, f = cap.read()
        f = cv2.resize(f, (SI.W, SI.H), interpolation=cv2.INTER_LANCZOS4)
        yield SI.nudge(SI.overlay(f, x_mark=False, seal="bagel"))     # the palm off the rail, as 5.1


if __name__ == "__main__":
    out = os.path.join(HERE, "s2-e04")
    fs = list(frames())
    for k in (0, len(fs) // 2, len(fs) - 1):
        cv2.imwrite(os.path.join(out, f"72_sign_f{k:02d}.png"), fs[k])
    if "--video" in sys.argv:
        p = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{SI.W}x{SI.H}", "-r", str(FPS),
                              "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                              os.path.join(out, "72_sign_v1.mp4")], stdin=subprocess.PIPE)
        for f in fs: p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait()
    print("frames", len(fs))
