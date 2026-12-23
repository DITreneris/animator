"""E04 6.1: the contract's end slides in under the CEO door. Stills.
Plate: Gemini order 45 take 1 (picked by Tomas 23 Dec), painted over the locked hall's code frame (61_door_work.png,
cam (880, 380, 3.0); the door's sign is above the frame). Gemini drew the ribbon past the roll to the right edge (into
the rail); that tail is erased here so the roll IS the end.
Motion (code): the paper is pulled into the office along its own track, so the ribbon ahead of the roll stays where it
lies and the roll travels back along PATH toward the door's gap, a little smaller as it goes deeper, and is hidden by the
door at the gap. The empty plate (order 46, Gemini, no paper) is laid where the paper has gone; no inpainting (it smeared, 23 Dec)."""
import os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PLATE = os.path.join(HERE, "set/set_gemini/hall/45_take1.jpg")
W, H = 1080, 1920
FLOOR_TOP = 1076                       # the door's bottom edge / the baseboard's base (1080 frame)
ROLL_BOX = (735, 1225, 955, 1412)      # the roll, with its outline
ROLL_C = (789, 1325)                   # the roll face's centre
# the ribbon's centre line, from the roll back to the door's gap (1080 frame), read on a gridded crop
PATH = [(789, 1325), (740, 1328), (700, 1318), (650, 1292), (600, 1262), (540, 1250), (480, 1262), (420, 1260),
        (388, 1232), (390, 1192), (430, 1162), (500, 1142), (560, 1122), (600, 1086), (628, 1050)]
HALF_W = 30                            # the ribbon's half width with its outline (1080 frame)


def load():
    return cv2.resize(cv2.imread(PLATE), (W, H), interpolation=cv2.INTER_AREA)


CLEAN = os.path.join(HERE, "set/set_gemini/hall/46_take1.jpg")   # order 46: no paper (picked 23 Dec, ECC 0.9999)


def load_clean():
    return cv2.resize(cv2.imread(CLEAN), (W, H), interpolation=cv2.INTER_AREA)


def paper_alpha(img, clean):
    """Where the paper (ribbon, roll, their shadows) is: 45 against the empty plate 46."""
    d = np.abs(img.astype(np.int16) - clean.astype(np.int16)).max(2).astype(np.float32)
    a = np.clip((d - 8) / 30, 0, 1)
    a[: FLOOR_TOP - 40] = 0
    return a


def erase_tail(img, clean):
    """Gemini's ribbon right of / below the roll goes: the empty plate there (the roll IS the end)."""
    yy, xx = np.mgrid[0:H, 0:W]
    bottom = 1400 - (xx - 780) * 25.0 / 145 + 7          # under the roll's lower outline
    zone = (((xx > 952) & (yy > 1330)) | ((xx > 772) & (yy > bottom))).astype(np.float32)
    zone = cv2.GaussianBlur(zone, (9, 9), 0)[..., None]
    return (img * (1 - zone) + clean * zone).astype(np.uint8)


def arclen(path):
    d = [0.0]
    for a, b in zip(path, path[1:]):
        d.append(d[-1] + float(np.hypot(b[0] - a[0], b[1] - a[1])))
    return np.array(d)


def point_at(path, s):
    d = arclen(path)
    s = float(np.clip(s, 0, d[-1]))
    i = int(np.searchsorted(d, s, side="right") - 1)
    i = min(i, len(path) - 2)
    t = (s - d[i]) / max(d[i + 1] - d[i], 1e-6)
    a, b = path[i], path[i + 1]
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def frame(u, img, clean):
    """u 0..1: how far the roll has travelled from its place to the door's gap. img: 45 with the tail erased."""
    pa = paper_alpha(img, clean)
    total = arclen(PATH)[-1]
    s = u * total
    # paper already pulled in: everything nearer the track behind the roll than the track ahead of it
    d_all = arclen(PATH)
    cut = point_at(PATH, s)
    behind = [p for p, d in zip(PATH, d_all) if d <= s] + [cut]
    ahead = [cut] + [p for p, d in zip(PATH, d_all) if d > s]
    gone = np.zeros((H, W), np.float32)
    if u > 0:
        def dist(pts):
            m = np.full((H, W), 255, np.uint8)
            cv2.polylines(m, [np.int32(pts)], False, 0, 2)
            return cv2.distanceTransform(m, cv2.DIST_L2, 5)
        db = dist(behind) if len(behind) > 1 else np.full((H, W), 1e9, np.float32)
        da = dist(ahead) if len(ahead) > 1 else np.full((H, W), 1e9, np.float32)
        gone = ((db < 66) & (db <= da)).astype(np.float32)
        x0, y0, x1, y1 = ROLL_BOX
        gone[y0 - 6:y1 + 12, x0 - 6:x1 + 6] = 1
    g = cv2.GaussianBlur(gone, (7, 7), 0)
    g[: FLOOR_TOP] = 0
    out = (img * (1 - g[..., None]) + clean * g[..., None]).astype(np.uint8)
    if u > 0:
        # the roll, cut from the plate by the paper alpha, at its new place; smaller deeper in the room
        sprite = img[y0:y1, x0:x1].copy()
        al = pa[y0:y1, x0:x1].copy()
        yy, xx = np.mgrid[y0:y1, x0:x1]
        al[(xx < 760) & (yy < 1300)] = 0                  # not the ribbon leaving it
        cx, cy = point_at(PATH, s)
        k = 1.0 - 0.25 * (ROLL_C[1] - cy) / (ROLL_C[1] - FLOOR_TOP)
        M = np.float32([[k, 0, cx - (ROLL_C[0] - x0) * k], [0, k, cy - (ROLL_C[1] - y0) * k]])
        spr = cv2.warpAffine(sprite, M, (W, H))
        a = cv2.warpAffine(al, M, (W, H))
        a[: FLOOR_TOP + 2] = 0                         # behind the door / in the gap
        out = (out * (1 - a[..., None]) + spr * a[..., None]).astype(np.uint8)
    return out


def stills():
    clean = load_clean()
    img = erase_tail(load(), clean)
    return {f"61_{n}": frame(u, img, clean) for n, u in (("a_start", 0.0), ("b_mid", 0.5), ("c_gap", 0.93))}


if __name__ == "__main__":
    s = stills()
    for name, f in s.items():
        cv2.imwrite(os.path.join(HERE, "s2-e04", name + ".png"), f)
    print("wrote", ", ".join(s))
