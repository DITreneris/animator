"""The politician's walk from Tomas's Gemini sheet b (politician/gemini/40a_walk_b.jpg, 23 Dec 14:57): cut, cleaned, and the second half of the step made by exchanging the trouser colours,
because on a two-coloured man a four-frame walk limps: the blue leg would always be the front one.   python3 politician_walk.py -> politician/walk_{R,L}_01..08.png"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "politician"); S = cv2.imread(os.path.join(D, "gemini", "40a_walk_b.jpg")); K = S.shape[1] / 2576.; EL = lambda n: cv2.getStructuringElement(2, (n, n))
B, R = (190, 72, 20), (32, 28, 218)


def cut():
    hsv = cv2.cvtColor(S, cv2.COLOR_BGR2HSV); bg = np.median(S[:40].reshape(-1, 3), 0); d = np.abs(S.astype(int) - bg).max(2); f = np.zeros((S.shape[0] + 2, S.shape[1] + 2), np.uint8); g = cv2.GaussianBlur(S, (3, 3), 0); cv2.floodFill(g, f, (5, 5), 0, (9,) * 3, (9,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8)); out = f[1:-1, 1:-1] > 0
    out |= (d < 12) & (hsv[..., 1] < 30) & (hsv[..., 2] > 200) & (cv2.dilate(out.astype(np.uint8), EL(5)) > 0); fg = (~out).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(fg, cv2.MORPH_OPEN, EL(3))); C = sorted([i for i in range(1, n) if st[i, 4] > 30000 * K * K], key=lambda i: (st[i, 1] > S.shape[0] * .45, st[i, 0])); r = []
    for i in C:
        x, y, w, h = st[i, :4]; m = cv2.dilate((l[y:y + h, x:x + w] == i).astype(np.uint8), EL(3)) & fg[y:y + h, x:x + w]; holes = ((np.abs(S[y:y + h, x:x + w].astype(int) - bg).max(2) < 7)).astype(np.uint8); k, q, s2, _ = cv2.connectedComponentsWithStats(holes)
        for j in range(1, k):                                       # the ground seen between the arm and the body
            if s2[j, 4] > 120 and s2[j, 1] > .3 * h and s2[j, 2] < 60 * K:
                m[q == j] = 0
        r.append((x, y, S[y:y + h, x:x + w].copy(), m))
    return r


def col(im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); b = (h[..., 0] > 98) & (h[..., 0] < 128) & (h[..., 1] > 120) & (h[..., 2] > 60); r = ((h[..., 0] < 7) | (h[..., 0] > 170)) & (h[..., 1] > 170) & (h[..., 2] > 80); return b.astype(np.uint8), r.astype(np.uint8), h[..., 2].astype(np.float32)


def clean(im, m):
    H_ = im.shape[0]; b, r, v = col(im); hair = np.zeros(im.shape[:2], bool)
    y0, y1 = int(.12 * H_), int(.235 * H_); z = im[y0:y1]; hs = cv2.cvtColor(z, cv2.COLOR_BGR2HSV); dark = ((z.max(2) < 92)).astype(np.uint8); dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, EL(7)); n, l, st, c = cv2.connectedComponentsWithStats(dark)
    for i in range(1, n):                                            # a dark sideburn left over from his old hair; brows are wide, this is tall
        if st[i, 3] > 1.25 * st[i, 2] and st[i, 4] > 120:
            q = cv2.dilate((l == i).astype(np.uint8), EL(7)) > 0; z[q & (z.max(2) < 150) & (z.max(2).astype(int) - z.min(2) < 60)] = (214, 200, 192)
    rr = cv2.morphologyEx(r, cv2.MORPH_CLOSE, EL(5)); ink = ((im.max(2) < 120) | (b > 0)).astype(np.uint8); n, l, st, c = cv2.connectedComponentsWithStats(ink)
    for i in range(1, n):                                            # squiggles on the red lapel
        if 6 < st[i, 4] < 260 * K and .34 * H_ < c[i][1] < .47 * H_ and st[i, 3] < 30 * K and st[i, 2] < 22 * K:
            q = cv2.dilate((l == i).astype(np.uint8), EL(5)) > 0; ring = cv2.dilate(q.astype(np.uint8), EL(9)) > 0
            if r[ring & ~q].mean() > .7:
                im[q] = np.median(im[ring & ~q & (r > 0)], 0)
    return im


def trousers(im):
    b, r, v = col(im); H_ = im.shape[0]; M = []
    for c in (b, r):
        for e in (0, 5, 9, 13, 17):                                 # the hip may touch the jacket through a gap in the line: thin it until they part
            t = c.copy() if not e else cv2.erode(c, EL(e)); t[:int(.50 * H_)] = np.where(np.arange(int(.50 * H_))[:, None] < 0, t[:int(.50 * H_)], t[:int(.50 * H_)]); n, l, st, ce = cv2.connectedComponentsWithStats(t); m = np.zeros_like(c)
            for i in range(1, n):
                if st[i, 1] > .575 * H_ and st[i, 4] > 60:
                    m[l == i] = 1
            low = np.zeros_like(c); low[int(.74 * H_):] = c[int(.74 * H_):]
            if m[int(.74 * H_):].sum() > .55 * max(1, low.sum()):
                break
        m = (cv2.dilate(m, EL(e + 4)) & c) if e else m; up = m.copy(); up[:int(.60 * H_)] = 0; m = up; m[int(.74 * H_):] |= c[int(.74 * H_):]; M.append(m)
    return M[0], M[1], v


def seam(im):
    """an ink line where the red leg met the blue hip with none."""
    b, r, _ = trousers(im); e = (cv2.dilate(b, EL(7)) & cv2.dilate(r, EL(7))) > 0; dark = cv2.dilate((im.max(2) < 70).astype(np.uint8), EL(3)) > 0; e = cv2.erode((e).astype(np.uint8), EL(3)) > 0; im[e & ~dark] = (26, 20, 30); return im


def other(im):
    """the same pose on the other leg: blue and red trousers exchanged, shade kept."""
    im = im.copy(); b, r, v = trousers(im); t = cv2.dilate(b | r, EL(3)); vb, vr = np.median(v[b > 0]), np.median(v[r > 0]); cb, cr = np.median(im[b > 0], 0), np.median(im[r > 0], 0)
    for m, c, ref in ((b, cr, vb), (r, cb, vr)):
        k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None]; im = np.clip(im * (1 - k) + np.float32(c) * np.clip(v / ref, .3, 1.2)[..., None] * k, 0, 255).astype(np.uint8)
    return im


def rgba(im, m):
    a = cv2.GaussianBlur(cv2.erode(m, EL(3)).astype(np.float32), (0, 0), .9); a = np.clip(a * 1.15, 0, 1); a[-3:] = np.minimum(a[-3:], m[-3:]); im = im.copy(); im[-4:][m[-4:] > 0] = (24, 26, 40); return np.dstack([im, (a * 255).astype(np.uint8)])


if __name__ == "__main__":
    C = cut(); print(len(C), [(c[0], c[1], c[2].shape) for c in C]); W, HH = int(400 * K), int(680 * K)
    for side, row in (("R", C[:4]), ("L", C[4:])):
        P = []
        for x, y, im, m in row:
            im = seam(clean(im, m)); hy = int(.13 * im.shape[0]); xs = np.nonzero(m[int(.40 * im.shape[0]):int(.55 * im.shape[0])].any(0))[0]; b, r, _ = col(im); body = np.nonzero((b | r)[int(.42 * im.shape[0]):int(.62 * im.shape[0])].sum(0) > 20)[0]; P.append((im, m, (body.min() + body.max()) / 2))
        lib = {}
        for i, (im, m, cx) in enumerate(P):
            for o, z in (("", im), ("s", other(im))):
                q = np.zeros((HH, W, 4), np.uint8); f = rgba(z, m); h, w = f.shape[:2]; x0 = int(W / 2 - cx); a0, a1 = max(0, x0), min(W, x0 + w); q[HH - h:, a0:a1] = f[:, a0 - x0:a1 - x0]; lib["%d%s" % (i + 1, o)] = q
        for n, k in enumerate(("1", "2", "3", "4s", "1s", "2s", "3s", "4")):
            cv2.imwrite(os.path.join(D, "walk_%s_%02d.png" % (side, n + 1)), lib[k])
