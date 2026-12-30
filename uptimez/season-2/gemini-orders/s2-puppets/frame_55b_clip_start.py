"""Start frame of clip 55b from Tomas's picked Gemini picture: Sofia's canon skin, Dad's ring on his ring finger, 1080x1920.   python3 frame_55b_clip_start.py"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); i = cv2.imread(H + "/results/55a_2_picked.png"); f = i.astype(np.float32)
sk = np.float32([151, 189, 251]); d = np.abs(f - sk).max(2); m = np.uint8((d < 22) & (f[..., 1] < 203)); m[:1130] = 0; m[1470:] = 0; m[:, :555] = 0; m[:, 765:] = 0
g = cv2.GaussianBlur(np.float32(cv2.dilate(m, np.ones((3, 3), np.uint8))), (3, 3), 0)[..., None]; f = f * (1 - g) + np.clip(f * (np.float32([137, 178, 236]) / sk), 0, 255) * g
hand = np.median(i[815:835, 680:730], (0, 1)); r = i[842:886, 684:734].copy(); q = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); s = np.uint8(np.abs(r.astype(int) - hand).max(2) > 40); s[29:, :22] = 0
n, l, st, _ = cv2.connectedComponentsWithStats(s); a = np.uint8(l == 1 + st[1:, 4].argmax()); o = np.zeros(i.shape[:2], np.uint8); o[842:886, 684:734] = cv2.dilate(a, np.ones((5, 5), np.uint8)); g = cv2.GaussianBlur(np.float32(o), (3, 3), 0)[..., None]; f = f * (1 - g) + np.float32(hand) * g
cv2.line(f, (704, 873), (696, 892), (0, 2, 26), 7, cv2.LINE_AA)
K = .66; r = cv2.resize(r, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); a = cv2.resize(np.float32(a), None, fx=K, fy=K, interpolation=cv2.INTER_AREA)[..., None]; y, x = 881, 696; h, w = r.shape[:2]; f[y:y + h, x:x + w] = f[y:y + h, x:x + w] * (1 - a) + r * a
cv2.imwrite(H + "/55b_clip_start.png", cv2.resize(np.uint8(f.clip(0, 255)), (1080, 1920), interpolation=cv2.INTER_CUBIC))
# 16:9 (Tomas, 30 Dec: Gemini's clips come out better in 16:9): cut close above the hair and under the feet, flat green to both sides
v = cv2.imread(H + "/55b_clip_start.png")[95:1850]; k = 1080 / v.shape[0]; v = cv2.resize(v, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
G = np.median(v[:200, :60], (0, 1)); hs = cv2.cvtColor(v, cv2.COLOR_BGR2HSV); bg = (hs[..., 0] > 52) & (hs[..., 0] < 68) & (hs[..., 1] > 235) & (hs[..., 2] > 235); v[bg] = G
o = np.zeros((1080, 1920, 3), np.uint8); o[:] = np.uint8(G); x = (1920 - v.shape[1]) // 2; o[:, x:x + v.shape[1]] = v; cv2.imwrite(H + "/55b_clip_start_16x9.png", o)
