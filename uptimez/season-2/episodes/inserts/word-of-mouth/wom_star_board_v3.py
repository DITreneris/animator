"""Word of Mouth "A star for you" (Tomas, 23 Dec 17:30; v3 after the outside audit of 17:39: the button cuts the truth out): Vote for Cain stops on Suzan; it is Mr. Vale's edit; he sells her to Ruby by phone and cuts on. The board, all from finished assets (#0's room, phones and Ruby; the ad v5).
    RW=/tmp/rw E02_CUT=... AD=/tmp/Vote_for_Cain_v5.mp4 python3 wom_star_board_v1.py -> /tmp/A_star_for_you_lenta_v3.png"""
import os, sys, math, cv2, numpy as np
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import wom_00_cut_v5 as C, wom_cain_ad_v5 as B, wom_edit_machine as EM
ST = dict(run=0., jog=.4, play=False); EM.install(C, ST)
A = B.A; V2 = B.V; B.plan(); T, S = V2.T, B.SAY; TH, TW = C.TV[0].shape[:2]; print("tv", TW, TH); INK = A.INK; ad = B.frame


def edit(pic, head, sel=None, play=False, cap=None):
    """what stands on his screen: the picture he cuts, and under it the strip of clips with the playhead (0..1). No real program is copied."""
    o = np.full((TH, TW, 3), (38, 30, 28), np.uint8); ph = int(TH * .74); k = max(TW / pic.shape[1], ph / pic.shape[0]); q = cv2.resize(pic, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); y = int((q.shape[0] - ph) * .2); x = (q.shape[1] - TW) // 2; o[:ph] = q[y:y + ph, x:x + TW]

    def fn(c):
        u = TW / 1000.; c.scale(u, u); y0 = ph / u; h = TH / u - y0; c.set_source_rgb(*INK); c.rectangle(0, y0, 1000, 5); c.fill(); x = 24; col = ((.20, .38, .74), (.82, .20, .20), (.20, .55, .47), (.90, .72, .28))
        for i, w in enumerate((92, 118, 160, 44, 58, 90, 128, 120, 84, 58)):
            c.rectangle(x, y0 + h * .20, w - 5, h * .38); c.set_source_rgb(*col[(0, 2, 0, 1, 3, 2, 2, 1, 0, 1)[i]]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); x += w
        for i in range(118):
            a = h * .11 * (.25 + .75 * abs(math.sin(i * 1.7) * math.sin(i * .31 + 1))); c.rectangle(26 + i * 8, y0 + h * .77 - a, 4.5, 2 * a); c.set_source_rgb(.55, .80, .74); c.fill()
        X = 24 + 950 * head; c.rectangle(X - 3, y0 + 6, 6, h - 12); c.set_source_rgb(1, .95, .85); c.fill(); c.move_to(X - 15, y0 + 4); c.line_to(X + 15, y0 + 4); c.line_to(X, y0 + 27); c.close_path(); c.fill()
        if sel:
            x0, y_, x1, y1 = [v * 1000 if i % 2 == 0 else v * y0 for i, v in enumerate(sel)]; L = 46; c.set_line_width(9); c.set_source_rgb(1, .85, .30)
            for a, b, sx, sy in ((x0, y_, 1, 1), (x1, y_, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                c.move_to(a + sx * L, b); c.line_to(a, b); c.line_to(a, b + sy * L); c.stroke()
        c.set_source_rgba(0, 0, 0, .55); c.arc(938, 58, 36, 0, 7); c.fill(); c.set_source_rgb(1, 1, 1)
        if play:
            c.move_to(927, 38); c.line_to(927, 78); c.line_to(958, 58); c.close_path(); c.fill()
        else:
            c.rectangle(922, 40, 11, 36); c.rectangle(943, 40, 11, 36); c.fill()
    return A.ink(o, fn)


def on_tv(scr, body=None, ck=1):
    C.TV.append(scr); C._room.clear(); b, h, ln = body or C.flat; im = C.sit(b, h, ln, len(C.TV) - 1, ck=ck); C.TV.pop(); C._room.clear(); return im


SUZ = B.hold(T["1"][1] - 12, 9999, 0)[60:700, 60:1140]; TB = B.TK(4, 60)[40:1040, 300:1800]; END = cv2.copyMakeBorder(ad(S["please"] + 24)[1200:1920], 0, 0, 324, 324, cv2.BORDER_REPLICATE); HEAD = T["1"][1] / V2.N
tight = lambda im: C.crop(im, 92, 118, 930); face = lambda w: (257, 275, 115 * 640 / w); at = lambda y, w: 275 + (y - 275) * 640 / w
vale = lambda n, mouth, txt, w, angry=0: C.bubble(n, C.vale_close(mouth, 0, angry, w), txt, face(w), (257, at(364, w)), (258, at(384, w)))
ruby = lambda n, art, txt, d: C.bubble(n, C.ruby(art, d), txt, C.RF, C.RM, C.RC); star = edit(SUZ, HEAD, (.33, .03, .67, .86))


def glow(im, L, R_, a=.20):
    """the screen's light on him, the wall and the table: its left colour and its right colour."""
    y, x = np.mgrid[0:1920, 0:1080].astype(np.float32); m = np.exp(-((x - 560) / 520) ** 2 - ((y - 860) / 620) ** 2) * (y > 720) * a; u = np.clip((x - 300) / 420, 0, 1)[..., None]; col = np.float32(L) * (1 - u) + np.float32(R_) * u; m = m[..., None]; return np.clip(im * (1 - m * .45) + col * m, 0, 255).astype(np.uint8)


def shot(scr, body=C.flat[0], **k):
    ST.update(dict(run=0., jog=.4, play=False, cut=False, reach=0)); ST.update(k); im = on_tv(scr, (body,) + tuple(C.flat[1:])); ST.update(dict(run=0., jog=.4, play=False, cut=False, reach=0)); return im


BLU, RDD, WARM = (190, 80, 30), (35, 32, 216), (120, 190, 235); insert = lambda im: C.crop(im, 388, 1050, 460)
P = [("1", ad(T["1"][1] - 6)), ("2", glow(shot(edit(SUZ, HEAD), cut=True, reach=84), WARM, WARM)), ("3", vale("a", "open", "Ruby. I have a star for you.", 600)), ("4", ruby("b", "base_O", "Who?", 4)), ("5", glow(tight(shot(star, C.SMIRK[3], jog=2.4)), WARM, WARM)),
     ("6", vale("c", "mid", "You'll see.", 540)), ("7", ruby("d", "onair_X", "I'll return the favor.", -4)), ("8", vale("e", "mid", "Obviously.", 480)), ("9", glow(shot(edit(TB, HEAD + .10, play=True), play=True, run=.31, jog=1.2), WARM, WARM)), ("10", tight(glow(shot(edit(END, .985)), BLU, RDD, .34))),
     ("11", insert(glow(shot(edit(END, .985), cut=True, reach=84), BLU, RDD, .30))), ("12", tight(glow(shot(edit(SUZ, .985), C.SMIRK[3], reach=84), WARM, WARM, .30)))]
O = os.path.join(H, "board", "star_v3"); os.makedirs(O, exist_ok=True); G = []
for n, i in P:
    cv2.imwrite(os.path.join(O, n + ".png"), i); t = cv2.copyMakeBorder(cv2.resize(i, (400, 711), interpolation=cv2.INTER_AREA), 54, 10, 8, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255)); cv2.putText(t, n, (12, 42), 0, 1.2, (20, 20, 20), 3, cv2.LINE_AA); G.append(t)
cv2.imwrite("/tmp/A_star_for_you_lenta_v3.png", np.vstack([np.hstack(G[:6]), np.hstack(G[6:])]))
