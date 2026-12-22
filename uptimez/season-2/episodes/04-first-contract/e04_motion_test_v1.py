"""E04 twist motion test v1 (Tomas 21 Dec: "taip": commit, then cut the E04 motion test at feed size).
Silent, 30 fps, two shots (D51):
  shot 1 the hall (e04_twist_proof_v1's camera; Father behind the glass on the lowered mark, head 238): Sofía aims
         the spoon in her cup, flicks; a coffee drop leaves the cup's rim at the flick, arcs over the files and
         splashes on the floor (solid, bigger, no dashed line: the cold test's "pasted drop"); she smiles.
  shot 2 Father's single close-up through the glass (eyes plan §8: camera C 15 % closer, eyes variant b): ON (her)
         -> TO (the splash, down left; the lids a touch lower) -> BACK (her), saccades of 2 frames, no blink, the
         face otherwise unchanged (D66).
Writes <out>/e04_motion_v1.mp4 (1080x1920), a 270 px copy, and 4 fps / 8 fps contact sheets with neutral names.
  python3 e04_motion_test_v1.py <out dir>"""
import math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "split"))
import e04_twist_proof_v1 as P                     # the hall (reads sys.argv[1] as its out dir; unused here)
import eyes_test_v1 as EY
import cv2, numpy as np
from kit import ellipse

FPS = 30
HEAD = 238
P.FATHER = (700, HEAD, 0.28)
for w in EY.WHO.values():
    w["head"] = HEAD
CAM_C = (707, 254, 6.0 * 1.15)

# --- shot 1 timeline (frames) ---
AIM, FLICK, FLY, SMILE_HOLD = 24, 2, 14, 30        # aim, the wrist turns, the drop flies, she smiles
DROP_FROM = (P.CUP[0] - 4, P.CUP[1] - 20)          # the cup's rim
DROP_TO = (497, 454)                               # the floor, left of the shredder


def drop_at(u):
    """u 0..1 along the arc; >= 1: the splash."""
    def draw(k):
        x0, y0 = DROP_FROM; x1, y1 = DROP_TO
        if u < 1.0:
            x = x0 + (x1 - x0) * u
            y = y0 + (y1 - y0) * u - 120 * math.sin(math.pi * u)
            ellipse(k, x, y, 6.5, 8.0, (0.33, 0.20, 0.10), 9001, shadow=False, lw=1.6)
            for i, d in enumerate((0.06, 0.12)):                       # two small trailing drops, the motion
                uu = max(0.0, u - d)
                xx = x0 + (x1 - x0) * uu; yy = y0 + (y1 - y0) * uu - 120 * math.sin(math.pi * uu)
                ellipse(k, xx, yy, 3.2 - i, 3.6 - i, (0.33, 0.20, 0.10), 9003 + i, shadow=False, lw=1.0)
        else:
            ellipse(k, x1, y1, 17, 5.2, (0.33, 0.20, 0.10), 9002, shadow=False, lw=1.6)
            for dx, dy, r in ((-22, -3, 3.0), (20, -5, 2.6), (-9, -9, 2.2)):
                ellipse(k, x1 + dx, y1 + dy, r, r * 0.8, (0.33, 0.20, 0.10), 9010 + dx, shadow=False, lw=1.0)
    return draw


def hall(beat, u):
    P.drop = lambda k, _u, d=drop_at(u): d(k)
    b = dict(beat); b["drop"] = (u if u is not None else None)
    if u is None:
        b["drop"] = None
    surf = P.render(P.CAM1, b)
    return np.ndarray((P.H, P.W, 4), np.uint8, surf.get_data())[..., :3].copy()


def shot1():
    frames = []
    aim, flick, smile = P.BEATS["1a"], dict(P.BEATS["1b"]), P.BEATS["1c"]
    a0 = hall(aim, None)
    frames += [a0] * AIM
    mid = dict(aim, arm=tuple((a + b) / 2 for a, b in zip(aim["arm"], flick["arm"])), pinch="hold")
    frames += [hall(mid, None)] * FLICK
    for i in range(FLY):
        frames.append(hall(flick if i < FLY // 2 else smile, (i + 1) / float(FLY + 1)))
    frames += [hall(smile, 1.0)] * SMILE_HOLD
    return frames


# --- shot 2: the eye path ---
LOOKS = {"ON": (-1.0, 0.35), "TO": (-0.85, 1.05), "BACK": (-1.0, 0.1)}
PATH = [("ON", 18), ("ON>TO", 2), ("TO", 22), ("TO>BACK", 2), ("BACK", 36)]


def father_close(look, lid):
    EY.CAM = CAM_C
    EY.STATES["x"] = look
    keep = EY.dc.FATHER_LID[0]
    old = EY.watcher

    def watcher(k, who, state, var):
        r = old(k, who, state, var)
        return r
    # variant b, with the TO lid a touch lower: set after b's own lid inside watcher via the rig's opt-in
    import dh_cast as dc
    orig_father = dc.father

    def father(*a, **kw):
        dc.FATHER_LID[0] = lid
        return orig_father(*a, **kw)
    dc.father = father
    try:
        im = EY.render("father", "x", "b")
    finally:
        dc.father = orig_father
        dc.FATHER_LID[0] = keep
    return im


def shot2():
    frames, cache = [], {}

    def get(look, lid):
        key = (round(look[0], 3), round(look[1], 3), lid)
        if key not in cache:
            cache[key] = father_close(look, lid)
        return cache[key]
    for name, n in PATH:
        if ">" in name:
            a, b = name.split(">")
            for i in range(n):
                t = (i + 1) / float(n + 1)
                look = tuple(p + (q - p) * t for p, q in zip(LOOKS[a], LOOKS[b]))
                frames.append(get(look, 6.5))
        else:
            frames += [get(LOOKS[name], 7.3 if name == "TO" else 6.5)] * n
    return frames


def main():
    os.makedirs(OUT, exist_ok=True)
    frames = shot1() + shot2()
    raw = os.path.join(OUT, "e04_motion_v1.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          raw], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", "scale=270:480", "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "20", os.path.join(OUT, "e04_motion_v1_270.mp4")], check=True)
    for fps, w, name in ((4, 360, "sheet_4fps.png"), (8, 270, "sheet_8fps.png")):
        step = FPS // fps
        picks = list(range(0, len(frames), step))
        tiles = []
        for n, i in enumerate(picks):
            im = cv2.resize(frames[i], (w, int(w * 16 / 9)), interpolation=cv2.INTER_AREA)
            im = cv2.copyMakeBorder(im, 26, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            cv2.putText(im, "%d  %.2fs" % (n + 1, i / float(FPS)), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1,
                        cv2.LINE_AA)
            tiles.append(im)
        cols = 6
        while len(tiles) % cols:
            tiles.append(np.full_like(tiles[0], 255))
        cv2.imwrite(os.path.join(OUT, name), np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]))
    print("frames", len(frames), "= %.2f s" % (len(frames) / float(FPS)), "shot 2 at", AIM + FLICK + FLY + SMILE_HOLD)


if __name__ == "__main__":
    main()
