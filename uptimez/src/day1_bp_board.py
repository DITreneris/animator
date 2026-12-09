"""Day One v4 in the Blueprint office: the whole middle as a board of stills on the new room (no render).
Each v3 shot at its middle moment; the camera carried over about Don (v3's world -> room), except where the
machine's move to the right changes who stands where (OVERRIDE). Bubbles and cards are not drawn yet.
python3 day1_bp_board.py out.png"""
import sys
import cairo
import kit
import day1_anim_v4 as film
import day1_bp_room as r
import day1_bp_sheets as bps
from charsheets import corp, wrap

OVERRIDE = {5.6: (415, 360, 2.5), 7.6: (415, 360, 2.5),   # Don and DON 2.0: both heads (v3's frame aimed at a robot further right)
            16.8: (467, 360, 2.9),                         # "Perfect.": DON 2.0
            17.8: (700, 330, 2.9),                         # Pam at her desk (v3's x 730 is now the coffee corner)
            20.2: (560, 375, 2.4)}                         # 17:00: Sofía at the machine, DON 2.0 beside her


def room_cam(cam):
    cx, cy, z = cam
    x, y = r.about_don(cx, cy)
    return (x, y, z / r.SC["DON"])


def shots():
    out = [("0:00 the gag (opening)", None, 4.0, 0), ("0:00.8 contact", "gag", 4.0, film.mt.HIT - 1)]
    for t0, t1, cam, bub, ding in film.SHOTS:
        if t1 <= 3.0 or t0 >= 23.6:
            continue
        keep = [(a, b) for a, b in film.KEEP if a < t1 and b > t0]
        if not keep:
            continue
        a, b = max(keep[0][0], t0), min(keep[-1][1], t1)
        t = (a + b) / 2
        c = cam(t) if callable(cam) else cam
        rc = OVERRIDE.get(t0, room_cam(c))
        words = " / ".join(x[2].replace("\n", " ") for x in bub) or ("DING" if ding else "")
        out.append(("%.1f %s" % (t0, words), rc, t, None))
    return out


def main(path):
    r.setup_gag()
    gx, gy = bps.G(film.mt.CAM[0], film.mt.CAM[1])
    gagcam = (gx, gy, film.mt.CAM[2] / r.SC["SOFIA"])
    items = shots()
    cams = [gagcam if c in (None, "gag") else c for _, c, _, _ in items]
    lays = bps.layers(540, 960, cams)
    cols, tw = 6, 200
    th = int(tw * 960 / 540)
    rows = (len(items) + cols - 1) // cols
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * (tw + 12) + 12, rows * (th + 34) + 90)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · the middle on the Blueprint office (board, no bubbles yet)", 12, 34, 22, kit.INK, True)
    wrap(c, "v3's shots at their middle moment, heights from the v4 sheet, depth scale, no partition. The 17:00 "
            "shots follow the machine to the right.", 12, 60, 13, cols * (tw + 12))
    for i, ((lbl, cam, t, gf), lay, rc) in enumerate(zip(items, lays, cams)):
        f = r.frame(540, 960, rc, lay, t, gag_f=gf)
        x = 12 + (i % cols) * (tw + 12); y = 90 + (i // cols) * (th + 34)
        c.save(); c.translate(x, y + 18); c.scale(tw / 540, tw / 540); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(11); c.move_to(x, y + 12)
        c.show_text("%d · %s" % (i + 1, lbl[:34]))
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    print(main(sys.argv[1]))
