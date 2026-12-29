"""Tomas's picture of Ruby and the Client (gemini/RC_take.jpg) made the base of sequence A: our Ruby's features from E03 on her face, turned to the left; the two apart, so that no hand lies on another; his whole hand; our own terrace.
python3 base_rc.py -> art/base_rc.png"""
import os, cv2, numpy as np
import work_t1 as T
H_ = T.HERE; W, H = 1449, 2576; k_ = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2); INK = (22, 26, 38)
lab = lambda i: cv2.cvtColor(np.float32(i) / 255, cv2.COLOR_BGR2LAB)


def fig(im, bgd, poly, ink=12):
    """the figure inside a loose outline: what is neither the row's own background nor ink, and the ink round it"""
    p = np.zeros((H, W), np.uint8); cv2.fillPoly(p, [np.int32(poly)], 255); L = lab(im); d = np.minimum.reduce([np.linalg.norm(L - lab(b), axis=2) for b in bgd]); dark = im.max(2) < 88
    I = np.uint8((p > 0) & ~dark & (d > 13)); I = cv2.morphologyEx(I, cv2.MORPH_OPEN, k_(1)); n, l, s, c = cv2.connectedComponentsWithStats(I); inner = cv2.erode(p, k_(16)); keep = np.zeros(n, bool)
    for i in range(1, n): keep[i] = s[i, 4] > 60 and (inner[l == i] > 0).mean() > .5
    I = np.uint8(keep[l]) * 255; m = cv2.bitwise_or(I, np.uint8(dark & (cv2.dilate(I, k_(ink)) > 0) & (p > 0)) * 255); return cv2.morphologyEx(m, cv2.MORPH_CLOSE, k_(3))


def over(bg, im, m, dx=0):
    M = np.float32([[1, 0, dx], [0, 1, 0]]); a = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (0, 0), 1.)[..., None] / 255.; return (bg * (1 - a) + cv2.warpAffine(im, M, (W, H)) * a).astype(np.uint8)


RUBY = [(400,690),(520,705),(600,770),(628,870),(616,960),(617,1030),(610,1094),(572,1100),(593,1180),(592,1300),(603,1400),(618,1440),(628,1510),(622,1545),(604,1574),(575,1572),(575,1680),(530,1690),(515,1850),(575,1950),(545,1975),(440,1965),(440,1850),(430,1690),(415,1700),(395,1850),(436,1950),(405,1980),(310,1965),(310,1850),(318,1690),(280,1680),(275,1600),(225,1590),(208,1510),(225,1430),(225,1330),(190,1230),(165,1130),(165,1000),(190,900),(190,800),(250,730),(330,700)]
CLIENT = [(936,585),(1030,585),(1125,650),(1145,820),(1130,940),(1270,1020),(1330,1150),(1345,1380),(1350,1620),(1200,1650),(1155,1580),(1150,1790),(1210,1900),(1200,1965),(965,1965),(965,1590),(936,1590)]


def features(a, e):
    """her face: skin, then the eyes, brows, nose and lips of E03's Ruby, a little to the left"""
    f = np.zeros((H, W), np.uint8); cv2.fillPoly(f, [np.int32([(344,846),(560,846),(568,900),(566,945),(530,1005),(505,1056),(450,1064),(400,1050),(384,990),(340,950),(336,900)])], 255); skin = np.median(a[985:1030, 350:385].reshape(-1, 3), 0); g = cv2.GaussianBlur(f, (0, 0), 2)[..., None] / 255.; a = (a * (1 - g) + skin * g).astype(np.uint8)
    k = 1.12; M = np.float32([[k, 0, 424 - 697 * k], [0, k, 938 - 755 * k]]); q = cv2.warpAffine(e, M, (W, H), flags=cv2.INTER_CUBIC); s = np.zeros((e.shape[0], e.shape[1]), np.uint8); es = np.median(e[830:850, 600:625].reshape(-1, 3), 0)
    cv2.fillPoly(s, [np.int32([(585,664),(812,664),(822,720),(812,762),(772,800),(742,850),(655,850),(622,800),(600,762),(578,720)])], 255); dk = np.uint8((np.abs(e.astype(int) - es).max(2) > 14) & (s > 0)) * 255
    dk = cv2.morphologyEx(dk, cv2.MORPH_CLOSE, k_(3)); m = cv2.GaussianBlur(cv2.warpAffine(cv2.dilate(dk, k_(2)), M, (W, H)), (0, 0), 1.)[..., None] / 255.; return (a * (1 - m) + q * m).astype(np.uint8)


def hand(im, x, y, side, k=1.14):
    """the canon's own hanging hand of the Client (row client_hands, Gemini, Coming to the Meeting); the middle of its wrist on (x, y); side -1 = the other hand"""
    q = cv2.imread(os.path.join(H_, "art", "client_hands_cut.png"), cv2.IMREAD_UNCHANGED)[1430:1690, 170:360].copy(); v = q[..., :3].astype(int); f = np.uint8(((v[..., 1] > v[..., 2] - 4) | (v[..., 0] > v[..., 2] - 4)) & (v.max(2) > 70)) * 255
    q[..., 3][cv2.dilate(f, k_(1)) > 0] = 0; q[:10] = 0                                                                                       # its old jacket and wall round the edge, and the shade of its old cuff
    if side < 0: q = q[:, ::-1].copy()
    ax = 88 if side > 0 else 190 - 88; return T.G.put(im, q, k, x, y, ax, 10)


def main():
    a = cv2.imread(os.path.join(H_, "gemini", "RC_take.jpg")); e = cv2.imread(os.path.join(T.E3, "set_gemini", "2_three", "take2_picked.jpg")); bg = cv2.resize(T.terrace(), (W, H), interpolation=cv2.INTER_CUBIC)
    def grab(poly):                                                                                                                    # the big man by GrabCut: his trousers are as dark as ink
        g = np.zeros((H, W), np.uint8); cv2.fillPoly(g, [np.int32(poly)], cv2.GC_PR_FGD)
        for q in ([(936,640),(1090,700),(1085,960),(1230,1060),(1290,1300),(1290,1380),(1180,1500),(1125,1545),(1110,1780),(1165,1890),(1000,1900),(985,1585),(936,1560)], [(1200,1410),(1325,1410),(1325,1480),(1210,1490)]): cv2.fillPoly(g, [np.int32(q)], cv2.GC_FGD)
        cv2.grabCut(a, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); m = np.uint8((g & 1) > 0) * 255; n, l, st, _ = cv2.connectedComponentsWithStats(m); return cv2.morphologyEx(np.uint8(l == 1 + np.argmax(st[1:, 4])) * 255, cv2.MORPH_CLOSE, k_(4))
    rows = [np.repeat(np.median(a[:, x0:x1], 1)[:, None], W, 1).astype(np.uint8) for x0, x1 in ((20, 60), (1400, 1440), (840, 860))]; rows[2][:1960] = rows[0][:1960]
    mr = grab(CLIENT); ax = 936.5; F = np.float32([[-1, 0, 2 * ax], [0, 1, 0]]); mir, ml = cv2.warpAffine(a, F, (W, H)), cv2.warpAffine(mr, F, (W, H)); side = np.zeros((H, W), np.uint8)
    cv2.fillPoly(side, [np.int32([(0,1130),(730,1130),(706,1350),(690,1480),(712,1540),(712,1680),(0,1680)])], 255); c = np.where(side[..., None] > 0, mir, a)                     # his arm beside her: his other one mirrored
    own = cv2.bitwise_or(mr, ml); cv2.fillPoly(own, [np.int32([(480,1403),(680,1403),(682,1560),(735,1560),(735,1700),(480,1700)])], 0); cv2.fillPoly(own, [np.int32([(1194,1403),(1449,1403),(1449,1700),(1138,1700),(1138,1562),(1191,1553)])], 0)      # both painted hands off
    seam = np.zeros((H, W), np.uint8); cv2.rectangle(seam, (890, 1568), (982, 1712), 255, -1); own = cv2.bitwise_or(own, cv2.morphologyEx(np.uint8((a.max(2) < 75) & (seam > 0)) * 255, cv2.MORPH_CLOSE, k_(2))); cv2.circle(own, (936, 634), 14, 255, -1)
    im = over(bg, c, own); im[1455:1492, 688:697] = im[1455:1492, 698:707]; im = hand(im, 611, 1398, 1); im = hand(im, 1262, 1398, -1); wm = np.zeros((H, W), np.uint8); cv2.circle(wm, (1298, 1441), 38, 255, -1, cv2.LINE_AA); cv2.fillPoly(wm, [np.int32([(1206,1418),(1262,1412),(1266,1466),(1212,1472)])], 255); im = over(im, a, wm)
    b = features(a, e); mb = fig(a, rows, RUBY); shoes = np.zeros((H, W), np.uint8); cv2.fillPoly(shoes, [np.int32(RUBY)], 255); shoes[:1840] = 0; mb = cv2.bitwise_or(mb, cv2.morphologyEx(np.uint8((a.max(2) < 80) & (shoes > 0)) * 255, cv2.MORPH_OPEN, k_(2))); im = over(im, b, mb, -116); cv2.imwrite(os.path.join(H_, "art", "base_rc.png"), im); return im


if __name__ == "__main__":
    main()
