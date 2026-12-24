"""1b motion test, first part (take A only): the hall 0-1.8 s, the cut, the ride behind Father, his eyes, the empty window, his blink.
python3 blp_1b_test.py <canon> <takeA.mp4> <out.mp4> [still times]"""
import sys
CAN, MP4, DST, STILLS = sys.argv[1], sys.argv[2], sys.argv[3], [float(v) for v in sys.argv[4:]]
sys.argv = [sys.argv[0], CAN]
import blp_two as W, blp_take as K, blp_board as B, dh_cast, cv2, subprocess, numpy as np
K.load("A", MP4)
CUT, END, FPS = 1.8, 5.4, 30
ride0 = B.ride; NOW = [0.0]
B.ride = lambda k, x, feet, s=.60, side=-1, look=(1, 0): K.draw(k, "A", x, feet, s, NOW[0])
fa0 = W.father; LID = [6.5]


def father(k, look, face="hard"):
    f = dh_cast.father
    def lidded(*a, **kw):
        dh_cast.FATHER_LID[0] = LID[0]; return f(*a, **kw)
    dh_cast.father = lidded
    try: return fa0(k, look, face)
    finally: dh_cast.father = f


W.father = father


def frame(t):
    NOW[0] = t
    if t < CUT: return W.full(400 + 97 * t, (298, 62, 470))
    u = t - CUT; px = 62 + 215 * u
    ex = float(np.clip((px - 285) / 150, -1, 1)); ex = round(ex * 4) / 4                   # the eyes go in small steps, not a glide
    if px > 640: ex = 1.0 if px < 700 else 0.0
    b = t - 4.75; LID[0] = 6.5 if b < 0 or b > .5 else (13 if b < .08 or b > .40 else 20.5)
    return W.film_window(px, (ex, -.8 if px < 700 else -.1))


if STILLS:
    cv2.imwrite(DST, np.hstack([cv2.resize(frame(t), (432, 768), interpolation=cv2.INTER_AREA) for t in STILLS])); sys.exit()
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "540x960", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
for i in range(int(END * FPS)): p.stdin.write(cv2.resize(frame(i / FPS), (540, 960), interpolation=cv2.INTER_AREA).tobytes())
p.stdin.close(); p.wait()
