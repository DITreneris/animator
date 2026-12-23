"""The politician's flat, 5th floor: work plate for Gemini order 42 (Tomas 23 Dec 15:00). One room, two television corners: a blue wall for camera 1, a red wall for camera 2, and between them the purple home nobody films.
Same camera and table line as Vale's rooms (table edge y 1440), so people cut at the waist sit behind it.   python3 flat_work_v1.py -> flat_work_v1.png (no picture in the frame), /tmp/fam/flat_preview.png"""
import os, sys, math, cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "..", ".."); W, HH, E = 1080, 1920, 1440; INK = (.17, .11, .11); B, BD, R, RD, P, PD, G, GD, WO, WD = (.24, .42, .70), (.15, .28, .52), (.76, .27, .27), (.56, .16, .18), (.50, .33, .60), (.40, .24, .50), (.86, .68, .30), (.62, .45, .16), (.47, .28, .18), (.33, .19, .12)


def plate(crack=1, front=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, HH); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1)

    def f(col, lw=6):
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    def box(x, y, w, h, col, lw=6): c.rectangle(x, y, w, h); f(col, lw)
    def poly(P_, col, lw=6): c.move_to(*P_[0]); [c.line_to(*q) if len(q) == 2 else c.curve_to(*q) for q in P_[1:]]; c.close_path(); f(col, lw)
    def ln(P_, lw=4, col=INK): c.move_to(*P_[0]); [c.line_to(*q) if len(q) == 2 else c.curve_to(*q) for q in P_[1:]]; c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    def el(x, y, a, b, col, lw=5): c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); f(col, lw)
    c.set_source_rgb(*P); c.paint(); c.set_source_rgb(.54, .37, .64)                       # the home: purple paper with a tired pattern
    for j in range(16):
        for i in range(8):
            x, y = 300 + i * 70 + (j % 2) * 35, 150 + j * 84; c.move_to(x, y - 22); c.curve_to(x + 18, y - 4, x + 14, y + 14, x, y + 24); c.curve_to(x - 14, y + 14, x - 18, y - 4, x, y - 22); c.fill()
    box(-10, -10, 1100, 104, (.90, .87, .84)); c.rectangle(-10, 94, 1100, 20); f(GD, 5)                                  # ceiling, cornice
    for m, col, dark in ((1, B, BD), (-1, R, RD)):                                          # two stage walls that stop before the real ones do
        c.save(); c.translate(0 if m > 0 else W, 0); c.scale(m, 1); box(-10, 190, 322, 1260, col); c.rectangle(312, 190, 18, 1260); f((.80, .66, .46), 5); [ln([(321, y), (321, y + 60)], 3, (.55, .42, .26)) for y in (300, 640, 980)]
        for y in (470, 700):                                                                # a shelf of books, all one colour
            box(36, y, 236, 18, WO, 5); x = 48
            for w, h in ((24, 120), (30, 138), (20, 112), (34, 130), (24, 142), (28, 118), (22, 134)):
                box(x, y - h, w, h, dark if (w // 2) % 2 else tuple(min(1, v * 1.18) for v in col), 4); ln([(x + 4, y - h + 22), (x + w - 4, y - h + 22)], 3, G); x += w + 5
        poly([(60, 1440), (60, 1050), (70, 1000, 100, 990, 130, 990), (190, 990), (230, 990, 256, 1004, 262, 1050), (262, 1440)], dark); ln([(90, 1130), (232, 1130)], 4)               # a chair for interviews
        ln([(286, 1440), (286, 830)], 11, (.20, .19, .24)); c.arc(286, 790, 62, 0, 7); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke(); c.arc(286, 790, 62, 0, 7); c.set_source_rgb(1, .97, .86); c.set_line_width(19); c.stroke(); box(262, 758, 48, 64, (.20, .20, .26), 5); el(286, 790, 13, 13, (.36, .48, .60), 4); c.restore()
    X, Y, w, h = 388, 330, 304, 372; box(X - 26, Y - 26, w + 52, h + 52, G); box(X - 12, Y - 12, w + 24, h + 24, GD, 4); box(X, Y, w, h, (.80, .85, .84), 5); ln([(540, 116), (420, 304)], 0.1)
    ln([(540, 112), (540, 196)], 6); poly([(484, 232), (506, 190), (574, 190), (596, 232)], (.95, .84, .55)); el(540, 238, 20, 14, (1, .97, .80), 4)
    if crack:
        for P_, lw in (([(640, 96), (652, 140), (628, 184), (664, 226), (650, 268), (690, 300)], 9), ([(628, 184), (590, 206), (584, 236)], 6), ([(664, 226), (716, 236), (728, 262)], 6)):
            ln([(x + 5, y + 4) for x, y in P_], lw, (.70, .58, .76)); ln(P_, lw)
        el(636, 80, 46, 14, (.74, .70, .66), 4)
    poly([(352, 1440), (352, 1080), (352, 1010, 380, 990, 430, 990), (650, 990), (700, 990, 728, 1010, 728, 1080), (728, 1440)], PD); [ln([(x, 1010), (x, 1440)], 4, (.30, .17, .38)) for x in (446, 540, 634)]; ln([(362, 1060), (380, 1030, 700, 1030, 718, 1060)], 5, (.56, .38, .66))
    c.rectangle(-10, 1700, 1100, 230); f((.36, .27, .40))
    if front:
        box(20, 1500, 1040, 210, (.95, .93, .90)); [ln([(x, 1510), (x + 6, 1700)], 4, (.74, .71, .72)) for x in range(90, 1040, 118)]; ln([(20, 1676), (1060, 1676)], 8, PD); box(-10, E, 1100, 62, (.98, .97, .95)); ln([(-10, E + 44), (1090, E + 44)], 5, PD); [box(x, 1710, 40, 130, WO) for x in (60, 980)]
    s.flush(); return np.ndarray((HH, W, 4), np.uint8, s.get_data())[..., :3].copy()


def lay(im, c, k, cx, top, at, cut=E):
    a = c[..., 3:].astype(np.float32) / 255; M = np.float32([[k, 0, at[0] - k * cx], [0, k, at[1] - k * top]]); r = cv2.warpAffine(c[..., :3] * a, M, (W, HH), flags=cv2.INTER_AREA); a = cv2.warpAffine(a, M, (W, HH), flags=cv2.INTER_LINEAR)[..., None]; r[cut:], a[cut:] = 0, 0; return np.clip(im * (1 - a) + r, 0, 255).astype(np.uint8)


def key(p, box):
    x0, y0, x1, y1 = box; i = cv2.imread(p)[y0:y1, x0:x1]; f = np.zeros((i.shape[0] + 2, i.shape[1] + 2), np.uint8); cv2.floodFill(i.copy(), f, (3, 3), 0, (4,) * 3, (4,) * 3, cv2.FLOODFILL_MASK_ONLY | (255 << 8)); cv2.floodFill(i.copy(), f, (i.shape[1] - 4, 3), 0, (4,) * 3, (4,) * 3, cv2.FLOODFILL_MASK_ONLY | (255 << 8)); f[1:-1, 1:-1][np.abs(i.astype(int) - i[3, 3]).max(2) < 3] = 255; return np.dstack([i, 255 - cv2.dilate(f[1:-1, 1:-1], np.ones((2, 2), np.uint8))])


if __name__ == "__main__":
    p = plate(); cv2.imwrite(os.path.join(H, "flat_work_v1.png"), p); im = plate(1, True); fam = "/tmp/fam/work_family.png"
    him = key("/tmp/fam/v2_work.png", (1960, 60, 2290, 1120)); she = key(fam, (240, 40, 720, 1130)); he = key(fam, (900, 300, 1360, 1130))
    im = lay(im, she, .98, 235, 0, (235, 590)); im = lay(im, he, .98, 230, 0, (850, 840)); im = lay(im, him, 1.42, 165, 0, (555, 640)); soup = im.copy()
    cv2.ellipse(soup, (555, 1452), (112, 26), 0, 0, 360, (235, 240, 243), -1, cv2.LINE_AA); cv2.ellipse(soup, (555, 1452), (112, 26), 0, 0, 360, (28, 28, 43), 5, cv2.LINE_AA); cv2.ellipse(soup, (555, 1449), (88, 17), 0, 0, 360, (46, 128, 237), -1, cv2.LINE_AA); cv2.ellipse(soup, (555, 1449), (88, 17), 0, 0, 360, (28, 28, 43), 4, cv2.LINE_AA)
    for x, y, r in ((560, 1440, 20), (600, 560, 13), (575, 600, 8)):
        q = np.int32([(x - r, y + r * .3), (x - r * .5, y - r * .8), (x + r * .6, y - r * .7), (x + r, y + r * .1), (x + r * .4, y + r * .7)]); cv2.fillPoly(soup, [q], (226, 236, 241), cv2.LINE_AA); cv2.polylines(soup, [q], True, (28, 28, 43), 4, cv2.LINE_AA)
    cv2.imwrite("/tmp/fam/flat_preview.png", soup); cv2.imwrite("/tmp/g.png", np.hstack([cv2.resize(z, (720, 1280), interpolation=cv2.INTER_AREA) for z in (p, soup)]))
