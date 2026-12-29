"""Word of Mouth, the Zoe film ("Anonymous"): the board with lines, v1 (Tomas 28 Dec 07:01-07:10). Stills only, library pictures only.
    python3 wom_zoe_board_v1.py -> /tmp/zoe/*.png, /tmp/Zoe lenta.png; the bubble gate runs on every line."""
import os, sys
import cv2, cairo, numpy as np
import wom_04_board_v1 as F
B, K, put, nogrey, bub, W, HH, INK, S2, ST = F.B, F.K, F.put, F.nogrey, F.bub, F.W, F.HH, F.INK, F.S2, F.ST
D = lambda *a: os.path.join(F.H, "wom_zoe", *a); L = lambda p: cv2.imread(os.path.join(S2, p)); OUT = "/tmp/zoe"; os.makedirs(OUT, exist_ok=True)
fit = lambda i: cv2.resize(i, (W, HH), interpolation=cv2.INTER_AREA)
def cam(i, x, y, w): return cv2.warpAffine(i, np.float32([[W / w, 0, -x * W / w], [0, W / w, -y * W / w]]), (W, HH), flags=cv2.INTER_CUBIC if w < W else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
def text(img, s, x, y, z, col, font="Lilita One"):
    def f(c): c.select_font_face(font); c.set_font_size(z); e = c.text_extents(s); c.move_to(x - e.width / 2 - e.x_bearing, y); c.set_source_rgb(*col); c.show_text(s)
    return K.cv(img, f)


# ---- 1 the photo is taken; the club's lion is painted out
def kiosk():
    i = cv2.imread(D("zoe_photo_src.png")); k = np.zeros(i.shape[:2], np.uint8); cv2.ellipse(k, (1048, 2012), (43, 52), 0, 0, 360, 255, -1); g = np.median(i[2040:2070, 985:1000].reshape(-1, 3), 0); q = cv2.GaussianBlur(k, (5, 5), 0)[..., None] / 255.; return np.uint8(i * (1 - q) + g * q)


# ---- 2 her phone (E04's picture): her photo, and nobody has seen it
def phone():
    i = L("episodes/04-first-contract/set/set_gemini/insert/33_insert_waitress_shifted.png"); s = np.full((HH, W, 3), (250, 247, 246), np.uint8); p = ST[0][940:940 + 1180, 330:330 + 1180 * 940 // 1000]; p = p[:, :1110]; s[210:1210, 70:1010] = cv2.resize(p, (940, 1000), interpolation=cv2.INTER_AREA); cv2.rectangle(s, (70, 210), (1010, 1210), (190, 186, 184), 4)
    s = text(text(s, "MY VIDEO", 540, 140, 84, (.12, .12, .15)), "0", 540, 1590, 400, (.88, .11, .2)); s = text(s, "VIEWS", 540, 1790, 170, (.1, .1, .12)); q = np.float32([(782, 1072), (1164, 1092), (1116, 1908), (734, 1872)]); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (W, 0), (W, HH), (0, HH)]), q); h, w = i.shape[:2]
    m = cv2.warpPerspective(np.full((HH, W), 255, np.uint8), M, (w, h), flags=cv2.INTER_AREA); t = cv2.warpPerspective(cv2.GaussianBlur(s, (0, 0), 1.2), M, (w, h), flags=cv2.INTER_LINEAR); m = cv2.erode(m, np.ones((5, 5), np.uint8))[..., None] / 255.; return np.uint8(i * (1 - m) + t * m)


# ---- the people
def ruby(n):
    """a library pose without its studio: the outline is closed, so what is bright and touches the edge is studio."""
    i = L("characters/ruby_library/ruby_%s.png" % n); k = 1080 / i.shape[1]; i = cv2.resize(i, None, fx=k, fy=k); n_, l = cv2.connectedComponents((i.max(2) > 92).astype(np.uint8), connectivity=4); out = np.zeros(n_, bool); out[np.unique(np.r_[l[0], l[:, 0], l[:, -1]])] = True; out[0] = False; m = (~out[l]).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); n_, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8); return np.dstack([i, cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)) * 255, (3, 3), 0)])
Z = L("characters/npc_walkers/waitress/sheet_32a_picked.jpg"); FAM = L("characters/politician/gemini/family_front_picked.jpg"); SU = L("characters/politician/gemini/suzan_sheet_picked.jpg")
def part(s, x0, y0, x1, y1, tol=12): i = s[y0:y1, x0:x1]; h, w = i.shape[:2]; o = nogrey(i, tol, ((4, 4), (w - 5, 4), (4, h // 2), (w - 5, h // 2))); g = np.uint8(np.abs(i.astype(int) - i[4, 4].astype(int)).max(2) < 13); n, l, st, _ = cv2.connectedComponentsWithStats(g); m = np.isin(l, [q for q in range(1, n) if st[q, 4] > 150]); o[..., 3] = np.minimum(o[..., 3], 255 - cv2.GaussianBlur(cv2.dilate(np.uint8(m), np.ones((3, 3), np.uint8)) * 255, (3, 3), 0)); o[..., 3] = cv2.erode(o[..., 3], np.ones((4, 4), np.uint8)); return o
def quiet(b):
    """the boy knows: he looks down and says nothing (his own drawing, lids and a shut mouth in code)."""
    b = b.copy(); z = 8; P = lambda x, y: (int((x - 1090) * z), int((y - 420) * z)); sk = tuple(int(v) for v in np.median(b[250:262, 190:220, :3].reshape(-1, 3), 0)) + (255,); ink = (24, 20, 34, 255)
    cv2.ellipse(b, P(1303, 778), (64 * z, 30 * z), 0, 0, 360, sk, -1, cv2.LINE_AA, 3); cv2.ellipse(b, P(1303, 790), (24 * z, 9 * z), 0, 200, 340, ink, 5, cv2.LINE_AA, 3)
    for x in (1244, 1364): cv2.ellipse(b, P(x, 686), (31 * z, 31 * z), 0, 0, 360, (250, 250, 250, 255), -1, cv2.LINE_AA, 3); cv2.circle(b, P(x - 6, 704), 13 * z, (22, 44, 92, 255), -1, cv2.LINE_AA, 3); cv2.circle(b, P(x - 6, 706), 7 * z, (16, 14, 20, 255), -1, cv2.LINE_AA, 3); cv2.ellipse(b, P(x, 686), (37 * z, 38 * z), 0, 180, 360, sk, -1, cv2.LINE_AA, 3); cv2.line(b, P(x - 36, 686), P(x + 36, 686), ink, 5, cv2.LINE_AA, 3)
    return b
ZF = lambda: part(Z, 430, 60, 800, 1000); ZH = lambda n: part(Z, (430, 890, 1355, 1815)[n], 1005, (430, 890, 1355, 1815)[n] + 330, 1385)


# ---- 3 DOWNTIME: the bill
def folder(img, x, y, k, open_=False):
    if not open_:
        def f(c): c.translate(x, y); c.scale(k, k); K.shape(c, [(-150, -34), (120, -44), (158, 30), (-128, 44)], (.16, .11, .13), 9); K.shape(c, [(-128, 44), (158, 30), (158, 44), (-126, 58)], (.09, .06, .08), 7); c.rectangle(-20, -14, 60, 22); c.set_source_rgb(.86, .68, .32); c.fill()
        return K.cv(img, f)
    s = np.zeros((HH, W, 3), np.uint8)
def cafe(): i = L("location-pack/art/06_Cafe_base.png"); return cv2.resize(i, (int(i.shape[1] * 1.7), int(i.shape[0] * 1.7)), interpolation=cv2.INTER_CUBIC)
def table(bg, out):
    """the round table drawn again over whoever sits behind it."""
    m = np.zeros(bg.shape[:2], np.uint8); cv2.ellipse(m, (int(456 * 1.7), int(945 * 1.7)), (int(247 * 1.7), int(63 * 1.7)), 0, 0, 360, 255, -1); m[int(945 * 1.7):int(955 * 1.7), int(209 * 1.7):int(703 * 1.7)] = 255; cv2.ellipse(m, (int(456 * 1.7), int(955 * 1.7)), (int(247 * 1.7), int(65 * 1.7)), 0, 0, 180, 255, -1); m[int(1010 * 1.7):, int(428 * 1.7):int(484 * 1.7)] = 255; m = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; return np.uint8(out * (1 - m) + bg * m)
def cafe_shot():
    bg = cafe(); o = bg.copy(); r = ruby("R12"); put(o, r, .82, 610, 640, piv=(400, 60)); y = int(985 * 1.7); o[y:] = bg[y:]; o = table(bg, o); put(o, ZF(), 1.72, 1190, 700, piv=(150, 10)); return folder(cam(o, 330, 590, 1080), 470, 1000, 1.05)
def bill():
    o = np.full((HH, W, 3), (74, 150, 226), np.uint8); o[:] = np.median(cafe()[1560:1640, 600:950].reshape(-1, 3), 0)
    def f(c):
        c.translate(540, 900); c.rotate(-.05)
        for a, b in ((-500, 0), (0, 500)): K.shape(c, [(a, -400), (b, -400), (b, 400), (a, 400)], (.16, .11, .13), 14)
        K.shape(c, [(-460, -355), (-40, -355), (-40, 355), (-460, 355)], (.97, .96, .92), 8); c.set_source_rgb(.09, .06, .08); c.set_line_width(10); c.move_to(0, -400); c.line_to(0, 400); c.stroke(); K.shape(c, [(40, 60), (460, 60), (460, 360), (40, 360)], (.23, .16, .18), 9)
    o = K.cv(o, f); p = cv2.resize(ST[0][960:2160, 470:1190], (384, 640), interpolation=cv2.INTER_AREA); put(o, np.dstack([p, np.full(p.shape[:2], 255, np.uint8)]), 1., 540, 900, 2.9, piv=(192 + 250, 320))
    n = L("ruby-tv/03-dad/gemini/ruby_note_take.jpg"); a = n[720:1010, 1330:2440]; q = a.astype(int); mg = (q[..., 0] > 150) & (q[..., 2] > 150) & (q[..., 1] < 110); al = cv2.GaussianBlur(cv2.erode(np.uint8(~mg) * 255, np.ones((5, 5), np.uint8)), (3, 3), 0); hand = np.dstack([a, al])[:, ::-1].copy(); put(o, hand, .95, 640, 1080, 28., piv=(60, 185)); return o


# ---- 4-6 the studio
CH = cv2.imread(D("studio_empty_chair.png")); print(CH.shape)
def square(img, x, y, w, h):
    """the show's idea of a disguise: big soft squares over her eyes only."""
    z = img[y:y + h, x:x + w]; n = 5; s = cv2.resize(z, (n, max(2, round(n * h / w))), interpolation=cv2.INTER_AREA); img[y:y + h, x:x + w] = cv2.resize(s, (w, h), interpolation=cv2.INTER_NEAREST); return img
def zoe(n=0, mask=True, strap="???", k=2.6, top=330):
    """in the guest's chair: the big head of her sheet on her own body; the show's name strap lies where the two meet."""
    o = cam(CH, 560 + (840 - 560) * 0, 700, 560); f = ZF(); put(o, f, k * 1.13, 540, top + 278 * k, piv=(152, 262)); h = ZH(n); put(o, h, k, 540, top, piv=(163, 0))
    if mask: square(o, int(540 - 100 * k), int(top + 150 * k), int(200 * k), int(68 * k))
    if strap: y = int(top + 366 * k); cv2.rectangle(o, (90, y), (990, y + 130), (40, 30, 170), -1); cv2.rectangle(o, (90, y), (990, y + 130), (236, 244, 250), 8); o = text(o, strap, 540, y + 92, 74, (1, .97, .9))
    return o
RUBYF = lambda n: cv2.resize(L("characters/ruby_library/ruby_%s.png" % n), None, fx=1, fy=1)
def host(n): i = L("characters/ruby_library/ruby_%s.png" % n); return cam(i, 0, 0, i.shape[1])


# ---- 7 the Cains at home
def home(suz=3, boy=0, tv=None):
    img = K.bare(); q = cv2.resize(tv[470:470 + 607, :], (1280, 720), interpolation=cv2.INTER_AREA); img = K.P.s2_tv.on_plate(img, q, hang=False, std=K.FLAT_TV); base = img.copy()
    s = part(SU, (50, 455, 875, 1290, 1720, 2135)[suz], 945, (50, 455, 875, 1290, 1720, 2135)[suz] + 385, 1398); put(img, s, 1.02, 158, 1438, piv=(192, 452)); b = part(FAM, 1090, 420, 1520, 1130); b = quiet(b) if boy else b; put(img, b, .82, 938, 1438 + 130, piv=(210, 700)); img[1438:] = base[1438:]
    m, ln = K.cain(4 if boy else 1, 2.25); K.V.blit(img, m, int(560 - m.shape[1] / 2), int(1438 - ln)); return img


def board():
    O = []; add = lambda n, im, t: (O.append((n, im, t)), cv2.imwrite("%s/%s.png" % (OUT, n), im))
    add("1", cam(kiosk(), 60, 560, 1130), "Zoe fotografuoja, bijo"); add("2", cam(phone(), 130, 560, 1130), "Niekas nežiūri")
    add("3a", cafe_shot(), "DOWNTIME: sąskaita, prašom"); add("3b", bill(), "Vietoj sąskaitos nuotrauka")
    rb = lambda n, k, t: bub(host(n), k, t, (445, 430, 270), (463, 640), (463, 700)); add("4a", rb("R19", "4a", "Our witness is anonymous."), "Studija"); z = zoe(0); ztv = zoe(0, True, None, 1.75, 500); add("4b", z, "Tikrai anoniminė"); add("5a", rb("R01", "5a", "Who is he?"), ""); add("5b", bub(zoe(3), "5b", "I don't know.", (540, 330 + 190 * 2.6, 230), (540, 330 + 262 * 2.6), (540, 330 + 306 * 2.6)), "Ji žino"); add("6a", rb("R07", "6a", "Thank you, Zoe."), ""); add("6b", zoe(2, True, "WAITRESS, DOWNTIME"), "Juosta ją išduoda")
    fc = lambda x, y: (560 + (x - 154.5) * 2.25, 1438 + (y - 276) * 2.25); h = home(4, 0, ztv); mw, B.speech.MAX_W[0] = B.speech.MAX_W[0], 200; add("7a", bub(h, "7a", "Anybody know who she is?", (*fc(152, 118), 118), fc(152, 153), fc(152, 172)), "Cain nepažįsta"); B.speech.MAX_W[0] = mw; add("7b", home(3, 1, ztv), "Visi tyli")
    return O


if __name__ == "__main__":
    O = board(); print(B.FAULT); w, h = 432, 768; from PIL import Image, ImageDraw, ImageFont; import subprocess
    fp = subprocess.run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"], capture_output=True, text=True).stdout; T, G = ImageFont.truetype(fp, 25), ImageFont.truetype(fp, 20); n = 4; R_ = -(-len(O) // n); S = Image.new("RGB", (n * (w + 16) + 16, R_ * (h + 86) + 10), "white"); d = ImageDraw.Draw(S)
    for i, (k, im, t) in enumerate(O): x, y = 16 + i % n * (w + 16), 10 + i // n * (h + 86); d.text((x, y), k, "black", font=T); d.text((x + 54, y + 4), t, (70, 70, 70), font=G); S.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + 38))
    S.save("/tmp/Zoe lenta.png")
