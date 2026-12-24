"""Ruby TV 2, How to Be a Politician's Wife: covers (v1: three concepts; Tomas picked A, 24 Dec; v2 after an outside audit) (rules-covers 0-2). The film's own drawings, the Ruby TV cover dressing (cover_hero_v1: gold Lilita title, the show's lockup once, small).
A SMILE!        one face, half on air, half off.   B DON'T TOUCH.   the finger, the hair, the ceiling.   C NEVER MINE.   he shakes everybody's hand; hers waits.
python3 cover_suzan_v1.py <season-2> <uptimez repo> <work dir>   (after the montage is rendered) -> ../covers/"""
from film import *
CO = os.path.abspath(os.path.join(HERE, '..', 'covers')) + '/'; os.makedirs(CO, exist_ok=True); GOLDT = (.99, .80, .25)
def title(im, t, z, y=400):
    im = ink(im, lambda c: text(c, t, 540, y, z, GOLDT, line=24))[..., :3]
    def f(c):
        x = 296
        c.arc(x, 496, 24, math.pi, 0); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        for a in range(5): q = math.pi * (1 + (a + .5) / 5); c.move_to(x + 30 * math.cos(q), 496 + 30 * math.sin(q)); c.line_to(x + 41 * math.cos(q), 496 + 41 * math.sin(q)); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
        text(c, "GOOD MORNING, RUBY!", 572, 508, 46, CREAM, line=8)
    return ink(im, f)[..., :3]
def over(im, q): a = cv2.merge([q[..., 3]] * 3); return cv2.add(cv2.multiply(q[..., :3], a, scale=1 / 255), cv2.multiply(im, 255 - a, scale=1 / 255))
def move(q, k, cx, top): return cv2.warpAffine(q, np.float32([[k, 0, cx - 540 * k], [0, k, top - 250 * k]]), (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
ROOM = cv2.GaussianBlur(cv2.resize(STUDIO[505:1450, 330:862], (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 7); ROOM[:560] = (ROOM[:560] * np.linspace(0, 1, 560)[:, None, None] + np.array(STUDIO[520, 700]) * (1 - np.linspace(0, 1, 560)[:, None, None])).astype(np.uint8)
def lampbox(im, x, y, on, word='LIVE', z=66): return ink(im, lambda c: (box(c, x, y, 236, 96, (.86, .09, .14) if on else (.16, .14, .16), 9), c.arc(x + 44, y + 48, 15, 0, 7), c.set_source_rgb(*((1, 1, 1) if on else (.36, .33, .35))), c.fill(), text(c, word, x + 142, y + 71 - (66 - z) * .36, z, (1, 1, 1) if on else (.42, .39, .41))))[..., :3]
def a(off='LIVE', z=66):
    l, r = over(ROOM, move(FIG[0], 1.0, 540, 535)), over(ROOM, move(FIG[3], 1.0, 540, 535)); g = cv2.cvtColor(cv2.cvtColor(r, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); r = np.clip(cv2.addWeighted(r, .5, g, .5, 0) * np.array([.97, .77, .70]), 0, 255).astype(np.uint8); im = l.copy(); im[500:, 540:] = r[500:, 540:]; k = np.clip((np.arange(H) - 500) / 90., 0, 1)[:, None, None]; im[:, 540:] = (l[:, 540:] * (1 - k) + r[:, 540:] * k).astype(np.uint8)
    im = ink(im, lambda c: (c.move_to(540, 545), c.line_to(540, H), c.set_source_rgb(*INK), c.set_line_width(14), c.stroke_preserve(), c.set_source_rgb(*CREAM), c.set_line_width(6.3), c.stroke()))[..., :3]
    return title(lampbox(lampbox(im, 40, 545, True), 804, 545, False, off, z), "SMILE!", 246, 444)
def b():
    im = cam(hair(TOK + .13), 1.0, 540, 0, 46, 236); f = im[300:].copy(); m = np.zeros((f.shape[0] + 2, W + 2), np.uint8)
    for p in [(4, 4), (W - 5, 4), (4, 700), (W - 5, 900), (4, 1100)]: cv2.floodFill(f, m, p, 0, (9,) * 3, (9,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    g = np.full((H, W), 255, np.uint8); g[300:] = m[1:-1, 1:-1]; ray = np.zeros((H, W, 3), np.uint8); ray[:] = (150, 196, 250); ray[(np.floor(np.arctan2(yy - 1080, xx - 560) / (math.pi / 11)) % 2) == 0] = (118, 176, 246)
    a_ = cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3), np.uint8)), (3, 3), 0)[..., None] / 255.; return title((im * (1 - a_) + ray * a_).astype(np.uint8), "DON'T TOUCH.", 158)
def c():
    """his whole picture, uncut: he shakes your hand; she stands in front, forgotten."""
    p = cv2.imread(GEM + 'you.jpg'); p = cv2.resize(p, (1449, 2576), interpolation=cv2.INTER_AREA); k = 1.05; im = cv2.warpAffine(p, np.float32([[k, 0, -11 * k], [0, k, -396 * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    e = im[620:1160, 480:1060]; hs = cv2.cvtColor(e, cv2.COLOR_BGR2HSV); blue = ((hs[..., 0] > 85) & (hs[..., 0] < 135) & (hs[..., 1] > 45)).astype(np.uint8); blue[:190] = 0; blue[290:] = 0; blue[:, :150] = 0; blue[:, 420:] = 0; v = hs[..., 2:].astype(float) / 255; a_ = cv2.GaussianBlur(blue * 255, (3, 3), 0)[..., None] / 255.; e[:] = (e * (1 - a_) + np.clip(v * np.array([52, 66, 112]), 0, 255) * a_).astype(np.uint8)
    q = np.clip(1 - (np.arange(H) - 430) / 170., 0, 1)[:, None, None]; im = (im * (1 - q) + np.array([128, 190, 236]) * q).astype(np.uint8); return title(over(im, move(FIG[3], .70, 262, 930)), "NEVER MINE.", 168)
def checks(n, im):
    d = im.copy(); o = d.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(d, .6, o, .4, 0); s = np.full((960, 1560, 3), 245, np.uint8); s[:, :540] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); s[:, 550:1090] = cv2.resize(d, (540, 960), interpolation=cv2.INTER_AREA); s[10:223, 1110:1230] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA); s[240:720, 1110:1470] = cv2.resize(im[240:1680], (360, 480), interpolation=cv2.INTER_AREA); cv2.imwrite(CO + 'cover_suzan_%s_checks.png' % n, s)
if __name__ == '__main__':
    im = a(); cv2.imwrite(CO + 'cover_suzan_A_v2.png', im); checks('A_v2', im)
