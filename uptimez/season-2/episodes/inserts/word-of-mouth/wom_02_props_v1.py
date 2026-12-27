"""Toothgate, props: the bagel (code, after the painted one of 39b; until Gemini's 48a), its tooth (39b's own pixels), the EVIDENCE tag.
    python3 wom_02_props_v1.py -> board/toothgate/props_v1.png"""
import os, math, cv2, cairo, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(os.path.join(H, "..", "..", "..")); BACK = os.path.join(S2, "gemini-orders", "s2-wom01", "back"); INK = (.085, .06, .055)


def ink(im, fn):
    h, w = im.shape[:2]; b = np.dstack([im, np.full((h, w), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, w, h, w * 4); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); return b[..., :3].copy()


def tooth():
    """39b's tooth, cut along its own outline (BGRA)."""
    q = cv2.imread(os.path.join(BACK, "39b_client_crack_B.jpg"))[900:1040, 325:450]; w = ((q.min(2) > 176) & (q.max(2).astype(int) - q.min(2) < 45)).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))); m = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    k = 6; m = cv2.GaussianBlur(cv2.resize(m.astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), (0, 0), 13) > .5; m = np.pad(m.astype(np.uint8), 40); f = np.pad(cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), ((40, 40), (40, 40), (0, 0)), mode="edge"); inn = cv2.erode(m, np.ones((25, 25), np.uint8)); f = np.where(inn[..., None] > 0, f, np.uint8((250, 247, 244)))
    out = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (63, 63))); a = cv2.GaussianBlur(out.astype(np.float32) * 255, (0, 0), 1.5); mm = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)[..., None]; f = f * mm + np.float32((22, 26, 36)) * (1 - mm); o = np.dstack([f, a]).clip(0, 255).astype(np.uint8); ys, xs = np.nonzero(out); return o[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5]


_t = []


def lay(im, r, x, y, k, deg=0):
    """an RGBA thing with its centre at x, y."""
    h, w = r.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), deg, k); M[:, 2] += (x - w / 2, y - h / 2); p = r.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; q = cv2.warpAffine(p, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA if k < .6 else cv2.INTER_CUBIC); return (im * (1 - q[..., 3:] / 255) + q[..., :3]).clip(0, 255).astype(np.uint8)


def bagel(im, x, y, r, deg=0., turn=1., tag=False, sweat=0., with_tooth=True):
    """upright, the bite at the upper right. deg: rolled clockwise; turn: 1 = flat to us, less = turned to the side."""
    a0, a1 = math.radians(-88), math.radians(-22); lw = max(3., r * .052)
    def ring(c, R):
        c.new_path(); c.arc(0, 0, R, a1, a0 + 2 * math.pi)
        for ax, ay, bx, by in ((.02, -.80, .10, -.70), (.12, -.52, .28, -.58), (.30, -.38, .44, -.46), (.46, -.24, .62, -.36), (.70, -.22, .78, -.30)):
            c.curve_to(c.get_current_point()[0], c.get_current_point()[1] + .06 * R, ax * R, ay * R, bx * R, by * R)
        c.line_to(R * math.cos(a1), R * math.sin(a1)); c.close_path()
    def fn(c):
        c.translate(x, y); c.rotate(math.radians(deg)); c.scale(turn, 1)
        c.save(); c.rectangle(-2 * r, -2 * r, 4 * r, 4 * r); c.move_to(0, 0); c.line_to(-.02 * r, -1.6 * r); c.line_to(1.6 * r, -1.6 * r); c.line_to(1.6 * r, -.44 * r); c.close_path(); c.set_fill_rule(1); c.clip(); c.set_fill_rule(0); c.translate(r * .055, r * .075); ring(c, r); c.set_source_rgb(.97, .90, .74); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()
        ring(c, r); c.set_source_rgb(.945, .635, .125); c.fill_preserve(); c.save(); c.clip(); c.arc(-r * .06, -r * .06, r * .80, 0, 7); c.set_source_rgba(.985, .73, .25, .75); c.set_line_width(r * .20); c.stroke(); c.arc(0, 0, r * .99, .3, 2.4); c.set_source_rgba(.80, .45, .06, .55); c.set_line_width(r * .17); c.stroke()
        ring(c, r); c.set_source_rgb(.99, .93, .78); c.set_line_width(r * .20)      # the crumb, only along the bite
        c.new_path(); c.move_to(r * .035, -r * .99)
        for bx, by in ((.10, -.70), (.28, -.58), (.44, -.46), (.62, -.36), (.78, -.30), (.95, -.36)): c.line_to(bx * r, by * r)
        c.stroke(); c.restore()
        ring(c, r); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        rng = np.random.default_rng(7); n = 0; pts = []
        while n < 34:
            t, q = rng.uniform(0, 2 * math.pi), rng.uniform(.42, .90); px, py = q * math.cos(t), q * math.sin(t)
            if (px > -.02 and py < -.05) or any(math.hypot(px - u, py - v) < .13 for u, v in pts): continue
            pts.append((px, py)); n += 1; c.save(); c.translate(px * r, py * r); c.rotate(rng.uniform(0, 3)); c.scale(r * .042, r * .030); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(1, .93, .66); c.fill()
        c.save(); c.scale(1, .86); c.arc(0, 0, r * .235, 0, 7); c.restore(); c.set_source_rgb(.80, .45, .08); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    q = ink(im, fn); hole = np.zeros(im.shape[:2], np.float32); cv2.ellipse(hole, (int(x), int(y + r * .03)), (max(1, int(r * .165 * turn)), int(r * .125)), deg, 0, 360, 1, -1, cv2.LINE_AA); q = (q * (1 - hole[..., None]) + im * hole[..., None]).astype(np.uint8)
    if with_tooth:
        if not _t: _t.append(tooth())
        T = _t[0]; d = math.radians(deg); u, v = .47 * turn, -.62; q = lay(q, T, x + r * (u * math.cos(d) - v * math.sin(d)), y + r * (u * math.sin(d) + v * math.cos(d)), r * .56 / T.shape[0], -deg - 14)
    if sweat:
        def dr(c):
            for px, py, z in ((-.62, -.42, 1.), (-.30, -.74, .8), (-.80, .16, .75), (.62, .30, .9), (.16, .72, .7))[:max(1, round(sweat * 5))]:
                c.save(); c.translate(x + px * r, y + py * r); s = r * .10 * z; c.move_to(0, -1.7 * s); c.curve_to(.3 * s, -.8 * s, s, -.2 * s, s, .5 * s); c.arc(0, .5 * s, s, 0, math.pi); c.curve_to(-s, -.2 * s, -.3 * s, -.8 * s, 0, -1.7 * s); c.set_source_rgb(.66, .87, .98); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(3, r * .03)); c.stroke(); c.arc(-.35 * s, .55 * s, .22 * s, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        q = ink(q, dr)
    return evidence(q, x - r * .16, y + r * .20, r) if tag else q


def evidence(im, x, y, r):
    """the police tag, tied through the hole: a tooth and one word."""
    w, h = r * 1.22, r * .60; tx, ty = x - r * .72, y + r * .52
    def fn(c):
        c.move_to(x + r * .14, y - r * .12); c.curve_to(x, y + r * .2, tx + w * .5, ty - r * .2, tx + w * .08, ty + h * .42); c.set_source_rgb(*INK); c.set_line_width(r * .045); c.stroke_preserve(); c.set_source_rgb(.93, .88, .78); c.set_line_width(r * .018); c.stroke()
        c.save(); c.translate(tx, ty); c.rotate(.09); c.move_to(h * .22, 0); c.line_to(w, 0); c.line_to(w, h); c.line_to(h * .22, h); c.line_to(0, h * .72); c.line_to(0, h * .28); c.close_path(); c.set_source_rgb(.98, .93, .80); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * .036); c.stroke(); c.arc(h * .20, h * .5, h * .075, 0, 7); c.fill()
        c.select_font_face("Lilita One"); c.set_font_size(h * .33); e = c.text_extents("EVIDENCE"); c.move_to(h * .36 + (w - h * .42 - e.width) / 2 - e.x_bearing, h * .87); c.set_source_rgb(.76, .08, .12); c.show_text("EVIDENCE"); c.restore()
    q = ink(im, fn)
    if not _t: _t.append(tooth())
    return lay(q, _t[0], tx + w * .56, ty + h * .32, h * .46 / _t[0].shape[0], 0)


if __name__ == "__main__":
    im = np.full((1100, 2200, 3), (225, 235, 225), np.uint8); im = bagel(im, 380, 430, 300, tag=True); im = bagel(im, 1080, 400, 250, sweat=1); im = bagel(im, 1640, 400, 250, deg=65); im = bagel(im, 2040, 400, 250, turn=.45); q = cv2.imread(os.path.join(BACK, "39b_client_crack_B.jpg"))[860:1180, 150:560]; im[790:1090, 1000:1384] = cv2.resize(q, (384, 300)); im = bagel(im, 1600, 930, 60); im = bagel(im, 1800, 930, 34)
    cv2.imwrite(os.path.join(H, "board", "toothgate", "props_v1.png"), im)
