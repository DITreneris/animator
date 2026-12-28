"""The spoon flick, the last scene with the cup (Tomas 28 Dec 15:23): Father comes drinking his coffee, not looking, walks into her elbow and the coffee goes over her: the accident she has been rehearsing, done for real. One camera, no cut.
  SOFIA_LIB3=<library_v3> python3 spoon_board_v8.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v6 as Z, cv2, numpy as np, math
from spoon_board_v6 import A, V, M, H, S, drop, cup, O, INK, BROWN; from dad_cup import cup_dad; import bp_set as bs
CAM = (712, 364, 2.30); RIM = [0, 0]; CHEST = (654, 382)
def window(x, front, **kw):
    """behind the glass, with his cup"""
    def inside(k, st, hand=None):
        gx, gy, gw, gh = bs.OFFICE_GLASS; c = k.c; w = M.RL.E.WHO["father"]; s = M.GLASS_DAD["s"]; c.save(); c.rectangle(gx + 1, M.STACK, gw - 2, gy + gh - M.STACK - 1); c.clip(); cup_dad(x, M.GLASS_DAD["head"] - w["base_head"] * s, s, **kw)(k); c.rectangle(gx, gy, gw, gh); c.clip(); c.set_source_rgba(.80, .86, .92, .08); c.paint(); c.restore()
    keep, M.in_window = M.in_window, inside
    try: return V.room(CAM, front, "JUDGE")
    finally: M.in_window = keep
OPEN = lambda front: V.room(CAM, front, None)
def splash(u0, u1):
    """the coffee out of his cup onto her: one smooth body from u0 to u1 of the way, its head heavy and torn, a few drops ahead of it and under it"""
    def f(k):
        c = k.c; x0, y0 = RIM; P = lambda t: (x0 + (CHEST[0] - x0) * t, y0 + (CHEST[1] - y0) * t - 34 * t * (1 - t)); n = 10; T = [u0 + (u1 - u0) * i / n for i in range(n + 1)]; w = lambda i: 1.2 + 6.8 * (i / n) ** 1.3 + (1.3 if i % 3 == 1 else 0); up, dn = [], []
        for i, t in enumerate(T): (x, y), (X, Y) = P(t), P(t + .02); d = math.hypot(X - x, Y - y) or 1; nx, ny = -(Y - y) / d, (X - x) / d; up.append((x + nx * w(i), y + ny * w(i))); dn.append((x - nx * w(i), y - ny * w(i)))
        (hx, hy), (X, Y) = P(u1), P(u1 + .1); q = up + [(X + 1, Y - 7), (hx + (X - hx) * .35, hy + (Y - hy) * .35), (X - 4, Y + 3), (hx + (X - hx) * .3, hy + 5), (X + 3, Y + 11)] + dn[::-1]; mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c.move_to(*mid(q[-1], q[0]))
        for i in range(len(q)): (ax, ay), b, e = c.get_current_point(), q[i], mid(q[i], q[(i + 1) % len(q)]); c.curve_to(ax + (b[0] - ax) * .67, ay + (b[1] - ay) * .67, e[0] + (b[0] - e[0]) * .67, e[1] + (b[1] - e[1]) * .67, *e)
        c.close_path(); c.set_source_rgb(*BROWN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.set_line_join(1); c.stroke()
        for t, o, r in ((.16, -9, 2.6), (.22, 7, 3.4), (-.12, -15, 2.4), (-.05, 17, 2.8), (-.30, 13, 2.0)): x, y = P(u1 + t); drop(k, x, y + o, r, 188 + o)
    return f
HALL = lambda x, *a, **kw: cup_dad(x, 500 - kw.pop("bob", 0), .60, *a, **kw)
PROUD = S(25, "bliss", "heart"); LINE = lambda im, t: M.side(im, t, M.S.to540((760, 291), CAM), *(int(v) for v in M.S.to540((716, 230), CAM)))
END = lambda lips: OPEN([HALL(757, "hold", 4, full=False, lips=lips), cup, S(25, "murder", stain=1.0)])
FR = [("ji patenkinta. Dad geria kavą ir žiūri", lambda: window(730, [cup, PROUD], pose="sip")), ("Dad išeina iš lango", lambda: window(788, [cup, PROUD], pose="hold", look=(.9, 0))), ("įeina į salę, geria kavą", lambda: OPEN([HALL(818, "sip", look=(0, 0), bob=3), cup, PROUD])),
      ("geria ir eina, į ją nežiūri", lambda: OPEN([HALL(775, "sip", look=(0, 0)), cup, PROUD])), ("ATSITRENKIA į jos alkūnę", lambda: OPEN([HALL(748, "hold", -18, (-12, -15), lean=-5, out=RIM, look=(-.6, .6)), cup, PROUD, splash(0, .50)])), ("TĖKŠT: kava iš JO puodelio ant jos", lambda: OPEN([HALL(750, "hold", -30, (-14, -14), lean=-5, out=RIM, full=False, look=(-.6, .6)), cup, S(17, "hit", stain=.1), splash(.12, .88)])),
      ("ji pažiūri į dėmę, jis į puodelį", lambda: OPEN([HALL(757, "hold", 0, full=False, look=(-.1, 1.0)), cup, S(25, "down", stain=.6)])), ("ji pažiūri į jį", lambda: OPEN([HALL(757, "hold", 4, full=False), cup, S(25, "murder", stain=1.0)])),
      ("PABAIGA A", lambda: LINE(END("C"), "I'm so sorry.")), ("PABAIGA B", lambda: LINE(END("A"), "Too fake. Again."))]
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); L = len(FR); N = list(map(int, os.environ.get("ONLY", " ".join(map(str, range(1, L + 1)))).split()))
    for i in N: cv2.imwrite("%s/%d.png" % (OUT, i), FR[i - 1][1]())
    from PIL import Image, ImageDraw, ImageFont
    w, h, g, C = 480, 853, 48, 5; I = Image.new("RGB", (C * (w + 10) + 10, 2 * (h + g) + 10), "white"); D = ImageDraw.Draw(I); F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
    for i, (q, _) in enumerate(FR): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d. %s" % (i + 1, q), "black", F); I.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 14))
    I.save(OUT + "/lenta.png")
