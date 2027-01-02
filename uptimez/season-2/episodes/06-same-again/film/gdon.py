# E06 k11 + k18: Don from his Gemini clip on green (Don_K11.mp4, 30 Dec, from gem_green/don_k11_green.png).
# One take carries both shots: the flinch (k11), trembling, then he sees the buyer and waves (k18).
# The clip's figure sits on our green picture within a pixel, so clip -> film is the same move as
# green picture -> k11 sprite: x = 93 + (gx - 800) / 0.9, y = 925 + (gy - 255) / 0.9.
import cv2, numpy as np, glob
D = "/home/claude/e06g/"
FR = sorted(glob.glob(D + "gem_green/clip/*.png"))          # 144 frames, 24 fps (ffmpeg from the mp4)
BAD = {72, 73, 74, 75}                                         # 0-based: blank face while it turns
S = 1 / 0.9; OX, OY = 93 - 800 * S, 925 - 255 * S
M = np.float32([[S, 0, OX], [0, S, OY]])
_C = {}

def key(i):
    if i in _C: return _C[i]
    im = cv2.imread(FR[i]); f = im.astype(np.float32)
    gd = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    gd = cv2.GaussianBlur(gd, (0, 0), 1.2)                 # colour is stored at half size: smooth before cutting
    a = np.clip(1 - (gd - 25) / 55, 0, 1)
    hard = (a > 0.5).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(hard)
    big = np.argmax(st[1:, 4]) + 1
    body = (l == big).astype(np.uint8)
    c, _ = cv2.findContours(body, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    solid = np.zeros_like(body); cv2.drawContours(solid, c, -1, 1, -1)     # holes (the sock spot) filled
    a = np.where(solid > 0, np.maximum(a, (cv2.erode(solid, np.ones((5, 5), np.uint8)) > 0).astype(np.float32)), 0)
    inner = ((solid > 0) & (gd > 30)).astype(np.uint8)            # green inside him (the sock spot): painted from around it
    if inner.any(): f = cv2.inpaint(im, cv2.dilate(inner, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA).astype(np.float32)
    rgb = f.copy(); rgb[..., 1] = np.minimum(rgb[..., 1], np.maximum(rgb[..., 0], rgb[..., 2]) + 12)   # no green on the edge
    _C[i] = (rgb, a)
    ints = [k for k in _C if isinstance(k, int)]
    if len(ints) > 8: _C.pop(ints[0])
    return _C[i]

# the take is drawn on 4s-5s (a new drawing every 4-5 frames): find the drawings and tween between close ones
def _keys():
    if 'keys' in _C: return _C['keys']
    p = None; ks = []
    for i, f in enumerate(FR):
        g = cv2.cvtColor(cv2.resize(cv2.imread(f), (480, 270)), cv2.COLOR_BGR2GRAY).astype(float)
        if p is None or np.abs(g - p).mean() > 0.3: ks.append(i)
        p = g
    _C['keys'] = [k for k in ks if k not in BAD]; return _C['keys']

def _warp(img, flow, s):
    h, w = flow.shape[:2]; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(img, gx + flow[..., 0] * s, gy + flow[..., 1] * s, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def tween(c):
    """(rgb, alpha) at take time c: between two neighbouring drawings by optical flow when they are close
    (trembling, the wave), held on the earlier one when the pose jumps (the turn)."""
    ks = _keys(); x = c * 24
    a = max([k for k in ks if k <= x] or [ks[0]]); nb = [k for k in ks if k > a]
    if not nb: return key(a)
    b = nb[0]; u = (x - a) / (b - a)
    A, aa = key(a); B, ab = key(b)
    if u < 0.08: return A, aa
    ga = cv2.cvtColor(A.astype(np.uint8), cv2.COLOR_BGR2GRAY); gb = cv2.cvtColor(B.astype(np.uint8), cv2.COLOR_BGR2GRAY)
    if np.abs(cv2.resize(ga, (480, 270)).astype(float) - cv2.resize(gb, (480, 270))).mean() > 2.6: return A, aa
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    fab = dis.calc(ga, gb, None); fba = dis.calc(gb, ga, None)
    Aw = _warp(A, fba, u); Bw = _warp(B, fab, 1 - u)      # backward warps: A moved u of the way, B moved back 1-u
    aw = _warp(aa, fba, u); bw = _warp(ab, fab, 1 - u)
    return Aw * (1 - u) + Bw * u, aw * (1 - u) + bw * u

def idx(c):
    i = int(round(c * 24))
    i = min(max(i, 0), len(FR) - 1)
    while i in BAD: i += 1
    return i

def clip_time(k, t):
    if k == 11:
        return (t - 19.8) * 0.9                              # flinch 0-1.0 s of the take
    u = t - 20.9
    if u < 1.85: return 1.0 + u * 1.95 / 1.85                # trembling, eyes on Flora
    if u < 2.35: return 2.95 + (u - 1.85) * 1.2              # he hears the door, turns, grins
    return 3.55 + (u - 2.35)                                 # the wave

DX18 = 0       # k18: same spot as k11 (a step right put him in front of the counter)

def over(base, k, t, shadow=None):
    rgb, a = tween(clip_time(k, t))
    h, w = base.shape[:2]
    Mk = M.copy(); Mk[0, 2] += DX18 if k == 18 else 0
    rw = cv2.warpAffine(rgb, Mk, (w, h), flags=cv2.INTER_AREA)
    aw = cv2.warpAffine(a, Mk, (w, h), flags=cv2.INTER_LINEAR)[..., None]
    o = base.astype(np.float32)
    if shadow is not None: o = o * (1 - 0.0) + 0          # base already carries his floor shadow
    return (rw * aw + o * (1 - aw)).clip(0, 255).astype(np.uint8)
