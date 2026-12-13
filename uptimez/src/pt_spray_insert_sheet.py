import sys, cairo
sys.path.insert(0, '/tmp/cw/uptimez/src')
import kit, canon_hands, pt_spray_insert as I
canon_hands.setup(edition="2026-12-10")
W = 8 * 270
out = cairo.ImageSurface(cairo.FORMAT_RGB24, W, 520 + 40); oc = cairo.Context(out); oc.set_source_rgb(1, 1, 1); oc.paint()
for p in range(8):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); k = kit.Ctx(cairo.Context(s), 0); I.insert(k, p)
    oc.save(); oc.translate(p * 270, 30); oc.scale(0.5, 0.5); oc.set_source_surface(s, 0, 0); oc.paint(); oc.restore()
    oc.set_source_rgb(0, 0, 0); oc.select_font_face("Sans"); oc.set_font_size(18); oc.move_to(p * 270 + 8, 22); oc.show_text(I.PHASES[p])
    if p == 3:
        s.write_to_png("/tmp/ptl/av/av_6_insert_jet.png")
out.write_to_png("/tmp/ptl/av/av_6_insert_phases.png")
