# E06 k18: Don's recovery, faces from Don's face library v2 (don_gemini/library_v2/faces/cut) on the scared k11 Don.
# scared (his own) -> 21.95 ping: eyes to the window (93) -> 22.35 double take (115) -> 22.65 grin (96) -> 22.9 hand up (k11b pose)
import cv2, numpy as np
L = '/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/'
K11 = cv2.imread('/home/claude/e06g/e06_k11_contract_v7.png')
EYE_C, EYE_SP, TILT = np.array([230.5, 1087.5]), 64.0, -11.7     # k11 Don: eye centre, eye spacing, head tilt
WINDOW_LEFT = True


def lib(i):
    a = cv2.imread(L + f'{i}.png', cv2.IMREAD_UNCHANGED); m = a[..., 3] > 40
    w = (m & (a[..., :3].min(2) > 200)).astype(np.uint8); n, l, st, c = cv2.connectedComponentsWithStats(w)
    big = sorted([j for j in range(1, n) if st[j, 4] > 300], key=lambda j: -st[j, 4])[:2]
    eyes = sorted([c[j] for j in big], key=lambda p: p[0])
    # where do the pupils look? dark pixels inside each eye's box
    dx = 0
    for j in big:
        x, y, ww, hh = st[j, :4]; box = a[y:y + hh, x:x + ww]; d = (box[..., 3] > 40) & (box[..., :3].max(2) < 90)
        ys, xs = np.nonzero(d)
        if len(xs): dx += xs.mean() - ww / 2
    if (dx > 0) == WINDOW_LEFT:                                       # turn it so he looks at the window
        a = a[:, ::-1].copy(); W = a.shape[1]; eyes = [np.array([W - 1 - e[0], e[1]]) for e in eyes[::-1]]
    return a, (eyes[0] + eyes[1]) / 2, np.linalg.norm(eyes[1] - eyes[0])


def erase_face(img):
    o = img.copy(); f = img.astype(int)
    sk = (np.abs(f - [165, 195, 245]).max(2) < 34).astype(np.uint8)
    n, l, st, c = cv2.connectedComponentsWithStats(sk)
    j = max(range(1, n), key=lambda j: st[j, 4] if 100 < c[j][0] < 350 and 1000 < c[j][1] < 1200 else 0)
    cs, _ = cv2.findContours((l == j).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    head = np.zeros(img.shape[:2], np.uint8); cv2.drawContours(head, [cv2.convexHull(max(cs, key=len))], -1, 1, -1)
    head = cv2.erode(head, np.ones((9, 9), np.uint8))               # stay inside the head's own outline
    skin = np.median(f[(head > 0) & (sk > 0)], 0)
    yy = np.arange(img.shape[0])[:, None]
    lighter = (f >= skin - 6).all(2) & (f.max(2) - f.min(2) > 14)     # the shine is lighter PINK skin: it stays (eye whites are not pink)
    grey = (f.max(2) - f.min(2) < 28) & (f.max(2) > 90) & (f.max(2) < 225)   # the headset stays (white is not grey)
    hole = (head > 0) & (np.abs(f - skin).max(2) > 28) & ~lighter & ~grey
    hole[1085:1190, :168] = False                                      # the headset's earcup
    hole = cv2.dilate(hole.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (head > 0)
    o[hole] = skin.astype(np.uint8)
    global HEAD
    HEAD = cv2.dilate(head, np.ones((5, 5), np.uint8))           # the head inside its outline, for clipping the face
    return o


def faced(i):
    a, ec, sp = lib(i)
    s = EYE_SP / sp * 1.25                                         # his eyes are drawn big
    M = cv2.getRotationMatrix2D(tuple(ec), TILT, s); M[:, 2] += EYE_C - ec
    base = erase_face(K11)
    rgb = cv2.warpAffine(np.ascontiguousarray(a[..., :3]), M, (1080, 1920), flags=cv2.INTER_CUBIC)
    al = (cv2.warpAffine(a[..., 3], M, (1080, 1920)).astype(np.float32) / 255 * cv2.dilate(HEAD, np.ones((5, 5), np.uint8)))[..., None]
    return (rgb * al + base * (1 - al)).astype(np.uint8)


SEQ = [(21.95, 93), (22.35, 115), (22.65, 96)]
_C = {}


def don11(t):
    face = None
    for t0, i in SEQ:
        if t >= t0: face = i
    if face is None: return K11
    if face not in _C: _C[face] = faced(face)
    return _C[face]
