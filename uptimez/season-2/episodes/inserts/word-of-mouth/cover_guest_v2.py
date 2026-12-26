"""Word of Mouth "Be My Guest": cover B after the outside audit (Tomas, 25 Dec 07:47): one receipt wound round him, $27,000 on its widest turn, a matt flat wall, air between the curl and the title. The raised hand is Don's own from his Gemini library (D basic, row 3, the open palm: four fingers and the thumb); the film's cell has three.
    RW=/tmp/rw E02_CUT=... python3 cover_guest_v2.py -> covers/cover_guest_B_v2.png + the checks, /tmp/Be_My_Guest_virselis_B2.png (old and new)"""
import os, math, cv2, cairo, numpy as np
import cover_guest_v1 as C
W, HH, INK, RED, txt = C.W, C.HH, C.INK, C.RED, C.txt
TAU = 2 * math.pi; CX, R, E = 590, 470, 34                          # the winding: its middle, half its width, how far the front hangs lower
Y = lambda a: np.interp(a / TAU, [-1, 0, 1, 2, 2.3], [1180, 1356, 1560, 1786, 1850])
HB = lambda a: np.interp(a / TAU, [-.5, 0, .55, .8, 1.2, 1.45, 2, 2.3], [96, 118, 150, 236, 236, 170, 150, 140])
S = lambda a: R * a                                                  # along the paper
def tex(h=400):
    """the whole strip, flat, once: $100 after $100, the sum in the middle of the second turn."""
    x0, x1 = S(-.5 * TAU), S(2.3 * TAU); L = int(x1 - x0); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, L, h); c = cairo.Context(s); c.set_source_rgb(.98, .96, .90); c.paint(); mid = S(TAU) - x0; half = 372; step = 236
    def cell(a):
        g = (a + step / 2. + x0) / R
        if HB(g) > 160 and abs(g - TAU) < math.pi / 2: return
        k = h / HB(g); c.save(); c.translate(a + step / 2., h / 2.); c.scale(1, k); z = HB(g) * .48; txt(c, "$100", 0, z * .36, z, RED); c.restore()
    def line(a): c.set_source_rgb(*INK); c.set_line_width(5); c.set_dash([22, 20]); c.move_to(a, 0); c.line_to(a, h); c.stroke(); c.set_dash([])
    line(mid - half); line(mid + half); a = mid + half
    while a < L: cell(a); a += step; line(a)
    a = mid - half
    while a > 0: a -= step; cell(a); line(a)
    c.save(); c.translate(mid, h / 2.); c.scale(1, h / 236.); txt(c, "$27,000", 0, 62, 176, RED); c.restore(); s.flush(); return np.ndarray((h, L, 4), np.uint8, s.get_data())[..., :3].copy(), x0


def wind(im, front, T, x0):
    h = T.shape[0]; A = np.linspace(-.5 * TAU, 2.3 * TAU, 900); o = im.copy(); f = np.cos(A) > 0; runs = []; i = 0
    while i < len(A):
        j = i
        while j + 1 < len(A) and f[j + 1] == f[i]: j += 1
        if f[i] == front and j - i > 3: runs.append((max(0, i - 1), min(len(A) - 1, j + 1)))
        i = j + 1
    for i, j in runs:
        a = A[i:j + 1]; x = CX + R * np.sin(a); y = Y(a) + E * np.cos(a); b = HB(a) / 2.; up, dn = np.stack([x, y - b], 1), np.stack([x, y + b], 1); poly = np.int32(np.vstack([up, dn[::-1]]))
        if front: m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [poly + (6, 24)], 255); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None] / 255. * .30; o = (o * (1 - m)).astype(np.uint8)
        src = T if front else np.full_like(T, (150, 172, 188))
        for k in range(len(a) - 1):
            q = np.float32([up[k], dn[k], up[k + 1], dn[k + 1]]); s0, s1 = S(a[k]) - x0, S(a[k + 1]) - x0; M = np.zeros((HH, W), np.uint8); cv2.fillConvexPoly(M, np.int32(np.round(q[[0, 2, 3, 1]])), 255)
            if abs(q[2, 0] - q[0, 0]) < .02: continue
            bx, by, bw, bh = cv2.boundingRect(np.int32(np.round(q))); bx, by = max(0, bx - 1), max(0, by - 1); bw, bh = min(W - bx, bw + 3), min(HH - by, bh + 3)
            if bw <= 0 or bh <= 0: continue
            P = cv2.getPerspectiveTransform(np.float32([[s0, 0], [s0, h], [s1, 0], [s1, h]]), q - np.float32([bx, by])); r = cv2.warpPerspective(src, P, (bw, bh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = cv2.dilate(M[by:by + bh, bx:bx + bw], np.ones((1, 3), np.uint8)) > 0; o[by:by + bh, bx:bx + bw][m] = r[m]

        def ink(c):
            c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_join(1); c.set_line_cap(1); c.move_to(*poly[0]); [c.line_to(*map(float, p)) for p in np.vstack([up, dn[::-1]])[1:]]; c.close_path(); c.stroke()
        o = C.paint(o, ink)
    return o


LIB = os.path.join(C.H, "..", "..", "..", "characters", "gemini_hand_examples", "don_D_basic.png")
def palm(k=6):
    """his open palm out of the library, its own lines at cover size: ink and one flat skin."""
    q = cv2.imread(LIB)[700:772, 346:410]; q = cv2.GaussianBlur(cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), (0, 0), 1.6); L = q.astype(np.float32).mean(2); dark = L < 118; f = np.zeros((L.shape[0] + 2, L.shape[1] + 2), np.uint8); m = dark.astype(np.uint8); cut = 432; m[cut:cut + 2] = 1
    for p in ((3, 3), (L.shape[1] - 4, 3), (3, 300), (L.shape[1] - 4, 330)): cv2.floodFill(m, f, p, 2) if m[p[1], p[0]] == 0 else None
    a = (m != 2).astype(np.uint8); a[cut:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(a); a = (l == 1 + np.argmax(st[1:, 4])).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), 1.); t = np.clip((L - 88) / 50., 0, 1)[..., None]; rgb = np.float32((168, 200, 250)) * t + np.float32([v * 255 for v in INK[::-1]]) * (1 - t); return np.dstack([rgb, a * 255]).astype(np.uint8)


def don():
    """Don with the cuff empty: the three-fingered hand is off, behind the line of the cuff."""
    d = C.don("worry", "A"); y, x = np.mgrid[0:d.shape[0], 0:d.shape[1]]; p, q = np.float32((160, 463)), np.float32((208, 430)); n = np.float32((-(q - p)[1], (q - p)[0])); n = n / np.linalg.norm(n); s = (x - p[0]) * n[0] + (y - p[1]) * n[1]; s = -s if (0 - p[0]) * n[0] + (0 - p[1]) * n[1] < 0 else s; d[..., 3] = np.where((s > 3) & (x < 262) & (y < 500), 0, d[..., 3]); return C.tail(d)


def cover():
    im = C.wall((82, 92, 212), dark=.09); T, x0 = tex(); im = wind(im, False, T, x0); 
    h = palm(); a, k = math.radians(-27), .60; M = np.float32([[k * math.cos(a), -k * math.sin(a), 0], [k * math.sin(a), k * math.cos(a), 0]]); w = M[:, :2] @ np.float32((178, 424)); M[:, 2] = np.float32((212, 1128)) - w; r = cv2.warpAffine(h, M, (W, HH), flags=cv2.INTER_AREA); al = r[..., 3:] / 255.; im = (im * (1 - al) + r[..., :3] * al).astype(np.uint8)
    back = im.copy(); im = C.put(im, don(), 1.42, 517, 190, (676, 748)); im[1330:, 1052:] = back[1330:, 1052:]; im = C.paint(im, lambda c: (c.set_source_rgb(*INK), c.set_line_width(8.5), c.set_line_cap(1), c.move_to(171, 1138), c.curve_to(188, 1116, 212, 1099, 237, 1092), c.stroke())); im = wind(im, True, T, x0); return C.HC.title(C.HC.title(im, "I'M NOT", size=196, y=392), "PAYING!", size=196, y=572)


if __name__ == "__main__":
    im = cover(); cv2.imwrite(os.path.join(C.OUT, "cover_guest_B_v2.png"), im); C.HC.checks("guest_B_v2", im); old = cv2.imread(os.path.join(C.OUT, "cover_guest_B_v1.png")); o = np.full((1080, 1420, 3), 255, np.uint8)
    for i, (n, p) in enumerate((("B", old), ("B+", im))):
        o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(p, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 240:233 + i * 240, 1200:1320] = cv2.resize(p, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, n, (20 + i * 560, 1040), 0, 1.6, (0, 0, 0), 5)
    cv2.imwrite("/tmp/Be_My_Guest_virselis_B2.png", o); cv2.imwrite("/tmp/rv/hand.png", im[880:1300, 0:620])
