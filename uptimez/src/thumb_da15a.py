"""Covers for 15a "The Double Agent" (1080x1920), three versions, each one emotion / one conflict / one object / one
headline (docs/rules-covers.md par. 0-2; lessons 45-48). Drawn with the film's own shots (da_split's casts on the front
desk set) under a cover camera: no film frame is cropped.
  A  SPY ON ME.    Don beams, the gold PAM mug on his palm; Pam gasps, her own blue mug falling.
  B  YOUR RULE.    Don shouts over his own tape line; Mom, hands on hips, does not move.
  C  PAM! COFFEE.  Don by the throne tips his empty cup: one drop.
Usage: python3 thumb_da15a.py outdir   (writes da_15a_cover_A/B/C.png and da_15a_cover_checks.png)"""
import os
import sys
import cairo
import kit
import da_split as D

dl = D.dl
INK = (0.13, 0.11, 0.10)
GOLD = (0.98, 0.80, 0.22)


def headline(c, txt, y, size=150, col=(1, 1, 1)):
    """the series' joke-cover title (thumb_ss3.headline): Lilita One, a fat ink outline, a soft drop."""
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 960:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2
    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def backdrop(k, clips, throne):
    """the front desk's wall, floor and tape line with nothing on the wall (rules-covers 1.6: a plain lit wall behind
    the title; the set's counter, monitor, glass and signs left out for the cover only), the throne's back if asked."""
    import ps_set as pss
    from da_layouts import ds
    c = k.c
    F = dl.F
    c.set_source_rgb(*kit.WALL); c.rectangle(-2000, -2000, 5000, 2000 + F); c.fill()
    lg = cairo.RadialGradient(600, F - 150, 40, 600, F - 150, 420)   # a pool of light on the wall behind the faces
    lg.add_color_stop_rgba(0, 1, 1, 0.92, 0.30); lg.add_color_stop_rgba(1, 1, 1, 0.92, 0.0)
    c.set_source(lg); c.rectangle(-2000, -2000, 5000, 2000 + F); c.fill()
    c.set_source_rgb(0.72, 0.63, 0.50); c.rectangle(-2000, F, 5000, 3000); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(-2000, F); c.line_to(3000, F); c.stroke()

    def at(y):                                                     # the tape line (da_set._floor_on's own run)
        return pss.LINE_X + 34 * (y - F) / 160, 8.5 + 11.5 * (y - F) / 160
    (ca, ha), (cb_, hb) = at(F), at(1600)
    c.new_path(); c.move_to(ca - ha, F); c.line_to(ca + ha, F); c.line_to(cb_ + hb, 1600); c.line_to(cb_ - hb, 1600)
    c.close_path(); c.set_source_rgb(*pss.TAPE); c.fill_preserve(); c.set_source_rgb(0.30, 0.22, 0.02); c.set_line_width(2.4)
    c.stroke()
    if throne:
        pss.throne_back(k, dl.TX, F, dl.TS, card=False)
    if clips:
        dl.clips_on_floor(k, clips)


def stage(cast, cam, title, sid, clips=20, tag=True, ty=400, tcol=(1, 1, 1), plain_top=None, throne=False):
    """one cover: the wall, floor and the cast under `cam` (x, y, zoom at the film's 540x960), then the headline."""
    import da_hand_gate as g
    import da_cups as cu
    from da_layouts import ds
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    dl.ELBOW_OUT[0] = sid[:2] in ("2.", "3.")
    cu.LABEL[0] = "PAM"
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard(), g.paused():
            c.save()
            dl.sbv.view(c, *cam)
            backdrop(k, clips, throne)
            cast(k)
            c.restore()
    finally:
        cu.LABEL[0] = None
    c.identity_matrix()
    if plain_top:                                                  # plain lit wall behind the title: the set's own wall
        y0, h = plain_top
        strip = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 4)
        sc = cairo.Context(strip); sc.set_source_surface(surf, 0, -y0); sc.paint()
        c.save(); c.rectangle(0, 0, 1080, y0); c.clip()
        c.scale(1, y0 / 4.0); c.set_source_surface(strip, 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint()
        c.restore()
    g_ = cairo.LinearGradient(0, 0, 0, 1920)                       # a soft vignette: the feed's own bars sit on it
    g_.add_color_stop_rgba(0, 0, 0, 0, 0.10); g_.add_color_stop_rgba(0.2, 0, 0, 0, 0.0)
    g_.add_color_stop_rgba(0.8, 0, 0, 0, 0.0); g_.add_color_stop_rgba(1, 0, 0, 0, 0.22)
    c.set_source(g_); c.paint()
    headline(c, title, ty, col=tcol)
    return surf


COVERS = {
    "A": dict(fn="s24_cast", t=1.47, sid="2.4", cam=(601, 742, 2.6), title="SPY ON ME.", tcol=GOLD, clips=0),
    "B": dict(fn="s34_cast", t=1.00, sid="3.4", cam=(591, 680, 2.15), title="YOUR RULE.", clips=0),
    "C": dict(fn="s31n_cast", t=0.75, sid="3.1", cam=(505, 732, 2.6), title="PAM! COFFEE.", clips=0),
}


def cover(key, **over):
    spec = dict(COVERS[key], **over)
    cast = getattr(D, spec["fn"])(spec["t"])
    return stage(cast, spec["cam"], spec["title"], spec["sid"], clips=spec["clips"], tcol=spec.get("tcol", (1, 1, 1)),
                 plain_top=spec.get("plain_top"), ty=spec.get("ty", 400), throne=spec.get("throne", False))


def checks(paths, out):
    """the checks sheet: each cover at full size (scaled), 120x213 (the feed) and the 1080x1440 grid crop."""
    from PIL import Image, ImageDraw
    W, H = 405, 720
    S = Image.new("RGB", (len(paths) * (W + 150 + 300 + 40), H + 40), "white")
    d = ImageDraw.Draw(S)
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGB")
        x = i * (W + 150 + 300 + 40) + 10
        S.paste(im.resize((W, H)), (x, 30)); d.text((x, 8), os.path.basename(p) + "  %dx%d" % im.size, fill=(0, 0, 0))
        S.paste(im.resize((120, 213)), (x + W + 15, 30)); d.text((x + W + 15, 250), "120x213", fill=(0, 0, 0))
        g = im.crop((0, 240, 1080, 1680)).resize((300, 400))
        S.paste(g, (x + W + 150, 30)); d.text((x + W + 150, 436), "grid crop 1080x1440", fill=(0, 0, 0))
    S.save(out)


def main(out):
    D._setup()
    paths = []
    for key in "ABC":
        p = os.path.join(out, "da_15a_cover_%s.png" % key)
        cover(key).write_to_png(p); paths.append(p)
    checks(paths, os.path.join(out, "da_15a_cover_checks.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-double-agent"))
