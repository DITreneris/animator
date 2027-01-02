"""The hall of season 2, v2: our own wall, light streaks and floor (hall_clean.png, from the canon's code) + the ceiling, mount and TV polished by Tomas in Gemini (hall_tv_v2.png, registered).
His shadows are laid on our wall as shade (a ratio to his bare wall), so our streaks run on under them. -> hall_v3.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import where as WH
import cv2, numpy as np
o = cv2.imread((WH.E + "hall_clean.png")).astype(np.float32); g = cv2.imread((WH.E + "hall_tv_v2.png")).astype(np.float32); C = 95
free = np.r_[20:150, 1030:1072]; row = np.median(g[:, free], 1); row = cv2.GaussianBlur(row[:, None], (1, 41), 0)[:, 0] if 0 else row
wall = row.copy(); wall[:250] = np.median(row[250:330], 0); k = np.ones(61) / 61
for c in range(3): wall[250:660, c] = np.convolve(np.pad(wall[250:660, c], 30, mode="edge"), k, "valid")
P = np.clip(row / wall, 0, 1); P = np.stack([np.convolve(np.pad(P[C:, c], 12, mode="edge"), np.hanning(27)[1:-1] / np.hanning(27).sum(), "valid") for c in range(3)], 1); t = np.clip((250 - np.arange(C, 1920)) / 60., 0, 1)[:, None]; P = np.vstack([np.ones((C, 3)), 1 - (1 - P) * t])          # the ceiling's shade: one smooth run down the wall
R = np.clip(g / np.where(np.arange(1920)[:, None] < 250, row, wall)[:, None], 0, 1.05); a = np.abs(R - 1).max(2, keepdims=True); R = 1 + (R - 1) * np.clip((a - .02) / .05, 0, 1); R = np.float32(R * P[:, None])          # paper noise of his wall is not shade
w = np.zeros(o.shape[:2], np.float32); w[C:236] = 1; w[C:648, 160:1002] = 1; w = cv2.GaussianBlur(w, (0, 0), 7); w[:C + 20] = 1; w[668:] = 0; w = w[..., None]
o = o * (1 - w + w * R); scr = np.zeros(o.shape[:2], np.float32); cv2.rectangle(scr, (197, 178), (958, 612), 1, -1); cv2.rectangle(scr, (485, 30), (675, 182), 1, -1)
d = (np.abs(R / P[:, None] - 1).max(2) > .30) * scr; d = cv2.GaussianBlur(np.float32(d), (0, 0), .6)[..., None]; o = o * (1 - d) + g * d; o[:C] = g[:C]; cv2.imwrite((WH.E + "hall_v3.png"), np.uint8(np.clip(o, 0, 255)))
