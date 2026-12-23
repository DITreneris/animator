""""Be My Guest", board v3 (Tomas, 23 Dec 19:04: "$100 per word; then a scene where Dad covers it; I don't like the first picture's set"). They meet at Benny's kiosk (E04's picked plate); every word on the meter is counted; Father pays in his booth (his picked key) and buys silence.
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_board_v3.py -> board/don_podcast_v3/*.png, /tmp/Don_podcast_lenta_v3.png"""
import os, sys, math, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_board_v2 as B2, wom_cain_ad_v5 as AD
B1, C0, V, P, INK, txt, paint = B2.B1, B2.C0, B2.V, B2.P, B2.INK, B2.txt, B2.paint; W, HH = 1080, 1920; S2 = B1.R.S2 if hasattr(B1.R, "S2") else V.S2
KIOSK = cv2.imread(os.path.join(S2, "episodes", "04-first-contract", "set", "set_gemini", "bagel_kiosk_gemini_picked.jpg")); FA = cv2.resize(cv2.imread(os.path.join(S2, "split", "gemini", "father_hands_gemini_F1.jpg")), (W, HH), interpolation=cv2.INTER_AREA)
KX, XL, XR, KE = 1.0, 288, 772, 1494; EXT = cv2.imread(os.path.join(S2, "episodes", "04-first-contract", "set", "set_gemini", "exterior", "kiosk_ext_04.jpg"))


def bagel(c, x, y, k, dark=False):
    col = (.45, .27, .15) if dark else (.86, .56, .25)
    for a, b, q in ((92, 50, INK), (86, 44, col)):
        c.save(); c.translate(x, y); c.scale(a * k, b * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*q); c.fill()
    c.save(); c.translate(x, y - 6 * k); c.scale(30 * k, 13 * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.38, .20, .10); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i in range(11):
        t = i * .571; c.save(); c.translate(x + 60 * k * math.cos(t), y - 4 * k + 28 * k * math.sin(t)); c.rotate(t); c.rectangle(-5 * k, -2 * k, 10 * k, 4 * k); c.restore(); c.set_source_rgb(.99, .93, .76); c.fill()


def street():
    """seen from inside Benny's kiosk: the evening street (E04's exterior plate without the kiosk), the awning's edge over us."""
    t = EXT[300:1500, 0:200]; r = np.hstack([t, t[:, ::-1], t, t[:, ::-1], t, t[:, ::-1]]); r = cv2.resize(r, None, fx=1.62, fy=1.62, interpolation=cv2.INTER_CUBIC)[:HH, 300:1380]; r = cv2.GaussianBlur(r, (0, 0), 2.4); aw = KIOSK[0:262].copy(); hs = cv2.cvtColor(aw, cv2.COLOR_BGR2HSV); m = np.zeros(aw.shape[:2], np.uint8); red = ((hs[..., 0] < 8) | (hs[..., 0] > 170)) & (hs[..., 1] > 120); cream = (hs[..., 0] > 8) & (hs[..., 0] < 24) & (hs[..., 1] < 135) & (hs[..., 2] > 170); m[(red | cream)] = 1; m[:190] = 1
    for x in range(W):                                              # down to the scallop's ink line
        q = np.nonzero(m[190:250, x])[0]; y = 190 + (q[-1] if len(q) else 0); m[:min(262, y + 6), x] = 1
    m[238:, 480:600] = 0; m = cv2.medianBlur(m, 9)[..., None]; r = r.copy(); r[:262] = r[:262] * (1 - m) + aw * m; return r.astype(np.uint8)


STREET = street()


def kiosk(v, d):
    """they stand at the counter like any two customers; the counter hides the waist."""
    img = STREET.copy(); hv = None
    for n, x in ((v, XL), ("don_" + d, XR)):
        b, h, t = B1.who(n); r = cv2.resize(b, None, fx=KX, fy=KX, interpolation=cv2.INTER_AREA)[:int(t * KX) + 8]; V.blit(img, r, int(x - 512 * KX), KE - int(round(t * KX))); hv = (h, x, t) if x == XL else hv

    def fn(c):
        for x in (0, 1040):
            c.rectangle(x, 0, 40, 1500); c.set_source_rgb(.62, .13, .15); c.fill(); c.rectangle(x + (36 if x == 0 else 0), 0, 5, 1500); c.set_source_rgb(*INK); c.fill()
        c.rectangle(-10, KE, 1100, 92); c.set_source_rgb(.97, .85, .63); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.rectangle(-10, KE + 92, 1100, 400); c.set_source_rgb(.70, .17, .18); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.rectangle(-10, KE + 92, 1100, 34); c.set_source_rgba(.1, .02, .04, .35); c.fill()
    img = paint(img, fn); h, x, t = hv; V.blit(img, cv2.resize(h, None, fx=KX, fy=KX), int(x - 512 * KX), KE + 4 - int(round(t * KX)))
    img = paint(img, lambda c: (bagel(c, 716, 1540, 1.), bagel(c, 900, 1544, 1., True), bagel(c, 808, 1496, 1.))); sg = KIOSK[420:560, 150:548]; q = cv2.resize(sg, None, fx=1.05, fy=1.05); hs = cv2.cvtColor(q, cv2.COLOR_BGR2HSV)
    return paint(img, lambda c: (V.rr(c, 90, 1640, 440, 132, 12), V.fs(c, (.98, .95, .87), 8), txt(c, "BAGELS", 350, 1734, 78, (.72, .13, .15)), bagel(c, 156, 1708, .52)))


def ksay(n, img, text, who):
    old = (B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL); B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL = XL, KX, XR, KX, KE; o = B1.say("v3" + n, img, text, who, (0, 0, 1080), "lift"); B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL = old; return o


_m = B2.meter


def meter(img, price, hot=False, ray=False):
    o = _m(img, price, hot, ray); return paint(o, lambda c: (c.rectangle(290, 1532, 500, 56), c.set_source_rgb(.95, .76, .20), c.fill(), txt(c, "$100 PER WORD", 540, 1579, 52, INK)))


B2.meter = meter; pod, say = B2.pod, lambda n, *a: B2.say("3" + n, *a)
UP = 210                                                            # the table comes up into the picture: the bill has to lie on it


def booth():
    o = np.zeros_like(FA); o[:HH - UP] = FA[UP:]; o[HH - UP:] = FA[-40:-20].mean((0, 1)); return o


def bill(c, x, y, a, s="$13,000", k=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.rectangle(-190, -98, 380, 196); c.set_source_rgb(.98, .96, .90); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); txt(c, "DON TALKED", 0, -40, 50, INK); txt(c, s, 0, 56, 92, (.80, .12, .14)); c.restore()


def cash(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a)
    for i in range(6):
        c.rectangle(-120, -34 - i * 15, 240, 62); c.set_source_rgb(.45, .68, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.rectangle(-26, -109, 52, 62 + 1); c.set_source_rgb(.95, .92, .82); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()


FM = (544, 1233 - UP); CAM = (134, 470, 820); Z = 1080 / 820; tr = lambda x, y: ((x - CAM[0]) * Z / 2, (y - CAM[1]) * Z / 2)


def father(n, text, code, things):
    im = booth()
    if code:
        sk = np.median(im[FM[1] + 30:FM[1] + 42, 516:572].reshape(-1, 3), 0); im = AD.B.lips_on(im, FM[0], FM[1], 96, 34, 2.3, code, sk, None, .8) if hasattr(AD, "B") else AD.lips_on(im, FM[0], FM[1], 96, 34, 2.3, code, sk, None, .8)
    im = C0.crop(paint(im, things), *CAM); return C0.bubble("dpv3" + n, im, text, tr(544, 1120 - UP) + (190 * Z / 2,), tr(*FM), tr(544, 1322 - UP)) if text else im


def vale_booth(n, text):
    """the other side of the same table."""
    im = booth(); col = FA[600:640, 40:60].mean((0, 1)); im[:1690 - 0] = col
    for x in range(60, 1080, 172):
        cv2.line(im, (x, 0), (x, 1690), tuple(int(v * .62) for v in col), 5)
    top = 1800 - UP + 6; im[top:] = booth()[top:]; b, h, t = B1.who("vale_open"); k = 1.02; V.blit(im, cv2.resize(b, None, fx=k, fy=k)[:int(t * k)], int(540 - 512 * k), top - int(round(t * k))); V.blit(im, cv2.resize(h, None, fx=k, fy=k), int(540 - 512 * k), top - int(round(t * k)))
    im = C0.crop(im, *CAM); X = 540 + 6 * k; return C0.bubble("dpv3" + n, im, text, tr(X, top - (t - 289) * k) + (175 * k * Z / 2,), tr(X, top - (t - 424) * k), tr(X, top - (t - 455) * k))


def silence():
    """he bought silence: Don goes on, the lamp is off, nobody hears him."""
    im = P.scene("podcast", [("vale_blink", B1.XV, B1.KV), ("don_point", B1.XD, B1.KD)], B2.CARD, props=[("mic", 1016, 1486, .56)]); im = meter(im, "PAID"); return paint(im, lambda c: (V.rr(c, 426, 704, 228, 78, 14), V.fs(c, (.25, .22, .25), 7), txt(c, "OFF AIR", 540, 760, 48, (.62, .58, .60))))


POD, DC, VC = (0, 170, 1000), (232, 520, 848), (0, 520, 848)
S = [("1", ksay("1", kiosk("vale", "point"), "I was on TV!", "point"), "Gatvė prie Benny kiosko.", "Donas užkalbina nepažįstamą Vale'ą."),
     ("2", ksay("2", kiosk("vale_open", "calm"), "Be my guest.", "vale"), "Vale'as pakviečia jį į podkastą.", "Donas mano, kad tai nemokama."),
     ("3", say("3", pod("press_open", "calm", "$0"), "Tell me everything.", "vale", POD, "pod"), "Vale'as įjungia skaitiklį.", "100 $ už kiekvieną žodį."),
     ("4", say("4", pod("vale", "point", "$300", ray=True), "UptimeZ finds everyone!", "point", (40, 170, 1040), "pod"), "Trys žodžiai: 300 $.", "Donas skaitiklio nemato."),
     ("5", say("5", pod("vale", "point", "$12,600", ray=True), "And another thing!", "point", DC, "pod"), "Po valandos: 12 600 $.", "Donas vis dar kalba."),
     ("6", say("6", pod("vale_turned", "shock", "$12,800", True), "I'm paying?!", "shock", DC, "pod"), "Donas pamato sumą.", "Už šituos du žodžius – dar 200 $."),
     ("7", say("7", pod("vale_mid", "worry", "$12,800", True), "Who is?", "vale", VC, "pod"), "Vale'as ramiai klausia:", "tai kas moka?"),
     ("8", say("8", pod("vale", "point", "$13,000", True, True), "My dad!", "point", DC, "pod"), "Donas prisimena tėtį.", "Dar du žodžiai, dar 200 $."),
     ("9", father("9", "How much for silence?", "C", lambda c: bill(c, 540, 1762, -.04)), "Klubas. Tėtis gauna sąskaitą.", "„O kiek kainuoja tyla?“"),
     ("10", vale_booth("10", "Double."), "Vale'as:", "„Dvigubai.“"),
     ("11", father("11", None, None, lambda c: (bill(c, 318, 1766, -.08, k=.80), cash(c, 606, 1806, .04), cash(c, 816, 1742, -.06), cash(c, 822, 1822, .02))), "Tėtis padengia.", "Nė žodžio, tik pinigai ant stalo."),
     ("12", say("12", silence(), "And another thing!", "point", POD, "pod"), "Eteris išjungtas, sumokėta.", "Donas kalba toliau, niekas negirdi.")]
if __name__ == "__main__":
    O = os.path.join(B1.H, "board", "don_podcast_v3"); os.makedirs(O, exist_ok=True); f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); w, h = 560, 996; G = Image.new("RGB", (4 * (w + 26) + 26, 3 * (h + 140) + 26), "white"); dr = ImageDraw.Draw(G)
    for i, (n, im, a, b) in enumerate(S):
        cv2.imwrite(os.path.join(O, n + ".png"), im); x, y = 26 + (i % 4) * (w + 26), 26 + (i // 4) * (h + 140); G.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); dr.text((x, y + h + 12), "%s. %s" % (n, a), font=f(25), fill=(20, 20, 20)); dr.text((x, y + h + 50), b, font=f(23, False), fill=(90, 90, 90))
    G.save("/tmp/Don_podcast_lenta_v3.png"); print("faults", [(s, [round(v) for v in k[1]]) for s, k in C0.BUB.items() if s.startswith("dpv3") and not (k[1] and k[1][0] >= 18 and k[1][2] <= 522 and k[1][3] <= 770)])
