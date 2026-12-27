"""Word of Mouth #3 "Crisis Management": three covers, each its own emotion / conflict / object, from the film's own figures on plain walls, no film frame.
  A "NOT A CRISIS."    calm in a catastrophe: Vale out of the fallen ceiling, the wave of plaster on his head, beside him only Benny's cap
  B "STAY CALM."       panic: Benny, the red bump, the ceiling coming down on him
  C "NOW HE'S SORRY." guilt: Cain's forehead on the table, the hundreds in the air
    env as wom_03_film_v1; python3 cover_crisis_v1.py -> covers/cover_crisis_{A,B,C}_v1.png + checks, /tmp/Crisis_virseliai.png"""
import os, sys, cv2, numpy as np
sys.argv = sys.argv[:1]
import cover_otto_v1 as O, wom_03_board_v1 as B, wom_03_props_v1 as K
C, T, W, HH, OUT = O.C, O.T, O.W, O.HH, O.OUT; VIOLET, RED, BLUE = (128, 44, 92), (52, 48, 196), (150, 74, 24)


def cam(im, x, y, w): M = np.float32([[W / w, 0, -x * W / w], [0, W / w, -y * W / w]]); return cv2.warpAffine(im, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def a():
    wall = C.wall(VIOLET, dark=.16); old = K.studio
    def plain(n=None, deg=0.): i, b = old(None, 0.); i = b.copy(); i[:1439] = wall[:1439]; return i, b
    K.studio = plain; im = K.shot7b("vale", 0, "wave", 632); K.studio = old
    z = cam(im, -12, 322, 700); return T(T(z, "NOT A", size=205, y=400), "CRISIS.", size=205, y=590)


def b():
    im = C.wall(RED, dark=.14); b = im.copy(); base = B.R.load(("podcast", 1)); s = np.zeros((HH, W, 3), np.uint8); s[:] = cv2.resize(im, (W, HH)); s[1439:] = base[1439:]; K.cells(s, "benny_dazed", 420, 1.0, base=s.copy()); s = K.flat_mic(s, 560, 1500, .62); z = cam(s, 80, 345, 680)
    def f(c):
        lo = [(-20, 96), (130, 150), (260, 118), (400, 196), (560, 170), (700, 214), (830, 160), (960, 182), (1100, 110)]; c.translate(0, 0)
        K.path(c, [(-20, -20), (1100, -20)] + [(x, y + 60) for x, y in lo[::-1]]); c.set_source_rgb(*[v * .8 for v in K.PLX]); c.fill_preserve(); c.set_source_rgb(*K.INK); c.set_line_width(12); c.stroke(); K.path(c, [(-20, -20), (1100, -20)] + lo[::-1]); c.set_source_rgb(*K.PL); c.fill_preserve(); c.set_source_rgb(*K.INK); c.set_line_width(11); c.stroke()
        for q in (((400, 196), (360, 110), (430, 50), (400, -10)), ((700, 214), (740, 120), (690, 40), (720, -10))): c.new_path(); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.set_line_width(13); c.stroke()
        [K.lump(c, x, y, k, r) for x, y, k, r in ((110, 840, .34, .4), (965, 900, .42, 2.2), (930, 1110, .2, 1), (150, 1110, .22, 3))]
    return T(T(K.cv(z, f), "STAY", size=205, y=440), "CALM.", size=205, y=630)


def c():
    im = C.wall(BLUE, dark=.14); im[1620:] = (232, 240, 246); im = K.cv(im, lambda c: (c.move_to(-10, 1620), c.line_to(1100, 1620), c.set_source_rgb(*K.INK), c.set_line_width(12), c.stroke())); m, ln = K.cain(16, 4.3); K.V.blit(im, m, int(540 - m.shape[1] / 2), int(1620 - ln)) 
    im = K.cv(im, lambda c: [K.note(c, x, y, a, k) for x, y, a, k in ((180, 930, .5, .95), (900, 880, -.45, .95), (545, 800, .12, .7), (110, 1260, -.7, .7), (985, 1210, .8, .7))]); return T(T(im, "NOW HE'S", size=170, y=390), "SORRY.", size=205, y=580)


if __name__ == "__main__":
    o = np.full((1080, 1980, 3), 255, np.uint8)
    for i, (n, f) in enumerate((("A", a), ("B", b), ("C", c))):
        im = np.ascontiguousarray(f()[..., :3]); cv2.imwrite(os.path.join(OUT, "cover_crisis_%s_v1.png" % n), im); C.HC.checks("crisis_%s_v1" % n, im); o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 300:233 + i * 300, 1760:1880] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, n, (20 + i * 560, 1045), 0, 1.8, (0, 0, 0), 5); cv2.putText(o, n, (1900, 60 + i * 300), 0, 1.2, (0, 0, 0), 3)
    cv2.imwrite("/tmp/Crisis_virseliai.png", o)
