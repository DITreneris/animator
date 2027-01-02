"""2 Jan (his word): the empty plate before the cut goes from k03 and k04 (his Gemini edits of the film crop).
Per frame the Gemini counter goes over the plate's oval only where the frame still shows the reference crop there,
so a hand that moves over it stays in front."""
import cv2, numpy as np
D = '/home/claude/e06g/'
ORG = {3: (408, 1274), 4: (574, 1136)}          # the crop's corner in the 1080 film frame (420 x 300)
_C = {}
OVAL = {3: ((211, 155), (64, 19)), 4: ((210, 158), (98, 24))}

def _load(k):
    if k in _C: return _C[k]
    ref = cv2.imread(D + f'plate_ref_k{k:02d}.png'); g = cv2.imread(D + f'gem_plate_k{k:02d}_v1.png')
    g = cv2.resize(g, (420, 300), interpolation=cv2.INTER_AREA)
    G = cv2.cvtColor(g, cv2.COLOR_BGR2GRAY).astype(np.float32); R = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY).astype(np.float32)
    plate = np.zeros(ref.shape[:2], np.uint8)                           # the plate, measured on the crop (centre, half axes), grown for rim and outline
    (cx, cy), (ax, ay) = OVAL[k]
    cv2.ellipse(plate, (cx, cy), (ax + 8, ay + 8), 0, 0, 360, 1, -1)
    m = np.ones(R.shape, np.uint8); m[cv2.dilate(plate, np.ones((31, 31), np.uint8)) > 0] = 0
    W = np.eye(2, 3, dtype=np.float32)
    _, W = cv2.findTransformECC(R, G, W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 5)
    g = cv2.warpAffine(g, W, (420, 300), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    _C[k] = (ref.astype(np.int16), g, plate); return _C[k]

def fix(im, k):
    if k not in ORG: return im
    ref, g, plate = _load(k); s = im.shape[1] / 1080.0
    x0, y0 = ORG[k]; X0, Y0 = int(round(x0 * s)), int(round(y0 * s)); w, h = int(round(420 * s)), int(round(300 * s))
    if s != 1.0:
        ref_ = cv2.resize(ref.astype(np.uint8), (w, h), interpolation=cv2.INTER_AREA).astype(np.int16)
        g_ = cv2.resize(g, (w, h), interpolation=cv2.INTER_AREA); p_ = cv2.resize(plate, (w, h), interpolation=cv2.INTER_NEAREST)
    else:
        ref_, g_, p_ = ref, g, plate
    o = im.copy(); R = o[Y0:Y0 + h, X0:X0 + w]
    hv = cv2.cvtColor(R, cv2.COLOR_BGR2HSV).astype(int)
    china = (R.min(2) > 170) & (hv[..., 1] < 45)                         # plate showing where the reference had his fingers over it
    same = ((np.abs(R.astype(np.int16) - ref_).max(2) < 40) | china) & (p_ > 0)
    same = cv2.morphologyEx(same.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    a = cv2.GaussianBlur(same.astype(np.float32), (5, 5), 0)[..., None] * (p_[..., None] > 0)
    R[:] = (g_ * a + R * (1 - a)).astype(np.uint8)
    return o
