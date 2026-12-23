"""Don from the waist up, cut out of his approved studio pictures (order 29, Tomas's keys): no code hands, no new paint, no badge (D81). He faces left, for a seat on the right of Vale's table, or standing with the frame cutting him at the waist.
    don("point" | "calm" | "worry" | "shock") -> RGBA, the last row is the table line; head width 1.0 = WID[name] px
    python3 don_seat_cut.py -> /tmp/donpod/don_cut.png"""
import os, functools, cv2, numpy as np
S2 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); K = os.path.join(S2, "runway", "e02-gags", "29-%d_kept.png")
#        file, box x0 y0 x1 y1, scale, table line y, rough outline round him, hair box, his head (centre, radii), his free hand (box)
P = {"point": (os.path.join(S2, "location-pack", "dentist", "tv", "29_ruby_don_gemini.jpg"), (1300, 60, 2576, 1080), 1.0, 990, ((40, 440), (220, 440), (250, 300), (400, 80), (560, 80), (800, 330), (800, 580), (960, 800), (960, 1010), (420, 1010), (420, 930), (180, 930), (40, 700)), (425, 95, 525, 238), (505, 425, 226, 236), (50, 450, 225, 705)),
     "calm": (K % 2, (610, 540, 1060, 1080), 2.0, 975, ((610, 960), (740, 850), (745, 640), (830, 545), (905, 545), (1004, 660), (1010, 800), (1050, 985), (1050, 1000), (610, 1000)), (838, 549, 898, 616), (876, 712, 112, 118), (0, 0, 1, 1)),
     "worry": (K % 1, (590, 540, 1060, 1080), 2.0, 985, ((600, 750), (610, 655), (700, 650), (730, 740), (755, 780), (755, 640), (860, 545), (940, 545), (1020, 690), (1040, 985), (1040, 1000), (720, 1000), (760, 890), (650, 850), (600, 790)), (878, 552, 934, 620), (891, 716, 110, 117), (600, 655, 692, 775)),
     "shock": (K % 5, (590, 540, 1040, 1080), 2.0, 985, ((595, 930), (600, 860), (690, 850), (720, 905), (780, 850), (760, 640), (870, 550), (940, 550), (1024, 690), (1036, 985), (1036, 1000), (730, 1000), (660, 950)), (884, 554, 932, 618), (893, 717, 112, 116), (595, 855, 690, 945))}
WID = {"point": 440, "calm": 436, "worry": 436, "shock": 436}


@functools.lru_cache(None)
def don(name):
    f, (x0, y0, x1, y1), k, line, poly, hair, (cx, cy, rx, ry), hand = P[name]; big = name != "point"; o = (0, 0) if not big else (x0, y0); im = cv2.imread(f)[y0:y1, x0:x1]; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC) if k != 1 else im
    q = lambda x, y: (int((x - o[0]) * k), int((y - o[1]) * k)); g = im.max(2); ink = (g < 104).astype(np.uint8); navy = (im[..., 0].astype(int) - im[..., 2] > 24) & (g > 50); ink[navy] = 0; ink = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    R = np.zeros(ink.shape, np.uint8); cv2.fillPoly(R, [np.int32([q(*p) for p in poly])], 1); b, r = im[..., 0].astype(int), im[..., 2].astype(int); gr = im[..., 1].astype(int); hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    white = (im.min(2) > 196) & (np.abs(r - b) < 26); skin = (r > 215) & (gr > 140) & (gr < 214) & (b > 118) & (b < 190) & (r - b > 40) & (r - gr > 30); head = (hs[..., 1] < 40) & (g > 70) & (g < 175); lav = (b - r > 4) & (b > 120) & (hs[..., 1] < 90)
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]; X, Y = q(cx, cy); el = np.sqrt(((xx - X) / (rx * k)) ** 2 + ((yy - Y) / (ry * k)) ** 2); hx, hy = q(*hand[:2]); hX, hY = q(*hand[2:]); inh = (xx > hx) & (xx < hX) & (yy > hy) & (yy < hY); warm = (r > 205) & (gr > 135) & (r - b > 22) & (r - gr > 14)
    neck = (np.abs(xx - X) < rx * k * .55) & (yy > Y + ry * k * .9) & (yy < Y + ry * k * 1.5); skin = (warm & ((el < .985) | (inh & (r - gr > 26) & (gr < 218) & (r - b < 114) & (r > 226)))) | (skin & neck); head = head & (el < 1.30) & (el > .6) & (yy < Y + ry * k * .72); white = white & ((yy > Y + ry * k * .8) | (el < 1) | (xx < X - rx * k * 1.02)); lav = lav & ((yy > Y + ry * k * .85) | ((xx < X - rx * k * 1.02) & (yy > Y + ry * k * .3) & (g > 170))); chin = Y + ry * k
    m = ((white | skin | navy | head | lav) & (R > 0) & (ink == 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [j for j in range(1, n) if st[j, 4] > 500]).astype(np.uint8)
    e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23) if not big else (25, 25)); near = cv2.dilate(m, e); m = m | (near & ink & R); hx0, hy0 = q(*hair[:2]); hx1, hy1 = q(*hair[2:]); h = np.zeros_like(m); h[hy0:hy1, hx0:hx1] = (g[hy0:hy1, hx0:hx1] < 110)
    if name == "shock":                                             # a plank runs behind this curl: the same curl from the worried picture
        d = don("worry"); a0, b0 = int((878 - 590) * 2), int((552 - 540) * 2); w_, h_ = 2 * 56, 2 * 68; t = d[b0:b0 + h_, a0:a0 + w_]; x_, y_ = int((880 - 590) * 2), int((553 - 540) * 2); mm = t[..., 3] > 128; im[y_:y_ + h_, x_:x_ + w_][mm] = t[..., :3][mm]; h[:] = 0; h[y_:y_ + h_, x_:x_ + w_] = mm
    m |= h
    m |= cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m |= (el < 1).astype(np.uint8); m[q(0, line)[1]:] = 0; pad = cv2.copyMakeBorder(m, 1, 0, 1, 1, cv2.BORDER_CONSTANT); ff = np.zeros((pad.shape[0] + 2, pad.shape[1] + 2), np.uint8); z = pad.copy()
    cv2.floodFill(z, ff, (0, 0), 1); fill = (z[1:, 1:-1] == 0).astype(np.uint8); fill[:hy1 - 26, :] &= 0; n, l, st, _ = cv2.connectedComponentsWithStats(fill)      # closed holes: eyes, mouth, pupils stay his
    for j in range(1, n):
        m[l == j] = 1
    cream = ((r > 190) & (r - gr < 27) & (r - b > 21) & (yy > chin) & (xx > X)).astype(np.uint8); cream = cv2.dilate(cv2.morphologyEx(cream, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), np.ones((5, 5), np.uint8)); m[cream > 0] = 0      # the chair seen between his arm and his side
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); H = q(0, line)[1]; a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6); a = np.clip((a - .5) * 3 + .1, 0, 1); a[H - 6:H] = a[H - 7]
    return np.dstack([im, (a * 255).astype(np.uint8)])[:H].copy()


if __name__ == "__main__":
    os.makedirs("/tmp/donpod", exist_ok=True); L = []
    for n in P:
        d = don(n); a = d[..., 3:] / 255.; L.append(cv2.resize((d[..., :3] * a + (1 - a) * np.array([200, 90, 200])).astype(np.uint8), (800, int(d.shape[0] * 800 / d.shape[1]))))
    h = max(i.shape[0] for i in L); L = [cv2.copyMakeBorder(i, 0, h - i.shape[0], 0, 6, 0) for i in L]; cv2.imwrite("/tmp/donpod/don_cut.png", np.vstack([np.hstack(L[:2]), np.hstack(L[2:])]))
