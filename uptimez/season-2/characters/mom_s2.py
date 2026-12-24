"""Mom in season 2: Tomas's Gemini figures (canon: uptimez mom_gemini/library_v1, the D sheets) with his library faces
M001-M080 laid on them. No code hands, no code face. A state is a pose + brows, eyes, mouth, each from any face number.
  build(pose, brows, eyes, mouth) -> BGRA cut-out (sheet pixels)      place(img, cam, cut, pose) -> on a hall camera
  python3 mom_s2.py            rebuilds the states used by the films into mom_s2/ (needs the canon repo: UPTIMEZ_CANON)
The head is the figure's own (its curler, hair, chain); only the inside of the face is repainted: the library's blank face,
turned to the sheet's head, then the three layers."""
import os, json
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); BUILT = os.path.join(HERE, "mom_s2")
LIB = os.path.join(os.environ.get("UPTIMEZ_CANON", "/home/claude/uptimez"), "the-blueprint", "rough_work", "pic_hands", "mom_gemini", "library_v1")
# pose: sheet, and the library cell -> sheet turn (scale*cos, scale*sin, dx, dy), measured by SIFT on the sweet face M020
POSES = {"hands_up": ("D3_hands_up", (1.016, 0.092, 420.453, 304.583)), "heart": ("D5_hands_heart", (0.995, 0.051, 456.123, 316.974)),
         "crossed": ("D8_arms_crossed", (1.139, 0.102, 366.374, 260.569)), "hips": ("D7_fists_hips", (1.041, 0.057, 438.273, 202.036))}
STATES = {"donnie": ("hands_up", 53, 4, 75), "donnie_shut": ("hands_up", 53, 4, 65), "notice": ("heart", 49, 3, 77), "judge": ("crossed", 34, 3, 65),
          "nod": ("crossed", 16, 16, 66), "smug": ("crossed", 47, 47, 47)}


def turn(pose):
    a, b, x, y = POSES[pose][1]
    return np.float32([[a, b, x], [-b, a, y]])


def _figure(im, pose):
    """the figure off its paper: the paper is flooded from beside her, and its islands inside the chain"""
    h, w = im.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); q = cv2.bilateralFilter(im, 7, 20, 5)
    for s in ((200, 1500), (1540, 1500), (864, 170), (230, 420), (1500, 330)):
        cv2.floodFill(q, m, s, 0, (6, 6, 6), (6, 6, 6), 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    paper = m[1:-1, 1:-1]; f = (paper == 0).astype(np.uint8)
    f[:, :112] = 0; f[:, 1610:] = 0; f[:112] = 0; f[2196:] = 0                                      # the paper's frame lines
    n, l, st, ce0 = cv2.connectedComponentsWithStats(f); keep = l == l[1300, 864]
    for j in range(1, n):                                                                        # her curler stands off the head
        if st[j, 4] > 6000 and ce0[j][1] < 700 and im[l == j].astype(int)[:, 0].mean() > 155: keep |= l == j
    f = keep.astype(np.uint8); col = np.median(im[paper > 0][::97], 0)
    c = turn(pose) @ np.float32([384, 384, 1])                              # the islands between the chain and the cheek
    near = (np.abs(im.astype(int) - col).max(2) < 9).astype(np.uint8) & f
    n, l, st, ce = cv2.connectedComponentsWithStats(near)
    for j in range(1, n):
        if st[j, 4] > 1500 and 230 < abs(ce[j][0] - c[0]) < 420 and -60 < ce[j][1] - c[1] < 420: f[l == j] = 0
    f = cv2.erode(f, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(f * 255, (3, 3), 0)


def build(pose, brows, eyes, mouth):
    im = cv2.imread(os.path.join(LIB, "mom_library_%s.jpg" % POSES[pose][0])); h, w = im.shape[:2]; F = os.path.join(LIB, "faces")
    head = cv2.imread(os.path.join(F, "mom_head_blank.png"), -1).astype(np.float32); T = turn(pose)
    skin = np.array([155, 189, 246], np.float32); cx, cy = (T @ np.float32([384, 660, 1])).astype(int); here = np.median(im[cy - 12:cy, cx - 60:cx + 60].reshape(-1, 3), 0)
    d = np.abs(head[..., :3] - skin).max(2); near = np.clip((45 - d) / 20, 0, 1)[..., None]; head[..., :3] += (here - skin) * near
    for n, k in ((brows, "brows"), (eyes, "eyes"), (mouth, "mouth")):
        a = cv2.imread(os.path.join(F, "layers", "M%03d_%s.png" % (n, k)), -1).astype(np.float32); al = a[..., 3:] / 255; head[..., :3] = head[..., :3] * (1 - al) + a[..., :3] * al
    z = np.zeros((768, 768), np.uint8)                                      # inside the face's own outline
    cv2.fillPoly(z, [np.int32([(152, 272), (260, 258), (384, 254), (510, 258), (616, 272), (612, 368), (582, 368), (582, 492), (636, 500), (622, 580), (590, 640), (540, 672), (230, 672), (180, 640), (146, 580), (134, 500), (188, 492), (188, 368), (156, 368)])], 255)
    z = cv2.GaussianBlur(z, (5, 5), 0)
    hw = cv2.warpAffine(head[..., :3], T, (w, h), flags=cv2.INTER_LINEAR); zw = cv2.warpAffine(z, T, (w, h))[..., None] / 255.
    out = (im * (1 - zw) + hw * zw).clip(0, 255).astype(np.uint8)
    out = np.dstack([out, _figure(im, pose)])
    if pose == "crossed":                                                   # that sheet ends at the shins: the legs of "hips"
        o = np.zeros((2700, w, 4), np.uint8); o[:h] = out; y0 = 2100
        leg = cv2.imread(os.path.join(LIB, "mom_library_D7_fists_hips.jpg")); leg = np.dstack([leg, _figure(leg, "hips")])
        k = POSES["crossed"][1][0] / POSES["hips"][1][0]; sk = lambda a: (a[..., 3] > 200) & (a[..., 2] > 200) & (a[..., 1] > 150) & (a[..., 0] < 190)
        mx = lambda a, y: np.nonzero(sk(a)[y])[0].mean()
        yl = next(y for y in range(1700, 2200) if sk(leg)[y, 600:1100].sum() > 120) + 14            # just under its skirt
        yc = next(y for y in range(1900, 2190) if sk(out)[y, 500:1200].sum() > 120) + 14
        yc -= 12; yl -= 12
        M = np.float32([[k, 0, mx(out, yc + 12) - k * mx(leg, yl + 12)], [0, k, yc - k * yl]]); L = cv2.warpAffine(leg, M, (w, 2700)); o[yc:] = L[yc:]                       # from right under the skirt
        pap = np.median(im[300:600, 150:220].reshape(-1, 3), 0); g = np.abs(o[2060:, :, :3].astype(int) - pap).max(2) < 16
        o[2060:, :, 3][cv2.dilate(g.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0     # the paper between her legs
        out = o
    out[out[..., 3] == 0] = 0
    return out


def cut(state):
    return cv2.imread(os.path.join(BUILT, state + ".png"), -1)


# The hall: world units per sheet pixel at the library head's size 1.0, and where the head's cell centre stands (mark 1),
# measured against the canon rig at mark 1 (bp_set.mom 150, 500, 0.58): same height, feet at 503
WORLD = {"scale": 0.11655, "head": (155.6, 327.8)}


def place(img, cam, state, dx=0.0, dy=0.0, tilt=0.0, feet=None):
    """on a 1080x1920 hall frame drawn with cam = (cx, cy, z); dy in world units (a nod), tilt in degrees round the head"""
    pose = STATES[state][0]; a, b, _, _ = POSES[pose][1]; c = cut(state); S = WORLD["scale"] / np.hypot(a, b); hx, hy = WORLD["head"]
    p = turn(pose) @ np.float32([384, 384, 1]); k = S * cam[2] * 2; X = (hx + dx - cam[0]) * cam[2] * 2 + 540; Y = (hy + dy - cam[1]) * cam[2] * 2 + 960
    if feet:                                                                 # a full figure: her shoes on the floor line
        Y = (feet - cam[1]) * cam[2] * 2 + 960 - (np.nonzero(c[..., 3].max(1) > 128)[0].max() - p[1]) * k + dy * cam[2] * 2
    M = cv2.getRotationMatrix2D((float(p[0]), float(p[1])), tilt, k); M[0, 2] += X - p[0]; M[1, 2] += Y - p[1]
    s = cv2.GaussianBlur(c, (0, 0), max(.01, .45 / k)) if k < .9 else c
    r = cv2.warpAffine(s, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); al = r[..., 3:].astype(np.float32) / 255
    return (img * (1 - al) + r[..., :3] * al).astype(np.uint8)


if __name__ == "__main__":
    os.makedirs(BUILT, exist_ok=True); t = []
    for n, s in STATES.items():
        c = build(*s); cv2.imwrite(os.path.join(BUILT, n + ".png"), c); al = c[..., 3:] / 255.
        c = cv2.copyMakeBorder((c[..., :3] * al + np.array([150, 210, 160]) * (1 - al)).astype(np.uint8), 0, 2700 - len(c), 0, 0, cv2.BORDER_REPLICATE)
        t.append(cv2.resize(c, (432, 675), interpolation=cv2.INTER_AREA))
    cv2.imwrite("/tmp/e2/mom/states.jpg", np.vstack([np.hstack(t[:3]), np.hstack(t[3:6])]))
