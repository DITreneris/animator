"""The politician's flat, 5th floor, work plate v2 for Gemini order 42a (27 Dec): after an outside audit and Tomas's "proceed" the home in the middle is over half of the picture; a giant empty frame, a false chandelier, paper off in one corner,
chairs that do not match, a dead plant. The same camera and table line as v1 (table edge y 1440).   python3 flat_work_v2.py -> flat_work_v2.png"""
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
    c.set_source_rgb(*P); c.paint(); c.set_source_rgb(.54, .37, .64)                       # the home: more than half of the picture now
    for j in range(16):
        for i in range(10):
            x, y = 230 + i * 70 + (j % 2) * 35, 150 + j * 84; c.move_to(x, y - 22); c.curve_to(x + 18, y - 4, x + 14, y + 14, x, y + 24); c.curve_to(x - 14, y + 14, x - 18, y - 4, x, y - 22); c.fill()
    box(-10, -10, 1100, 104, (.90, .87, .84)); c.rectangle(-10, 94, 1100, 20); f(GD, 5)
    poly([(262, 117), (352, 117), (330, 170, 300, 214, 262, 236)], (.80, .74, .66), 4); poly([(352, 117), (372, 176, 344, 232, 276, 262), (296, 214, 330, 170, 352, 117)], (.66, .52, .74), 5)      # the paper has come off in one corner
    for m, col, dark in ((1, B, BD), (-1, R, RD)):
        c.save(); c.translate(0 if m > 0 else W, 0); c.scale(m, 1); box(-10, 190, 246, 1260, col); c.rectangle(236, 190, 22, 1260); f((.80, .66, .46), 5); [ln([(247, y), (247, y + 60)], 3, (.55, .42, .26)) for y in (300, 640, 980)]
        for y in (470, 700):
            box(-10, y, 216, 18, WO, 5); x = 8
            for w, h in ((24, 120), (30, 138), (20, 112), (34, 130), (24, 142), (28, 118)):
                box(x, y - h, w, h, dark if (w // 2) % 2 else tuple(min(1, v * 1.18) for v in col), 4); ln([(x + 4, y - h + 22), (x + w - 4, y - h + 22)], 3, G); x += w + 5
        ln([(176, 1440), (176, 880)], 10, (.20, .19, .24)); c.arc(176, 836, 50, 0, 7); c.set_source_rgb(*INK); c.set_line_width(25); c.stroke(); c.arc(176, 836, 50, 0, 7); c.set_source_rgb(1, .97, .86); c.set_line_width(15); c.stroke(); box(156, 812, 40, 50, (.20, .20, .26), 5); el(176, 836, 10, 10, (.36, .48, .60), 4)
        if m > 0: box(94, 1290, 18, 160, (.30, .30, .36), 5); poly([(10, 1300), (10, 1130), (10, 1100, 30, 1086, 60, 1086), (150, 1086), (180, 1086, 200, 1100, 200, 1130), (200, 1300)], dark)      # blue: a thin office chair
        else:                                                                                # red: a wing chair with buttons
            poly([(-10, 1440), (-10, 1010), (40, 960, 140, 960, 176, 1010), (226, 1020, 232, 1090, 206, 1140), (206, 1440)], dark); [el(x, y, 7, 7, G, 3) for x, y in ((40, 1080), (110, 1080), (75, 1150), (145, 1150), (40, 1220), (110, 1220))]; poly([(170, 1440), (170, 1270), (180, 1240, 226, 1240, 236, 1270), (236, 1440)], WO)
        c.restore()
    X, Y, w, h = 368, 322, 344, 440; box(X - 34, Y - 34, w + 68, h + 68, G); box(X - 14, Y - 14, w + 28, h + 28, GD, 4); box(X, Y, w, h, (.80, .85, .84), 5); [el(x, y, 20, 20, G, 5) for x in (X - 30, X + w + 30) for y in (Y - 30, Y + h + 30)]; poly([(490, Y - 34), (490, Y - 70, 590, Y - 70, 590, Y - 34)], G)      # giant and empty
    ln([(540, 112), (540, 158)], 6); poly([(478, 206), (478, 236, 602, 236, 602, 206)], G, 5); ln([(540, 150), (482, 206)], 5, GD); ln([(540, 150), (598, 206)], 5, GD)                       # a chandelier that wants to be crystal; one bulb is out
    for k, x in enumerate((484, 522, 558, 596)): box(x - 6, 178, 12, 28, (.96, .95, .92), 3); el(x, 168, 8, 13, (1, .93, .62) if k != 2 else (.45, .43, .46), 3)
    if crack:
        for P_, lw in (([(560, 96), (612, 130), (640, 128), (676, 172), (668, 214), (744, 240), (786, 300), (780, 356)], 9), ([(676, 172), (724, 164), (752, 192)], 6), ([(744, 240), (786, 236), (806, 262)], 6)):
            ln([(x + 5, y + 4) for x, y in P_], lw, (.70, .58, .76)); ln(P_, lw)
        el(552, 82, 60, 14, (.74, .70, .66), 4)
    poly([(330, 1440), (330, 1130), (330, 1060, 360, 1040, 410, 1040), (670, 1040), (720, 1040, 750, 1060, 750, 1130), (750, 1440)], PD); [ln([(x, 1060), (x, 1440)], 4, (.30, .17, .38)) for x in (435, 540, 645)]; [poly([(x, 1440), (x, 1250), (x + 4, 1216, x + 58, 1216, x + 62, 1250), (x + 62, 1440)], WO, 5) for x in (296, 722)]
    ln([(796, 1280), (790, 1180), (800, 1100)], 6, (.42, .34, .20)); [poly([(x0, y0), ((x0 + x1) / 2 + 8, y0 - 26, x1 + 10, y1 - 40, x1, y1), (x1 - 8, y1 - 30, (x0 + x1) / 2, y0 + 6, x0, y0)], (.60, .48, .24), 4) for x0, y0, x1, y1 in ((798, 1110, 772, 1190), (798, 1108, 818, 1196), (792, 1180, 766, 1256), (793, 1170, 820, 1262))]      # a dead plant
    poly([(764, 1280), (822, 1280), (812, 1360), (774, 1360)], (.70, .40, .28), 5); box(760, 1360, 66, 90, WO, 5)
    c.rectangle(-10, 1700, 1100, 230); f((.36, .27, .40))
    if front:
        box(20, 1500, 1040, 210, (.95, .93, .90)); [ln([(x, 1510), (x + 6, 1700)], 4, (.74, .71, .72)) for x in range(90, 1040, 118)]; ln([(20, 1676), (1060, 1676)], 8, PD); box(-10, E, 1100, 62, (.98, .97, .95)); ln([(-10, E + 44), (1090, E + 44)], 5, PD); [box(x, 1710, 40, 130, WO) for x in (60, 980)]
    s.flush(); return np.ndarray((HH, W, 4), np.uint8, s.get_data())[..., :3].copy()


if __name__ == "__main__":
    cv2.imwrite(os.path.join(H, "flat_work_v2.png"), plate())
