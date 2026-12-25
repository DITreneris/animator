"""Be My Guest, polish board (Tomas, 25 Dec 06:17 "darom" after the grill): his show opens with gestures (library bodies), "Twelve grand, Ruby.", the receipt from close up.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_board_v6.py -> /tmp/Be_My_Guest_poliravimas.png"""
import sys; sys.argv = sys.argv[:1]
import cv2, numpy as np, wom_guest_cut_v8 as X
from PIL import Image, ImageDraw
V, M, G, S, B1, C0 = X.V, X.M, X.G, X.S, X.B1, X.C0; O = M.O; R, Q, E = O.R, O.R.Q, O.E
W1 = ("bodies_v2/vale_01-08.jpg", 4, 2, 7, 1); BODY = {"wave": ("bodies_v2/vale_09-16_A.jpg", 4, 2, 1, 1), "chest": ("bodies/vale_D_basic.jpg", 4, 4, 8, 0), "mic": W1}
_b = {}
def body(n):
    """a library body with its eyes on our eyes: found by his own eyes in the microphone cell."""
    if n == "mic": return O.vale(*W1)
    if n not in _b:
        g = lambda z: cv2.cvtColor(z, 6); t = g(O.cell(*W1))[134:190, 238:392]; c = O.cell(*BODY[n]); z = g(c); best = (-1,)
        for s in np.arange(.6, 1.35, .01):
            q = cv2.resize(t, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); r = cv2.matchTemplate(z[:z.shape[0] // 2], q, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); best = max(best, (v, s, p[0] + (314 - 238) * s, p[1] + (163.3 - 134) * s))
        v, s, ex, ey = best; print(n, "match %.2f scale %.2f" % (v, s)); k = O.SC / s; o = cv2.warpAffine(O.alpha(c), np.float32([[k, 0, 511.5 - k * ex], [0, k, 322.5 - k * ey]]), (1024, 1024), flags=cv2.INTER_CUBIC); o[..., 3][o[..., 3] < 8] = 0; _b[n] = o
    return _b[n]


def mouth(v, k):
    """k: "", "mid" or "open": his studio mouths on a body whose lips are shut."""
    if not k: return v
    v = v.copy(); r = B1.who("vale_" + k)[0]; m = np.zeros((1024, 1024), bool); m[398:446, 452:580] = True; sk = np.median(v[380:392, 470:560, :3].reshape(-1, 3), 0); v[m, :3] = sk; s2 = np.median(r[366:374, 470:560, :3].reshape(-1, 3), 0); z = (np.abs(r[..., :3].astype(int) - s2).max(2) > 40).astype(np.uint8); z[:374] = 0; z[456:] = 0; z[:, :452] = 0; z[:, 580:] = 0
    n, lb, st, _ = cv2.connectedComponentsWithStats(z); q = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8); c, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = cv2.drawContours(q * 0, c, -1, 255, -1); a = cv2.GaussianBlur(q, (0, 0), .7)[..., None] / 255.; v[..., :3] = v[..., :3] * (1 - a) + r[..., :3] * a; return v


def low(n, im, text, cam, x, y, box):
    """the bubble under the hand, never on it. x, y: his mouth on the plate; box: middle and top of the box there."""
    z = 540. / cam[2]; t = lambda a, b: ((a - cam[0]) * z, (b - cam[1]) * z); return C0.bubble("g6" + n, C0.crop(im, *cam), text, t(x, y - 60) + (120 * z,), t(x + 26, y + 44), t(*box))


def hall(v, card, over=False, lean=0., sq=0., dx=0):
    """over: his open hand passes in front of Don."""
    G.DYN["v"] = (G.sway(v, lean, sq - G.breath(0)), np.zeros((1024, 1024, 4), np.uint8), B1.who("vale_open")[2]); p = X.PEOPLE(); p[0] = (p[0][0], p[0][1] + dx, p[0][2]); return S.scene(p[::-1] if over else p, card)


CLOSE = (226, 990, 636)                                            # the paper at y 1300 on the screen, over the app's own text
def paper(words, u, i, price):
    """the receipt from close up: the note leaves his hand, the cell comes out, the paper runs on to the left."""
    im = R.counting(i, 0); s0, l0, b0 = S.FA, S.LAP, R.B3.bill; n = len(words); S.LAP, S.FA = None, im; R.B3.bill = lambda c, *a: Q.receipt(c, words, 806 - 304 - Q.CW * (n - 1 + u), u)
    try: o = E.room("none", None, None, G.tv("", price, 0), (0, 0, 1080))
    finally: S.FA, S.LAP, R.B3.bill = s0, l0, b0
    o = np.vstack([o, np.repeat(o[-6:].mean(0, keepdims=True).astype(np.uint8), 420, 0)]); x, y, w = CLOSE; h = w * 16 // 9; return cv2.resize(o[y:y + h, x:x + w], (1080, 1920), interpolation=cv2.INTER_CUBIC)


if __name__ == "__main__":
    P = []
    MX = B1.XV + 0
    G.don("calm", lean=8); P.append(low("1", hall(mouth(body("wave"), "open"), X.LONE, dx=64), "Hello. This is Mr. Vale.", X.FULL, 354, 1076, (390, 1296)))
    G.don("calm", lean=-4); P.append(low("2", hall(mouth(body("chest"), "mid"), X.LONE), "Word of Mouth.", (40, 130, 1000), 290, 1076, (290, 1306)))
    G.don("calm", lean=-10); P.append(low("3", hall(O.vale(*W1), X.GUEST, True), "Today's guest: Don from UptimeZ.", X.NEAR, 290, 1076, (290, 1300)))
    G.vale("vale_phone", G.vm("A")); G.don("point"); P.append(S.psay("w4", G.meter(G.STU(), 12600), "Twelve grand, Ruby.", "vale", S.TWO))
    P.append(paper(["MY", "DAD", "AND"], .7, 2, 13300)); P.append(paper(["MY", "DAD", "AND", "ANOTHER", "THING"], 1., 4, 13500))
    CAP = ["1. „Hello.“ pamojuoja", "2. Ranka prie širdies", "3. Mikrofonas ir ranka į Doną", "4. „Twelve grand, Ruby.“", "5. AND: krenta banknotas", "6. ANOTHER, THING"]; f = O.N6.A.f; w, h = 560, 996; g = Image.new("RGB", (3 * (w + 24) + 24, 2 * (h + 74) + 24), "white"); d = ImageDraw.Draw(g); [cv2.imwrite("/tmp/rv/q%d.png" % i, p) for i, p in enumerate(P)]
    for i, p in enumerate(P): x, y = 24 + i % 3 * (w + 24), 24 + i // 3 * (h + 74); g.paste(Image.fromarray(cv2.resize(p, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); d.text((x, y + h + 12), CAP[i], font=f(28), fill=(20, 20, 20))
    g.save("/tmp/Be_My_Guest_poliravimas.png"); print([(k, v[1]) for k, v in C0.BUB.items() if "g6" in k or "w4" in k])
