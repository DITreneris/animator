"""Ruby TV 3, LOST COUNT: cover concepts from the film's own drawings, in Ruby TV 1's dressing (orange rays, gold Lilita).
python3 covers.py <season-2> <uptimez repo> <work dir>"""
import os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/film.py').read().split("\nif __name__")[0])
CO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/covers/'
YR, XR = np.mgrid[0:H, 0:W]
def rays(cx, cy): o = np.zeros((H, W, 3), np.uint8); o[:] = (112, 160, 246); o[(np.floor(np.arctan2(YR - cy, XR - cx) / (math.pi / 11)) % 2) == 0] = (84, 130, 238); return cv2.GaussianBlur(o, (3, 3), 0)
def title(im, T):
    def g(c):
        c.select_font_face("Lilita One", 0, 0); c.set_line_join(1)
        for t, x, y, z in T:
            c.set_font_size(z); e = c.text_extents(t); c.move_to(x - e.width / 2 - e.x_bearing, y); c.text_path(t); c.set_source_rgb(.15, .11, .09); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(.99, .80, .25); c.fill()
    return over_(im, lam(g))
def sc(q, k, x, y): return cv2.warpAffine(q, np.float32([[k, 0, x], [0, k, y]]), (W, H), flags=cv2.INTER_CUBIC)
def at(k, x, y, f): return lam(lambda c: (c.translate(x, y), c.scale(k, k), f(c)))
def desk_(im, y):
    def g(c): c.rectangle(-20, y, W + 40, H); c.set_source_rgb(.235, .135, .09); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.rectangle(-20, y + 92, W + 40, 14); c.set_source_rgb(.72, .55, .20); c.fill()
    return over_(im, lam(g))
def A(k=1.06, rx=-578, dy=1690):
    """WHOOPS.: the finger up, the tower coming down beside her, eyes at us."""
    im = rays(540, 1000); s = 1.2; F_ = lambda over: at(s, 800 - tx * s, dy + 6 - TY * s, lambda c: (c.translate(tx - TX, 0), F2.draw(c, .30, over=over)))
    im = over_(im, F_(False)); D = math.radians; o = r2.draw(D(38), D(-78), r2.a0[2] + D(-60), 0., POSE['I']); im = over_(im, cv2.warpAffine(o, np.float32([[k, 0, rx], [0, k, dy + 120 * k - 1500 * k]]), (W, H), flags=cv2.INTER_CUBIC))
    im = desk_(im, dy); im = over_(im, F_(True))
    im = over_(im, lam(lambda c: [(c.save(), c.translate(x, y), c.scale(1.3, 1.3), MT.note(c, 0, 0, a, 1., t, b), c.restore()) for x, y, a, t, b in ((940, 640, .5, .75, 9), (690, 800, -.45, .6, -9), (640, 1800, .3, .7, 8), (930, 1830, -.4, .8, -8))])); return title(im, [("WHOOPS.", 540, 440, 206)])
def B(k=1.5):
    """LOST COUNT: Father behind the pile, one eyebrow up."""
    im = rays(540, 1000); q = dl(ONE, -170, br=1.); im = over_(im, sc(q, k, 540 - 605 * k, 1010 - 800 * k)); z = 1.75
    im = over_(im, at(z, 540 - 668 * z, 1850 - TY * z, lambda c: HEAP.draw(c, 9))); im = over_(im, lam(lambda c: (c.translate(540, 2040), c.scale(-z, z), c.translate(-668, -TY), HEAP.draw(c, 9)))); im = over_(im, at(z, 60 - 668 * z, 1990 - TY * z, lambda c: HEAP.draw(c, 9))); return title(im, [("LOST", 540, 422, 188), ("COUNT", 540, 602, 188)])
def C_(k=1.08):
    """WHOSE MONEY?: he looks at her tower, she looks at us."""
    oy = 1000 - 860 * k; im = rays(540, 1000); im = over_(im, sc(dl(ONE, -170, eye=(-17, 3)), k, 812 - 605 * k, oy + 24)); ruby_at(0.); o = np.zeros((1500, 1920, 4), np.uint8); o[420:] = RIG.body; s = RK * k
    im = over_(im, cv2.warpAffine(o, np.float32([[s, 0, 38 + AT1[0] * k], [0, s, oy + (AT1[1] - 1500 * RK) * k]]), (W, H), flags=cv2.INTER_CUBIC)); im = desk_(im, TY * k + oy - 10); im = over_(im, at(1.2, 505 - TX * 1.2, 1690 - TY * 1.2, lambda c: MT.tower(c, TX, TOP))); return title(im, [("WHOSE", 540, 430, 194), ("MONEY?", 540, 618, 194)])
def rays2(cx, cy, q=.8):
    """the same rays, a fifth weaker, their middle behind the heads."""
    a, b = np.array((112, 160, 246.)), np.array((84, 130, 238.)); m = (a + b) / 2; o = np.zeros((H, W, 3), np.uint8); o[:] = m + (a - m) * q; o[(np.floor(np.arctan2(YR - cy, XR - cx) / (math.pi / 11)) % 2) == 0] = m + (b - m) * q; return cv2.GaussianBlur(o, (3, 3), 0)
def C2(k=1.2):
    """WHOSE MONEY? v2 (audit, 25 Dec): he eyes her, one eyebrow up; she smiles at us; the tower leans; bigger faces, half the table."""
    global SMQ; oy = 62; im = rays2(540, 860); im = over_(im, sc(dl(ONE, -170, br=1., eye=(-18, -11)), k, 806 - 605 * k, oy + 4)); s = RK * k / HK; SMQ = 1.
    low = RIG.body.copy(); low[:500] = 0; up = BA.copy(); up[int(520 * HK):] = 0; s1 = RK * k; im = over_(im, cv2.warpAffine(low, np.float32([[s1, 0, 38 + AT1[0] * k], [0, s1, oy + (AT1[1] - 1080 * RK) * k]]), (W, H), flags=cv2.INTER_CUBIC))      # the clean face over her armless body
    im = over_(im, cv2.warpAffine(np.dstack([looks(*US), up]), np.float32([[s, 0, 38 + AT1[0] * k], [0, s, oy + (AT1[1] - 1080 * RK) * k]]), (W, H), flags=cv2.INTER_AREA)); im = np.ascontiguousarray(im[..., :3])
    for x, y in ((193, 1331), (290, 1331)): cv2.circle(im, (x, y), 7, tuple(int(v) for v in RIG.sk), -1, cv2.LINE_AA)
    I_ = tuple(int(255 * v) for v in INK[::-1]); [cv2.line(im, a, b, I_, 8, cv2.LINE_AA) for a, b in (((147, 1318), (197, 1313)), ((284, 1313), (332, 1321)), ((197, 1296), (197, 1322)), ((284, 1307), (284, 1322)))]; cv2.circle(im, (225, 1297), 6, I_, -1, cv2.LINE_AA)      # her neck's own line, the old microphone's specks gone
    dy = TY * k + oy - 22; im = desk_(im, dy); g = 1.16
    im = over_(im, lam(lambda c: (c.translate(520, dy + 36), c.scale(g, g), MT.slip(c, 0, 0, 58, -240, 23)))); return title(im, [("WHOSE", 540, 440, 200), ("MONEY?", 540, 634, 200)])
def checks(im):
    d = im.copy(); o = d.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(d, .6, o, .4, 0); f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA); s = np.full((760, 430, 3), 245, np.uint8)
    s[10:650, 10:370] = f(d, (360, 640)); return s, f(im, (120, 213)), f(im[240:1680], (180, 240))
if __name__ == '__main__':
    os.makedirs(CO, exist_ok=True); R = []; Q = []
    for n, f in ((('C2', C2),) if len(sys.argv) < 5 else (('A', A), ('B', B), ('C', C_))):
        i = np.ascontiguousarray(f()[..., :3]); cv2.imwrite(CO + ('cover_dad_%s_v1.png' % n).replace('C2_v1', 'C_v2'), i); g = cv2.resize(i, (540, 960), interpolation=cv2.INTER_AREA); cv2.putText(g, n, (18, 60), 0, 1.8, (30, 30, 30), 5, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=(245,) * 3)); d, a, b = checks(i); s = np.full((400, 556, 3), 245, np.uint8); s[20:233 + 0, 10:130] = a; s[20:260, 145:325] = b; e = cv2.resize(d[10:650, 10:370], (203, 360), interpolation=cv2.INTER_AREA); s[20:380, 340:543] = e; Q.append(s)
    cv2.imwrite(W_ + '/cov.png', np.vstack([np.hstack(R), np.hstack(Q)]))
