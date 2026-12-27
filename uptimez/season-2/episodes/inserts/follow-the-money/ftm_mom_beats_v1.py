"""Mom in the hall walk without the warp bounce (27 Dec, Tomas's M takes): her arm comes down from "RECORD!" (M1, the
hand at her shoulder), then both hands on her hips and a glance aside (M2) while the Client walks out behind her.
Each pose is laid into the hall plate (hall_0) in Mom's rect, and the walker is drawn between the plate and a Mom
mask made for that pose: the old mask's body where the take still matches the plate, plus whatever the take adds
outside it (the lowered arm); the old raised arm's place is left out once the arm is down, so he passes there."""
import os, cv2, numpy as np
import ftm_walkers_v2 as WK2

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
FPS, W, H = 30, 1080, 1920
SHOT = "hall/hall_1_client_leaves_picked.png"
MOM_RECT = (240, 960, 720, 1780)
ARM_UP = (600, 940, 720, 1330)                 # where the raised arm was (right of her head, above the shoulder)
BEATS = [(0.00, None), (0.22, "hall/mom_M1_take1.jpg"), (0.42, "hall/mom_M2_take1.jpg")]   # (from t, take)


def _L(f):
    im = cv2.imread(P(f))
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA) if im.shape[:2] != (H, W) else im


_cache = {}


def pose(take):
    """(plate, mask) for one of Mom's poses; take None = the plate's own (arm up)."""
    if take in _cache:
        return _cache[take]
    plate = _L("hall/hall_0_mom_record_picked.png")
    old = (cv2.imread(P("hall/ftm_mom_mask_v2.png"), 0) > 128)
    if take is None:
        m = old.astype(np.uint8)
    else:
        v = _L(take)
        x0, y0, x1, y1 = MOM_RECT
        new_plate = plate.copy(); new_plate[y0:y1, x0:x1] = v[y0:y1, x0:x1]
        diff = cv2.GaussianBlur(cv2.absdiff(plate, v).max(2), (5, 5), 0) > 22
        inrect = np.zeros_like(old); inrect[y0:y1, x0:x1] = True
        armup = np.zeros_like(old); ax0, ay0, ax1, ay1 = ARM_UP; armup[ay0:ay1, ax0:ax1] = True
        near = cv2.dilate(old.astype(np.uint8), np.ones((81, 81), np.uint8)) > 0
        body = old & ~armup                            # the old body without the raised arm
        added = diff & ~old & inrect & near & ~armup   # what the take adds next to her (the lowered arm, the head);
                                                       # the plant's redrawn leaves are not Mom
        m = (body | added).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        plate = new_plate
    # 27 Dec (Tomas: at 0:18 the Client walks "through the door frame"): the masks carried a thin vertical strip of the
    # window's frame (x ~456, above her hair) and a sliver at the floor's edge; Mom is never thinner than 15 px, so
    # thin vertical runs come out (a horizontal opening), and only what is connected to her body stays.
    m = m.astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (15, 1)))
    n_c, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n_c > 1:
        m = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    robot = cv2.imread(P("hall/ftm_robot_mask_v1.png"), 0).astype(np.float32) / 255.0
    a = np.maximum(m.astype(np.float32), robot)
    a = cv2.GaussianBlur(a, (0, 0), 1.0)[..., None]
    _cache[take] = (plate, a)
    return _cache[take]


def take_at(t):
    cur = None
    for t0, f in BEATS:
        if t >= t0:
            cur = f
    return cur


def frames(n, plate_fx=None):
    """plate_fx(plate, t): optional, applied to Mom's plate before the walker goes behind her (her breathing must
    not bend the Client walking past)."""
    w = WK2.WALK[SHOT]; CW = WK2.CW
    dur = n / FPS; out = []
    for i in range(n):
        t = i / FPS
        plate, over = pose(take_at(t))
        if plate_fx:
            plate = plate_fx(plate, t)
        img = plate.copy()
        foot = CW.path(w["clip"], t, w["start"], end=w["end"], dur=dur)
        CW.over(img, w["clip"], t, foot, w["height"], w["mirror"], w.get("phase", 0), height_end=w["height_end"], dur=dur)
        out.append((plate * over + img * (1 - over)).astype(np.uint8))
    return out
