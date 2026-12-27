"""S2 E03 The Terrace: covers v1, three concepts (docs/rules-covers.md 0-2). Drawn with the film's own figures through a cover camera, on a plain evening wall; the season's gold title is imported (cover_hero_v1).
  A  BEST DATE EVER!  all three stained, all three smiling (Sofia's line; the picture denies it)
  B  OOPS.            Sofia with the spoon and a side look, Ruby stained and still smiling (Sofia's line)
  C  PERFECT.         Ruby pours over his hand and smiles, he is horrified (his own line)
  python3 cover_e03_v1.py [A B C]      env E02_CUT, KOKORO_DIR as the film"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); WHICH = sys.argv[1:] or ["A", "B", "C"]; sys.argv = ["x"]; sys.path.insert(0, HERE)
import cv2, numpy as np
import e03_film_v8 as F8
from e03_film_v8 import *
sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); sys.argv = ["x", "/tmp", "/tmp", "/tmp"]
import cover_hero_v1 as HC
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers")
def nocap(fn):
    b = M.bubble; M.bubble = lambda im, *a, **q: im
    try: return fn()
    finally: M.bubble = b
def src_a(d=18):
    k = HV.over_cam, HV.glow, HV.cam; HV.over_cam = lambda im: im; HV.glow = lambda im, *a, **q: im; HV.cam = lambda im, *a: im
    try: im = HV.d_trio(d).copy(); im[1300:] = im[1300]; return im                                    # the cloth runs on down: no floor
    finally: HV.over_cam, HV.glow, HV.cam = k
def src_b(d=12): return nocap(lambda: V7.plate_t(tabled(V7.tspace(F.d8b, d, F, "CAM3"), RAW, d, False), True))
def src_c():
    """his painting; the lamp's red light on the cloth is taken off, the camera stays out of the cover"""
    a = cv2.resize(cv2.imread(G + "1_pour/D_shock.jpg"), (W, H), interpolation=cv2.INTER_AREA); b = a.astype(int); r = (YY > 1290) & (XX < 900) & ((XX > 110) | (YY > 1400)) & (np.abs(b - np.median(b[1300:1310, 60:120].reshape(-1, 3), 0)).max(2) < 150) & (b[..., 1] > 48); r = cv2.GaussianBlur(cv2.morphologyEx(r.astype(np.uint8), cv2.MORPH_OPEN, EL(9)) * 255, (0, 0), 1) / 255.; q = np.full_like(a, np.uint8(np.median(b[1300:1310, 60:120].reshape(-1, 3), 0))); return mix(a, q, r * (YY < 1640))
def wall(top=(120, 52, 92), low=(150, 72, 128)):
    """a plain lit evening wall, the light behind the heads"""
    q = np.linspace(0, 1, H)[:, None, None]; g = (np.float32(top) * (1 - q) + np.float32(low) * q) * np.ones((1, W, 1)); y, x = np.mgrid[0:H, 0:W]; l = np.exp(-(((x - 540) / 640) ** 2 + ((y - 950) / 620) ** 2))[..., None]; return np.clip(g + np.float32((50, 44, 58)) * l, 0, 255).astype(np.uint8)
def matte(im, rim, cut=(), keep=(), K=41):
    """people and table without the terrace: the evening colours above the table's rim go; what is left thin or small (rails, windows, lights) goes too, unless a box keeps it"""
    x0, y0, x1, y1 = HAIR.get(rim, (0, 0, 0, 0)); hz = np.zeros((H, W), bool); hz[y0:y1, x0:x1] = True          # his hair is as dark as an outline
    q = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s, v = q[..., 0], q[..., 1], q[..., 2]; bg = (h > 118) & (h < 164) & (s > 50) & (v > 72); bg = (bg | (YY < SKY[rim]) | ((h < 15) | (h > 158)) & (s > 30) & (s < 125) & (v > 82) & (v < 178) & ~hz) & (YY < rim)
    n, L, S, _ = cv2.connectedComponentsWithStats(bg.astype(np.uint8), connectivity=4); bg = np.isin(L, [i for i in range(1, n) if S[i, 4] > 260]); fg = (~bg).astype(np.uint8); z = np.zeros((H, W), np.uint8); [cv2.fillPoly(z, [np.int32(p)], 1) for p in keep]
    core = cv2.morphologyEx(fg, cv2.MORPH_OPEN, EL(K)); core[rim:] = 1; m = fg & (cv2.dilate(core, EL(33)) | z); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(7)) | (m & z); c = np.zeros((H, W), np.uint8); [cv2.fillPoly(c, [np.int32(p)], 1) for p in cut]; m[c > 0] = 0
    ink = ((v < 62) & (YY < rim)).astype(np.uint8); body = cv2.morphologyEx(m & (1 - ink), cv2.MORPH_OPEN, EL(9)) | (m & z & (1 - ink)) | cv2.morphologyEx(ink & m, cv2.MORPH_OPEN, EL(17)); m0 = m.copy(); m = m & (cv2.dilate(body, EL(21)) | (1 - ink) & body | (YY >= rim).astype(np.uint8))          # an outline stays only next to what it outlines
    m[hz] = m0[hz]
    for a, b_, c_, d_ in WIN.get(rim, ()): y_ = (h[b_:d_, a:c_] > 15) & (h[b_:d_, a:c_] < 28) & (v[b_:d_, a:c_] > 170); m[b_:d_, a:c_] &= 1 - cv2.dilate(y_.astype(np.uint8), EL(3))
    n, L, S, _ = cv2.connectedComponentsWithStats(m); m = np.isin(L, [i for i in range(1, n) if S[i, 4] > 900]).astype(np.uint8); return cv2.GaussianBlur(m * 255, (0, 0), .9) / 255.
HAIR = {850: (762, 470, 970, 610), 1100: (640, 360, 1045, 575)}
SKY = {850: 405, 900: 325, 1100: 240}
def shot(im, m, c, big=2):
    """(width, cx, cy) with cy landing on y 1100"""
    w, cx, cy = c; k = W / w; T = np.float32([[k, 0, 540 - cx * k], [0, k, 1100 - cy * k]]); a = cv2.warpAffine(im, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.addWeighted(a, 1.35, cv2.GaussianBlur(a, (0, 0), 2), -.35, 0); return mix(wall(), a, cv2.warpAffine(np.float32(m), T, (W, H), borderMode=cv2.BORDER_REPLICATE))
D = lambda y0, off, *P: [[(x * .8114, (y - off) * .8114 + y0) for x, y in p] for p in P]                      # boxes read off the review sheet
CUT = {
 "A": D(380, 0, ((0, 150), (28, 150), (28, 260), (0, 260)), ((436, 232), (440, 300), (446, 400), (448, 435), (425, 520), (411, 520), (404, 432), (392, 418), (383, 398), (410, 350), (423, 300), (426, 235)), ((420, 522), (508, 522), (508, 568), (427, 572)), ((792, 170), (940, 170), (938, 260), (922, 270), (922, 372), (880, 400), (832, 402), (806, 345), (793, 325), (795, 250), (788, 240)), ((754, 525), (785, 525), (788, 568), (747, 568)), ((1190, 170), (1331, 170), (1331, 300), (1202, 310), (1200, 250), (1188, 235)), ((100, 490), (127, 490), (123, 550), (100, 550)))
  + [((0, 840), (97, 840), (92, 888), (58, 908), (28, 928), (4, 952), (0, 1400)), ((1063, 780), (1080, 780), (1080, 1920), (1012, 1920), (1012, 1080), (1038, 1000), (1050, 940))],
 "B": D(300, 641, ((0, 870), (11, 870), (9, 1000), (0, 1010)), ((586, 900), (612, 895), (598, 1050), (595, 1180), (590, 1250), (520, 1235), (497, 1207), (540, 1130), (566, 1040), (574, 965), (588, 958)), ((1090, 860), (1290, 860), (1276, 1050), (1295, 1140), (1230, 1200), (1125, 1185), (1100, 1110), (1096, 1050), (1086, 960)), ((740, 655), (1000, 655), (990, 684), (880, 685), (750, 684)), ((130, 1335), (157, 1335), (148, 1405), (130, 1405)), ((186, 1140), (200, 1140), (200, 1200), (186, 1216)))
  + [((0, 895), (116, 895), (116, 1024), (50, 1054), (8, 1100), (0, 1110))],
 "C": D(230, 1442, ((572, 1625), (872, 1625), (855, 1685), (800, 1775), (793, 1870), (763, 1900), (763, 1990), (760, 2110), (700, 2130), (600, 2030), (586, 1950), (570, 1870), (566, 1700)), ((1272, 1640), (1331, 1640), (1331, 1950), (1297, 1950), (1282, 1880), (1277, 1800), (1262, 1720)), ((870, 1625), (950, 1630), (905, 1650), (866, 1660)), ((1078, 1625), (1331, 1625), (1331, 1680), (1250, 1690), (1200, 1662), (1140, 1642)), ((60, 2458), (87, 2458), (87, 2484), (60, 2484)), ((482, 2465), (501, 2465), (521, 2498), (480, 2492)))}
CUT["C"] += [((968, 402), (1045, 402), (1045, 500), (1030, 500), (1024, 478))]; CUT["A"] += [((349, 515), (366, 515), (360, 570), (349, 570)), ((996, 922), (1080, 922), (1080, 1030), (1007, 1030))]
WIN = {850: ((298, 685, 332, 742), (92, 780, 118, 842), (958, 562, 978, 588)), 900: ((398, 732, 424, 802),)}          # slivers of the lit windows beside them
KEEP = {"A": D(380, 0, ((130, 325), (160, 325), (160, 460), (130, 460)), ((750, 238), (792, 238), (792, 334), (750, 334))), "B": D(300, 641, ((150, 1100), (190, 1100), (190, 1240), (150, 1240)), ((1028, 972), (1092, 972), (1092, 1104), (1028, 1104))), "C": ()}
SETS = {"A": (src_a, 850, (940, 535, 735), (("BEST DATE", 205, 412), ("EVER!", 205, 610))), "B": (src_b, 900, (900, 460, 790), (("OOPS.", 300, 490),)), "C": (src_c, 1100, (1050, 545, 790), (("PERFECT.", 235, 460),))}
def cover(n):
    f, rim, c, T = SETS[n]; im = f(); o = shot(im, matte(im, rim, CUT[n], KEEP[n]), c)
    for t, s, y in T: o = HC.title(o, t, size=s, y=y)
    return o
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); HC.OUT = OUT; Q = []
    for n in WHICH: im = cover(n); cv2.imwrite(OUT + "/cover_e03_%s_v1.png" % n, im); Q.append(HC.checks("e03_" + n, im))
    if len(Q) == 3: cv2.imwrite(OUT + "/cover_e03_ABC_feed.png", np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in Q]))
