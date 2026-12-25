"""Ruby TV 1, Dr. Otto: the cover, HELP. (Tomas, 25 Dec: A of three; no ceiling on a man, no show name). Her eyes beg, the smile holds: the film's own Ruby from "It won't turn off."
python3 cover_otto.py <season-2> <uptimez repo> <work dir> -> ../covers/cover_otto_A_v2.png, _checks.png"""
from film import *
CO = os.path.abspath(os.path.join(HERE_, '..', 'covers')) + '/'; os.makedirs(CO, exist_ok=True); K, X0, Y0 = 1.25, -17, 225
def rays(cx, cy, a_, b_): o = np.zeros((H, W, 3), np.uint8); o[:] = a_; o[(np.floor(np.arctan2(yy - cy, xx - cx) / (math.pi / 11)) % 2) == 0] = b_; return cv2.GaussianBlur(o, (3, 3), 0)
def her():
    im = FHU.rgba.copy(); z = im[470:880, 185:705]; v = z[..., :3].astype(int); t = np.array([143, 184, 238]); z[((np.abs(v - t).max(2) < 30) | (np.abs(v - (143, 182, 251)).max(2) < 30)), :3] = t      # one skin over the whole face
    q = np.array(POSE[''], float); q[0] *= 1.16; q[3] = max(23, min(39, q[3] * 1.04)); q[5] = 70; q[6] = 1; q[7] = 0; im = put(im, LIPH, q); return np.dstack([brows(im[..., :3], 1.6), im[..., 3]])
def cover():
    r = her(); g = rays(540, 1060, (112, 160, 246), (84, 130, 238)); im = over_(g, cv2.warpAffine(r, np.float32([[K, 0, X0], [0, K, Y0]]), (W, H), flags=cv2.INTER_CUBIC))
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(326, 1328), (345, 1306), (394, 1289), (432, 1300), (478, 1328)])], 1); im = im[..., :3].copy(); m = (m > 0) & (im.sum(2) > 200); im[m] = g[m]                    # a scrap of the studio by her neck
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(385, 834), (735, 830), (735, 842), (385, 846)])], 1); im[m > 0] = (143, 184, 238)                                   # the old brows' ends under the fringe
    im = ink(im, lambda c: tears(c, ((812, 915), (836, 1015)))); im = star(im, 700, 1196, 130, .27, .6)
    return ink(np.ascontiguousarray(im[..., :3]), lambda c: text(c, "HELP.", 540, 462, 262, (.99, .80, .25), line=24))[..., :3]
def checks(im):
    d = im.copy(); o = d.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(d, .6, o, .4, 0); s = np.full((960, 1480, 3), 245, np.uint8); f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA)
    s[:, :540] = f(im, (540, 960)); s[:, 550:1090] = f(d, (540, 960)); s[10:223, 1110:1230] = f(im, (120, 213)); s[240:720, 1110:1470] = f(im[240:1680], (360, 480)); return s
if __name__ == '__main__': im = cover(); cv2.imwrite(CO + 'cover_otto_A_v2.png', im); cv2.imwrite(CO + 'cover_otto_A_v2_checks.png', checks(im))
