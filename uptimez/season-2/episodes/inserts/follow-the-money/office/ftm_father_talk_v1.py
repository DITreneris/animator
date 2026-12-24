"""Father talks in the office (Gemini-painted, 3/4 view): his mouth from the new Father faces library (talk sheet FT,
gemini-orders/father-faces/layers/FT##_mouth.png), laid on his painted mouth, squeezed for the 3/4 turn and tilted with
the head; the painted mouth covered with his own skin first (the way Mom's library mouths go on the hall shot).
  mouth(img, shot, code) -> frame with that viseme's library mouth"""
import os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "..", "gemini-orders", "father-faces", "layers")
TALK = {"M": 1, "C": 3, "E": 4, "A": 8, "O": 12, "U": 13, "F": 6, "": 2}   # A: "wide, dark" (FT11 has a chin crease)   # FT cells (talk sheet order = order 65-80)
CELL_MOUTH = (256.0, 378.0)                                                  # the mouth's middle in a 512 cell
SHOTS = {  # painted mouth middle, tilt (deg, + = right side up), scale x (3/4 squeeze), scale y, cheek to sample
    "take5": dict(c=(237, 1029), ang=14, sx=0.31, sy=0.36, cheek=(250, 1046), erase=(22, 11)),
    "talk": dict(c=(231, 1031), ang=6, sx=0.31, sy=0.36, cheek=(240, 1048), erase=(18, 8)),
    "polite": dict(c=(221, 1062), ang=4, sx=0.31, sy=0.36, cheek=(232, 1078), erase=(18, 8)),
}
_C = {}


def _layer(no, shot):
    k = (no, shot)
    if k not in _C:
        s = SHOTS[shot]
        im = cv2.imread(os.path.join(LIB, "FT%02d_mouth.png" % no), cv2.IMREAD_UNCHANGED)
        cx, cy = CELL_MOUTH
        M = np.float32([[s["sx"], 0, s["c"][0] - s["sx"] * cx], [0, s["sy"], s["c"][1] - s["sy"] * cy]])
        R = cv2.getRotationMatrix2D(s["c"], s["ang"], 1.0)
        M3 = np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]])
        _C[k] = cv2.warpAffine(im, M3[:2].astype(np.float32), (1080, 1920), flags=cv2.INTER_AREA)
    return _C[k]


def mouth(img, shot, code):
    s = SHOTS[shot]
    out = img.astype(np.float32)
    cx, cy = s["cheek"]; skin = np.median(img[cy - 2:cy + 3, cx - 2:cx + 3].reshape(-1, 3), 0)
    zone = np.zeros(img.shape[:2], np.uint8)                               # where the painted mouth may be
    cv2.ellipse(zone, s["c"], (s["erase"][0] + 5, s["erase"][1] + 3), -s["ang"], 0, 360, 1, -1)
    dark = (np.abs(img.astype(np.float32) - skin).sum(2) > 90).astype(np.uint8) * zone   # its ink and lips
    e = cv2.dilate(dark, np.ones((7, 7), np.uint8)).astype(np.float32)
    e = cv2.GaussianBlur(e, (0, 0), 2)[..., None]
    out = out * (1 - e) + skin * e
    lay = _layer(TALK.get(code, 2), shot).astype(np.float32)
    a = lay[..., 3:4] / 255
    return (out * (1 - a) + lay[..., :3] * a).clip(0, 255).astype(np.uint8)


if __name__ == "__main__":
    L = lambda f: cv2.resize(cv2.imread(os.path.join(HERE, f)), (1080, 1920), interpolation=cv2.INTER_AREA)
    rows = []
    for shot, f in (("take5", "ftm08_take5.jpg"), ("talk", "08_talk_to_him_picked.png"), ("polite", "02_be_polite_lifted.png")):
        img = L(f); x, y = SHOTS[shot]["c"]
        crop = lambda im: cv2.resize(im[y - 90:y + 50, x - 90:x + 90], None, fx=2, fy=2)
        rows.append(np.hstack([crop(img)] + [crop(mouth(img, shot, c)) for c in ("", "M", "C", "E", "A", "O", "U")]))
    cv2.imwrite("/tmp/father_talk_tiles.png", np.vstack(rows))
