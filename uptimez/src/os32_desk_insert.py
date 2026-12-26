"""One Star v32, 6.3i (grill 22 Dec 06:31, "A: an insert of the desk top"): Pam's hand turns her phone face down on her
desk. The work frame for Gemini (OS-P4): the desk top seen from above (the inserts' wood, as os32_printout.plan_a6), her
phone lying screen up, her purple cardigan sleeve in from the top edge with a guide hand over it. Gemini paints the hand
(LIB Pam D16: hands flat on a table); the phone face down is ours (os32_gemini_batch2.phone, face=False) at stage 6.

  python3 os32_desk_insert.py  ->  customer-success/gemini32/batch2/OS-P4_work.png, OS-P4_prompt_short.txt
"""
import math
import os
import cairo
import kit

import os32_gemini_batch2 as B

OUT = B.OUT
HI = 2
PURPLE = (0.40, 0.27, 0.58)
SKIN = (0.98, 0.84, 0.66)
WOOD = (0.62, 0.54, 0.44)


def work(path=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * HI, 960 * HI)
    c = cairo.Context(s); c.scale(HI, HI)
    c.set_source_rgb(*WOOD); c.paint()
    c.set_source_rgba(0.45, 0.37, 0.28, 0.35); c.set_line_width(2)
    for i in range(14):                                   # the grain
        y = 40 + i * 68
        c.move_to(0, y); c.curve_to(180, y + 10, 360, y - 12, 540, y + 6); c.stroke()
    B.phone(c, 285, 600, 0.12, h=330, face=True)          # her phone, screen up (the update on it)
    c.save(); c.translate(285, 600); c.rotate(0.12)
    c.set_source_rgb(0.25, 0.27, 0.33)
    for j, w in enumerate((110, 90, 120)):
        c.rectangle(-60, -60 + j * 34, w, 12); c.fill()
    c.set_source_rgb(1.0, 0.75, 0.0); c.arc(-40, 70, 16, 0, 2 * math.pi); c.fill()
    kit.text(kit.Ctx(c, 0), "1/5", 10, 72, 30, kit.INK, bold=True)
    c.restore()
    c.new_path()                                          # her sleeve in from the top edge
    c.move_to(150, -10); c.line_to(300, -10); c.line_to(330, 330); c.line_to(220, 350); c.close_path()
    c.set_source_rgb(*PURPLE); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(3); c.stroke()
    c.save(); c.translate(282, 420); c.rotate(0.12)       # a guide hand: flat, on the phone's upper half
    c.new_path(); c.arc(0, 0, 62, 0, 2 * math.pi); c.set_source_rgb(*SKIN); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(3); c.stroke()
    c.restore()
    path = path or os.path.join(OUT, "OS-P4_work.png")
    s.write_to_png(path)
    open(os.path.join(OUT, "OS-P4_prompt_short.txt"), "w").write(
        "Edit this cartoon image: a wooden desk top seen from above, a phone lying on it and a woman's purple cardigan "
        "sleeve coming in from the top edge. Replace the round pink shape at the end of the sleeve with her hand: an "
        "open, flat hand lying on the upper half of the phone, palm down, the four fingers together pointing down the "
        "phone, the thumb at its side, as if she is about to turn the phone face down. Slim practical fingers, short "
        "unpainted nails. Keep the sleeve, the phone, its screen, the desk and the framing exactly as they are. Flat "
        "paper cut-out style, thick dark-brown outlines, no shading. No text.\n")
    return path


if __name__ == "__main__":
    print(work())
