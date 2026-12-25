"""Follow the Money v2, blinks from the rig (Tomas 25 Dec grill: "eye blink can come from a rig", the FTM-13 order
dropped). On a painted still: the eyes found by their whites inside the face box (the two largest bright, grey
blobs side by side), the lid painted in the face's own skin (sampled just above each eye), the lash line in the
painting's own ink (the darkest pixels round the eye). A blink is 4 drawings: half, shut, shut, half (0.13 s).
Only on the listener, never on the speaker's own line."""
import cv2, numpy as np

SEQ = ["half", "shut", "shut", "half"]
# the listeners' eyes, measured 25 Dec on 3x crops of the stills (1080 px)
EYES = {
    "office/ftm08_take5.jpg": [(526, 904, 32, 30), (576, 891, 28, 28)],           # the Client
    "office/02_be_polite_lifted.png": [(483, 910, 28, 24), (528, 910, 30, 24)],   # the Client
    "club/05_report_picked.png": [(470, 1100, 40, 22), (535, 1100, 40, 22)],      # Father (counting)
    "club/06_good_glass_picked.png": [(177, 1102, 31, 27), (241, 1100, 29, 29)],  # the Client
}


def find_eyes(img, box):
    x0, y0, x1, y1 = box
    reg = img[y0:y1, x0:x1].astype(np.int16)
    bright = (reg.min(2) > 200) & ((reg.max(2) - reg.min(2)) < 40)
    n, lab, st, cen = cv2.connectedComponentsWithStats(bright.astype(np.uint8))
    cand = [i for i in range(1, n) if 40 < st[i, 4] < 4000 and st[i, 3] < 0.4 * (y1 - y0)]
    cand = sorted(cand, key=lambda i: -st[i, 4])[:4]
    best = None
    for a in range(len(cand)):
        for b in range(a + 1, len(cand)):
            i, j = cand[a], cand[b]
            dy = abs(cen[i][1] - cen[j][1]); dx = abs(cen[i][0] - cen[j][0])
            if dy < 0.12 * (y1 - y0) and 0.08 * (x1 - x0) < dx < 0.7 * (x1 - x0):
                s = st[i, 4] + st[j, 4]
                if best is None or s > best[0]:
                    best = (s, i, j)
    if best is None:
        return []
    eyes = []
    for k in best[1:]:
        x, y, w, h, _ = st[k]
        eyes.append((x0 + x, y0 + y, w, h))
    return eyes


def _ink(img, e):
    x, y, w, h = e
    reg = img[max(0, y - 6):y + h + 6, max(0, x - 6):x + w + 6].reshape(-1, 3).astype(np.float32)
    lum = reg.sum(1)
    return np.median(reg[np.argsort(lum)[:max(3, len(lum) // 25)]], 0)


def _skin(img, e):
    """the cheek just under the eye (above it are the brows and, on Father, the heavy lid's ink)."""
    x, y, w, h = e
    reg = img[y + h + 6:y + h + 14, x + w // 4:x + 3 * w // 4].reshape(-1, 3).astype(np.float32)
    lum = reg.sum(1)
    return np.median(reg[lum > np.percentile(lum, 40)], 0)     # the lighter half: skin, not a wrinkle line


def lid(img, eyes, state, skins=None):
    """state: 'half' or 'shut'. skins: the skin per eye measured on the open frame (so a lid repaint never samples
    itself)."""
    out = img.copy()
    for k, e in enumerate(eyes):
        x, y, w, h = e
        skin = skins[k] if skins is not None else _skin(img, e)
        ink = _ink(img, e)
        cx, cy = x + w / 2, y + h / 2
        ax, ay = w / 2 + 3, h / 2 + 3
        m = np.zeros(img.shape[:2], np.uint8)
        if state == "shut":
            cv2.ellipse(m, (int(cx), int(cy)), (int(ax), int(ay)), 0, 0, 360, 1, -1)
            line_y = cy + 0.25 * h
        else:
            cv2.ellipse(m, (int(cx), int(cy)), (int(ax), int(ay)), 0, 180, 360, 1, -1)
            cv2.rectangle(m, (int(cx - ax), int(cy - ay)), (int(cx + ax), int(cy)), 1, -1)
            line_y = cy
        mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0)[..., None]
        out = (out * (1 - mf) + skin * mf).astype(np.uint8)
        pts = np.array([[cx - ax + 1, line_y - 1], [cx, line_y + 0.18 * h], [cx + ax - 1, line_y - 1]], np.int32)
        cv2.polylines(out, [pts], False, tuple(int(v) for v in ink), max(2, int(round(h / 9))), cv2.LINE_AA)
    return out


class Blink:
    def __init__(self, img, box, at, eyes=None):
        """at: the shot time (s) the blink starts. eyes: (x, y, w, h) per eye measured by hand on the still (the
        detector is not dependable on these paintings: collars and hair streaks read as whites)."""
        self.eyes = list(eyes) if eyes is not None else find_eyes(img, box)
        self.skins = [_skin(img, e) for e in self.eyes]
        self.at = at

    def apply(self, img, t, fps=30):
        k = int(round((t - self.at) * fps))
        if not self.eyes or not 0 <= k < len(SEQ):
            return img
        return lid(img, self.eyes, SEQ[k], self.skins)
