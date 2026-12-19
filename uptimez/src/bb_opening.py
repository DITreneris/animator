"""THE BIG BANG (episode 17): the opening alone, scene by scene (Tomas 19 Dec: "dirbam tik su pirmais kadrais, nerenderink
visko iš karto, darom scena po scenos; sutvarkyk dinamiką pirmų kadrų, greitį").

The opening is two Runway takes (runway/takes/): the light (key_0_light -> key_1_start) and the drop and the stamp
(key_1_start -> key_3_out). Each take is cut into pieces and each piece gets its own speed; the pieces play back to back,
then "I will kill him." starts. Only this preview is built (540 wide), never the whole board.

  python3 bb_opening.py   ->  ../the-big-bang/opening/bb_opening_vN.mp4 (+ a frame strip)
"""
import os
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
TAKES = os.path.join(EP, "runway", "takes")
OUT = os.path.join(EP, "opening")
V = 2
FPS, SR = 30, 48000

LIGHT = os.path.join(TAKES, "rw_light_v1_seedance_4s_lips.mp4")   # v2: his mouth moved up to the cigar (bb_lips.py)
DROP = os.path.join(TAKES, "rw_v3_seedance_8s_lips.mp4")
# (take, in, out, speed): the slow parts sped up, the gag (the stamps) at its own speed
PIECES = [
    (LIGHT, 0.00, 2.00, 1.8),     # the light and the puff: 2.0 s -> 1.1 s
    (LIGHT, 2.00, 2.40, 1.3),     # the bill lowered
    (DROP, 1.10, 2.30, 1.2),      # let go, it falls on the shoe
    (DROP, 2.30, 4.60, 2.0),      # the flame on the shoe (he does not look): 2.3 s -> 1.15 s
    (DROP, 4.60, 6.00, 1.0),      # the two stamps, real time
    (DROP, 6.00, 6.60, 1.0),      # the puff
]
STAMP_PIECE = 4                    # the crackle stops where this piece starts (+ the first stamp's offset in it)
STAMP_IN = 0.15


def build():
    os.makedirs(OUT, exist_ok=True)
    work = os.path.join(OUT, "_work"); os.makedirs(work, exist_ok=True)
    parts, t, stamp_at = [], 0.0, None
    for i, (take, a, b, sp) in enumerate(PIECES):
        if i == STAMP_PIECE:
            stamp_at = t + STAMP_IN / sp
        p = os.path.join(work, "p%02d.mp4" % i)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", take,
                        "-vf", "setpts=PTS/%g,fps=%d,scale=540:960" % (sp, FPS), "-an", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "16", p], check=True)
        parts.append(p); t += (b - a) / sp
    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        f.writelines("file '%s'\n" % p for p in parts)
    silent = os.path.join(work, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent],
                   check=True)
    total = t + 1.0                                          # a second of hold for the line's start
    rng = np.random.default_rng(5)                           # the paper's crackle (as the board's), cut dead at the stamp
    mix = np.zeros(int(total * SR), np.float32)
    nc = int(stamp_at * SR)
    crack = np.zeros(nc)
    for i in rng.integers(0, nc - 200, int(nc / SR * 55)):
        k = rng.integers(40, 160); crack[i:i + k] += rng.normal(0, 1, k) * np.exp(-np.arange(k) / (k / 4)) * rng.uniform(0.2, 1)
    crack += np.convolve(rng.normal(0, 0.06, nc), np.ones(30) / 30, "same")
    mix[:nc] += (crack * 0.45).astype(np.float32)
    wav = os.path.join(work, "a.wav"); sf.write(wav, mix, SR)
    out = os.path.join(OUT, "bb_opening_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-vf", "tpad=stop_mode=clone:stop_duration=1",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "160k", "-shortest", out],
                   check=True)
    strip = os.path.join(OUT, "bb_opening_v%d_strip.png" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-vf", "fps=4,scale=135:240,tile=%dx1" % int(total * 4 + 1),
                    "-frames:v", "1", strip], check=True)
    print("wrote %s | %.2f s, the first stamp at %.2f s" % (out, total, stamp_at))


if __name__ == "__main__":
    build()
