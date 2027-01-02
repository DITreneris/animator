# E06 cuts, batch 2: k01 rose, k05 mic, k06 stain. Code only, from the approved frames.
import cv2, numpy as np
from stage1 import sprite, put, ease, fall, solid, comp_box, P

D = '/home/claude/e06g/'
def rd(f): return cv2.imread(D + f + '.png')
def main_part(m, minA=300):
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), 8)
    if n < 2: return m
    keep = [i for i in range(1, n) if st[i, 4] >= minA] or [1 + int(np.argmax(st[1:, 4]))]
    return np.isin(lab, keep).astype(np.uint8)
def biggest(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), 8)
    return (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)

# ---------- k01 rose: 0.0-0.6, the head flies up off the stem and tumbles; petal drifts ----------
K1 = rd('e06_k01_snip_v1')
_bg = np.median(K1[:, 1000:1075], axis=1).astype(np.uint8)          # flat green per row
BG1 = np.repeat(_bg[:, None, :], K1.shape[1], 1)
_d1 = (np.abs(K1.astype(int) - BG1.astype(int)).max(2) > 35).astype(np.uint8)
def _box(m, b): o = np.zeros_like(m); x0, y0, x1, y1 = b; o[y0:y1, x0:x1] = m[y0:y1, x0:x1]; return o
ROSE_M = solid(biggest(cv2.morphologyEx(_box(_d1, (250, 230, 710, 770)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))))
PET_M = solid(biggest(_box(_d1, (870, 580, 1000, 720))))
ROSE, ROSE_C = sprite(K1, ROSE_M); PET, PET_C = sprite(K1, PET_M)
_d1s = (np.abs(K1.astype(int) - BG1.astype(int)).max(2) > 18).astype(np.uint8)
_n, _lab, _st, _ = cv2.connectedComponentsWithStats(_d1, 8)
SCIS1 = (_lab == _lab[900, 640]) if _lab[900, 640] else np.zeros(_d1.shape, bool)
for _p in ((560, 1000), (700, 900), (740, 820)):
    if _lab[_p[1], _p[0]]: SCIS1 |= _lab == _lab[_p[1], _p[0]]
_clear = (cv2.dilate(_box(_d1s, (190, 200, 788, 790)) | PET_M, np.ones((11, 11), np.uint8)).astype(bool)) & ~cv2.dilate(SCIS1.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
K1_BASE = K1.copy(); K1_BASE[_clear] = BG1[_clear]                  # no rose, no swoosh arcs, no petal
CUT1 = (790, 975)                                                    # top of the stem that stays in her hand
STEM_LOW = (690, 745)                                                # bottom of the flying stem as drawn
def k01(t):
    u = t; o = K1_BASE.copy()
    # pop off the stem: from the cut to the drawn spot in 0.2 s (ease out), then rise slowly and tumble back
    a = 1 - (1 - min(u / 0.2, 1)) ** 2
    dx, dy = (CUT1[0] - STEM_LOW[0]) * (1 - a), (CUT1[1] - STEM_LOW[1]) * (1 - a)
    if u > 0.2:
        v = (u - 0.2) / 0.4; dx += -25 * v; dy += -45 * v + 60 * v * v
    ang = 12 * (1 - a) - 40 * max(0.0, u - 0.05) / 0.55
    o = put(o, ROSE, (ROSE_C[0] + dx, ROSE_C[1] + dy), ang)
    # petal: leaves the cut with the head, then floats down with a wobble
    p = min(u / 0.15, 1)
    px = CUT1[0] + (PET_C[0] - CUT1[0]) * ease(p) + 20 * max(0, u - 0.15)
    py = CUT1[1] - 40 + (PET_C[1] - CUT1[1] + 40) * ease(p) + 120 * max(0, u - 0.15) ** 1.5
    o = put(o, PET, (px, py), 25 * np.sin(u * 14))
    return o

# ---------- k05 mic: 6.5 SNIP at the headset, the mic tumbles down, taps the counter (6.8), bounces once ----------
K4 = rd('e06_k04_point_v5'); K5 = rd('e06_k05_mic_v7')
_d5 = (np.abs(K4.astype(int) - K5.astype(int)).max(2) > 60).astype(np.uint8)
MIC_M = solid(biggest(cv2.morphologyEx(_box(_d5, (470, 1180, 620, 1440)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))))
_kf = K5.astype(int); _brown = (_kf[..., 2] - _kf[..., 0] > 22)      # red over blue: wood, skin
MIC_M = solid(biggest((MIC_M.astype(bool) & ~_brown).astype(np.uint8)))
MIC, MIC_C = sprite(K5, MIC_M)
_lines = _box(_d5, (470, 1180, 620, 1300)) & (1 - MIC_M)              # the drawn speed lines
_g5 = cv2.dilate(MIC_M | _lines, np.ones((7, 7), np.uint8)).astype(bool)
_g5[1436:] = False                                                   # leave k05's counter (k04 still has the plate)
K5_BASE = K5.copy(); K5_BASE[_g5] = K4[_g5]
_low = cv2.dilate(MIC_M, np.ones((7, 7), np.uint8)).astype(bool); _low[:1436] = False
K5_BASE = cv2.inpaint(K5_BASE, _low.astype(np.uint8), 5, cv2.INPAINT_TELEA)
# 1 Jan: k04's plate rim came in with the patch under Don's fingers (a grey crescent): the counter's wood there instead
_kb = K5_BASE.astype(int); _pl = np.zeros(K5_BASE.shape[:2], bool); _pl[1428:1437, 528:588] = True
_pl &= (_kb[..., 0] > 60) & (_kb[..., 2] < 205) & (_kb[..., 2] - _kb[..., 0] < 55)   # greyish rim: more blue than wood, less red than skin
K5_BASE = K5_BASE.copy(); _ys, _xs = np.nonzero(_pl); K5_BASE[_ys, _xs] = K5_BASE[_ys, 515]   # the counter's own edge profile, from left of the hand
HEAD5 = (575, 1040)                                                  # where k04 has it: off the ear, toward Flora
# 30 Dec: k04 drew TWO mics (the canon one standing up off the ear, as in k03, and a second boom across to Flora's cheek).
# k04 keeps only the canon one; at the CHIK Flora cuts it at the base and THAT one falls in k05.
_d45 = (np.abs(K4.astype(int) - K5_BASE.astype(int)).max(2) > 40).astype(np.uint8)
_hb = _d45.copy(); _hb[:1066] = 0; _hb[1122:] = 0; _hb[:, :536] = 0; _hb[:, 642:] = 0
K4_ONE = cv2.dilate(_hb, np.ones((5, 5), np.uint8)).astype(bool)        # the second boom and its foam ball
_up = _d45.copy(); _up[:955] = 0; _up[1108:] = 0; _up[:, :498] = 0; _up[:, 562:] = 0
_up = solid(biggest(cv2.morphologyEx(_up, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))))
_up[K4_ONE] = 0
UPMIC, UPMIC_C = sprite(K4, _up)                                         # the canon mic, ball on top
def k04fix(im):
    o = im.copy(); o[K4_ONE] = K5_BASE[K4_ONE]
    return o
# Don's pointing arm in k05 (same pose and shoulder as k04): two thrusts on "shop" and "every phone"
SHOULDER5 = (318, 1150)
ARM5_M = comp_box(K5_BASE, (20, 1030, 330, 1240)); ARM5_M[:, 316:] = 0
_f5 = K5_BASE.astype(int); _navy5 = ((_f5[..., 0] - _f5[..., 2] > 25) & (_f5.max(2) > 50)).astype(np.uint8)
ARM5_M[cv2.dilate(_navy5, np.ones((9, 9), np.uint8)) > 0] = 0
ARM5_M = solid(cv2.morphologyEx(ARM5_M, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)))
def _keys(u, ks):
    v = ks[0][1]
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if a <= u <= b: return va + (vb - va) * ease((u - a) / (b - a))
        if u > b: v = vb
    return v
def arm5(base, t):
    ang = 0.0
    for t0 in (7.3, 8.0):                                            # back, thrust, overshoot, settle (0.7 s each)
        u = t - t0
        if 0 <= u <= 0.7: ang = _keys(u, [(0.0, 0), (0.22, 16), (0.47, -10), (0.6, 2), (0.7, 0)])
    if abs(ang) < 0.1: return base
    import acting
    return acting.swing(base, ARM5_M, SHOULDER5, ang)
def k05(t):
    u = t - 6.5; o = arm5(K5_BASE, t)
    EDGE = (560, 1420)                                                # the counter's top left corner, the 7.10 tap
    if u < 0.15:                                                     # snipped at the base: hangs a beat, tips toward Flora
        return put(o, UPMIC, UPMIC_C, -10 * np.sin(u / 0.15 * np.pi / 2) + 3 * np.sin(u * 60))
    u -= 0.15
    if u < 0.45:                                                     # drops, turning slowly, onto the corner
        f = fall(u, 0.45)
        c = (UPMIC_C[0] + (EDGE[0] - UPMIC_C[0]) * f, UPMIC_C[1] + (EDGE[1] - 60 - UPMIC_C[1]) * f)
        return put(o, UPMIC, c, -10 - 35 * f)
    u -= 0.45
    if u < 0.06:                                                     # tap: glances off the corner
        return put(o, UPMIC, (EDGE[0] - 4, EDGE[1] - 56), -45 + 25 * u / 0.06, 1.0, 0.95)
    import hitlines as HL
    o = HL.ticks(o, (EDGE[0] - 10, EDGE[1] - 20), u, up=(-0.3, -1))   # 1 Jan: the tap is seen, not only heard
    u -= 0.06
    REST = (EDGE[0] + 95, EDGE[1] - 12)                              # 1 Jan (cold viewers missed the mic): it stays ON the counter, in sight
    if u < 0.22:                                                     # small hop along the top, turning flat
        f = u / 0.22
        return put(o, UPMIC, (EDGE[0] - 4 + (REST[0] - EDGE[0] + 4) * f, EDGE[1] - 56 + (REST[1] - EDGE[1] + 56) * f - 38 * np.sin(np.pi * f)), -20 - 70 * f)
    u -= 0.22
    o = HL.ticks(o, (REST[0], REST[1] + 8), u, up=(0, -1))
    if u < 0.06: return put(o, UPMIC, (REST[0], REST[1] + 3), -90, 1.06, 0.9)
    return put(o, UPMIC, REST, -90)

# ---------- k06 stain: 9.8 SNIP, the cut patch pops in Flora's fingers, her scissors snap shut-open ----------
K6 = rd('e06_k06_stain_v6')
PATCH6 = (650, 1230, 770, 1360)                                      # patch and the fingers that hold it
SCIS6 = (480, 1060, 600, 1240)                                       # scissors and the hand on them
def region_pop(o, src, box, s, dx=0, dy=0):
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    piece = src[y0:y1, x0:x1]; h, w = piece.shape[:2]
    M = np.float32([[s, 0, cx - w / 2 * s + dx], [0, s, cy - h / 2 * s + dy]])
    rgb = cv2.warpAffine(piece, M, (o.shape[1], o.shape[0]), borderMode=cv2.BORDER_REPLICATE)
    al = np.zeros(piece.shape[:2], np.float32); al[6:-6, 6:-6] = 1; al = cv2.GaussianBlur(al, (11, 11), 0)
    a = cv2.warpAffine(al, M, (o.shape[1], o.shape[0]))[..., None]
    return (rgb * a + o * (1 - a)).astype(np.uint8)
def k06(t):
    u = t - 9.8; o = K6.copy()
    # (the old 3-frame scissors kick is gone: scissors.py now shuts the blade on the CHIK)
    if u < 0.25:                                                     # patch appears big and settles: 1.15 -> 0.97 -> 1
        v = u / 0.25; s = 1 + 0.15 * (1 - v) ** 2 - 0.08 * np.sin(np.pi * v) * (v > 0.5)
        o = region_pop(o, K6, PATCH6, s)
    return o

def frame(k, t):
    return {1: k01, 5: k05, 6: k06}[k](t)
