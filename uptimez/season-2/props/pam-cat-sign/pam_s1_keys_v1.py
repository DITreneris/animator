"""S1 Pam keys (Tomas's Gemini, 2 Jan): cut the six-pose sheet and the tween, key the green, drop the labels and the
grey-green fringe Gemini painted by her neck, refill green strokes painted in the lenses, register every key to the work
frame s1/S1_Pam_green.png by the shoes (feet y and shoe centre). Out: s1/keys/pam_*.png, 1080x1920 clear ground.
Work frame sources: money-heist Pam_16_pozu cell 8 (yellow mug, branch uptimez-s2-money-heist-1) joined at the hem to
uptimez pam_library_T_turn cell 1 (legs)."""
import os, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
os.makedirs("s1/keys", exist_ok=True)

def key(p, labels=False, lens_fill=False, teal=True):
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    alpha = np.clip((130 - (g - np.maximum(r, b))) / 90, 0, 1)
    if teal:
        t = (g >= np.maximum(r, b) - 4) & (g - np.minimum(r, b) > 14) & (p.max(2) > 60)
        t = cv2.morphologyEx(t.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        alpha[t] = 0
    fg = (alpha > 0.5).astype(np.uint8)
    if labels: fg[:110] = 0
    n, L, st, _ = cv2.connectedComponentsWithStats(fg); big = 1 + np.argmax(st[1:, 4]); m = L == big
    rgb = np.dstack([r, np.minimum(g, np.maximum(r, b) + 6), b])
    holes = np.zeros_like(m)
    if lens_fill:
        n2, L2, st2, _ = cv2.connectedComponentsWithStats((~m).astype(np.uint8)); h, w = m.shape
        for i in range(1, n2):
            x, y, ww, hh, a = st2[i]
            if x > 0 and y > 0 and x + ww < w and y + hh < h and a < 3000: holes |= L2 == i
        holes = cv2.dilate(holes.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        rgb[holes] = (200, 200, 200)
    keep = cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    a = np.where(holes, 1.0, alpha * keep)
    return np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)

def shoes(a):
    ys, xs = np.where(a > 127); f = ys.max(); return f, xs[ys > f - 25].mean(), ys.min()

wk = np.array(Image.open("s1/S1_Pam_green.png").convert("RGB")).astype(int)
wa = ~((wk[..., 1] - np.maximum(wk[..., 0], wk[..., 2])) > 60); yy, xx = np.where(wa); WF = yy.max(); WSH = xx[yy > WF - 25].mean()
WH = WF - yy.min()

def place(rgba, name, scale=None, height=None, anchor=None):
    f, sh, top = shoes(rgba[..., 3]); s = scale or height / (f - top)
    af, ash = anchor or (WF, WSH)
    img = Image.fromarray(rgba, "RGBA").resize((int(rgba.shape[1] * s), int(rgba.shape[0] * s)), Image.LANCZOS)
    c = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); c.alpha_composite(img, (int(round(ash - sh * s)), int(round(af - f * s))))
    c.save(f"s1/keys/pam_{name}.png")

sheet = np.array(Image.open("s1/S1_pam_keys_gemini.jpg").convert("RGB")).astype(np.float32)
names = ["k0_0.0", "k1_0.3", "k2_0.6", "k3_0.7_flinch", "k4_1.5_settle", "k5_4.0_hold"]
i = 0
for (y0, y1) in ((0, 719), (729, 1449)):
    for (x0, x1) in ((0, 853), (860, 1716), (1723, 2576)):
        place(key(sheet[y0:y1, x0:x1], labels=True), names[i], scale=840 / 581); i += 1     # every pose is 581 px tall in the sheet
k0 = np.array(Image.open("s1/keys/pam_k0_0.0.png"))[..., 3]; f0, sh0, t0 = shoes(k0)
tw = np.array(Image.open("s1/S1_pam_tween_gemini.jpg").convert("RGB")).astype(np.float32)
place(key(tw, teal=False, lens_fill=True), "k0b_0.15_tween", height=f0 - t0, anchor=(f0, sh0))   # by k0's own shoes
print("keys:", sorted(os.listdir("s1/keys")))
