""""Be My Guest", board v4 (Tomas, 23 Dec 19:09: Vale phones Ruby from the podcast and asks if it is 100 a word, she is putting on lipstick with the other hand; 19:10: Father watches the podcast on the TV in his room and cannot see what he is paying for).
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_board_v4.py -> board/don_podcast_v4/*.png, /tmp/Don_podcast_lenta_v4.png"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_board_v3 as B3, ruby_lipstick as RL
B1, B2, C0, V, P, INK, txt, paint = B3.B1, B3.B2, B3.C0, B3.V, B3.P, B3.INK, B3.txt, B3.paint; pod, say, POD, DC, VC = B3.pod, B3.say, B3.POD, B3.DC, B3.VC; W, HH = 1080, 1920
ruby = lambda n, sm, s: (lambda im: C0.bubble("dpv4" + n, im, s, C0.RF, C0.RM, C0.RC) if s else im)(C0.crop(RL.lipstick(sm), 40, 0, 1000))
DROP = 112


def tvpic(im):
    """the podcast as his TV shows it: both of them and the meter."""
    q = im[880:1770]; k = 608 / q.shape[0]; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); s = (1080 - q.shape[1]) // 2; bg = cv2.GaussianBlur(cv2.resize(q, (1080, 608)), (0, 0), 22); bg[:, s:s + q.shape[1]] = q; return (bg).astype(np.uint8)


def room(n, text, code, scr, cam=(0, 0, 1080), phone=False):
    """Father's room: the TV on the red wall over him, the bill on his table; its light on his face."""
    FA = B3.FA; o = np.zeros_like(FA); o[:HH - DROP] = FA[DROP:]; o[HH - DROP:] = FA[-40:-20].mean((0, 1)); m = (544, 1233 - DROP)
    if code:
        sk = np.median(o[m[1] + 30:m[1] + 42, 516:572].reshape(-1, 3), 0); o = B3.AD.B.lips_on(o, m[0], m[1], 96, 34, 2.3, code, sk, None, .8) if hasattr(B3.AD, "B") else B3.AD.lips_on(o, m[0], m[1], 96, 34, 2.3, code, sk, None, .8)
    tv = cv2.resize(scr, (720, 405), interpolation=cv2.INTER_AREA); o = V.s2_tv.on_plate(o, scr, hang=True, std=V.s2_tv.STD); y, x = np.mgrid[0:HH, 0:W].astype(np.float32); g = (np.exp(-((x - 540) / 420) ** 2 - ((y - 820) / 330) ** 2) * np.clip((y - 716) / 150, 0, 1) * .22)[..., None]; o = np.clip(o * (1 - g * .3) + np.float32((235, 150, 190)) * g, 0, 255).astype(np.uint8)

    def fn(c):
        B3.bill(c, 330, 1812, -.05, "$13,000", .82)
        if phone:                                                   # his phone lies on the table, on speaker
            c.save(); c.translate(780, 1812); c.rotate(.05); V.rr(c, -170, -62, 340, 124, 20); V.fs(c, (.13, .13, .16), 7); V.rr(c, -146, -44, 292, 88, 8); V.fs(c, (.10, .52, .54), 3); txt(c, "MR. VALE", 0, 18, 52, (1, 1, 1)); c.restore()
    o = C0.crop(paint(o, fn), *cam); z = W / cam[2]; t = lambda a, b: ((a - cam[0]) * z / 2, (b - cam[1]) * z / 2); return C0.bubble("dpv4" + n, o, text, t(544, 1120 - DROP) + (95 * z,), t(*m), t(544, 1322 - DROP)) if text else o


T1, T2 = tvpic(pod("vale", "point", "$13,000", True)), tvpic(pod("vale", "point", "$13,300", True)); D3 = {n: im for n, im, *_ in B3.S}
tv_line = lambda im: paint(im, lambda c: (V.rr(c, 470, 728, 420, 74, 6), V.fs(c, (1, 1, 1), 5), c.move_to(640, 730), c.line_to(664, 704), c.line_to(684, 730), c.close_path(), V.fs(c, (1, 1, 1), 5), c.rectangle(642, 730, 40, 8), c.set_source_rgb(1, 1, 1), c.fill(), txt(c, "And another thing!", 680, 781, 45, INK)))
S = [("1", D3["1"], "Prie Benny kiosko.", "Donas užkalbina nepažįstamą Vale'ą."),
     ("2", D3["2"], "Vale'as pakviečia jį į podkastą.", "Donas mano, kad tai nemokama."),
     ("3", say("41", pod("phone_mid", "calm", "$0"), "Ruby. A hundred a word?", "vale", POD, "pod"), "Podkaste Vale'as skambina Ruby:", "„Šimtas už žodį?“ Donas nieko neįtaria."),
     ("4", ruby("4", 0, "Mm-hm."), "Ruby dažosi lūpas kita ranka.", "Atsakyti žodžiais negali: „Mm-hm.“"),
     ("5", say("42", pod("press_open", "calm", "$0"), "Tell me everything.", "vale", POD, "pod"), "Vale'as įjungia skaitiklį.", "100 $ už kiekvieną žodį."),
     ("6", D3["4"], "Trys žodžiai: 300 $.", "Donas skaitiklio nemato."),
     ("7", say("43", pod("phone_mid", "point", "$12,600", ray=True), "Twelve thousand.", "vale", VC, "pod"), "Po valandos Donas vis dar kalba.", "Vale'as praneša Ruby sumą."),
     ("8", ruby("8", 1., None), "Ruby išgirsta sumą.", "Lūpdažis per visą skruostą."),
     ("9", D3["6"], "Donas pamato skaitiklį.", "Už šituos du žodžius – dar 200 $."),
     ("10", D3["7"], "Vale'as ramiai klausia:", "tai kas moka?"),
     ("11", D3["8"], "Donas prisimena tėtį.", "Dar du žodžiai, dar 200 $."),
     ("12", room("12", "What am I paying for?", "O", T1), "Tėtis savo kambaryje žiūri podkastą.", "Nesupranta, už ką moka."),
     ("13", tv_line(room("13", None, None, T2)), "Jam atsako televizorius.", "Donas: dar trys žodžiai, dar 300 $."),
     ("14", room("14", "How much for silence?", "C", T2, (0, 0, 1080), True), "Tėtis paskambina Vale'ui:", "„O kiek kainuoja tyla?“"),
     ("15", say("44", pod("phone_open", "point", "$13,300", True), "Double.", "vale", VC, "pod"), "Vale'as:", "„Dvigubai.“"),
     ("16", D3["12"], "Tėtis sumokėjo. Eteris išjungtas.", "Donas kalba toliau, niekas negirdi.")]
if __name__ == "__main__":
    O = os.path.join(B1.H, "board", "don_podcast_v4"); os.makedirs(O, exist_ok=True); f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); w, h = 560, 996; G = Image.new("RGB", (4 * (w + 26) + 26, 4 * (h + 140) + 26), "white"); dr = ImageDraw.Draw(G)
    for i, (n, im, a, b) in enumerate(S):
        cv2.imwrite(os.path.join(O, n + ".png"), im); x, y = 26 + (i % 4) * (w + 26), 26 + (i // 4) * (h + 140); G.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); dr.text((x, y + h + 12), "%s. %s" % (n, a), font=f(24), fill=(20, 20, 20)); dr.text((x, y + h + 50), b, font=f(22, False), fill=(90, 90, 90))
    G.save("/tmp/Don_podcast_lenta_v4.png"); print("faults", [(s, k[1]) for s, k in C0.BUB.items() if s.startswith("dpv") and (k[1] is None or not (k[1][0] >= 18 and k[1][2] <= 522 and k[1][3] <= 770))])
