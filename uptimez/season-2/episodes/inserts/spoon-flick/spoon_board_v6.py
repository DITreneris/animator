"""The spoon flick, stills v6 (Tomas 28 Dec 14:19, "do we have Sofía's expressions? she does not act it through", with the third outside audit): she acts (sofia_act: the canon's faces on his poses), the memory is a real spill, Father appears after the puddle, and the last word is his: he flicks HER.
  SOFIA_LIB3=<library_v3> python3 spoon_board_v6.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v5 as Y, cv2, numpy as np, math, cairo
from spoon_board_v5 import A, V, M, H, cup, P, drops, NEAR, WIDE, CLOSE, DUO, EYE, HERE, cloud, IN
from spoon_board_v3 import INK, BROWN, pool; import sofia_act as SA, oops_cuts as O; EN = M.EN; TWO = (697, 366, 2.72)
def S(pose, face, *a, **k): q = SA.act(pose, face, *a, **k); return lambda c: O.lay(c, q)
def warp(f, x, y, w): a = cv2.imread(HERE + "/memory/" + f); s = a.shape[1] / 1080.; x, y, w = x * s, y * s, w * s; z = 1080 / w; return cv2.warpAffine(a, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def drop(k, x, y, r, a):
    c = k.c; c.save(); c.translate(x, y); c.rotate(math.radians(a)); c.move_to(r * 2.1, 0); c.curve_to(r * .6, -r * .55, r * .3, -r, -r * .1, -r); c.curve_to(-r * 1.35, -r, -r * 1.35, r, -r * .1, r); c.curve_to(r * .3, r, r * .6, r * .55, r * 2.1, 0); c.close_path(); c.set_source_rgb(*BROWN); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
def lake(k):
    """hours of it: the lake runs out of the picture, rings everywhere, the wall has had its share"""
    c = k.c; g = np.random.default_rng(11)
    for i in range(30):          # the wall: spots, a few of them have run down and stopped in a bead
        x, y, r = g.uniform(436, 508), 322 + 66 * g.random(), g.uniform(1.2, 4.2); c.set_source_rgba(.40, .25, .13, .9); c.save(); c.translate(x, y); c.rotate(g.uniform(-.6, .6)); c.scale(1.35, 1); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); c.fill()
        if r > 3: l = r * g.uniform(3, 6); c.set_line_cap(1); c.set_line_width(1.5); c.move_to(x, y); c.line_to(x, min(y + l, 407)); c.stroke(); c.new_path(); c.arc(x, min(y + l, 407), 1.5, 0, 7); c.fill()
    for i in range(46):
        x, y, r = g.uniform(436, 604), g.uniform(436, 560), g.uniform(5, 17)
        if x + r > 530 and y < 522: continue          # the shredder stands there
        c.save(); c.translate(x, y); c.scale(r, r * .32); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(.45, .30, .17, .30); c.fill_preserve(); c.set_source_rgba(.36, .22, .11, .6); c.set_line_width(1.7); c.stroke()
    pool(k, 474, 497, (52, 58, 66, 80, 100, 94, 86, 95, 104, 96, 88, 94, 101, 80, 64, 55), 1); A.flood_rings(k)
def dad_beside(lips=None, up=1.0, x=747):
    """Father in the hall at her side, his own spoon still dripping, his face as ever"""
    def f(k):
        c = k.c; s = .60; q = dict(EN.DAD); EN.DAD.update(x=x, feet=500, s=s); keep, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False; lid, EN.DC.FATHER_LID[0] = EN.DC.FATHER_LID[0], 10.3
        try:
            with M.GA.armless(): hx, hy = EN.DC.father(k, x, 500, s, look=(-1.0, 0.0))["head"]
            if lips is not None: import iwry_mouths as IM; c.save(); c.translate(hx, hy + 16.4 * s / q["s"]); z = .37 * s / q["s"]; c.scale(z, z); IM.mouth(k, 0, 0, lips, EN.DC.SKIN_F, erase=(23, 11)); c.restore()
            EN.lay(k, (hx, hy), "hang"); c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); G = M.GRIP; z = s / G["u"]; at = lambda p: (hx + (p[0] - G["head"][0]) * z, hy + 40 * (1 - up) + 26 + (p[1] - G["head"][1]) * z); sh, el = (hx + 40 * s, hy + 57 * s), at((775, 720)); c.set_line_cap(1)
            for w, col in ((33, INK), (26, EN.DC.VELVET)): c.set_line_width(w * s); c.set_source_rgb(*col); c.move_to(*sh); c.line_to(*el); c.stroke()
            X, Y_ = at((672, 250)); steel = (.80, .81, .83)
            for w, col in ((4.2, INK), (2.1, steel)): c.set_line_width(w); c.set_source_rgb(*col); c.move_to(X, Y_ + 18); c.line_to(X, Y_ - 20); c.stroke()
            c.save(); c.translate(X, Y_ - 27); c.scale(1, 1.5); c.new_path(); c.arc(0, 0, 5.8, 0, 7); c.restore(); c.set_source_rgb(*steel); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.5); c.stroke(); c.save(); c.translate(X, Y_ - 25.5); c.scale(1, 1.3); c.new_path(); c.arc(0, 0, 3.9, 0, 7); c.restore(); c.set_source_rgb(*BROWN); c.fill()
            a = M.grip(); gx, gy = at(G["head"]); c.save(); c.translate(gx, gy); c.scale(z / 2, z / 2); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), -G["head"][0] * 2, -G["head"][1] * 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); EN.DC.ring(k, *at(G["ring"]), .5 * s); c.restore()
        finally: EN.DAD.update(q); EN.DC.RING_ON[0] = keep; EN.DC.FATHER_LID[0] = lid
    return f
SPRAY = ((672, 384, 4.6, 190), (684, 372, 3.0, 175), (690, 392, 5.2, 186), (703, 378, 3.8, 180), (712, 396, 2.6, 195), (722, 383, 4.4, 182), (736, 390, 2.8, 176))
def spray(k): [drop(k, *q) for q in SPRAY]
def one_hand(f):
    A.PALM[0] = False
    try: return f()
    finally: A.PALM[0] = True
def her(im, cam, t, dx=0): return Y.her(im, cam, t, dx)
SHUT = lambda front, cam: H(front, cam=cam); OPEN = lambda front, cam: V.room(cam, front, None)          # OPEN: the blinds up and nobody behind the glass
ACT = (664, 336, 2.95)
FR = [("0:00", "šaukštelis puodelyje", lambda: SHUT(IN(1), NEAR)), ("0:00.4", "TĖKŠT", lambda: SHUT([cup, P(7), drops], NEAR)),
      ("0:00.8", "vaidina per stipriai", lambda: her(SHUT([cup, S(13, "fake")], CLOSE), CLOSE, "Oops! Your dress!")), ("0:01.6", "o šypsena išsprūsta", lambda: her(SHUT([cup, S(13, "leak")], CLOSE), CLOSE, "Oops! Your dress!")),
      ("0:02.0", "PRISIMENA: vynas lekia", lambda: cloud(warp("2_splash.png", 0, -60, 1080))), ("0:02.4", "Ruby sustingsta", lambda: cloud(warp("5_stain.png", 0, -60, 1080))), ("0:02.8", "Ruby liūdna, Sofía laiminga", lambda: cloud(warp("6_hands.jpg", 20, 225, 760))),
      ("0:03.4", "veidas išsijungia", lambda: SHUT([cup, S(16, "flat")], CLOSE)), ("0:03.8", "nepatenkinta savimi", lambda: her(SHUT([cup, S(18, "disgust")], CLOSE), CLOSE, "Too fake. Again.")), ("0:04.9", "vėl tėkšt, ji dar viena", lambda: SHUT([cup, P(7), drops], WIDE)),
      ("0:05.5", "PLIUKT: treniruojasi seniai", lambda: V.eyeline(V.room(EYE, [lake, cup, P(10)]))), ("0:06.1", "o čia žiūri Dad", lambda: M.shot4a("JUDGE")), ("0:06.7", "ji sustingsta: įkliuvo", lambda: H([cup, S(25, "freeze")], "JUDGE", DUO)),
      ("0:07.2", "tyla. Jis turi SAVO šaukštelį", lambda: one_hand(lambda: H([cup, S(25, "freeze")], "TWIN", DUO))), ("0:07.7", "Dad parodo, kaip reikia", lambda: Y.dad(H([cup, S(25, "watch")], "TWIN", DUO), "I'm so sorry.")),
      ("0:09.1", "dabar ji tikrai vaidina", lambda: her(H([cup, S(25, "plead", "heart")], "JUDGE", ACT), ACT, "I'm so sorry!", -78)), ("0:09.9", "net ašara", lambda: her(H([cup, S(25, "plead_a", "heart", .55)], "JUDGE", ACT), ACT, "I'm so sorry!", -78)), ("0:10.4", "ašara dingo. Dad irgi", lambda: OPEN([cup, S(25, "smug2", "heart")], ACT)),
      ("0:10.8", "TĖKŠT į ją pačią", lambda: OPEN([cup, S(17, "hit", stain=.1), spray], TWO)), ("0:11.2", "pažiūri į palaidinę", lambda: OPEN([cup, S(25, "down", stain=.6)], ACT)),
      ("0:11.6", "Dad jau šalia", lambda: M.side(OPEN([dad_beside("A"), cup, S(25, "murder", stain=1.0)], TWO), "Too fake. Again.", *TAIL)), ("0:12.8", "vėl semia = pirmas kadras", lambda: SHUT(IN(1), NEAR))]
TAIL = (M.S.to540((735, 290), TWO), *(int(v) for v in M.S.to540((700, 246), TWO)))
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); L = len(FR); N = list(map(int, os.environ.get("ONLY", " ".join(map(str, range(1, L + 1)))).split()))
    for i in N: cv2.imwrite("%s/%d.png" % (OUT, i), FR[i - 1][2]())
    if len(N) == L:
        from PIL import Image, ImageDraw, ImageFont
        w, h, g, C = 400, 711, 70, 6; R = -(-L // C); I = Image.new("RGB", (C * (w + 10) + 10, R * (h + g) + 10), "white"); D = ImageDraw.Draw(I); F = lambda b, z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % b, z)
        for i, (t, q, _) in enumerate(FR): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d · %s" % (i + 1, t), "black", F("-Bold", 23)); D.text((x, y + 30), q, "black", F("", 20)); I.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 8))
        I.save(OUT + "/lenta.png")
