"""Cover v3 for "The Onboarding": v2 C (WELCOME ABOARD.) byte for byte, the title in yellow.

Tomas, 16 Dec: "tas pats su onboarding virseliu" after The Best Candidate v4 (lesson 299: the channel's covers run
warm, a yellow title). Only `thumb_ob_v2.headline` is swapped for the call; the picture, the faces and the camera are
v2 C's. The yellow and its gradient are thumb_bc_v4's (YELLOW, headline_gold_red), written out here instead of
imported: ob_anim patches shared modules on import (lesson 283) and must not share a process with another film's.

Usage: python3 thumb_ob_v3.py OUTDIR
"""
import os
import sys
import cairo
import thumb_ob_v2 as T2

INK = T2.INK
YELLOW = ((1.00, 0.94, 0.40), (1.00, 0.85, 0.10), (0.97, 0.70, 0.04))    # thumb_bc_v4.YELLOW


def headline_yellow(c, txt, y, size=150, col=None):
    """thumb_ob_v2.headline (same fit, place, outline and drop), the fill a yellow gradient with a light top edge."""
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 800:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2 - e.x_bearing
    top, bot = y + e.y_bearing, y + e.y_bearing + e.height
    c.move_to(x + 9, y + 11); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.30); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
    g = cairo.LinearGradient(0, top, 0, bot)
    g.add_color_stop_rgb(0.0, *YELLOW[0]); g.add_color_stop_rgb(0.45, *YELLOW[1]); g.add_color_stop_rgb(1.0, *YELLOW[2])
    c.set_source(g); c.fill()
    c.save(); c.move_to(x, y); c.text_path(txt); c.clip()
    c.set_source_rgba(1, 0.97, 0.85, 0.55); c.rectangle(x - 10, top - 4, e.x_advance + 20, e.height * 0.16); c.fill()
    c.restore()


def cover():
    old = T2.headline
    T2.headline = headline_yellow
    try:
        return T2.cover("C")
    finally:
        T2.headline = old


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    T2.cover("C").write_to_png(os.path.join(out, "_reproduce_v2_C.png"))
    p = os.path.join(out, "ob_cover_v3.png")
    cover().write_to_png(p); print("wrote", p)
    im = Image.open(p).convert("RGB")
    old = Image.open("../the-onboarding/ob_cover_v2_C.png").convert("RGB")
    sh = Image.new("RGB", (360 + 20 + 360 + 20 + 420, 700), "white"); d = ImageDraw.Draw(sh)
    sh.paste(im.resize((360, 640), Image.LANCZOS), (0, 0)); d.text((4, 650), "v3 full size (shown 1/3)", fill="black")
    sh.paste(im.crop((0, 240, 1080, 1680)).resize((360, 480), Image.LANCZOS), (380, 0))
    d.text((384, 490), "grid crop 1080x1440", fill="black")
    sh.paste(old.resize((120, 213), Image.LANCZOS), (760, 0)); d.text((760, 216), "v2 C 120 px", fill="black")
    sh.paste(im.resize((120, 213), Image.LANCZOS), (900, 0)); d.text((900, 216), "v3 120 px", fill="black")
    sh.paste(im.resize((270, 480), Image.LANCZOS), (760, 240)); d.text((1034, 250), "270 px", fill="black")
    sh.save(os.path.join(out, "ob_cover_v3_checks.png")); print("wrote checks")
