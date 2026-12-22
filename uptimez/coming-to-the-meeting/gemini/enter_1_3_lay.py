# 1.3 keys (16 Dec, ledger 146): Tomas's paints laid on enter_1_3_work.png. Taken from the paint: the door with the cabin,
# Father (old and new place) and whatever else changed; Sofía always from the work frame (she does not move).
import cv2, numpy as np
w = cv2.imread("enter_1_3_work.png").astype(np.float32)
sof = cv2.dilate(cv2.imread("/tmp/gk/sof13.png", 0), np.ones((9, 9), np.uint8)) > 0
fat = cv2.dilate(cv2.imread("/tmp/gk/fat13.png", 0), np.ones((41, 41), np.uint8)) > 0
KEYS = ["dab38281", "fc69e019", "2483220e", "f4e6b34e"]      # ref copy, turn, walk, sill
for i, n in enumerate(KEYS):
    p = cv2.imread("enter_1_3_g_%s.png" % n).astype(np.float32)
    d = np.abs(p - w).sum(2)
    m = (d > 70).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
    m[160:960, 310:780] = 1                                    # the door, frame and cabin whole
    m |= fat.astype(np.uint8)
    m[sof] = 0
    a = cv2.GaussianBlur(m.astype(np.float32), (15, 15), 0)
    a[sof] = 0
    out = p * a[..., None] + w * (1 - a[..., None])
    cv2.imwrite("enter_1_3_k%d.png" % i, out.clip(0, 255).astype(np.uint8))
