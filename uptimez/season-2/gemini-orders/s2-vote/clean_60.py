"""Order 60, the picked Gemini picture made ready as Runway's first frame: the grey strip under it cut off, the magenta seen through the glass made pale grey (the key would eat the pot), Father's own drawing back wherever Gemini only repainted it.   python3 clean_60.py <gemini.png> <60_zoe_pours.png> <out.png>"""
import sys, cv2, numpy as np
g = cv2.imread(sys.argv[1])[:, :, :3]; b = cv2.imread(sys.argv[2]); print(g.shape, g[-3:].mean((1, 2)).round())
h = g.shape[0]
while g[h - 1].mean(0)[1] > 200 or g[h - 1, :200, 1].mean() > 60: h -= 1
s = 1920 / g.shape[1]; g = cv2.resize(g[:h], (1920, int(round(h * s))), interpolation=cv2.INTER_CUBIC); g = cv2.copyMakeBorder(g, 0, max(0, 1080 - g.shape[0]), 0, 0, cv2.BORDER_REPLICATE)[:1080]; best = None
G = cv2.cvtColor(g, 6).astype(np.float32)[30:560, 1000:1440]; B = cv2.cvtColor(b, 6).astype(np.float32)
for dy in range(-16, 17):
    for dx in range(-16, 17):
        e = np.abs(G - B[30 + dy:560 + dy, 1000 + dx:1440 + dx]).mean()
        if best is None or e < best[0]: best = e, dx, dy
print("Father: off by", best); _, dx, dy = best; b2 = cv2.warpAffine(b, np.float32([[1, 0, -dx], [0, 1, -dy]]), (1920, 1080), borderMode=cv2.BORDER_REPLICATE)
f = g.astype(np.int32); mag = (f[..., 0] - f[..., 1] > 14) & (f[..., 2] - f[..., 1] > 14); pot = np.zeros(mag.shape, bool); pot[372:535, 876:1092] = True
flat = (np.abs(f - (255, 0, 255)).max(2) < 60); m = mag & pot & ~flat; o = g.copy(); y = np.clip(f[..., 1] * .5 + (f[..., 0] + f[..., 2]) * .25, 0, 255); o[m] = np.stack([y, y * .99, y * .97], -1)[m].astype(np.uint8)
d = cv2.GaussianBlur(np.abs(o.astype(np.float32) - b2).max(2), (0, 0), 5); k = (d < 34).astype(np.uint8); k[:, :835] = 0; k[365:545, 835:1090] = 0; k = cv2.erode(k, np.ones((9, 9))); k = cv2.GaussianBlur(k.astype(np.float32), (0, 0), 2)[..., None]; o = np.uint8(o * (1 - k) + b2 * k)
o[(np.abs(o.astype(int) - (255, 0, 255)).max(2) < 40)] = (255, 0, 255); cv2.imwrite(sys.argv[3], o); cv2.imwrite("/tmp/vfh/z.png", np.hstack([o[330:760, 720:1300], cv2.resize(cv2.imread(sys.argv[1])[:, :, :3], (1920, 1080))[330:760, 720:1300]]))
