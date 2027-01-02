"""S2 E06 Same Again: covers A/B/C v1 (2 Jan 2027). The film has no rigs: every figure is cut from the film's own
Gemini key paintings by their difference to the empty shop (e06_shop_empty_v1.png, the same set at the same framing),
and laid on the season's plain warm wall (E05's ground) under the season's gold Lilita title (cover_hero_v1.title).
   A  SATISFIED CUSTOMER.   k13: Don cut to rags struts off grinning with the contract; Flora leans on her counter.
   B  CUSTOMERS EVERYWHERE! k07: Don beams, Flora tucks the rose into the hole she cut; Pam deadpan. Not a customer in sight.
   C  WANT TO BE FOUND?     k04: Don pitches, Flora has the scissors up by his headset.
python3 cover_e06_v1.py   -> covers/cover_e06_{A,B,C}_v1.png and checks sheets"""
import os, cv2, numpy as np, cairo
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "covers"); W, H = 1080, 1920
GOLD = (0.99, 0.80, 0.25); INK = (0.13, 0.07, 0.07)
PLATE = cv2.imread(os.path.join(D, "e06_shop_empty_v1.png"))


def ground(top=(170, 215, 250), low=(150, 190, 214)):
    """E05 cover_e05_v1.ground: a plain lit wall, warm light from above"""
    q = np.linspace(0, 1, H)[:, None, None]; g = (np.float32(top) * (1 - q) + np.float32(low) * q) * np.ones((1, W, 1))
    y, x = np.mgrid[0:H, 0:W]; l = np.exp(-(((x - 540) / 620) ** 2 + ((y - 900) / 760) ** 2))[..., None]
    return np.clip(g + 26 * l, 0, 255).astype(np.uint8)


def title(img, text, size=190, y=410):
    """cover_hero_v1.title (ruby-tv): gold Lilita One, ink outline 22"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(size); e = c.text_extents(text)
    c.move_to((W - e.x_advance) / 2, y); c.text_path(text)
    c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*GOLD); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32); al = a[..., 3:] / 255
    return (a[..., :3] + img * (1 - al)).clip(0, 255).astype(np.uint8)


def cut(key, box, drop=(), keep_disk=(), keep_rect=(), counter=True, cbot=1920, seeds=(), empty=()):
    """the figures of a key painting inside box (x0, y0, x1, y1): what differs from the empty shop, holes filled,
    minus the rectangles in drop (things behind them: the street, the buyer). Returns rgba of the box."""
    a = cv2.imread(os.path.join(D, key))
    for (p0, q0, p1, q1) in empty: a[q0:q1, p0:p1] = PLATE[q0:q1, p0:p1]   # a prop that only adds noise: the empty shop's own surface there
    d = np.abs(a.astype(int) - PLATE.astype(int)).max(2)
    m = (d > 34).astype(np.uint8); x0, y0, x1, y1 = box
    km = np.zeros_like(m)
    for q in keep_disk: cv2.ellipse(km, (q[0], q[1]), (q[2], q[3] if len(q) > 3 else q[2]), 0, 0, 360, 1, -1)
    for (p0, q0, p1, q1) in keep_rect: km[q0:q1, p0:p1] |= ((a[q0:q1, p0:p1].max(2) < 70) & (a[q0:q1, p0:p1].max(2).astype(int) - a[q0:q1, p0:p1].min(2) < 22)).astype(np.uint8)   # only the ink there (the antenna's curl), not what is behind it
    for (p0, q0, p1, q1) in drop: m[q0:q1, p0:p1] &= km[q0:q1, p0:p1]
    for sx, sy, bx0, by0, bx1, by1 in seeds:                      # a part the colour of the floor behind it (his shorts): filled from inside up to the ink, inside its box
        sub0 = a[by0:by1, bx0:bx1].copy(); ff = np.zeros((sub0.shape[0] + 2, sub0.shape[1] + 2), np.uint8)
        cv2.floodFill(sub0, ff, (sx - bx0, sy - by0), 0, (9, 9, 9), (9, 9, 9), cv2.FLOODFILL_MASK_ONLY | (1 << 8) | 4)
        m[by0:by1, bx0:bx1] |= cv2.dilate(ff[1:-1, 1:-1], np.ones((3, 3), np.uint8))
    if counter:                                                  # the counter and the machine on it are in the plate too: the key's own pixels
        cm = np.zeros_like(m); cm[1418:cbot, 487:1080] = 1
        pb = PLATE[1315:1432, 900:1070]; cm[1315:1432, 900:1070] |= (pb.max(2) < 110).astype(np.uint8)
        m |= cm
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    sub = m[y0:y1, x0:x1].copy()
    n, l, st, _ = cv2.connectedComponentsWithStats(sub); keep = [j for j in range(1, n) if st[j, 4] > 6000]
    sub = np.isin(l, keep).astype(np.uint8)
    inv = (1 - sub).astype(np.uint8); n2, l2, st2, _ = cv2.connectedComponentsWithStats(inv)   # holes not joined to the edge and small: figure
    edge = set(l2[0]) | set(l2[-1]) | set(l2[:, 0]) | set(l2[:, -1])
    for j in range(1, n2):
        if j not in edge and st2[j, 4] < 2500: sub[l2 == j] = 1
    for (p0, q0, p1, q1) in keep_rect:                              # the curl's open loop stays open (no hole filling there)
        ink = (a[q0:q1, p0:p1].max(2) < 70) & (a[q0:q1, p0:p1].max(2).astype(int) - a[q0:q1, p0:p1].min(2) < 22)
        Y0, X0 = max(q0 - y0, 0), max(p0 - x0, 0); Y1, X1 = min(q1 - y0, sub.shape[0]), min(p1 - x0, sub.shape[1])
        if Y1 > Y0 and X1 > X0:
            dd = [(cx, cy, rr) for cx, cy, rr in keep_disk]; yy, xx = np.mgrid[Y0 + y0:Y1 + y0, X0 + x0:X1 + x0]
            inh = np.zeros(yy.shape, bool)
            for cx, cy, rr in dd: inh |= (xx - cx) ** 2 + (yy - cy) ** 2 <= rr * rr
            sub[Y0:Y1, X0:X1] = np.where(inh, sub[Y0:Y1, X0:X1], ink[Y0 + y0 - q0:Y1 + y0 - q0, X0 + x0 - p0:X1 + x0 - p0])
    al = cv2.GaussianBlur(sub.astype(np.float32), (3, 3), 0)
    return np.dstack([a[y0:y1, x0:x1], (al * 255).astype(np.uint8)])


def lay(img, rgba, z, x, y):
    """rgba scaled by z with its top-left at (x, y); what runs past the frame is cut"""
    r = cv2.resize(rgba, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); h, w = r.shape[:2]
    X0, Y0 = max(x, 0), max(y, 0); X1, Y1 = min(x + w, W), min(y + h, H)
    s = r[Y0 - y:Y1 - y, X0 - x:X1 - x].astype(np.float32); al = s[..., 3:] / 255
    img = img.copy(); img[Y0:Y1, X0:X1] = (s[..., :3] * al + img[Y0:Y1, X0:X1] * (1 - al)).astype(np.uint8); return img


def antenna(img, base, z):
    """Don's antenna from the k07 key (base at (421, 957), head radius 108), its ink only, scaled z, its base on `base`"""
    a = cv2.imread(os.path.join(D, "e06_k07_rose_v7.png")); x0, y0, x1, y1 = 400, 885, 482, 962
    c = a[y0:y1, x0:x1].astype(np.float32); mx = c.max(2)
    al = np.clip((125 - mx) / 45, 0, 1)
    n, l, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8)); j = 1 + np.argmax(st[1:, 4]); keep = cv2.dilate((l == j).astype(np.uint8), np.ones((3, 3), np.uint8))
    al *= keep                                                   # the curl alone, not the wall's dado line
    al[957 - 6 - y0:, :] *= 0; al[957 - 6 - y0:, 421 - 7 - x0:421 + 7 - x0] = np.clip((125 - mx[957 - 6 - y0:, 421 - 7 - x0:421 + 7 - x0]) / 45, 0, 1) * 0   # k07's own head line stays behind: the stem ends just above it
    rgba = np.dstack([c, al * 255]).astype(np.float32)
    M = np.float32([[z, 0, base[0] - z * (421 - x0)], [0, z, base[1] - z * (957 - y0)]])
    w = cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_CUBIC); A = np.clip(w[..., 3:] / 255, 0, 1)
    return (w[..., :3] * A + img * (1 - A)).clip(0, 255).astype(np.uint8)


def cover_a():
    # k13: Don and Flora with her counter; the buyer behind Don's head, the open door and Pam go. The cut at x 786
    # (Pam stood there) falls on the frame's right edge at this camera
    g = cut("e06_k13_exit_v4.png", (0, 880, 786, 1920), drop=[(0, 0, 340, 1062), (330, 0, 497, 1130)], keep_disk=[(205, 1106, 112, 117)], cbot=1787, seeds=[(310, 1567, 225, 1490, 410, 1650)])   # his head is a little taller than wide: top at y 993
    z, lx, ly = 1.34, 24, 640
    im = lay(ground(), g, z, lx, ly)
    im = antenna(im, (186 * z + lx, (999 - 880) * z + ly), z * 105 / 108)   # his antenna from k07 (there over plain wall; in k13 the buyer stands behind it)
    return title(title(im, "SATISFIED", 178, 420), "CUSTOMER.", 178, 610)


def cover_b():
    g = cut("e06_k07_rose_v7.png", (230, 800, 1080, 1920), drop=[(0, 0, 1080, 820)])
    im = lay(ground(), g, 1.26, 0, 700)
    return title(title(im, "CUSTOMERS", 170, 420), "EVERYWHERE!", 170, 600)


def cover_c():
    g = cut("e06_k04_point_v5.png", (0, 800, 1080, 1920), drop=[(0, 0, 1080, 820)])
    im = lay(ground(), g, 1.22, -120, 720)
    return title(title(im, "WANT TO", 200, 420), "BE FOUND?", 200, 620)


def checks(name, img):
    """cover_hero_v1.checks: full, dead zones, 120x213 (x2), grid crop"""
    small = cv2.resize(img, (120, 213), interpolation=cv2.INTER_AREA); feed = cv2.resize(small, (240, 426), interpolation=cv2.INTER_NEAREST)
    grid = img[240:1680].copy(); ov = img.copy(); cv2.rectangle(ov, (0, 0), (W, 240), (255, 0, 255), -1); cv2.rectangle(ov, (0, 1670), (W, H), (0, 0, 255), -1)
    cv2.rectangle(ov, (940, 760), (W, 1720), (0, 140, 255), -1); ov = cv2.addWeighted(ov, 0.3, img, 0.7, 0)
    sheet = np.full((960, 540 * 2 + 240 + 405 + 40, 3), 245, np.uint8); sheet[:, :540] = cv2.resize(img, (540, 960)); sheet[:, 560:1100] = cv2.resize(ov, (540, 960))
    sheet[20:446, 1120:1360] = feed; sheet[480:480 + 456, 1120:1120 + 342] = cv2.resize(grid, (342, 456))
    cv2.imwrite(os.path.join(OUT, f"cover_e06_{name}_checks.png"), sheet); return small


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); sm = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        im = fn(); cv2.imwrite(os.path.join(OUT, f"cover_e06_{n}_v1.png"), im); sm.append(checks(n, im))
    cv2.imwrite(os.path.join(OUT, "cover_e06_ABC_feed.png"), np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in sm]))
