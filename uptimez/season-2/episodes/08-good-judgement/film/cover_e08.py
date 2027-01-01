"""E08 "Good Judgement": covers A, B, C. The film's own drawings on the season's rays and title (03-dad/work/covers.py). python3 cover_e08.py"""
import sys, ast, math; sys.argv = ["x"]
import cv2, cairo, numpy as np, ending as E, stage as T, client_p5 as CP, sofia_faces as SF, ruby_air2 as Y
W, H = 1080, 1920
def lam(f):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); f(cairo.Context(s)); s.flush(); q = np.ndarray((H, W, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy(); a = q[..., 3:].astype(np.float32); q[..., :3] = np.where(a > 0, q[..., :3] * 255. / np.maximum(a, 1), 0).clip(0, 255); return q
def over_(im, q): a = q[..., 3:] / 255.; return (im * (1 - a) + q[..., :3] * a).round().astype(np.uint8)
YR, XR = np.mgrid[0:H, 0:W]; _s = open(E.paths.S2 + "ruby-tv/03-dad/work/covers.py").read(); exec("\n".join(ast.get_source_segment(_s, n) for n in ast.parse(_s).body if isinstance(n, ast.FunctionDef) and n.name in ("rays2", "title")))
def rays(x, y, dark, light):
    """the season's rays in two other colours"""
    r = rays2(x, y)[..., :3].astype(np.float32); g = r.mean(2); a, b = np.percentile(g, (5, 95)); u = np.clip((g - a) / (b - a), 0, 1)[..., None]; return np.uint8(np.float32(dark) * (1 - u) + np.float32(light) * u)
def put(im, q, k, x, y):
    q = q.astype(np.float32); a = q[..., 3:] / 255; p = np.dstack([q[..., :3] * a, a * 255]); s = 1
    if k < .6: p = cv2.resize(p, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k *= 2
    c = cv2.warpAffine(p, np.float32([[k, 0, x], [0, k, y]]), (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_LINEAR); return np.uint8(np.clip(im * (1 - c[..., 3:] / 255) + c[..., :3], 0, 255))
def tv(im, pic, x, y):
    h, w = pic.shape[:2]; cv2.rectangle(im, (x - 22, y - 22), (x + w + 22, y + h + 22), (26, 20, 24), -1, cv2.LINE_AA); cv2.rectangle(im, (x - 16, y - 16), (x + w + 16, y + h + 16), (58, 52, 54), -1, cv2.LINE_AA); im[y:y + h, x:x + w] = pic; return im
def room(w, h): r = T.ROOM; k = max(w / r.shape[1], h / r.shape[0]) * 1.01; return cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:h, :w].copy()
RED, LRED = (62, 74, 214), (84, 104, 232); VIO, LVIO = (112, 42, 78), (140, 58, 100)
def A():
    """Sofia presses a remote; the presenter on the television has a moustache"""
    im = rays(540, 1000, (72, 128, 236), (106, 156, 244)); f = Y.figure("O", True, 1, 1, None); im = tv(im, Y.view(f, room(930, 560), 930, 560, 405, 196, 400), 75, 690)
    im = put(im, SF.sofia("m343"), .86, 665 - 1942 * .86, 1500 - 563 * .86); return title(im, [("MY", 540, 400, 184), ("MISTAKE.", 540, 584, 184)])
def B():
    """a furious woman with a lipstick moustache on a job seeker's profile picture"""
    im = rays(540, 1170, VIO, LVIO); R = 480; cx, cy = 540, 1210; face = Y.view(Y.figure("A", True, 1, 1, None), np.full((2 * R, 2 * R, 3), (150, 190, 245), np.uint8), 2 * R, 2 * R, 392, 128, 470); m = np.zeros((H, W), np.uint8); cv2.circle(m, (cx, cy), R, 255, -1, cv2.LINE_AA); q = im.copy(); q[cy - R:cy + R, cx - R:cx + R] = face; m = m[..., None] / 255.; im = np.uint8(im * (1 - m) + q * m)
    def ring(c): c.set_line_width(96); c.set_source_rgb(.22, .62, .30); c.arc(cx, cy, R - 44, .62, 2.52); c.stroke(); c.set_line_width(24); c.set_source_rgb(.10, .08, .10); c.arc(cx, cy, R + 6, 0, 7); c.stroke()
    return title(over_(im, lam(ring)), [("NOT OPEN", 540, 400, 184), ("TO WORK!", 540, 584, 184)])
def C():
    """a hard man falls in love with a woman with a moustache on television"""
    im = rays(540, 1000, (72, 128, 236), (106, 156, 244)); T.TW, T.TH = 940, 520; p = E.channel("18", 150, 660, ""); T.TW, T.TH = 769, 425
    skin = np.median(p[440:470, 300:330].reshape(-1, 3), 0); q = p[424:500, 360:412]; d_ = cv2.distanceTransform(np.uint8(q[..., 2] > 110), cv2.DIST_L2, 5); ink = 1 - np.clip(d_ - 1.2, 0, 1)[..., None]; q[:] = np.uint8(skin * (1 - ink) + q * ink)          # a scrap of necklace inside her hands' heart; the drawn line stays
    cv2.line(p, (122, 54), (484, 49), (22, 30, 38), 9, cv2.LINE_AA); im = tv(im, p, 70, 672)
    im = put(im, CP.client("love", 0, ()), .8, 470 - 770 * .8, 1504 - 380 * .8)
    for x0, y0, x1, y1 in ((610, 1300, 697, 1470), (170, 1560, 262, 1650)):          # the small hearts painted on his drawing: all hearts are drawn in one way
        r = im[y0:y1, x0:x1]; m = cv2.dilate(np.uint8((r[..., 2] > 120) & (r[..., 2].astype(int) - r[..., 1] > 60)), np.ones((9, 9), np.uint8)); r[:] = cv2.inpaint(r.copy(), m, 5, cv2.INPAINT_TELEA)
    def hearts(c):
        for x, y, r, a in ((138, 1390, 74, -.22), (222, 1302, 32, .2), (778, 1318, 54, .2), (122, 1552, 40, -.15), (812, 1420, 33, .2), (660, 1372, 36, -.1), (212, 1612, 26, .2)):
            c.save(); c.translate(x, y); c.rotate(a); c.scale(r, r); c.move_to(0, .95); c.curve_to(-1.5, -.1, -.95, -1.05, -.45, -.9); c.curve_to(-.18, -.84, -.04, -.62, 0, -.42); c.curve_to(.04, -.62, .18, -.84, .45, -.9); c.curve_to(.95, -1.05, 1.5, -.1, 0, .95); c.close_path(); c.restore(); c.set_source_rgb(.93, .30, .36); c.fill_preserve(); c.set_source_rgb(.15, .08, .09); c.set_line_width(max(6, r * .12)); c.set_line_join(1); c.stroke()
            c.save(); c.translate(x, y); c.rotate(a); c.arc(-.42 * r, -.38 * r, .26 * r, 3.3, 4.6); c.restore(); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(max(3, r * .1)); c.set_line_cap(1); c.stroke()
    im = over_(im, lam(hearts))
    return title(im, [("STAY", 540, 400, 184), ("WITH ME!", 540, 584, 184)])
def sheet(R, path):
    f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA); c = []
    for n, i in R:
        o = i.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(i, .6, o, .4, 0); s = np.full((1440, 560, 3), 245, np.uint8); cv2.putText(s, n, (12, 56), 0, 1.8, (30, 30, 30), 5, cv2.LINE_AA); s[80:1040, 10:550] = f(i, (540, 960)); s[1060:1273, 10:130] = f(i, (120, 213)); s[1060:1416, 150:350] = f(d, (200, 356)); s[1060:1300, 370:550] = f(i[240:1680], (180, 240)); c.append(s)
    cv2.imwrite(path, np.hstack(c), [1, 93])
if __name__ == "__main__":
    PICK = "C"; R = [(n, np.ascontiguousarray(globals()[n]()[..., :3])) for n in PICK]          # Tomas, 1 Jan 09:07: C
    for n, i in R: cv2.imwrite("../covers/cover_e08_%s.png" % n, i)
    sheet(R, "../covers/cover_e08_C_checks.jpg")
