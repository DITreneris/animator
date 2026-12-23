"""Word of Mouth "Toothgate" and "Crisis Management": sketch boards v1, from what the season already has (studio C, Ruby's library, the E04 kiosk, the crowd, Benny's sheets, Vale's podcast).
What does not exist yet is a flat sketch: the politician (order 40).      E02_DIR=... python3 wom_toothgate_board_v1.py -> board/toothgate/*.png, board_toothgate.png, board_crisis.png"""
import os, sys
import cv2, cairo, numpy as np
import wom_01_board_v4 as B4
A, F, B1, P, W, HH = B4.A, B4.F, B4.B1, B4.P, B4.W, B4.HH; put, ink, zoom, say = A.put, A.ink, A.zoom, A.say; S2 = F.S2; OUT = os.path.join(A.H, "board", "toothgate"); os.makedirs(OUT, exist_ok=True)
rd = lambda *p: cv2.imread(os.path.join(S2, *p), -1); LB = os.path.join(S2, "characters", "new_faces_library", "bodies_v2")
STUDIO = rd("split", "studio_downtime_C_v3.png")[..., :3]; EXT = cv2.resize(rd("episodes", "04-first-contract", "set", "set_gemini", "exterior", "kiosk_ext_02.jpg"), (W, HH)); KIOSK = cv2.resize(rd("episodes", "04-first-contract", "set", "set_gemini", "bagel_kiosk_gemini_picked.jpg"), (W, HH))
INK = (.13, .09, .09)


def ruby(n):
    """her library figure without the wall's thin line that the cut kept."""
    r = B1.cell_ruby(n).copy(); a = (r[..., 3] > 100).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((13, 13), np.uint8)); k, l, st, _ = cv2.connectedComponentsWithStats(a); a = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); r[..., 3] = np.minimum(r[..., 3], cv2.GaussianBlur(cv2.dilate(a, np.ones((5, 5), np.uint8)) * 255, (3, 3), 0)); return r


def benny(i):
    return B1.cell(os.path.join(LB, "benny_01-08.jpg" if i <= 8 else "benny_09-16.jpg"), 2, 4, (i - 1) % 8)


def strap(im, text, y=1500, live=True):
    """the show's own caption strap (LIVE = strap, rules-bubbles)."""
    def fn(c):
        c.select_font_face("Inter", 0, 1); c.set_font_size(50); w = c.text_extents(text).x_advance; c.set_source_rgb(.99, .98, .94); c.rectangle(60, y, w + 64, 86); c.fill(); c.set_source_rgb(.78, .06, .15); c.rectangle(60, y, 14, 86); c.fill(); c.set_source_rgb(.1, .08, .1); c.move_to(98, y + 61); c.show_text(text)
        if live:
            c.set_source_rgb(.78, .06, .15); c.rectangle(60, y - 66, 134, 58); c.fill(); c.set_source_rgb(1, 1, 1); c.set_font_size(40); c.move_to(78, y - 23); c.show_text("LIVE")
    return ink(im, fn)


def bagel(im, x, y, r, tooth=True, eyes=False):
    """a bitten bagel standing up, the tooth in the bite."""
    def fn(c):
        c.translate(x, y); c.set_line_join(1); c.set_line_width(r * .05); c.arc(0, 0, r, -.35, 2 * np.pi - 1.25); bx = [(r * np.cos(a), r * np.sin(a)) for a in (-1.25, -.35)]
        c.curve_to(bx[0][0] * .80 - r * .05, bx[0][1] * .62, bx[0][0] + r * .1, bx[0][1] * .55, r * .52, -r * .60); c.curve_to(r * .45, -r * .40, r * .72, -r * .42, bx[1][0], bx[1][1]); c.close_path(); c.set_source_rgb(.88, .57, .22); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.set_source_rgba(.97, .75, .40, .8); c.set_line_width(r * .16); c.arc(0, 0, r * .72, 2.2, 4.3); c.stroke(); c.arc(0, 0, r * .30, 0, 7); c.set_source_rgb(.45, .26, .12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * .05); c.stroke()
        c.set_source_rgb(.99, .92, .74)
        for a, q in ((.6, .6), (1.2, .75), (1.9, .58), (2.6, .78), (3.4, .6), (4.1, .8), (4.6, .58), (.1, .8)):
            c.save(); c.translate(q * r * np.cos(a), q * r * np.sin(a)); c.rotate(a); c.scale(r * .055, r * .03); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    im = ink(im, fn)
    if tooth:
        def t(c):
            k = r / 95; c.translate(x + r * .50, y - r * .62); c.rotate(.5); c.scale(k, k); c.move_to(-26, -24); c.curve_to(-14, -38, 14, -38, 26, -24); c.curve_to(34, 0, 20, 14, 16, 40); c.curve_to(8, 44, 6, 18, 0, 18); c.curve_to(-6, 18, -8, 44, -16, 40); c.curve_to(-20, 14, -34, 0, -26, -24); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        im = ink(im, t)
    return im


# ------------------------------------------------------------------ Toothgate
def t1(line):
    im = zoom(STUDIO, 560, 980, 520); im = bagel(im, 665, 770, 150); r = ruby("R02"); im = put(im, r, 1.0, r.shape[1] / 2, r.shape[0] * .2, (215, 640)); return strap(im, line) if line else im


def t2():
    im = zoom(STUDIO, 700, 1130, 240, 5); im = bagel(im, 560, 900, 390); r = ruby("R02"); h, w = r.shape[:2]; m = r[int(h * .29):int(h * .54), int(w * .60):].copy(); return put(im, m, 1.9, m.shape[1] / 2, 0, (110, 860))


def t3():
    return strap(F.crop(rd("characters", "ruby_library", "ruby_R20.png")[..., :3], 40, 0, 1000), "The bagel had no comment.")


def crowd(im, who, x, y, h):
    c = rd("characters", "npc_walkers", "crowd", who + ".png"); a = np.nonzero(c[..., 3].max(1) > 128)[0]; c = c[a[0]:a[-1] + 1]; return put(im, c, h / c.shape[0], c.shape[1] / 2, c.shape[0], (x, y))


def street(q, pose):
    """the kiosk outside: Benny behind his counter, q = the people still there."""
    im = EXT.copy(); b = benny(pose); k = 400 / (b.shape[0] * .74); y = 1118; layer = put(im, b, k, b.shape[1] / 2, b.shape[0] * .74, (560, y)); layer[y:] = im[y:]; im = layer
    for who, x in q:
        im = crowd(im, who, x, 1540, 560)
    return im


def t6():
    im = np.zeros((HH, W, 3), np.uint8); im[:] = (40, 28, 24); a = cv2.imread(os.path.join(A.OUT, "_off_cu.png")); a = A.sore(a); q = zoom(a, 120, 400, 840); im = q; return strap(im, "Hungry.")


def counter_shot(pose, k=1.9, dx=0):
    im = cv2.GaussianBlur(zoom(KIOSK, 150, 420, 760), (0, 0), 3); b = benny(pose); y = 1330; l = put(im, b, k, b.shape[1] / 2, b.shape[0] * .20, (560 + dx, 700))
    def fn(c):
        for y0, h, col in ((y, 74, (.98, .82, .55)), (y + 74, 700, (.66, .16, .17))):
            c.rectangle(-10, y0, 1100, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    return ink(l, fn)


def t7():
    im = counter_shot(12); im = bagel(im, 830, 1250, 110, False); return A.star(im, 760, 470, "TOK!")


# ------------------------------------------------------------------ Crisis Management
def card():
    def fn(c):
        c.rectangle(268, 386, 544, 306); c.set_source_rgb(.98, .95, .88); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(38); c.set_source_rgb(.2, .12, .1); t = "Today's crisis:"; c.move_to(540 - c.text_extents(t).x_advance / 2, 452); c.show_text(t)
    return fn


def pod(vale, pose, lump=False, mic=True):
    im = P.scene("podcast", [(vale, 285, .84)], P.V.V1.card(), props=[])[..., :3].copy(); im = bagel(ink(im, card()), 540, 580, 84); b = benny(pose); E = F.R.EDGE["podcast"] + 1; k = 560 / (b.shape[0] * .74); l = put(im, b, k, b.shape[1] / 2, b.shape[0] * .74, (790, E)); l[E:] = im[E:]; im = l
    ms = [("mic", 588, 1486, .60)] + ([("mic", 1000, 1486, .60)] if mic else [])
    for n, x, y, z in ms:
        P.lay(im, P.prop(n), x, y, z)
    if lump:
        im = F.bits(B4.dust(im, [(540, 1440, 60, .6), (480, 1450, 40, .5), (610, 1455, 44, .5)]), [(540, 1440, 3.0, .3, 0)])
    return im


def polit(phone):
    """a SKETCH of the politician (order 40 paints him): a silver wave of hair, a robe over a shirt and tie; his soup."""
    im = zoom(rd("location-pack", "vale", "gemini", "30c_living_1.jpg")[..., :3], 380, 500, 620, 2); im = cv2.convertScaleAbs(im, alpha=.92, beta=6)
    def fn(c):
        def sh(col, lw=10):
            c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        c.set_line_join(1); c.set_line_cap(1); c.move_to(250, 1420); c.curve_to(260, 1080, 330, 1010, 460, 980); c.line_to(640, 980); c.curve_to(770, 1010, 830, 1080, 840, 1420); c.close_path(); sh((.45, .09, .17)); c.move_to(470, 975); c.line_to(550, 1240); c.line_to(630, 975); c.close_path(); sh((.97, .97, .95), 7); c.move_to(530, 1010); c.line_to(572, 1010); c.line_to(566, 1190); c.line_to(550, 1215); c.line_to(534, 1190); c.close_path(); sh((.12, .22, .50), 6)
        c.move_to(400, 660); c.curve_to(400, 900, 440, 990, 550, 1000); c.curve_to(660, 990, 700, 900, 700, 660); c.curve_to(690, 560, 410, 560, 400, 660); c.close_path(); sh((.95, .74, .60)); c.move_to(385, 740); c.curve_to(370, 560, 450, 480, 600, 490); c.curve_to(720, 470, 760, 560, 715, 740); c.curve_to(700, 640, 660, 620, 560, 650); c.curve_to(480, 640, 420, 660, 385, 740); c.close_path(); sh((.78, .80, .83))
        for x in (495, 605):
            c.arc(x, 770, 36, 0, 7); sh((1, 1, 1), 7); c.arc(x, 748 if not phone else 770, 13, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.move_to(480, 885); c.curve_to(510, 940, 590, 940, 620, 885); c.close_path(); sh((1, 1, 1), 7)
        c.rectangle(-10, 1420, 1100, 600); sh((.55, .33, .20)); c.save(); c.translate(550, 1430); c.scale(1, .30); c.arc(0, 0, 190, 0, 7); c.restore(); sh((.96, .95, .92), 8); c.save(); c.translate(550, 1424); c.scale(1, .27); c.arc(0, 0, 155, 0, 7); c.restore(); sh((.93, .50, .18), 5)
    im = ink(im, fn); im = F.bits(B4.dust(im, [(550, y, 26, .45) for y in range(1060, 1400, 60)]), [(565, 1400, 2.2, .3, 0), (520, 1180, 1.2, 1.9, 0)]); return im


def eye_hole():
    """the last idea: Vale looks at us through the hole of the bagel."""
    im = F.crop(cv2.GaussianBlur(bagel(ink(P.scene("podcast", [], P.V.V1.card(), props=[])[..., :3].copy(), card()), 540, 580, 84), (0, 0), 6), 0, 500, 760); v = P.who("vale")[0]; im = put(im, v, 1.9, 512, 330, (540, 860)); return hole(im, v)


def hole(im, v):
    l = bagel(im.copy(), 650, 812, 250, False); m = np.zeros((HH, W), np.uint8); cv2.circle(m, (650, 812), 70, 255, -1); return np.where(m[..., None] > 0, im, l)


def sheet(S, name, n):
    T = []
    for k, (t, im) in enumerate(S):
        cv2.imwrite(os.path.join(OUT, "%s_%02d.png" % (name, k + 1)), im); q = cv2.resize(im, (405, 720), interpolation=cv2.INTER_AREA); q = np.vstack([np.full((44, 405, 3), 255, np.uint8), q]); cv2.putText(q, t, (8, 30), 0, .8, (0, 0, 0), 2, cv2.LINE_AA); T.append(np.pad(q, ((4, 4), (4, 4), (0, 0)), constant_values=255))
    T += [np.full_like(T[0], 255)] * (-len(T) % n); cv2.imwrite(os.path.join(OUT, "board_%s.png" % name), np.vstack([np.hstack(T[i:i + n]) for i in range(0, len(T), n)]))


if __name__ == "__main__":
    Q3 = [("businessman/walk_R_01", 170), ("green_coat_woman/walk_R_02", 390), ("cap_guy/walk_R_01", 600)]
    TG = [("1 the interview", t1("Do you regret it?")), ("2 the tooth", t2()), ("3 no comment", t3()), ("4 three", street(Q3, 9)), ("5 one leaves", street([("businessman/walk_L_02", 80)] + Q3[1:], 9)), ("6 the victim", t6()), ("7 none left", street([("cap_guy/walk_L_03", 90)], 13)), ("8 he taps it", t7()),
          ("9 the call", say(counter_shot(15), "You saw my bagel?!", (560, 790, 300), (560, 850), (560, 925))), ("10 noticed", counter_shot(7, 1.7))]
    CM = [("1 sorry", say(pod("vale", 5), "I'm sorry.", (790, 1040, 270), (790, 1141), (790, 1200))), ("2 not that", say(pod("vale_open", 5), "Not that sorry.", (285, 960, 280), (285, 1080), (285, 1130))), ("3 no comment", say(pod("vale_press", 15, mic=False), "No comment.", (285, 960, 280), (285, 1080), (285, 1130))), ("4 opportunity", say(pod("vale_mid", 12, True), "Every crisis is an opportunity.", (285, 960, 280), (285, 1080), (285, 1130))), ("5 the 5th floor", polit(0)), ("6 the hole", eye_hole())]
    sheet(TG, "toothgate", 5); sheet(CM, "crisis", 6)
