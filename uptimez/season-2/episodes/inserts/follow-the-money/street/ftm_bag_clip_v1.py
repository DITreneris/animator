"""The street handover from Tomas's own clips (27 Dec): FTM_Handshake (0-1.4 s, its last two drawings, the hands
leaving, dropped), FTM_Duok_Palauk (Cain "give", the Client "wait"), then FTM_Bag from 2.0 s (the bag comes, Cain
takes it on tiptoe, pulls it behind the poster, the Client waves). Same camera in all three (< 1 px); the first two
are colour-matched to FTM_Bag on the wall. Cain's legs under the poster on every frame (ftm_cain_legs_v1).
Sources in street/bag_clips/ (mp4, not committed: keep them there to rebuild).
frames() -> list of 1080x1920 BGR frames at 30 fps."""
import os, sys, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ftm_cain_legs_v1 as LEGS

W, H, FPS = 1152, 2048, 30
SRC = lambda n: os.path.join(HERE, "bag_clips", n)
HS_KEEP = 14            # handshake drawings kept (10 fps, each held 3 frames)
BAG_FROM = 48           # FTM_Bag source frame (24 fps) where our cut joins it
N_HS, N_DP = HS_KEEP * 3, 48
T_BAG = (N_HS + N_DP) / FPS
GRAB_T = T_BAG + (64 - BAG_FROM) / 24       # Cain's hand closes on the handle (bag frame 64)
PULL_T = T_BAG + (70 - BAG_FROM) / 24       # he starts pulling it behind the poster (bag frame 70)
TICKS = [0.4, 0.7, 0.9]                     # the counter: the clasp, the top and the bottom of the pump (drawings 4, 7, 9)
WALL = (slice(500, 800), slice(800, 1150))


def _read(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)


def frames():
    bag = _read(SRC("FTM_Bag.mp4"))
    hs = _read(SRC("FTM_Handshake.mp4"))
    dp = _read(SRC("FTM_Duok_Palauk.mp4"))
    off = bag[0][WALL].reshape(-1, 3).mean(0) - hs[0][WALL].reshape(-1, 3).mean(0)
    luts = [np.clip(np.arange(256) + o, 0, 255).astype(np.uint8) for o in off]
    cm = lambda f: np.dstack([cv2.LUT(np.ascontiguousarray(f[..., c]), luts[c]) for c in range(3)])
    seq = []
    for f in hs[:HS_KEEP]:
        g = cm(f); seq += [(g, 0)] * 3
    seq += [(cm(f), 0) for f in dp]
    for i in range(round((len(bag) - BAG_FROM) / 24 * FPS)):
        k = min(int(round(BAG_FROM + i / FPS * 24)), len(bag) - 1)
        seq.append((bag[k], k))
    out = []
    for f, n in seq:
        g = LEGS.apply(f, n)
        out.append(cv2.cvtColor(cv2.resize(g, (1080, 1920), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR))
    return out
