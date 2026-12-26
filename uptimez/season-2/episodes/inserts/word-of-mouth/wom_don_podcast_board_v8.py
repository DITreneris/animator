"""Be My Guest: board v8 (24 Dec, after the outside audit of v7). The kiosk is framed tighter, Vale looks slyly at Don, Don's minute of talking is seen, Don thinks before he is proud, Father's brow moves, no television is cut in two.
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_board_v8.py -> /tmp/Be_My_Guest_lenta.png, board/don_podcast_v8/*.png"""
import os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_board_v7 as S
B1, B3, C0, A, W, HH, INK, paint, D_ = S.B1, S.B3, S.C0, S.A, S.W, S.HH, S.INK, S.paint, S.B4.DROP
S.KSK = KSK = (20, 385, 1010); S.ksay.__defaults__ = ("vale", KSK); DN = (450, 634, 630); FACES = os.path.join(S.N.S2, "characters", "new_faces_library", "vale"); _who = B1.who


def sly(base, face):
    """a head from Vale's face library on one of his bodies: the same outline, so it is laid outline on outline."""
    b, h, t = _who(base); b = b.copy(); f = cv2.imread(os.path.join(FACES, "%02d.png" % face), -1); ys, xs = np.nonzero(f[..., 3] > 128); q = b[:HEAD[3], HEAD[0]:HEAD[2]]; yy, xx = np.nonzero(q[..., 3] > 128); x0, x1, y0 = HEAD[0] + xx.min(), HEAD[0] + xx.max(), yy.min(); k = (x1 - x0) / (xs.max() - xs.min()); ky = k * .955; g = lambda z: np.median(z[(z[..., 3] > 250) & (z[..., 2] > 215) & (z[..., 0] > 130) & (z[..., 0] < 215)][:, :3].astype(float), 0); f = f.astype(np.float32); m = f[..., :3].max(2) > 90; f[..., :3][m] *= g(q) / g(f); f = np.clip(f, 0, 255).astype(np.uint8); r = cv2.resize(f, None, fx=k, fy=ky, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); X, Y = int(x0 - xs.min() * k), int(y0 - ys.min() * ky); hh, ww = r.shape[:2]
    a = r[..., 3:] / 255.; p = b[Y:Y + hh, X:X + ww]; p[..., :3] = p[..., :3] * (1 - a) + r[..., :3] * a; p[..., 3] = np.maximum(p[..., 3], r[..., 3]); return b, h, t


HEAD = (320, 0, 680, 380)


def who(n):
    if n == "welcome_sly": return sly("vale_welcome", 1)
    if n == "press_smirk":
        b, h, t = _who("vale_press"); return B1.PH.patch(b, C0.SMIRK[3], (440, 384, 592, 466)), h, t
    return _who(n)


B1.who = who; B1.P.who = who


def father(im, sink=0., brow=0):
    """his lids sink, one brow goes up: nothing else moves (whole-room pixels)."""
    o = im
    if brow:
        x0, x1, y0, y1 = 541, 650, 1078 - D_, 1118 - D_; r = o[y0:y1, x0:x1].copy(); sk = np.median(o[y1:y1 + 4, x0 + 20:x1 - 20].reshape(-1, 3), 0); o = o.copy(); o[y0:y1, x0:x1] = np.where((np.abs(r.astype(int) - sk).sum(2) > 24)[..., None], sk, r); m = (np.abs(r.astype(int) - sk).sum(2) > 24); yy, xx = np.nonzero(m); o[yy + y0 - brow, xx + x0] = r[yy, xx]
    return o


_plate = S.V.s2_tv.on_plate
def room(n, text, code, scr, cam, phone=False, brow=0, tv=True):
    keep = S.FA
    if brow: S.FA = np.roll(father(np.roll(keep, -D_, 0), 0, brow), D_, 0)
    if not tv: S.V.s2_tv.on_plate = lambda o, *a, **k: o
    try: return S.room(n, text, code, scr, cam, phone)
    finally: S.FA = keep; S.V.s2_tv.on_plate = _plate


def call(n, text=None, mm=False):
    """as in v7, with the cut line cream inside ink, one thickness all the way, and Vale's hair clear of it."""
    cam = (0, 262, 740); im = S.scene([S.V1("vale_phone")]) if not text else S.scene([S.V1("phone_mid")]); o = S.psay(n, im, text, "vale", cam) if text else C0.crop(im, *cam); up = cv2.warpAffine(S.RL.lipstick(), np.float32([[1, 0, 0], [0, 1, -28]]), (W, HH), borderMode=cv2.BORDER_REPLICATE); L = S.LINE; o[:L] = up[:L]
    o = paint(o, lambda c: (c.set_source_rgb(*INK), c.rectangle(0, L - 14, W, 28), c.fill(), c.set_source_rgb(.98, .95, .87), c.rectangle(0, L - 7, W, 14), c.fill())); return C0.bubble("p7mm" + n, o, "Mm-hm.", (232, 200, 130), (240, 298), (240, 325)) if mm else o


def talk(d, price, v="vale", hot=False):
    return C0.crop(S.pod(v, d, price, hot), *S.TWO)


if __name__ == "__main__":
    land = lambda v, d="point": A.finger_bagel(B3.kiosk(v, d), *S.FIN); T1, T2 = S.T1, S.T2; pod, psay, TWO, VAL = S.pod, S.psay, S.TWO, S.VAL
    P_ = [("0:01", "Arčiau, mažiau raudono.", C0.crop(S.flip(.72), *KSK)), ("„You need an ad.“", "Vale kalba Benny'iui (mums).", S.ksay("2", land("vale_open"), "You need an ad.")), ("„He already found me.“", "Benny jau pirko iš Dono.", S.N.ben), ("„Be my guest.“", "Klastingas žvilgsnis į Doną.", S.ksay("4", land("welcome_sly"), "Be my guest.")),
          ("Skambutis Ruby", "Lygi skiriamoji linija.", call("5", "A hundred a word?")), ("„Mm-hm.“", "Ji nenustoja dažytis.", call("6", None, True)), ("Skaitiklis iššoka", "100 $ už žodį.", psay("7", pod("press_open", "calm", "$0"), "Tell me everything.", "vale", TWO)),
          ("Trys žodžiai: 300 $", "Trys atskiri šuoliai.", psay("8", pod("vale", "point", "$300", ray=True), "UptimeZ finds everyone!", "point", TWO)), ("NAUJA: Donas kalba", "Suma lekia.", talk("calm", "$5,400")), ("NAUJA: ir kalba", "Vale jau su telefonu.", talk("point", "$11,800", "vale_phone")),
          ("„Twelve-six.“", "12 600 $, jau uždirbta.", psay("9", pod("phone_mid", "point", "$12,600"), "Twelve-six.", "vale", TWO)), ("Ruby išgirsta", "Ji pati nepastebi.", S.smeared()), ("Donas pamato sumą", "Spinduliai tik 8 ir čia.", psay("11", pod("vale_turned", "shock", "$12,800", True, True), "I'm paying?!", "shock", TWO)), ("„Who is?“", "Visiška ramybė.", psay("12", S.scene([S.V1("vale_mid")]), "Who is?", "vale", VAL)),
          ("NAUJA: Donas galvoja", "Panika, tada mintis.", C0.crop(S.scene([S.D1("worry")]), 380, 556, 700)), ("„My dad!“", "Pasididžiavimas.", psay("13", S.scene([S.D1("point")]), "My dad!", "point", DN)), ("Father žiūri podkastą", "Šaltas žvilgsnis.", room("14", "What am I paying for?", "O", T1, S.FAR)), ("Jam atsako televizorius", "Pakyla tik vienas antakis.", S.tvline(room("15", None, None, T2, S.FAR, brow=22), "And another thing!")),
          ("„How much for silence?“", "Vėl ramybė. TV nebekarpomas.", room("16", "How much for silence?", "C", T2, S.NEAR, True, tv=False)), ("„Double.“", "Nepaliesta.", psay("17", S.scene([S.V1("phone_smirk")]), "Double.", "vale", VAL)), ("PAID", "Tyla. Vale vos šypteli.", None)]
    v1 = S.V1; S.V1 = lambda n: v1("press_smirk" if n == "vale_press" else n); P_[-1] = P_[-1][:2] + (C0.crop(S.end(), *TWO),); S.V1 = v1
    f_ = lambda q, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), q); n = 6; R = -(-len(P_) // n); G = Image.new("RGB", (n * 446 + 26, R * 850 + 20), "white"); D = ImageDraw.Draw(G); O = os.path.join(B1.H, "board", "don_podcast_v8"); os.makedirs(O, exist_ok=True)
    for i, (a, b, im) in enumerate(P_):
        cv2.imwrite(os.path.join(O, "%02d.png" % (i + 1)), im); x, y = 26 + i % n * 446, 20 + i // n * 850; G.paste(Image.fromarray(cv2.resize(im, (420, 747), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); D.text((x, y + 755), "%d. %s" % (i + 1, a), font=f_(22), fill=(170, 20, 20) if a.startswith("NAUJA") else (20, 20, 20)); D.text((x, y + 788), b, font=f_(18, False), fill=(90, 90, 90))
    G.save("/tmp/Be_My_Guest_lenta.png"); print("bubble faults", [(s, k[1]) for s, k in C0.BUB.items() if s[:2] in ("k7", "p7", "r7", "b6") and (k[1] is None or k[1][0] < 18 or k[1][2] > 522 or k[1][3] > 720)])
