"""Follow the Money: the Client's two walks rebuilt on the reusable Runway walk cycles (running-gags/client_walks,
25 Dec). Opt-in from ftm_insert_v2 with FTM_WALK_V2=1; ftm_walkers_v1 stays as it was.

  hall: on the clean hall plate (hall_0, Mom shouting RECORD!, no Client) he comes in from the right and walks
        LEFT, toward the glass door, behind the robot (side cycle, mirrored; Tomas 25 Dec: he went the wrong way,
        away from the door; left also matches the street, where he goes on to the left). The robot is laid back over him from its own mask (hall/ftm_robot_mask_v1.png,
        grabcut on hall_0, floor and wall taken out), so nothing of him passes in front of it. Closes the OPEN
        hall walker (the old still had the robot cut into his leg).
  street: on the clean street plate he walks from the right, away from us, up-left to the Vote for Cain poster
        (back_diag cycle; bag in his right hand as in 06b), slightly smaller as he goes, and lands where 06b has him.
"""
import os, sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "running-gags"))
import client_walks as CW   # noqa: E402

P = lambda f: os.path.join(HERE, f)
FPS = 30

# foot = ground point between the shoes (1080x1920), height = head top to sole in px
WALK = {
    "hall/hall_1_client_leaves_picked.png": dict(        # 25 Dec v2: away from us, diagonally to the glass door
        plate="hall/hall_0_mom_record_picked.png", clip="back_diag", mirror=False,   # (the street's own walk: they join)
        start=(1010, 1650), end=(430, 1475), height=640, height_end=500, phase=20,
        over=["hall/ftm_robot_mask_v1.png", "hall/ftm_mom_mask_v2.png"]),   # 27 Dec: v2 is Mom alone (v1 held half the plant: he walked through it)
    "work/04_walk_picked.jpg": dict(                      # 25 Dec: Cain off to the kiosk with the bag (his Runway walk)
        plate="work/02_plate.png", clip="cain_back_diag", mirror=False,
        start=(500, 1565), end=(720, 1480), height=800, height_end=730, phase=0),
    "work/06a_client_walk_picked.png": dict(
        plate="work/02_plate.png", clip="back_diag", mirror=False,
        start=(640, 1470), end=(370, 1400), height=580, height_end=515, phase=0),
}


def footfalls(still_f, n):
    """Times (s) in the shot where a shoe lands: the lowest point of the figure jumps to the other shoe."""
    w = WALK[still_f]
    m = CW.META["clips"][w["clip"]]
    fr = CW.frames(w["clip"])
    low = []
    for im in fr:
        ys, xs = np.where(im[..., 3] > 128)
        sel = ys > ys.max() - 20
        low.append(xs[sel][np.argmax(ys[sel])])
    k = len(low)
    hits = [i for i in range(k) if abs(int(low[i]) - int(low[i - 1])) > 60]   # i-1 wraps: the loop is closed
    if len(hits) == 1:                                   # a seen-from-behind walk hides one shoe's landing: half a
        hits.append((hits[0] + k // 2) % k)              # cycle later (two steps a cycle)
    hits.sort()
    out = []
    for c in range(int(n / FPS * CW.FPS / k) + 2):
        for h in hits:
            t = (c * k + h) / CW.FPS
            if t < n / FPS - 0.05:
                out.append(round(t, 3))
    return sorted(out)


def _load(f):
    im = cv2.imread(P(f))
    return cv2.resize(im, (1080, 1920)) if im.shape[:2] != (1920, 1080) else im


def frames(L, still_f, n):
    """n frames of the walking shot. L is ignored (kept for ftm_walkers_v1's signature)."""
    w = WALK[still_f]
    plate = _load(w["plate"])
    over = None
    if w.get("over"):
        fs = w["over"] if isinstance(w["over"], list) else [w["over"]]
        m = np.max([cv2.imread(P(f), 0) for f in fs], 0).astype(np.float32) / 255.0
        over = cv2.GaussianBlur(m, (0, 0), 1.0)[..., None]
    dur = n / FPS
    out = []
    for i in range(n):
        t = i / FPS
        img = plate.copy()
        if w["clip"] == "side" and "end" not in w:
            foot = CW.path("side", t, w["start"], w["height"], w["mirror"])
            CW.over(img, "side", t, foot, w["height"], w["mirror"])
        else:
            foot = CW.path(w["clip"], t, w["start"], end=w["end"], dur=dur)
            CW.over(img, w["clip"], t, foot, w["height"], w["mirror"], w.get("phase", 0),
                    height_end=w["height_end"], dur=dur)
        if over is not None:
            img = (plate * over + img * (1 - over)).astype(np.uint8)
        out.append(img)
    return out


if __name__ == "__main__":
    # stills sheet: start / middle / end of both walks, plus the robot joint at 100 %
    rows = []
    for f, sec in (("hall/hall_1_client_leaves_picked.png", 2.2), ("work/06a_client_walk_picked.png", 1.0),
                   ("work/04_walk_picked.jpg", 1.0)):
        n = int(round(sec * FPS))
        fr = frames(None, f, n)
        picks = [0, n // 3, 2 * n // 3, n - 1]
        tiles = []
        for k in picks:
            im = cv2.resize(fr[k], (360, 640))
            cv2.putText(im, "%s %.2fs" % (f.split("/")[-1][:12], k / FPS), (6, 20), 0, 0.5, (0, 0, 0), 3)
            cv2.putText(im, "%s %.2fs" % (f.split("/")[-1][:12], k / FPS), (6, 20), 0, 0.5, (255, 255, 255), 1)
            tiles.append(im)
        if f.startswith("hall"):
            j = fr[n // 3][1100:1740, 560:920]
            tiles.append(cv2.resize(j, (360, 640)))
        else:
            nxt = cv2.resize(_load("work/06b_client_at_poster_picked.png"), (360, 640))
            cv2.putText(nxt, "next: 06b", (6, 20), 0, 0.5, (255, 255, 255), 2)
            tiles.append(nxt)
        rows.append(np.hstack(tiles))
    cv2.imwrite("/home/claude/review/ftm_walks_v2_stills.png", np.vstack(rows))
