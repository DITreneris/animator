"""Start frame of clip 56b, 16:9, from Tomas's picked Gemini picture: the grey bits of the old microphone stand (left in the work frame) out of Jay's armpits, room above and below for the shaking.   python3 frame_56b_clip_start.py"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); i = cv2.imread(H + "/results/56a_2_picked.png"); f = i.astype(np.float32)
for P, c in (([[733, 594], [742, 590], [744, 612], [749, 645], [738, 645], [732, 632]], (722, 632)), ([[937, 594], [926, 590], [923, 612], [918, 646], [930, 648], [937, 632]], (948, 632))):
    m = np.zeros(i.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 1); g = cv2.GaussianBlur(np.float32(m), (3, 3), 0)[..., None]; f = f * (1 - g) + np.median(i[c[1] - 4:c[1] + 4, c[0] - 4:c[0] + 4].reshape(-1, 3), 0) * g
i = np.uint8(f.clip(0, 255)); G = np.median(i[:200, :150], (0, 1)); hs = cv2.cvtColor(i, cv2.COLOR_BGR2HSV); i[(hs[..., 0] > 54) & (hs[..., 0] < 66) & (hs[..., 1] > 235) & (hs[..., 2] > 235)] = G
k = 1020 / i.shape[0]; i = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); o = np.zeros((1080, 1920, 3), np.uint8); o[:] = np.uint8(G); x = (1920 - i.shape[1]) // 2; o[36:1056, x:x + i.shape[1]] = i; cv2.imwrite(H + "/56b_clip_start.png", o)
