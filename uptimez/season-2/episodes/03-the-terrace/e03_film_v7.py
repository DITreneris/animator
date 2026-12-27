"""E03 v7: v6 polished: closer on whoever speaks, one pose per line, a plate in every table shot, the mess stays to the end."""
import e03_film_v6 as V6
from e03_film_v6 import *
V5 = V6.V5; FULL = (1080, 540, 960); HOLD = {}
def tspace(fn, d, mod, name):
    """a shot's picture before its camera, without its caption"""
    k, b = getattr(mod, name), M.bubble; setattr(mod, name, FULL); M.bubble = lambda im, *a, **q: im
    try: return fn(d)
    finally: setattr(mod, name, k); M.bubble = b
SIZE = {"signature": (176, 106), "dinner": (170, 52), "oops": (100, 52), "friend": (224, 52), "thoughtful": (236, 52)}
def capT(im, name, d, c, head, mth, chin, others=(), shift=0):
    """the caption under the speaker, measured in the shot's own space and carried through its camera"""
    z = W / c[0]; w, h = SIZE[name]; X, Y = P(c, *chin); X, Y = X / 2, Y / 2; x0 = min(max(18, X - w / 2 + shift), 466 - w); return cap(im, name, d, (*P(c, *head[:2]), head[2] * z), P(c, *mth), (X, Y), tuple(int(v) for v in (x0, Y + 15, x0 + w, Y + 15 + h)), [(*P(c, *o[:2]), o[2] * z) for o in others])
def P(c, x, y): z = W / c[0]; return 540 + (x - c[1]) * z, 960 + (y - c[2]) * z
def pp(c, *q): return tuple(P(c, x, y) for x, y in q)
@once
def splashed():
    """wine on the steak: drops and a small pool"""
    return [(-52, -2, 17, 7), (-20, 16, 26, 8), (34, 10, 14, 6), (58, -6, 9, 4), (4, -20, 12, 6)]
def dish2(im, A, x, y, s=.85, wine=False):
    im = dish(im, A, x, y, s)
    if not wine: return im
    X, Y = A @ np.float32([x, y, 1]); k = s * A[0, 0]
    def f(c):
        for a, b, rx, ry in splashed(): c.save(); c.translate(X + a * k, Y + b * k); c.scale(rx * k, ry * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.45, .04, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2 * k); c.stroke()
    return draw(im, f)
# ---- seated Sofia as one layer (the plain look), over the same empty place as in the flirt
@once
def sitdoll():
    a = sitset(); t = lambda *p: dd(p, 0, 1); P_ = t((8, 640), (232, 640), (256, 742), (252, 800), (238, 860), (242, 962), (300, 1015), (300, 1040), (225, 1000), (76, 985), (76, 850), (8, 930)); p, al = figure(a, [P_], [P_], r=13); return a, p, al, fd0_()[3]
def lean(p, al, r, dx=0, dy=0): w = np.clip((902 - YY) / 190, 0, 1); w = np.float32(w * w * (3 - 2 * w)); return bend(p, (w, 215, 900, r, dx, dy)), bend(al, (w, 215, 900, r, dx, dy)).clip(0, 1)
GL = lambda im, a: mix(im, a, poly(((315, 846), (377, 846), (377, 972), (315, 972)), .8) + poly(((108, 888), (176, 884), (176, 967), (108, 967)), .8))
def table_bits(im, d): im = dish(im, ID, 690, 1012, 1.); im = lay(im, ID, 688, 985, 300, -4); return cand(im, ID, 216, 985, d, .85)
turn = lambda r, x, y: tuple(cv2.getRotationMatrix2D((215, 900), -r, 1) @ np.array([x, y, 1.]))
CS = (570, 292, 790)
def s_sit(d, r=4.):
    a, p, al, bg = sitdoll(); p = talk(p, "signature", d, "sofia", 246, 666, 68, (196, 643, 292, 694), (246, 700)); q, m = lean(p, al, r); im = mix(bg, q, m * (YY < 905)); im = mix(im, a, TP()); im = GL(im, a); return capT(cam(table_bits(im, d), *CS), "signature", d, CS, (*turn(r, 240, 610), 115), turn(r, 246, 670), turn(r, 240, 712), [(505, 560, 110)])
CF = (640, 372, 800)
def s_flirt(d):
    """she leans in on "dinner"; Ruby's eyes are on her"""
    im0, p, al, bg = fd_(); p = talk(p, "dinner", d, "sofia", *FM); r = keys(d, (0, 0), (3, 4.4), (5, 3.4), (9, 3.4), (12, 7.6), (14, 6.6)); q, m = lean(p, al, r); im = mix(bg, q, m * (YY < 905)); im = mix(im, im0, TP()); im = GL(im, im0); im = table_bits(im, d)
    k = turn(r, 208, 606); k2 = turn(r, 280, 604); im = lid(im, [(*k, 28, 19), (*k2, 28, 19)], bl(d, 15), px(p, 244, 588)); return capT(cam(im, *CF), "dinner", d, CF, (*turn(r, 240, 610), 115), turn(r, 244, 676), turn(r, 240, 714), [(505, 560, 110)])
C4 = (640, 700, 800)
def s_4(d): return capT(cam(tspace(V5.d4, d, F, "CAM"), *C4), "friend", d, C4, (508, 540, 128), (520, 600), (512, 674), [(862, 600, 125)])
TK = lambda c: (c[0] * 1.42105, 540 + (c[1] - 400) * 1.42105, 960 + (c[2] - 850) * 1.42105)
C6, C8, C12, C13, C14 = (620, 366, 805), (620, 366, 805), (620, 408, 800), (560, 330, 790), (520, 288, 770)
def plate_t(im, wine): return dish2(im, RAW, 612, 1046, .8, wine)
def s_6(d): return cam(plate_t(tabled(tspace(lambda e: V4.F.d6(e), min(27, int(d * 1.13)), V4.F, "CAM3"), RAW, d, False), False), *TK(C6))
def TA(A, c): x, y = A @ np.float32([c[1], c[2], 1]); return c[0] * A[0, 0], x, y
def s_8b(d): im = talk(tspace(F.d8b, d, F, "CAM3"), "oops", d, "sofia", 331, 699, 87, (258, 657, 394, 752), (331, 760)); c = TK(C8); return capT(cam(plate_t(tabled(im, RAW, d, False), True), *c), "oops", d, c, (320, 610, 170), (331, 700), (320, 762), [(757, 513, 160)])
def s_12(d):
    b = M.bubble; M.bubble = lambda im, *a, **q: im
    try: im = V5.d12_(d)
    finally: M.bubble = b
    c = TA(S4, C12); return capT(cam(dish2(tabled(im, S4, d), S4, 612, 1046, .8, True), *c), "thoughtful", d, c, (708, 615, 160), (726, 725), (726, 758), [(330, 700, 165)])
def s_13(d): return cam(plate_t(tabled(big5_(V4.V.R13[d]), RAW, d), True), *TK(C13))
def s_14(d): return cam(plate_t(tabled(big5_(V4.V.R14[d]), RAW, d), True), *TK(C14))
big5_ = V4.V.big5
# ---- the wrecked table, for the end
@once
def mess():
    """off his finale: the tipped glass with its puddle, the napkin, the pool by the Client: (picture, alpha)"""
    b = b3_(); t = [np.abs(b.astype(int) - q.astype(int)).max(2) for q in TWO()]; m = np.uint8(np.minimum(*t) > 20); z = np.zeros((H, W), np.uint8)
    for q in (((590, 985), (650, 985), (700, 955), (770, 955), (770, 1035), (590, 1035)),): cv2.fillPoly(z, [np.int32(q)], 1)
    m &= z; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(9)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(3)); return b, np.float32(cv2.GaussianBlur(m * 255, (0, 0), .7) / 255.)
def wreck(im, dx=-175, dy=52):
    b, m = mess(); T = np.float32([[1, 0, dx], [0, 1, dy]]); return mix(im, cv2.warpAffine(b, T, (W, H)), cv2.warpAffine(m, T, (W, H)))
def pool(im):
    def f(c):
        c.move_to(560, 1000); c.curve_to(600, 975, 700, 985, 760, 968); c.curve_to(830, 960, 860, 1000, 800, 1022); c.curve_to(770, 1040, 720, 1028, 690, 1044); c.curve_to(640, 1062, 570, 1050, 548, 1030); c.curve_to(536, 1016, 540, 1008, 560, 1000); c.close_path(); c.set_source_rgb(.45, .04, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5.5); c.stroke()
        c.move_to(600, 1003); c.curve_to(640, 992, 700, 998, 740, 987); c.set_source_rgb(.68, .25, .42); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    return draw(im, f)
dp_ = V5.datepic
def datepic(d, l_, sof=None, jump=0., a=None):
    """after the revenge (a: the stained dress) nobody has tidied up"""
    if a is None: return dp_(d, l_, sof, jump, a)
    im0 = V5.plate; V5.plate = lambda *q: None
    try: im = dp_(d, l_, None, jump, a)
    finally: V5.plate = im0
    tb = pool(im); tb = dish2(tb, ID, 690, 1012, 1., True); tb = dish2(tb, ID, 400, 1000, 1., True); tb = wreck(tb); tb = mix(tb, im, hands_keep())
    if sof is None: return tb
    V5.plate = lambda *q: None
    try: full = dp_(d, l_, sof, jump, a)
    finally: V5.plate = im0
    ch = np.float32(cv2.dilate(np.uint8(cv2.absdiff(full, im).max(2) > 6), EL(3))); return mix(tb, full, cv2.GaussianBlur(np.uint8(ch * 255), (0, 0), .6) / 255.)
@once
def hands_keep(): return poly(((430, 838), (668, 838), (668, 905), (560, 926), (430, 940)), 2)
V5.datepic = datepic
def s_leave(d): return V6.l_leave(d)
fd0_ = fd_; sit0_ = sitdoll
@once
def TP(): return poly(((0, 955), (30, 932), (58, 912), (108, 893), (165, 877), (292, 855), (345, 847), (1080, 847), (1080, 1920), (0, 1920)), .8)
def tidy(p, al, earring):
    """no string of lights stuck to her, her band without a hole, the earring on its hook"""
    q, qa = earring; e = poly(((100, 646), (131, 652), (131, 735), (100, 735)), .6); p = mix(p, q, e); al = al * (1 - e) + qa * e; al = al * (1 - poly(((0, 545), (19, 545), (22, 602), (0, 602)), .6)) * (1 - poly(((346, 566), (380, 566), (380, 610), (342, 610)), .6)); y = np.uint8(np.median(p[520:528, 170:190].reshape(-1, 3), 0)); s_ = ell(231, 536, 36, 17, 3); return mix(p, np.full_like(p, y), s_), np.maximum(al, s_).clip(0, 1)
@once
def fd_():
    """the empty place behind her: the clean terrace instead of the patched one"""
    im0, p, al, bg = fd0_(); tr = terrace().copy(); tr[555:740, 312:364] = tr[555:740, 268:269]; m = poly(((0, 0), (1080, 0), (1080, 412), (436, 412), (392, 438), (360, 486), (360, 528), (346, 590), (344, 672), (343, 845), (260, 855), (170, 870), (100, 890), (55, 912), (30, 938), (20, 962), (0, 958)), 1.5); p, al = tidy(p, al, sit0_()[1:3]); o = mix(bg, tr, m); o[640:745, 330:362] = o[640:745, 300:301]; return im0, p, al, o
@once
def sitdoll():
    """the plain look: the same clean hair and band, her calm face and folded arms"""
    a, p, al, bg = sit0_(); im0, q, qa, bg2 = fd_(); f = poly(((140, 563), (333, 563), (337, 600), (334, 650), (310, 690), (272, 711), (240, 715), (200, 711), (165, 690), (147, 655)), 1.5); sk = np.uint8(np.median(p[582:592, 236:256].reshape(-1, 3), 0)); c_ = mix(p, np.full_like(p, sk), np.clip(ell(205, 577, 36, 8, 3) + ell(176, 588, 7, 6, 2) + ell(292, 581, 30, 7, 3), 0, 1))
    def f_(c):
        c.set_source_rgb(*INK); c.set_line_width(7.5); c.set_line_cap(1); c.move_to(180, 583); c.curve_to(192, 571, 212, 568, 228, 574); c.stroke(); c.move_to(272, 574); c.curve_to(288, 568, 304, 571, 316, 582); c.stroke()
    c_ = draw(c_, f_); b = np.float32(YY > 722) * np.float32(XX > 95); o = mix(q, c_, np.clip(f + b, 0, 1)); return a, o, qa * (1 - b) + al * b, bg2
V6.fd_ = fd_; V5.flirtdoll = fd_
# ================================================================ the film
notcloth = lambda im, t=26: cv2.GaussianBlur(np.uint8((np.minimum(*[np.abs(im.astype(int) - q.astype(int)).max(2) for q in TWO()]) > t) * 255), (0, 0), .6) / 255.
def tabled(im, A, d, arm=True): im = lay(im, A, *ASIDE, keep=np.float32(armkeep(A) * notcloth(im)) if arm else None); return cand(im, A, 216, 985, d, .85)
V5.tabled = tabled
T4f0 = V5.T4f
@once
def T4f(p):
    """as before; under the card only the card and her hand stay on top of the folder, not the cloth"""
    im = no_contract(rd0(p)); im = V.puddle(im, V.TC); im = mix(im, BL_(), ell(232, 640, 92, 60, 9)); im = mix(im, pic("3_card/card_brow.jpg"), poly(((512, 962), (800, 962), (800, 1056), (512, 1056)), 3)); im = dish(im, ID, 690, 1016, 1.); n = rd0(p); return lay(im, ID, 672, 1000, 272, -3, keep=np.float32(np.clip(poly(((595, 850), (735, 850), (735, 942), (595, 952)), 1) * notcloth(n), 0, 1)))
V5.T4f = T4f
# ---- the Client as a layer, so he can lean when he speaks
CP = ((758, 455), (962, 455), (964, 560), (978, 600), (974, 664), (950, 676), (948, 700), (926, 716), (888, 728), (828, 728), (790, 718), (766, 696), (758, 668), (740, 660), (738, 600), (752, 570))
def clientcut(im, seat):
    """his head alone, whole (hair, ears, jaw); collar and shoulders stay in the painting: (picture, alpha, the painting with nobody's head)"""
    p, al = figure(im, [CP], [CP], not_=[((738, 530), (757, 530), (757, 564), (738, 564)), ((961, 540), (1010, 540), (1010, 592), (966, 597))], r=13); g = cv2.dilate((al > .02).astype(np.uint8), EL(13)); g[676:] = 0; f = im.copy(); yy = np.arange(H)
    for x0, x1, xs in ((700, 860, slice(728, 734)), (860, 1060, slice(996, 1002))): f[:, x0:x1] = np.median(im[:, xs], 1)[:, None].astype(np.uint8)
    return p, al, mix(im, f, cv2.GaussianBlur(g * 255, (0, 0), 1) / 255.)
def cbend(p, al, r): T = cv2.getRotationMatrix2D((857, 712), -r, 1); q = lambda v: cv2.warpAffine(v, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return q(p), q(np.float32(al)).clip(0, 1)
cturn = lambda r, x, y: tuple(cv2.getRotationMatrix2D((857, 712), -r, 1) @ np.array([x, y, 1.]))
CM = (857, 673, 77, (799, 658, 916, 704), (857, 658))                                             # his mouth in the paintings' own space
@once
def busyset(): im0 = fd_()[0]; return im0, clientcut(im0, None)
def s_busy(d):
    """on "busy" his head goes over to Ruby; Sofia sinks back"""
    im0, (cp, ca, cb) = busyset(); _, p, al, bg = fd_(); r = keys(d, (0, 7.6), (3, 6.6), (8, 6.6), (12, 1.5), (14, 1.)); cr = keys(d, (0, 0), (2, 2.), (5, -9.), (7, -7.5), (14, -7.5)); c = SG
    im = mix(cb, bg, np.float32(XX < 352)); q, m = lean(p, al, r); im = mix(im, q, m * (YY < 905)); im = mix(im, im0, TP() * np.float32(XX < 660)); im = mix(im, im0, np.float32((XX >= 352) & (XX < 700) & (YY < 850))); cq, cm = cbend(talk(lid(cp, EYK, bl(d, 13), px(cp, 858, 640)), "busy", d, "client", *CM), ca, cr); im = mix(im, cq, cm); im = GL(im, im0); return capT(cam(table_bits(im, d), *c), "busy", d, c, (*cturn(cr, 860, 600), 113), cturn(cr, 857, 676), cturn(cr, 860, 742), [(520, 560, 110)])
SIZE.update(busy=(164, 52), anything=(208, 78))
def s_sit7(d):
    if d < 6: return D0["sit"](d)
    return s_sit(d, keys(d, (6, 0), (8, -2.), (10, 5.), (12, 4.), (21, 4.), (24, 8.5), (26, 7.4), (30, 7.4)))
sg_ = V5.signset2
@once
def signset2(): return dish2(sg_(), ID, 600, 1050, .8, True)
V5.signset2 = signset2
@once
def signcut(): return clientcut(signset2(), None)
def s_sign(d):
    """"Anything for you": he leans to Ruby while the pen writes on its own"""
    e = min(d, 19); cp, ca, cb = signcut(); r = keys(d, (0, 0), (3, 1.5), (7, -8.5), (9, -7.), (21, -7.)); full = tspace(V5.d_sign, e, V5, "SG"); cq, cm = cbend(talk(lid(cp, EYK, bl(e, 9), px(cp, 858, 640)), "anything", d, "client", *CM), ca, r); h_ = np.float32((YY < 740) & (XX > 690)); im = mix(full, cb, h_); im = mix(im, cq, cm); return capT(cam(im, *SG), "anything", d, SG, (*cturn(r, 860, 600), 113), cturn(r, 857, 676), cturn(r, 860, 742), [(520, 560, 110)])
# ---- Sofia on her feet: she leans in with the line, the hand on the folder stays
st_ = V5.standing; pl_ = V5.pleased
def upright(src, name, r, d, box, w):
    a, al = src(); a = talk(a, name, d, "sofia", 178.7, 531, w, box, (178, 560)); k = np.float32(np.clip((790 - YY) / 190, 0, 1)); k = k * k * (3 - 2 * k); return bend(a, (k, 165, 790, r, 0, 0)), bend(al, (k, 165, 790, r, 0, 0)).clip(0, 1)
def s_enter(d):
    r = keys(d, (0, 0), (8, 0), (10, 5.), (12, 4.), (22, 4.), (25, 2.)); V5.standing = lambda: upright(st_, "interrupting", r, d, (144, 513, 215, 556), 53)
    try: im = D0["enter"](d)
    finally: V5.standing = st_
    t = lambda x, y: tuple(cv2.getRotationMatrix2D((165, 790), -r, 1) @ np.array([x, y, 1.])); return capT(im, "interrupting", d, CAMD, (*t(166, 486), 100), t(178, 536), t(172, 586), [(477, 528, 108), (665, 511, 108)])
def s_leave7(d):
    e = d if d < 3 else max(3, d - 12); r = keys(d, (0, 0), (1, -1.5), (4, 5.), (6, 4.), (13, 4.), (16, 0)); V5.pleased = lambda: upright(pl_, "bestdate", r, d, (128, 500, 228, 572), 62)
    try: im = D0["leave"](e)
    finally: V5.pleased = pl_
    t = lambda x, y: tuple(cv2.getRotationMatrix2D((165, 790), -r, 1) @ np.array([x, y, 1.])); return capT(im, "bestdate", d, CAMD, (*t(166, 486), 100), t(178, 536), t(172, 586), [(477, 528, 108), (665, 511, 108)])
SIZE.update(interrupting=(188, 78), bestdate=(164, 78))
def s_14m(d): k = ss(d / 3.); a, b = TK(C13), TK(C14); return cam(plate_t(tabled(big5_(V4.V.R14[d]), RAW, d), True), *[x + (y - x) * k for x, y in zip(a, b)])
hb_ = HV.base3
HV.base3 = once(lambda: dish2(hb_(), ID, 600, 1050, .8, True))
wo_ = V5.wide_old
M.wide = lambda im, d: cand(dish2(wo_(im, d), ID, 455, 1010, .92, True), ID, 455, 938, d)            # only the last shot comes through here: the steak has had its wine
DRAW.update({"enter": s_enter, "sit": s_sit7, "flirt": s_flirt, "busy": s_busy, "4": s_4, "6": s_6, "8b": s_8b, "12": s_12, "13": s_13, "14": s_14m, "sign": s_sign, "leave": s_leave7})
if __name__ == "__main__": [DRAW.pop(n) for n in list(DRAW) if n not in {c[0] for c in CU}]; F.main()
