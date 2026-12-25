"""Be My Guest: board v7 (24 Dec, plan next/1-be-my-guest-v1.md; Benny's voice C, im_nicola, Tomas 09:46). New crops: the meter, the bill and the counter stand above the apps' text (y 1440); nobody's face is cut by the frame.
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_board_v7.py -> /tmp/Be_My_Guest_lenta.png, board/don_podcast_v7/*.png"""
import os, sys, math, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_benny_v6 as N
A, B3, B1, C0, V, INK, txt, paint = N.A, N.B3, N.B1, N.C0, N.V, N.INK, N.txt, N.paint; B4, B2, P = A.B4, A.B2, A.P; RL = B4.RL; W, HH = 1080, 1920
TWO, VAL, DN, KSK, LINE = (0, 423, 1000), (0, 640, 600), (470, 660, 600), (0, 440, 1080), 806
FIN = (A.X, A.Y)


# ---- the kiosk
def ksay(n, img, text, who="vale", cam=KSK):
    old = (B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL); B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL = B3.XL, B3.KX, B3.XR, B3.KX, B3.KE; o = B1.say("k7" + n, img, text, who, cam, "lift"); B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL = old; return o


def flip(u):
    """Vale's finger goes down on the edge of a bagel, and it flies onto the finger that is up (u 0..1)."""
    im = B3.kiosk("vale_press", "point"); a = (318, B3.KE + 4); b = (FIN[0] + 2, FIN[1] + 40); at = lambda t: (a[0] + (b[0] - a[0]) * t + 95 * math.sin(math.pi * t), a[1] + (b[1] - a[1]) * t - 1150 * t * (1 - t)); x, y = at(u)

    def fn(c):
        c.set_source_rgb(1, .93, .70); c.set_line_width(9); c.set_line_cap(1)
        for i in range(5):
            t = u * (.05 + .17 * i); p, q = at(t), at(t + .09 * u + .02); c.move_to(*p); c.line_to(*q); c.stroke()
        c.save(); c.translate(x, y); c.rotate(-.9 + 2.2 * u); B3.bagel(c, 0, 0, .95); c.restore()
    return paint(im, fn)


# ---- the studio
def scene(who, card=None, press=False):
    return P.scene("podcast", who, B2.CARD if card is None else card, props=[("mic", 1016, 1486, .56)], extra=P.button(272, 1478) if press else None)


V1, D1 = lambda n: (n, B1.XV, B1.KV), lambda n: ("don_" + n, B1.XD + B1.DX.get(n, 0), B1.KD)
psay = lambda n, im, text, who, cam: B1.say("p7" + n, im, text, who, cam, "pod")


def call(n, text=None, mm=False):
    """the split, once: she nods and goes on painting; he is in the studio, and there is no meter on the desk yet."""
    cam = (0, 290, 740); im = scene([V1("phone_mid" if text else "phone_closed" if 0 else "vale_phone")]); o = psay(n, im, text, "vale", cam) if text else C0.crop(im, *cam); up = cv2.warpAffine(RL.lipstick(), np.float32([[1, 0, 0], [0, 1, -28]]), (W, HH), borderMode=cv2.BORDER_REPLICATE); o[:LINE] = up[:LINE]; o = paint(o, lambda c: (c.set_source_rgb(*INK), c.rectangle(0, LINE - 8, W, 16), c.fill()))
    return C0.bubble("p7mm" + n, o, "Mm-hm.", (232, 206, 130), (240, 298), (240, 331)) if mm else o


def smeared():
    """ruby_lipstick's jerked pose with its joins redrawn: the collar and the shoulder, the skin under the chin, the wall right of the tool."""
    o = RL.lipstick(1.); X = lambda P: [(60 + u / 2., 480 + v / 2.) for u, v in P]; px = lambda u, v: tuple(float(k) / 255 for k in np.median(o[480 + v // 2 - 3:480 + v // 2 + 4, 60 + u // 2 - 3:60 + u // 2 + 4].reshape(-1, 3), 0)[::-1]); skin, cream, band, plum, gold = px(820, 460), px(400, 520), px(640, 520), px(1290, 230), px(1300, 312); wall = px(1160, 370)

    def fn(c):
        def poly(P, col):
            P = X(P); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill()

        def ink(P, w=7.5):
            P = X(P); c.move_to(*P[0]); c.curve_to(*P[1], *P[2], *P[3]); c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_cap(1); c.stroke()
        poly([(300, 478), (420, 424), (572, 392), (600, 480), (625, 600), (600, 640), (430, 640), (318, 500)], cream)
        poly([(574, 372), (690, 366), (690, 410), (584, 410)], band)
        poly([(684, 362), (740, 356), (806, 328), (862, 276), (884, 262), (902, 300), (900, 330), (926, 388), (952, 398), (948, 470), (800, 470), (752, 560), (700, 440)], skin)
        poly([(944, 168), (1012, 120), (1068, 96), (1092, 150), (1120, 206), (1146, 212), (1146, 290), (1016, 290), (1000, 252), (972, 232)], plum); poly([(1012, 290), (1150, 290), (1150, 332), (1030, 332)], gold)
        ink([(292, 470), (380, 425), (470, 402), (572, 390)]); ink([(566, 366), (578, 400), (590, 450), (604, 500)]); ink([(670, 366), (682, 410), (704, 480), (722, 540)]); ink([(1026, 334), (1080, 335), (1110, 336), (1150, 337)], 3.5)
    return paint(o, fn)


# ---- Father's room
FA = B3.FA.copy(); LAP = 8


def lips(c, x, y, k):
    """the gold lips from Vale's shelf: his number on Father's phone needs no name."""
    c.save(); c.translate(x, y); c.scale(k, k); c.move_to(-60, 0); c.curve_to(-40, -26, -18, -34, 0, -20); c.curve_to(18, -34, 40, -26, 60, 0); c.curve_to(36, 34, -36, 34, -60, 0); c.set_source_rgb(.93, .72, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.move_to(-50, 0); c.curve_to(-20, 8, 20, 8, 50, 0); c.stroke(); c.restore()


def room(n, text, code, scr, cam, phone=False):
    D = B4.DROP; o = np.zeros_like(FA); o[:HH - D] = FA[D:]; o[HH - D:] = FA[-40:-20].mean((0, 1)); m = (544, 1233 - D)
    if LAP is not None:
        xs = np.arange(388, 456); f = np.clip(np.minimum(xs - 388, 455 - xs) / 5., 0, 1)[None, :, None]; o[1296:1352, xs] = o[1296:1352, xs] * (1 - f) + o[1296:1352][:, 1089 - (xs + LAP)] * f      # no badges in season 2 (D81): the other lapel, mirrored
    if code:
        sk = np.median(o[m[1] + 30:m[1] + 42, 516:572].reshape(-1, 3), 0); L = B3.AD.B.lips_on if hasattr(B3.AD, "B") else B3.AD.lips_on; o = L(o, m[0], m[1], 96, 34, 2.3, code, sk, None, .8)
    o = V.s2_tv.on_plate(o, scr, hang=True, std=V.s2_tv.STD); y, x = np.mgrid[0:HH, 0:W].astype(np.float32); g = (np.exp(-((x - 540) / 420) ** 2 - ((y - 820) / 330) ** 2) * np.clip((y - 716) / 150, 0, 1) * .22)[..., None]; o = np.clip(o * (1 - g * .3) + np.float32((235, 150, 190)) * g, 0, 255).astype(np.uint8)

    def fn(c):
        B3.bill(c, 330, 1760, -.05, "", .92)
        if phone:
            c.save(); c.translate(790, 1762); c.rotate(.05); V.rr(c, -170, -72, 340, 144, 22); V.fs(c, (.13, .13, .16), 7); V.rr(c, -146, -54, 292, 108, 8); V.fs(c, (.10, .52, .54), 3); lips(c, 0, 0, 1.15); c.restore()
    o = C0.crop(paint(o, fn), *cam); z = W / cam[2]; t = lambda a, b: ((a - cam[0]) * z / 2, (b - cam[1]) * z / 2); return C0.bubble("r7" + n, o, text, t(544, 1120 - D) + (95 * z,), t(*m), t(544, 1322 - D)) if text else o


FAR, NEAR = (-60, 172, 1200), (90, 650, 900)
def tvline(im, text):
    """Don answers out of the television."""
    z = W / FAR[2]; X = lambda a: (a - FAR[0]) * z; Y = lambda b: (b - FAR[1]) * z; return paint(im, lambda c: (V.rr(c, X(440), Y(734), 470 * z, 84 * z, 6), V.fs(c, (1, 1, 1), 5), c.move_to(X(640), Y(736)), c.line_to(X(664), Y(708)), c.line_to(X(684), Y(736)), c.close_path(), V.fs(c, (1, 1, 1), 5), c.rectangle(X(644), Y(736), 38 * z, 8), c.set_source_rgb(1, 1, 1), c.fill(), txt(c, text, X(675), Y(794), 50 * z, INK)))


def end(state="PAID", lamp=False):
    im = scene([V1("vale_press" if lamp else "vale_press"), D1("point")], press=True); im = B3.meter(im, "PAID" if state == "PAID" else "$26,600", state != "PAID"); f = lambda c: (c.rectangle(290, 1532, 500, 56), c.set_source_rgb(.95, .76, .20), c.fill(), txt(c, "SILENCE FEE", 540, 1579, 52, INK)); im = paint(im, f); return paint(im, lambda c: (V.rr(c, 426, 704, 228, 78, 14), V.fs(c, (.25, .22, .25), 7), txt(c, "OFF AIR", 540, 760, 48, (.62, .58, .60)))) if state == "PAID" else im


def tvpic(im):
    """the podcast on his TV: both heads whole, and the meter."""
    q = im[800:1768]; k = 608 / q.shape[0]; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); s = (1080 - q.shape[1]) // 2; bg = cv2.GaussianBlur(cv2.resize(q, (1080, 608)), (0, 0), 22); bg[:, s:s + q.shape[1]] = q; return bg


pod = B3.pod; T1, T2 = tvpic(pod("vale", "point", "$13,000", True)), tvpic(pod("vale", "point", "$13,300", True))
if __name__ == "__main__":
    land = lambda v, d="point": A.finger_bagel(B3.kiosk(v, d), *FIN)
    P_ = [("0:01", "Vale spusteli beigelio kraštą.", C0.crop(flip(.72), *KSK)), ("„You need an ad.“", "Vale kalba Benny'iui (mums).", ksay("2", land("vale_open"), "You need an ad.")), ("„He already found me.“", "Benny jau pirko iš Dono.", N.ben), ("„Be my guest.“", "Vale pasisuka į Doną.", ksay("4", land("vale_welcome"), "Be my guest.")),
          ("Skambutis Ruby", "Skaitiklio dar nėra.", call("5", "A hundred a word?")), ("„Mm-hm.“", "Ji nenustoja dažytis.", call("6", None, True)),
          ("Skaitiklis iššoka", "100 $ už žodį.", psay("7", pod("press_open", "calm", "$0"), "Tell me everything.", "vale", TWO)), ("Trys žodžiai: 300 $", "Donas skaitiklio nemato.", psay("8", pod("vale", "point", "$300", ray=True), "UptimeZ finds everyone!", "point", TWO)), ("„Twelve-six.“", "Po minutės: 12 600 $.", psay("9", pod("phone_mid", "point", "$12,600", ray=True), "Twelve-six.", "vale", TWO)),
          ("Ruby išgirsta", "Lūpdažis per skruostą.", smeared()), ("Donas pamato sumą", "Du žodžiai, dar 200 $.", psay("11", pod("vale_turned", "shock", "$12,800", True), "I'm paying?!", "shock", TWO)), ("„Who is?“", "Ramiai.", psay("12", scene([V1("vale_mid")]), "Who is?", "vale", VAL)),
          ("„My dad!“", "Panika virsta pasididžiavimu.", psay("13", scene([D1("point")]), "My dad!", "point", DN)), ("Father žiūri podkastą", "Nesupranta, už ką moka.", room("14", "What am I paying for?", "O", T1, FAR)), ("Jam atsako televizorius", "Dar trys žodžiai, dar 300 $.", tvline(room("15", None, None, T2, FAR), "And another thing!")),
          ("„How much for silence?“", "Sąskaita ir telefonas matomi.", room("16", "How much for silence?", "C", T2, NEAR, True)), ("„Double.“", "Vale laimi du kartus.", psay("17", scene([V1("phone_smirk")]), "Double.", "vale", VAL)), ("PAID", "Donas kalba, niekas negirdi. Pirštas = 1 kadras.", C0.crop(end(), *TWO))]
    f_ = lambda q, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), q); n = 6; G = Image.new("RGB", (n * 446 + 26, 3 * 850 + 20), "white"); D = ImageDraw.Draw(G); O = os.path.join(B1.H, "board", "don_podcast_v7"); os.makedirs(O, exist_ok=True)
    for i, (a, b, im) in enumerate(P_):
        cv2.imwrite(os.path.join(O, "%02d.png" % (i + 1)), im); x, y = 26 + i % n * 446, 20 + i // n * 850; G.paste(Image.fromarray(cv2.resize(im, (420, 747), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); D.text((x, y + 755), "%d. %s" % (i + 1, a), font=f_(22), fill=(20, 20, 20)); D.text((x, y + 788), b, font=f_(18, False), fill=(90, 90, 90))
    G.save("/tmp/Be_My_Guest_lenta.png"); print("bubble faults", [(s, k[1]) for s, k in C0.BUB.items() if s[:2] in ("k7", "p7", "r7", "b6") and (k[1] is None or k[1][0] < 18 or k[1][2] > 522 or k[1][3] > 720)])
