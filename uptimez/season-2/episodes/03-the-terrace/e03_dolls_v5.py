"""E03 v5: people cut whole (hair, clothes, outline) off Tomas's paintings, so each moves as one and the terrace stands."""
import e03_date_v5 as Z
from e03_date_v5 import *
EL = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
def figure(im, sure, maybe, not_=(), r=15, small=300, core=()):
    """the person's own colours (not terrace purple, not a lit window, not ink) joined to the sure points, holes filled, his outline drawn round: (picture with a clean outline, alpha)"""
    q = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s_, v = q[..., 0], q[..., 1], q[..., 2]; terr = (h > 122) & (h < 172) & (s_ > 38) & (v > 74); win = (h > 15) & (h < 22) & (s_ > 116) & (s_ < 160) & (v > 215); ink = v < 42; z = np.zeros((H, W), np.uint8); [cv2.fillPoly(z, [np.int32(p)], 1) for p in maybe]; [cv2.fillPoly(z, [np.int32(p)], 0) for p in not_]
    sky = (YY < 413) & (v > 150) & (s_ < 165) & ((h < 13) | (h > 150)); glo = (s_ > 20) & (s_ < 84) & (v > 82) & (v < 205) & ((h < 26) | (h > 160)); sky = sky | glo; tab = (h > 99) & (h < 114) & (s_ > 75) & (v > 88); co = np.zeros((H, W), np.uint8); [cv2.fillPoly(co, [np.int32(p)], 1) for p in core]; m = ((((~terr) & (~win) & (~ink) & (~sky) & (~tab)) | (co > 0)) & (z > 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(3)); n, L, S, _ = cv2.connectedComponentsWithStats(m, connectivity=4); sz = np.zeros((H, W), np.uint8); [cv2.fillPoly(sz, [np.int32(p)], 1) for p in sure]; keep = [k for k in range(1, n) if S[k, 4] > small and (sz[L == k].any())]; m = np.isin(L, keep).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(13)); f = 1 - m; n, L, S, _ = cv2.connectedComponentsWithStats(f, connectivity=4); m |= np.isin(L, [k for k in range(1, n) if S[k, 4] < 700]).astype(np.uint8)
    m = (cv2.GaussianBlur(m * 255, (0, 0), 2.6) > 127).astype(np.uint8); out = cv2.GaussianBlur(cv2.distanceTransform(1 - m, cv2.DIST_L2, 5), (0, 0), 1.6); o = np.clip(r / 2. + .5 - out, 0, 1) * cv2.GaussianBlur(z * 255, (0, 0), .8) / 255.; p = im.copy(); k = np.clip((out - .4) / 1.4, 0, 1); far = mix(p, np.full_like(p, np.uint8([x * 255 for x in INK[::-1]])), np.float32(k)); return far, np.float32(o)
dd = lambda pts, col=0, row=0: tuple(D(x, y, col, row) for x, y in pts)
@once
def couple():
    a = pic("4_fight/flirt_sofia_boils.jpg"); rim = dd([(1790, 376), (1850, 371), (1920, 370), (2000, 374), (2100, 392), (2200, 421), (2283, 470)], 2); return figure(a, [((358, 380), (1075, 330), (1075, 930), (620, 850), (358, 840))], [((352, 380), (700, 330), (1078, 330), (1078, 960)) + rim[::-1] + ((352, 846),)], not_=[((862, 534), (892, 534), (892, 598), (876, 592), (864, 572)), ((930, 578), (1003, 578), (1003, 608), (940, 604)), ((632, 552), (643, 552), (643, 606), (632, 602)), ((868, 470), (1080, 470), (1080, 588), (930, 588), (886, 600)), ((997, 740), (1080, 740), (1080, 800), (1000, 800)), ((641, 480), (650, 480), (652, 590), (641, 590))], r=13, core=[((470, 660), (585, 660), (590, 838), (490, 838))])
@once
def standing():
    a = pic("4_fight/cry_hug.jpg"); a = cv2.warpAffine(a, np.float32([[1, 0, -42], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE); k = .84; w = cv2.warpAffine(pic("5_spoon/sofia_blush_client_cross.jpg"), np.float32([[k, 0, 167 - k * 232], [0, k, 511 - k * 641]]), (W, H), flags=cv2.INTER_AREA); a = mix(a, w, ell(167, 511, 76, 46, 10))
    pts = lambda *p: tuple((x / .72 - 42, y / .72 + 330) for x, y in p); P_ = pts((8, 0), (232, 0), (232, 150), (284, 240), (298, 330), (298, 440), (132, 440), (127, 345), (66, 345), (14, 345), (14, 306), (8, 300)); return figure(a, [P_], [P_], not_=[((345, 845), (420, 845), (420, 960), (345, 960)), ((264, 550), (314, 550), (314, 606), (297, 603), (284, 588), (266, 576)), ((275, 480), (330, 480), (330, 640), (300, 590), (275, 575)), ((98, 562), (128, 588), (116, 612), (92, 600)), ((264, 672), (274, 655), (290, 664), (297, 740), (281, 742), (268, 712))], r=13)
@once
def penhand():
    """the Client's writing hand with the pen, from his library sheet (S, row 1 cell 4), enlarged"""
    a = cv2.imread("/home/claude/ag/canon/the-blueprint/rough_work/pic_hands/client_gemini/library_v2/client_library_S_signing.png")[150:246, 800:900]; k = 8; b = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); b = cv2.bilateralFilter(b, 15, 40, 9); return b
if __name__ == "__main__":
    g = np.full((H, W, 3), (90, 200, 90), np.uint8); r = [mix(g, *couple()[:2])[330:1130], mix(g, *standing()[:2])[330:1130, :600]]; cv2.imwrite("/tmp/e3h/p1.jpg", cv2.resize(np.hstack(r), None, fx=.8, fy=.8)); cv2.imwrite("/tmp/e3h/p2.jpg", penhand())
