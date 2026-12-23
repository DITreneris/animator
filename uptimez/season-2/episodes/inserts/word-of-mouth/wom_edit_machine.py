"""Prop: Mr. Vale's editing table (Tomas, 23 Dec 17:35: "we need a prop, an editing machine"). Two reels, the strip between them with the ad's frames, a jog wheel under his hand, a play lever and a red CUT button. Second-hand: one corner is taped.
    draw(img, run, jog, play) paints it on the 1080x1920 room, behind his hand; run: turns of the reels, jog: turn of the wheel, play: lamp and lever.   python3 wom_edit_machine.py -> board/edit_machine.png (clear ground)"""
import os, sys, math, cairo, numpy as np
INK = (.12, .07, .06); CREAM, CREAM2, PANEL, BRASS, TEAL = (.91, .86, .74), (.76, .69, .55), (.20, .17, .20), (.83, .63, .27), (.05, .55, .55); BLUE, RED = (.14, .32, .72), (.84, .16, .17)


def _path(c, P):
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path()


def _fs(c, col, w=5):
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()


def _ell(c, x, y, a, b, col, w=5):
    c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); _fs(c, col, w) if w else (c.set_source_rgb(*col), c.fill())


def _reel(c, x, y, r, ang, full):
    """an upright reel: the film wound to `full` of the radius, three holes, a brass hub."""
    _ell(c, x, y, r, r, (.66, .67, .70)); _ell(c, x, y, r * full, r * full, (.30, .18, .14), 4)
    for i in range(3):
        a = ang + i * 2.0944; _ell(c, x + math.cos(a) * r * .52, y + math.sin(a) * r * .52, r * .20, r * .20, (.80, .81, .84), 4)
    _ell(c, x, y, r * .20, r * .20, BRASS, 4); c.move_to(x, y); c.line_to(x + math.cos(ang) * r * .14, y + math.sin(ang) * r * .14); c.set_line_width(4); c.stroke()


def paint(c, run=0., jog=0., play=False):
    c.set_line_join(1); c.set_line_cap(1); a = run * 2 * math.pi
    c.move_to(796, 1400); c.line_to(796, 1190); c.curve_to(796, 1080, 868, 1010, 862, 900); c.curve_to(858, 830, 846, 780, 846, 712); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()               # its cable goes up to the screen
    for x in (712, 880):                                                                                                                                                     # arms of the reels
        _path(c, [(x - 13, 1262), (x + 13, 1262), (x + 17, 1400), (x - 17, 1400)]); _fs(c, CREAM2)
    c.set_source_rgb(.30, .18, .14); c.set_line_width(9); c.move_to(712 - 66, 1262); c.line_to(690, 1372); c.line_to(902, 1372); c.line_to(880 + 50, 1262); c.stroke()
    _reel(c, 712, 1250, 78, a, .80); _reel(c, 880, 1250, 78, a * 1.15 + .6, .60)
    _path(c, [(640, 1384), (944, 1384), (962, 1446), (622, 1446)]); _fs(c, CREAM)                                                                                               # the raised back
    c.rectangle(664, 1354, 264, 40); _fs(c, (.16, .11, .10), 5)                                                                                                                # the strip in the gate: his clip, frame by frame
    s = (run * 260) % 44; c.save(); c.rectangle(667, 1357, 258, 34); c.clip()
    for i in range(-1, 7):
        x = 667 + i * 44 + s; c.rectangle(x + 3, 1363, 19, 22); c.set_source_rgb(*BLUE); c.fill(); c.rectangle(x + 22, 1363, 19, 22); c.set_source_rgb(*RED); c.fill()
    c.restore(); _ell(c, 796, 1374, 27, 27, (1, .90, .55) if play else (.62, .58, .50), 5)
    _path(c, [(424, 1436), (966, 1436), (1000, 1500), (398, 1500)]); _fs(c, CREAM)                                                                                               # the table, seen from a little above
    _path(c, [(398, 1500), (1000, 1500), (996, 1530), (402, 1530)]); _fs(c, CREAM2)
    _path(c, [(620, 1447), (946, 1447), (968, 1490), (606, 1490)]); _fs(c, PANEL, 4)
    _ell(c, 500, 1470, 76, 27, BRASS); _ell(c, 500, 1465, 60, 20, (.93, .78, .45), 4); _ell(c, 500 + 38 * math.cos(jog), 1465 + 12 * math.sin(jog), 9, 5, INK, 0)                      # the jog wheel
    for i, col in enumerate((TEAL, BRASS, BLUE)):
        c.rectangle(634 + i * 46 - i, 1458, 34, 19); _fs(c, col, 4)
    x = 800 + (22 if play else -2); c.move_to(808, 1476); c.line_to(x, 1428); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); _ell(c, x, 1424, 13, 13, TEAL)                       # the play lever
    _ell(c, 900, 1474, 42, 15, (.45, .07, .08)); _ell(c, 900, 1465 if not play else 1467, 36, 13, RED, 4)                                                                       # CUT
    _path(c, [(952, 1494), (1008, 1488), (1010, 1514), (956, 1520)]); _fs(c, (.80, .78, .72), 3); c.set_line_width(2)
    [(c.move_to(966 + 13 * i, 1494), c.line_to(964 + 13 * i, 1516), c.stroke()) for i in range(3)]                                                                              # tape


def draw(img, run=0., jog=0., play=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); paint(cairo.Context(s), run, jog, play); s.flush(); a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()); y0, y1 = 700, 1545; q = a[y0:y1].astype(np.float32); img[y0:y1] = np.clip(img[y0:y1] * (1 - q[..., 3:] / 255) + q[..., :3], 0, 255).astype(np.uint8); return img


def install(C, state):
    """into #0's room: the table stands on the desk, under his hands. state: a dict run/jog/play, read at every drawing."""
    def sit(body, hand, line_y, k=C.END, x=C.X, dy=0, ck=1):
        cv, K, E = C.cv2, C.K, C.E; img = C.room(k, ck); r = cv.resize(body, None, fx=K, fy=K, interpolation=cv.INTER_AREA); X0, Y0 = int(x - C.C / 2 * K), E - int(round(line_y * K)); C.V.blit(img, r[: int(line_y * K) + 6], X0, Y0 + dy); img[E:] = C.base[E:]; draw(img, **state); C.V.blit(img, cv.resize(hand, None, fx=K, fy=K, interpolation=cv.INTER_AREA), X0, Y0); return img
    C.sit = sit


if __name__ == "__main__":
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); paint(cairo.Context(s), 0, .4, True); o = cairo.ImageSurface(cairo.FORMAT_ARGB32, 660, 860); c = cairo.Context(o); c.set_source_surface(s, -380, -700); c.paint(); o.write_to_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "board", "edit_machine.png"))
