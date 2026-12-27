"""E03 film: the extra states the shots need, built with the board's own builders.  python3 e03_film_parts_v1.py  -> /tmp/e03w/parts/*.png"""
import os, sys, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); P = "/tmp/e03w/parts/"; os.makedirs(P, exist_ok=True); F = "/home/claude/ag/out/e03/frames_v3/"; sys.path[:0] = [H, H + "/set_gemini"]
import e03_board_v3 as V, cairo
from e03_board_v3 import *
V.FR = P
def five(name, stain=0, arc=False, tip=58, y=0):
    s = scene((396, 372, 4.3), None, dict(face="live_hit" if stain or arc else "onair", right=REST_R, stain=stain), None, None); c = s.world(); E.shadow(c, 362, 400, 14, 3); E.glass(c, 356, 399, 1.15, .14 if not stain else 0, tip); c.translate(-2, 2)
    if arc: B.splash(c)
    c.restore(); s.save(P + name + ".png")
def six(name, on):
    def p(c): his(c); glass(c, -300, 1118); spilled(c); aside(c)
    s = scene(W3, dict(face=360, look=(.5, 1.2)), dict(face=None if on else "offair", look=(-.75, .75), stain=1), None, p, arms=lambda c: nap_hand(c, (-10, 935), (140, 925), .74), under=lambda s: (B.bent_client(s.world()), s.c.restore()))
    c = s.world(); B.bent_client(c, True); c.restore(); man(s.c, on); s.save(P + name + ".png")
    src = open(H + "/set_gemini/own_frames.py").read(); a, b = src.index("# 6a:"), src.index("cv2.imwrite(H+'/own_6a.png'"); import back_final as BF
    g = dict(vars(BF)); g.update(cv2=cv2, np=np, F=P); pre = src[src.index("def fill"):src.index("# 2b:")]; exec(pre, g); exec(src[a:b].replace("'6a.png'", repr(name + ".png")), g); cv2.imwrite(P + name + ".png", cv2.resize(g["b"], (1080, 1920), interpolation=cv2.INTER_AREA))
def pate(a, src, Q, f=1.):
    m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(Q)], 255); m = cv2.GaussianBlur(m, (0, 0), f)[..., None] / 255.; return (a * (1 - m) + src * m).astype(np.uint8)
def two():
    """2b: his sleeve and cuff from the card picture, his hand from the pouring one; the stray ticks at her elbow painted out in all four pictures."""
    q = lambda y0, L: [(480 + x / 1.6, y0 + y / 1.6) for x, y in L]
    tick = lambda a, y0, L, s: pate(a, np.full_like(a, a[int(y0 + s[1] / 1.6), int(480 + s[0] / 1.6)]), q(y0, L), .8)
    n = cv2.imread(F + "n3c.png"); n = tick(n, 640, [(276, 186), (304, 186), (298, 215), (286, 256), (264, 266), (258, 244)], (262, 180))
    n = pate(n, np.full_like(n, n[985, 540]), [(522, 958), (534, 958), (534, 1006), (522, 1006)], 2); cv2.imwrite(P + "n3c.png", n)
    a = cv2.imread(F + "n2b.png"); a = pate(a, np.full_like(a, a[950, 700]), q(640, [(400, 352), (470, 372), (462, 392), (440, 420), (428, 470), (395, 480)]))
    a = pate(a, n, q(640, [(150, 60), (310, 60), (430, 130), (480, 130), (500, 330), (470, 355), (446, 366), (405, 472), (330, 478), (230, 420), (130, 470), (130, 400), (190, 340)]))
    a = pate(a, np.full_like(a, a[950, 700]), q(640, [(378, 473), (400, 474), (396, 490), (378, 490)])); a = pate(a, np.full_like(a, a[820, 760]), q(640, [(488, 296), (506, 296), (506, 340), (488, 338)]), .8)
    b = cv2.cvtColor(a, cv2.COLOR_BGR2BGRA).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); L = q(640, [(434, 394), (466, 405), (466, 482), (432, 480), (410, 462)]); [c.line_to(*p) for p in L]; c.close_path(); c.set_source_rgb(*(a[int(640 + 440 / 1.6), int(480 + 462 / 1.6)][::-1] / 255.)); c.fill()
    c.set_line_cap(1); c.set_source_rgb(.15, .10, .09); c.set_line_width(3); [(c.move_to(*x), c.line_to(*y), c.stroke()) for x, y in (q(640, [(436, 393), (464, 404)]), q(640, [(409, 463), (434, 479)]))]; s.flush(); cv2.imwrite(P + "n2b.png", b[..., :3])
    for f, L in (("n4", [(690, 220), (724, 220), (712, 262), (698, 300), (688, 300)]), ("n7b", [(688, 220), (722, 220), (712, 260), (702, 306), (684, 310)])): cv2.imwrite(P + f + ".png", tick(cv2.imread(F + f + ".png"), 800, L, (680, 210)))
if __name__ == "__main__":
    w = sys.argv[1:] or ["five", "six", "two"]
    if "five" in w: five("5b_0", tip=0); five("5b_1", tip=30); five("5b_2", arc=True); five("5b_3", stain=1)
    if "six" in w: six("6a_on", True); six("6a_off", False)
    if "two" in w: two()
