"""Bloopers 1a / 1b (Tomas 22 Dec: "two separate films"): 1a blinds down, only the TV (CCTV); 1b no TV, only the window,
Father's eyes follow the ride. Stills.   python3 blp_two.py <uptimez canon checkout>"""
import blp_board as B
import os, cairo, cv2, numpy as np, kit, dh_cast
O, S8, SP, OUT = B.O, B.S8, B.SP, B.OUT
FAR = cv2.cvtColor(cv2.imread(os.path.join(OUT, "hall_far_wall_soot_v1.png")), cv2.COLOR_BGR2BGRA)
HZ = 400                                                        # 1b: the hall's floor line lower than S8's, the wall shows


def surf():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); return s, c, kit.Ctx(c, 0)


def arr(s):
    s.flush(); return np.ndarray((1920, 1080, 4), np.uint8, s.get_data())[..., :3].copy()


def father(k, look, face="hard"):
    dh_cast.LOOK_GAIN[0] = 6.5; dh_cast.FATHER_LID[0] = 6.5
    S8.chair(k, *O.CHAIR, "D")
    o = S8.seated(k, lambda: dh_cast.father(k, O.MARKS["client"][0], O.MARKS["client"][1] + 76, .98, face=face, look=look))
    S8.desk(k); return o


def film_tv(pic, look=(-.3, -1)):
    s, c, k = surf(); S8.office_wall(k)
    x, y, w, h = S8.G
    c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, h); c.fill()
    keep = O.soft_cords()
    try: S8.glass(k, "none"); O.closed_blinds(k)                # the locked set's own V2
    finally: O.pss._cord = keep
    c.set_source_rgba(.45, .38, .28, .16); c.rectangle(x, y, w, h); c.fill()      # the slats quieter than the screen
    tx, ty, tw = O.TV_OUT; SP.tv(k, tx + 7, ty + 7, tw - 14, pic, hang=True)
    father(k, look); return arr(s)


def film_window(px, look, side=-1, back=False, say=None):
    s, c, k = surf(); S8.office_wall(k)
    x, y, w, h = S8.G
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.set_source_rgb(.70, .60, .46); c.rectangle(x, HZ, w, h); c.fill()
    f = cairo.ImageSurface.create_for_data(FAR, cairo.FORMAT_RGB24, FAR.shape[1], FAR.shape[0])
    z = w / FAR.shape[1]; c.save(); c.translate(x, HZ - FAR.shape[0] * z); c.scale(z, z); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
    kit.rect(k, x - 4, HZ - 10, w + 8, 12, S8.SKIRT, 5601, shadow=False, lw=1.6)
    for a, b in ((92, 440), (300, 428), (452, 446)):
        kit.cut(k, [(a, b), (a + 26, b - 7), (a + 40, b + 2), (a + 13, b + 10)], (.95, .93, .88), lw=1.4)
    for a, amp in ((420, 1), (150, -1)):                                                 # thin smoke left in the hall
        c.set_line_cap(1)
        for lw, al in ((22, .030), (13, .035), (6, .035)):
            w1, w2 = 22 * np.sin(2 * np.pi * DRIFT[0]), 22 * np.sin(2 * np.pi * DRIFT[0] + 1.9)
            c.move_to(a, 400); c.curve_to(a - 34 * amp + w1, 330, a + 34 * amp - w2, 270, a - 8 * amp + w1 + w2, 150); c.set_line_width(lw); c.set_source_rgba(.35, .35, .36, al * 2); c.stroke()
    c.set_source_rgba(.62, .68, .73, .20); c.rectangle(x, y, w, h); c.fill()             # the hall is farther: cooler, paler than the riders
    (B.ride_back(k, px, 548, .78) if back else B.ride(k, px, 548, .78, side, (-side, 0)))
    c.set_source_rgba(.60, .67, .73, .13); c.rectangle(x, y, w, h); c.fill()             # then the glass, over them too
    for x0, bw, al in ((70, 46, .20), (128, 14, .16), (330, 64, .15)):                   # its reflections cross the riders
        c.move_to(x0 + 120, y); c.line_to(x0 + 120 + bw, y); c.line_to(x0 - 60 + bw, y + h); c.line_to(x0 - 60, y + h); c.close_path(); c.set_source_rgba(1, 1, 1, al); c.fill()
    for (x1, y1, x2, y2, rw, rh) in ((x, y, x + 26, y, 26, h), (x, y, x, y + 70, w, 70)):  # the frame's shadow falls into the hall
        g = cairo.LinearGradient(x1, y1, x2, y2); g.add_color_stop_rgba(0, .12, .10, .09, .42); g.add_color_stop_rgba(1, .12, .10, .09, 0)
        c.set_source(g); c.rectangle(x, y, rw, rh); c.fill()
    g = cairo.LinearGradient(0, y + h - 26, 0, y + h); g.add_color_stop_rgba(0, .12, .10, .09, 0); g.add_color_stop_rgba(1, .12, .10, .09, .30)
    c.set_source(g); c.rectangle(x, y + h - 26, w, 26); c.fill(); c.restore()
    keep = O.soft_cords()
    try: S8.glass(k, "tidy8")
    finally: O.pss._cord = keep
    o = father(k, look, "talk" if say else "hard")
    if say:                                                      # rules-bubbles row `side`
        import speech, speech_gate; speech.series_look(); speech.MAX_W[0] = 150
        hx, hy = o["head"][:2]; r = 57
        s.flush(); before = speech_gate.snapshot(s) if False else None
        box, tip = speech.draw(k, say, (hx, hy, r), mouth=(hx, hy + .52 * r), pin=PIN[0]); print("head", hx, hy, "box", box, "tip", tip)
    return arr(s)


PIN = [None]


def floor_on(pl, more=300):
    """the floor carried on below the plate (its tile lines and the tape run to their vanishing point): room for the captions zone."""
    h, w = pl.shape[:2]; vx, vy, r = 828.0, 80.0, h - 4
    yy, xx = np.mgrid[h - 3:h + more, 0:w].astype(np.float32); sx = vx + (xx - vx) * (r - vy) / (yy - vy)
    low = cv2.remap(pl, sx, np.full_like(sx, r), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return np.vstack([pl[:h - 3], low])


TILT_Z, CLOCK, CAMN = 1.06, ["09:41:07"], ["CAM 1"]
DRIFT = [0.0]                                                   # 0..1 through the loop: the hall's thin smoke moves and closes


def full(x, crop, back=False, cam=None, tilt=0.0):
    """the hall over the whole 9:16 frame, the riders drawn at the frame's own size. crop: world x0, y0, height."""
    x0, y0, hh = crop; Z = 1920 / hh
    pl = floor_on(cv2.imread(B.PLATE)); u = 960 / pl.shape[1]
    M = np.float32([[Z * u, 0, -x0 * Z], [0, Z * u, -y0 * Z]])
    if tilt:                                                      # dutch: the frame turned about its middle, closer so no corner opens
        T = cv2.getRotationMatrix2D((540, 960), -tilt, TILT_Z); M = np.float32((np.vstack([T, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2])
    bg = cv2.warpAffine(pl, M, (1080, 1920), flags=cv2.INTER_CUBIC)
    bg = cv2.addWeighted(bg, 1.6, cv2.GaussianBlur(bg, (0, 0), 2.2), -.6, 0)                     # the plate is 941 high: its lines firmed
    buf = np.ascontiguousarray(cv2.cvtColor(bg, cv2.COLOR_BGR2BGRA)); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(s); k = kit.Ctx(c, 0); c.save()
    if tilt: c.translate(540, 960); c.rotate(np.deg2rad(tilt)); c.scale(TILT_Z, TILT_Z); c.translate(-540, -960)
    c.scale(Z, Z); c.translate(-x0, -y0)
    (B.ride_back(k, x, 492, .64) if back else B.ride(k, x, 492, .64)); c.restore(); s.flush()
    if cam:
        im = buf[..., :3].astype(np.float32); g = im.mean(2, keepdims=True)
        im = (im * .68 + g * .32) * np.array([.94, 1.01, .93]); im[::6] *= .88; im[1::6] *= .94
        yy, xx = np.mgrid[0:1920, 0:1080]; im *= (1 - .55 * ((xx / 1080 - .5) ** 2 + (yy / 1920 - .5) ** 2))[..., None]
        buf[..., :3] = np.clip(im, 0, 255); s.mark_dirty(); c = cairo.Context(s)
        c.set_source_rgba(1, 1, 1, .85); c.set_line_width(6)                                      # the viewfinder's corners
        for a, b_, dx, dy in ((60, 250, 1, 1), (1020, 250, -1, 1), (60, 1400, 1, -1), (1020, 1400, -1, -1)):
            c.move_to(a, b_ + 70 * dy); c.line_to(a, b_); c.line_to(a + 70 * dx, b_); c.stroke()
        c.select_font_face("Inter", 0, 1); c.set_font_size(62)
        for tx, ty, w_ in ((168, 350, CAMN[0]), (168, 425, CLOCK[0])):
            c.move_to(tx, ty); c.text_path(w_); c.set_source_rgba(0, 0, 0, .7); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.fill()
        c.set_source_rgb(.9, .12, .12); c.arc(124, 328, 22, 0, 7); c.fill(); s.flush()
    return buf[..., :3].copy()


if __name__ == "__main__":
    wr = lambda n, i: cv2.imwrite(os.path.join(OUT, n), i)
    wr("blp_1b_f1_hall_v1.png", full(446, (298, 62, 470)))
    wr("blp_1a_f1_cam_v1.png", full(420, (262, 4, 532), cam=True))
    wr("blp_1b_stop_v1.png", film_window(268, (0, .2), back=True, say="Take it to repair."))
