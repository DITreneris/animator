"""Don's canon head (don_v4: the head, the grey tufts, the shine; fs_storyboard: his one curl), nothing redrawn; only the microphone is left out.   python3 ny_head_canon.py <sheet.png> <frame0.png>"""
import sys
AVV = sys.argv[1:]; sys.argv = ["x"]
import ny_film_v12 as F, cv2, numpy as np, cairo, don_ps, fs_storyboard as fb
S = F.S
def curl_only(k, head, s, mic, hair):
    c = k.c; hw = 4.6 if fb.SET4[0] else 2.4; hs = 1.7 if fb.SET4[0] else 1.0; c.save(); c.translate(*head); c.scale(s, s); c.set_line_cap(1); c.set_source_rgb(*fb.INK); c.set_line_width(hw)
    c.move_to(2, -50); c.curve_to(0, -50 - 14 * hs, 14 * hs, -50 - 20 * hs, 12 * hs, -50 - 10 * hs); c.curve_to(10 * hs, -50 - 4 * hs, 4 * hs, -50 - 8 * hs, 8 * hs, -50 - 12 * hs); c.stroke(); c.set_line_cap(0); c.restore()
def head(hx, hy, s, no=61, mirror=True, body=False, shadow=False):
    """the canon head with its centre at (hx, hy), film units; without the body unless asked"""
    keep = don_ps.sb.don_signs; don_ps.sb.don_signs = curl_only
    try:
        L, c, k = S.layer(); o = S.GA.don(k, 0, 0, s, "none" if not body else "rest", None, S.FACES, (0, 0)); dx, dy = hx - o["head"][0], hy - o["head"][1]
        L, c, k = S.layer(); c.translate(dx, dy); o = S.GA.don(k, 0, 0, s, "none" if not body else "rest", None, S.FACES, (0, 0)); S.blank(c, *o["head"], s); S.face(c, no, *o["head"], s, mirror); L.flush()
    finally: don_ps.sb.don_signs = keep
    return S.arr(L).copy()
def only_head(a, hx, hy, s):
    """cut along the canon outline itself: everything the ink of the head encloses, with the tufts and the curl"""
    ink = (a[..., :3].max(axis=2) < 60) & (a[..., 3] > 200); m = np.zeros((1922, 1082), np.uint8); z = ink.astype(np.uint8); cv2.floodFill(z, m, (int(2 * hx), int(2 * (hy - 44 * s * .3))), 2)
    Y, X = np.mgrid[0:1920, 0:1080]; keep = np.zeros((1920, 1080), np.uint8); keep[(Y < 2 * (hy + 34 * s))] = 1
    skin = (z == 2).astype(np.uint8); hull = cv2.dilate(skin, np.ones((3, 3), np.uint8), iterations=4); cn, _ = cv2.findContours(hull, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); f = np.zeros_like(hull); cv2.drawContours(f, [max(cn, key=cv2.contourArea)], -1, 1, -1)
    keep = ((keep > 0) | (f > 0)); keep &= a[..., 3] > 100; return (a * keep[..., None]).astype(np.uint8)
def upper0(hx=386, hy=284, s=1.46, no=61):
    """his body and arms of the film with the canon head on"""
    u = F.UP_.copy(); poly = np.int32([[2 * x, 2 * y] for x, y in [(330, 262), (346, 214), (386, 206), (386, 188), (430, 188), (430, 208), (449, 226), (449, 331), (443, 340), (427, 352), (412, 357.5), (395, 359.5), (376, 357.5), (362, 353), (341, 336)]]); mk = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(mk, [poly], 1); u[mk > 0] = 0
    w = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); q = cairo.Context(w); q.scale(2, 2)
    for p, col in (([(340, 356), (346, 334), (380, 330), (430, 330), (453, 338), (458, 372), (338, 372)], F.NAVY), ([(416, 330), (424, 330), (419, 372), (413, 372)], (.62, .64, .69)), ([(377, 330), (416, 330), (413, 372), (373, 372)], (.965, .97, .95))): q.new_path(); [q.line_to(*z) for z in p]; q.close_path(); q.set_source_rgb(*col); q.fill()
    for x0, x1 in ((377, 373), (416, 413)): q.new_path(); q.move_to(x0, 330); q.line_to(x1, 372); q.set_line_width(1.5); q.set_source_rgb(*S.INK); q.stroke()
    w.flush(); over = lambda t, b: (t + b * (1 - t[..., 3:] / 255.)).clip(0, 255); h = only_head(head(hx, hy, s, no), hx, hy, s); return over(h, over(u, S.arr(w).copy())).astype(np.uint8)
if __name__ == "__main__":
    F.AV = ["x", "1080"]; old = F.frame(0); F.UP_ = upper0(); F.bar_x = lambda t: (330, 0); new = F.frame(0); cv2.imwrite(AVV[1], new)
    g = cv2.imread("/home/claude/canon/characters/uptimez-don-v4-sheet.png")[180:460, 90:370 + 50]; W = 620
    bg = lambda a: (a[..., :3] + np.array([222, 233, 240]) * (1 - a[..., 3:] / 255.)).astype(np.uint8)
    c1 = bg(head(386, 284, 1.46, body=True))[330:890, 490:1050]; t = [cv2.resize(x, (W, W), interpolation=cv2.INTER_AREA) for x in (cv2.resize(cv2.imread("/home/claude/canon/characters/uptimez-don-v4-sheet.png")[150:480, 85:415], (W, W)), c1, new[330:890, 490:1050], old[330:890, 490:1050])]
    s_ = np.full((W + 70, 4 * W + 30, 3), 245, np.uint8)
    for i, x in enumerate(t): s_[70:, i * (W + 10):i * (W + 10) + W] = x
    for i, z in enumerate(("1. KANONO LAPAS", "2. KANONO KODAS, be mikrofono", "3. NAUJAS 0:00", "4. DABAR FILME (ne kanonas)")): cv2.putText(s_, z, (i * (W + 10) + 10, 46), cv2.FONT_HERSHEY_DUPLEX, .95, (40, 30, 20), 2, cv2.LINE_AA)
    cv2.imwrite(AVV[0], s_)
