"""Don's official portrait for the building's landing (15 Dec, set gag G5): the canon's Don (acts_ob.don) cut to head
and shoulders on a dark studio ground. Kept as a separate script so bld_rooms never imports a rig.

  python3 bld_portrait.py   -> ../series/bld_asset_don_portrait.png (300 x 400)
"""
import os

import cairo

import kit
import acts_ob


def main():
    big = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(big)
    acts_ob.don(kit.Ctx(c, 0), 270, 900, 1.6)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 400)
    c = cairo.Context(out)
    g = cairo.RadialGradient(150, 150, 20, 150, 200, 260)
    g.add_color_stop_rgb(0, 0.36, 0.40, 0.52); g.add_color_stop_rgb(1, 0.16, 0.18, 0.26)
    c.set_source(g); c.paint()
    c.save(); c.translate(150 - 270 * 1.1, 46 - 320 * 1.1); c.scale(1.1, 1.1)
    c.set_source_surface(big, 0, 0); c.paint(); c.restore()
    out.write_to_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series",
                                  "bld_asset_don_portrait.png"))


if __name__ == "__main__":
    main()
