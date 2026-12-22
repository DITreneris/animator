"""Bloopers in the lobby (after repair, the throne must go up to 6). Film 3, the armrest: the throne is wider than the lift; Pam calmly takes an armrest off.
Set: building-set's lobby (bld_rooms), door 1.1 m. The throne in the bloopers' own scale (Pam 1.61 m, s .60 = 125 px/m): 1.11 m over its arms, 1.19 m with the lever, 1.08 m with the left arm off: it fits.
Hands: Pam = her Gemini library cell D15 (a hand round a bar), the bar keyed out, the armrest's post in its place; the robot = its rig, seated.
Runway (Tomas 22 Dec: 16:9 keys): w1 stuck -> w2 off -> w3 it fits -> w1 again. The 16:9 window is the 9:16 frame's own pixels, wider: x 210..750 of it = the 9:16 frame, y from Y0.
python3 blp_lift.py <canon> sheet|1|2|3|w1|w2|w3 <out.png>"""
import sys, os, math
CAN, MODE, DST = sys.argv[1:4]; sys.argv = [sys.argv[0], CAN]
import blp_board as B, bld_rooms as R, kit, cairo, cv2, numpy as np, rv_layouts as RL, robot_ps as rp, rv_board3 as b3
dhp = B.dhp; GOLD, GOLD_D, LEATHER, INK = dhp.GOLD, dhp.GOLD_D, dhp.LEATHER, dhp.INK
FV = 215.0; SH = -114                                                       # px a metre at the throne's mark; the whole picture lifted off the captions
F = 688.0; VT = F / FV; VD = VT + .46; CAM = R.Cam(3.5 - 44 * VD / F, 8.0 - VD, (0, 1), f=F)      # the throne stands .46 m before the door: its arms cross the steel frame
S = .60 * FV / 125; X = 540 / 2 + F * (3.5 - CAM.x) / VT; FEET = R.HZ + 1.6 * FV
L_ = 3.2                                                                    # (for coordinates measured on the 3.2x view of the cell)


def pam_bar():
    n = 1254 / 4; im = cv2.imread(os.path.join(CAN, "the-blueprint/rough_work/pic_hands/pam_gemini/library_v1/pam_library_D_basic.png"))[int(3 * n) + 5:int(4 * n) - 4, int(2 * n) + 5:int(3 * n) - 4]
    U = 4; im = cv2.resize(im, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); im = cv2.addWeighted(im, 1.7, cv2.GaussianBlur(im, (0, 0), 3), -.7, 0); h, w = im.shape[:2]; P = lambda pts: np.int32([[round(x / L_ * U), round(y / L_ * U)] for x, y in pts])
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(int); bg = np.median(lab[20:140, 20:140].reshape(-1, 3), 0); near = (np.abs(lab - bg).max(2) < 15).astype(np.uint8)
    nl, l = cv2.connectedComponents(near, connectivity=4); keep = set(np.r_[l[0], l[:, 0], l[:, -1]]) | {l[int(790 / L_ * U), int(325 / L_ * U)], l[int(395 / L_ * U), int(655 / L_ * U)]}; keep.discard(0); out = np.isin(l, list(keep)).astype(np.uint8)
    cv2.fillPoly(out, [P([(622, 400), (654, 378), (664, 384), (664, 402)])], 1)                                                                     # the grey sliver by her chain
    bar = np.zeros_like(out); cv2.fillPoly(bar, [P([(800, 310), (950, 310), (950, 940), (800, 940)])], 1)                                                          # the bar and its brackets, but not the hand on it
    hand = np.zeros_like(out)
    for q in ([(764, 588), (776, 548), (806, 532), (836, 540), (850, 562), (850, 592), (832, 604), (823, 612), (823, 668), (806, 674), (764, 660)], [(836, 556), (846, 540), (896, 534), (912, 552), (914, 650), (902, 672), (846, 674), (828, 660), (828, 640), (832, 604)]): cv2.fillPoly(hand, [P(q)], 1)
    out[(bar > 0) & (hand == 0)] = 1; a = cv2.erode(1 - out, np.ones((11, 11), np.uint8)); n_, l, st, _ = cv2.connectedComponentsWithStats(a, connectivity=4)
    for i in range(1, n_):
        if st[i][4] < 900: a[l == i] = 0
    hem = int(874 / L_ * U); a[hem:, int(304 / L_ * U):] = 0
    cl = im[int(700 / L_ * U), int(420 / L_ * U)].tolist(); ink = (24, 20, 30)                                                                                      # no card, no lanyard (Tomas, the carousel)
    cv2.fillPoly(im, [P([(512, 452), (522, 430), (596, 428), (603, 470), (607, 520), (626, 585), (634, 640), (630, 700), (621, 742), (612, 762), (520, 762), (510, 600)])], cl, cv2.LINE_AA)
    cv2.polylines(im, [P([(640, 640), (633, 690), (624, 745), (634, 790)])], False, ink, 7, cv2.LINE_AA)
    cv2.polylines(im, [P([(606, 465), (608, 510), (622, 565), (640, 645)])], False, ink, 9, cv2.LINE_AA)
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.3); ys = np.where(a.max(1) > .5)[0]; o = np.dstack([(im * a[..., None]).astype(np.uint8), (a * 255).astype(np.uint8)])
    return np.ascontiguousarray(o), U, ys.min(), hem


CUT, U, TOP, HEM = pam_bar()
def paste(k, im, x, y, z, ox, oy):
    c = k.c; f = cairo.ImageSurface.create_for_data(im, cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c.save(); c.translate(x, y); c.scale(z, z); c.translate(-ox, -oy); c.set_source_surface(f, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


BODY = 485 / L_ * 4; GRIP = (838 / L_ * 4, 606 / L_ * 4)                     # her middle and the fist's middle in the cut-out
def pam(k, x, feet, f, lean=0.0, held=None):
    """Pam standing, her screen-right fist round something: held(k) is drawn in the fist's frame, under the fingers."""
    c = k.c; B.shadow(k, x, feet, 34 * f); kh, sk = (0.80, 0.70, 0.53), (0.94, 0.94, 0.92); z = 212 * .62 * f / (HEM - TOP); hem = feet - 70 * f
    for sx in (-1, 1):
        kit.cut(k, [(x + sx * 12 * f - 9 * f, hem - 6 * f), (x + sx * 12 * f + 9 * f, hem - 6 * f), (x + sx * 12 * f + 8 * f, feet - 7 * f), (x + sx * 12 * f - 8 * f, feet - 7 * f)], kh, shadow=False, lw=1.8)
        kit.cut(k, [(x + sx * 13 * f - 11 * f, feet - 9 * f), (x + sx * 13 * f + 11 * f, feet - 9 * f), (x + sx * 14 * f + 12 * f, feet), (x + sx * 14 * f - 12 * f, feet)], sk, shadow=False, lw=1.6)
    c.save(); c.translate(x, hem); c.rotate(lean); c.translate(-x, -hem); gx, gy = x + (GRIP[0] - BODY) * z, hem + (GRIP[1] - HEM) * z
    if held: c.save(); c.translate(gx, gy); held(k); c.restore()
    paste(k, CUT, x, hem, z, BODY, HEM); c.restore(); return x + (gx - x) * math.cos(lean) - (gy - hem) * math.sin(lean), hem + (gx - x) * math.sin(lean) + (gy - hem) * math.cos(lean)


def armrest(k, s, ang=0.0, side=-1):
    """the armrest on its own, its post's middle at 0,0: the throne's own two pieces, and the torn end of the post."""
    c = k.c; c.save(); c.rotate(ang); c.scale(s, s); c.translate(-side * 91, 138); sx = side
    kit.cut(k, [(sx * 82, -112), (sx * 90, -124), (sx * 93, -121), (sx * 99, -132), (sx * 100, -168), (sx * 88, -172)], GOLD, shadow=False, lw=2.2)
    kit.cut(k, [(sx * 72, -178), (sx * 114, -178), (sx * 116, -160), (sx * 74, -160)], LEATHER, lw=2.2); c.restore()


def throne(k, x, feet, s, arms=(-1, 1), word="TOMORROW", ang=0.0):
    keep = dhp.ARMS_ON[0], dhp.TAG_ANG[0]; dhp.ARMS_ON[0] = arms; dhp.TAG_ANG[0] = ang; keep_tag = dhp.TAG[0]; dhp.TAG[0] = True
    try:
        with b3.look(word): dhp.ceo_chair(k, x, feet, s)
    finally: dhp.ARMS_ON[0], dhp.TAG_ANG[0] = keep; dhp.TAG[0] = keep_tag
    for sx in (-1, 1):
        if sx in arms: continue
        c = k.c; c.save(); c.translate(x, feet); c.scale(s, s)                # what is left of it: the post's stub, broken aslant (the piece has the other half)
        kit.cut(k, [(sx * 80, -104), (sx * 98, -106), (sx * 99, -132), (sx * 93, -121), (sx * 90, -124), (sx * 82, -112)], GOLD, shadow=False, lw=2.2); c.restore()


def bot(k, x, feet, s, look=(0, 0), tilt=0.0):
    with RL.no_badge(): rp.robot(k, x, feet - 100 * s + 33 * s / .6, .50 * s / .6, arms=B.ROBOT_SIT, tilt=tilt, look=look)


Y0 = 207                                                                     # the 16:9 window's top in the 9:16 frame (logical px)
def lobby(wide=False, lit=1):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, *((1920, 1080) if wide else (1080, 1920))); c = cairo.Context(s); c.set_source_rgb(*R.C["ceil"]); c.paint(); base(c, wide); c.translate(-210 if wide else 0, 0)      # (its own middle moves with R.WF)
    R.LIFT_LIT[0] = lit; keep = R.HF, R.WF, R.plant; R.HF -= SH; R.WF = 960 if wide else 540; R.plant = lambda *a, **q: None      # the set's plant out of this shot: its leaves stood behind Pam's head
    try: R.lobby(c, CAM, open_frac=1.0, outside=False)
    finally: R.HF, R.WF, R.plant = keep
    return s, c


def base(c, wide): c.identity_matrix(); c.scale(2, 2); c.translate(210 if wide else 0, SH - (Y0 if wide else 0))


def finish(s, c, wide):
    c.identity_matrix(); c.scale(2, 2); keep = R.HF, R.WF; R.HF, R.WF = 960, 960; R.mood(c, *R.WARM_M); R.HF, R.WF = keep; kit.grain(kit.Ctx(c, 0), .05); s.flush(); return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())[..., :3].copy()


def knock(k, x, y, d):                                                       # the hit on the frame: three short strokes
    c = k.c; c.set_line_cap(1)
    for a, r0, r1 in ((-.75, 12, 27), (0, 14, 33), (.75, 12, 27)):
        for col, w in ((INK, 6.5), ((1, .97, .88), 3.2)): c.set_source_rgb(*col); c.set_line_width(w); c.move_to(x + d * r0 * math.cos(a), y + r0 * math.sin(a)); c.line_to(x + d * r1 * math.cos(a), y + r1 * math.sin(a)); c.stroke()


def still(n, word="TOMORROW", wide=False):
    s, c = lobby(wide); base(c, wide); k = kit.Ctx(c, 0); f = S / .60; hx = X - 91 * S - (GRIP[0] - BODY) * 212 * .62 * f / (HEM - TOP); piece = lambda kk: armrest(kk, S)
    if n == 1:                                                                # stuck: the arms on the steel frame, Pam's hand on the left one
        B.shadow(k, X, FEET, 78 * f); throne(k, X, FEET, S, word=word, ang=0 if wide else .16); bot(k, X, FEET, S, look=(-1, .2), tilt=0 if wide else .05)
        if not wide: knock(k, X + 118 * S, FEET - 168 * S, 1)                  # (no strokes in a Runway key: they would stay in the air)
        pam(k, hx - 13, FEET + 15, f, lean=.12)
    elif n == 2:                                                              # it is off: the robot's gripper still rests on nothing
        B.shadow(k, X, FEET, 78 * f); throne(k, X, FEET, S, arms=(1,), word=word); bot(k, X, FEET, S, look=(-1, .3)); pam(k, hx - 52, FEET + 15, f, held=piece)
    else:                                                                     # it fits: the throne .75 m inside the car, seen through the doors
        v = VD + .75; fv = F / v; s3 = .60 * fv / 125; x3 = 270 + F * (3.5 - CAM.x) / v; y3 = R.HZ + 1.6 * fv; keep = R.WF; R.WF = 540; hole = R._clip(CAM, R.wall_rect("y", 8.0, 3.5 - .55, 3.5 + .55, 0, 2.2)); R.WF = keep
        c.save(); R._path(c, hole); c.clip(); B.shadow(k, x3, y3, 78 * s3 / .6); throne(k, x3, y3, s3, arms=(1,), word=word); bot(k, x3, y3, s3, look=(-1, .3)); xs = [p[0] for p in hole]; ys = [p[1] for p in hole]
        c.set_source_rgba(1, .82, .5, .07); c.paint(); g = cairo.LinearGradient(0, min(ys), 0, min(ys) + 60); g.add_color_stop_rgba(0, .1, .08, .12, .25); g.add_color_stop_rgba(1, .1, .08, .12, 0); c.set_source(g); c.paint(); c.restore()
        pam(k, hx - 52, FEET + 15, f, held=piece)
    return finish(s, c, wide)


def sheet():
    """the new prop: the armrest off the throne. Row 1 the throne whole / off / the piece; row 2 their black silhouettes; row 3 in the shot, and at 270 px."""
    W, H = 1620, 1900; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); k = kit.Ctx(c, 0); c.set_source_rgb(.93, .92, .88); c.paint()
    def row(kk, y):
        throne(kk, 290, y, 1.05); throne(kk, 800, y, 1.05, arms=(1,)); kk.c.save(); kk.c.translate(1290, y - 210); armrest(kk, 2.6, .10); kk.c.restore()
    row(k, 540)
    t = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); row(kit.Ctx(cairo.Context(t), 0), 1090); c.set_source_rgb(.12, .10, .10); c.mask_surface(t, 0, 0)
    s.flush(); o = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(); a, b = still(1), still(2); y = 1140
    for i, im in enumerate((a, b)): q = cv2.resize(im[330:1530], None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA); o[y:y + 720, 40 + i * 668:40 + i * 668 + 648] = q
    for i, im in enumerate((a, b)): q = cv2.resize(im, (195, 347), interpolation=cv2.INTER_AREA); o[y + i * 372:y + i * 372 + 347, 1390:1585] = q
    return o


if __name__ == "__main__":
    if MODE == "lib": pass
    elif MODE == "sheet": cv2.imwrite(DST, sheet())
    if MODE in ("1", "2", "3"): cv2.imwrite(DST, still(int(MODE)))
    if MODE[0] == "w": cv2.imwrite(DST, still(int(MODE[1]), wide=True))
