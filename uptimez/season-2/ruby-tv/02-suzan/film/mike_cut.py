"""Mike as his own layer, and the plates behind him, for the record montage."""
from suzan_record_montage import *
fx = lambda P, k='rally': np.int32([((x - OFF.get(k, (125, Y0))[0]) * K, (y - OFF.get(k, (125, Y0))[1]) * K + 238) for x, y in P])
POLY = dict(rally=[(555, 1090), (600, 1030), (720, 1012), (830, 1040), (874, 1110), (862, 1185), (848, 1215), (846, 1270), (812, 1312), (905, 1365), (955, 1480), (1030, 1605), (1070, 1640), (1078, 1742), (985, 1732), (955, 1690), (905, 1600), (908, 1800), (890, 1845), (905, 2300), (918, 2400), (850, 2412), (810, 2330), (778, 2285), (775, 2335), (600, 2355), (605, 2295), (690, 2255), (650, 1835), (635, 1790), (642, 1570), (520, 1675), (500, 1712), (420, 1712), (395, 1640), (430, 1585), (500, 1598), (640, 1385), (690, 1360), (645, 1290), (640, 1175), (560, 1150)],
            stage=[(505, 1010), (540, 910), (680, 862), (800, 920), (812, 1080), (960, 1100), (1050, 1300), (1030, 1470), (1005, 1500), (990, 1610), (1025, 1910), (1045, 2030), (930, 2020), (930, 1900), (880, 1600), (790, 1890), (790, 1950), (610, 1985), (610, 1940), (700, 1880), (675, 1600), (735, 1480), (720, 1340), (600, 1535), (560, 1610), (505, 1600), (495, 1510), (560, 1465), (640, 1180), (690, 1180), (620, 1110), (595, 1010)],
            you=[(525, 1040), (560, 960), (700, 855), (850, 855), (925, 940), (905, 1200), (860, 1310), (805, 1400), (985, 1480), (1000, 1660), (1060, 1700), (1060, 1590), (1130, 1545), (1290, 1570), (1240, 1780), (1160, 1850), (1140, 1910), (1000, 1945), (930, 1860), (925, 1990), (1030, 2080), (1100, 2130), (1449, 2290), (1449, 2576), (470, 2576), (470, 2400), (435, 2330), (480, 2100), (365, 1950), (385, 1540), (440, 1480), (620, 1400), (610, 1330), (540, 1190)])


BASE_R = cv2.warpAffine(BASE['rally'], np.float32([[1, 0, 0], [0, 1, (Y0 - 660) * K]]), (W, H))


def cut(k):
    """pour the background in from outside; it stops at the ink line, so the line stays with Mike."""
    im = BASE[k]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [fx(POLY[k], k)], 255); P = cv2.dilate(m, cv2.getStructuringElement(2, (37, 37))); core = cv2.erode(m, cv2.getStructuringElement(2, (41, 41)))
    lum = im.max(2); wall = ((lum < 112) & (P > 0)).astype(np.uint8); hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    suit = (((hs[..., 0] > 104) & (hs[..., 0] < 118) & (hs[..., 1] > 185)) | (((hs[..., 0] < 4) | (hs[..., 0] > 174)) & (hs[..., 1] > 185) & (hs[..., 2] > 150))) & (m > 0)
    if k == 'rally':
        d = np.max([np.abs(BASE[a].astype(int) - BASE[b].astype(int)).max(2) for a, b in (('rally', 'metro'), ('rally', 'mall'), ('metro', 'mall'))], 0); d = cv2.blur(d.astype(np.float32), (3, 3)); same = d < 34; same[500:690, 470:672] = True; same[690:790, 470:652] = True; same[790:850, 470:655] = True; R = np.zeros((H, W), np.uint8); cv2.fillPoly(R, [np.int32([(762, 1068), (800, 1058), (838, 1066), (866, 1092), (872, 1128), (850, 1150), (800, 1140), (776, 1110)])], 1); wall &= (same | (R > 0)).astype(np.uint8); core[(d > 34) & ~same] = 0; core[R > 0] = 255; suit &= d < 60; core[640:800, 485:560] = np.where(cv2.erode(m, np.ones((13, 13)))[640:800, 485:560] > 0, 255, core[640:800, 485:560]); core[(R > 0) & (hs[..., 0] > 90) & (hs[..., 0] < 125) & (hs[..., 1] > 60)] = 0; wall[(R > 0) & (hs[..., 0] > 90) & (hs[..., 0] < 125) & (hs[..., 1] > 60)] = 0
    block = (wall > 0) | (core > 0) | suit; f = np.where(block, 0, 255).astype(np.uint8); f = cv2.copyMakeBorder(f, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=255); fm = np.zeros((H + 4, W + 4), np.uint8); cv2.floodFill(f, fm, (0, 0), 128); a = np.where(f[1:-1, 1:-1] == 128, 0, 255).astype(np.uint8)
    o = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (13, 13))); n, L, sta, _ = cv2.connectedComponentsWithStats(o); o = np.where(L == 1 + sta[1:, 4].argmax(), 255, 0).astype(np.uint8); return cv2.bitwise_and(a, cv2.dilate(o, cv2.getStructuringElement(2, (7, 7))))


def plate(im, a):
    """the picture with Mike taken out; only a band of some 30 px is ever seen."""
    m = cv2.dilate(a, np.ones((9, 9))); s = cv2.inpaint(cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA), cv2.dilate(cv2.resize(m, (W // 4, H // 4)), np.ones((3, 3))), 6, cv2.INPAINT_TELEA); s = cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC); w = cv2.GaussianBlur(m, (5, 5), 0)[..., None] / 255.; return (im * (1 - w) + s * w).astype(np.uint8)


def plate2(k, a, neck):
    """above the shoulders the wall comes from his take 44-pov: the same hall, no Mike."""
    p = plate(BASE[k], a)
    if k in ('metro', 'mall', 'dog', 'cop', 'dummy', 'green'): return p
    ox, oy = OFF.get(k, (125, Y0)); M = np.float32([[1, 0, (125 - ox) * K], [0, 1, (Y0 - oy) * K]]); q = cv2.warpAffine(BASE['pov'], M, (W, H), borderMode=cv2.BORDER_REPLICATE); w = cv2.GaussianBlur(cv2.dilate(a, np.ones((7, 7))), (5, 5), 0).astype(np.float32) / 255; w *= np.clip((neck - np.arange(H)) / 60., 0, 1)[:, None]; w[:300] = 0; w = w[..., None]; return (p * (1 - w) + q * w).astype(np.uint8)


if __name__ == '__main__':
    o = []
    for k in ('rally', 'stage', 'you'):
        a = cut(k); cv2.imwrite(WORK + 'picks/mike_%s_mask.png' % k, a); g = np.full((H, W, 3), (90, 200, 90), np.uint8); w = a[..., None] / 255.; o += [(BASE[k] * w + g * (1 - w)).astype(np.uint8)[230:], plate(BASE[k], a)[230:]]
    cv2.imwrite(WORK + 'mike_cut.jpg', np.hstack([cv2.resize(i, (330, 516), interpolation=3) for i in o]))
