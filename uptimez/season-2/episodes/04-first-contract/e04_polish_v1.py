"""E04, three places polished (Tomas 31 Dec, "A"): Don's promise is the FIND app and not a slide (4.1); Don blinks and glances at the TV beside the
Client who stays a rock (7.1); the SALES card and Don's own hand get light and shadow, the 1 lands with a real squash (8.2, 5.1s).
  python3 e04_polish_v1.py <dir>      stills"""
import os, sys, math, cv2, cairo, numpy as np
import e04_film_v1 as M
from e04_film_v1 import once, keys, ss, W, H
SB, V, N = M.SBK.SB, M.V, M.N; INK = (.13, .07, .07)

# ---------------------------------------------------------------- 4.1: the promise, in FIND
def _surf(bgra):
    p = np.ascontiguousarray(bgra.clip(0, 255).astype(np.uint8)); s = cairo.ImageSurface.create_for_data(p, cairo.FORMAT_ARGB32, p.shape[1], p.shape[0]); return s, p
@once
def shop(grey):
    """his kiosk as the app's photo, him in it: the picture of the first screen, 88 x 103 units at 4x"""
    im = M.kiosk(39)[0].copy(); im = M.benny(im, "lean")[330:1594]; g = cv2.resize(im, (352, 412), interpolation=cv2.INTER_AREA).astype(np.float32)
    if grey: g = np.repeat(g.mean(2, keepdims=True), 3, 2) * .42 + 238 * .58
    return _surf(np.dstack([g, np.full(g.shape[:2], 255.)]))
@once
def man(who, k):
    L, s0 = M.cells(who)[k]; L = L[:, ::-1]; a = L[..., 3] > 40; ys, xs = np.nonzero(a); L = L[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f = 288. / L.shape[0]; return _surf(cv2.resize(L, None, fx=f, fy=f, interpolation=cv2.INTER_AREA))
def _rr(c, x, y, w, h, r): SB._rr(c, x, y, w, h, r)
def _txt(c, s, x, y, size, col, mid=False):
    c.select_font_face("Inter", 0, 1); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - (e.width / 2 + e.x_bearing if mid else 0), y); c.set_source_rgb(*col); c.show_text(s); c.new_path(); return e.x_advance
QUEUE = ("red", "suit", "hipster", "green")
def app(c, box, t, shop_="bagel"):
    x0, y0, x1, y1 = box; k = (x1 - x0) / 200.; c.save(); c.translate(x0, y0); c.scale(k, k); c.rectangle(1.6, 1.6, 196.8, 146.8); c.clip(); c.set_source_rgb(.953, .957, .973); c.paint(); on = t >= SB.T_FOUND
    c.set_source_rgb(.88, .89, .92); c.rectangle(0, 140, 200, 12); c.fill()
    # the photo of his shop: grey until FIND finds it
    px, py, pw, ph = 104, 39, 88, 103; z = 1 + .07 * math.exp(-(t - SB.T_FOUND) * 9) * math.cos((t - SB.T_FOUND) * 24) if on else 1.; c.save(); c.translate(px + pw / 2, py + ph / 2); c.scale(z, z); c.translate(-px - pw / 2, -py - ph / 2); _rr(c, px, py, pw, ph, 7); c.save(); c.clip(); s, _ = shop(not on); c.translate(px, py); c.scale(.25, .25); c.set_source_surface(s, 0, 0); c.paint(); c.restore(); _rr(c, px, py, pw, ph, 7); c.set_source_rgb(*((.10, .62, .36) if on else (.62, .64, .69))); c.set_line_width(3.2 if on else 1.6); c.stroke(); c.restore()
    # 0 RESULTS -> 1 RESULT, the same figure as on her phone
    f = keys(t - SB.T_FOUND, (0, 1.45), (.07, .88), (.14, 1.06), (.2, 1)) if on else 1.; c.save(); c.translate(18, 66); c.scale(f, f); _txt(c, "1" if on else "0", 0, 0, 32, (.10, .62, .36) if on else (.84, .13, .18), True); c.restore(); _txt(c, "RESULT" if on else "RESULTS", 33, 65, 13.5, (.12, .13, .17))
    if SB.T_FOUND - .32 <= t < SB.T_QUEUE:                      # the glass runs over the photo and stops on him
        u = min(1., (t - SB.T_FOUND + .32) / .3); gx = 30 + 118 * (1 - (1 - u) ** 3); gy = 98; c.set_source_rgba(.75, .88, 1, .28); c.arc(gx, gy, 24, 0, 7); c.fill(); c.set_source_rgb(*INK); c.set_line_width(4); c.arc(gx, gy, 24, 0, 7); c.stroke(); c.set_line_width(7); c.set_line_cap(1); c.move_to(gx + 18, gy + 18); c.line_to(gx + 32, gy + 32); c.stroke()
    if t >= SB.T_QUEUE:                                          # real customers walk up to him, one behind the other
        for i in reversed(range(4)):
            v = t - SB.T_QUEUE - .13 * i
            if v < 0: continue
            e = 1 - (1 - min(1, v / .34)) ** 2; x = -34 + (76 - 22 * i + 34) * e; s, _ = man(QUEUE[i], int(v * 15) % 4 if v < .34 else 2); bob = 2.2 * abs(math.sin((t + i * .11) * 9)) if v > .34 else 0
            c.set_source_rgba(0, 0, 0, .16); c.save(); c.translate(x + 9, 143); c.scale(16, 2.6); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill(); c.save(); c.translate(x - s.get_width() / 8. + 9, 143 - 72 - bob); c.scale(.25, .25); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    # the search field: FIND, and then what all of them ask for
    _rr(c, 8, 7, 184, 26, 9); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.62, .64, .69); c.set_line_width(1.5); c.stroke(); c.set_source_rgb(.30, .32, .38); c.set_line_width(2.4); c.arc(21, 18.6, 5, 0, 7); c.stroke(); c.move_to(24.8, 22.4); c.line_to(29, 26.6); c.stroke()
    if t < SB.T_HOP0: _txt(c, "FIND", 37, 26, 17, (.12, .13, .17))
    x = 38.; lh = 17.
    for j, L in enumerate(SB.LETTERS):
        s = SB._letter(L); w = s.get_width() * lh / s.get_height(); t0 = SB.T_HOP0 + j * SB.T_HOP
        if t >= t0:
            u = min(1., (t - t0) / (2 * SB.T_HOP)); mx, my = 85 - 22 * (j % 4), 82; qx = mx + (x - mx) * u; qy = my + (20 - my) * u - 16 * math.sin(math.pi * u); q = (.55 + .45 * u) * lh / s.get_height(); c.save(); c.translate(qx, qy - lh * (.55 + .45 * u) / 2); c.scale(q, q); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        x += w + 2.6
    c.restore()
SB.paint = app

# ---------------------------------------------------------------- 7.1: Don's eye, on the painted head before it moves
EYE = (888, 1047.5, 31, 33.5)
def eye(im, t):
    """a blink, a look up at the TV, back to the Client. t = drawing"""
    lid = {10: .5, 11: 1., 12: .55, 18: .6}.get(t, 0); look = keys(t, (12, 0), (13, 1), (16, 1), (18, 0))
    if not lid and not look: return im
    ex, ey, rx, ry = EYE; s, c = M.surf(); sk = np.median(im[1085:1100, 870:900].reshape(-1, 3), 0)[::-1] / 255.; c.save(); c.translate(ex, ey); c.scale(rx - 1.5, ry - 1.5); c.arc(0, 0, 1, 0, 7); c.restore(); c.save(); c.clip(); c.set_source_rgb(.985, .985, .98); c.paint(); c.set_source_rgb(*INK); c.arc(ex - 20 + 14 * look, ey - 2 - 17 * look, 12.5, 0, 7); c.fill()
    if lid: c.rectangle(ex - 40, ey - ry - 4, 80, 4 + 2 * ry * lid); c.set_source_rgb(*[float(v) for v in sk]); c.fill()
    c.restore()
    if lid: y = ey - ry + 2 * ry * lid; h = rx * math.sqrt(max(0, 1 - ((y - ey) / ry) ** 2)) if lid < 1 else 0
    if 0 < lid < 1: c.move_to(ex - h, y); c.line_to(ex + h, y); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if lid == 1: c.save(); c.translate(ex, ey); c.scale(rx + 6.5, ry + 6.5); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*[float(v) for v in sk]); c.fill(); c.move_to(ex - rx, ey + 6); c.curve_to(ex - 14, ey + 20, ex + 14, ey + 20, ex + rx, ey + 6); c.set_source_rgb(*INK); c.set_line_width(5.5); c.set_line_cap(1); c.stroke()
    return M.over(im, s)

# ---------------------------------------------------------------- the card and his hand: light from the upper left
_press = V.don_press
def press(im, *a):
    """his own hand, now with a shadow on what it touches and a shaded side"""
    m = (np.abs(_press(np.zeros_like(im), *a).astype(int) - _press(np.full_like(im, 255), *a)).max(2) < 60).astype(np.uint8); sh = cv2.warpAffine(m.astype(np.float32), np.float32([[1, 0, 26], [0, 1, 30]]), (W, H)); sh = cv2.GaussianBlur(sh, (0, 0), 9)[..., None]; q = _press((im * (1 - .30 * sh)).astype(np.uint8), *a)
    lit = cv2.warpAffine(cv2.erode(m, np.ones((3, 3), np.uint8)), np.float32([[1, 0, -30], [0, 1, -16]]), (W, H), borderMode=cv2.BORDER_REPLICATE); side = cv2.GaussianBlur((m * (1 - lit)).astype(np.float32), (3, 3), 0); g = q.max(2) > 150; side = (side * g)[..., None]; return (q * (1 - side * (1 - np.float32([.80, .86, .93])))).clip(0, 255).astype(np.uint8)
@once
def card(n):
    """N.s82 with the board's shadow on the desk, light on the clip and on the paper"""
    im = N.s82(n).astype(np.float32); bd = np.zeros((H, W), np.uint8); cv2.rectangle(bd, (150, 300), (890, 1380), 255, -1); cv2.rectangle(bd, (130, 340), (910, 1340), 255, -1); [cv2.circle(bd, q, 40, 255, -1) for q in ((170, 340), (870, 340), (170, 1340), (870, 1340))]; cv2.rectangle(bd, (390, 262), (650, 320), 255, -1); bd = cv2.dilate(bd, np.ones((9, 9), np.uint8)); b = bd / 255.; sh = cv2.GaussianBlur(cv2.warpAffine(b.astype(np.float32), np.float32([[1, 0, 30], [0, 1, 36]]), (W, H)), (0, 0), 14) * (1 - b); im *= (1 - .38 * sh)[..., None]
    s, c = M.surf(); g = cairo.LinearGradient(175, 370, 865, 1330); g.add_color_stop_rgba(0, 1, 1, 1, .30); g.add_color_stop_rgba(.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, .45, .28, .12, .16); c.rectangle(179, 374, 682, 952); c.set_source(g); c.fill(); c.set_source_rgba(.30, .16, .08, .28); c.rectangle(179, 374, 682, 16); c.fill()
    c.set_line_cap(1); c.set_source_rgba(1, .86, .66, .45); c.set_line_width(9); c.move_to(150, 1330); c.line_to(150, 345); c.curve_to(150, 326, 158, 318, 176, 318); c.line_to(376, 318); c.stroke()
    N.F.U.rr(c, 402, 274, 236, 26, 13); c.set_source_rgba(1, 1, 1, .42); c.fill(); c.rectangle(402, 338, 236, 22); c.set_source_rgba(.2, .2, .28, .25); c.fill(); c.arc(520, 318, 15, 0, 7); c.set_source_rgb(.36, .38, .43); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if n: c.arc(262 - 16, 1110 - 20, 40, 2.9, 4.6); c.set_source_rgba(1, .95, .7, .85); c.set_line_width(8); c.stroke()
    im = im.clip(0, 255).astype(np.uint8); o = M.over(im, s); k = (cv2.GaussianBlur(((im.max(2) < 205) & (M.YY > 400) & (M.YY < 1300) & (M.XX > 190) & (M.XX < 850)).astype(np.float32), (3, 3), 0))[..., None]; return (o * (1 - k) + im * k).astype(np.uint8)        # the light lies on the paper, the ink stays black
@once
def digit(): b, a = card(1).astype(int), card(0); m = (np.abs(b - np.median(a[560:570, 330:710].reshape(-1, 3), 0)).max(2) > 60).astype(np.float32); m[:560] = 0; m[935:] = 0; m[:, :330] = 0; m[:, 710:] = 0; return M.layer(card(1), cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))), (3, 3), 0))
def d82(u, d):
    """0; his finger; the coin and the 1 land together, squash, stretch, still"""
    hit = 6; q = d - hit; im = card(0).copy(); s = 0; k = 1 - M.eio(d / float(hit)) if q < 0 else max(0, (q / 15. - .14) / .46) ** 1.5 * 1.05
    if q >= 0:
        z = np.zeros((H, W), np.float32); z[560:935, 330:710] = 1; bg = np.median(im[600:900, 340:352], 1).astype(np.float32); im[600 - 40:935, 330:710] = np.interp(np.arange(560, 935), np.arange(600, 900), np.arange(300))[:, None, None] * 0 + bg.mean(0); sx, sy = {0: (1.34, .55), 1: (.86, 1.08), 2: (1.07, .95), 3: (.98, 1.02)}.get(q, (1, 1)); im = M.comp(im, digit(), np.float32([[sx, 0, 520 * (1 - sx)], [0, sy, 902 * (1 - sy)]]))
        im[1048:1172, 200:324] = np.median(im[1048:1172, 180:196], 1).astype(np.uint8)[:, None]; m = np.zeros((H, W), np.float32); cv2.circle(m, (262, 1110), 60, 1, -1, cv2.LINE_AA); im = M.comp(im, M.layer(card(1), m), M.rot(262, 1110, {0: -16}.get(q, 0), {0: 1.6, 1: .9, 2: 1.06}.get(q, 1.))); s = {0: 13, 1: -8, 2: 4}.get(q, 0)
        if q < 3:
            S_, c = M.surf(); c.set_source_rgb(.82, .56, .06); c.set_line_width(9); c.set_line_cap(1)
            for (x, y, r) in ((262, 1110, 82), (520, 745, 235)): [(c.move_to(x + (r + 16 * q) * math.cos(t), y + (r * .8 + 16 * q) * math.sin(t)), c.line_to(x + (r + 28 + 26 * q) * math.cos(t), y + (r * .8 + 28 + 26 * q) * math.sin(t))) for t in np.arange(.3, 6.3, .785) if not (r > 100 and abs(math.sin(t)) > .75)]
            c.stroke(); im = M.over(im, S_)
    im = press(im, 286 + 560 * k, 1128 + 520 * k + (10 if 0 <= q < 2 else 0) - 26 * math.sin(math.pi * np.clip((d / 15. - .20) / .16, 0, 1)), -.45, 1.75); return M.cam(im, 1 + .04 * M.eio(u), 520, 900, 0, s)
def d51s(u, d):
    V.don_press = press
    try: return M.d5_1s(u, d)
    finally: V.don_press = _press
if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); import e04_film_v2 as F, e04_strip_v2 as ST
    for n, f, D in (("4.1", F.b41, (4, 7, 11, 15, 22, 30, 38)), ("7.1", ST.d71, (9, 10, 11, 12, 14, 16, 18, 20)), ("8.2", d82, (0, 3, 6, 7, 8, 11, 14)), ("5.1s", d51s, (3, 6))):
        for d in D: cv2.imwrite("%s/%s_%02d.png" % (o, n, d), f(d / 15., d))
