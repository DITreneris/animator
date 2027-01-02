"""Order 61: the bar of DOWNTIME, alone on magenta (Vote for Her, the shot where Zoe pours; Tomas, 30 Dec 20:03: variant A, "dar sustiprinsim su gemini").
Its canvas is 1920x1080; in the film it lies at scale .5625, the counter's back edge at y 1352.   python3 frame_61_downtime_bar.py <out.png>"""
import sys, cairo, numpy as np, cv2
INK = (.13, .09, .10); WOOD = (.925, .585, .27); LITE = (.97, .68, .37); EDGE = (.72, .42, .18); TEAL = (.19, .43, .43); DARK = (.13, .33, .34); BROWN = (.27, .19, .18); BRASS = (.84, .64, .22)
def bar():
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(sf); c.set_source_rgb(1, 0, 1); c.paint(); c.set_line_join(1); c.set_line_cap(1)
    def fs(col, w=14): c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()
    def el(x, y, rx, ry): c.save(); c.new_sub_path(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    def box(x, y, w, h, col, lw=14): c.rectangle(x, y, w, h); fs(col, lw)
    # the front: planks between two posts, a kick board, a brass rail for the feet
    box(-30, 470, 1980, 480, TEAL)
    for x in range(-30, 1950, 110): c.move_to(x, 480); c.line_to(x, 940); c.set_source_rgb(*DARK); c.set_line_width(9); c.stroke()
    for x in (150, 905, 1660): box(x, 470, 110, 480, EDGE); box(x + 27, 515, 56, 390, WOOD, 8)
    box(-30, 940, 1980, 180, BROWN)
    for x in (320, 960, 1600): box(x - 18, 850, 36, 76, BRASS, 9)
    box(-30, 822, 1980, 36, BRASS, 11); c.rectangle(-30, 830, 1980, 8); c.set_source_rgb(.97, .84, .48); c.fill()
    # the counter: its top seen a little from above, then its thick front edge
    box(-30, 312, 1980, 92, WOOD); box(-30, 404, 1980, 70, EDGE); c.rectangle(-30, 326, 1980, 12); c.set_source_rgb(*LITE); c.fill()
    for x, w in ((90, 240), (520, 150), (1130, 260), (1500, 120)): c.move_to(x, 380); c.line_to(x + w, 380); c.set_source_rgb(.85, .51, .22); c.set_line_width(7); c.stroke()
    # bagels on a stand: between her and him
    x = 752; el(x, 368, 62, 15); fs((.95, .93, .90), 11); box(x - 13, 268, 26, 96, (.95, .93, .90), 11)
    for bx, by in ((x - 66, 214), (x + 66, 214), (x, 212), (x - 32, 158), (x + 34, 158)):
        el(bx, by, 54, 36); fs((.83, .55, .25), 11); el(bx, by - 6, 15, 8); fs((.50, .29, .13), 7)
        for u, v in ((-34, -8), (-22, 14), (24, 16), (36, -4), (2, -26)): el(bx + u, by + v, 4, 3); c.set_source_rgb(.98, .90, .70); c.fill()
    el(x, 256, 146, 22); fs((.95, .93, .90), 12)
    # clean cups and the sugar: at his other side
    for i in range(3):
        y = 334 - i * 62; c.arc(1590 + 68, y + 4, 21, -1.45, 1.45); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(.97, .96, .94); c.set_line_width(7); c.stroke()
        c.move_to(1590 - 70, y - 34); c.curve_to(1590 - 68, y + 20, 1590 - 48, y + 40, 1590 - 36, y + 42); c.line_to(1590 + 36, y + 42); c.curve_to(1590 + 48, y + 40, 1590 + 68, y + 20, 1590 + 70, y - 34); c.close_path(); fs((.97, .96, .94), 11)
    el(1590, 176, 70, 14); fs((.83, .82, .81), 11)
    a = np.ndarray((1080, 1920, 4), np.uint8, sf.get_data())[:, :, :3].copy(); return a
if __name__ == "__main__": cv2.imwrite(sys.argv[1], bar())
