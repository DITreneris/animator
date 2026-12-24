"""The season-2 TV on any plate (one prop, every set): the office TV of split_s2_v1.tv (black bezel, stand-off shadow,
glass sheen, power light), front-on, and the season's TV-in-frame rule (split-hall-set-v1.md, ceo-office-set-v1.md,
club-tv-set-v1.md): outer frame 73 % of the width, centred, top ~13 %, bottom ~37 % of a 9:16 frame. Hung from the
ceiling on two rods where the set has no free wall (Dr. Otto's surgery).

    import s2_tv; img = s2_tv.on_plate(img_bgr, picture_bgr, hang=True)        # any 9:16 size
"""
import cairo
import cv2
import numpy as np

STD = (146 / 1080, 258 / 1920, 790 / 1080)      # outer frame x, y, width at 1080x1920 (picture 16:9 inside)
BEZEL = 7 / 540                                  # of the frame width per side, as split_s2_v1.tv at 540


def frame_box(W, H, std=STD):
    """the outer frame (x, y, w, h) and the picture (x, y, w, h) for a W x H plate."""
    ox, oy, ow = std[0] * W, std[1] * H, std[2] * W
    b = BEZEL * W
    pw = ow - 2 * b; ph = pw * 9 / 16
    return (ox, oy, ow, ph + 2 * b), (ox + b, oy + b, pw, ph)


def on_plate(img, pic, hang=False, std=STD, rod_top=0):
    H, W = img.shape[:2]
    (ox, oy, ow, oh), (x, y, w, h) = frame_box(W, H, std)
    s = W / 540.0
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if hang:                                     # two rods from the ceiling
        for sx in (x + w * 0.25, x + w * 0.75):
            c.set_source_rgb(0.10, 0.10, 0.12); c.set_line_width(7 * s); c.move_to(sx, rod_top); c.line_to(sx, y); c.stroke()
            c.set_source_rgb(0.24, 0.24, 0.27); c.set_line_width(4 * s); c.move_to(sx, rod_top); c.line_to(sx, y); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x + 6 * s, y + 8 * s, w, h); c.fill()        # its shadow
    c.rectangle(ox, oy, ow, oh); c.set_source_rgb(0.10, 0.10, 0.12); c.fill_preserve()
    c.set_source_rgb(0.06, 0.05, 0.06); c.set_line_width(2.5 * s); c.stroke()
    p = cv2.cvtColor(cv2.resize(pic, (int(round(w)), int(round(h))), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2BGRA)
    ps = cairo.ImageSurface.create_for_data(np.ascontiguousarray(p), cairo.FORMAT_RGB24, p.shape[1], p.shape[0])
    c.set_source_surface(ps, x, y); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgba(1, 1, 1, 0.06); c.move_to(x, y); c.line_to(x + w * 0.45, y); c.line_to(x + w * 0.2, y + h)
    c.line_to(x, y + h); c.close_path(); c.fill()                                                # a glass sheen
    c.set_source_rgb(0.85, 0.15, 0.15); c.arc(x + w - 10 * s, y + h + 3 * s, 2.2 * s, 0, 6.3); c.fill()   # power light
    surf.flush()
    return cv2.cvtColor(bgra, cv2.COLOR_BGRA2BGR)
