"""Secret Santa v14: the Christmas props sheet (Tomas, 14 Dec: set sheet v2 then "proceed"). Stills only.

The rule (a new prop, or a known prop in a new place or size, gets its own sheet first): each prop alone, its black
silhouette, and in the shot at full size and at 270 px. Nothing here is new drawing: the pieces are Happy
Compliance's (xmas_set.banner, xmas_set.lights) and Secret Santa's own (ss_set.santa_sign, ss_set.present), at the
size and place of set sheet v2 (ss14_set_sheet.py, whose numbers this file reads).
python3 ss14_props_sheet.py OUTDIR"""
import os
import sys
import cairo
import kit
import ss14_set_sheet as S

INK = S.INK
BG = (0.97, 0.96, 0.93)


def draw_banner(k):
    c = k.c
    c.save(); S.xs.banner(k, S.BANNER[0], S.BANNER[1], S.BANNER[2]); c.restore()


def draw_lights(k):
    c = k.c
    c.save(); c.translate(S.LIGHTS[0], S.LIGHTS[2]); c.scale(S.XMAS_S, S.XMAS_S)
    S.xs.lights(k, 0, (S.LIGHTS[1] - S.LIGHTS[0]) / S.XMAS_S, 0, sag=22); c.restore()


def draw_sign(k):
    c = k.c
    c.save(); S.in_xmas(c, S.SIGN[0], S.SIGN[1], S.SIGN[2]); S.ss.santa_sign(k, 0, 0, -0.05); c.restore()


def draw_gifts(k):
    S.gifts(k)


# name, draw, room box (x0, y0, x1, y1) to show it alone, the camera that shows it best, what it is
PROPS = [
    ("Banner", draw_banner, (S.BANNER[0] - 20, S.BANNER[2] - 12, S.BANNER[1] + 20, S.BANNER[2] + 40), 7,
     "Happy Compliance's bunting, the flags hung from the string at its angle (+-3 deg); high on the wall, whole in 7 only"),
    ("String lights", draw_lights, (S.LIGHTS[0] - 10, S.LIGHTS[2] - 8, S.LIGHTS[1] + 10, S.LIGHTS[2] + 24), 7,
     "Happy Compliance's lights, low on the blind rail (not the top band: the bubbles' place)"),
    ("SECRET SANTA sign", draw_sign, (S.SIGN[0] - 40, S.SIGN[1] - 26, S.SIGN[0] + 40, S.SIGN[1] + 26), 4,
     "Secret Santa's own sign (marker, tape, HR-APPROVED stamp), 10 % smaller, taped on the blinds"),
    ("The two gifts", draw_gifts, (S.GIFTS_X[0] - 8, 300, S.GIFTS_X[1] + 8, 342), 8,
     "Pam's (red, gold ribbon) and Don's (striped blue) on the counter in front of the robot: lid, shadow, folded bows"),
]


def alone(fn, box, scale):
    x0, y0, x1, y1 = box
    w, h = int((x1 - x0) * scale), int((y1 - y0) * scale)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.scale(scale, scale); c.translate(-x0, -y0)
    fn(k)
    return s


def silhouette(surf):
    w, h = surf.get_width(), surf.get_height()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.set_source_rgb(0, 0, 0); c.mask_surface(surf, 0, 0)
    return s


def text(c, s, x, y, size, bold=False):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
    c.move_to(x, y); c.show_text(s)


def paste(c, surf, x, y, w=None, h=None, frame=True, bg=True):
    sw, sh = surf.get_width(), surf.get_height()
    w = w or sw; h = h or sh
    sc = min(w / sw, h / sh)
    if bg:
        c.set_source_rgb(*S.ss.kit.WALL if hasattr(S.ss, "kit") and hasattr(S.ss.kit, "WALL") else (0.90, 0.85, 0.75))
        c.rectangle(x, y, sw * sc, sh * sc); c.fill()
    c.save(); c.translate(x, y); c.scale(sc, sc); c.set_source_surface(surf, 0, 0); c.paint(); c.restore()
    if frame:
        c.set_source_rgb(*INK); c.set_line_width(1); c.rectangle(x, y, sw * sc, sh * sc); c.stroke()
    return sw * sc, sh * sc


def crop(surf, x, y, w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h))
    c = cairo.Context(s); c.set_source_surface(surf, -x, -y); c.paint()
    return s


def prop_box_in_frame(box, cam):
    cx, cy, z = cam
    x0, y0, x1, y1 = box
    f = lambda x, y: ((x - cx) * z + S.W / 2, (y - cy) * z + S.H / 2)
    a, b = f(x0, y0), f(x1, y1)
    return a[0], a[1], b[0], b[1]


POLISHED = ("Banner", "The two gifts")


def main(d):
    os.makedirs(d, exist_ok=True)
    lays = S.layers([cm[2] for cm in S.CAMS])
    frames = {i + 1: S.frame(i, lays[i], zones=False) for i in range(len(S.CAMS))}
    zoned = {i + 1: S.frame(i, lays[i], zones=True) for i in range(len(S.CAMS))}
    row_h, pad, Wd = 610, 24, 1500
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, Wd, 120 + row_h * len(PROPS) + 40)
    c = cairo.Context(out)
    c.set_source_rgb(*BG); c.paint()
    text(c, "SECRET SANTA v14  ·  CHRISTMAS PROPS SHEET v2", pad, 46, 26, True)
    text(c, "Each prop alone, its black silhouette, in the shot at full size (crop) and the whole shot at 270 px "
            "(red: the overlays). Nothing new is drawn: Happy Compliance's and Secret Santa's own pieces.", pad, 76, 13)
    text(c, "v2 after the props audit: the gifts get a top plane (as the counter's), a contact shadow, folded bows and a knot; "
            "the banner's flags turn with the string. No tree (it arrives in episode 6).", pad, 96, 13, True)
    for r, (name, fn, box, cam_i, what) in enumerate(PROPS):
        y = 120 + r * row_h
        c.set_source_rgb(0.82, 0.80, 0.76); c.rectangle(pad, y, Wd - 2 * pad, 1); c.fill()
        text(c, name.upper(), pad, y + 26, 17, True)
        text(c, what, pad, y + 46, 12.5)
        bw = box[2] - box[0]
        sc = min(560.0 / bw, 150.0 / (box[3] - box[1]))
        a = alone(fn, box, sc)
        w1, h1 = paste(c, a, pad, y + 62)
        paste(c, silhouette(a), pad, y + 62 + h1 + 14, bg=False)
        text(c, "alone", pad, y + 62 + h1 + 10, 10)
        text(c, "silhouette", pad, y + 62 + 2 * h1 + 24, 10)
        if name in POLISHED:
            S.POLISH[0] = False
            before = alone(fn, box, sc)
            S.POLISH[0] = True
            paste(c, before, pad, y + 62 + 2 * h1 + 34)
            text(c, "before (props sheet v1, as shipped)", pad, y + 62 + 3 * h1 + 46, 10)
        # in the shot, full size: a crop around the prop
        cam = S.CAMS[cam_i - 1][2]
        fx0, fy0, fx1, fy1 = prop_box_in_frame(box, cam)
        mx, my = 40, max(40, (220 - (fy1 - fy0)) / 2)          # the prop in the middle of the crop
        cx0, cy0 = max(0, fx0 - mx), max(0, fy0 - my)
        cw, ch = min(S.W - cx0, fx1 - fx0 + 2 * mx), min(S.H - cy0, fy1 - fy0 + 2 * my)
        cr = crop(frames[cam_i], cx0, cy0, cw, ch)
        x2 = pad + 600
        cw2, ch2 = paste(c, cr, x2, y + 62, w=440, h=430, bg=False)
        text(c, "in %s, full size (crop)" % S.CAMS[cam_i - 1][0], x2, y + 62 + ch2 + 14, 10.5)
        # the whole shot at 270 px, with the overlays
        x3 = Wd - pad - 243
        paste(c, zoned[cam_i], x3, y + 30, w=243, h=432, bg=False)
        text(c, "%s at 270 px" % S.CAMS[cam_i - 1][0], x3, y + 30 + 432 + 14, 10.5)
    out.write_to_png(os.path.join(d, "ss14_props_sheet_v2.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../secret-santa")
