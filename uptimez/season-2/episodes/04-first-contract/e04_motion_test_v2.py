"""E04 twist motion test v2 (Tomas 21 Dec: "darom" on the v1 cold test, three viewers, 4/5, "he saw it" only implied).
v2 fixes, one per shared fault:
  1 his eyes read RIGHT: at LOOK_GAIN 6.5 the pupil (r 4.3) left the white (r 10) and merged with the outline, so the
    white's big side looked like the gaze. v2: travel 3.2, a 1.5-unit band of white kept between pupil and outline;
    TO drops the pupil inside the white (no touching the lid) and lowers the lid a touch.
  2 the drop came from nowhere: the flick now starts with the spoon in the cup, a crown of drops at the rim for 2
    frames, the drop's first frames hugging the cup (eased start), then the wrist comes up.
  3 the blinds' lines beat his eyes: camera C closer (z 12), only the bar's lower edge at the frame top.
  4 the red thing in his hand (his canon ring): out of the frame (hands at y 281). ("back" spreads the arms: not used.)
  5 a cut-out: he breathes (0.6-unit rise, 1.6 s) in both shots.
  set cheat, flagged: Pam's monitor is left out of the close-up only (it sat at the frame's bottom).
v1's notes follow.
E04 twist motion test v1 (Tomas 21 Dec: "taip": commit, then cut the E04 motion test at feed size).
Silent, 30 fps, two shots (D51):
  shot 1 the hall (e04_twist_proof_v1's camera; Father behind the glass on the lowered mark, head 238): Sofía aims
         the spoon in her cup, flicks; a coffee drop leaves the cup's rim at the flick, arcs over the files and
         splashes on the floor (solid, bigger, no dashed line: the cold test's "pasted drop"); she smiles.
  shot 2 Father's single close-up through the glass (eyes plan §8: camera C 15 % closer, eyes variant b): ON (her)
         -> TO (the splash, down left; the lids a touch lower) -> BACK (her), saccades of 2 frames, no blink, the
         face otherwise unchanged (D66).
Writes <out>/e04_motion_v2.mp4 (1080x1920), a 270 px copy, and 4 fps / 8 fps contact sheets with neutral names.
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
CAM_C = (700, 235, 12.0)                            # bottom 275: the hands (281) and the ring out; top 195: only the bar's edge
BREATH = (0.6, 1.6)                                 # rise in units, period in s
GAIN_V2 = 3.2

# --- shot 1 timeline (frames) ---
AIM, FLICK, FLY, SMILE_HOLD = 24, 2, 14, 30        # aim, the wrist turns, the drop flies, she smiles
DROP_FROM = (P.CUP[0] - 4, P.CUP[1] - 20)          # the cup's rim
DROP_TO = (497, 454)                               # the floor, left of the shredder


def crown(k):
    """the flick's first frames: drops jump from the cup's rim."""
    x, y = P.CUP[0], P.CUP[1] - 21
    for dx, dy, r in ((-7, -7, 2.6), (-2, -11, 3.0), (5, -8, 2.4), (-11, -3, 2.0)):
        ellipse(k, x + dx, y + dy, r, r * 1.2, (0.33, 0.20, 0.10), 9020 + dx, shadow=False, lw=1.0)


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


FRAME = [0]


def _breath():
    return BREATH[0] * math.sin(2 * math.pi * FRAME[0] / (FPS * BREATH[1]))


def hall(beat, u):
    P.FATHER = (700, HEAD - _breath(), 0.28)
    P.drop = lambda k, _u, d=drop_at(u): d(k)
    b = dict(beat); b["drop"] = (u if u is not None else None)
    if u is None:
        b["drop"] = None
    surf = P.render(P.CAM1, b)
    return np.ndarray((P.H, P.W, 4), np.uint8, surf.get_data())[..., :3].copy()


def shot1():
    frames = []
    a0 = None
    aim, flick, smile = P.BEATS["1a"], dict(P.BEATS["1b"]), P.BEATS["1c"]
    for i in range(AIM - 1):
        FRAME[0] = i; frames.append(hall(aim, None))
    keep = P.drop
    P.render_extra = crown
    for i in range(2):                                          # the crown at the rim, the spoon still in the cup
        FRAME[0] = AIM + i
        P.drop = lambda k, _u: crown(k)
        b = dict(aim, drop=0.01)
        surf = P.render(P.CAM1, b)
        frames.append(np.ndarray((P.H, P.W, 4), np.uint8, surf.get_data())[..., :3].copy())
    mid = dict(aim, arm=tuple((a + b) / 2 for a, b in zip(aim["arm"], flick["arm"])), pinch="hold")
    FRAME[0] = AIM + 2; frames.append(hall(mid, 0.03))
    for i in range(FLY):
        FRAME[0] = AIM + 3 + i
        t = (i + 1) / float(FLY + 1)
        frames.append(hall(flick if i < FLY // 2 else smile, t ** 1.5))           # eased: the first frames by the cup
    for i in range(SMILE_HOLD):
        FRAME[0] = AIM + 3 + FLY + i; frames.append(hall(smile, 1.0))
    return frames


# --- shot 2: the eye path ---
LOOKS = {"ON": (-1.0, -0.2), "TO": (-0.8, 0.45), "BACK": (-1.0, -0.2)}   # x 3.2 / y 3 units: inside the white
PATH = [("ON", 18), ("ON>TO", 2), ("TO", 22), ("TO>BACK", 2), ("BACK", 36)]


def father_close_v2(look, lid, rise):
    import bp_set as bs, pt_room as R, dh_cast as dc, da_s8 as S8
    def inside(k):
        gx, gy, gw, gh = bs.OFFICE_GLASS
        k.c.set_source_rgb(*[v * 0.70 for v in bs.WALL]); k.c.rectangle(gx, gy, gw, gh); k.c.fill()
        S8.chair(k, *EY.THRONE, "D")
        keep = dc.LOOK_GAIN[0], dc.FATHER_LID[0]
        dc.LOOK_GAIN[0], dc.FATHER_LID[0] = GAIN_V2, lid
        try:
            dc.father(k, 700, HEAD + 302 * 0.28 - rise, 0.28, "stand", "hard", look)
        finally:
            dc.LOOK_GAIN[0], dc.FATHER_LID[0] = keep
    keepb = (bs.BLINDS[0], bs.INSIDE[0]); keepd = R.desk_things
    bs.BLINDS[0], bs.INSIDE[0] = "raised", inside
    R.desk_things = lambda k: None                          # flagged set cheat: the monitor, close-up only
    try:
        import cairo
        from kit import Ctx
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        c = cairo.Context(surf); k = Ctx(c, 0)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.save(); c.scale(2, 2); R.view(c, *CAM_C); R.room(k, chairs=(False, False)); c.restore()
    finally:
        bs.BLINDS[0], bs.INSIDE[0] = keepb; R.desk_things = keepd
    return np.ndarray((1920, 1080, 4), np.uint8, surf.get_data())[..., :3].copy()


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
        rise = round(_breath(), 1)
        key = (round(look[0], 3), round(look[1], 3), lid, rise)
        if key not in cache:
            cache[key] = father_close_v2(look, lid, rise)
        FRAME[0] += 1
        return cache[key]
    FRAME[0] = 0
    for name, n in PATH:
        if ">" in name:
            a, b = name.split(">")
            for i in range(n):
                t = (i + 1) / float(n + 1)
                look = tuple(p + (q - p) * t for p, q in zip(LOOKS[a], LOOKS[b]))
                frames.append(get(look, 6.5))
        else:
            frames += [get(LOOKS[name], 7.6 if name == "TO" else 6.5) for _ in range(n)]
    return frames


def main():
    os.makedirs(OUT, exist_ok=True)
    frames = shot1() + shot2()
    raw = os.path.join(OUT, "e04_motion_v2.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          raw], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", "scale=270:480", "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "20", os.path.join(OUT, "e04_motion_v2_270.mp4")], check=True)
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
