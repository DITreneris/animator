"""E04 (Tomas 25 Dec: "Benny's hands are under the counter, we have many of his poses"): Benny with visible hands, ONLY from his Gemini
body sheets (characters/new_faces_library/bodies, bodies_v2) in the kiosk frames 2.1, 4.1, 4.2, 4.4. The approved frames are not changed:
this lays a new Benny over the emptied kiosk. Stills.   python3 e04_benny_hands_v1.py <out dir>"""
import os, sys, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import e04_new_shots_v2 as N, e04_frames_v1 as F
LIB = os.path.join(N.S2, "characters/new_faces_library"); W, H = 1080, 1920; BACK = 1097


def cut(sheet, r, c, cols=4, rows=4, table=False, print_off=True, mirror=False):
    """one pose, RGBA; table=True: the wooden table the pose leans on is taken off, the hands on it stay"""
    im = cv2.imread(os.path.join(LIB, sheet)); ch, cw = im.shape[0] / rows, im.shape[1] / cols
    q = im[int(r * ch) + 7:int((r + 1) * ch) - 7, int(c * cw) + 7:int((c + 1) * cw) - 7].copy(); h, w = q.shape[:2]
    up = 1290 / w; q = cv2.resize(q, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC); h, w = q.shape[:2]
    bl, gr, rd_ = [q[..., i].astype(int) for i in range(3)]; near = (bl - rd_ > 5) & (q.min(2) > 175) & (bl - gr < 26)                     # the sheets' ground is the only bluish light colour
    near = cv2.morphologyEx(near.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(near, connectivity=4); out = np.isin(l, [i for i in range(1, n) if st[i, 4] > (900 if st[i, 1] < h * .6 else 200)])
    if table:                                                         # under the table's edge only skin (and the wiping cloth) with its outline stays
        ty = int(np.median([np.nonzero(~out[int(h * .6):, x])[0][0] for x in range(6, 40)])) + int(h * .6) - 4
        hsv = cv2.cvtColor(q, cv2.COLOR_BGR2HSV); k = ((hsv[..., 0] < 16) & (hsv[..., 1] > 60) & (hsv[..., 2] > 200)) | (q.min(2) > 205); k[:ty - 90] = 0
        k = cv2.morphologyEx(cv2.morphologyEx(k.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(l, [i for i in range(1, n) if st[i, 4] > 1500]).astype(np.uint8)
        k = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0; out[ty:] |= ~k[ty:]
    fg = (~out).astype(np.uint8); fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(fg); fg = (l == 1 + st[1:, 4].argmax()).astype(np.uint8) * 255
    fg = cv2.erode(fg, np.ones((5, 5), np.uint8)); fg = cv2.GaussianBlur(fg, (5, 5), 0)
    if print_off:                                                     # the apron's hand print off (D81), as in 2.1 and 5.2
        cr = ((q[..., 2].astype(int) - q[..., 0] > 9) & (q.min(2) > 205)).astype(np.uint8); cr = cv2.morphologyEx(cr, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(cr); ap = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
        cs, _ = cv2.findContours(ap, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); fl_ = cv2.drawContours(np.zeros_like(ap), cs, -1, 1, -1); hole = cv2.morphologyEx(((fl_ > 0) & (ap == 0) & (q.min(2) > 225)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        hole = cv2.dilate(hole, np.ones((13, 13), np.uint8)) * fl_; col = np.median(q[ap > 0], 0); f = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 3)[..., None]; q = (q * (1 - f) + col * f).astype(np.uint8)
    z = np.dstack([q, fg]); return z[:, ::-1].copy() if mirror else z


def hat(z):
    """x middle, top and width of the cap"""
    a = z[..., 3] > 128; ys = np.nonzero(a.any(1))[0]; t = ys[0]
    c = ((z[..., :3].min(2) > 200) & a)[t:t + int(z.shape[0] * .16)]; c = cv2.morphologyEx(c.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(c); c = l == 1 + st[1:, 4].argmax(); xs = np.nonzero(c.sum(0) > 6)[0]; return (xs[0] + xs[-1]) / 2, t, xs[-1] - xs[0]


def put(base, z, cx, top, capw, body_to=BACK, hands_to=None):
    """the pose, its cap at cx/top/capw; the body stops at the counter's back edge, skin may lie on the counter down to hands_to"""
    hx, ht, hw = hat(z); s = capw / hw; pm = z.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255
    pm = cv2.warpAffine(pm, np.float32([[s, 0, cx - hx * s], [0, s, top - ht * s]]), (W, H), flags=cv2.INTER_AREA); 
    y = np.arange(H)[:, None]; keep = (y < body_to).astype(np.float32) * np.ones((1, W), np.float32)
    if hands_to:
        rgb = pm[..., :3] / np.maximum(pm[..., 3:] / 255, 1e-3); hsv = cv2.cvtColor(rgb.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
        sk = ((hsv[..., 1] > 70) & (hsv[..., 2] > 185) & (hsv[..., 0] < 16) & (pm[..., 3] > 128)).astype(np.uint8); sk[:body_to - 60] = 0
        sk = cv2.dilate(cv2.morphologyEx(sk, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((9, 9), np.uint8)); keep = np.maximum(keep, sk * (y < hands_to))
        sh = cv2.GaussianBlur(np.roll(sk * (y >= body_to - 6) * 1., 7, 0).astype(np.float32), (0, 0), 5) * .28; base = (base * (1 - sh[..., None])).astype(np.uint8)
    ring = None
    if hands_to:                                                      # the table took the fingers' lower outline with it: drawn back, the poses' own ink
        raw = cv2.morphologyEx(((hsv[..., 1] > 70) & (hsv[..., 2] > 185) & (hsv[..., 0] < 16) & (pm[..., 3] > 128)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); raw[:body_to] = 0
        ring = cv2.GaussianBlur((cv2.dilate(raw, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) - raw).astype(np.float32), (0, 0), .7); ring[:body_to + 3] = 0; ring = ring[..., None]
    pm *= keep[..., None]; o = (pm[..., :3] + base * (1 - pm[..., 3:] / 255)).clip(0, 255); return (o if ring is None else o * (1 - ring) + np.array([24, 22, 38]) * ring).astype(np.uint8)
    return (pm[..., :3] + base * (1 - pm[..., 3:] / 255)).clip(0, 255).astype(np.uint8)


POSES = dict(lean=("bodies/benny_F_bagels.jpg", 3, 0, 4, 4, True), flat=("bodies/benny_D_basic.jpg", 3, 3, 4, 4, True), thumbs=("bodies/benny_F_bagels.jpg", 2, 2),
             oh=("bodies/benny_E_moods.jpg", 3, 1), up=("bodies_v2/benny_01-08.jpg", 1, 2, 4, 2))
CAP = 155                                                             # his cap's width in the kiosk frame, as in the approved takes


def face11(z):
    """Tomas's pick for 4.2 (face 11) over an upright pose's own head"""
    f = cv2.cvtColor(np.array(Image.open(os.path.join(LIB, "benny/11.png")).convert("RGBA")), cv2.COLOR_RGBA2BGRA); hx, ht, hw = hat(z); fx, ft, fw = hat(f); s = hw * 1.03 / fw
    pm = f.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255; h, w = z.shape[:2]; pm = cv2.warpAffine(pm, np.float32([[s, 0, hx - fx * s], [0, s, ht - 3 - ft * s]]), (w, h), flags=cv2.INTER_AREA); a = pm[..., 3:] / 255
    return np.dstack([pm[..., :3] + z[..., :3] * (1 - a), np.maximum(z[..., 3], pm[..., 3])]).clip(0, 255).astype(np.uint8)


BOX = (486, 640, 834, 1130)                                         # the shaker and the card reader stay on the counter


def s21(plate=None):
    """2.1 and 4.1 (the plate under both bubbles): he leans on the counter, hopeful"""
    return put(N.benny_waves(N.rd("ic/39_take2.jpg"), box=BOX, empty=True), cut(*POSES["lean"]), 655, 700, CAP, hands_to=1165)


def s44(up=38):
    """4.4: hands up before the endless paper; his own head from the picked take 40 (eyes down on it)"""
    p = N.rd("ic/40_take2.jpg"); e = N.benny_waves(p, box=BOX, empty=True); z = cut(*POSES["oh"]); hx, ht, hw = hat(z); k = CAP / hw
    b = z.copy(); b[:682, :, 3] = 0; pm = b.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255; pm = cv2.warpAffine(pm, np.float32([[k, 0, 672 - hx * k], [0, k, 741 - up - ht * k]]), (W, H), flags=cv2.INTER_AREA); pm[BACK:] = 0
    o = (pm[..., :3] + e * (1 - pm[..., 3:] / 255)).clip(0, 255).astype(np.uint8)
    d = (np.abs(p.astype(int) - e).max(2) > 14).astype(np.uint8); d[:725] = 0; d[966:] = 0; d[:, :575] = 0; d[:, 785:] = 0; yy, xx = np.mgrid[0:H, 0:W]; jaw = (np.abs((xx - 676) / 81.) ** 3 + np.abs((yy - 892) / 66.) ** 3) < 1; d[(yy > 905) & ~jaw] = 0; d[(yy > 905) & jaw] = 1
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=cv2.contourArea); m = cv2.drawContours(np.zeros((H, W), np.uint8), [c], -1, 1, -1)
    m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0); hd = up - 15; m = np.roll(m, -hd, 0)[..., None]; q = np.roll(p, -hd, 0); o = (q * m + o * (1 - m)).astype(np.uint8)
    hsv = cv2.cvtColor(p, cv2.COLOR_BGR2HSV); g = ((hsv[..., 1] < 95) | (hsv[..., 2] < 95)).astype(np.uint8); g[:1047] = 0; g[1112:] = 0; g[:, :836] = 0; g[:, 940:] = 0; g[1090:1112][:, 890:] = 0      # the shaker stands before his arm
    n, l, st, _ = cv2.connectedComponentsWithStats(g[:, :]); g = (l == 1 + st[1:, 4].argmax()).astype(np.float32); g = cv2.GaussianBlur(g, (3, 3), 0)[..., None]; return (p * g + o * (1 - g)).astype(np.uint8)


def s42(pose="up"):
    base = cv2.resize(cv2.imread(F.PLATE), (W, H)); s, c = F.surf(); F.sign(c); base = F.over(base, s); z = cut(*POSES[pose]); z = z if pose == "up" else face11(z)
    if pose in ("lean", "flat"): base = put(base, z, 660, 700, CAP, hands_to=1165)
    else: base = put(base, z, 655, 760, CAP)
    k = 1.9; x0, y0 = int(650 - W / k / 2), int(905 - H / k / 2); return cv2.resize(base[y0:y0 + int(H / k), x0:x0 + int(W / k)], (W, H), interpolation=cv2.INTER_CUBIC)


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); w = lambda n, i: cv2.imwrite(os.path.join(out, n + ".png"), i)
    import e04_want_found_v1 as A, e04_sales_bubble_v1 as B, tempfile
    w("21_plate", s21()); A.PLATE = os.path.join(out, "21_plate.png"); w("21", A.frame()[0]); w("41b", B.frame(1.0)[0]); w("44", s44())
    for q in ("up", "thumbs"): w("42_" + q, s42(q))
