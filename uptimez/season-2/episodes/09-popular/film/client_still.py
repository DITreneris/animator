"""E09, Tomas's idea (1 Jan, 10:57): the Client watches the hall from the CEO office; at night the camera sees the cardboard burn. Work still: E08's own frame (Client, chair, office), our hall, guards, cardboard."""
import where as WH
import key as Q, cv2, numpy as np, cairo, subprocess
def tongue(x, cx, base, w, h, lean, col, line=None):
    """one flame: a fat foot, an S-bent body, a hooked tip"""
    tx, ty = cx + lean, base - h; x.new_path(); x.move_to(cx - w * .5, base); x.curve_to(cx - w * .78, base - h * .34, cx - w * .10 - lean * .35, base - h * .46, tx, ty); x.curve_to(tx + w * .02, base - h * .70, cx + w * .30 + lean * .9, base - h * .56, cx + w * .44 + lean * .3, base - h * .34); x.curve_to(cx + w * .62, base - h * .20, cx + w * .58, base - h * .06, cx + w * .5, base); x.close_path(); x.set_source_rgb(*col)
    if line: x.fill_preserve(); x.set_source_rgb(*line); x.set_line_width(6); x.stroke()
    else: x.fill()
def flames(p, cx, base, t=None, grow=1.):
    """a real small fire: uneven tongues at both sides, low in the middle, embers, smoke behind"""
    x = cairo.Context(cairo.ImageSurface.create_for_data(p, cairo.FORMAT_ARGB32, p.shape[1], p.shape[0])); x.set_line_join(1); T = [(-172, 120, 300, 46), (-98, 128, 214, -34), (-16, 150, 176, 30), (78, 120, 236, 44), (158, 124, 330, -52), (214, 78, 170, 30)]
    if t is not None: T = [(dx + 7 * np.sin(5.1 * t + i * 1.9), w * (1 + .06 * np.sin(7 * t + i)), h * grow * (1 + .15 * np.sin(8.3 * t + i * 2.3) + .07 * np.sin(13.1 * t + i)), le + 26 * np.sin(6.2 * t + i * 1.4)) for i, (dx, w, h, le) in enumerate(T)]
    for s, col, ln in ((1., (.96, .42, .08), (.13, .09, .08)), (.66, (1, .74, .16), None), (.36, (1, .97, .78), None)):
        for dx, w, h, le in T: tongue(x, cx + dx, base, w * (s + .08), h * s, le * s, col, ln)
    for i, (dx, dy, r) in enumerate(((-214, 380, 7), (-150, 430, 5), (-236, 300, 5), (226, 430, 7), (262, 350, 5), (188, 480, 4), (40, 300, 5), (110, 400, 4))):
        if t is not None: dy = 150 + (dy + 260 * t + i * 47) % 430; dx += 16 * np.sin(3 * t + i)
        x.new_path(); x.arc(cx + dx, base - dy, r, 0, 7); x.set_source_rgb(1, .86, .42); x.fill()
    return p
def smoke(r, cx, base):
    z = np.zeros((1920, 1080), np.float32)
    for dx, dy, q in ((-190, 420, 50), (-226, 500, 66), (-186, 590, 74), (196, 470, 54), (238, 560, 70), (196, 650, 80), (-120, 660, 70), (120, 720, 74)): cv2.circle(z, (cx + dx, base - dy), q, 1, -1)
    z = cv2.GaussianBlur(z, (0, 0), 17)[..., None] * .55; return np.uint8(r * (1 - z) + 205 * z)
def charred(c):
    """the fire has begun to eat the board: bites at its edge with a dark, curled rim"""
    c = c.copy(); g = np.random.default_rng(4); z = np.zeros(c.shape[:2], np.uint8)
    for (bx, by, R) in ((66, 640, 62), (40, 740, 70), (600, 700, 66), (560, 800, 60)):
        t = np.linspace(0, 2 * np.pi, 22, endpoint=False); q = R * (1 + .22 * g.normal(size=22).clip(-1, 1)); cv2.fillPoly(z, [np.int32(np.c_[bx + q * np.cos(t), by + q * np.sin(t)])], 255)
    d = cv2.dilate(z, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27))); e = cv2.GaussianBlur(d, (0, 0), 3)[..., None] / 255.; c[..., :3] = np.uint8(c[..., :3] * (1 - .88 * e) + np.float32((14, 18, 26)) * .88 * e); c[..., 3] = np.minimum(c[..., 3], 255 - cv2.GaussianBlur(z, (0, 0), 1)); return c
def night(im, name="CAM 1 · DON", clock="02:14:07"):
    """the night camera: grey-green, a soft lens, lines, a clock"""
    h, w = im.shape[:2]; y = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); yy, xx = np.mgrid[0:h, 0:w]; y = np.clip((y - 40) * .62 + 14, 0, 255); hot = np.float32((im[..., 2] > 235) & (im[..., 2].astype(int) - im[..., 0] > 140) & (im[..., 1].astype(int) - im[..., 0] > 30) & (yy > h * .25)); b = cv2.GaussianBlur(hot, (0, 0), 46); y = y * (1 + 1.5 * b) + 85 * b; y = np.maximum(y, im[..., 1] * hot * 1.05); y *= 1 - .5 * (((xx - w / 2) / (w * .62)) ** 2 + ((yy - h / 2) / (h * .72)) ** 2); y += np.random.default_rng(1).normal(0, 7, (h // 2 + 1, w // 2 + 1)).repeat(2, 0).repeat(2, 1)[:h, :w]; y[::5] *= .86
    o = np.ascontiguousarray(np.dstack([y * .72, y * 1.08, y * .70, y * 0 + 255]).clip(0, 255).astype(np.uint8)); x = cairo.Context(cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, w, h)); x.select_font_face("Inter", 0, 1); x.set_font_size(46)
    for t, px, py in ((name, 92, 70), (clock, w - 262, 70)): x.move_to(px, py); x.set_source_rgb(.93, 1, .93); x.show_text(t)
    x.new_path(); x.arc(58, 54, 17, 0, 7); x.set_source_rgb(.92, .14, .14); x.fill(); return o[..., :3].copy()
def hall_night():
    r = Q.hall(); c = charred(Q.border(Q.clean(Q.smiling()), 15)); cx, base = 545, 1500; o = Q.put(r, Q.ink(Q.clip(1)), 880 - 947 * .72, 1060 - 372 * .72, .72); o = Q.put(o, Q.ink(Q.clip(150)), 200 - 947 * .72, 1060 - 372 * .72, .72); o = smoke(o, cx, base); o = Q.put(o, c, cx - 368 * .80, 1090 - 258 * .80, .80)
    return Q.put(o, flames(np.zeros((1920, 1080, 4), np.uint8), cx, base), 0, 0, 1)[858:858 + 602]
if __name__ == "__main__":
    f = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.5", "-i", "E08_Good_Judgement_1080.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout; f = np.frombuffer(f, np.uint8).reshape(1920, 1080, 3).copy(); cv2.imwrite("/tmp/e08f.png", f)
    P = Q.K.plate(); n = night(hall_night()); cv2.imwrite("/tmp/night.png", n); x0, y0, x1, y1 = Q.TV; f[y0:y1, x0:x1] = cv2.resize(n, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); f[714:1304, 645:] = P[714:1304, 645:]; tv = f[y0:y1, x0:x1].copy(); yy, xx = np.mgrid[0:1920, 0:1080]; gl = np.exp(-(((xx - 540) / 520.) ** 2 + ((yy - 620) / 560.) ** 2))[..., None]; f = np.uint8(np.clip(f * (np.float32((.66, .52, .46)) + gl * np.float32((.06, .46, .10))), 0, 255)); f[y0:y1, x0:x1] = tv; f = cv2.warpAffine(f, np.float32([[1.17, 0, 540 - 540 * 1.17], [0, 1.17, 250 - 250 * 1.17]]), (1080, 1920), flags=cv2.INTER_CUBIC); cv2.imwrite((WH.E + "E09_Klientas_stebi.png"), f)          # night: only the screen lights the room
