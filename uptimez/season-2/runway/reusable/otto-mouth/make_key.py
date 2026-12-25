"""Otto seen from inside the patient's mouth: the work frame for Gemini (Tomas, 25 Dec 09:25: a clean open-mouth shot, animated in Runway, reusable).
From characters/new_faces_library/bodies/otto_pov_mouth.jpg: his canon head (39a, sheet 2b) on it, the headless assistant out, 9:16 with rough upper teeth on top.
    python3 make_key.py -> otto_mouth_work.png"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "..", "..", ".."); W, HH, K, Y0 = 1080, 1920, .625, 240
p = cv2.imread(os.path.join(S2, "characters", "new_faces_library", "bodies", "otto_pov_mouth.jpg"))
wall = [int(v) for v in np.median(p[1000:1300, 330:480].reshape(-1, 3), 0)]
A = np.int32([(1212, 912), (1290, 925), (1440, 855), (1690, 960), (1728, 1000), (1728, 2030), (1660, 2010), (1600, 1905), (1622, 1760), (1592, 1640), (1520, 1560), (1552, 1470), (1530, 1425), (1490, 1430), (1375, 1535), (1330, 1580), (1165, 1410), (1212, 1100)]); cv2.fillPoly(p, [A], wall, cv2.LINE_AA)
q = cv2.resize(p, (W, 1440), interpolation=cv2.INTER_AREA); im = np.zeros((HH, W, 3), np.uint8); im[Y0:Y0 + 1440] = q; gum = [int(v) for v in np.median(q[2:30, 2:40].reshape(-1, 3), 0)]; im[:Y0] = gum; t = q[1440 - Y0:][::-1]; x = np.arange(W); y = np.arange(Y0)[:, None]; hs = cv2.cvtColor(t, cv2.COLOR_BGR2HSV); teal = (hs[..., 0] > 60) & (hs[..., 0] < 125) & (hs[..., 1] > 22); m = (y < 139 - 78 * ((x - 540) / 330.) ** 2) & (np.abs(x - 540) < 330) & ~teal; D = 104
r = im[D:D + Y0]; r[m] = t[m]; im[:D, 372:708] = t[0, 372:708]                                                                                                                                      # rough upper teeth on the pink
b = np.repeat(q[-1:], HH - Y0 - 1440, 0); b[:, :352] = gum; b[:, 722:] = gum; im[Y0 + 1440:] = b                                                                              # the tongue and the gum go on down
s = cv2.imread(os.path.join(S2, "gemini-orders", "s2-wom01", "back", "39a_otto_2b_drill_teal.jpg")); s = cv2.resize(s, (2048, 2048), interpolation=cv2.INTER_AREA); c = s[1024 + 90:1024 + 496, 320:700]; f = np.zeros((c.shape[0] + 2, c.shape[1] + 2), np.uint8); d = c.copy()
for x, y in ((2, 2), (c.shape[1] - 3, 2), (2, 300), (c.shape[1] - 3, 300)): cv2.floodFill(d, f, (x, y), (0, 0, 0), (7,) * 3, (7,) * 3, 4 | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
a = (f[1:-1, 1:-1] == 0).astype(np.uint8); x = np.arange(c.shape[1]); yy = np.arange(c.shape[0])[:, None]
a[(yy > 352) & ((x < 86) | (x > 298))] = 0; _, l, st, _ = cv2.connectedComponentsWithStats(a); a = cv2.GaussianBlur((l == 1 + np.argmax(st[1:, 4])).astype(np.float32), (0, 0), .8); z = 1.42; M = np.float32([[z, 0, 540 - z * 190], [0, z, 1168 - z * 400]]); r = cv2.warpAffine(c.astype(np.float32) * a[..., None], M, (W, HH), flags=cv2.INTER_CUBIC); al = np.clip(cv2.warpAffine(a, M, (W, HH)), 0, 1)[..., None]
old = np.zeros((HH, W), np.uint8); cv2.ellipse(old, (542, 905), (222, 240), 0, 0, 360, 255, -1); im[(old > 0) & (np.arange(HH)[:, None] < 1090)] = wall
im = np.clip(im * (1 - al) + r, 0, 255).astype(np.uint8); cv2.imwrite(os.path.join(H, "otto_mouth_work.png"), im)
