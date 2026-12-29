"""The Next Table: covers. His own pictures (emotions/, c/), cut off the terrace and laid on a plain evening wall (E03's `wall`); the approved bag (art/bag_jammed.png); the season's gold title. No face and no limb drawn by code.
  A  I AM SMILING.        Suzan's line; she grinds her teeth, a strange hand is on her husband
  B  I HAVE NO PROBLEMS!  Mike's line; he sweats behind a bag of money
  C  SMILE, HONEY.        their line; she is calm, he sees the money bag out in the open
python3 covers.py [A B C]  -> covers/cover_next_table_<X>_v1.png and _checks.png"""
import os, sys, cv2, cairo, numpy as np
P = os.path.dirname(os.path.abspath(__file__)); WHICH = sys.argv[1:] or ['A', 'B', 'C']; sys.path.insert(0, P); import heads as HD
W, H = 1080, 1920; INK, GOLD = (.13, .07, .07), (.99, .80, .25); EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)); up = lambda p: cv2.resize(cv2.imread(P + p), (1152, 2048), interpolation=cv2.INTER_CUBIC)
def wall(top=(120, 52, 92), low=(150, 72, 128)):
    """03-the-terrace/cover_e03_v1.py, wall: the same evening on both terrace covers"""
    q = np.linspace(0, 1, H)[:, None, None]; g = (np.float32(top) * (1 - q) + np.float32(low) * q) * np.ones((1, W, 1)); y, x = np.mgrid[0:H, 0:W]; l = np.exp(-(((x - 540) / 640) ** 2 + ((y - 950) / 620) ** 2))[..., None]; return np.clip(g + np.float32((50, 44, 58)) * l, 0, 255).astype(np.uint8)
def matte(im):
    """people, table and chairs: what differs from the empty terrace; rails and lamps go because they are thin or small"""
    a = im.astype(int); d = np.abs(a - HD.PLATE).max(2) > 22; yy, xx = np.mgrid[:2048, :1152]; band = (yy > 940) & (yy < 1020); d &= ~(band & (np.abs(a - np.median(a[970:1000, 4:30].reshape(-1, 3), 0)).max(2) < 26)); 
    p = HD.PLATE.astype(int); z = np.zeros((2048, 1152), np.uint8); z[590:790] = ((p[590:790, :, 2] - p[590:790, :, 0] > 60) & (p[590:790, :, 2] > 170)); z = cv2.dilate(z, EL(47)) > 0; hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s, v = hs[..., 0], hs[..., 1], hs[..., 2]      # windows and lamps, with their glow
    d &= ~(z & (((h > 14) & (h < 32) & (s > 60) & (v > 120)) | ((h > 118) & (s > 45) & (v < 105) & (v > 58)) | ((h < 14) & (s < 120) & (v < 190) & (v > 70)) | ((h > 160) & (s < 140) & (v < 190) & (v > 70)))); m = d.astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(5)); cc, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    def solid(m):      # small holes are inside a person; the wall seen between two people is a large one and stays open
        cc, hi = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); o = np.zeros_like(m)
        for c, h in zip(cc, hi[0]):
            if h[3] < 0 and cv2.contourArea(c) > 4000: cv2.drawContours(o, [c], -1, 1, -1)
        for c, h in zip(cc, hi[0]):
            if h[3] >= 0 and cv2.contourArea(c) > 2500: cv2.drawContours(o, [c], -1, 0, -1)
        return o
    m = solid(m); core = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(27)); q = m & cv2.dilate(core, EL(11)); rail = (yy > 552) & (yy < 594); q[rail] = core[rail]; big = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(61)), EL(3)); lamp = (yy > 598) & (yy < 662) & (xx < 520); q[lamp] &= big[lamp]
    ink = (hs[..., 2] < 78) & ~rail & ~lamp & (yy < 940); q |= (ink & (cv2.dilate(q, EL(13)) > 0)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, EL(7)); q = cv2.morphologyEx(q, cv2.MORPH_OPEN, EL(5)); m = cv2.medianBlur(solid(q), 9); return cv2.GaussianBlur(cv2.erode(m, EL(3)).astype(np.float32), (0, 0), .9)
def lay(o, im, m, k, x, y, X, Y):
    """the picture's point (x, y) lands on the cover's (X, Y)"""
    T = np.float32([[k, 0, X - k * x], [0, k, Y - k * y]]); a = cv2.warpAffine(im, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 2), -.4, 0); w = cv2.warpAffine(np.float32(m), T, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None].clip(0, 1); return (o * (1 - w) + a * w).astype(np.uint8)
def cloth(im, m, y=1200):
    """the tablecloth runs on down: no floor, no legs"""
    im, m = im.copy(), m.copy(); im[y:] = im[y]; m[y:] = m[y]; return im, m
def bag(o, w, X, Y):
    q = cv2.imread(P + '/art/bag_jammed.png', -1); k = w / 1030.; T = np.float32([[k, 0, X - k * 600], [0, k, Y - k * 830]]); a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, a * 255]).astype(np.float32), T, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); return (o * (1 - p[..., 3:] / 255) + p[..., :3]).clip(0, 255).astype(np.uint8)
def title(o, L):
    b = np.zeros((H, W, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.select_font_face('Lilita One', 0, 0); c.set_line_join(1)
    for t, z, y in L: c.set_font_size(z); e = c.text_extents(t); assert e.width < 990, (t, e.width); c.new_path(); c.move_to(540 - e.width / 2 - e.x_bearing, y); c.text_path(t); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()
    s.flush(); a = b[..., 3:].astype(np.float32) / 255; return (o * (1 - a) + b[..., :3]).clip(0, 255).astype(np.uint8)
def A():
    im = up('/c/ok_C3.png'); m = matte(im); z = im[612:650, 428:452]; z[z.max(2) > 70] = (22, 24, 38); b = (cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[570:579, 664:720, 2] < 85).astype(np.float32); m[570:579, 664:720] = np.maximum(m[570:579, 664:720], cv2.GaussianBlur(b, (0, 0), .8)); q = lambda P: [np.int32([(592 + (600 + (x - 600) / 3 - 540) / 1.22, 490 + (640 + y / 3 - 640) / 1.22) for x, y in P])]; cv2.fillPoly(m, q([(870, 338), (940, 326), (992, 312), (994, 356), (860, 356)]), 0);      # the rail behind his hair
    m[550:606, 971:1000] = 0; im, m = cloth(im, m); return title(lay(wall(), im, m, 1.22, 592, 490, 540, 640), [('I AM', 178, 392), ('SMILING.', 190, 562)])
def B():
    """the bag stands on the table before him; the candle and Suzan's fingers are taken off the cloth"""
    im = up('/emotions/20.png'); im = HD.sweat(HD.sweat(im, .5, 11.), .5, 8., -1); m = matte(im); q = im.astype(int); t = np.median(q[1085:1105, 500:530].reshape(-1, 3), 0); g = np.zeros((2048, 1152), np.uint8); g[1000:1166, 440:664] = 1; g[1092:1172, 738:816] = 1; g &= ~((q[..., 0] - q[..., 2] > 85) | ((q.max(2) < 75) & (np.mgrid[:2048, :1152][1] > 660))).astype(np.uint8); w = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 1.2)[..., None]; im = (im * (1 - w) + t * w).astype(np.uint8)
    im, m = cloth(im, m); m[:, :500] = 0; o = lay(wall(), im, m, 2.0, 835, 545, 540, 735); return title(bag(o, 800, 540, 1890), [('I HAVE NO', 170, 392), ('PROBLEMS!', 180, 556)])
def C():
    im = up('/emotions/32.png'); im, m = cloth(im, matte(im)); o = lay(wall(), im, m, 1.25, 590, 490, 540, 640); return title(bag(o, 570, 665, 1500), [('SMILE,', 178, 392), ('HONEY.', 190, 562)])
def checks(im):
    d = im.copy(); o = d.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(d, .6, o, .4, 0); s = np.full((960, 1480, 3), 245, np.uint8); f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA); s[:, :540] = f(im, (540, 960)); s[:, 550:1090] = f(d, (540, 960)); s[10:223, 1110:1230] = f(im, (120, 213)); s[240:720, 1110:1470] = f(im[240:1680], (360, 480)); return s
if __name__ == '__main__':
    os.makedirs(P + '/covers', exist_ok=True)
    for n in WHICH: im = globals()[n](); cv2.imwrite(P + f'/covers/cover_next_table_{n}_v1.png', im); cv2.imwrite(P + f'/covers/cover_next_table_{n}_v1_checks.png', checks(im))
