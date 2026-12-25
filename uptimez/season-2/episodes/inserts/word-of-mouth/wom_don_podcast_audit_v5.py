""""Be My Guest": the pictures that change after the outside audit (Tomas, 23 Dec 19:34): 0:01 a bagel on the raised finger, the bill without a sum, SILENCE FEE, the last picture that loops into the first.
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_audit_v5.py -> /tmp/Don_podcast_pataisymai_v5.png"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import wom_don_podcast_board_v4 as B4
B3, B2, B1, C0, V, P, INK, txt, paint = B4.B3, B4.B2, B4.B1, B4.C0, B4.V, B4.P, B4.INK, B4.txt, B4.paint


def tip(x0, e, k):
    fx, fy = B1.cell("point", *B1.MARK["point"][5]); return x0 + (fx - 512) * k, e - (847 - fy) * k


def finger_bagel(img, x, y, k=.86):
    """the bagel lands round the finger: its back half behind it, its front half over it."""
    o = img.copy(); cy = int(y + 74); o = paint(o, lambda c: B3.bagel(c, x + 2, cy, k)); h = int(6 * k); q = img[int(y) - 14:cy + h, int(x) - 34:int(x) + 36]; hs = cv2.cvtColor(q, cv2.COLOR_BGR2HSV); r, g, b = q[..., 2].astype(int), q[..., 1].astype(int), q[..., 0].astype(int); m = ((r > 200) & (r - b > 40)).astype(np.uint8); m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((11, 11), np.uint8)); m[:, :3] = 0
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None]; z = o[int(y) - 14:cy + h, int(x) - 34:int(x) + 36]; z[:] = (z * (1 - m) + q * m).astype(np.uint8); return o


X, Y = tip(B3.XR, B3.KE, B3.KX); hook = B3.ksay("51", finger_bagel(B3.kiosk("vale_turned", "point"), X, Y), "I was on TV!", "point")
_bill = B3.bill; B3.bill = lambda c, x, y, a, s="", k=1.: (_bill(c, x, y, a, "", k), c.save(), c.translate(x, y), c.rotate(a), c.scale(k, k), txt(c, "$100 PER WORD", 0, 34, 47, (.80, .12, .14)), c.restore()); room = B4.room("52", "How much for silence?", "C", B4.T2, (0, 0, 1080), True)
fee = B2.pod("phone_smirk", "point", "$26,600", True, True); fee = paint(fee, lambda c: (c.rectangle(290, 1532, 500, 56), c.set_source_rgb(.95, .76, .20), c.fill(), txt(c, "SILENCE FEE", 540, 1579, 52, INK))); fee = C0.crop(fee, *B3.VC)
end = P.scene("podcast", [("vale_press", B1.XV, B1.KV), ("don_point", B1.XD, B1.KD)], B2.CARD, props=[("mic", 1016, 1486, .56)], extra=P.button(272, 1478)); end = B2._m if 0 else B3.meter(end, "PAID"); end = paint(end, lambda c: (V.rr(c, 426, 704, 228, 78, 14), V.fs(c, (.25, .22, .25), 7), txt(c, "OFF AIR", 540, 760, 48, (.62, .58, .60)), c.rectangle(290, 1532, 500, 56), c.set_source_rgb(.95, .76, .20), c.fill(), txt(c, "SILENCE FEE", 540, 1579, 52, INK))); end = C0.crop(end, *B3.POD)
S = [(hook, "0:01 (naujas 1 kadras)", "Vale'as užmauna beigelį ant Dono piršto."), (room, "14: sąskaita be sumos", "Suma lieka tik televizoriuje."), (fee, "Po „Double.“", "2 × 13 300 = 26 600 $."), (end, "Pabaiga", "Vale'as išjungia. Pirštas = pirmas kadras.")]
f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); G = Image.new("RGB", (4 * 586 + 26, 996 + 140 + 26), "white"); d = ImageDraw.Draw(G)
for i, (im, a, b) in enumerate(S):
    x = 26 + i * 586; G.paste(Image.fromarray(cv2.resize(im, (560, 996), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, 26)); d.text((x, 1036), a, font=f(26), fill=(20, 20, 20)); d.text((x, 1076), b, font=f(22, False), fill=(90, 90, 90))
G.save("/tmp/Don_podcast_pataisymai_v5.png")
