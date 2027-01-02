import cv2, numpy as np
GREEN = np.array([64, 177, 0], np.uint8)            # RGB (0,177,64)
yy, xx = np.mgrid[:1920, :1080]
R = {"gl": ((40, 690, 400, 850), 242), "gr": ((635, 690, 370, 850), 801)}
def father(im):
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    box = np.zeros((1920, 1080), bool); box[855:1560, 415:665] = True; box[990:1110, 660:975] = True
    coat = ((H <= 8) | (H >= 165)) & (S > 80) & (V > 40)
    hair = (S < 30) & (V > 120) & (V < 215) & (yy < 1010) & (xx > 430) & (xx < 650)
    face = (H >= 4) & (H <= 22) & (S > 60) & (V > 120) & (xx > 440) & (xx < 640)
    m = cv2.morphologyEx(((coat | hair | face) & box).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    ff = m.copy(); cv2.floodFill(ff, None, (0, 0), 1); m = m | (1 - ff)
    return cv2.dilate(m, np.ones((5, 5), np.uint8)) > 0
def guard(im, r, fat):
    x, y, w, h = r
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    gc = np.full((1920, 1080), cv2.GC_BGD, np.uint8); gc[y:y + h, x:x + w] = cv2.GC_PR_BGD
    inner = np.zeros_like(gc, bool); inner[y + 20:y + h - 10, x + 40:x + w - 40] = True
    suit = (V < 60) & (S < 70); skin = (H >= 4) & (H <= 22) & (S > 60) & (V > 110)
    gc[inner & (suit | skin)] = cv2.GC_PR_FGD
    core = np.zeros_like(inner); core[y + 80:y + h - 60, x + w // 2 - 50:x + w // 2 + 50] = True
    gc[core] = cv2.GC_FGD
    gc[fat] = cv2.GC_BGD
    bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
    cv2.grabCut(im, gc, None, bg, fg, 8, cv2.GC_INIT_WITH_MASK)
    m = ((gc == 1) | (gc == 3)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); j = 1 + np.argmax(st[1:, 4]); m = (lab == j).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    ff = m.copy(); cv2.floodFill(ff, None, (0, 0), 1); m = (m | (1 - ff)) > 0
    # stray set pieces beside the left guard's head (wall screen, portrait plate, frame corner)
    skinpx = (H >= 4) & (H <= 22) & (S > 60) & (V > 110)
    scr = np.zeros_like(m); scr[878:958, 100:182] = True; m[scr & ~skinpx] = False   # the screen; his cheek stays
    bits = np.zeros_like(m); bits[875:958, 318:348] = True; m[bits & ~((V < 60) & (S < 60))] = False
    for x0, y0, x1, y1 in [(0, 860, 118, 960), (420, 970, 450, 995), (395, 930, 445, 980), (430, 875, 495, 902), (630, 690, 672, 955), (672, 900, 700, 955)]:
        m[y0:y1, x0:x1] = False
    # the earpiece coil (thin, light) beside the head
    near = cv2.dilate(m.astype(np.uint8), np.ones((31, 31), np.uint8)) > 0
    box = np.zeros_like(m); box[y:y + 330, x:x + w] = True
    coil = near & box & (V > 150) & (S < 45) & ~m & ~fat
    cols = np.zeros_like(coil); cols[:, 134:160] = True; cols[:, 878:912] = True
    coil &= cols
    # the portrait's gold frame left of the right guard's head: only his dark hair may stand there
    gold = np.zeros_like(m); gold[690:960, 625:716] = True
    m[gold & ~((V < 60) & (S < 60))] = False
    m |= cv2.dilate(coil.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return m
def layer(im, mirror=True):
    out = np.zeros_like(im); out[:] = GREEN
    fat = father(im)
    for g, (r, ax) in R.items():
        m = guard(im, r, fat) & ~fat
        full, src = m, im.copy()
        if mirror:
            M = np.float32([[1, 0, 2 * ax - 1079], [0, 1, 0]])
            fi = cv2.warpAffine(im[:, ::-1], M, (1080, 1920)); fm = cv2.warpAffine(m[:, ::-1].astype(np.uint8), M, (1080, 1920)) > 0
            hole = fm & ~m & cv2.dilate(fat.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
            src[hole] = fi[hole]; full = m | hole
        out[full] = src[full]
    # the left guard's coil crosses the wall screen: its middle is taken from the right guard's coil, mirrored
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    seg = (hsv[878:958, 880:912, 2] > 150) & (hsv[878:958, 880:912, 1] < 45)
    src = im[878:958, 880:912][:, ::-1]; seg = seg[:, ::-1]
    cx = int(np.median(np.nonzero((hsv[840:878, 120:170, 2] > 150) & (hsv[840:878, 120:170, 1] < 45))[1])) + 120 if (
        ((hsv[840:878, 120:170, 2] > 150) & (hsv[840:878, 120:170, 1] < 45)).any()) else 146
    x0 = cx - 16
    reg = out[878:958, x0:x0 + 32]; reg[seg] = src[seg]
    return out
k0 = cv2.imread('/tmp/s5/fr/f001.png'); k2 = cv2.imread('/tmp/s5/fr/f028.png')
y0 = 640
cv2.imwrite('ctm_1_7_3q_work.png', cv2.resize(layer(k0)[y0:y0 + 608], (1920, 1080), interpolation=cv2.INTER_CUBIC))
a, b = layer(k0), layer(k2, mirror=False)
def head(im, x0, x1): return im[690:1050, x0:x1]
row = np.hstack([head(a, 110, 370), head(b, 110, 370), head(a, 665, 925), head(b, 665, 925)])
ref = np.zeros((1080, 1920, 3), np.uint8); ref[:] = GREEN
s = 1920 / row.shape[1] * 0.96; rr = cv2.resize(row, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
yq, xq = (1080 - rr.shape[0]) // 2, (1920 - rr.shape[1]) // 2
ref[yq:yq + rr.shape[0], xq:xq + rr.shape[1]] = rr
cv2.imwrite('ctm_1_7_3q_ref.png', ref)
cv2.imwrite('/tmp/s5/sheet.png', np.vstack([cv2.resize(cv2.imread('ctm_1_7_3q_work.png'), (960, 540)), cv2.resize(ref, (960, 540))]))
