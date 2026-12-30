"""How it was: he signs, and does not look up (Tomas 28 Dec: my drawn arm was awful). His body and both hands are the library's painted signing pose (client_S_signing.png, cell 4),
his head is E03's own; only the hand with the pen moves, from the wrist. setup(film) gives s_sign(d)."""
import cv2, cairo, math, numpy as np
K, OX, OY = 4.6, 108, 237                                                         # library cell -> frame
PEN = ((58, 190), (66, 190), (75, 192.6), (86, 190.6), (87, 187.6), (75.6, 174), (76, 169), (80, 167.4), (84, 170), (90, 172.4), (95, 184), (96, 190), (103, 196), (107.6, 204), (107, 209), (110, 215), (113.2, 224), (111, 225), (104, 218.6), (100, 213.6), (96.6, 214.6), (93, 220.4), (84, 223), (75, 221.6), (69, 218.6), (66, 215.4), (58, 214.4))
LOWL = ((36, 190), (38.4, 200), (41.4, 206), (47, 211.4), (54, 215), (60, 216.4), (66, 216), (76, 216), (76, 190))
LOWR = ((150, 200), (146.4, 208), (142, 214.6), (142, 219), (145, 222), (147.4, 222), (149, 225), (152.6, 226), (156, 224.6), (159.6, 226.4), (162, 225.4), (164, 227.4), (167.4, 227.4), (171, 225), (175, 220.6), (181, 219.6), (185, 216), (190, 215.6), (196, 214), (202, 209.6), (207, 200))
HEAD = ((849, 474), (919, 483), (961, 522), (965, 562), (963, 592), (973, 610), (971, 630), (955, 648), (951, 672), (941, 690), (926, 705), (906, 718), (880, 722), (850, 721), (815, 716), (797, 708), (778, 692), (766, 675), (762, 660), (761, 632), (752, 624), (747, 608), (751, 592), (763, 581), (762, 540), (771, 520), (786, 493))
FOLD = ((492, 1160), (884, 1160), (926, 1356), (450, 1356))
def setup(F):
    W, H, V5, S2 = F.W, F.H, F.V5, F.S2; mix, ez = F.mix, F.ez; memo = {}
    def pol(P, w, h, k=1., s=.8): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.float32(P) * k * 16))], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(np.float32(m) / 255, (0, 0), s)
    def layers():
        a = cv2.imread(S2 + "/characters/gemini_hand_examples/client_S_signing.png")[2:255, 770:1022]; h, w = a.shape[:2]; k = K; b = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); b = cv2.bilateralFilter(b, 7, 26, 5); g = cv2.GaussianBlur(b, (0, 0), 3.2); b = cv2.addWeighted(b, 1.9, g, -.9, 0); BH, BW = b.shape[:2]
        f = a.copy(); fm = np.zeros((h + 2, w + 2), np.uint8); f[205:] = 0
        for sx in (8, w - 9): cv2.floodFill(f, fm, (sx, 100), (0, 0, 0), (14,) * 3, (14,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY)
        body = 1 - np.float32(fm[1:-1, 1:-1] > 0); body[205:] = 0; body[:125] = 0; body = cv2.resize(body, (BW, BH), interpolation=cv2.INTER_CUBIC); body = np.clip((cv2.GaussianBlur(body, (0, 0), 2.6) - .5) * 1.6 + .32, 0, 1); body[:int(127 * k)] = 0; body[int(204.6 * k):] = 0
        hand = pol(PEN, BW, BH, k); low = np.maximum(pol(LOWL, BW, BH, k), pol(LOWR, BW, BH, k)); green = np.median(b[int(176 * k):int(180 * k), int(98 * k):int(103 * k)].reshape(-1, 3), 0)
        u = b.copy(); keep = np.zeros((BH, BW), np.float32); keep[:, :int(74 * k)] = 1; keep = cv2.GaussianBlur(keep, (0, 0), 1); gone = np.clip(cv2.dilate(hand, np.ones((21, 21))) * (1 - keep * (np.arange(BH)[:, None] > 187 * k)), 0, 1); u = mix(u, np.full_like(u, green.astype(np.uint8)), gone)
        s_ = np.zeros((BH, BW), np.uint8); cv2.line(s_, (int(104.7 * k), int(150 * k)), (int(107.2 * k), int(205 * k)), 255, 7, cv2.LINE_AA); u = mix(u, np.full_like(u, 18), np.float32(s_) / 255 * (gone > .02))
        for P, c in ((((145, 164), (166.4, 163), (168, 182), (146.4, 183)), green), ([(94.4 + 4.6 * math.cos(q / 3), 150.4 + 4.8 * math.sin(q / 3)) for q in range(19)], np.median(b[int(141 * k):int(144 * k), int(96 * k):int(100 * k)].reshape(-1, 3), 0))): q_ = pol(P, BW, BH, k, 1.2); q_ = q_ if len(P) == 4 else q_ * cv2.GaussianBlur(np.float32(cv2.medianBlur(np.uint8(b[..., 2].astype(int) > b[..., 1].astype(int) + 14), 15)), (0, 0), 1); u = mix(u, np.full_like(u, np.uint8(c)), q_)
        s_ = np.zeros((BH, BW), np.uint8); cv2.line(s_, (int(164.6 * k), int(165 * k)), (int(169.4 * k), int(180 * k)), 255, 6, cv2.LINE_AA); u = mix(u, np.full_like(u, 20), np.float32(s_) / 255)
        um = np.maximum(body, low); _, L_, S_, _ = cv2.connectedComponentsWithStats(np.uint8(um > .4)); um = um * cv2.dilate(np.uint8(L_ == 1 + S_[1:, 4].argmax()), np.ones((5, 5), np.uint8)); um = cv2.GaussianBlur(cv2.erode(um, np.ones((3, 3))), (0, 0), .8)
        rim = np.clip(um - cv2.GaussianBlur(cv2.erode(um, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 1), 0, 1); rim[:int(132 * k)] = 0; u = mix(u, np.full_like(u, (17, 21, 33)), np.clip(rim * 1.15, 0, 1) * .92); A = np.float32([[1, 0, OX], [0, 1, OY]]); put = lambda x: cv2.warpAffine(x, A, (W, H)); return put(u), put(um), put(b), put(hand)
    def plate():
        p = V5.signset2().copy(); r = p.copy(); col = np.median(p[:, 992:1012], 1)[:, None].astype(np.uint8); wall = p[690:700, 1070:1078].reshape(-1, 3).mean(0).astype(np.uint8); p[440:700, 742:986] = np.broadcast_to(col, p.shape)[440:700, 742:986]; p[700:846, 692:] = wall
        top = np.median(p[930:946, 480:500].reshape(-1, 3), 0).astype(np.uint8); m = np.maximum(pol(((700, 846), (992, 862), (992, 962), (862, 962), (740, 900)), W, H, 1, 1.), pol(((594, 912), (640, 900), (700, 872), (760, 872), (760, 960), (594, 960)), W, H, 1, 1.)); p = mix(p, np.full_like(p, top), m); fl = np.median(p[1000:1012, 1040:1070].reshape(-1, 3), 0).astype(np.uint8); p = mix(p, np.full_like(p, fl), pol(((988, 846), (1080, 846), (1080, 1090), (998, 1090)), W, H, 1, .6))
        A = np.float32([[1.5, 0, 190 - 1.5 * 505], [0, 1.5, 430 - 1.5 * 414]]); bg = cv2.warpAffine(p, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        q = V5.lid(r, V5.EYK, .5, V5.px(r, 858, 640)); A = np.float32([[1.5, 0, 660 - 1.5 * 860], [0, 1.5, 886 - 1.5 * 720]]); return bg, cv2.warpAffine(q, A, (W, H), flags=cv2.INTER_CUBIC), cv2.warpAffine(pol(HEAD, W, H, 1, .8), A, (W, H))
    def paper():
        """the folder of the terrace, its words in one row at the foot, the line to sign above them where the pen is"""
        a = V5.folder_art().copy(); h, w = a.shape[:2]; p = a[..., :3].astype(int); red = np.uint8((p[..., 2] > 150) & (p[..., 1] < 90)); red = cv2.boundingRect(cv2.findNonZero(red)); blk = np.uint8(p.max(2) < 70); x0, y0, w0, h0 = red; blk[:, :x0 - 10] = 0; blk[:, x0 + w0 + 10:] = 0; blk[y0 - 4:] = 0; blk[:int(y0 - 1.6 * h0)] = 0; bk = cv2.boundingRect(cv2.findNonZero(blk)); cut = lambda q: a[q[1] - 3:q[1] + q[3] + 3, q[0] - 3:q[0] + q[2] + 3].copy(); A_, B_ = cut(bk), cut(red); cr = a[y0 + h0 // 2, x0 - 24].copy(); a[bk[1] - 8:y0 + h0 + 120, x0 - 16:x0 + w0 + 16] = cr
        tot = A_.shape[1] + B_.shape[1] + 50; q = min(1., (w0 + 24) / tot) ; A_, B_ = [cv2.resize(z, None, fx=q, fy=1.25 * q, interpolation=cv2.INTER_AREA) for z in (A_, B_)]; X = x0 + w0 // 2 - int(tot * q / 2); Y = int(h * .69)
        for z, x in ((A_, X), (B_, X + A_.shape[1] + int(50 * q))): a[Y:Y + z.shape[0], x:x + z.shape[1]] = z
        cv2.line(a, (x0 + 40, int(h * .60)), (x0 + w0 - 40, int(h * .60)), (30, 24, 30, 255), 9, cv2.LINE_AA); return a
    def field():
        """how much each pixel goes with the pen: the cuff stays, the back of the hand bends, the fingers and the whole pen move together"""
        if "W" not in memo: X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); sm = lambda v: np.clip(v, 0, 1) ** 2 * (3 - 2 * np.clip(v, 0, 1)); memo["W"] = X, Y, np.maximum(sm(((X - OX) / K - 60) / 30), sm((190 - (Y - OY) / K) / 6) * sm(((X - OX) / K - 70) / 5)).astype(np.float32)
        return memo["W"]
    def tip(t): u = min(1, max(0, (t - 2) / 17)); return 46 * u - 12, (10 * math.sin(t * 1.5) if 2 <= t < 19 else 0) - 16 * ez(0, 1, t - 20, 3)
    def s_sign(d):
        if not memo: memo["L"] = layers(); memo["P"] = plate(); memo["F"] = paper()
        (u, um, b, hm), (bg, hd, hdm) = memo["L"], memo["P"]; art = memo["F"]; fh, fw = art.shape[:2]; T = cv2.getPerspectiveTransform(np.float32(((0, 0), (fw, 0), (fw, fh), (0, fh))), np.float32(FOLD)); f = cv2.warpPerspective(art, T, (W, H), flags=cv2.INTER_AREA).astype(np.float32); fa = f[..., 3:] / 255
        im = mix(bg, u, um); im = mix(im, hd, hdm); im = im * (1 - np.roll(fa, 7, 0) * .28); im = im * (1 - fa) + f[..., :3]; im = im.clip(0, 255).astype(np.uint8)
        P_ = [(tip(t)[0] + 619, tip(t)[1] + 1268) for t in np.arange(2, min(d, 19) + .01, .1)]
        if len(P_) > 1: cv2.polylines(im, [np.int32(np.float32(P_) * 16)], False, (150, 40, 20), 5, cv2.LINE_AA, 4)
        im = mix(im, u, um * (np.arange(H)[:, None] > 1100)); x, y = tip(d); X, Y, w = field(); mx, my = X - w * x, Y - w * y; im = mix(im, cv2.remap(b, mx, my, cv2.INTER_CUBIC), cv2.remap(hm, mx, my, cv2.INTER_LINEAR)); return F.cam(im, ez(1010, 950, d, 27), ez(550, 580, d, 27), ez(925, 940, d, 27))
    return s_sign
