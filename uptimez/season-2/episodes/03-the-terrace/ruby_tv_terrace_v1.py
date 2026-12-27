"""Ruby TV: the same evening as she tells it. 18.0 s, 9 bars at 120 BPM, 270 drawings on twos. His paintings, moved; the show's frame stays still over them.
  E02_CUT=<E02 cut> python3 ruby_tv_terrace_v1.py <dir> [shot ...] | list"""
import e03_film_v1 as M
from e03_film_v1 import *
import e03_two_versions_v1 as T
K = T.K; HEAD = K.HEAD
CUTS = [("1", 0, 15), ("2", 15, 22), ("3", 37, 16), ("4", 53, 25), ("3b", 78, 17), ("5", 95, 20), ("pow", 115, 11), ("6", 126, 20), ("7", 146, 22), ("8", 168, 24), ("9", 192, 25), ("10", 217, 28), ("11", 245, 25)]
SAY["forgive"] = ("I forgive her.", "10", 5)
def show(im, on=True): im = im.copy(); im[:240] = HEAD; return K.live(im, on)
@once
def base(n):
    G4 = lambda f: T.R("4_fight/" + f + ".jpg"); keep = K.live; K.live = lambda im, *a, **k: im
    try:
        if n[0] == "R": return K.ruby(n, head=False)
        return {"wine": lambda: T.full(G4("wine_in_face")), "close": lambda: T.view(G4("wine_in_face"), 560, 960, 900), "card": lambda: T.full(T.R("3_card/take_picked.jpg")), "naps": lambda: T.full(T.R("5_spoon/napkins_thrown_shock.jpg")), "flirt": lambda: T.full(T.clean("flirt_sofia_boils")), "pow": lambda: T.full(T.clean("pow")), "shout": lambda: T.view(G4("shout_napkin"), 560, 1010, 1060), "hug": lambda: T.full(T.clean("cry_hug")), "near": lambda: T.view(T.clean("cry_hug"), 1000, 970, 760)}[n]()
    finally: K.live = keep
S = math.sin
def shake(d, a): return a * math.exp(-.3 * d) * S(d * 2.6), a * .7 * math.exp(-.3 * d) * math.cos(d * 3.1)
def wine(im, d, k=1.):
    """a glass of it in her face: the splash still travels, drops fall."""
    j = settle(d, 26 * k, 1.5, .3); return bend(im, (ell(700, 690, 230, 220, 60), 690, 900, .28 * j, .5 * j, 0), (ell(235, 800, 190, 190, 40), 250, 980, -.12 * j + 1.2 * S(d * .9), .3 * j, 0), (ell(510, 900, 90, 90, 40), 420, 960, -.4 * j, 0, 0), (ell(985, 850, 70, 100, 30), 960, 960, 5 * S(d * 1.3), 0, 0), (ell(240, 890, 70, 45, 20), 240, 860, 0, 0, 0, 1, 1 + .14 * abs(S(d * .9))))
def drops(im, d, L): return draw(im, lambda c: [fall(c, x, y, d + o, 24, r, 2.6) for x, y, r, o in L])
def s1(d): im = drops(wine(base("close"), d), d, ((640, 930, 13, 3), (800, 900, 11, 9), (720, 1010, 12, 0))); x, y = shake(d, 16); return show(cam(im, 1040 - 5 * d, 545 + x, 950 + y))
def s2(d):
    im = base("R25"); j = settle(d, 16, 1.2, .25); im = bend(im, (poly(((-20, 270), (540, 270), (560, 1200), (430, 1340), (100, 1340), (-20, 1100)), 60), 285, 1340, .05 * j + .35 * S(d * .5), 0, 0), (ell(270, 520, 260, 260, 60), 280, 780, 2.2 * S(max(0, d - 6) * 1.25) * (6 < d < 19), 0, -.5 * j)); return show(cam(im, keys(d, (0, 1080), (21, 860)), keys(d, (0, 540), (21, 440)), keys(d, (0, 960), (21, 800))))
SOF, RUB, CLI = (240, 690, 150, 140, 40), (505, 610, 130, 130, 26), (865, 660, 125, 130, 34)
def s3(d):
    im = base("card"); im = bend(im, (ell(*SOF), 240, 800, 1.2 * S(d * .4), 0, 0), (ell(*RUB), 520, 720, 1.2 * S(d * .36 + 2), 0, 0), (ell(*CLI), 860, 790, 1.2 * S(d * .38 + 4), 0, keys(d, (0, -6), (7, 5))), (poly(((760, 880), (930, 880), (960, 990), (740, 990)), 26), 850, 960, 0, 0, keys(d, (0, 14), (6, 0)))); return show(cam(im, 1000, 540, 890))
def s4(d):
    im = base("flirt"); a = 3 * S(d * .42); t = keys(d, (4, 0), (20, 1)); q = t * 5 * S(d * 2.9)
    im = bend(im, (poly(((400, 480), (640, 480), (700, 440), (880, 460), (1040, 760), (1040, 960), (420, 960)), 50), 700, 1000, a * .5, 0, 0), (ell(545, 610, 120, 120, 20), 560, 740, a * .6, 0, 0), (ell(745, 590, 100, 130, 20), 780, 720, -a * .7, 0, 0), (ell(240, 690, 145, 140, 36), 240, 800, 0, q, 0, 1 + .05 * t, 1 + .05 * t)); red = np.zeros_like(im); red[..., 2] = 255; m = ell(235, 700, 118, 88, 40) * .30 * t * (.8 + .2 * S(d * 1.4))
    sk = (im[..., 2] > 150) & (im[..., 0] > 60) & (im[..., 0] < 175); im = mix(im, red, m * sk); return show(cam(im, keys(d, (0, 1080), (24, 900)), keys(d, (0, 560), (24, 450)), keys(d, (0, 960), (24, 850))))
NAP = ((112, 385, 52, 74, 0), (250, 335, 78, 48, 3), (402, 362, 62, 64, 1), (530, 370, 66, 54, 4), (300, 510, 72, 82, 2), (512, 508, 82, 46, 5), (714, 510, 80, 72, 1))
def s3b(d):
    im = base("naps"); u = min(1, d / 5.); L = [(ell(x, y, rx, ry, 16), x, y, 9 * S(d * .55 + p), 5 * S(d * .5 + p), -10 * (1 - ss(u)) + 1.4 * max(0, d - 5) - 5) for x, y, rx, ry, p in NAP[1:4] + NAP[6:]]
    L += [(ell(230, 690, 130, 110, 16), 240, 790, 2.4 * S(d * 1.2), 0, -4 * abs(S(d * 1.2))), (ell(545, 640, 90, 70, 22), 540, 700, 0, 2.5 * S(d * 2.6), 0)]; im = bend(im, *L); x, y = shake(d, 9); return show(cam(im, 790, 380 + x, 790 + y))
def s5(d):
    im = base("pow"); j = settle(d, 26, 1.7, .22); x, y = shake(d, 30)
    im = bend(im, (ell(250, 690, 150, 140, 34), 250, 830, 3 * S(d * 1.7) * math.exp(-.08 * d), 0, .3 * j, 1, 1 + .02 * abs(S(d * 1.3))), (ell(140, 985, 60, 90, 20), 140, 1060, .5 * j, 0, -.6 * abs(j)), (ell(335, 940, 50, 80, 18), 330, 1010, -.5 * j, 0, -.6 * abs(j)), (ell(865, 1015, 55, 85, 20), 850, 1080, .5 * j, 0, -.5 * abs(j)), (ell(560, 1040, 110, 70, 16), 560, 1050, .3 * j, 0, 0, 1 + .012 * abs(j), 1 + .012 * abs(j)), (ell(620, 620, 110, 115, 20), 620, 730, 0, 2.6 * S(d * 2.6), -.3 * j), (ell(905, 590, 95, 125, 20), 910, 730, 0, 0, -.5 * j), (ell(275, 760, 62, 42, 16), 275, 740, 0, 0, 0, 1, 1 + .16 * abs(S(d * 1.1)))); return show(cam(im, keys(d, (0, 860), (3, 960), (19, 1000)), 520 + x, 860 + y))
@once
def panes():
    """the block's dark windows, to be woken."""
    a = sky()[1]; h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); m = ((g < 72) & (g > 28)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4); r = np.random.default_rng(4); o = np.zeros(a.shape[:2], np.uint8)
    for i in range(1, n):
        x, y, w, t, s = st[i]
        if 90 < s < 2600 and .55 < s / (w * t) and .35 < w / t < 1.6 and r.random() < .55: o[lab == i] = 1 + int(r.integers(0, 5))
    return a, o
def burst(c, k, x, y, rot=-.09):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.new_path()
    for i in range(28): r = (430, 300)[i % 2] * (1 + .10 * S(i * 2.3)); a = i * math.pi / 14; c.line_to(r * 1.12 * math.cos(a), r * .72 * math.sin(a))
    c.close_path(); c.set_source_rgb(1, .93, .62); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); c.select_font_face("Lilita One", 0, 0); c.set_font_size(270); e = c.text_extents("POW!"); c.move_to(-e.width / 2 - e.x_bearing, 92); c.text_path("POW!"); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgb(.98, .74, .14); c.fill(); c.restore()
def spow(d):
    a, o = panes(); on = (o > 0) & (o <= max(0, d - 2)); b = a.copy(); b[on] = (120, 214, 255); x, y = shake(d, 46); s = AF[0][0]; w = 1449 - 22 * d; z = W / w; im = cv2.warpAffine(b, np.float32([[z, 0, 540 - (724 + x) * z], [0, z, 960 - (1240 + y) * z]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    return show(draw(im, lambda c: burst(c, keys(d, (0, .55), (2, 1.12), (4, 1.)) + .02 * S(d * 1.7), 540, 1010)))
def s6(d):
    """once more, slowly: she likes this part."""
    z = 900 / 1449. * 1.0; im = drops(wine(base("close"), d * .55, 1.2), d * .5, ((640, 930, 13, 3), (800, 900, 11, 9), (720, 1010, 12, 0))); return show(cam(im, keys(d, (0, 620), (19, 760)), keys(d, (0, 690), (19, 640)), keys(d, (0, 720), (19, 800))))
def s7(d):
    im = base("shout"); p = abs(S(d * .85)); im = bend(im, (ell(265, 740, 200, 190, 44), 270, 920, -2.4 * p, 7 * p, 3 * p), (ell(300, 850, 64, 48, 18), 300, 815, 0, 0, 0, 1 + .05 * p, 1 + .22 * p), (ell(570, 905, 75, 60, 28), 500, 990, 6 * S(d * 1.7), 0, 0), (ell(745, 790, 62, 100, 22), 780, 880, 0, 5 * S(d * .9), 5 * math.cos(d * .9)), (ell(655, 640, 120, 150, 26), 670, 830, 1.4 * S(d * .5) + 1.5 * p, 0, 0)); return show(cam(im, keys(d, (0, 1040), (21, 900)), keys(d, (0, 520), (21, 455)), keys(d, (0, 940), (21, 860))))
def s8(d):
    im = base("hug"); b = 5 * abs(S(d * .75)); im = bend(im, (poly(((540, 540), (980, 540), (1040, 930), (520, 930)), 40), 760, 960, .9 * S(d * .4), 0, 0), (ell(670, 660, 112, 110, 18), 690, 770, 0, 0, b), (ell(220, 530, 110, 110, 40), 230, 640, keys(d, (3, 0), (8, -3), (16, -3), (21, 2)), 0, 0)); return show(cam(im, keys(d, (0, 1080), (23, 960)), keys(d, (0, 540), (23, 590)), keys(d, (0, 960), (23, 900))))
def s9(d):
    im = base("near"); b = 9 * abs(S(d * .75)); im = bend(im, (ell(390, 740, 215, 240, 26), 420, 950, 0, 0, b), (ell(400, 850, 68, 40, 18), 400, 830, 0, 0, 0, 1, 1 + .16 * abs(S(d * .75))), (ell(785, 740, 180, 240, 40), 800, 970, 1.4 * S(d * .4), 0, 0), (ell(470, 1180, 110, 90, 40), 560, 1190, 0, 0, 7 * max(0, S(d * .9))))
    def tears(c):
        for x, y, o in ((330, 890, 0), (545, 830, 6), (318, 885, 11)):
            q = (d + o) % 15; Y = y + b + 1.6 * q * q; c.new_path(); r = 13; c.move_to(x, Y - 26); c.curve_to(x + 6, Y - 13, x + r, Y - 7, x + r, Y); c.arc(x, Y, r, 0, math.pi); c.curve_to(x - r, Y - 7, x - 6, Y - 13, x, Y - 26); c.set_source_rgb(.62, .87, .95); c.fill_preserve(); c.set_source_rgb(.28, .52, .66); c.set_line_width(4); c.stroke()
    im = draw(im, tears); return show(cam(im, keys(d, (0, 1060), (24, 960)), 540, 930))
HD = ((-20, 290), (420, 290), (530, 420), (520, 700), (290, 770), (100, 760), (-20, 700))
def s10(d):
    im = base("R24"); im = mouth(im, "forgive", d, 281, 663, 158, (194, 640, 370, 732), (150, 640)); e = code("forgive", d)[1]
    im = bend(im, (ell(270, 520, 250, 260, 60), 280, 790, 1.4 * S(d * .3) + 2.4 * e - keys(d, (2, 0), (6, 2.5), (20, 2.5), (26, 0)), 0, 5 * e), (ell(330, 860, 100, 85, 50), 480, 1000, 0, 0, 4 * S(d * .5)))
    im = lid(im, [(208, 555, 50, 32), (352, 555, 50, 32)], bl(d, 22), px(im, 280, 600)); im = show(im, d < 24); return K.cap(im, "ruby", "I forgive her.") if said("forgive", d) else im
def s11(d):
    im = base("R16"); on = d >= 22; a = S(d * .9); im = bend(im, (poly(((315, 690), (345, 690), (400, 740), (440, 800), (420, 860), (360, 850), (330, 760)), 20), 430, 960, 0, -9 + 9 * a, 1.5 * a), (ell(289, 688, 52, 32, 12), 289, 688, 0, 3 * a, 0, 1 + .05 * a, 1), (poly(((60, 570), (180, 570), (200, 760), (170, 900), (90, 850)), 30), 130, 960, 1.2 * S(d * .45), 0, 0), (ell(270, 520, 250, 260, 70), 280, 790, 1.2 * S(d * .3), 0, 0)); im = lid(im, [(210, 560, 50, 30), (344, 560, 50, 30)], bl(d, 12), px(im, 280, 600))
    return show(cam(im, keys(d, (3, 1080), (21, 960)), keys(d, (3, 540), (21, 480)), keys(d, (3, 960), (21, 880))), on)
DRAW = {"1": s1, "2": s2, "3": s3, "4": s4, "3b": s3b, "5": s5, "pow": spow, "6": s6, "7": s7, "8": s8, "9": s9, "10": s10, "11": s11}
M.CUTS, M.DRAW = CUTS, DRAW
if __name__ == "__main__": M.main()
