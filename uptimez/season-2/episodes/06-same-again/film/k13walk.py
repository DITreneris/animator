# E06 k13: Don struts out to the left, from the Runway take (rw_k13/take1.mp4, 24 fps, his 128 credits, 30 Dec).
# The take is keyed off its green and laid, registered to Don's own place (rw_k13/M.npy, SIFT on frame 1), over k13 with the old Don taken out.
import cv2, numpy as np, glob
import k13head as KH
import hole_live as HL

D = '/home/claude/e06g/'
M = np.load(D + 'rw_k13/M.npy')
FR = sorted(glob.glob(D + 'rw_k13/f/*.png'))
DON_OLD = cv2.dilate(np.load(D + 'gem_k13/don_mask.npy'), np.ones((11, 11), np.uint8)).astype(bool)   # the drawn Don in the k13 key
T0 = 24.8
_C = {}


def key(im):
    f = im.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]; sp = g - np.maximum(r, b)
    a = np.clip(1 - (sp - 25) / 70, 0, 1)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))            # stray specks of the green
    return np.dstack([b, np.where(sp > 0, np.maximum(r, b), g), r, a * 255]).astype(np.uint8)


def don_at(t):
    n = int(np.clip((t - T0) * 24, 0, len(FR) - 1))
    if n not in _C:
        if 'first' not in _C: _C['first'] = key(cv2.imread(FR[0]))
        k = KH.fix(key(cv2.imread(FR[n])), _C['first'], T0 + n / 24 + 0.001)   # one head all the way, library mouths on the line
        rgb = cv2.warpAffine(np.ascontiguousarray(k[..., :3]), M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        al = cv2.warpAffine(k[..., 3], M, (1080, 1920), flags=cv2.INTER_LINEAR)
        al = cv2.erode(al, np.ones((5, 5), np.uint8))                    # no green-yellow fringe from the 720p edge
        ys, xs = np.nonzero(al[1700:] > 128)                              # his feet: a soft floor shadow follows them
        sh = np.zeros(al.shape, np.float32)
        if len(xs):
            cv2.ellipse(sh, (int(xs.mean()), 1700 + int(ys.max()) + 6), (int(max(60, (xs.max() - xs.min()) * 0.6)), 14), 0, 0, 360, 1, -1)
            sh = cv2.GaussianBlur(sh, (31, 31), 0) * 0.25
        alf = al.astype(np.float32)[..., None] / 255
        rgb = HL.fix(rgb, alf)                                              # 2 Jan: the vest hole like his Gemini hole
        _C[n] = (rgb, alf, sh[..., None])
    return _C[n]


def over(img, t):
    rgb, al, sh = don_at(t)
    img = img * (1 - sh)
    return (rgb * al + img * (1 - al)).astype(np.uint8)
