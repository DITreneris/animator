"""Blooper 1a, the TV shot (Tomas 22 Dec: Pam and the robot look at the hall TV, Father on it from his office). Test stills.
python3 blp_1a_board.py <canon> <takeB.mp4> <out.png>"""
import sys
CAN, BB, DST = sys.argv[1:4]; sys.argv = [sys.argv[0], CAN]
import blp_two as W, blp_take as K, blp_board as B, cairo, cv2, numpy as np, kit, speech
K.load("B", BB, 0, 97)
W.S8  # the season 2 set
TV = (88, 134, 364)                                                          # hall TV: x, y, w (16:9)
THR, FEET, S = 158, 702, .76


def up(im):
    """take B's held frame, both looking up at the screen."""
    o = im.copy()
    for ex, ey in ((767, 319), (813, 318)):
        yy, xx = np.mgrid[-9:10, -9:10]; m = (xx ** 2 + yy ** 2) <= 60; p = im[ey - 9:ey + 10, ex - 9:ex + 10].copy()
        R = o[ey - 9:ey + 10, ex - 9:ex + 10]; q = m.copy(); q[:3] = False; R[q] = (250, 250, 250, 255)
        for y in range(3, 19):
            for x in range(19):
                sy, sx = y + 3, x + 2
                if sy < 19 and sx < 19 and m[sy, sx] and p[sy, sx, :3].max() < 120: R[y, x] = p[sy, sx]
    yy, xx = np.mgrid[0:720, 0:1280]; inn = ((xx - 547) / 41.) ** 2 + ((yy - 351) / 35.) ** 2 < 1
    lit = cv2.dilate(((im[..., 1] > 88) & inn).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    navy = np.median(im[inn & ~lit].reshape(-1, 4), 0).astype(np.uint8); o[lit & inn] = navy; mv = np.roll(lit, (-9, 3), (0, 1)) & inn; o[mv] = np.roll(im, (-9, 3), (0, 1))[mv]
    return np.ascontiguousarray(o)


def dad(face):
    s, c, k = W.surf(); W.S8.office_wall(k); x, y, w, h = W.S8.G; c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, h); c.fill()
    keep = W.O.soft_cords()
    try: W.S8.glass(k, "none"); W.O.closed_blinds(k)
    finally: W.O.pss._cord = keep
    o = W.father(k, (0, .2), face); a = W.arr(s); hx, hy = o["head"][:2]
    cw = 800; x0, y0 = int(2 * hx - cw * .66), int(2 * hy - cw * 9 / 16 * .46); a = cv2.copyMakeBorder(a, 0, 0, 400, 400, cv2.BORDER_REPLICATE)
    return a[y0:y0 + cw * 9 // 16, x0 + 400:x0 + 400 + cw], (cw * .66 / cw, .46, 57 * 2 / cw)


def shot(say=None, who=None):
    s, c, k = W.surf(); HZ = 590
    c.set_source_rgb(.70, .60, .46); c.rectangle(0, HZ, 540, 400); c.fill()
    f = cairo.ImageSurface.create_for_data(W.FAR, cairo.FORMAT_RGB24, W.FAR.shape[1], W.FAR.shape[0]); z = max(540 / W.FAR.shape[1], HZ / W.FAR.shape[0])
    c.save(); c.rectangle(0, 0, 540, HZ); c.clip(); c.translate(0, HZ - W.FAR.shape[0] * z); c.scale(z, z); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
    kit.rect(k, -6, HZ - 12, 552, 14, W.S8.SKIRT, 5601, shadow=False, lw=1.8)
    for a, b in ((470, 640), (30, 790), (380, 830)): kit.cut(k, [(a, b), (a + 34, b - 9), (a + 52, b + 3), (a + 17, b + 13)], (.95, .93, .88), lw=1.6)
    pic, (fx, fy, fr) = dad("talk" if who == "dad" else "hard"); x, y, w = TV; W.SP.tv(k, x, y, w, pic)
    fr0 = K.T["B"][96]; K.T["B"][96] = up(fr0)
    try: K.draw(k, "B", THR, FEET, S, 96 / 24 + .001, still=True)
    finally: K.T["B"][96] = fr0
    if say:
        speech.series_look(); speech.MAX_W[0] = 150 if who == "dad" else 122; h = w * 9 / 16
        if who == "dad": hx, hy, r = x + fx * w, y + fy * h, fr * w; m = (hx, hy + .52 * r)
        else:
            q = S / .60; hx = THR + (790 / K.ZT - K.GEO["B"][0]) * q; hy = FEET + (325 / K.ZT - K.GEO["B"][1]) * q; r = 46 / K.ZT * q; m = (hx, hy + 32 / K.ZT * q)
        print(speech.draw(k, say, (hx, hy, r), mouth=m, avoid=() if who == "dad" else ((40, 340, 262, 712),)))
    return W.arr(s)


a, b = shot("I said, take it to repair.", "dad"), shot("Some say. Others work.", "pam")
cv2.imwrite(DST.replace(".png", "_dad.png"), a); cv2.imwrite(DST.replace(".png", "_pam.png"), b)
