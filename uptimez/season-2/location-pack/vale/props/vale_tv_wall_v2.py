"""Mr. Vale's TV wall (28 Dec, v2; v1's three sets were all refused): old money with a little Art Deco. A big thin set, walnut with one champagne line,
built into a midnight blue panelled wall over a slim walnut console with a fluted brass speaker. No wires, brackets or screws. wall(pic, state) -> 1080 x 1920 BGR; state: on, mute (as bright as on), off."""
import os, sys, cairo, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ruby_fan_props_v1 import sheet, arr, ink, rr, text, RED, CREAM, IK
W, H = 1080, 1920
WALL, PANEL, DARK, LITE = (.098, .137, .263), (.122, .169, .314), (.055, .078, .165), (.200, .259, .435)
WAL, WALL2, WALD, CH = (.345, .185, .115), (.455, .255, .160), (.215, .110, .070), (.870, .725, .450)
SCR = (78, 226, 924, 520)
def fill(c, col): c.set_source_rgb(*col); c.fill()
def mould(c, x, y, w, h):
    """a raised moulding: dark line, light line, the panel a tone lighter"""
    c.rectangle(x, y, w, h); fill(c, DARK); c.rectangle(x + 5, y + 5, w - 10, h - 10); fill(c, LITE); c.rectangle(x + 13, y + 13, w - 26, h - 26); fill(c, DARK); c.rectangle(x + 18, y + 18, w - 36, h - 36); fill(c, PANEL)
def screen(c, pic, state):
    x, y, w, h = SCR; c.save(); c.rectangle(x, y, w, h); c.clip()
    if state == "key": c.set_source_rgb(0, 1, 0); c.paint()                                          # an empty green screen for a repaint
    elif state == "off": c.set_source_rgb(.050, .055, .090); c.paint(); [(c.move_to(x + a, y), c.line_to(x + b, y), c.line_to(x + b - 250, y + h), c.line_to(x + a - 250, y + h), c.close_path(), fill(c, (.090, .100, .150))) for a, b in ((620, 760), (800, 834))]
    else:
        k = max(w / pic.shape[1], h / pic.shape[0]); p = cv2.resize(pic, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); q = np.dstack([p, np.full(p.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, q.shape[1], q.shape[0]); c.set_source_surface(s, x - (p.shape[1] - w) // 2, y - (p.shape[0] - h) // 2); c.paint()
        rr(c, x + 28, y + 26, 122, 54, 9); c.set_source_rgb(*RED); c.fill_preserve(); ink(c, 6); text(c, "LIVE", x + 89, y + 67, 84, CREAM, font="Inter")
        if state == "mute":
            X, Y = x + w - 128, y + h - 66; rr(c, X - 48, Y - 42, 150, 84, 16); fill(c, (.05, .04, .08)); c.move_to(X - 28, Y - 12); c.line_to(X - 8, Y - 12); c.line_to(X + 16, Y - 29); c.line_to(X + 16, Y + 29); c.line_to(X - 8, Y + 12); c.line_to(X - 28, Y + 12); c.close_path(); fill(c, CREAM)
            for a in (1, -1): c.move_to(X + 38, Y - 18 * a); c.line_to(X + 76, Y + 18 * a); ink(c, 10, (.93, .22, .20))
    c.restore()
def room(c):
    c.rectangle(0, 0, W, 84); fill(c, PANEL); c.rectangle(0, 84, W, 8); fill(c, LITE); c.rectangle(0, 92, W, 9); fill(c, DARK); c.rectangle(0, 58, W, 7); fill(c, CH)                                  # cornice
    mould(c, -60, 138, W + 120, 916)                                                                    # the big panel the set is built into
    [mould(c, x, 1092, 316, 700) for x in (-150, 206, 558, 914)]                                                   # the row below, mostly behind their heads
def wall(pic=None, state="on", plain=False):
    """plain: the set and the console alone on light grey"""
    s, c = sheet(W, H); c.set_source_rgb(*((.86,) * 3 if plain else WALL)); c.paint()
    if not plain: room(c)
    x, y, w, h = SCR; fx, fy, fw, fh = x - 38, y - 38, w + 76, h + 82
    rr(c, fx + 4, fy + 24, fw - 8, fh, 30); fill(c, DARK) if not plain else c.new_path()                              # one flat shadow
    rr(c, fx, fy, fw, fh, 30); c.set_source_rgb(*WAL); c.fill_preserve(); ink(c, 11); c.save(); rr(c, fx, fy, fw, fh, 30); c.clip(); c.rectangle(fx, fy + 5, fw, 9); fill(c, WALL2); c.restore(); rr(c, fx, fy, fw, fh, 30); ink(c, 11)
    rr(c, x - 13, y - 13, w + 26, h + 26, 8); c.set_source_rgb(*CH); c.fill_preserve(); ink(c, 5); c.rectangle(x - 4, y - 4, w + 8, h + 8); fill(c, IK); screen(c, pic, state)
    c.arc(x + w - 16, y + h + 28, 7, 0, 7); fill(c, (.95, .22, .20))
    X, Y, WW, HH = 78, 872, W - 156, 112; c.rectangle(X + 14, Y + 20, WW - 28, HH + 16); fill(c, DARK) if not plain else c.new_path()                              # the console floats
    c.rectangle(X, Y, WW, HH); c.set_source_rgb(*WAL); c.fill_preserve(); ink(c, 10); c.rectangle(X - 14, Y - 14, WW + 28, 24); c.set_source_rgb(*WALL2); c.fill_preserve(); ink(c, 9)
    c.rectangle(W / 2 - 150, Y + 26, 300, HH - 42); c.set_source_rgb(*WALD); c.fill_preserve(); ink(c, 7)                                    # the speaker between the drawers: a fluted brass fan
    for q in range(17): u = abs(q - 8) / 8.; c.move_to(W / 2 - 128 + 16 * q, Y + 40 + 20 * u); c.line_to(W / 2 - 128 + 16 * q, Y + HH - 30); ink(c, 7, CH)
    for hx in (X + 154, X + WW - 154): rr(c, hx - 58, Y + 50, 116, 17, 8); c.set_source_rgb(*CH); c.fill_preserve(); ink(c, 6)
    return arr(s)[..., :3].copy()
