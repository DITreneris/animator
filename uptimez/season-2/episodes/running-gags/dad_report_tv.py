"""Dad report, reusable transition (Tomas 24 Dec: "darom reusable gag").
Every report at Father's club table runs  A -> zoom in to the club TV -> the TV gag -> zoom out -> B:
  A   Father's constant gag (counting money), the Client says his line
  TV  what really happened, full screen (an ad, Ruby's show, news ...)
  B   Father's answer (a prop from the C sheet: the glass, espresso, coin ...)
The zoom hides Father's change of pose between A and B (no jump cut on one camera).

Camera rule (rules: a move through a glass): the destination is the TV's own picture at full size from the first
zoom frame; the club's low-res copy of it is replaced by the full-size one, and the glass sheen fades out as the
screen fills the frame. The last zoom-in frame is the TV picture itself; zoom-out is the same move backwards.

Use:
  import dad_report_tv as DR
  rect = DR.find_screen(club_a, tv_pic)                # where tv_pic sits in the club frame (x, y, w, h), float
  frames = DR.report(club_a, club_b, tv_frames, rect, plate_pic)  # list of 1080x1920 BGR frames at 30 fps
tv_pic / tv_frames: 1080x1920 vertical pictures (the one the club TV shows pillarboxed in its centre).
"""
import cv2, numpy as np

FPS = 30
TIMING = dict(a=2.2, zin=0.6, tv=1.8, zout=0.6, b=2.0)      # seconds; total 7.2 s (Tomas 24 Dec: a bit longer, hold the wide on the glass)


def find_screen(club, tv_pic):
    """the TV picture's rect in the club frame, found by matching (scale search), so any club plate works."""
    g = cv2.cvtColor(club, cv2.COLOR_BGR2GRAY)
    best = None
    for h in range(300, 700, 2):
        w = int(round(h * tv_pic.shape[1] / tv_pic.shape[0]))
        t = cv2.cvtColor(cv2.resize(tv_pic, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        if t.shape[0] >= g.shape[0] or t.shape[1] >= g.shape[1]:
            break
        _, m, _, loc = cv2.minMaxLoc(cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED))
        if best is None or m > best[0]:
            best = (m, loc, w, h)
    m, (x, y), w, h = best
    if m < 0.9:
        raise ValueError("TV picture not found in the club frame (score %.3f)" % m)
    return float(x), float(y), float(w), float(h)


def ease(u):
    return u * u * (3 - 2 * u)


def bulge(img, k):
    """a glass's bulge: the middle swells by k (0 = flat)."""
    if k <= 1e-3:
        return img
    h, w = img.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (x - w / 2) / (w / 2), (y - h / 2) / (h / 2)
    r = np.sqrt(nx * nx + ny * ny)
    f = 1 / (1 + k * (1 - np.clip(r, 0, 1)) ** 2)
    return cv2.remap(img, (nx * f * w / 2 + w / 2), (ny * f * h / 2 + h / 2), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


LENS_WHISKY = dict(tint=(40, 140, 215), bulge=0.9)   # BGR amber
LENS_WINE = dict(tint=(40, 20, 110), bulge=0.7, ghost=0.22)   # BGR wine red: variant B, out through Dad's glass


def zoom_frame(club, pic, rect, u, plate_pic=None, lens=None):
    """one frame of the move: u=0 the whole club frame, u=1 the TV picture filling the frame.
    lens (variant B): the rect is a glass on the table, not the TV; the picture is its reflection, swollen and
    tinted by the drink while small, clean when it fills the frame, and invisible in the wide shot.
    plate_pic: the picture the club plate itself shows on its TV (default pic); the sheen is measured against it."""
    plate_pic = pic if plate_pic is None else plate_pic
    H, W = club.shape[:2]
    x, y, w, h = rect
    S = W / w
    s = S ** ease(u)                                     # zoom grows geometrically: even speed to the eye
    # one fixed point P that the zoom grows from: the screen lands exactly on the frame at s = S,
    # so the screen never leaves the frame on the way (x' = s (x - P) + P)
    px, py = S * x / (S - 1), S * y / (S - 1)
    M = np.float32([[s, 0, (1 - s) * px], [0, s, (1 - s) * py]])
    out = cv2.warpAffine(club, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    # the screen's rect in this output frame
    X0, Y0 = s * x + M[0, 2], s * y + M[1, 2]
    sw, sh = s * w, s * h
    if lens is not None:
        f = min(1.0, sw / W); g = 1 - f
        lp = bulge(pic, lens["bulge"] * g)
        lp = cv2.addWeighted(lp, 1 - 0.55 * g, np.full_like(lp, lens["tint"]), 0.55 * g, 0)
        A = np.float32([[sw / W, 0, X0], [0, sh / H, Y0]])
        hi = cv2.warpAffine(lp, A, (W, H), flags=cv2.INTER_AREA if sw < W else cv2.INTER_LINEAR)
        ell = np.zeros((H, W), np.uint8)                              # the bowl: an ellipse, soft-edged
        cv2.ellipse(ell, (W // 2, H // 2), (W // 2, H // 2), 0, 0, 360, 255, -1)
        mask = cv2.warpAffine(cv2.GaussianBlur(ell, (0, 0), 40), A, (W, H)).astype(np.float32) / 255
        k = float(np.clip((f - 0.6) / 0.4, 0, 1)); k = k * k * (3 - 2 * k)   # bowl while small, the full frame at the end
        rect_m = cv2.warpAffine(np.full((H, W), 255, np.uint8), A, (W, H)).astype(np.float32) / 255
        mask = mask * (1 - k) + rect_m * k
        a = (mask * (lens.get("ghost", 0.25) + (1 - lens.get("ghost", 0.25)) * ease(u)))[..., None]
        return (out * (1 - a) + hi * a).astype(np.uint8)
    lo = cv2.resize(cv2.resize(plate_pic, (max(1, int(round(w))), max(1, int(round(h)))), interpolation=cv2.INTER_AREA),
                    (W, H), interpolation=cv2.INTER_LINEAR)           # what the club already shows there, blown up
    A = np.float32([[sw / W, 0, X0], [0, sh / H, Y0]])
    hi = cv2.warpAffine(pic, A, (W, H), flags=cv2.INTER_AREA if sw < W else cv2.INTER_LINEAR)
    sheen = cv2.warpAffine(lo, A, (W, H))                            # same mapping of the low-res copy
    mask = cv2.warpAffine(np.full((H, W), 255, np.uint8), A, (W, H))
    mask = cv2.erode(mask, np.ones((3, 3), np.uint8))
    f = min(1.0, sw / W)                                             # how much of the frame the screen fills
    # glass sheen = club pixels minus the clean picture; it fades out as the screen fills the frame
    gloss = (out.astype(np.int16) - sheen.astype(np.int16)) * (1 - f)
    rep = np.clip(hi.astype(np.int16) + gloss, 0, 255).astype(np.uint8)
    a = (mask.astype(np.float32) / 255)[..., None]
    return (out * (1 - a) + rep * a).astype(np.uint8)


def _seq(x, k):
    """a still held, or a list of frames (its last one held)."""
    if isinstance(x, (list, tuple)):
        x = list(x)
        return (x + [x[-1]] * k)[:k]
    return [x] * k


def report(club_a, club_b, tv_frames, rect, plate_pic=None, timing=TIMING, tv_from_start=False, lens=None):
    """the whole report beat.
    club_a / club_b: one still each, or lists of frames (A's list covers the hold and the zoom in; B's the zoom out
    and the hold), so Father can count, the Client can talk and blink while the camera moves.
    tv_frames: a still or a clip. tv_from_start=False: the clip starts with the zoom in (the club TV holds its first
    frame in A, its last in B). True: the clip runs from the first frame of A to the last of B (a live TV)."""
    n = {k: int(round(v * FPS)) for k, v in timing.items()}
    total = sum(n.values())
    tv = list(tv_frames) if isinstance(tv_frames, (list, tuple)) else [tv_frames]
    if tv_from_start:
        tv = _seq(tv, total)
    else:
        mid = _seq(tv, n["zin"] + n["tv"] + n["zout"])
        tv = [mid[0]] * n["a"] + mid + [mid[-1]] * n["b"]
    A = _seq(club_a, n["a"] + n["zin"])
    B = _seq(club_b, n["zout"] + n["b"])
    fr = []
    for i in range(n["a"]):
        fr.append(zoom_frame(A[i], tv[i], rect, 0.0, plate_pic, lens))
    for i in range(n["zin"]):
        j = n["a"] + i
        fr.append(zoom_frame(A[j], tv[j], rect, (i + 1) / n["zin"], plate_pic, lens))
    t0 = n["a"] + n["zin"]
    fr += tv[t0:t0 + n["tv"]]
    t1 = t0 + n["tv"]
    for i in range(n["zout"]):
        fr.append(zoom_frame(B[i], tv[t1 + i], rect, 1 - (i + 1) / n["zout"], plate_pic, lens))
    for i in range(n["b"]):
        j = t1 + n["zout"] + i
        fr.append(zoom_frame(B[n["zout"] + i], tv[j], rect, 0.0, plate_pic, lens))
    return fr
