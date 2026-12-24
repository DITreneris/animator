"""Season 2 reaction library v2 (the 22 Dec review fixed; plan v4 R1; eyes plan §6, §10): the watchers' close-ups through the office glass,
the twist's NOTICE and JUDGMENT shots, reused by E04, E06, E09, E14 (Father, the Client). Built from what passed:
the C framing of eyes_test_v2 (head 238, the close-up per watcher), variant b (pupils further, lid up), E04 v5's eye
path and lids (ON / TO / BACK, JUDGMENT = the upper lids 12 % lower, D66: lids only), glass_over from E04 v3.

  close(who, state, side="left", face=None, glass=True) -> 1080 x 1920 BGR
    who: "father" | "client";  state: "ON" | "TO" | "BACK" | "JUDGE" | "BLINK"
    side: where the action is on screen ("left" | "right"): mirrors the gaze
    face: the Client's face ("suspicious" watch, "shock", "dawning", "puzzled"); Father keeps "hard" (D66)
  python3 reaction_library_v1.py <out dir>  -> the library sheet at 540 and 270"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "..", "split")
E04 = os.path.join(HERE, "..", "episodes", "04-first-contract")
sys.path.insert(0, SPLIT); sys.path.insert(0, E04); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
_argv = sys.argv[:]; sys.argv = [sys.argv[0], "/tmp/_r1_unused"]
import eyes_test_v1 as E
import e04_motion_test_v2 as M                            # father_close_v2: the close-up that passed (E04 v3, v5)
sys.argv = _argv
import cv2, numpy as np

HEAD = 238                                                # eyes_test_v2: he stands behind the window
for w in E.WHO.values():
    w["head"] = HEAD
CAMS = {"father": M.CAM_C if False else (700, 235, 12.0), "client": (806, 233, 8.2)}   # E04 v5 close-up framing for both
LOOKS = {"ON": (-1.0, -0.2), "TO": (-0.8, 0.45), "BACK": (-1.0, -0.2), "AWAY": (0.4, -0.9)}   # E04 v5; AWAY: thinking
LID = {"ON": 6.5, "TO": 6.5, "BACK": 6.5, "JUDGE": 10.3, "BLINK": 17.0}      # Father's lid units (E04 v5; v2: JUDGE
                                                                             # 20 % lower, the 22 Dec review; lids only, D66)
CLIENT_FACES = ("suspicious", "shock", "dawning", "puzzled")
# v2 (the 22 Dec review): each face its own eyes, brows, mouth and head. The Client's mouth is chosen by the face's
# NAME in client_ob._face, so the faces are drawn under their own names (v1 drew all four as "eyetest_b": one mouth).
# v2b (cold test 22 Dec: all three viewers swapped suspicious and puzzled): the names follow what reads. Each label
# is drawn by the rig face whose mouth fits it: (rig face, its tune, gaze scale).
#   suspicious: both brows low, eyes narrowed, the flat pressed mouth (rig "puzzled"), side-eye
#   puzzled: one brow shot up, the crooked mouth (rig "suspicious"), head tipped, eyes near front
LOOKFACE = {"suspicious": ("puzzled", dict(bl=(7, 10), br=(6, 9), lid=0.40, tilt=-0.04), 1.0),
            "puzzled": ("suspicious", dict(bl=(6, 9), br=(-13, -17), lid=0.0, eye=10.8, tilt=0.16), 0.25),
            "shock": ("shock", dict(eye=12.2, iris=3.3, br=(-19, -24), bl=(-10, -7), tilt=0.0), 1.0),
            "dawning": ("dawning", dict(), 1.0),
            "plain": ("plain", dict(lid=0.22, tilt=-0.02), 1.0)}                        # dawning's middle: processing
DAWNING = [("puzzled", "TO"), ("plain", "AWAY"), ("dawning", "BACK")]              # confused -> processing -> realisation


def _glass_over(im, side):
    h, w = im.shape[:2]
    over = im.copy()
    pts = np.array([[int(w * 0.10), 0], [int(w * 0.32), 0], [int(w * 0.02), h], [-int(w * 0.20), h]], np.int32)
    if side == "right":
        pts[:, 0] = w - pts[:, 0]
    cv2.fillPoly(over, [pts], (255, 255, 255))
    cv2.fillPoly(over, [pts + [int(w * 0.30) * (1 if side == "left" else -1), 0]], (255, 255, 255))
    im = cv2.addWeighted(over, 0.10, im, 0.90, 0)
    x0 = 0 if side == "left" else w - 46
    cv2.rectangle(im, (x0, 0), (x0 + 46, h), (52, 56, 60), -1)
    lx = x0 + (40 if side == "left" else 6)
    cv2.line(im, (lx, 0), (lx, h), (120, 126, 130), 3)
    return im


def close(who, state, side="left", face=None, glass=True):
    """side flips the GAZE only: the window frame and the reflections belong to the camera (v2, the review's P0)."""
    base = "BACK" if state in ("JUDGE", "BLINK") else state
    lx, ly = LOOKS[base]
    if side == "right":
        lx = -lx
    if who == "father":                                   # E04 v5's own close-up, the lid per state
        im = M.father_close_v2((lx, ly), LID[state], 0.0)
        return _glass_over(im, "left") if glass else im
    face = face or "suspicious"
    rig, tune, gs = LOOKFACE[face]
    lx *= gs
    E.CAM = CAMS[who]
    keep = {k: dict(v) for k, v in E.co.FACES.items()}
    orig = E.watcher
    def watcher(k, who_, state_, var):
        w = E.WHO["client"]; s_ = w["s"]
        feet = w["head"] - w["base_head"] * s_
        g = E.GAIN / 3.6
        return E.co.client(k, w["x"], feet, s_, "stand", rig, (lx * g, ly * g))
    try:
        E.co.FACES[rig].update(tune)
        E.watcher = watcher
        im = E.render("client", "ON", "b")
    finally:
        E.watcher = orig
        E.co.FACES.clear(); E.co.FACES.update(keep)
    return _glass_over(im, "left") if glass else im


def main(out):
    os.makedirs(out, exist_ok=True)
    def tile(im, w, label):
        im = cv2.resize(im[200:1500], (w, int(1300 * w / 1080)), interpolation=cv2.INTER_AREA)
        im = cv2.copyMakeBorder(im, 30, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cv2.putText(im, label, (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.5 if w > 200 else 0.35, (0, 0, 0), 1, cv2.LINE_AA)
        return im
    for size in (300, 150):
        rows = [np.hstack([tile(close("father", st), size, "Father %s" % st) for st in ("ON", "TO", "BACK", "JUDGE", "BLINK")]
                          + [tile(close("father", "TO", "right"), size, "Father TO (right)")])]
        for f in ("suspicious", "shock", "puzzled"):
            rows.append(np.hstack([tile(close("client", st, face=f), size, "Client %s %s" % (f, st))
                                   for st in ("ON", "TO", "BACK")] + [tile(close("client", "TO", "right", face=f), size, "Client %s TO (right)" % f)]))
        rows.append(np.hstack([tile(close("client", st, face=f), size, "Client dawning %d: %s" % (i + 1, f))
                               for i, (f, st) in enumerate(DAWNING)]))
        W = max(r.shape[1] for r in rows)
        rows = [cv2.copyMakeBorder(r, 0, 0, 0, W - r.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for r in rows]
        cv2.imwrite(os.path.join(out, "reaction_library_v2_%d.png" % size), np.vstack(rows))


if __name__ == "__main__":
    main(sys.argv[1])
