"""Cut Tomas's Gemini hoop sheet (2 Jan) into six RGBA pieces: keyed green, despilled, soft edge."""
import numpy as np, cv2
from PIL import Image
a = np.array(Image.open("gem/hoop_gemini_v1.png").convert("RGB")).astype(np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
spill = g - np.maximum(r, b)                          # green excess: ~195 on the ground, ~0 on the prop
alpha = np.clip((150 - spill) / 110, 0, 1)
alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
g2 = np.minimum(g, np.maximum(r, b) + 8)              # despill: no channel greener than the others
rgb = np.dstack([r, g2, b])
fg = (spill < 60).astype(np.uint8)
fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
n, L, st, _ = cv2.connectedComponentsWithStats(fg)
names = {1: "whole", 2: "fallen", 3: "crest", 4: "crest_off", 5: "cat_off", 6: "cat_on"}
big = sorted([i for i in range(1, n) if st[i, 4] > 3000], key=lambda i: (st[i, 1] // 300, st[i, 0]))
order = ["whole", "fallen", "crest", "crest_off", "cat_off", "cat_on"]
# rows by y: (whole, fallen), (crest_off, crest), (cat_off, cat_on); sort by centre
cells = sorted(big, key=lambda i: (st[i, 1] + st[i, 3] / 2, st[i, 0]))
by_pos = {}
for i in cells:
    x, y, w, h, _ = st[i]; cx, cy = x + w / 2, y + h / 2
    key = {(0, 0): "whole", (1, 0): "fallen", (0, 1): "crest_off", (1, 1): "crest", (0, 2): "cat_off", (1, 2): "cat_on"}[(int(cx > 832), int(cy // 832))]
    m = cv2.dilate((L == i).astype(np.uint8), np.ones((9, 9), np.uint8))
    pad = 6; x0, y0 = max(0, x - pad), max(0, y - pad); x1, y1 = min(a.shape[1], x + w + pad), min(a.shape[0], y + h + pad)
    al = (alpha * m)[y0:y1, x0:x1]
    out = np.dstack([rgb[y0:y1, x0:x1], al * 255]).clip(0, 255).astype(np.uint8)
    Image.fromarray(out, "RGBA").save("gem/hoop_%s.png" % key)
    print(key, out.shape)

# cat_on: the neon's glow was painted over the green, so keying leaves a green-red smear inside the hoop.
# Inside the hoop's inner disk, rebuild: tubes (red-dominant) and wires (grey) kept, everything else is glow over nothing,
# its strength from how far the red channel rose over the green ground.
p = np.array(Image.open("gem/hoop_cat_on.png")).astype(np.float32)
src = np.array(Image.open("gem/hoop_gemini_v1.png").convert("RGB")).astype(np.float32)
h, w = p.shape[:2]
res = cv2.matchTemplate(src.astype(np.uint8), p[..., :3].astype(np.uint8), cv2.TM_SQDIFF,
                        mask=(p[..., 3:] > 250).astype(np.uint8).repeat(3, 2))
_, _, (mx, my), _ = cv2.minMaxLoc(res)
S = src[my:my + h, mx:mx + w]
al = p[..., 3] > 128
row = max(range(260, h - 120), key=lambda y: (np.ptp(np.where(al[y])[0]) if al[y].any() else 0))
xs = np.where(al[row])[0]; cx = (xs[0] + xs[-1]) / 2; R = (xs[-1] - xs[0]) / 2
yy, xx = np.mgrid[:h, :w]; disk = (xx - cx) ** 2 + (yy - row) ** 2 < (R - 46) ** 2
r_, g_, b_ = S[..., 0], S[..., 1], S[..., 2]
tube = disk & (r_ > g_ + 40) & (r_ > 150)
wire = disk & (np.max(S, 2) - np.min(S, 2) < 45) & (np.max(S, 2) < 160)
GLOW = np.array([255, 70, 95], np.float32)
a_glow = np.clip((r_ - 5) / 250, 0, 1) * 0.85
out = p.copy()
rest = disk & ~tube & ~wire
out[..., :3][rest] = GLOW; out[..., 3][rest] = a_glow[rest] * 255
t = tube; out[..., :3][t] = S[t]; out[..., 3][t] = 255
out[..., :3][wire] = S[wire]; out[..., 3][wire] = 255
Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA").save("gem/hoop_cat_on.png")
print("cat_on: disk centre", round(cx), row, "R", round(R), "; tubes", int(t.sum()), "wires", int(wire.sum()), "glow", int(rest.sum()))
