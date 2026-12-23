"""Room 6, the penthouse: the window, curtains and marble block that Gemini painted into the chairs room (30g_window_marble_source.jpg)
moved into room 5 (30f). Writes gemini/30g_living_6.png."""
import os, cv2, numpy as np
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gemini"); W, H = 1449, 2576; K = W / 1080
r5 = cv2.imread(os.path.join(G, "30f_living_5.jpg")); n = cv2.imread(os.path.join(G, "30g_window_marble_source.jpg")); s = lambda *v: [int(round(x * K)) for x in v]
soft = lambda m, k=3: cv2.GaussianBlur(m.astype(np.float32), (k, k), 0)[..., None]
mix = lambda a, b, m: (a * (1 - m) + b * m).astype(np.uint8)

# the source without its bulb and cord; the city a little softer and calmer, so the faces stay in front
cord = np.zeros((H, W), np.uint8); cv2.rectangle(cord, (1258, 0), (1280, 1030), 255, -1); cv2.ellipse(cord, (1268, 1085), (46, 66), 0, 0, 360, 255, -1); n = cv2.inpaint(n, cord, 7, cv2.INPAINT_TELEA)
raw = cv2.imread(os.path.join(G, "30g_window_marble_source.jpg"))
for y in range(640, 800):                                                                                     # the curtain's edge crosses the cord here: redraw it
    e = 1261 + (y - 680) * 0.2; m = int(e); n[y, 1258:max(1258, m)] = raw[y, 1252] if m > 1256 else n[y, 1258:max(1258, m)]
    if m < 1281:
        n[y, max(1258, m + 4):1281] = raw[y, 1286] if y < 745 else raw[y, 1290]
cv2.line(n, (1253, 640), (1285, 800), (27, 22, 34), 8, cv2.LINE_AA)
city = np.zeros((H, W), np.uint8); hsv = cv2.cvtColor(n, cv2.COLOR_BGR2HSV); green = ((hsv[..., 0] > 60) & (hsv[..., 0] < 92) & (hsv[..., 1] > 70)).astype(np.uint8)
green = cv2.morphologyEx(green, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); green = cv2.morphologyEx(green, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); cn, _ = cv2.findContours(green, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
curt = np.zeros((H, W), np.uint8); cv2.drawContours(curt, [c for c in cn if cv2.contourArea(c) > 15000], -1, 1, -1); curt = cv2.dilate(curt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
city[925:1419, 180:1449] = 1; city[(curt > 0)] = 0; city[:, 535:574] = 0; city[:, 1059:1095] = 0; city[925:1240, 232:302] = 0; brass = cv2.dilate(((hsv[..., 0] > 14) & (hsv[..., 0] < 30) & (hsv[..., 1] > 95) & (hsv[..., 2] > 110)).astype(np.uint8), np.ones((7, 7), np.uint8)); city[925:1240, 1328:] &= 1 - brass[925:1240, 1328:]
cf = city.astype(np.float32)[..., None]; calm = cv2.GaussianBlur(n * cf, (0, 0), 2.2) / np.maximum(cv2.GaussianBlur(cf, (0, 0), 2.2), 1e-3)[..., None]; calm = np.clip(calm, 0, 255).astype(np.uint8)   # blurred from the city's own pixels only
calm = cv2.addWeighted(calm, 0.74, np.full_like(calm, (92, 48, 52)), 0.26, 0); n = mix(n, calm, soft(city, 3))
# the window starts under room 5's moulding: its brass top rail up, the plain sky and folds below it stretched
top, y0, y1, y2 = 56, 145, 176, 1420; up = n.copy(); up[top:top + y1 - y0] = n[y0:y1]; up[top + y1 - y0:y2] = cv2.resize(n[y1:y2], (W, y2 - top - y1 + y0), interpolation=cv2.INTER_CUBIC)
cu = curt.copy(); cu[top:y2] = cv2.resize(curt[y0:y2], (W, y2 - top), interpolation=cv2.INTER_NEAREST)
win = np.zeros((H, W), np.uint8); win[top:1462, 164:] = 1; win |= cu; win[:, :164] = 0; win[:top] = 0
# in front of the window: the glass wall's frame, the lamp, the sofa
front = np.zeros((H, W), np.uint8); cv2.fillPoly(front, [np.array([(0, 0), (214, 0), (214, 298), (194, 322), (194, H), (0, H)])], 1)
lamp = np.zeros((H, W), np.uint8); dot = lambda x, y: (int((840 + x / 2) * K), int((740 + y / 2) * K))
for c in ((176, 155), (145, 582), (428, 374)):
    cv2.circle(lamp, dot(*c), int(47 * K), 1, -1)
for path, w in (([(176, 238), (178, 270), (186, 318), (212, 342), (254, 356), (274, 380), (280, 420), (280, 640)], 17), ([(428, 455), (428, 512), (420, 540), (400, 556), (350, 574), (334, 600), (330, 640)], 17), ([(145, 660), (147, 712), (160, 744), (188, 760), (216, 750), (238, 716), (256, 696), (290, 692)], 17), ([(303, 240), (303, 1120)], 21)):
    cv2.polylines(lamp, [np.array([dot(*p) for p in path])], False, 1, int(w * K), cv2.LINE_AA)
for b in ((128, 236, 226, 268), (380, 452, 480, 486), (98, 656, 194, 690), (258, 622, 348, 672), (268, 716, 344, 800)):
    cv2.rectangle(lamp, dot(b[0], b[1]), dot(b[2], b[3]), 1, -1)
sofa5 = cv2.cvtColor(r5, cv2.COLOR_BGR2HSV); sg = ((sofa5[..., 0] > 60) & (sofa5[..., 0] < 92) & (sofa5[..., 1] > 70)).astype(np.uint8); sg[:1500] = 0; sg = cv2.morphologyEx(sg, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8)); cn, _ = cv2.findContours(sg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
sm = np.zeros((H, W), np.uint8); cv2.drawContours(sm, [max(cn, key=cv2.contourArea)], -1, 1, -1); sm = cv2.dilate(sm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
for y in range(1462, 1500):                                                                                    # the last bit of room 5's wall panel
    r5[y, 200:1190] = r5[1503, 200:1190]
img = mix(r5, up, soft(win))
glow = np.zeros((H, W), np.float32)
for c in ((176, 155), (145, 582), (428, 374)):
    cv2.circle(glow, dot(*c), int(70 * K), 1, -1)
glow = cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), 16); glow = cv2.resize(glow, (W, H))[..., None] * 0.42 * soft(win); img = np.clip(img + glow * np.array([70, 150, 190], np.float32), 0, 255).astype(np.uint8)
img = mix(img, r5, soft(np.clip(front + lamp + sm, 0, 1)))
# the marble block, with a shadow on the rug where room 5's table legs stood
sh = np.zeros((H, W), np.float32); cv2.rectangle(sh, (36, 2380), (1412, 2440), 1, -1); leg = r5[2300:2420].copy(); img[2395:2432, 40:1410] = np.array([44, 54, 72], np.uint8)
img = (img * (1 - 0.45 * cv2.GaussianBlur(sh, (0, 0), 9)[..., None])).astype(np.uint8)
t = np.zeros((H, W), np.uint8); cv2.fillPoly(t, [np.array([(150, 1957), (1303, 1957), (1432, 2036), (1432, 2094), (1399, 2094), (1399, 2398), (1373, 2398), (1373, 2424), (76, 2424), (76, 2398), (49, 2398), (49, 2094), (17, 2094), (17, 2036)])], 1)
img = mix(img, n, soft(t)); cv2.imwrite(os.path.join(G, "30g_living_6.png"), img)
