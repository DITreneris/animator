"""Saved to Cloud: Don's horns, a prop (Tomas 10 Dec: a prop sheet, not two triangles). A costume headband: a thin
dark band over the dome, two horns on it with a cuff each. Units: the head's (radius 50, centre 0,0). Light from the
left (the canon room): the right side of each horn a step darker, a thin light edge on the left.
Variants for the pick: A curved (a real costume horn), B straight (the doodle's own outline, with volume), C small.
Usage: python3 stc_horns.py OUT.png"""
import math
import sys
import cairo
import stc_loop                                         # first: its hands set-up
import kit
from kit import INK
import stc_canon as sc

RED = sc.RED
RED_D = (0.62, 0.12, 0.12)
RED_L = (0.96, 0.46, 0.40)
BAND = (0.16, 0.15, 0.17)
SHAPES = {  # base inner, base outer, tip, control points (inner edge 2, outer edge 2), for the right horn
    "A": ((15, -48), (39, -34), (60, -102), ((14, -76), (34, -100)), ((64, -74), (52, -48))),
    "B": ((20, -50), (44, -36), (65, -106), ((34, -70), (50, -90)), ((60, -84), (52, -58))),
    "C": ((19, -48), (37, -38), (50, -84), ((18, -66), (34, -82)), ((52, -66), (45, -48))),
}


def _horn(c, sx, v):
    b1, b2, tip, (i1, i2), (o1, o2) = SHAPES[v]
    m = lambda p: (sx * p[0], p[1])
    c.new_path(); c.move_to(*m(b1)); c.curve_to(*m(i1), *m(i2), *m(tip)); c.curve_to(*m(o1), *m(o2), *m(b2)); c.close_path()


SHAPES["D"] = ((18.2, -46.8), (33.8, -37.2), (38, -73), ((27, -57), (37.5, -64)), ((44.5, -63), (48.2, -46)))
RED2 = (0.74, 0.15, 0.14)                                   # v2 (review 10 Dec): a quieter red, one light zone, one shadow
RED2_D = (0.50, 0.09, 0.10)
SHADE_DX = {-1: 2.6, 1: 6.0}                                # v3: the horn nearer the window is lit almost whole


def horns(k, head, s, v="D", band=True):
    """A devil's horn, not an ear: a base on the band, growing up and out, the tip turning in; short (about 22 % of
    the head's height); no inner lines. v3 (the second review, 10 Dec, minor polish, the last pass): the outer bulge
    10 % less and the tips sharper; the bases 13 % narrower, same height; the shadow not mirrored (light from the
    left: the left horn lit almost whole, the right one half in shadow); the band stands off the head's outline and
    crosses in front of the horns' bases, so it is a thing he put on."""
    c = k.c
    c.save(); c.translate(*head); c.scale(s, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if band:                                               # the band first: the horns stand ON it
        c.new_path(); c.arc(0, 0, 54.6, math.radians(-163), math.radians(-17))
        c.set_source_rgb(*INK); c.set_line_width(4.4); c.stroke_preserve()
        c.set_source_rgb(0.34, 0.33, 0.37); c.set_line_width(2.2); c.stroke()
    b1, b2 = SHAPES[v][0], SHAPES[v][1]
    for sx in (-1, 1):
        c.save(); c.translate(sx * 2.9, -4.6)              # out along the head's radius, onto the band (v4: "lankelis
        _horn(c, sx, v)                                    # sau, ragai sau": they were left on the skull)
        c.set_source_rgb(*RED2_D); c.fill_preserve()
        c.save(); c.clip()
        c.translate(-SHADE_DX[sx], 0.8); _horn(c, sx, v)
        c.set_source_rgb(*RED2); c.fill()
        c.restore()
        _horn(c, sx, v); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
        if band:                                           # the mount: a dark cuff round the base, part of the band
            c.new_path(); c.move_to(sx * (b1[0] - 0.8), b1[1] - 0.6); c.line_to(sx * (b2[0] + 0.8), b2[1] + 0.6)
            c.set_source_rgb(*INK); c.set_line_width(6.6); c.stroke_preserve()
            c.set_source_rgb(0.34, 0.33, 0.37); c.set_line_width(4.0); c.stroke()
        c.restore()
    c.restore()


def test(out):
    """One horn design, judged by its silhouette first: black bust, colour bust, then the film's own shots."""
    import stc_loop as L
    import stc_board6 as B6
    import canon_hands, hands_lr
    from PIL import Image
    import numpy as np

    def bust(sil):
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 400, 420)
        c = cairo.Context(s_); k = kit.Ctx(c, 0)
        hands_lr.frame(cut=True); hands_lr.figure()
        with canon_hands.people():
            o = L.dv.don(k, 200, 760, 1.7, "stand", "neutral", look=(0, 0.1))
        horns(k, o["head"], 1.7)
        a = np.frombuffer(s_.get_data(), np.uint8).reshape(420, 400, 4).copy()
        al = a[:, :, 3:4].astype(float) / 255
        rgb = (np.zeros((420, 400, 3)) if sil else a[:, :, 2::-1].astype(float)) * 1.0
        if not sil:
            rgb = rgb + 255 * (1 - al)                       # premultiplied over white
        else:
            rgb = 255 * (1 - (al > 0.5))
        return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8).repeat(1, axis=2) if not sil else np.repeat(rgb.astype(np.uint8), 3, axis=2))

    def shot(fn, w, sil=False):
        s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
        c = cairo.Context(s_); c.set_source_rgb(1, 1, 1); c.paint()
        hands_lr.frame(cut=True); fn(kit.Ctx(c, 0))
        s_.write_to_png("/tmp/stc/_h.png")
        return Image.open("/tmp/stc/_h.png").convert("RGB").resize((w, w * 16 // 9), Image.LANCZOS)
    im = Image.new("RGB", (1560, 520), (247, 245, 240))
    im.paste(bust(True), (20, 50)); im.paste(bust(False), (440, 50))
    im.paste(shot(lambda k: B6.office(k, 0, True, "Nice. Shared."), 270), (860, 20))
    im.paste(shot(lambda k: B6.office(k, 0, True), 146), (1150, 20))
    im.paste(shot(lambda k: B6.question(k, True), 146), (1316, 20))
    im.save(out)


def sheet(out):
    import stc_loop as L
    import stc_board6 as B6
    import canon_hands, hands_lr
    W, H = 1500, 1640
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); c.set_source_rgb(0.97, 0.96, 0.94); c.paint()
    k = kit.Ctx(c, 0)

    def label(t, x, y, size=20, bold=False):
        c.set_source_rgb(0.1, 0.1, 0.1); c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size)
        c.move_to(x, y); c.show_text(t)
    label("UptimeZ prop: DON'S HORNS (Saved to Cloud) · v1 for the pick", 30, 44, 26, True)
    label("A costume headband: he takes it from his desk. Same red as Pam's doodle. Light from the left.", 30, 74, 17)
    c.save(); c.translate(150, 250); c.scale(0.9, 0.9); sc.doodle(k, 0, 0, 0.9); c.restore()
    label("Pam's doodle (the source)", 60, 420, 16)
    names = {"A": "A  curved (a real costume horn)", "B": "B  straight (the doodle's outline)", "C": "C  small"}
    for i, v in enumerate("ABC"):
        x = 520 + i * 340
        label(names[v], x - 130, 120, 18, True)
        horns(k, (x, 345), 1.8, v)                         # the thing alone, on its band
        c.set_source_rgba(0, 0, 0, 0.10); c.save(); c.translate(x, 352); c.scale(105, 8); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
        hands_lr.frame(cut=True); hands_lr.figure()        # on him: the bust at the film's size
        c.save(); c.rectangle(x - 150, 400, 300, 390); c.clip()
        with canon_hands.people():
            o = L.dv.don(k, x, 1100, 1.7, "stand", "neutral", look=(0, 0.1), chin=1)
        horns(k, o["head"], 1.7, v)
        c.restore()
        for j, fn in enumerate((lambda kk, v=v: B6.office(kk, 0, v), lambda kk, v=v: B6.question(kk, v))):   # in the shots, 270 px
            tx, ty = x - 135 + 0, 800 + j * 0
            sx_ = (x - 150) + j * 0
        for j in range(2):
            px, py = x - 150 + j * 152, 830
            c.save(); c.translate(px, py); c.rectangle(0, 0, 146, 260); c.clip(); c.scale(146 / 540.0, 146 / 540.0)
            hands_lr.frame(cut=True)
            (B6.office(kit.Ctx(c, 0), 0, v) if j == 0 else B6.question(kit.Ctx(c, 0), v))
            c.restore()
        c.save(); c.translate(x - 135, 1130); c.rectangle(0, 0, 270, 480); c.clip(); c.scale(0.5, 0.5)
        hands_lr.frame(cut=True); B6.office(kit.Ctx(c, 0), 0, v, "Nice. Shared."); c.restore()
    label("the thing", 330, 300, 16); label("on Don (film size ×1.3)", 30, 620, 16)
    label("in the shots, 146 px", 30, 960, 16); label("in the shot, 270 px", 30, 1370, 16)
    surf.write_to_png(out)


if __name__ == "__main__":
    test(sys.argv[1])
