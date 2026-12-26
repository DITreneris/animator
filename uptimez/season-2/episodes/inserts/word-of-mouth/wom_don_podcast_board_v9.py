"""Be My Guest: board v9 (24 Dec 10:22, Tomas: line 14 stays "Who is?"; 0:01 is the bagel as a monocle). Vale's finger flips the bagel and it lands on Don's eye; his raised finger stays, so the loop from the last picture still closes.
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_board_v9.py -> /tmp/Be_My_Guest_pradzia.png, board/don_podcast_v9/*.png"""
import os, math, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_board_v8 as E
S, B3, B1, C0, INK, paint = E.S, E.B3, E.B1, E.C0, E.INK, E.paint
EYE = (703, 1023); RO, RI = 96, 45                                    # Don's near eye at the kiosk; the ring round it


def ring(c, x, y, a=0., sx=1., k=1.):
    """E04's bagel seen from the front: the same dough, seeds and ink; whatever is behind shows through the hole."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(sx * k, k); c.set_fill_rule(1)
    for ro, ri, q in ((RO, RI - 1, INK), (RO - 8, RI + 6, (.86, .56, .25))): c.new_path(); c.arc(0, 0, ro, 0, 7); c.close_path(); c.new_sub_path(); c.arc(0, 0, ri, 0, 7); c.close_path(); c.set_source_rgb(*q); c.fill()
    c.new_path(); c.arc(0, 0, RI + 11, 0, 7); c.set_source_rgb(.70, .42, .17); c.set_line_width(9); c.stroke()
    for i in range(13):
        t = i * 2 * math.pi / 13 + .2; r = 72 + 7 * (-1) ** i; c.save(); c.translate(r * math.cos(t), r * math.sin(t)); c.rotate(t * 2.3); c.rectangle(-7, -3, 14, 6); c.restore(); c.set_source_rgb(.99, .93, .76); c.fill()
    c.restore()


def fly(u): return flight(B3.kiosk("vale_press", "point"), u)


def flight(im, u):
    a = (318, B3.KE + 4); at = lambda t: (a[0] + (EYE[0] - a[0]) * t, a[1] + (EYE[1] - a[1]) * t - 1500 * t * (1 - t)); x, y = at(u)

    def fn(c):
        c.set_source_rgb(1, .93, .70); c.set_line_width(9); c.set_line_cap(1)
        for i in range(6): p, q = at(u * (.03 + .155 * i)), at(u * (.12 + .155 * i)); c.move_to(*p); c.line_to(*q); c.stroke()
        ring(c, x, y, -.5, .62)
    return paint(im, fn)


def rest(): return rest2(B3.kiosk("vale_press", "point"))


def rest2(im, tip=0):
    """frame 0: the bagel lies under Vale's finger, its near edge pressed down."""
    o = paint(im, lambda c: (c.translate(226, B3.KE + 40), c.rotate(math.radians(tip)), B3.bagel(c, 0, -tip, 1.))); y0, y1, x0, x1 = B3.KE - 60, B3.KE + 74, 262, 420; r = im[y0:y1, x0:x1].astype(int); m = np.abs(r - np.int32((161, 217, 247))).sum(2) > 26; e = B3.KE - 5 - y0; m[e:e + 10] = r[e:e + 10, :, 2] > 120; m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0; m[:e] = True
    o[y0:y1, x0:x1][m] = im[y0:y1, x0:x1][m]; return o


def pops(c, u):
    c.set_source_rgba(1, .93, .70, 1 - .6 * u); c.set_line_width(10); c.set_line_cap(1)
    for d in (-160, -128, -96): t = math.radians(d); r = 116 + 40 * u; c.move_to(EYE[0] + r * math.cos(t), EYE[1] + r * math.sin(t)); c.line_to(EYE[0] + (r + 40) * math.cos(t), EYE[1] + (r + 40) * math.sin(t)); c.stroke()


def worn(v, pop=False):
    def fn(c):
        ring(c, *EYE, .15)
        if pop:
            c.set_source_rgb(1, .93, .70); c.set_line_width(10); c.set_line_cap(1)
            for d in (-160, -128, -96): t = math.radians(d); c.move_to(EYE[0] + 116 * math.cos(t), EYE[1] + 116 * math.sin(t)); c.line_to(EYE[0] + 156 * math.cos(t), EYE[1] + 156 * math.sin(t)); c.stroke()
    return paint(B3.kiosk(v, "point"), fn)


if __name__ == "__main__":
    K = E.KSK; P_ = [("0:00", "Pirštas jau pakeltas (kilpa).", C0.crop(rest(), *K)), ("0:00,5", "Vale spusteli beigelio kraštą.", C0.crop(fly(.62), *K)), ("0:01", "Beigelis ant akies kaip monoklis.", C0.crop(worn("vale_press", True), *K)), ("„You need an ad.“", "Vale net nežiūri.", S.ksay("92", worn("vale_open"), "You need an ad.")), ("„He already found me.“", "Benny, balsas C.", S.N.ben), ("„Be my guest.“", "Donas monoklio nepastebi.", S.ksay("94", worn("welcome_sly"), "Be my guest."))]
    f_ = lambda q, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), q); n = len(P_); G = Image.new("RGB", (n * 446 + 26, 850), "white"); D = ImageDraw.Draw(G); O = os.path.join(B1.H, "board", "don_podcast_v9"); os.makedirs(O, exist_ok=True)
    for i, (a, b, im) in enumerate(P_):
        cv2.imwrite(os.path.join(O, "%02d.png" % (i + 1)), im); x = 26 + i * 446; G.paste(Image.fromarray(cv2.resize(im, (420, 747), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, 20)); D.text((x, 775), "%d. %s" % (i + 1, a), font=f_(22), fill=(20, 20, 20)); D.text((x, 808), b, font=f_(18, False), fill=(90, 90, 90))
    G.save("/tmp/Be_My_Guest_pradzia.png"); print("bubble faults", [(s, k[1]) for s, k in C0.BUB.items() if s[:3] == "k79" and (k[1] is None or k[1][0] < 18 or k[1][2] > 522 or k[1][3] > 720)])
