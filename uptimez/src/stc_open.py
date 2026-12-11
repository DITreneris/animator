"""Saved to Cloud: the opening second, big (Tomas 10 Dec: "ACHOO to the camera"). The approved sneeze motion
(stc_motion) with the Cloud's pages blown out of it; z: the camera pushed in on the Cloud.
Usage: python3 stc_open.py OUT.png"""
import math
import sys
import cairo
import kit
import stc_loop as L
import stc_motion as MO
import stc_canon as sc

RAYS = [(-1.0, -0.55, 0.5), (-0.75, -1.0, -0.4), (-0.2, -1.25, 0.9), (0.45, -1.15, -0.2), (-1.15, 0.25, 0.3),
        (-0.7, 0.9, -0.7), (0.1, 1.15, 0.6), (0.8, 0.95, -0.3), (1.2, 0.35, 0.8)]      # none through the face or the page's path


def frame(k, f, z=1.0, page_shift=(0, 0, 0)):
    c = k.c
    c.set_source_rgb(*sc.SKY); c.paint()
    c.save(); c.translate(270, 470); c.scale(z, z); c.translate(-MO.CX, -MO.CY)
    if True:                                              # what it holds (before the sneeze: tucked behind it), blown out
        t = MO.ease(max(0, f) / 12.0)
        pts = [(MO.CX + dx * (90 + 330 * t), MO.CY + dy * (50 + 330 * t) + max(0, f - 12) * 7, r + f * 0.06) for dx, dy, r in RAYS]
        L.papers(k, pts, 0.75, alpha=0.95)
    MO.draw_cloud(k, f)
    c.save(); c.translate(page_shift[0], page_shift[1]); c.translate(MO.W / 2, MO.H * 0.47); c.rotate(page_shift[2]); c.translate(-MO.W / 2, -MO.H * 0.47)
    MO.draw_page(k, f)
    c.restore()
    c.restore()
    if 0 <= f < 9:
        kit.sfx(k, "ACHOO!", 172, 150, 84 if f < 2 else 76, rot=-0.10)
    elif -26 <= f < -16 or -12 <= f < -2:
        kit.sfx(k, "ah…", 120, 250 - (20 if f > -14 else 0), 44, rot=-0.08, fill=(1, 1, 1))


if __name__ == "__main__":
    from PIL import Image
    fs = (0, 2, 5, 8, 11, 16)
    for name, z in (("a", 1.0), ("b", 1.3)):
        for f in fs:
            s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
            frame(kit.Ctx(cairo.Context(s), 0), f, z); s.write_to_png("/tmp/stc/op_%s%02d.png" % (name, f))
    im = Image.new("RGB", (6 * 280, 980), "white")
    for j, name in enumerate("ab"):
        for i, f in enumerate(fs):
            im.paste(Image.open("/tmp/stc/op_%s%02d.png" % (name, f)).resize((270, 480)), (i * 280, j * 495))
    im.save(sys.argv[1])
