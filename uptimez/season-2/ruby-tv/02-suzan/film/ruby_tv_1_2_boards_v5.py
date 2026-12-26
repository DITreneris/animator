"""Ruby TV 1 and 2, planning boards v5 (24 Dec 2026), after the second round of audits. Arguments as in ruby_tv_next_boards_v1.py."""
import ruby_tv_1_2_boards_v4 as V4
from ruby_tv_1_2_boards_v4 import *


def lampb(im, on=True):
    """the LIVE lamp, 45 % bigger, a glow when on."""
    def f(c):
        if on:
            for i in range(7): c.rectangle(34 - i * 5, 262 - i * 4, 218 + i * 10, 90 + i * 8); c.set_source_rgba(1, .2, .2, .07); c.fill()
        box(c, 34, 262, 218, 90, (.86, .09, .14) if on else (.16, .14, .16), 8); c.arc(68, 307, 13, 0, 7); c.set_source_rgb(*((1, 1, 1) if on else (.36, .33, .35))); c.fill(); text(c, "LIVE", 158, 329, 62, (1, 1, 1) if on else (.42, .39, .41))
    return ink(im, f)


def lib(n):
    r = cv2.imread(CH + "ruby_library/ruby_%s.png" % n)
    return r


def hurt():
    """the mouth smiles, the eyes suffer: R25's own eyes and brows on R01's face (both from her library, same head)."""
    a, b = lib("R01").copy(), lib("R25"); m = np.zeros(a.shape[:2], np.uint8); cv2.rectangle(m, (165, 300), (672, 478), 255, -1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None] / 255.
    return (a * (1 - m) + b * m).astype(np.uint8)


def full(im, on=True): return lampb(head(cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, 236]]), (W, H))), on)


def edge(im, r, k, cx, over=0):
    """a figure whose cut end sits on the frame's own edge: nobody floats."""
    return put(im, r, k, cx, H + over - r.shape[0] * k)


def rubk(im): 
    save = cv2.imread; return im


def cutout(img):
    s = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA); m = np.full(s.shape[:2], cv2.GC_PR_BGD, np.uint8); m[:, :6] = m[:, -14:] = cv2.GC_BGD; m[330:, :60] = m[:9] = cv2.GC_BGD; m[:16, 150:] = cv2.GC_BGD; m[330:, 205:] = cv2.GC_BGD
    cv2.ellipse(m, (108, 88), (58, 66), 0, 0, 360, cv2.GC_FGD, -1); m[165:390, 78:150] = cv2.GC_FGD; cv2.grabCut(s, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8); _, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(lab == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8); a = cv2.GaussianBlur(cv2.resize(a, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 3); a = np.where(a > 127, 255, 0).astype(np.uint8)
    return trim(np.dstack([img, cv2.GaussianBlur(a, (3, 3), 0)]))


def shade(im):
    """a soft shadow behind a figure, on the set."""
    return cv2.addWeighted(im, .93, np.zeros_like(im), .07, 0)


def otto5():
    be = lambda n: nf("benny_09-16.jpg", n - 8); H1 = hurt(); live_ = lambda im: lampb(head(im))
    two = live_(put(edge(SUR, otto(4), 2.35, 800), rub("R04"), .88, 330, 330)); one = lambda n, dy=0: edge(SUR, otto(n), 2.52, 545, dy)
    sky = np.zeros((H, W, 3), np.uint8); sky[:] = (250, 214, 150)
    def rays(c):
        for i in range(18):
            a = i * math.pi / 9; c.move_to(540, 620); c.line_to(540 + 1700 * math.cos(a), 620 + 1700 * math.sin(a)); c.line_to(540 + 1700 * math.cos(a + .175), 620 + 1700 * math.sin(a + .175)); c.close_path(); c.set_source_rgba(1, .96, .72, .75); c.fill()
        for i, k in enumerate(((.93, .3, .32), (1, .62, .25), (1, .88, .35), (.45, .78, .42), (.35, .6, .92), (.6, .42, .82))): c.arc(540, 1120, 760 - i * 36, math.pi, 0); c.set_source_rgb(*k); c.set_line_width(37); c.stroke()
        for x, y, z in ((150, 1010, 2.6), (940, 1010, 2.6)): B.cloud(c, x, y, z, (1, 1, 1))
    def hearts(c):
        for x, y, z in ((120, 520, 1), (960, 470, 1.2), (840, 330, .8), (330, 350, .9)):
            c.save(); c.translate(x, y); c.scale(z, z); c.move_to(0, 26); c.curve_to(-60, -14, -26, -58, 0, -24); c.curve_to(26, -58, 60, -14, 0, 26); c.set_source_rgb(1, .45, .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
    mead = ink(sky, rays); mead = put(put(mead, tilt(be(14), 11), 1.55, 250, 560), tilt(nf("flora_09-16.jpg", 6), -10), 1.75, 805, 520)
    mead = live_(ink(mead, lambda c: (hearts(c), grass(c, 1200), burst(c, 520, 640, 100), [(c.move_to(520 + 120 * math.cos(a), 640 + 120 * math.sin(a)), c.line_to(520 + 170 * math.cos(a), 640 + 170 * math.sin(a)), c.set_source_rgb(*INK), c.set_line_width(12), c.stroke()) for a in (4.1, 4.7, 5.3)])))
    g = np.zeros((H, W, 3), np.uint8); g[:] = (104, 92, 88); g = ink(g, lambda c: [(c.rectangle(x, 262, 150, 900), c.set_source_rgb(.45, .47, .52), c.fill()) for x in (60, 470, 880)])
    fun = put(put(g, be(13), 1.55, 830, 640), cutout(H1), .86, 340, 330); fg = cv2.cvtColor(cv2.cvtColor(fun, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); fun = cv2.addWeighted(fun, .4, fg, .6, 0)
    fun = live_(ting(ink(fun, lambda c: (coffin(c), tears(c, ((775, 855), (895, 885))))), 455, 815, 70))
    ck = cv2.imread(D + "props/crack_3.png", -1); ce = put(SUR, ck, 900 / ck.shape[1], 540, 245); ce = edge(ce, otto(1), 2.38, 545, 110)
    def slab(c):
        for pts in (((330, 470), (520, 430), (505, 560), (350, 590)), ((575, 430), (770, 480), (745, 600), (560, 555))): c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgb(.95, .93, .89); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        for x, y, r in ((250, 620, 60), (850, 620, 64), (180, 700, 34), (920, 710, 36)): c.arc(x, y, r, 0, 7); c.set_source_rgba(.95, .93, .89, .85); c.fill()
        for a in (3.6, 4.2, 5.2, 5.8): c.move_to(545 + 250 * math.cos(a), 560 + 170 * math.sin(a)); c.line_to(545 + 330 * math.cos(a), 560 + 240 * math.sin(a)); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    ce = live_(ink(ce, slab))
    jar = cv2.imread(D + "props/jar_half.png", -1); can = edge(edge(SUR, otto(9), 2.2, 770), be(15), 2.45, 300); can = put(can, jar, .55, 700, 1080); can = live_(ink(can, lambda c: (burst(c, 455, 1060, 62), text(c, "CRACK!", 300, 520, 112, (1, .85, .25), line=16))))
    return [(ting(full(lib("R01")), 470, 790, 90), "1. 0:00 the flash", "TING on her teeth."), (glass(full(lib("R01"))), "2. 0:01 the crack", "Fixed to the glass, not to her. She smiles on."),
            (cap(full(lib("R01")), None, "I'm a TV star.|And I trust my dentist."), "3. Your opening line", "Unchanged."), (cap(two, None, "This man|changed my life!"), "4. Dr. Otto", "Closer: both run off the frame. A sharp room."),
            (fine(two, "Two teeth."), "5. The small print", "Alone, after the line."), (cap(live_(one(9)), None, "Is Dr. Otto right for you?|OTTO: I am."), "6. Ask your dentist", "Closer."),
            (cap(mead, "VOICE", "Side effects may|include smiling,"), "7. The meadow", "An ad gone mad. Heads hit, bounce, beam on."), (cap(fun, "VOICE", "smiling at funerals,"), "8. The funeral", "Her mouth smiles, her eyes suffer."),
            (cap(ce, "VOICE", "loose ceilings"), "9. The ceiling", "Crack, slab, the head sinks. Same smile."), (cap(can, "VOICE", "and free candy!"), "10. The candy", "Benny bites: CRACK. A new patient."),
            (full(lib("R25"), False), "11. LIVE goes off", "Both hands on her mouth."), (cap(full(H1, False), None, "It won't turn off."), "12. Loop", "Smile and scared eyes. LIVE on = frame 0.")]


def suz5(n, on=True):
    im = suz4(n, on); return lampb(im, on)


def wash(im): return lampb(head(im))


def sofa5():
    """closer, knees up; the suitcase already stands by her chair. The final picture is ordered as one drawing (order 44)."""
    im = np.zeros((H, W, 3), np.uint8); im[:] = cv2.resize(STUDIO[520:1220, 150:544], (W, H), interpolation=cv2.INTER_CUBIC); s = key(ARM[330:1170, 1540:2060], 12); r = cell(LIB, 4, 4, 10, 16, up=3, only=True); w = FACE[118:835, 12:428]; bag = key(w, 14); h0 = bag.shape[0]; bag = trim(bag[int(h0 * .60):, :int(bag.shape[1] * .335)])
    im = put(im, r, 760 / r.shape[1], 235, 600); im = put(im, s, 700 / s.shape[1], 775, 500); im = put(im, bag, 2.0, 955, 1130); im[1500:] = (38, 15, 172); im = ink(im, lambda c: (c.rectangle(-10, 1500, 1100, 500), c.set_source_rgb(*DARK), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(8), c.stroke(), c.rectangle(-10, 1500, 1100, 26), c.set_source_rgb(*GOLD), c.fill()))
    return wash(im)


def hair5():
    p = np.zeros((H, W, 3), np.uint8); p[:] = (214, 205, 236); p = edge(p, cain("turn_04")[:760], 1, 0) if 0 else p; s = cain("turn_03"); p = put(p, s, 4.0, 390, 560); b = nf("benny_01-08.jpg", 2); p = edge(p, b, 1.9, 850)
    p = ink(p, lambda c: (burst(c, 545, 1085, 1) if 0 else None)); return p


def case5():
    im = cv2.resize(STUDIO[430:1330, 300:806], (W, 1920), interpolation=cv2.INTER_CUBIC); s = key(FACE[118:835, 12:428], 14); return wash(put(im, s, 2.55, 600, 300))


def rally5():
    r = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/gemini_cain/43_e_rally_clean.jpg")[:, 760:1880]; k = W / 1120; r = cv2.resize(r, (W, int(1449 * k)), interpolation=cv2.INTER_AREA); m = np.zeros(r.shape[:2], np.uint8); m[0:175, 0:165] = 255; m[0:185, 640:1080] = 255; r = cv2.inpaint(r, m, 5, cv2.INPAINT_TELEA)
    im = np.zeros((H, W, 3), np.uint8); im[:] = (26, 10, 115); im[238:238 + r.shape[0]] = r
    return head(ink(im, lambda c: (box(c, 110, 1100, 830, 200, (.08, .08, .12), 9), text(c, "WORLD RECORD", 525, 1152, 44, (.98, .85, .5)), text(c, "4,812", 525, 1280, 132, (.35, .95, .5)))))


def suzan5():
    S = lambda n, s, on=True: cap(suz5(n, on), "SUZAN", s)
    return [(suz5(3, False), "1. 0:00 frame 0", "Exhausted. The lamp is bigger and dark."), (suz5(0), "2. 0:01 the joke", "Click: the smile. The head does not move."),
            (cap(sofa5(), None, "How do you become|a politician's wife?"), "3. The sofa", "Placeholder for order 44. The suitcase waits."), (S(4, "Slowly.|Then it's too late."), "4. The answer", "Sarcasm, no longer joy."),
            (S(2, "Rule one. Smile."), "5. Rule one", "A forced smile, all teeth."), (S(3, "Until the red light|goes off.", False), "6. The lamp", "Click. Exhausted."),
            (cap(hair5x(), "SUZAN", "Rule two.|Never touch his hair."), "7. Rule two", "A finger touches it: half a ceiling falls out."), (cap(case5(), "SUZAN", "Rule three.|Pack a suitcase."), "8. Rule three", "The one from picture 3. No floor in frame."),
            (S(1, "My husband wants|a world record!"), "9. The news", "The only real joy in the film."), (cap(full(lib("R05")), None, "In marriage?"), "10. Ruby", "Her canon drawing stays."),
            (cap(rally5(), "SUZAN", "In shaking hands."), "11. The record", "Fills the frame. The number is twice as big."), (S(3, "Not mine.", False), "12. Loop", "Click. She looks at us, blinks: frame 0.")]


def hair5x():
    p = np.zeros((H, W, 3), np.uint8); p[:] = (214, 205, 236); s = cain("turn_04"); p = put(p, s, 3.7, 500, 470); b = nf("benny_01-08.jpg", 2); p = put(p, b, 1.75, 800, 640) if 0 else p
    b = cv2.resize(b, None, fx=1.7, fy=1.7, interpolation=cv2.INTER_CUBIC); fy, fx = np.nonzero(b[..., 3][:, :12] > 40); ty = int(fy.mean()); x0, y0 = 790, 700 - ty; pad = np.zeros((H, W, 4), np.uint8); hh, ww = min(b.shape[0], H - y0), min(b.shape[1], W - x0); pad[y0:y0 + hh, x0:x0 + ww] = b[:hh, :ww]
    if y0 + hh < H: pad[y0 + hh:, x0:x0 + ww] = pad[y0 + hh - 4:y0 + hh - 3, x0:x0 + ww]
    pad[870:] = 0; pad[:560] = 0; p = put(p, pad, 1, W / 2, 0); p = ink(p, lambda c: ([(c.arc(x, y, r, 0, 7), c.set_source_rgba(.95, .93, .89, .92), c.fill()) for x, y, r in ((760, 790, 46), (700, 850, 34), (830, 860, 30), (215, 760, 40), (165, 850, 26))], [(c.move_to(785 + 60 * math.cos(a), 690 + 60 * math.sin(a)), c.line_to(785 + 110 * math.cos(a), 690 + 110 * math.sin(a)), c.set_source_rgb(*INK), c.set_line_width(11), c.stroke()) for a in (4.2, 4.8, 5.4)]))
    p = lump(p, 775, 1000, 54); p = lump(p, 170, 1010, 48); return head(p)


if __name__ == "__main__":
    B.sheet(otto5(), "Ruby_TV_1_Dr_Otto_v3", "Ruby TV 1: Dr. Otto, v3", 6); B.sheet(suzan5(), "Ruby_TV_2_Suzan_v3", "Ruby TV 2: How to Be a Politician's Wife, v3", 6); print("caption faults:", B.FAULTS or "none")
