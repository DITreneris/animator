"""E05: one look for every TV in the film (Tomas, 25 Dec: "how to improve video on TV screen").   1080x608 pictures.
One tag (red, top left), one strap (Lilita One, as in shot R); the picture moves.
replay(u): E02's own interview, Don alone, smiling while Otto shouts (his mouth must not say Otto's line), talking from u 1.4, when Otto looks up (src_img/tv_replay, cut from E02's master)
paid(u, don, tag): Ruby with the club's money from shot R, and Don's forehead     blast(pic, ruby): her report of the explosion"""
import os, cv2, numpy as np, cairo
import e05_ruby_paid_v1 as RP
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, Y0 = 1080, 608, 470; C = {}; RED, GOLD = (.68, .06, .15), (.86, .72, .36)


def _over(im, s): s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data()); return (a[..., :3] + im * (1 - a[..., 3:] / 255.)).astype(np.uint8)
def _word(c, t, size, x, y, col=(1, 1, 1)): c.select_font_face("Lilita One"); c.set_font_size(size); e = c.text_extents(t); c.move_to(x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing); c.set_source_rgb(*col); c.show_text(t)


def dress(im, tag, strap=None, name=None, x0=0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.select_font_face("Lilita One"); c.set_font_size(58); w = c.text_extents(tag).width + 48
    c.rectangle(x0 + 24, 22, w, 78); c.set_source_rgb(.78, .06, .15); c.fill(); _word(c, tag, 58, x0 + 24 + w / 2, 61)
    if strap: c.rectangle(0, Y0, W, H - Y0); c.set_source_rgb(*RED); c.fill(); c.rectangle(0, Y0, W, 7); c.set_source_rgb(*GOLD); c.fill(); _word(c, strap, 98, W / 2, Y0 + 73)
    if name: c.rectangle(24, 478, 210, 106); c.set_source_rgb(1, 1, 1); c.fill(); _word(c, name[0], 80, 129, 531, (.13, .09, .09)); c.rectangle(234, 478, 330, 106); c.set_source_rgb(.86, .62, .12); c.fill(); _word(c, name[1], 80, 399, 531)
    return _over(im, s)


def replay(u):
    im = dress(cv2.imread(HERE + "/src_img/tv_replay/%02d.jpg" % max(0, min(30, int((u - 1.4) * 15 + 1.01)))), "REPLAY", name=("DON", "RISEN") if u < 1.4 - 1e-6 else None)
    if u < 1.4 - 1e-6: return im
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.rectangle(0, 484, W, H - 484); c.set_source_rgb(.99, .96, .89); c.fill(); c.rectangle(0, 484, 16, H - 484); c.set_source_rgb(.78, .06, .15); c.fill(); _word(c, "The robot restored me\u2026", 84, W / 2 + 8, 545, (.13, .09, .09)); return _over(im, s)          # the show's own caption, inside its picture


def ruby(u, code=""):
    """shot R after the catch: her, the money, a blink"""
    f = RP.draw(max(1.0, u), code, None, blink=(1.62, 3.4, 5.1)); return cv2.resize(f[318:1278, 0:1010], (int(1010 * Y0 / 960), Y0), interpolation=cv2.INTER_AREA)


def paid(u, don, code="", tag="LIVE"):
    """don: a 1080x1920 drawing of him, his head around (cx, cy)"""
    im = np.zeros((H, W, 3), np.uint8); r = ruby(u, code); n = r.shape[1]; w = W - n - 7; im[:Y0, :n] = r; im[:Y0, n:n + 7] = (92, 184, 219); q = don[130:976]; k = Y0 / 846; q = cv2.resize(q, (int(1080 * k), Y0), interpolation=cv2.INTER_AREA); im[:Y0, n + 7:] = q[:, q.shape[1] - w:]
    return dress(im, tag, "PAID MENTION", x0=n)


def blast(office, rb):
    im = np.zeros((H, W, 3), np.uint8); n = rb.shape[1]; im[:Y0, 0:n] = rb; im[:Y0, n:] = cv2.resize(office, (W - n, Y0), interpolation=cv2.INTER_AREA); im[:Y0, n:n + 7] = (92, 184, 219)
    return dress(im, "REPLAY", "EXPLOSION AT UPTIMEZ", x0=n)
