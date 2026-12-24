"""Ruby TV 1 (Dr. Otto, pharma ad) and 2 (Suzan), planning boards v3 (23 Dec 2026). Same arguments and rules as ruby_tv_next_boards_v1.py."""
import ruby_tv_next_boards_v1 as B, sys
from ruby_tv_next_boards_v1 import *
sys.path.insert(0, S2 + "/fx"); import sparkle
D = S2 + "/location-pack/dentist/"; NF = CH + "new_faces_library/bodies_v2/"; G = CH + "politician/gemini/"
LIB = CH + "ruby_library_v2/ruby_library_T_turn.png"


def lamp(im, on):
    return live(im) if on else ink(im, lambda c: (box(c, 40, 262, 150, 62, (.24, .21, .23)), text(c, "LIVE", 115, 308, 42, (.48, .45, .46))))


def small(im, s):
    """the small print: at most four words, above the caption."""
    return ink(im, lambda c: (c.rectangle(170, 1190, 740, 64), c.set_source_rgba(.10, .08, .10, .72), c.fill(), text(c, "*" + s, 540, 1236, 42, (1, 1, 1), "Inter", True)))


SUR = cv2.resize(cv2.imread(D + "gemini/27d2_surgery_empty.jpg"), (W, H), interpolation=cv2.INTER_AREA); SURB = cv2.GaussianBlur(SUR, (0, 0), 5)


def rub(n, k=1.):
    """Ruby cut from her library frame by its difference to the bare studio is not needed on a board: she is keyed by a mask from grabCut."""
    r = cv2.imread(CH + "ruby_library/ruby_%s.png" % n); s = cv2.resize(r, (270, 480), interpolation=cv2.INTER_AREA); m = np.full(s.shape[:2], cv2.GC_PR_BGD, np.uint8); m[:, :6] = m[:, -14:] = cv2.GC_BGD; m[330:, :60] = m[:9] = cv2.GC_BGD; m[:16, 150:] = cv2.GC_BGD; m[330:, 205:] = cv2.GC_BGD
    cv2.ellipse(m, (108, 88), (58, 66), 0, 0, 360, cv2.GC_FGD, -1); m[165:390, 78:150] = cv2.GC_FGD; cv2.grabCut(s, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8); num, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(lab == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8); a = cv2.GaussianBlur(cv2.resize(a, (r.shape[1], r.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 3); a = np.where(a > 127, 255, 0).astype(np.uint8)
    return trim(np.dstack([r, cv2.GaussianBlur(a, (3, 3), 0)]))


otto = lambda n: cell(NF + ("otto_01-08.jpg" if n < 9 else "otto_09-16_A.jpg"), 2, 4, (n - 1) % 8 + 1, 12, only=True)
nf = lambda f, n: cell(NF + f, 2, 4, n, 12, only=True)


def ting(im, x, y, s=120): return sparkle.draw(im, x, y, s, .45)


def crack(im):
    c = cv2.imread(D + "props/crack_2.png", -1); return put(im, c, 560 / c.shape[0], 200, 250)


def glass(im, x=590, y=905):
    def f(c):
        import random; q = random.Random(4)
        for i in range(9):
            a = i * .7 + q.random() * .3; px, py = x, y; c.move_to(px, py)
            for s in range(4): px += math.cos(a) * (60 + 30 * s); py += math.sin(a) * (60 + 30 * s); a += q.uniform(-.35, .35); c.line_to(px, py)
        c.set_source_rgba(1, 1, 1, .95); c.set_line_width(7); c.stroke()
    return ink(im, f)


def otto_ad():
    two = lambda rn, on: put(put(SURB, otto(on), 1.45, 800, 470), rub(rn), .80, 330, 330)
    solo_o = lambda n: put(SURB, otto(n), 1.8, 540, 400)
    base = ruby("R01", 1.); jar = cv2.imread(D + "props/jar_full.png", -1)
    garden = SURB.copy(); garden[:] = (196, 232, 206); garden = cv2.GaussianBlur(ink(garden, lambda c: [(c.arc(x, y, r, 0, 7), c.set_source_rgb(*k), c.fill()) for x, y, r, k in ((160, 520, 130, (1, .93, .6)), (900, 420, 170, (1, .85, .75)), (540, 1250, 380, (.62, .85, .55)), (980, 1200, 260, (.55, .8, .5)), (60, 1230, 260, (.55, .8, .5)))]), (0, 0), 30)
    happy = put(put(garden, nf("benny_09-16.jpg", 6), 1.45, 270, 560), nf("flora_09-16.jpg", 6), 1.5, 760, 560)
    gray = SURB.copy(); gray[:] = (92, 84, 84); fun = put(put(gray, nf("flora_01-08.jpg", 3), 1.4, 760, 600), rub("R01"), .80, 330, 330); fg = cv2.cvtColor(cv2.cvtColor(fun, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); fun = cv2.addWeighted(fun, .35, fg, .65, 0)
    V = "VOICE"
    return [(small(glass(ting(base, 545, 800, 170)), "Smile may damage camera."), "1. 0:01 the joke", "Her smile flashes: TING. The lens cracks."),
            (strap(small(ruby("R01"), "Paid to trust."), None, "I'm a TV star.|And I trust my dentist."), "2. Your opening line", "Calm music, slow push in, like every pill ad."),
            (strap(small(live(head(two("R04", 4))), "Two teeth."), None, "This man changed my life!"), "3. Dr. Otto", "The second that Word of Mouth 1 shows."),
            (strap(small(live(head(solo_o(9))), "The only dentist here."), None, "Is Dr. Otto right for you?|OTTO: I am."), "4. Ask your dentist", "Thumb up. He means it."),
            (strap(small(live(head(happy)), "Don't smile while driving."), V, "Side effects may include|smiling,"), "5. The happy meadow", "Slow motion. The voice gets very fast."),
            (strap(small(live(head(fun)), "Sorry for your loss."), V, "smiling at funerals,"), "6. Side effect 2", "Everything grey, except the smile."),
            (strap(small(live(head(lump(crack(solo_o(1)), 330, 620, 44))), "Not our ceiling."), V, "loose ceilings"), "7. Side effect 3", "Plaster in his surgery. He beams on."),
            (strap(small(live(head(put(solo_o(4), jar, .62, 790, 880))), "Candy helps dentists."), V, "and free candy!"), "8. Free candy", "The jar from his reception desk."),
            (strap(small(lamp(ruby("R01"), False), "No refunds."), None, "It won't turn off."), "9. LIVE goes off", "The smile stays. She says it through her teeth."),
            (glass(ting(base, 545, 800, 170)), "10. Loop", "LIVE comes back on: TING = frame 0.")]


ARM, FACE = [cv2.imread(G + n + ".jpg") for n in ("suzan_armchair", "suzan_sheet_picked")]
BG = cv2.GaussianBlur(cv2.resize(STUDIO[520:1220, 150:544], (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 6)


def suz(n, on=True, k=2.55):
    x = 30 + 418 * n; f = key(FACE[945:1416, x:x + 418], 14); im = put(BG, f, k, 540, 1330 - f.shape[0] * k + 60); im = ink(im, lambda c: (c.rectangle(-10, 1262, 1100, 700), c.set_source_rgb(*DARK), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(8), c.stroke(), c.rectangle(-10, 1262, 1100, 24), c.set_source_rgb(*GOLD), c.fill())); return lamp(head(im), on)


def wide():
    im = STUDIO.copy(); im[262:505, 20:430] = im[262:505, 440:441]; s = key(ARM[330:1170, 1540:2060], 9); r = cell(LIB, 4, 4, 10, 16, up=3, only=True)
    im = put(im, r, 520 / r.shape[1], 270, 1500 - r.shape[0] * 520 / r.shape[1]); im = put(im, s, 500 / s.shape[1], 800, 1500 - s.shape[0] * 500 / s.shape[1]); return lamp(head(im), True)


def rally():
    r = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/gemini_cain/43_e_rally_clean.jpg")[60:1310, 640:1990]; im = np.zeros((H, W, 3), np.uint8); im[:] = (38, 15, 172); im[262:1262, :] = cv2.resize(r, (W, 1000), interpolation=cv2.INTER_AREA)
    return head(ink(im, lambda c: (c.rectangle(0, 262, W, 1000), c.set_source_rgb(*INK), c.set_line_width(8), c.stroke(), box(c, 230, 1150, 620, 112, (.08, .08, .12)), text(c, "WORLD RECORD", 262, 1222, 38, (.98, .85, .5), mid=False), text(c, "4,812", 700, 1232, 72, (.35, .95, .5)))))


def suzan():
    S = lambda n, s, on=True: strap(suz(n, on), "SUZAN", s)
    return [(suz(3, False), "1. 0:00 frame 0", "The lamp is off. Suzan, tired."),
            (suz(0), "2. 0:01 the joke", "The lamp lights: her face jumps into a smile."),
            (strap(wide(), None, "How do you become|a politician's wife?"), "3. Ruby's sofa", "Your question. Two rows, clear of the buttons."),
            (S(1, "Slowly.|Then it's too late."), "4. The answer", "Still smiling."),
            (S(0, "Rule one. Smile."), "5. Rule one", "LIVE is on."),
            (S(3, "Until the red light|goes off.", False), "6. The lamp", "LIVE goes off, the smile falls."),
            (strap(lump(suz(2), 690, 480, 24), "SUZAN", "Rule two.|Never look up."), "7. Rule two", "Dust falls out of her own hair (5th floor)."),
            (S(4, "Rule three.|Pack a suitcase."), "8. Rule three", "The side look."),
            (S(1, "My husband wants|a world record!"), "9. The news", "Your idea."),
            (strap(ruby("R02"), None, "In marriage?"), "10. Ruby", "The answer is already in her question."),
            (strap(rally(), "SUZAN", "In shaking hands."), "11. The studio screen", "Both his hands are busy. The counter runs."),
            (S(3, "Not mine.", False), "12. Loop", "LIVE goes off. The same face = frame 0.")]


if __name__ == "__main__":
    B.sheet(otto_ad(), "Ruby_TV_1_Dr_Otto", "Ruby TV 1: Dr. Otto, side effects"); B.sheet(suzan(), "Ruby_TV_2_Suzan", "Ruby TV 2: How to Be a Politician's Wife", 6); print("caption faults:", B.FAULTS or "none")
