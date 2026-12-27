"""E03 *The Terrace* v2: the shots are cut one by one from Tomas's Gemini takes; nobody sways. Not replaced yet = v1's shot.
take 2 (card_take1.mp4): 9-21 the card slides, 30-36 he lifts it (22-29 smear, skipped), 48-57 Sofia sees it.
take 3 (spoon_take1.mp4): 4-30 two taps and the tip; 31-47 the wine flies past her onto the contract (never used: his close painting takes the hit); 50+ the pose.
take 4 (e03_hug_take1.mp4): 4-15 she reaches, 18-58 the hug, 61-79 the stain on the blouse; 16, 17, 59, 60, 63, 64 smear (skipped).
take 1 (pour_take1.mp4, 24 fps): 26-38 he notices nothing, 41-64 the fright, 65-72 the smile again, 78-180 she pours beside the glass."""
import e03_film_v1 as M
from e03_film_v1 import *
TAKE = "/home/claude/ag/out/e03/gemini_video/pour_take1.mp4"
@once
def take():
    c = cv2.VideoCapture(TAKE); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def big(i): a = cv2.resize(take()[i], (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0)
def wide(im, d): return glow(ripple(im, poly(((815, 905), (850, 905), (925, 960), (925, 1040), (850, 1040)), 14), d, 2.6), d)
M.wide = wide                                                                                         # shots 1 and 16: only the wine runs and the lamp breathes
L2 = [28, 30, 32, 34, 36, 38, 41, 43, 44, 46, 48, 50, 52, 55, 58, 61, 64, 65, 67, 69, 72, 75, 78, 80, 82, 84, 86]
def d2(d): return cam(big(L2[d]), 1050, 555, 940)
@once
def after():
    """what the evening left, from the board's own frame: the stain and the fallen glass, each with its own mask."""
    a, b = rd(F3 + "9a2.png"), rd(G + "1_pour/C_fixed.png"); m = (cv2.absdiff(a, b).max(2) > 14).astype(np.uint8); m[:, 700:] = 0; m[:700] = 0; m[1480:] = 0; m[1090:, 400:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); st = m.copy(); st[1120:] = 0; gl = m.copy(); gl[:1120] = 0
    q = st * 0; n, L, S, _ = cv2.connectedComponentsWithStats(st); q[L == 1 + S[1:, 4].argmax()] = 1; q = cv2.morphologyEx(cv2.copyMakeBorder(q, 9, 9, 9, 9, 0), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))[9:-9, 9:-9]; return a, cv2.dilate(q, np.ones((3, 3), np.uint8)), cv2.GaussianBlur(cv2.dilate(gl, np.ones((27, 27), np.uint8)) * 255, (0, 0), 1.2) / 255.
def d15(d):
    """the stain lies on the dress only: where the take shows her arm or sleeve line, the take stays on top."""
    a, s, g = after(); t = big(9 + d); im = mix(t, a, g); hsv = cv2.cvtColor(t, cv2.COLOR_BGR2HSV).astype(int); dress = ((hsv[..., 0] >= 19) & (hsv[..., 0] <= 32) & (hsv[..., 1] > 60) & (hsv[..., 2] > 150)).astype(np.uint8); dress = cv2.morphologyEx(dress, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) * 0 + cv2.morphologyEx(dress, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, L, S, _ = cv2.connectedComponentsWithStats(dress); body = (L == L[1050, 420]).astype(np.uint8) if L[1050, 420] else dress; body = cv2.morphologyEx(body, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); body = cv2.dilate(body, np.ones((5, 5), np.uint8))
    return cam(mix(im, a, cv2.GaussianBlur((s & body) * 255, (0, 0), 1.) / 255.), 1050, 555, 940)
def heads(im, d, s=0, r=0, c=0, sy=0, cy=0): return bend(im, (ell(205, 620, 150, 130, 34), 230, 735, s, 0, sy), (ell(505, 540, 138, 116, 22), 520, 655, r, 0, 0), (ell(860, 615, 118, 120, 30), 855, 740, c, 0, cy)) if s or r or c or sy or cy else im
M.heads = heads                                                                                       # shots 3, 4: a nod only when it means something
CAM = (1000, 545, 900)                                                                                # the take's own framing of T.png: shots 4 and 5 are one camera
def d4(d):
    if d < 3: im = rd(P + "n2b.png")
    else: u = (.35, .8)[d - 3] if d < 5 else 1.; im = bend(rd(T3), (poly(((640, 800), (690, 860), (725, 890), (718, 945), (608, 945), (610, 905), (640, 890)), 12), 640, 700, 0, -12 * (1 - u), -9 * (1 - u)))
    im = mouth(im, "friend", d, 520, 595, 84, (472, 584, 568, 638), (455, 572)); im = lid(im, EYC, bl(d, 19), px(im, 858, 640)); im = heads(im, d, 0, 2.2 * code("friend", d)[1], 0); im = cam(seat(im, d, 5), *CAM); w, cx, cy = CAM; z = W / w; q = lambda x, y, *r: (540 + (x - cx) * z, 960 + (y - cy) * z, *[v * z for v in r])
    return bubble(im, "4 %d" % d, "I have a friend.", q(508, 540, 128), q(520, 600), [q(225, 600, 122), q(862, 600, 125)], below=True, chin=(256, 337), pin=(159, 360, 379, 412)) if said("friend", d) else im
@once
def take2():
    c = cv2.VideoCapture(TAKE.replace("pour_", "card_")); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def big2(i):
    a = cv2.resize(take2()[i], (W, H), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0)
    if i >= 30:                                                                                       # the card's back is mint: white on his white shirt it was lost
        w = (cv2.medianBlur(a, 3).min(2) > 205).astype(np.uint8); n, L, S, _ = cv2.connectedComponentsWithStats(w, connectivity=4); x, y = {30: (861, 900), 33: (838, 838)}.get(i, (845, 832)); k = L[y, x]
        if k and S[k, 4] < 9000: m = cv2.GaussianBlur(cv2.dilate((L == k).astype(np.uint8), np.ones((5, 5), np.uint8)) * 255, (0, 0), 1)[..., None] / 255.; a = (a * (1 - m) + a * (.80, .87, .52) * m).astype(np.uint8)
        else: print("card not found", i, S[k, 4])
    return a
L5 = [6, 9, 12, 14, 16, 18, 20, 21, 24, 30, 33, 36, 38, 40, 42, 44, 46, 48, 49, 51, 53, 55, 57, 60, 60, 63, 63, 66, 66, 69, 69, 72]
def d5(d):
    im = draw(big2(L5[d]), lambda c: fall(c, 990, 1137, d + 7, 14, 7.5, 3.6, 3)); k = ss((d - 16) / 4.); return cam(im, 1080 - 300 * k, 540 - 150 * k, 960 - 91 * k)
i_ = [c[0] for c in M.CUTS].index("6"); M.CUTS[i_:i_ + 3] = [("6", 150, 31), ("8", 181, 11), ("8b", 192, 22)]                 # the close tap (v1's 7) is gone: the take taps itself
@once
def take3():
    c = cv2.VideoCapture(TAKE.replace("pour_", "spoon_")); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def big3(i): a = cv2.resize(take3()[i], (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0)
CAM3 = (1026, 548, 912)                                                                               # exactly where shot 5's push stops
L6 = [4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 11, 13, 15, 16, 17, 19, 20, 18, 17, 16, 17, 19, 21, 24, 25, 26, 27, 28, 29, 30]
def d6(d): return cam(big3(L6[d]), *CAM3)
@once
def stain3():
    """the film's own stain (parts/5b_3) in the take's place and size: (picture, mask)"""
    a, b = rd(P + "5b_3.png"), rd(P + "5b_1.png"); m = (cv2.absdiff(a, b).max(2) > 14).astype(np.uint8); m[:600] = 0; m[1010:] = 0; m[:, :300] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, L, S, _ = cv2.connectedComponentsWithStats(m); q = (L == 1 + S[1:, 4].argmax()).astype(np.uint8); q = cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), np.ones((3, 3), np.uint8)); T = np.float32([[.7174, 0, 348], [0, .7174, 246]]); return cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(q * 255, T, (W, H), flags=cv2.INTER_AREA)
@once
def dress3():
    """her dress and Sofia's fingers from before the splash (frame 9, the same pose), our stain on the dress only: (picture, place)"""
    im = big3(9).copy(); h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); box = np.zeros((H, W), bool); box[725:1000, 590:860] = True; yel = box & (h[..., 0] >= 18) & (h[..., 0] <= 32) & (h[..., 1] > 60) & (h[..., 2] > 140)
    n, L, S, _ = cv2.connectedComponentsWithStats((box & (im.min(2) > 175) & ((XX > 726) | (YY > 868) & (XX > 690))).astype(np.uint8)); dots = cv2.dilate(np.isin(L, [k for k in range(1, n) if S[k, 4] < 320]).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool); body = cv2.morphologyEx((yel | dots).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); n, L, S, _ = cv2.connectedComponentsWithStats(body); body = (L == 1 + S[1:, 4].argmax()).astype(np.uint8)
    a, s_ = stain3(); return mix(im, a, cv2.GaussianBlur(cv2.min(s_, body * 255), (0, 0), .8) / 255.), poly(((600, 740), (838, 740), (838, 962), (672, 962), (600, 890)), 8)
def d8b(d):
    im = mix(big3(50 + min(d, 14)), *dress3())
    def f(c):
        for x in (665, 758): c.arc(x, 521.5, 18, 0, 7); c.set_source_rgb(.42, .25, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.arc(x, 521.5, 8.5, 0, 7); c.fill(); c.arc(x + 5, 515, 4.5, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    return cam(draw(im, f), *CAM3)
d8_ = M.d8
def d8(d): return d8_(d + 1)
@once
def take4():
    c = cv2.VideoCapture(TAKE.replace("pour_", "e03_hug_")); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def big4(i): a = cv2.resize(take4()[i], (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0)
L13 = [4, 6, 8, 9, 10, 11, 12, 14, 15, 18, 19, 20, 21, 22, 23, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 47, 50, 53, 56]; L14 = [58, 61, 62, 65, 66, 68, 70, 72, 74, 75, 76, 77, 78, 79] + list(range(81, 109, 2))
def d13(d): k = ss((d - 15) / 3.); return cam(big4(L13[d]), 1026 - 246 * k, 548 - 128 * k, 912 - 72 * k)              # in on Sofia's face while she is squeezed
def d14(d): k = ss((d - 13) / 3.); return cam(big4(L14[d]), 1026 - 266 * k, 548 - 160 * k, 912 - 72 * k)              # in on the blouse once she has seen it
def d11(d):
    """the lamp off and her face with it; he rubs his shoe in short strokes (two poses, three drawings each)."""
    on = d < 5 or d >= 31; im = rd(P + ("6a_on" if on else "6a_off") + ".png"); j = settle(d - 5, 5) if 5 <= d < 31 else settle(d - 31, -7) if d >= 31 else 0; st = 1 if d // 3 % 2 else -1
    if not on: im = lid(im, [(486, 549, 28, 17), (554, 549, 28, 17)], bl(d, 14), px(im, 520, 580))
    im = bend(im, (ell(505, 540, 138, 116, 22), 520, 655, keys(d, (5, 0), (9, -3), (29, -3), (31, 0)), 0, j), (ell(985, 765, 90, 110, 40), 1000, 680, 1.2 * st, 0, 0), (ell(1040, 1080, 60, 90, 24), 1040, 1000, 0, 6 * st, 0), (ell(1035, 1090, 30, 14, 14), 0, 0, 0, 12 * st, 0), (ell(225, 620, 120, 120, 34), 230, 720, keys(d, (17, 0), (20, 2.5)), 0, 0)); return glow(im, d) if on else im
def d12(d):
    im = rd(P + "n7b.png"); dab = 9 if d < 9 and d // 2 % 2 else 0; im = mouth(im, "thoughtful", d, 726, 711, 113, (660, 694, 792, 772), (640, 700)); e = code("thoughtful", d)[1]
    im = bend(im, (ell(690, 1175, 62, 62, 26), 690, 1100, 0, 0, dab), (ell(706, 625, 158, 150, 26), 720, 780, 2.6 * e, 0, 4 * e)); im = draw(im, lambda c: fall(c, 696, 1262, d, 12, 9, 2.6, 3))
    return bubble(im, "12 %d" % d, "How thoughtful.", (708, 615, 160), (726, 725), [(330, 700, 165)], below=True, chin=(363, 379), pin=(232, 397, 466, 449)) if said("thoughtful", d) else im
DRAW.update({"11": d11, "12": d12, "13": d13, "14": d14, "6": d6, "8": d8, "8b": d8b, "4": d4, "5": d5, "2": d2, "15": d15})
HALF = [0]
def code(name, d):
    c, e = track(name); i = 2 * (d - SAY[name][2]) + HALF[0]; return (c[i], float(e[i])) if 0 <= i < len(c) else ("", 0.)
M.code = code                                                                                         # lips: a drawing on every frame while a line is spoken (30 a second); everything else stays on twos
TALK = {SAY[n][1]: n for n in SAY}
def main():
    out = sys.argv[1]; names = sys.argv[2:]
    if names == ["list"]:
        with open(out + "/list.txt", "w") as f:
            for n, _, k in M.CUTS:
                for d in range(k):
                    h = n in TALK and said(TALK[n], d); f.write("file '%s_%02d.png'\nduration %.10f\n" % (n, d, 1 / 30. if h else 1 / 15.)); f.write("file '%s_%02dh.png'\nduration %.10f\n" % (n, d, 1 / 30.) if h else "")
        return
    M.main(); HALF[0] = 1
    for n, _, k in M.CUTS:
        if n in TALK and (not names or n in names): [cv2.imwrite("%s/%s_%02dh.png" % (out, n, d), DRAW[n](d), [cv2.IMWRITE_PNG_COMPRESSION, 1]) for d in range(k) if said(TALK[n], d)]
if __name__ == "__main__": main()
