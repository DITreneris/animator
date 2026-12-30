"""Mr. Vale's Ruby things: he is loyal to her show and never says so. Five props, each a transparent PNG at large size (28 Dec, Tomas: "make props for Vale").
Poster (framed), mug (her studio's own red one, from R14), signed photo, cushion, foam finger. Ruby is our library's paint; the sun is her show's.   python3 ruby_fan_props_v1.py"""
import os, math, cairo, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = HERE + "/../../../characters/ruby_library/ruby_%s.png"
RED, DEEP, GOLD, SUN, CREAM, IK = (.725, .055, .13), (.50, .02, .09), (.80, .62, .28), (.96, .76, .36), (.975, .93, .82), (.13, .08, .06)
def sheet(w, h): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); return s, c
def arr(s): s.flush(); return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()
def ink(c, w, col=IK): c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def rr(c, x, y, w, h, r): c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def text(c, t, x, y, width, col, line=None, lw=0, font="Lilita One"):
    c.select_font_face(font); c.set_font_size(100); e = c.text_extents(t); k = width / e.width; c.set_font_size(100 * k); e = c.text_extents(t); c.move_to(x - e.width / 2 - e.x_bearing, y); c.text_path(t)
    if line: c.set_source_rgb(*line); c.set_line_width(lw); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); return e.height
def sun(c, x, y, r, col=SUN, w=None):
    w = w or r * .13; c.set_source_rgb(*col); c.set_line_width(w); c.arc(x, y, r * .5, math.pi, 0); c.close_path(); c.fill(); c.move_to(x - r * 1.05, y + r * .14); c.line_to(x + r * 1.05, y + r * .14); c.stroke()
    for q in range(7): a = math.pi + math.pi * (q + .5) / 7; c.move_to(x + math.cos(a) * r * .66, y + math.sin(a) * r * .66); c.line_to(x + math.cos(a) * r * .95, y + math.sin(a) * r * .95); c.stroke()
def ruby(n, y1=1240):
    """a library pose without the studio, as premultiplied RGBA"""
    a = cv2.imread(LIB % n)[:y1]
    for p in (((412, 634), (412, 668)), ((519, 634), (521, 664), (588, 668))): cv2.polylines(a, [np.int32(p)], False, (28, 26, 42), 8, cv2.LINE_AA)
    E = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)); free = cv2.erode((a.max(2) > 96).astype(np.uint8), E(3)); h, w = free.shape; pad = np.ones((h + 1, w + 2), np.uint8); pad[1:, 1:-1] = free; ff = np.zeros((h + 3, w + 4), np.uint8); cv2.floodFill(pad, ff, (0, 0), 2)
    for q in ((330, 645), (355, 640), (375, 645), (385, 632), (365, 625)):
        if pad[q[1] + 1, q[0] + 1] == 1:
            t = pad.copy(); r, t, _, _ = cv2.floodFill(t, np.zeros((h + 3, w + 4), np.uint8), (q[0] + 1, q[1] + 1), 2)
            if r < 9000: pad = t
    m = 1 - cv2.dilate((pad[1:, 1:-1] == 2).astype(np.uint8), E(5)); red = (np.abs(a.astype(int) - (38, 0, 178)).max(2) < 26).astype(np.uint8); red[660:860, 380:560] = 0; k, L, S, _ = cv2.connectedComponentsWithStats(red)      # the mic's own red flag stays
    for i in range(1, k): m[cv2.dilate((L == i).astype(np.uint8), E(5)) > 0] = 0 if S[i, 4] > 900 else 1
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, E(5)); k, L, S, _ = cv2.connectedComponentsWithStats(m); m = cv2.GaussianBlur((L == 1 + S[1:, 4].argmax()).astype(np.float32), (0, 0), .8)[..., None]; return np.concatenate([a * m, m * 255], 2).astype(np.uint8)
def put(c, rgba, x, y, k):
    h, w = rgba.shape[:2]; d = np.ascontiguousarray(rgba); s = cairo.ImageSurface.create_for_data(d, cairo.FORMAT_ARGB32, w, h); c.save(); c.translate(x, y); c.scale(k, k); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
def poster(W=900, H=1180):
    s, c = sheet(W, H); rr(c, 10, 10, W - 20, H - 20, 10); c.set_source_rgb(*GOLD); c.fill_preserve(); ink(c, 12); c.rectangle(52, 52, W - 104, H - 104); c.set_source_rgb(*RED); c.fill_preserve(); ink(c, 10); c.save(); c.rectangle(57, 57, W - 114, H - 114); c.clip()
    for q in range(24):
        if q % 2: continue
        a = 2 * math.pi * q / 24; c.move_to(W / 2, 640); c.line_to(W / 2 + 1400 * math.cos(a), 640 + 1400 * math.sin(a)); c.line_to(W / 2 + 1400 * math.cos(a + .262), 640 + 1400 * math.sin(a + .262)); c.close_path(); c.set_source_rgb(.90, .33, .12); c.fill()
    c.arc(W / 2, 640, 330, 0, 7); c.set_source_rgb(*SUN); c.fill(); put(c, ruby("R01"), W / 2 - 468 * .80, 232, .80); c.rectangle(0, 940, W, 300); c.set_source_rgb(*DEEP); c.fill(); c.move_to(0, 940); c.line_to(W, 940); ink(c, 10, SUN); c.restore()
    text(c, "RUBY TV", W / 2, 236, 640, CREAM, IK, 22); text(c, "HER VERSION", W / 2, 1078, 690, SUN, IK, 16); c.rectangle(52, 52, W - 104, H - 104); ink(c, 10); return arr(s)
def mug(W=420, H=360):
    s, c = sheet(W, H); c.arc(312, 190, 62, -1.5, 1.6); ink(c, 40); c.arc(312, 190, 62, -1.5, 1.6); ink(c, 20, RED); c.move_to(40, 40); c.curve_to(120, 62, 240, 62, 316, 40); c.curve_to(312, 160, 306, 250, 296, 318); c.curve_to(230, 342, 124, 342, 60, 318); c.curve_to(50, 250, 44, 160, 40, 40); c.close_path(); c.set_source_rgb(*RED); c.fill_preserve(); ink(c, 13); sun(c, 178, 168, 62); text(c, "RUBY", 178, 270, 150, CREAM); return arr(s)
def photo(W=520, H=640):
    s, c = sheet(W, H); rr(c, 12, 12, W - 24, H - 40, 12); c.set_source_rgb(*GOLD); c.fill_preserve(); ink(c, 13); c.rectangle(56, 56, W - 112, H - 128); c.set_source_rgb(.93, .56, .42); c.fill(); c.save(); c.rectangle(56, 56, W - 112, H - 128); c.clip(); put(c, ruby("R21"), W / 2 - 462 * .60, 74, .60); c.restore(); c.rectangle(56, 56, W - 112, H - 128); ink(c, 11)
    c.save(); c.translate(386, 480); c.rotate(-.18); c.move_to(0, 46); c.curve_to(-88, -14, -44, -72, 0, -28); c.curve_to(44, -72, 88, -14, 0, 46); c.close_path(); c.set_source_rgb(*RED); c.fill_preserve(); ink(c, 10); c.restore(); return arr(s)
def cushion(W=560, H=560):
    s, c = sheet(W, H); c.move_to(34, 40); c.curve_to(180, 88, 380, 88, 526, 40); c.curve_to(480, 180, 480, 380, 526, 520); c.curve_to(380, 474, 180, 474, 34, 520); c.curve_to(80, 380, 80, 180, 34, 40); c.close_path(); c.set_source_rgb(*RED); c.fill_preserve(); ink(c, 14); c.set_dash([18, 14]); c.move_to(74, 84); c.curve_to(200, 122, 360, 122, 486, 84); c.curve_to(450, 200, 450, 360, 486, 476); c.curve_to(360, 438, 200, 438, 74, 476); c.curve_to(110, 360, 110, 200, 74, 84); ink(c, 5, SUN); c.set_dash([]); sun(c, 280, 268, 112); text(c, "RUBY", 280, 388, 210, CREAM); return arr(s)
def finger(W=480, H=760):
    """the index at the hand's edge, the thumb folded across, three knuckles beside it: never the middle finger"""
    s, c = sheet(W, H); c.move_to(76, 730); c.line_to(60, 90); c.curve_to(62, 8, 184, 8, 186, 90); c.line_to(192, 318)
    for x in (192, 276, 360): c.curve_to(x + 4, 262, x + 80, 262, x + 84, 324)
    c.curve_to(452, 420, 430, 500, 420, 560); c.line_to(410, 730); c.close_path(); c.set_source_rgb(*RED); c.fill_preserve(); ink(c, 14)
    for x in (192, 276, 360): c.move_to(x, 318); c.line_to(x - 2, 392); ink(c, 9)
    c.move_to(66, 440); c.curve_to(130, 372, 230, 372, 306, 398); c.curve_to(356, 418, 344, 468, 292, 464); c.curve_to(220, 452, 170, 462, 130, 500); ink(c, 11); text(c, "#1", 124, 236, 88, SUN); text(c, "RUBY", 246, 620, 250, CREAM); sun(c, 246, 690, 40); return arr(s)
if __name__ == "__main__":
    for f in (poster, mug, photo, cushion, finger):
        a = f().astype(np.float32); al = np.maximum(a[..., 3:], 1) / 255; a[..., :3] = (a[..., :3] / al).clip(0, 255); cv2.imwrite(HERE + "/vale_ruby_%s.png" % f.__name__, a.astype(np.uint8)); print(f.__name__, a.shape)
