"""Tomas's take e03_napkin_take1.mp4: from frame 19 Gemini gives Ruby another ponytail and Sofia blue eyes. Here her own hair (the start frame) is laid back on the tracked head,
behind everybody; the wrong ponytail goes to the set behind it; Sofia's irises go dark.   fixed(i) -> the 720x1280 frame."""
import cv2, functools, numpy as np
V_ = "/home/claude/ag/out/e03/gemini_video/"; once = functools.lru_cache(maxsize=None)
@once
def vid(n):
    c = cv2.VideoCapture(V_ + n); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
@once
def start(): return cv2.resize(cv2.imread(V_ + "e03_start_napkin_hug.png"), (720, 1280), interpolation=cv2.INTER_AREA)
def hsv(a): return cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(int)
def hairmask(a): h = hsv(a); return ((h[..., 0] >= 3) & (h[..., 0] <= 13) & (h[..., 1] > 150) & (h[..., 2] > 85) & (h[..., 2] < 235))
SIFT = cv2.SIFT_create(1500, contrastThreshold=.015)
@once
def ref(): m = np.zeros((1280, 720), np.uint8); cv2.ellipse(m, (475, 365), (92, 85), 0, 0, 360, 255, -1); return SIFT.detectAndCompute(start(), m)
@once
def track(i):
    k0, d0 = ref(); k, d = SIFT.detectAndCompute(vid("e03_napkin_take1.mp4")[i], None); g = [a for a, b in cv2.BFMatcher().knnMatch(d0, d, k=2) if a.distance < .75 * b.distance]
    return cv2.estimateAffinePartial2D(np.float32([k0[a.queryIdx].pt for a in g]), np.float32([k[a.trainIdx].pt for a in g]), ransacReprojThreshold=2.5)[0]
@once
def hair():
    """her hair in the start frame: (mask of the hair with its outline)"""
    m = hairmask(start()).astype(np.uint8); m[:, :312] = 0; m[:, 592:] = 0; m[:222] = 0; m[596:] = 0
    f = np.zeros_like(m); cv2.ellipse(f, (475, 368), (88, 72), 0, 0, 360, 1, -1); m[f > 0] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, L, S, _ = cv2.connectedComponentsWithStats(m); m = np.isin(L, [k for k in range(1, n) if S[k, 4] > 300]).astype(np.uint8); m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    h = hsv(start()); e = ((h[..., 0] >= 12) & (h[..., 0] <= 26) & (h[..., 1] > 150)).astype(np.uint8); e[:, :552] = 0; e[:, 596:] = 0; e[:378] = 0; e[448:] = 0; e = cv2.morphologyEx(e, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); return m | cv2.dilate(e, np.ones((5, 5), np.uint8))
@once
def sprite():
    """her own hair and earring from the start frame, cut exactly on their ink: only hair, gold and the outline touching them"""
    a = start(); h = hsv(a); z = np.zeros(a.shape[:2], bool); z[222:596, 312:598] = True; f = np.zeros(a.shape[:2], np.uint8); cv2.ellipse(f, (475, 368), (86, 70), 0, 0, 360, 1, -1)
    hr = (hairmask(a) & z & (f == 0)).astype(np.uint8); hr = cv2.morphologyEx(hr, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, L, S, _ = cv2.connectedComponentsWithStats(hr); hr = np.isin(L, [k for k in range(1, n) if S[k, 4] > 200])
    e = ((h[..., 0] >= 12) & (h[..., 0] <= 26) & (h[..., 1] > 165)) | ((h[..., 0] > 150) & (h[..., 1] > 130)); y = np.zeros_like(z); y[378:448, 548:592] = True; e = (e & y); n, L, S, _ = cv2.connectedComponentsWithStats(cv2.dilate(e.astype(np.uint8), np.ones((5, 5), np.uint8))); e &= L == 1 + S[1:, 4].argmax()
    el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)); hc = cv2.morphologyEx(hr.astype(np.uint8), cv2.MORPH_CLOSE, el(9)) & (f == 0).astype(np.uint8); hc = (cv2.GaussianBlur(hc * 255, (0, 0), 1.6) > 127).astype(np.uint8); o = cv2.dilate(hc, el(9)) & (f == 0).astype(np.uint8)
    ec = cv2.morphologyEx(e.astype(np.uint8), cv2.MORPH_CLOSE, el(5)); eo = cv2.dilate(ec, el(7)); c = a.copy(); c[((o > 0) & (hc == 0)) | ((eo > 0) & (ec == 0) & (hc == 0))] = (22, 24, 34); u = cv2.dilate(((o | eo) > 0).astype(np.uint8), el(5)); c[(u > 0) & ((o | eo) == 0) & (f == 0)] = (22, 24, 34); return c, cv2.GaussianBlur((o | eo) * 255, (0, 0), .9)
def sofia(a):
    """Sofia in this frame, by her own colours inside her own outline"""
    h = hsv(a); ink = cv2.dilate((h[..., 2] < 60).astype(np.uint8), np.ones((2, 2), np.uint8)); _, L = cv2.connectedComponents((ink == 0).astype(np.uint8), connectivity=4); m = np.zeros(ink.shape, np.uint8)
    for x, y in ((190, 470), (240, 460), (190, 310), (190, 335), (150, 330), (250, 350)):
        k = (L == L[y, x]) & (L[y, x] > 0)
        if 60 < k.sum() < 60000: m |= k.astype(np.uint8)
    c, _ = cv2.findContours(cv2.dilate(m, np.ones((5, 5), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.drawContours(m, c, -1, 1, -1); return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
def plate(): return vid("e03_hug_take1.mp4")[40]
DBG = None
def side_(M, XX, YY): Mi = cv2.invertAffineTransform(M); return Mi[0, 0] * XX + Mi[0, 1] * YY + Mi[0, 2] < 392
def fixed(i):
    a = vid("e03_napkin_take1.mp4")[i].copy(); h = hsv(a); z = np.zeros(a.shape[:2], bool); z[300:440, 60:330] = True; b = z & (h[..., 0] > 85) & (h[..., 0] < 118) & (h[..., 1] > 55); b = cv2.dilate(b.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & z & (h[..., 1] > 30); b = cv2.GaussianBlur(cv2.morphologyEx(b.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) * 255, (0, 0), 1)[..., None] / 255.; a = (a * (1 - b) + np.float32((24, 22, 34)) * b).astype(np.uint8); h = hsv(a)
    if i <= 18: return a
    M = track(i); T = lambda x, y: M @ np.array([x, y, 1.]); H_ = cv2.warpAffine(sprite()[1], M, (720, 1280), flags=cv2.INTER_LINEAR); S = cv2.warpAffine(sprite()[0], M, (720, 1280), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); hm = hairmask(a); cx, cy = T(475, 368); YY, XX = np.mgrid[0:1280, 0:720]
    dress = (h[..., 0] >= 17) & (h[..., 0] <= 28) & (h[..., 1] > 60) & (h[..., 2] > 170) & (YY > cy + 72) & ((XX > cx - 120) | ((h[..., 1] < 118) & (XX > 318))); skin = (h[..., 0] >= 6) & (h[..., 0] <= 17) & (h[..., 1] > 60) & (h[..., 1] < 160) & (h[..., 2] > 185); wine = ((h[..., 0] > 160) | (h[..., 0] < 3)) & (h[..., 1] > 120) & (h[..., 2] < 150) & (YY > cy + 100)
    so = np.zeros((1280, 720), np.uint8); q = 0 if i < 72 else 12; so |= sofia(vid("e03_napkin_take1.mp4")[i]); cv2.fillPoly(so, [np.int32([(0, 505), (262, 505), (288, 522), (299, 560), (303, 700), (0, 700)])], 1)
    body = cv2.morphologyEx(((dress | skin | wine) & (so == 0)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); body = cv2.morphologyEx(body, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, L, st, _ = cv2.connectedComponentsWithStats(body); x, y = T(475, 500); body = (L == np.bincount(L[int(y) - 25:int(y) + 25, int(x) - 40:int(x) + 40].ravel()).argmax()).astype(np.uint8); body &= ~((XX > cx + 128) & (YY < cy + 118)).astype(np.uint8) & 1
    face = np.zeros_like(body); cv2.ellipse(face, (int(cx), int(cy)), (94, 84), 0, 0, 360, 1, -1); body = cv2.dilate(body, np.ones((9, 9), np.uint8)) & ~(hm & (XX > cx + 60)).astype(np.uint8) & 1
    n, L, st, _ = cv2.connectedComponentsWithStats((body == 0).astype(np.uint8), connectivity=4); body |= np.isin(L, [k for k in range(1, n) if st[k, 4] < 700]).astype(np.uint8)        # the watch's dial and hands are not holes
    win = ((h[..., 0] >= 17) & (h[..., 0] <= 27) & (h[..., 1] > 112) & (h[..., 2] > 200) & (XX > 262) & (XX < 318) & (YY > 482) & (YY < 526)).astype(np.uint8); win = cv2.morphologyEx(win, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); win = cv2.dilate(win, np.ones((7, 7), np.uint8)) & (~skin | (win > 0)).astype(np.uint8); ink_ = (h[..., 2] < 80) & (h[..., 1] < 140) & ~((h[..., 0] > 118) & (h[..., 1] > 55)); body &= (1 - win) | ink_.astype(np.uint8)
    g = (((XX > cx + 60) & (YY < cy + 270)) | (YY < cy - 84)) & (XX > cx - 60) & (so == 0) & (body == 0) & (face == 0); w = cv2.GaussianBlur(g.astype(np.uint8) * 255, (0, 0), .8)[..., None] / 255.; a2 = (a * (1 - w) + plate() * w).astype(np.uint8)
    c0 = vid("e03_napkin_take1.mp4")[84][:, 318:326].mean(1).astype(np.uint8)[:, None].repeat(720, 1); lf = (XX > cx - 140) & (XX <= cx - 60) & (YY > 224) & (YY < cy - 72) & (so == 0); a2[lf] = c0[lf]        # what Gemini's hair leaves above her own
    if i <= 50: sp = np.zeros((1280, 720), np.uint8); cv2.circle(sp, (486, 441), 6, 1, -1); a2 = cv2.inpaint(a2, sp, 3, cv2.INPAINT_TELEA)        # a crumb of Gemini's earring
    if DBG is not None: DBG.append((so.copy(), body.copy(), side_(M, XX, YY), H_.copy()))
    # the lock on the left hangs behind everybody: right of Sofia, and never over Ruby's arm
    Mi = cv2.invertAffineTransform(M); side = Mi[0, 0] * XX + Mi[0, 1] * YY + Mi[0, 2] < 392; ok = ~side | ((so == 0) & (body == 0) & ((i >= 58) | (YY < 520))); ok = cv2.GaussianBlur(ok.astype(np.uint8) * 255, (0, 0), .7) / 255.; m = (H_ / 255. * ok)[..., None]; return (a2 * (1 - m) + S * m).astype(np.uint8)
if __name__ == "__main__":
    r = [cv2.resize(fixed(i)[190:640, 60:720], (660, 450)) for i in (24, 34, 46, 50, 60, 62, 72, 84)]; cv2.imwrite("/tmp/nap/fx.jpg", np.vstack([np.hstack(r[k:k + 2]) for k in range(0, 8, 2)]), [1, 90])
