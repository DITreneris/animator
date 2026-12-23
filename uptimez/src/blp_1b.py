"""Blooper 1b, the whole 8.37 s loop (1080p, silent; blp_music.py for the bed). Hall -> cut -> Father's window; back with Pam pushing; the stop, the line; off left.
python3 blp_1b.py <canon> <takeA.mp4> <takeB.mp4 | -> <out> [still times]     (-: take B stood in for by the code drawing)"""
import sys
CAN, A, BB, DST, STILLS = *sys.argv[1:5], [float(v) for v in sys.argv[5:]]
sys.argv = [sys.argv[0], CAN]
import blp_two as W, blp_take as K, blp_board as B, dh_cast, cv2, subprocess, numpy as np
K.load("A", A)
if BB != "-": K.load("B", BB, 0, 97)                                 # whole: it starts and ends standing
FPS, CUT, END = 30, 1.4, 251 / 30                                          # v2 (22 Dec, Tomas: "didinam tempa truputi"): 10.0 -> 8.5 s
BLINK, RATE = 2.80, 1.12
BACK, STOP, SAY, HUSH, GO, DASH = 3.0, 4.1, 4.25, 6.05, 6.75, 7.52   # v5: they don't listen: off left, then back across
import soundfile as sf
VO, VSR = sf.read("blp_voices/father_A.wav")
ENV = np.array([np.sqrt(np.mean(VO[int(i / FPS * VSR):int((i + 1) / FPS * VSR)] ** 2)) for i in range(int(len(VO) / VSR * FPS))]); ENV /= ENV.max()
             # they come back, stand, his line, silence, they roll off
LINE = "Take it to repair."
NOW, CLK, BUMP = [0.0], [0.0], [0.0]
HITS = (.42, 1.02)                                                 # the hall: the casters hop over a slat
ride0, back0 = B.ride, B.ride_back
B.ride = lambda k, x, feet, s=.60, side=-1, look=(1, 0): K.draw(k, "A", x, feet, s, (NOW[0] * RATE if NOW[0] < DASH else 1.36 + (NOW[0] - DASH) * .9), bump=BUMP[0])
if BB != "-": B.ride_back = lambda k, x, feet, s=.60, look=(-1, 0): K.draw(k, "B", x, feet, s, CLK[0], still=STOP <= NOW[0] < GO)
fa0 = W.father; LID, FACE = [6.5], ["hard"]


def father(k, look, face="hard"):
    f = dh_cast.father
    def lidded(*a, **kw):
        dh_cast.FATHER_LID[0] = LID[0]; kw["face"] = FACE[0]; return f(*a, **kw)
    dh_cast.father = lidded
    try: return fa0(k, look, face)
    finally: dh_cast.father = f


W.father = father
HALL = (292, 70, 573)                                              # feet at y ~1440 of 1920: clear of the TikTok / Shorts captions zone
ease = lambda u: u * u * (3 - 2 * u)


def frame(t):
    NOW[0] = t; FACE[0] = "hard"
    W.DRIFT[0] = t / END; K.LOOK[0] = 0.0; BUMP[0] = 0.0
    if t < CUT:
        BUMP[0] = max([5.5 * np.sin(np.pi * (t - h) / .16) for h in HITS if 0 < t - h < .16] + [0])
        return W.full(406 + 142 * t, HALL, tilt=4.0)                              # dutch, falling to the right: the chaos rolls downhill
    say = None
    if t < BACK:
        px, back = 236 + 268 * (t - CUT), False
    else:
        back = True
        if t < STOP: u = (t - BACK) / (STOP - BACK); px = 660 - 392 * (1 - (1 - u) ** 1.7)
        elif t < GO: px = 268
        elif t < DASH: u = t - GO; px = 268 - 560 * u ** 1.35 / (DASH - GO) ** .35
        else: back = False; px = -95 + 960 * (t - DASH)                                      # the robot pushes again: straight into frame 0
    ex = round(float(np.clip((px - 285) / 150, -1, 1)) * 4) / 4; ey = -.8
    if t < BACK and t > BLINK - .1: ex, ey = 0.0, -.1
    if back and STOP + .15 <= t < GO + .12: ex, ey = 0.0, .2                              # to us, for the line
    b = t - BLINK; LID[0] = 6.5 if b < 0 or b > .5 else (13 if b < .08 or b > .40 else 20.5)
    if SAY <= t < HUSH:
        say = LINE; FACE[0] = "talk" if (i := round((t - SAY) * FPS)) < len(ENV) and ENV[max(i, 0)] > .30 else "hard"
    if HUSH + .05 <= t < GO: K.LOOK[0] = float(np.clip((t - HUSH - .05) / .07, 0, 1))         # they look at each other, then go
    K.SWING[0] = -9.0 * np.exp(-1.9 * (t - STOP)) * np.sin(2 * np.pi * 1.45 * (t - STOP)) if STOP <= t < GO else 0.0        # the tag swings out
    K.LID[0] = SAY + 1.05 <= t < SAY + 1.19
    CLK[0] = (min(96, 90 - (STOP - t) * 24 * RATE) if t < GO else (t - GO) * 24 * RATE) / 24 + .001   # its last steps end on the stop; its first ones start the roll-off
    return W.film_window(px, (ex, ey), back=back, say=say)


if __name__ == "__main__":
    if STILLS:
        cv2.imwrite(DST, np.hstack([cv2.resize(frame(t), (360, 640), interpolation=cv2.INTER_AREA) for t in STILLS])); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
    for i in range(round(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
