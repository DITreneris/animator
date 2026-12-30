"""S2 E04 The First Contract: covers v1, three ideas (docs/rules-covers.md 0-2), from the film's own figures on a plain red wall, never a frame of the cut.
The season's gold title (ruby-tv/cover_hero_v1.py title(): Lilita One, GOLD, INK, 22 px line), as E01-E05.
  A  THAT'S STANDARD.   Benny wound in the contract like a mummy, Don smug beside him (Don's line; the picture denies it)
  B  I'M RIGHT HERE.    Benny with both arms up, three people walk past and read their phones (Benny's line)
  C  NOT HERE.          Don says it to a man who stands right here, a hand on his chest (Don's line)
  python3 cover_e04_v1.py [out dir]"""
import os, sys, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import e04_film_v2 as F
T, M, BH = F.T, F.M, F.BH; W, H = 1080, 1920; OUT = sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else os.path.join(HERE, "covers"); GOLD, INK = (.99, .80, .25), (.13, .07, .07)


def wall(top=(52, 44, 196), low=(34, 26, 138)):
    q = np.linspace(0, 1, H)[:, None, None]; g = (np.float32(top) * (1 - q) + np.float32(low) * q) * np.ones((1, W, 1)); l = np.exp(-(((M.XX - 540) / 620) ** 2 + ((M.YY - 1000) / 700) ** 2))[..., None]; return np.clip(g + l * np.float32([26, 34, 44]), 0, 255).astype(np.uint8)
def title(im, text, size=190, y=410):
    s, c = M.surf(); c.select_font_face("Lilita One"); c.set_font_size(size); e = c.text_extents(text); assert e.width < 1000, (text, e.width); c.move_to((W - e.x_advance) / 2, y); c.text_path(text); c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill(); return M.over(im, s)
def benny(pose, no, cx, top, capw, mirror=False, deg=0.):
    """-> layer; the cap at cx, top, capw wide"""
    if no is None: s = M.pose(pose, mirror) if isinstance(pose, str) else BH.cut(*pose, mirror=mirror); hx, ht, hw = BH.hat(s); L = M.pm(s)
    else: hd, bd, hx, ht, hw, ch = T.parts(pose, no, mirror); hd = cv2.warpAffine(hd, M.rot(hx, ch - .12 * hw, deg), (hd.shape[1], hd.shape[0])); L = hd + bd * (1 - hd[..., 3:] / 255)
    a = L[..., 3:].copy(); e = cv2.erode(a, np.ones((5, 5), np.uint8))[..., None]; L = L * np.divide(e, a, out=np.zeros_like(a), where=a > 1)                 # the sheet's light rim off
    L = np.vstack([L, np.repeat(L[-6:-5], 900, 0)]); k = capw / hw; return inked(cv2.warpAffine(L, np.float32([[k, 0, cx - hx * k], [0, k, top - ht * k]]), (W, H), flags=cv2.INTER_CUBIC).clip(0, 255))
def don(pose, no, x, y, hw, mirror=True):
    c, X, Y, R = F.don(pose, no); L = M.pm(c); L = np.vstack([L, np.repeat(L[-3:-2], 700, 0)]); s = hw / (2 * R); A = np.float32([[-s, 0, x + X * s], [0, s, y - Y * s]]) if mirror else np.float32([[s, 0, x - X * s], [0, s, y - Y * s]]); return cv2.warpAffine(L, A, (W, H), flags=cv2.INTER_CUBIC).clip(0, 255)
def shade(im, L, dx=14, dy=16):
    a = cv2.GaussianBlur(cv2.warpAffine(L[..., 3], np.float32([[1, 0, dx], [0, 1, dy]]), (W, H)), (0, 0), 12)[..., None] / 255 * .30; return M.comp((im * (1 - a)).astype(np.uint8), L)


def inked(L, w=7):
    """the ragged cut goes under one even ink line"""
    m = (L[..., 3] > 128).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); f = lambda q: np.clip((cv2.GaussianBlur(q.astype(np.float32), (0, 0), 2.6) - .5) * 3 + .5, 0, 1)[..., None]
    inn = f(cv2.erode(m, cv2.getStructuringElement(2, (w, w)))); out = f(cv2.dilate(m, cv2.getStructuringElement(2, (5, 5)))); a = np.maximum(L[..., 3:], 1e-3) / 255; rgb = np.where(L[..., 3:] > 8, L[..., :3] / a, 0).clip(0, 255) * inn + np.float32([24, 18, 30]) * (1 - inn); return np.dstack([rgb * out, out * 255]).astype(np.float32)
def coil(cx, R, y0, pitch, half, turns):
    """the contract wound round a body: (behind, in front) as layers; print and signature lines on the front bands"""
    out = []; N = 60; P = lambda a: (cx + R * math.cos(a) * (1 + .06 * math.sin(a * .5)), y0 + pitch * a / (2 * math.pi) + 34 * math.sin(a))
    for front in (False, True):
        s, c = M.surf()
        for i in range(turns):
            a0 = 2 * math.pi * i + (0 if front else math.pi) - .04; q = [P(a0 + (math.pi + .08) * j / N) for j in range(N + 1)]; c.move_to(q[0][0], q[0][1] - half); [c.line_to(x, y - half) for x, y in q]; [c.line_to(x, y + half) for x, y in q[::-1]]; c.close_path(); c.set_source_rgb(*((.99, .95, .86) if front else (.78, .70, .60))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(1); c.stroke()
            if front:
                for r, (u0, u1) in enumerate(((.10, .88), (.12, .80), (.10, .90), (.12, .62))):
                    yy = (-.52 + .34 * r) * half
                    if i == turns - 1 and r > 1: continue
                    for j in range(int(u0 * N), int(u1 * N) + 1): x, y = q[j]; (c.move_to if j == int(u0 * N) else c.line_to)(x, y + yy)
                    c.set_source_rgb(.60, .55, .50); c.set_line_width(8); c.set_line_cap(1); c.stroke()
        out.append(F.np.ndarray((H, W, 4), np.uint8, (s.flush(), s.get_data())[1]).astype(np.float32).copy())
    return out, P
def seal(im, x, y, q):
    s, c = M.surf()
    for d in (-1, 1): c.move_to(x + d * q * .15, y); c.line_to(x + d * q * .95, y + q * 1.9); c.line_to(x + d * q * .5, y + q * 1.6); c.line_to(x + d * q * .1, y + q * 1.95); c.close_path(); c.set_source_rgb(.72, .10, .12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for i in range(32): a = i * math.pi / 16; k = q * (1.12 if i % 2 else .94); (c.line_to if i else c.move_to)(x + k * math.cos(a), y + k * math.sin(a))
    c.close_path(); c.set_source_rgb(.86, .14, .15); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.arc(x, y, q * .62, 0, 7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); return M.over(im, s)
def cover_a():
    im = wall(); (bk, fr), P = coil(735, 322, 1400, 196, 74, 3); b = benny(("bodies_v2/benny_09-16.jpg", 1, 2, 4, 2), None, 735, 700, 310); im = M.comp(im, bk); im = shade(im, b); im = shade(im, fr, 4, 16)
    im = seal(im, 930, 1585, 62); im = shade(im, don("calm", 84, 300, 1262, 566, True)); im = title(im, "THAT'S", 185, 400); return title(im, "STANDARD.", 185, 580)
def person(im, who, k, x, feet, h, flip=False):
    q, s0 = M.cells(who)[k]; a = q[..., 3] > 128; ys, xs = np.nonzero(a); q = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = q[:, ::-1] if flip else q; s = h / q.shape[0]; return shade(im, inked(cv2.warpAffine(q.copy(), np.float32([[s, 0, x - q.shape[1] * s / 2], [0, s, feet - h]]), (W, H), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA).clip(0, 255), 5))
def cover_b():
    im = shade(wall(), benny("up", None, 540, 620, 290)); im = person(im, "suit", 3, 905, 2130, 1000, False); im = person(im, "hipster", 0, 175, 2150, 1010, True); im = person(im, "zoe", 2, 545, 2230, 1000); im = title(im, "I'M RIGHT", 190, 400); return title(im, "HERE.", 190, 580)
def cover_c():
    im = shade(wall(), benny("chest", 16, 770, 660, 330, deg=3)); im = shade(im, don("calm", 88, 330, 1172, 640, True)); return title(im, "NOT HERE.", 215, 490)


def checks(n, im):
    z = im.copy().astype(np.float32); z[:240] = z[:240] * .5 + np.float32([200, 120, 255]) * .5; z[1670:] = z[1670:] * .5 + np.float32([80, 80, 255]) * .5; z[760:1670, 940:] = z[760:1670, 940:] * .5 + np.float32([60, 170, 255]) * .5; f = lambda q, w, h: cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); s = f(im, 120, 213); bg = np.full((960, 1700, 3), 244, np.uint8)
    bg[:, :540] = f(im, 540, 960); bg[:, 560:1100] = f(z.astype(np.uint8), 540, 960); bg[20:446, 1130:1370] = cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST); bg[20:233, 1400:1520] = s; bg[470:950, 1130:1490] = f(im[240:1680], 360, 480); cv2.imwrite(os.path.join(OUT, "cover_hero_%s_checks.png" % n), bg); return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); Q = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)): im = fn(); cv2.imwrite(os.path.join(OUT, "cover_e04_%s_v1.png" % n), im); Q.append(checks("e04_" + n, im))
    cv2.imwrite(os.path.join(OUT, "cover_e04_ABC_feed.png"), np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in Q]))
