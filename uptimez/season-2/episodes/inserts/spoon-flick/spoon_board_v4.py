"""The spoon flick, stills v4: board v3's cut with Tomas's own Sofía (oops_cuts).
  SOFIA_LIB3=<library_v3> python3 spoon_board_v4.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v3 as A, cv2, numpy as np, math, oops_cuts as O
from spoon_board_v3 import V, M, B, cup, cup_front, INK, BROWN
NEAR, WIDE, CLOSE, DUO, EYE = (597, 372, 2.66), (621, 366, 2.18), (640, 356, 3.02), (656, 332, 2.80), A.EYE
P = lambda n: lambda k: O.lay(k, n)
DROPS = ((523, 361, 2.0, 25), (516, 346, 3.4, 30), (524, 337, 2.0, 60), (508, 360, 2.8, 5), (512, 325, 5.0, 45), (503, 340, 3.2, 25), (503, 311, 5.6, 50))
def drops(k):
    for x, y, r, a in DROPS:
        c = k.c; c.save(); c.translate(x, y); c.rotate(math.radians(a)); c.move_to(r * 2.1, 0); c.curve_to(r * .6, -r * .55, r * .3, -r, -r * .1, -r); c.curve_to(-r * 1.35, -r, -r * 1.35, r, -r * .1, r); c.curve_to(r * .3, r, r * .6, r * .55, r * 2.1, 0); c.close_path(); c.set_source_rgb(*BROWN); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
H = A.hall; IN = lambda n: [cup, P(n), cup_front]
FR = [("0:00", "šaukštelis puodelyje", lambda: H(IN(1), cam=NEAR)), ("0:00.15", "užsimoja", lambda: H([cup, P(5)], cam=NEAR)), ("0:00.3", "TĖKŠT", lambda: H([cup, P(7), drops], cam=NEAR)),
      ("0:00.6", "repetuoja nekaltą veidą", lambda: A.her(H([cup, P(13)], cam=CLOSE), CLOSE)), ("0:01.4", "papurto galvą", lambda: H([cup, P(20)], cam=CLOSE)), ("0:02.0", "vėl tėkšt, už stiklo jau Dad", lambda: H([cup, P(7), drops], "ON", WIDE)),
      ("0:02.6", "Dad pažiūri žemyn", lambda: M.shot4a("TO")), ("0:03.2", "PLIUKT: ji čia jau seniai", lambda: V.eyeline(V.room(EYE, [A.flood, cup, P(10)]))), ("0:03.8", "nusileidžia vokai", lambda: M.shot4a("JUDGE")),
      ("0:04.4", "ji įkvepia, ruošiasi", lambda: H([cup, P(25)], "JUDGE", DUO)), ("0:04.8", "Dad suvaidina ją PIRMAS", lambda: M.side(H([cup, P(25)], "TWIN", DUO), "Oops.", M.S.to540((694, 231), DUO), *(int(v) for v in M.S.to540((688, 203), DUO)))),
      ("0:05.3", "ji padaro lygiai tą patį", lambda: A.her(H([cup, P(28)], "TWIN", DUO), DUO, -70)), ("0:06.0", "laiminga. Dad akmeninis", lambda: H([cup, P(30)], "JUDGE", DUO)), ("0:06.5", "žaliuzės žemyn", lambda: H([cup, P(31)], None, DUO)), ("0:07.0", "vėl semia = pirmas kadras", lambda: H(IN(1), cam=NEAR))]
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); L = len(FR); N = list(map(int, os.environ.get("ONLY", " ".join(map(str, range(1, L + 1)))).split()))
    for i in N: cv2.imwrite("%s/%d.png" % (OUT, i), FR[i - 1][2]())
    if len(N) == L:
        from PIL import Image, ImageDraw, ImageFont
        w, h, g, C = 400, 711, 70, 5; S = Image.new("RGB", (C * (w + 10) + 10, 3 * (h + g) + 10), "white"); D = ImageDraw.Draw(S); F = lambda b, z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % b, z)
        for i, (t, q, _) in enumerate(FR): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d · %s" % (i + 1, t), "black", F("-Bold", 23)); D.text((x, y + 30), q, "black", F("", 20)); S.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 8))
        S.save(OUT + "/lenta.png")
