"""The politician IS the passer-by with the phone (Tomas 23 Dec 14:48): crowd/businessman, already in Zoe's drawing. One physical suit: his right half blue, his left half red; a purple tie.
Walking right he shows blue, walking left red. hair: 0 his own, 1 silver, 2 silver and the big wave.     python3 politician_from_walker.py -> politician/walk_{R,L}_0N.png + /tmp/fam/walker_sheet.png"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "npc_walkers", "crowd", "businessman"); OUT = os.path.join(H, "politician"); os.makedirs(OUT, exist_ok=True); K = 3
FAR = {1: ([(197, 293), (204, 262), (206, 232), (199, 205), (198, 180), (232, 205), (252, 262), (270, 252), (302, 284), (302, 300), (245, 325), (228, 318), (236, 384), (212, 394), (197, 358)], [(100, 398), (150, 407), (171, 419), (146, 480), (112, 520), (82, 575), (30, 575), (30, 530), (70, 500), (100, 470)]),
       2: ([(194, 319), (202, 290), (203, 250), (200, 232), (198, 208), (230, 228), (252, 288), (276, 276), (303, 308), (303, 320), (246, 346), (226, 338), (233, 402), (210, 412), (194, 380)], [(100, 416), (150, 422), (170, 433), (146, 492), (104, 530), (72, 566), (30, 566), (30, 530), (70, 510), (100, 480)]),
       3: ([(192, 297), (200, 262), (201, 225), (196, 205), (195, 183), (226, 205), (246, 262), (266, 252), (298, 282), (298, 300), (245, 322), (222, 316), (230, 380), (208, 390), (192, 358)], [(182, 398), (232, 385), (232, 480), (205, 494), (184, 508), (182, 450)], [(80, 505), (137, 512), (137, 535), (112, 545), (80, 530)]),
       4: ([(197, 287), (204, 260), (204, 222), (200, 200), (197, 175), (232, 200), (252, 255), (272, 245), (302, 275), (302, 288), (248, 314), (226, 306), (236, 374), (214, 386), (197, 350)], [(100, 390), (150, 397), (171, 413), (146, 475), (112, 515), (82, 572), (30, 572), (30, 525), (70, 495), (100, 465)])}
BLUE, RED = (.17, .34, .68), (.80, .17, .18)


def ramp(v, col, ref):
    return np.clip(np.float32(col[::-1]) * 255 * (v / ref)[..., None], 0, 255)


def wave(c, al, dx, dy):
    """the big wave: his silver hair combed up, forward and out over the forehead like a shelf (drawn; Gemini repaints it)."""
    import cairo
    h, w = c.shape[:2]; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); q = cairo.Context(sf); q.scale(K, K); q.translate(dx, dy); q.set_line_join(1); q.set_line_cap(1); ink = (.17, .11, .11)
    def path(P):
        q.new_path(); q.move_to(*P[0]); [q.line_to(*r) if len(r) == 2 else q.curve_to(*r) for r in P[1:]]
    P = [(131, 92), (122, 60, 134, 30, 166, 20), (198, 8, 246, 6, 280, 22), (310, 36, 322, 62, 306, 80), (298, 88, 286, 86, 284, 76), (282, 84, 270, 86, 262, 78), (238, 70, 206, 62, 178, 74), (168, 80, 164, 92, 160, 102), (150, 104, 140, 100, 131, 92)]
    path(P); q.close_path(); q.set_source_rgb(.89, .905, .93); q.fill(); q.save(); path(P); q.close_path(); q.clip(); path([(120, 110), (130, 74, 168, 54, 214, 54), (250, 54, 290, 62, 318, 56), (320, 100), (120, 116)]); q.close_path(); q.set_source_rgb(.69, .72, .79); q.fill(); path([(120, 110), (140, 88, 172, 66, 214, 66), (252, 66, 288, 76, 318, 72), (320, 110)]); q.close_path(); q.set_source_rgb(.57, .60, .68); q.fill(); q.restore()
    for r, lw, col in (([(140, 84), (142, 50, 178, 32, 236, 30)], 1.5, (.55, .58, .66)), ([(156, 86), (168, 56, 206, 42, 270, 44)], 1.5, (.55, .58, .66)), ([(196, 60), (230, 50, 268, 52, 300, 56)], 1.5, (.50, .53, .62)), ([(160, 30), (194, 16, 236, 14, 266, 24)], 3, (1, 1, 1)), ([(176, 44), (204, 34, 244, 32, 284, 40)], 1.8, (1, 1, 1))):
        path(r); q.set_source_rgb(*col); q.set_line_width(lw); q.stroke()
    path(P[:-1]); q.set_source_rgb(*ink); q.set_line_width(2.3); q.stroke(); sf.flush(); a = np.ndarray((h, w, 4), np.uint8, sf.get_data()).astype(np.float32); return c * (1 - a[..., 3:] / 255) + a[..., :3], np.maximum(al, a[..., 3].astype(np.uint8))


def frame(n, left=0, hair=2):
    im = cv2.imread(os.path.join(SRC, "walk_R_%02d.png" % n), -1); im = cv2.resize(im, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); c = im[..., :3].copy(); hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); h, s, v = [hsv[..., i].astype(np.float32) for i in range(3)]; v = np.where(v > 62, cv2.bilateralFilter(cv2.medianBlur(v.astype(np.uint8), 9), 9, 30, 9).astype(np.float32), v); yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]] / K; dy = {1: 0, 2: 26, 3: 0, 4: -9}[n]
    m = ((h > 96) & (h < 128) & (s > 48) & (yy > 165 + dy) & ~((xx > 262) & (yy < 248 + dy + .9 * (xx - 268)))).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.1)[..., None]
    far = np.zeros(c.shape[:2], np.uint8); [cv2.fillPoly(far, [np.int32(np.array(p) * K)], 1) for p in FAR[n]]; near_, far_ = (BLUE, RED) if not left else (RED, BLUE); q = np.where(far[..., None] > 0, ramp(v, far_, 104), ramp(v, near_, 104)); c = (c * (1 - m) + q * m)
    t = (((h > 160) | (h < 5)) & (s > 80) & (v < 170) & (xx > 160) & (xx < 215) & (yy > 185 + dy) & (yy < 300 + dy)).astype(np.float32); t = cv2.GaussianBlur(t, (0, 0), 1.)[..., None]; c = c * (1 - t) + ramp(v, (.50, .24, .62), 120) * t
    if hair:
        k = ((s < 110) & (v < 150) & (yy < 128 + dy) & (yy > 10)).astype(np.uint8); poly = np.zeros_like(k); cv2.fillPoly(poly, [np.int32((np.array([(110, 40), (150, 22), (235, 22), (256, 60), (256, 84), (244, 78), (228, 76), (205, 60), (172, 72), (176, 100), (166, 114), (168, 134), (158, 134), (150, 108), (134, 116), (120, 100)]) + (dict([(1, 0), (2, 0), (3, -4), (4, 0)])[n], dy)) * K)], 1); k = cv2.dilate(k, np.ones((3, 3), np.uint8)) * poly; kf = cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.)[..., None]
        g = np.interp(v, [0, 38, 58, 90, 150], [40, 70, 176, 226, 246])[..., None] * np.float32((1.0, .975, .955)); c = c * (1 - kf) + np.clip(g, 0, 255) * kf
        if hair == 2:
            c, im[..., 3] = wave(np.clip(c, 0, 255).astype(np.uint8), im[..., 3].copy(), {1: 0, 2: 0, 3: -4, 4: 0}[n], dy)
    o = np.dstack([np.clip(c, 0, 255).astype(np.uint8), im[..., 3]]); return o[:, ::-1] if left else o


def on(bg, o, x, y, k):
    o = cv2.resize(o, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a = o[..., 3:] / 255.; h, w = o.shape[:2]; bg[y:y + h, x:x + w] = (bg[y:y + h, x:x + w] * (1 - a) + o[..., :3] * a).astype(np.uint8)


if __name__ == "__main__":
    for n in (1, 2, 3, 4):
        for l in (0, 1):
            cv2.imwrite(os.path.join(OUT, "walk_%s_%02d.png" % ("RL"[l], n)), frame(n, l, 2))
    S = np.full((1720, 2920, 3), (241, 227, 229), np.uint8)
    for i, hr in enumerate((0, 1, 2)):
        on(S, frame(1, 0, hr), 150 + i * 960, 40, .55)
    [on(S, frame(n, 0, 2), 20 + (n - 1) * 355, 1090, .33) for n in (1, 2, 3, 4)]; [on(S, frame(n, 1, 2), 1470 + (n - 1) * 355, 1090, .33) for n in (1, 2, 3, 4)]
    for i, t in enumerate("ABC"):
        cv2.putText(S, t, (110 + i * 960, 190), cv2.FONT_HERSHEY_DUPLEX, 4, (50, 34, 40), 8, cv2.LINE_AA)
    cv2.imwrite("/tmp/fam/walker_sheet.png", S)
    G = os.path.join(H, "..", "gemini-orders", "s2-wom02")                 # the attachments of order 40
    for i, t in enumerate("ABC"):
        g = np.full((1080, 1440, 3), (241, 227, 229), np.uint8); on(g, frame(1, 0, i), 110, 60, .53); on(g, frame(1, 1, i), 760, 60, .53); cv2.imwrite(os.path.join(G, "40a_politician_%s.png" % t), g)
    f = cv2.imread(os.environ.get("FAM", "/tmp/fam/work_family.png")) ; f = f[:1152, :1600]; g = np.full((1152, 2230, 3), f[4, 4], np.uint8); g[:, :1600] = f; on(g, frame(1, 0, 2), 1590, 70, .56); cv2.imwrite(os.path.join(G, "40c_family.png"), g)
