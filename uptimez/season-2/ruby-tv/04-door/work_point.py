"""The palm in the shot, and Gemini order 3: Benny points at the handle. python3 work_point.py <season-2> <uptimez repo> <work dir>"""
import os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/sheet_door.py').read().split("\nif __name__")[0])
PALM = keyed(os.path.dirname(os.path.abspath(__file__)) + '/gemini/guard_palm_take.jpg', 7)
def palm(im, u):
    """u 0..1: the hand comes from below right, turned, and ends flat on the lens: the whole picture under the header is palm."""
    k = .62 + 1.55 * u; r = -24 * (1 - u); cx, cy = 1040 - 440 * u, 1500 - 430 * u; m = cv2.getRotationMatrix2D((1060, 900), r, k); m[:, 2] += (cx - 1060, cy - 900); return over_(im, cv2.warpAffine(PALM, m, (W, H), flags=cv2.INTER_LINEAR))
if __name__ == '__main__':
    b = s1(); F = [live_(palm(b, u)) for u in (0., .45, 1.)]
    n = 2048; o = np.full((n, n, 3), (255, 0, 255), np.uint8); q = benny(2)[:, ::-1].copy(); z = cv2.warpAffine(q, np.float32([[2.5, 0, 760 - 313 * 2.5], [0, 2.5, 2060 - 636 * 2.5]]), (n, n), flags=cv2.INTER_CUBIC); a = z[..., 3:] / 255.; o = (o * (1 - a) + z[..., :3] * a).astype(np.uint8); cv2.imwrite(W_ + '/benny_point_work.png', o)
    R = [cv2.resize(cv2.imread(NF_ + 'benny/%02d.png' % i, -1), (560, 560), interpolation=cv2.INTER_CUBIC) for i in (3, 4)]; e = cv2.imread(NF_ + 'bodies/benny_E_moods.jpg'); h, w = e.shape[:2]; c4 = e[3 * h // 4 + 6:h - 6, 3 * w // 4 + 6:w - 6][:, ::-1]; print(e.shape); c4 = cv2.resize(c4, (560, 560), interpolation=cv2.INTER_CUBIC); T = []
    for r in R: a = r[..., 3:] / 255.; T.append((np.full((560, 560, 3), 205, np.uint8) * (1 - a) + r[..., :3] * a).astype(np.uint8))
    cv2.imwrite(W_ + '/benny_look_examples.png', np.hstack(T[1:] + [c4])); cv2.imwrite(W_ + '/palm_strip.png', np.hstack([cv2.copyMakeBorder(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA), 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(244,) * 3) for f in F]))
