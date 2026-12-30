"""E04 board v2 (25 Dec): the whole episode in order, one tile per shot (states a/b/c where a shot moves), 32.0 s on the
120 BPM grid. Approved frames come from their own v1 builders untouched; new ones from e04_new_shots_v2.py.
  python3 e04_board_sheet_v2.py <out dir>     -> frames/*.png (1080x1920), e04_board_v2_1.png, _2.png, _phone270.png"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT = sys.argv[1]; sys.argv = sys.argv[:1]
import e04_want_found_v1 as A, e04_sales_bubble_v1 as B, e04_benny_mcu_v1 as C, e04_sign_insert_v1 as D, e04_strip_exit_v1 as E, e04_door_strip_v1 as DR, e04_office_tv_v1 as G, e04_client_mcu_v1 as CM, e04_pov_benny_final_v1 as P, e04_new_shots_v2 as N
R = os.path.join(HERE, "..", "..", "runway/reusable/sign-and-pen"); rd = N.rd; S = {}; r = lambda f: cv2.resize(cv2.imread(os.path.join(R, f)), (1080, 1920), interpolation=cv2.INTER_CUBIC)
sx = E.stills(); hall = DR.stills(); M = np.float32([[CM.ZOOM, 0, 0], [0, CM.ZOOM, CM.AY * 2 * (1 - CM.ZOOM)]]); sg = lambda f: D.nudge(D.overlay(r(f), x_mark=False, seal="bagel"))
def stick_lifted(im): return N.stuck(im, True)
base = P.plate()
# id, start, length of the SHOT (states share it), tag, frame, caption
SH = [("1.1", 0, .5, "A", lambda: rd("pov/pov_1_1_camera.png"), "Zoe's POV: she photographs the kiosk, Benny waves at us"),
 ("1.2", .5, 1, "A", lambda: rd("pov/pov_1_2_result.png"), "FIND: 0 RESULTS. He is still waving"),
 ("1.3", 1.5, 1.5, "N", N.s13, "Zoe walks past, eyes on her phone. Don sees it"),
 ("2.1", 3, 2, "A", lambda: A.frame()[0], "DON: Want to be found?"),
 ("4.1a", 5, 3, "A", lambda: B.frame(.3)[0], "Sales Bubble: an empty shop"),
 ("4.1b", 5, 3, "A", lambda: B.frame(1.0)[0], "the magnifier finds it"),
 ("4.1c", 5, 3, "A", lambda: B.frame(2.55)[0], "a queue, UPTIMEZ over it, then POP"),
 ("4.2", 8, 1, "A", lambda: C.frame(11), "Benny, face 11: he is in"),
 ("4.3", 9, 1.5, "N", N.s43, "The contract wraps Don's shoes (30b7; seal fixed, unsigned)"),
 ("4.4", 10.5, 1, "A", lambda: rd("ic/40_take2.jpg"), "Don offers the pen; Benny stares at the paper"),
 ("5.1", 11.5, 1, "A", D.frame, "Benny signs; bagel guarantee seal"),
 ("5.1s", 12.5, 1, "G", N.s51b, "Don sticks FIND on the sign"),
 ("5.2a", 13.5, 1, "A", lambda: stick_lifted(sx["52a_don_exits"]), "Don leaves screen-left (sticker added in code)"),
 ("5.2b", 13.5, 1, "A", lambda: stick_lifted(sx["52c_end_going"]), "the end slides after him (sticker added)"),
 ("5.3", 14.5, .5, "A", lambda: sx["53_benny_alone"], "Benny alone"),
 ("5.4", 15, 1.5, "N", N.s53b, "PASSER-BY: Did you hear about UptimeZ?"),
 ("6.1", 16.5, 1, "A", lambda: hall["61_b_mid"], "The end goes in under the CEO door"),
 ("6.2", 17.5, 1.5, "A", G.frame, "The Client watches Ruby; Don with the roll"),
 ("7.1a", 19, 2, "A", lambda: cv2.warpAffine(r("p10_first.jpg"), M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), "Don holds out the pen"),
 ("7.1b", 19, 2, "A", CM.frame, "He takes it, eyes on the TV"),
 ("7.2", 21, 1, "A", lambda: sg("p1_last.jpg"), "He signs, unread"),
 ("7.3", 22, 1, "G", N.s73, "Don's fingertip: APPROVE"),
 ("8.2a", 23, 1, "N", lambda: N.s82(0), "Don's sales sheet"),
 ("8.2b", 23, 1, "N", N.s82, "one tick: 0 -> 1"),
 ("9.1", 24, 1.5, "N", N.ALL["s91"], "On the TV, live. RUBY: This man changed my life!"),
 ("9.2", 25.5, 2, "G", N.s92, "CLIENT, eyes on the TV: Sell him."),
 ("9.3a", 27.5, 1, "N", lambda: hall["61_c_gap"], "A new contract rolls OUT from under the door (6.1 run back)"),
 ("9.3b", 27.5, 1, "N", lambda: hall["61_a_start"], "on its way to the next client"),
 ("10.1a", 28.5, 1.5, "N", N.s101, "Zoe again, a cup. Benny waves, FIND on his sign"),
 ("10.1b", 28.5, 1.5, "N", N.s101b, "She does not look. The wave is gone"),
 ("10.2", 30, 2, "A", lambda: P.frame(620, 3, base), "Benny's POV: his own shop, 0 RESULTS -> frame 0")]
TAG = dict(A=("APPROVED", (34, 130, 60)), N=("NEW", (30, 90, 190)), G=("NEEDS GEMINI", (200, 40, 40)))
FT = lambda n, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), n)


def tile(im, s, w=420):
    h = w * 16 // 9; t = Image.new("RGB", (w + 16, h + 112), "white"); d = ImageDraw.Draw(t); lab, col = TAG[s[3]]
    d.text((8, 8), "%s   %.1f s  (%.1f)" % (s[0], s[1], s[2]), font=FT(19), fill="black"); tw = d.textlength(lab, font=FT(15)); d.rectangle((w + 8 - tw - 14, 6, w + 8, 32), fill=col); d.text((w + 8 - tw - 7, 10), lab, font=FT(15), fill="white")
    t.paste(Image.fromarray(cv2.cvtColor(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)), (8, 38)); q, y = "", h + 44
    for wd in s[5].split() + [None]:
        if wd is None or d.textlength(q + " " + wd, font=FT(17, 0)) > w: d.text((8, y), q, font=FT(17, 0), fill="black"); y += 21; q = wd or ""
        else: q = (q + " " + wd).strip()
    return t


os.makedirs(os.path.join(OUT, "frames"), exist_ok=True); T, ph = [], []; gate = 0
for i, s in enumerate(SH):
    im = s[4](); assert im.shape == (1920, 1080, 3), s[0]; cv2.imwrite(os.path.join(OUT, "frames", "%02d_%s.png" % (i + 1, s[0])), im); T.append(tile(im, s)); ph.append(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA))
ids = {}; [ids.setdefault(s[0].rstrip("abc"), (s[1], s[2], s[3])) for s in SH]; tot = 0
for k, (a, l, g) in ids.items(): assert abs(a - tot) < 1e-6, k; assert l * 30 % 15 == 0; tot += l
print(len(ids), "shots", tot, "s", {g: sum(v[2] == g for v in ids.values()) for g in "ANG"})
for n, part in ((1, T[:16]), (2, T[16:])):
    c = 8; w, h = T[0].size; sh = Image.new("RGB", (c * w, (len(part) + c - 1) // c * h + 50), "white"); ImageDraw.Draw(sh).text((10, 10), "E04 The First Contract, board v2, sheet %d of 2. 32.0 s. Green = approved, blue = new from existing art, red = placeholder hand, waits for Gemini" % n, font=FT(24), fill="black")
    for i, t in enumerate(part): sh.paste(t, (i % c * w, 50 + i // c * h))
    sh.save(os.path.join(OUT, "e04_board_v2%s.png" % ("" if n == 1 else "_2")))
while len(ph) % 8: ph.append(np.full_like(ph[0], 255))
cv2.imwrite(os.path.join(OUT, "e04_board_v2_phone270.png"), np.vstack([np.hstack(ph[i:i + 8]) for i in range(0, len(ph), 8)]))
