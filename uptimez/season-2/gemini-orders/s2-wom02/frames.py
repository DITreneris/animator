"""The attachments of Gemini order 40: Benny four times behind Vale's table edge (the order 31 frame), and the style sheet."""
import os, sys, shutil, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.abspath(os.path.join(H, "..", "..")); sys.path.insert(0, os.path.join(S2, "episodes", "inserts", "word-of-mouth"))
import wom_board_v1 as B
sys.path.insert(0, os.path.join(S2, "location-pack", "vale")); import vale_people_v1 as P
C, T = 1024, 850; L = os.path.join(S2, "characters", "new_faces_library", "bodies_v2"); f = B.cell(os.path.join(L, "benny_01-08.jpg"), 2, 4, 0); k = 690 / (f.shape[0] * .74); f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:690]
c = np.full((C, C, 3), (206, 211, 214), np.uint8); x0 = C // 2 - f.shape[1] // 2; a = f[..., 3:] / 255.; X = max(0, x0); f, a = f[:, X - x0:X - x0 + C], a[:, X - x0:X - x0 + C]; y0 = T - 690; c[y0:T, X:X + f.shape[1]] = (c[y0:T, X:X + f.shape[1]] * (1 - a) + f[..., :3] * a).astype(np.uint8)
cv2.rectangle(c, (0, T), (C, C), (33, 52, 92), -1); cv2.rectangle(c, (0, T), (C, T + 64), (48, 74, 128), -1); cv2.rectangle(c, (0, T - 3), (C, T + 3), (22, 24, 34), -1); cv2.rectangle(c, (0, T + 62), (C, T + 67), (22, 24, 34), -1); cv2.rectangle(c, (0, 0), (C - 1, C - 1), (40, 36, 40), 6)
_, h, line = P.who("otto"); M = np.float32([[1.12, 0, 512 - 1.12 * 512], [0, 1.12, T + 4 - 1.12 * line]]); h = cv2.warpAffine(h, M, (C, C), flags=cv2.INTER_CUBIC); q = h[..., 3:] / 255.; c = (c * (1 - q) + h[..., :3] * q).astype(np.uint8)      # never a frame without hands: the table hands of order 31
cv2.imwrite(os.path.join(H, "40_benny_table.png"), np.vstack([np.hstack([c, c])] * 2)); shutil.copy(os.path.join(L, "otto_01-08.jpg"), os.path.join(H, "40_style_sheet.jpg"))
