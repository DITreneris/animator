"""54d: the start picture for bald Cain pushing the bag: frame 199 of his own clip 54c and the library's bag, at a desk of a darker magenta on flat magenta (the bag is green, so no green screen). 16:9: the same size of man as in the film, and room for the bag to slide.
CLIP=/tmp/g python3 frame_54d_cain_bag.py OUT.png"""
import sys, os; OUT = sys.argv[1]; sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "../../episodes/inserts/word-of-mouth"); sys.path.insert(0, W); os.chdir(W)
import cv2, numpy as np
import wom_04_open as O
G, D, LN = (255, 0, 255), (185, 0, 185), (110, 0, 110); K, DESK, X0 = 1.5, 930, 190
c = O.C.cut(199); _, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(c[..., 3] > 40)); c[l != 1 + s[1:, 4].argmax()] = 0; c[..., 3] = np.where(c[..., 3] > 250, 255, c[..., 3]); a = c[..., 3:] / 255.; c[..., :3] *= a
big = cv2.warpAffine(c, np.float32([[K, 0, X0], [0, K, DESK - O.C.DESK * K]]), (1920, 1080), flags=cv2.INTER_CUBIC).clip(0, 255); a = np.clip((big[..., 3:] / 255. - .5) * 1.8 + .5, 0, 1); rgb = np.uint8((big[..., :3] / np.maximum(big[..., 3:] / 255., .05)).clip(0, 255))
for _ in range(2): rgb = cv2.bilateralFilter(rgb, 7, 26, 5)
b = cv2.GaussianBlur(rgb, (0, 0), 1.8); rgb = np.clip(rgb * 1.7 - b * .7, 0, 255); o = np.zeros((1080, 1920, 3), np.uint8); o[:] = G; o[DESK:] = D; o[DESK - 4:DESK + 4] = LN
bg = O.bag(); h, w = bg.shape[:2]; o = O.V.put(o, bg, .47 * K / 1.3, X0 + 723 * K + 10, DESK + 34 * K / 1.3, piv=(w / 2, h - 8)) if o.shape[1] == 1080 else o
z = .47 * K / 1.3; q = cv2.resize(bg, None, fx=z, fy=z, interpolation=cv2.INTER_AREA); y = int(DESK + 34 * K / 1.3 - (h - 8) * z); x = int(X0 + 728 * K - w * z / 2); r = o[y:y + q.shape[0], x:x + q.shape[1]]; t = q[:r.shape[0], :r.shape[1], 3:] / 255.; r[:] = np.uint8(r * (1 - t) + q[:r.shape[0], :r.shape[1], :3] * t)
o = np.uint8(o * (1 - a) + rgb * a); cv2.imwrite(OUT, o)
