"""Word of Mouth, beat 0: Vale's podcast sting (F6), one still at 1080x1920.  -> board/wom_v1_s0_sting.jpg"""
import os, sys, math
import cv2, numpy as np, cairo
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "..", "..", "..", "src"))
import wom_board_v1 as B
import bld_dentist as D

W, HH = 1080, 1920


def surface_of(img):
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    return bgra, cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_RGB24, img.shape[1], img.shape[0])


def text(c, s, x, y, size, col, bold=True):
    c.select_font_face("DejaVu Sans", 0, 1 if bold else 0); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - e.width / 2 - e.x_bearing, y); c.set_source_rgb(*col); c.show_text(s)
    return e


def sting(target_sign):
    img = np.zeros((HH, W, 3), np.uint8)
    bgra, s = surface_of(img); c = cairo.Context(s)
    c.set_source_rgb(0.16, 0.13, 0.20); c.paint()                                  # the studio wall, deep plum
    for yy in range(140, 1480, 70):                                                  # acoustic foam, staggered
        for xx in range(-35 if (yy // 70) % 2 else 0, W, 70):
            c.rectangle(xx + 4, yy + 4, 62, 62); c.set_source_rgb(0.20, 0.17, 0.25); c.fill()
    c.rectangle(0, 1480, W, HH - 1480); c.set_source_rgb(0.33, 0.24, 0.18); c.fill()   # the desk
    c.rectangle(0, 1480, W, 14); c.set_source_rgb(0.12, 0.09, 0.08); c.fill()
    # the neon title, two lines, in the band under the platforms' top bar
    for i, line in enumerate(("WORD", "OF MOUTH")):
        for glow, a in ((22, 0.10), (12, 0.18), (0, 1.0)):
            c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(118 if i == 0 else 92)
            e = c.text_extents(line); x = W / 2 - e.width / 2 - e.x_bearing; y = 330 + i * 120
            c.move_to(x, y); c.text_path(line)
            c.set_source_rgba(1.0, 0.45, 0.62, a); c.set_line_width(glow + 3 if glow else 3)
            c.stroke_preserve() if glow else c.stroke_preserve()
            if not glow:
                c.set_source_rgb(1.0, 0.86, 0.92); c.fill()
            else:
                c.new_path()
    # ON AIR
    c.rectangle(560, 520, 220, 80); c.set_source_rgb(0.85, 0.12, 0.15); c.fill_preserve()
    c.set_source_rgb(0.1, 0.05, 0.05); c.set_line_width(5); c.stroke()
    text(c, "ON AIR", 670, 578, 46, (1, 0.95, 0.9))
    s.flush(); img = cv2.cvtColor(bgra, cv2.COLOR_BGRA2BGR)
    # Vale with his microphone (bodies_v2 cell 8), from the waist up behind the desk
    B.paste(img, B.cell(B.VALE, 2, 4, 7), 330, 1500, h=800)
    # the sponsor card, on the right, readable at 270 px
    bgra, s = surface_of(img); c = cairo.Context(s)
    c.rectangle(560, 760, 370, 330); c.set_source_rgb(0.98, 0.96, 0.90); c.fill_preserve()
    c.set_source_rgb(0.1, 0.08, 0.08); c.set_line_width(6); c.stroke()
    text(c, "Today's sponsor:", 745, 830, 34, (0.25, 0.2, 0.2))
    c.save(); sw, sh = target_sign.get_width(), target_sign.get_height(); k = 320 / sw
    c.translate(585, 880); c.scale(k, k); c.set_source_surface(target_sign, 0, 0); c.paint(); c.restore()
    s.flush()
    return cv2.cvtColor(bgra, cv2.COLOR_BGRA2BGR)


if __name__ == "__main__":
    out = sting(D.sign_img())
    cv2.imwrite(os.path.join(H, "board", "wom_v1_s0_sting.jpg"), out, [cv2.IMWRITE_JPEG_QUALITY, 90])
