"""E03 1a, work frame v3 (Tomas 25 Dec: "Ruby's arm has bad anatomy, Gemini cannot fix it"). The cause was ours: the bottle stood too close to
her shoulder, so the arm folded back on itself. Now, as in her champagne library C r2c2 (seated, a glass held out): elbow low beside her, forearm
forward and up, the bottle away from the body; his glass before his own chest, held by his near arm.   python3 e03_pour_v3.py <out.png>"""
import math, sys
import e03_board_v2 as B, e03_cast as K, e03_terrace_evening as E


def limb(c, P, w0, w1, w2, col, lw=1.0, bend=.32):
    """one soft arm: shoulder, elbow, wrist; widths there; a rounded elbow (a curve through it, no corner)."""
    (sx, sy), (ex, ey), (hx, hy) = P; pts = []
    a = (ex + (sx - ex) * bend, ey + (sy - ey) * bend); b = (ex + (hx - ex) * bend, ey + (hy - ey) * bend)
    for i in range(12): t = i / 12; pts.append((sx + (a[0] - sx) * t, sy + (a[1] - sy) * t, w0 + (w1 - w0) * t))
    for i in range(16): t = i / 16; u = 1 - t; pts.append((u * u * a[0] + 2 * u * t * ex + t * t * b[0], u * u * a[1] + 2 * u * t * ey + t * t * b[1], w1))
    for i in range(13): t = i / 12; pts.append((b[0] + (hx - b[0]) * t, b[1] + (hy - b[1]) * t, w1 + (w2 - w1) * t))
    L, R = [], []
    for i, (x, y, w) in enumerate(pts):
        p, q = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; d = math.hypot(q[0] - p[0], q[1] - p[1]); nx, ny = -(q[1] - p[1]) / d, (q[0] - p[0]) / d; L.append((x + nx * w / 2, y + ny * w / 2)); R.append((x - nx * w / 2, y - ny * w / 2))
    c.new_path(); [c.line_to(*q) for q in L + R[::-1]]; c.close_path(); c.set_source_rgb(*col); c.fill(); c.set_line_join(1); c.set_line_cap(1)
    for side in (L, R): c.new_path(); [c.line_to(*q) for q in side]; E.ink(c, lw)


def frame(out):
    s = B.Shot((431, 388, 3.3)); w = lambda X, Y: ((X / 2 - 270) / 3.3 + 431, (Y / 2 - 480) / 3.3 + 388); gx, gy = w(850, 1000)
    s.people(rub=dict(tl=(389, 397), face="onair", skip=1), cli=dict(face="warm", look=(-.9, -.35), tr=(gx + 11, gy + 2), jobs=("quiet", "none"), el=("low", "out"))); c = s.c
    E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5); s.arm("ruby", -1)
    limb(c, (w(160, 640), w(172, 800), w(232, 930)), 10.6, 10.6, 7.4, K.SKR, 1.15); X, Y = w(158, 622); c.new_path(); c.move_to(X + 7, Y - 6); c.curve_to(X, Y - 9, X - 7, Y - 5, X - 7.5, Y + 6); c.line_to(X + 6.5, Y + 8); c.close_path(); c.set_source_rgb(.902, .804, .541); c.fill_preserve(); E.ink(c, 1.1)
    X, Y = w(222, 906); c.save(); c.translate(X, Y); c.rotate(1.15); K.HS.watch(s.k, 0, 0, .5); c.restore()
    s.arm("client", 1); x, y = gx, gy; B.wrap(c, x, y, math.pi / 2, 1, "back", .42, 27, K.CO.SKIN); E.glass(c, x, y + 12, 1.15, 0, 4); B.wrap(c, x, y, math.pi / 2, 1, "front", .42, 27, K.CO.SKIN)
    sh, el, wr = w(424, 622), w(486, 850), w(636, 796); limb(c, (sh, el, wr), 11.8, 10.2, 7.2, K.SKR, 1.15)
    X, Y = w(424, 618); c.new_path(); c.move_to(X - 9, Y - 5); c.curve_to(X - 2, Y - 10, X + 8, Y - 6, X + 9.5, Y + 5); c.line_to(X - 5.5, Y + 9.5); c.curve_to(X - 7, Y + 4, X - 8, Y, X - 9, Y - 5); c.close_path(); c.set_source_rgb(.902, .804, .541); c.fill_preserve(); E.ink(c, 1.1)   # the dress's cap sleeve
    bx, by = w(676, 772); a = 132; ax = math.radians(a) + math.pi / 2
    B.wrap(c, bx, by, ax, 1, "back"); m = E.bottle(c, bx + 4, by + 5, a, 1.0); B.wrap(c, bx, by, ax, 1, "front", nail=K.NAIL_R)
    hx, hy = gx + 4, gy - 3; E.stream(c, m[0], m[1], hx + 1, hy - 5, 2.8, 2, .7); B.wet(c, hx, hy)
    s.frame(); E.camera(c, True); s.surf.write_to_png(out); print("bottle mouth", [round(2 * v) for v in s.px(*m)] if 0 else m)


if __name__ == "__main__": frame(sys.argv[1])
