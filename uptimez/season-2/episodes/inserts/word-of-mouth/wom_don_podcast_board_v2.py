""""Be My Guest", board v2 (Tomas, 23 Dec 18:32: "a very unclear sheet, revise"). One plain mechanism instead of the raised finger: a taxi meter on the podcast's desk runs while Don talks. Nine large pictures, each with a Lithuanian line under it that says what happens.
    python3 wom_don_podcast_board_v2.py -> board/don_podcast_v2/*.png, /tmp/Don_podcast_lenta_v2.png"""
import os, sys, math, cairo, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_board_v1 as B1
C0, V, P, INK, W, HH = B1.C0, B1.V, B1.P, B1.INK, 1080, 1920; EL, EP = 1490, B1.EP; XL, XR, K = 288, 772, .98


def txt(c, s, x, y, size, col, face="Lilita One", line=0):
    c.select_font_face(face, 0, 1 if face != "Lilita One" else 0); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.width / 2 - e.x_bearing, y); c.text_path(s)
    if line:
        c.set_source_rgb(*INK); c.set_line_width(line); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def paint(img, fn):
    b, s, c = V.surf(); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); return V.over(img, b)


def lift(v, d):
    """the car; the two of them; in front of them his boxes, and the boxes say what he is carrying."""
    img = B1.LIFT.copy(); hands = None
    for n, x in ((v, XL), ("don_" + d, XR)):
        b, h, t = B1.who(n); V.blit(img, cv2.resize(b, None, fx=K, fy=K, interpolation=cv2.INTER_AREA)[: int(t * K) + 10], int(x - 512 * K), EL - int(round(t * K)))
        hands = (h, x, t) if x == XL else hands

    def box(c, x, y, w, h, word):
        c.rectangle(x, y, w, h); c.set_source_rgb(.78, .58, .37); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.rectangle(x + w * .43, y + 4, w * .14, h - 8); c.set_source_rgb(.88, .74, .54); c.fill(); c.move_to(x - 14, y); c.line_to(x + w + 14, y); c.line_to(x + w - 12, y - 34); c.line_to(x + 12, y - 34); c.close_path(); c.set_source_rgb(.86, .67, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        if word:
            c.rectangle(x + w / 2 - 190, y + h * .30, 380, 116); c.set_source_rgb(.98, .95, .87); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); txt(c, word, x + w / 2, y + h * .30 + 82, 78, (.72, .10, .14))
    img = paint(img, lambda c: (box(c, 540, 1524, 510, 420, ""), box(c, 40, 1524, 520, 420, "PODCAST"))); h, x, t = hands; V.blit(img, cv2.resize(h, None, fx=K, fy=K, interpolation=cv2.INTER_AREA), int(x - 512 * K), EL + 4 - int(round(t * K))); return img


CARD = np.full((608, 1080, 3), (222, 242, 250), np.uint8)
CARD = B1.card("Today's guest:", "DON")


def meter(img, price, hot=False, ray=False):
    """the taxi meter on the front of the desk."""
    def fn(c):
        x, y, w, h = 268, 1520, 544, 236
        if ray:
            for i in range(16):
                a = i * math.pi / 8; c.move_to(540 + 318 * math.cos(a), 1640 + 168 * math.sin(a)); c.line_to(540 + 372 * math.cos(a), 1640 + 204 * math.sin(a)); c.set_source_rgb(1, .85, .30); c.set_line_width(13); c.stroke()
        V.rr(c, x, y, w, h, 26); V.fs(c, (.95, .76, .20), 9); V.rr(c, x + 24, y + 74, w - 48, h - 98, 14); V.fs(c, (.10, .06, .08), 7); txt(c, "PAY PER WORD", 540, y + 57, 50, INK); txt(c, price, 540, y + 181, 104, (1, .25, .16) if hot else (1, .66, .16), "DejaVu Sans Mono")
        for i in range(9):
            c.rectangle(x + 26 + i * 55, y + h - 17, 27, 9); c.set_source_rgb(*INK); c.fill()
    return paint(img, fn)


def pod(v, d, price, hot=False, ray=False):
    return meter(P.scene("podcast", [(v, B1.XV, B1.KV), ("don_" + d, B1.XD + B1.DX.get(d, 0), B1.KD)], CARD, props=[("mic", 1016, 1486, .56)], extra=P.button(272, 1478) if "press" in v else None), price, hot, ray)


def say(n, img, text, who, cam, room):
    old = (B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL)
    if room == "lift":
        B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL = XL, K, XR, K, EL
    o = B1.say("v2" + n, img, text, who, cam, room); B1.XVL, B1.KL, B1.XDL, B1.KDL, B1.EL = old; return o


L, POD, VC, DC = (0, 190, 960), (0, 170, 1000), (0, 800, 760), (320, 800, 760)
S = [("1", say("1", lift("vale", "point"), "I was on TV!", "point", (90, 190, 980), "lift"), "Liftas. Donas užkalbina Vale'ą.", "Vale'as veža dėžes savo podkastui."),
     ("2", say("2", lift("vale_open", "calm"), "Be my guest.", "vale", (0, 190, 980), "lift"), "Vale'as pakviečia Doną į podkastą.", "Donas mano, kad tai nemokama."),
     ("3", say("3", pod("press_open", "calm", "$0"), "Tell me everything.", "vale", POD, "pod"), "Podkastas. Vale'as įjungia skaitiklį.", "Kaip taksi: moki už kiekvieną žodį."),
     ("4", say("4", pod("vale", "point", "$1,000", ray=True), "UptimeZ finds everyone!", "point", (40, 170, 1040), "pod"), "Donas giriasi. Skaitiklis sukasi.", "Donas jo nemato."),
     ("5", say("5", pod("vale", "point", "$9,000", ray=True), "And another thing!", "point", (232, 610, 848), "pod"), "Donas negali sustoti.", "Kuo daugiau kalba, tuo brangiau."),
     ("6", say("6", pod("vale_turned", "shock", "$13,000", True), "I'm paying?!", "shock", (232, 610, 848), "pod"), "Donas pagaliau pamato sumą.", "Svečias pasirodo esąs mokėtojas."),
     ("7", say("7", pod("vale_mid", "worry", "$13,000", True), "Who is?", "vale", (0, 610, 848), "pod"), "Vale'as ramiai: „O kas moka?“", "Tik dėl šito jis Doną ir pakvietė."),
     ("8", say("8", pod("vale", "point", "$14,000", True, True), "My boss!", "point", (232, 610, 848), "pod"), "Donas išduoda Klientą.", "Vale'as gavo tai, ko norėjo."),
     ("9", say("9", pod("phone_mid", "calm", "$14,000", True), "Found him.", "vale", POD, "pod"), "Vale'as skambina Ruby: radau.", "Tai „tas, kuris moka“ iš #0 filmo.")]
if __name__ == "__main__":
    O = os.path.join(B1.H, "board", "don_podcast_v2"); os.makedirs(O, exist_ok=True); f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); w, h = 640, 1000; G = Image.new("RGB", (3 * (w + 30) + 30, 3 * (h + 170) + 30), "white"); dr = ImageDraw.Draw(G)
    for i, (n, im, a, b) in enumerate(S):
        cv2.imwrite(os.path.join(O, n + ".png"), im); x, y = 30 + (i % 3) * (w + 30), 30 + (i // 3) * (h + 170); q = cv2.resize(im, (w, int(w * 16 / 9)), interpolation=cv2.INTER_AREA); t = 0 if n in "5678" else 100 if n in "12" else 128; G.paste(Image.fromarray(q[t:t + h, :, ::-1]), (x, y)); dr.text((x, y + h + 14), "%s. %s" % (n, a), font=f(27), fill=(20, 20, 20)); dr.text((x, y + h + 56), b, font=f(25, False), fill=(90, 90, 90))
    G.save("/tmp/Don_podcast_lenta_v2.png")
    print([(s, [round(v) for v in k[1]]) for s, k in C0.BUB.items() if s.startswith("dpv2") and not (k[1][0] >= 18 and k[1][2] <= 522 and k[1][3] <= 760)])
