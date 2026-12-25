"""Ruby TV 1 and 2, planning boards v4 (24 Dec 2026), after the two outside audits. Arguments as in ruby_tv_next_boards_v1.py."""
import ruby_tv_1_2_boards_v3 as V
from ruby_tv_1_2_boards_v3 import *
Z = 52                                                     # caption size: the live rule says 44, both audits ask for more


def cap(im, who, s, y1=1436):
    rows = s.split("|"); rows[0] = (who + ": " if who else "") + rows[0]
    def f(c):
        c.select_font_face("Inter", 0, 1); c.set_font_size(Z); w = max(c.text_extents(r).x_advance for r in rows) + 82; h = 34 + 66 * len(rows); x = 540 - w / 2; y = y1 - h
        if x + w > 940: B.FAULTS.append((s, round(x + w)))
        c.rectangle(x, y, w, h); c.set_source_rgb(*CREAM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.rectangle(x, y, 16, h); c.set_source_rgb(*RED); c.fill()
        for i, r in enumerate(rows): text(c, r, x + 46, y + 66 + 66 * i, Z, INK, "Inter", True, mid=False)
    return ink(im, f)


def fine(im, s):
    """small print: alone, in the caption's place, after the line has gone."""
    return ink(im, lambda c: (c.rectangle(270, 1340, 540, 92), c.set_source_rgba(.08, .06, .08, .8), c.fill(), text(c, "*" + s, 540, 1402, 50, (1, 1, 1), "Inter", True)))


def tilt(r, a):
    h, w = r.shape[:2]; p = 200; r = cv2.copyMakeBorder(r, p, p, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); M = cv2.getRotationMatrix2D((w / 2 + p, h + p), a, 1); return trim(cv2.warpAffine(r, M, (w + 2 * p, h + 2 * p), flags=cv2.INTER_LINEAR))


def burst(c, x, y, r=70, n=9, col=(1, .85, .25)):
    c.new_path()
    for i in range(2 * n): q = r if i % 2 == 0 else r * .5; a = math.pi * i / n; c.line_to(x + q * math.cos(a), y + q * math.sin(a))
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()


def grass(c, y=1130):
    c.rectangle(-10, y + 30, 1100, 900); c.set_source_rgb(.36, .66, .33); c.fill()
    for i in range(46):
        x = i * 25 - 20; h = 70 + (i * 37) % 60; c.move_to(x - 16, y + 60); c.line_to(x + 6, y - h + 60); c.line_to(x + 26, y + 60); c.close_path(); c.set_source_rgb(*((.36, .66, .33) if i % 2 else (.43, .74, .38))); c.fill()
    for i, col in enumerate(((1, .85, .3), (1, .55, .65), (1, 1, 1), (.75, .6, 1)) * 4): c.arc(35 + i * 68, y + 90 + (i * 53) % 110, 17, 0, 7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()


def coffin(c):
    c.move_to(90, 1130); c.line_to(990, 1130); c.line_to(1050, 1215); c.line_to(30, 1215); c.close_path(); c.set_source_rgb(.52, .33, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.rectangle(30, 1215, 1020, 290); c.set_source_rgb(.38, .23, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.rectangle(-10, 1505, 1100, 430); c.set_source_rgb(.13, .12, .14); c.fill()
    for x in (150, 540, 930): c.rectangle(x - 60, 1262, 120, 18); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i in range(7): c.arc(330 + i * 68, 1140 - (i % 2) * 24, 34, 0, 7); c.set_source_rgb(.97, .96, .93); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.arc(330 + i * 68, 1140 - (i % 2) * 24, 9, 0, 7); c.set_source_rgb(.9, .75, .3); c.fill()


def tears(c, pts):
    for x, y in pts: c.move_to(x, y - 34); c.curve_to(x + 26, y, x + 16, y + 24, x, y + 24); c.curve_to(x - 16, y + 24, x - 26, y, x, y - 34); c.set_source_rgb(.55, .82, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()


def otto4():
    base = ruby("R01"); two = live(head(put(put(SURB, otto(4), 1.45, 800, 470), rub("R04"), .80, 330, 330))); so = lambda n, k=1.8, cx=540, top=400: put(SURB, otto(n), k, cx, top); be = lambda n: nf("benny_09-16.jpg", n - 8)
    sky = np.zeros((H, W, 3), np.uint8); sky[:] = (240, 214, 168); sky = ink(sky, lambda c: (B.sun(c, 890, 420, 80), [B.cloud(c, x, y, 2.2, (1, 1, 1)) for x, y in ((210, 400), (560, 330))]))
    mead = put(put(sky, tilt(be(14), -13), 1.35, 300, 480), tilt(nf("flora_09-16.jpg", 6), 12), 1.5, 740, 470)
    mead = live(head(ink(mead, lambda c: (grass(c), burst(c, 505, 560, 90)))))
    g = np.zeros((H, W, 3), np.uint8); g[:] = (104, 92, 88); g = ink(g, lambda c: [(c.rectangle(x, 262, 150, 640), c.set_source_rgb(.45, .47, .52), c.fill()) for x in (60, 470, 880)])
    fun = put(put(g, be(13), 1.45, 800, 600), rub("R01"), .80, 330, 330); fg = cv2.cvtColor(cv2.cvtColor(fun, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); fun = cv2.addWeighted(fun, .4, fg, .6, 0)
    fun = live(head(ting(ink(fun, lambda c: (coffin(c), tears(c, ((742, 800), (858, 830))))), 425, 760, 70)))
    ceil = lump(crack(so(1)), 545, 385, 96); ceil = live(head(ink(ceil, lambda c: [(c.arc(x, y, r, 0, 7), c.set_source_rgba(.95, .93, .89, .85), c.fill()) for x, y, r in ((370, 470, 46), (720, 470, 50), (300, 540, 26), (800, 560, 30))])))
    jar = cv2.imread(D + "props/jar_half.png", -1); can = put(put(SURB, otto(9), 1.45, 795, 430), be(15), 1.5, 300, 620); can = live(head(ink(put(can, jar, .5, 590, 1010), lambda c: (burst(c, 330, 1010, 60), text(c, "CRACK!", 300, 560, 96, (1, .85, .25), line=14)))))
    return [(ting(base, 470, 790, 90), "1. 0:00 the flash", "TING on her teeth. Cause."),
            (glass(base), "2. 0:01 the crack", "The camera's glass breaks. Effect. She smiles on."),
            (cap(ruby("R01"), None, "I'm a TV star.|And I trust my dentist."), "3. Your opening line", "New glass. Soft music, a serious voice."),
            (cap(two, None, "This man|changed my life!"), "4. Dr. Otto", "The second that Word of Mouth 1 shows."),
            (fine(two, "Two teeth."), "5. The small print", "Alone, after the line. Only two in the film."),
            (cap(live(head(so(9))), None, "Is Dr. Otto right for you?|OTTO: I am."), "6. Ask your dentist", "Unchanged."),
            (cap(mead, "VOICE", "Side effects may|include smiling,"), "7. The meadow", "Slow motion, then heads collide. Both beam on."),
            (cap(fun, "VOICE", "smiling at funerals,"), "8. The funeral", "Benny weeps. Ruby tries to be sad: TING."),
            (cap(ceil, "VOICE", "loose ceilings"), "9. The ceiling", "A slab lands on his head. He doesn't blink."),
            (cap(can, "VOICE", "and free candy!"), "10. The candy", "Benny bites: CRACK. Otto has a new patient."),
            (lamp(ruby("R25"), False), "11. LIVE goes off", "She shuts her mouth with both hands..."),
            (cap(lamp(ruby("R01"), False), None, "It won't turn off."), "12. Loop", "...lets go: it jumps back. LIVE on, TING = frame 0.")]


def suz4(n, on=True, k=3.15):
    x = 30 + 418 * n; f = key(FACE[945:1416, x:x + 418], 14); im = put(BG, f, k, 540, 250); y = 250 + int(f.shape[0] * k); o = im.copy()
    if y < H: o[y - 6:] = im[y - 10:y - 9]
    return lamp(head(o), on)


def sofa():
    w = V.wide(); w[262:480, 720:1062] = w[262:480, 700:701]; c = w[660:1560, 20:1060]; o = np.zeros((H, W, 3), np.uint8); o[:] = (38, 15, 172); k = W / 1040 * 1.13; q = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); x = (q.shape[1] - W) // 2
    top = cv2.resize(STUDIO[520:760, 60:700], (W, 300)); o[238:538] = q[0:1, x:x + W]; o[420:420 + q.shape[0]] = q[:, x:x + W]; o[238:420] = cv2.resize(w[480:660, 20:1060], (W, 182)); o[420 + q.shape[0]:] = q[-1:, x:x + W]; return lamp(head(o), True)


def screen(im):
    """a picture on the studio screen: a gold frame on the show's red."""
    o = np.zeros((H, W, 3), np.uint8); o[:] = (38, 15, 172); o[262:1290, 20:1060] = im; return head(ink(o, lambda c: (c.rectangle(20, 262, 1040, 1028), c.set_source_rgb(*INK), c.set_line_width(20), c.stroke_preserve(), c.set_source_rgb(*GOLD), c.set_line_width(10), c.stroke())))


def hair():
    p = np.zeros((H, W, 3), np.uint8); p[:] = (214, 205, 236); s = cain("turn_04"); p = put(p, s, 3.1, 540, 330)
    p = ink(p, lambda c: [(c.arc(x, y, r, 0, 7), c.set_source_rgba(.95, .93, .89, .9), c.fill()) for x, y, r in ((260, 640, 30), (300, 720, 20), (800, 640, 34), (770, 740, 22), (240, 800, 16))]); p = lump(p, 250, 880, 46); p = lump(p, 835, 930, 40); return screen(p[262:1290, 20:1060])


def case():
    im = cv2.resize(STUDIO[430:1330, 300:806], (W, 1920), interpolation=cv2.INTER_CUBIC); im = cv2.GaussianBlur(im, (0, 0), 5); s = key(FACE[118:835, 12:428], 14); im = put(im, s, 1.72, 560, 285); return lamp(head(im), True)


def rally4():
    r = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/gemini_cain/43_e_rally_clean.jpg")[60:1310, 640:1990]; r = cv2.resize(r, (1040, 963), interpolation=cv2.INTER_AREA); m = np.zeros(r.shape[:2], np.uint8)
    m[0:112, 0:250] = 255; m[0:118, 655:965] = 255; m[130:315, 0:66] = 255; r = cv2.inpaint(r, m, 5, cv2.INPAINT_TELEA); r = cv2.copyMakeBorder(r, 0, 65, 0, 0, cv2.BORDER_CONSTANT, value=(30, 20, 20))
    return ink(screen(r), lambda c: (box(c, 190, 1150, 700, 124, (.08, .08, .12)), text(c, "WORLD RECORD", 222, 1228, 42, (.98, .85, .5), mid=False), text(c, "4,812", 730, 1238, 82, (.35, .95, .5))))


def suzan4():
    S = lambda n, s, on=True: cap(suz4(n, on), "SUZAN", s)
    return [(suz4(3, False), "1. 0:00 frame 0", "The lamp is off. Suzan, tired. Face 24 % bigger."),
            (suz4(0), "2. 0:01 the joke", "Click. The smile is on within two frames."),
            (cap(sofa(), None, "How do you become|a politician's wife?"), "3. The sofa", "Closer. No clock."),
            (S(1, "Slowly.|Then it's too late."), "4. The answer", "Unchanged."),
            (S(0, "Rule one. Smile."), "5. Rule one", "LIVE is on."),
            (S(3, "Until the red light|goes off.", False), "6. The lamp", "Click. The smile falls."),
            (cap(hair(), "SUZAN", "Rule two.|Never touch his hair."), "7. Rule two", "The studio screen: Mike nods, half a ceiling falls out."),
            (cap(case(), "SUZAN", "Rule three.|Pack a suitcase."), "8. Rule three", "It is packed. She walks... and comes back."),
            (S(1, "My husband wants|a world record!"), "9. The news", "Your idea. Big, overdone joy."),
            (cap(ruby("R05"), None, "In marriage?"), "10. Ruby", "Naive, sincere, wide eyes."),
            (cap(rally4(), "SUZAN", "In shaking hands."), "11. The record", "Voters change, the counter races, his smile doesn't."),
            (S(3, "Not mine.", False), "12. Loop", "Click. Music out. She blinks = frame 0.")]


if __name__ == "__main__":
    B.sheet(otto4(), "Ruby_TV_1_Dr_Otto_v2", "Ruby TV 1: Dr. Otto, v2 after the audit", 6); B.sheet(suzan4(), "Ruby_TV_2_Suzan_v2", "Ruby TV 2: How to Be a Politician's Wife, v2 after the audit", 6); print("caption faults:", B.FAULTS or "none")
