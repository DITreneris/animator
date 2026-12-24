"""Bloopers (after E17): Father watches the throne ride on the office TV (CCTV) and through the office glass. Still v1.
Set: season 2's locked CEO office V1 (season-2/split/office_s2_v2.py). TV picture: his burnt-office plate with the ride.
Hands: Pam seated = her Gemini library cell D2 (hands folded in the lap); the robot = its rig, no HR badge (E17 rule);
Father's hands are behind the desk.   python3 blp_board.py <uptimez canon checkout>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "bloopers")
CANON = sys.argv[1]
PLATE = os.path.join(OUT, "office_after_blast_v2.png")
sys.path.insert(0, os.path.join(HERE, "..", "season-2", "split")); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], PLATE, OUT]
import office_s2_v2 as O
import cairo, cv2, numpy as np, math
import kit, dh_props as dhp, dh_cast, rv_layouts as RL, robot_ps as rp, pt_room as R
S8, SP = O.S8, O.SP


def pam_cut(row=0, col=1, hem=270, free=None):                   # free: cell x from where a hanging hand may go below the hem
    im = cv2.imread(os.path.join(CANON, "the-blueprint/rough_work/pic_hands/pam_gemini/library_v1/pam_library_D_basic.png"))
    n = im.shape[0] / 4
    cell = im[int(row * n) + 5:int((row + 1) * n) - 4, int(col * n) + 5:int((col + 1) * n) - 4]
    lab = cv2.cvtColor(cell, cv2.COLOR_BGR2LAB).astype(int); bg = np.median(lab[4:40, 4:40].reshape(-1, 3), 0)
    near = (np.abs(lab - bg).max(2) < 13).astype(np.uint8)
    nl, l = cv2.connectedComponents(near, connectivity=4)
    b = np.zeros_like(near)
    for i in set(np.r_[l[0], l[:, 0], l[:, -1]]) - {0}: b[l == i] = 1
    st = cv2.connectedComponentsWithStats(near, connectivity=4)[2]
    for i in range(1, nl):                                          # the cell's ground shut in between an arm, the neck and the body
        if st[i][4] > 14 and st[i][1] > 95 and not (st[i][1] > 190 and st[i][0] > 165 and st[i][2] < 24 and st[i][3] < 24): b[l == i] = 1   # (the charms on her badge stay)
    fg = cv2.erode(1 - b, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(fg.astype(np.float32), (0, 0), .7)
    a[hem:, :free] = 0
    if free: hem = cell.shape[0] - 3
    ys, xs = np.where(a > .5)
    y0, x0, x1 = ys.min(), xs.min(), xs.max()
    cell, a = cell[y0:hem, x0:x1 + 1], a[y0:hem, x0:x1 + 1]
    o = np.dstack([(cell * a[..., None]).astype(np.uint8), (a * 255).astype(np.uint8)]); return np.ascontiguousarray(o)


PAM = pam_cut()
PUSH = pam_cut(1, 3)                                            # D8: the open palm out to her side (tucked behind the throne)


MUG = pam_cut(3, 1, free=214)                                             # D14: the mug, for the CCTV's second pass (1a)
PUSH_X = PUSH.shape[1] - 88                                      # her body's middle in the cell
PAM_H = [None]                                                  # the hem's row when the cut-out goes below it
PAM_IN = [1.12]                                                 # Pam 12 % bigger in the throne (review 22 Dec)


def pam_seated(k, x, seat, floor, s):
    """s as the rig's 0.62: the Gemini body down to the hem, then thighs and shins as rv_layouts.sofia_in_throne draws them."""
    s = s * PAM_IN[0]; c = k.c; h = 212 * s; z = h / (PAM_H[0] or PAM.shape[0]); w = PAM.shape[1] * z
    kh, sk = (0.80, 0.70, 0.53), (0.94, 0.94, 0.92)
    f = s / .62
    for sx in (-1, 1):
        kit.cut(k, [(x + sx * 13 * f - 9 * f, seat + 8 * f), (x + sx * 13 * f + 9 * f, seat + 8 * f), (x + sx * 13 * f + 7 * f, floor - 7 * f), (x + sx * 13 * f - 7 * f, floor - 7 * f)], kh, shadow=False, lw=1.8)
        kit.cut(k, [(x + sx * 14 * f - 10 * f, floor - 9 * f), (x + sx * 14 * f + 10 * f, floor - 9 * f), (x + sx * 15 * f + 11 * f, floor), (x + sx * 15 * f - 11 * f, floor)], sk, shadow=False, lw=1.6)
    kit.cut(k, [(x - 27 * f, seat - 4 * f), (x + 27 * f, seat - 4 * f), (x + 26 * f, seat + 15 * f), (x - 26 * f, seat + 15 * f)], kh, shadow=False, lw=1.8)
    sf = cairo.ImageSurface.create_for_data(PAM, cairo.FORMAT_ARGB32, PAM.shape[1], PAM.shape[0])
    c.save(); c.translate(x - w / 2, seat + 4 * f - h); c.scale(z, z); c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def shadow(k, x, y, w):
    if not SHADOW[0]: return
    c = k.c
    for m, a in ((1.0, .16), (.72, .20), (.45, .24)):
        c.save(); c.translate(x, y); c.scale(1, .16); c.arc(0, 0, w * m, 0, 7); c.restore(); c.set_source_rgba(.10, .07, .05, a); c.fill()


def robot(k, x, feet, s, arms, tilt, look):
    """its rig, no badge, sooty: four smudges and the bow tie smoked (painted only where the robot is)."""
    c = k.c; c.push_group()
    with RL.no_badge():
        o = rp.robot(k, x, feet, s, arms=arms, tilt=tilt, look=look)
    sx, sy = o["screen"][:2]; bx, by = x + (sx - x) * .55, feet - 108 * s
    c.set_operator(cairo.OPERATOR_ATOP); q = np.random.default_rng(7)
    for dx, dy, r, a in ((-24, 12, 8, .62), (22, -16, 5.5, .50), (12, 30, 4.5, .55), (-6, -20, 3, .5)):
        for m, aa in ((1.9, .16), (1.0, a)):
            for i in range(18):
                t = i * .349; rr = r * s * 1.5 * m * (.72 + .4 * q.random()); (c.move_to if i == 0 else c.line_to)(bx + dx * s + rr * math.cos(t), by + dy * s + rr * math.sin(t))
            c.close_path(); c.set_source_rgba(.17, .16, .16, aa); c.fill()
    c.set_source_rgba(.10, .08, .08, .38); c.arc(sx + (bx - sx) * .62, sy + (by - sy) * .60, 24 * s, 0, 7); c.fill()       # the bow tie
    for dx, dy, r in ((-44, -34, 9), (40, 38, 7)):
        c.set_source_rgba(.17, .16, .16, .55); c.arc(sx + dx * s, sy + dy * s, r * s, 0, 7); c.fill()
    c.pop_group_to_source(); c.paint(); return o


def throne(k, x, feet, s):
    import rv_board3 as b3
    with b3.look("TOMORROW"):                                          # the tag as Big Bang 9.1 leaves it
        dhp.ceo_chair(k, x, feet, s)


def ride(k, x, feet, s=.60, side=-1, look=(1, 0)):
    """the throne with Pam in it, the robot at its side (-1 = screen left) pushing toward the other side."""
    f = s / .60
    shadow(k, x, feet, 78 * f); throne(k, x, feet, s)
    pam_seated(k, x, feet - 104 * s, feet - 12 * f, .62 * f)
    rx = x + side * 98 * f; shadow(k, rx, feet + 8 * f, 26 * f)
    robot(k, rx, feet + 8 * f, .50 * f, ((-22, -6), (66, 112)) if side < 0 else ((-66, -112), (22, 6)), -side * .16, look)


ROBOT_SIT = ((-80, -14), (80, 14))                               # seated: both grippers on the armrests
SHADOW = [True]


def ride_back(k, x, feet, s=.60, look=(-1, 0)):
    """the way back: the robot in the throne, Pam at its right pushing it to the left; her palm behind the throne's edge."""
    c = k.c; f = s / .60; px = x + 116 * f; pf = feet + 4 * f
    shadow(k, px, pf, 34 * f); shadow(k, x, feet, 78 * f)
    kh, sk = (0.80, 0.70, 0.53), (0.94, 0.94, 0.92)
    h = 212 * .62 * f; z = h / PUSH.shape[0]; hem = pf - 70 * f
    for sx in (-1, 1):
        kit.cut(k, [(px + sx * 12 * f - 9 * f, hem - 6 * f), (px + sx * 12 * f + 9 * f, hem - 6 * f), (px + sx * 12 * f + 8 * f, pf - 7 * f), (px + sx * 12 * f - 8 * f, pf - 7 * f)], kh, shadow=False, lw=1.8)
        kit.cut(k, [(px + sx * 13 * f - 11 * f, pf - 9 * f), (px + sx * 13 * f + 11 * f, pf - 9 * f), (px + sx * 14 * f + 12 * f, pf), (px + sx * 14 * f - 12 * f, pf)], sk, shadow=False, lw=1.6)
    sf = cairo.ImageSurface.create_for_data(PUSH, cairo.FORMAT_ARGB32, PUSH.shape[1], PUSH.shape[0])
    c.save(); c.translate(px, pf); c.rotate(-.06); c.translate(-PUSH_X * z, hem - pf - h); c.scale(z, z); c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    throne(k, x, feet, s)
    robot(k, x, feet - 100 * s + 33 * f, .50 * f, ROBOT_SIT, 0, look)


def cctv(x=390, side=-1, back=False):
    pl = cv2.imread(PLATE); h, w = pl.shape[:2]
    buf = np.ascontiguousarray(cv2.cvtColor(pl, cv2.COLOR_BGR2BGRA))
    sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, w, h)
    c = cairo.Context(sf); k = kit.Ctx(c, 0); c.save(); c.scale(w / 960, w / 960)
    ride_back(k, x, 500, .64) if back else ride(k, x, 500, .64, side); c.restore(); sf.flush()
    clean = buf[..., :3].copy()
    cw = 1394; ch = cw * 9 // 16; crop = cv2.resize(clean[138:138 + ch, 180:180 + cw], (w, h), interpolation=cv2.INTER_CUBIC)
    im = crop.astype(np.float32); g = im.mean(2, keepdims=True)                    # a cheap camera: less colour, a little green
    im = (im * .74 + g * .26) * np.array([.94, 1.0, .93]); im[::4] *= .93
    yy, xx = np.mgrid[0:h, 0:w]; v = 1 - .28 * (((xx / w - .5) ** 2 + (yy / h - .5) ** 2) / .5); im *= v[..., None]
    buf[..., :3] = np.clip(im, 0, 255); sf.mark_dirty(); c = cairo.Context(sf)
    c.select_font_face("Inter", 0, 1); c.set_font_size(58)
    for t, tx, ty in (("CAM 1", 116, 84),):
        c.move_to(tx, ty); c.text_path(t); c.set_source_rgba(0, 0, 0, .75); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_rgb(.9, .12, .12); c.arc(76, 64, 21, 0, 7); c.fill(); sf.flush()
    return clean, buf[..., :3].copy()


def debris(src, out):
    """the blast's physical debris on the soot plate: door glass, blind slats, the machine's parts (paper cut-outs)."""
    im = cv2.imread(src); h, w = im.shape[:2]; buf = np.ascontiguousarray(cv2.cvtColor(im, cv2.COLOR_BGR2BGRA))
    sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, w, h); c = cairo.Context(sf); c.scale(w / 960, w / 960); k = kit.Ctx(c, 0)
    q = np.random.default_rng(12)
    def piece(x, y, pts, col, a=0, lw=1.6):
        ca, sa = math.cos(a), math.sin(a); P = [(x + px * ca - py * sa, y + (px * sa + py * ca)) for px, py in pts]
        c.move_to(*[v + 2.5 for v in P[0]]); [c.line_to(u + 2.5, v + 2.5) for u, v in P[1:]]; c.close_path(); c.set_source_rgba(.1, .07, .05, .25); c.fill()
        kit.cut(k, P, col, shadow=False, lw=lw)
    for x, y, r in ((26, 424, 11), (62, 432, 8), (104, 422, 12), (138, 434, 7), (182, 452, 11), (206, 470, 7), (92, 492, 8), (232, 446, 6), (18, 500, 9), (158, 506, 10)):
        t = q.random() * 6; piece(x, y, [(r * math.cos(t + d) * m, r * .6 * math.sin(t + d) * m) for d, m in ((0, 1.2), (1.7, .7), (3.4, 1.0), (4.9, .5))], (.76, .88, .93), lw=1.4)
    for x, y, L, a in ((640, 468, 74, .22), (722, 484, 92, -.14), (806, 470, 58, .40), (606, 508, 60, -.30), (884, 502, 70, .10)):
        piece(x, y, [(-L / 2, -3.2), (L / 2, -4), (L / 2 - 4, 3.4), (-L / 2 + 3, 3)], (.93, .92, .87), a)
    piece(694, 452, [(-15, -9), (12, -11), (17, 4), (4, 10), (-13, 8)], (.62, .13, .12), .3)                      # the machine's red shell
    piece(858, 448, [(-13, -7), (11, -9), (14, 6), (-10, 9)], (.50, .52, .58), -.4)
    piece(562 + 30, 470, [(-10, -6), (9, -7), (11, 5), (-8, 7)], (.50, .52, .58), .5)
    for x, y in ((760, 512), (668, 498)):                                                                          # a knob, a ring
        c.arc(x, y, 6, 0, 7); c.set_source_rgb(.20, .20, .22); c.fill_preserve(); c.set_source_rgb(.10, .08, .08); c.set_line_width(1.6); c.stroke()
    c.set_line_width(2.2); c.set_source_rgb(.30, .30, .33); c.move_to(826, 520)                                     # a spring
    for i in range(9): c.line_to(830 + i * 4, 514 if i % 2 else 524)
    c.stroke(); sf.flush(); cv2.imwrite(out, buf[..., :3])


def far(k):
    """the burnt hall through the glass: O.far_plane without its veil, soot on its wall, the ride behind the counter."""
    c = k.c; x, y, w, h = S8.G
    c.set_source_rgb(.84, .80, .71); c.rectangle(x, y, w, S8.HZ - y); c.fill()
    c.set_source_rgb(.66, .56, .43); c.rectangle(x, S8.HZ, w, h); c.fill()
    q = np.random.default_rng(4)
    for (sx, sy, r) in ((62, 330, 26), (150, 396, 20), (470, 345, 30), (240, 380, 14)):
        for _ in range(16):
            a = q.random() * 6.28; d = r * (1 + q.random()); c.set_source_rgba(.19, .19, .19, .8); c.arc(sx + d * math.cos(a), sy + d * math.sin(a), 1 + 2 * q.random(), 0, 7); c.fill()
        for i in range(25):
            a = i * .2513; rr = r * (.5 if i % 2 else .75 + .5 * q.random()); (c.move_to if i == 0 else c.line_to)(sx + rr * math.cos(a), sy + rr * math.sin(a))
        c.close_path(); c.set_source_rgba(.19, .19, .19, .85); c.fill()
    ride(k, *RIDE)
    c.set_source_rgba(0.66, 0.71, 0.75, 0.10); c.rectangle(x, y, w, h); c.fill()


RIDE = (374, 541, .60, 1, (-1, 0))                     # mirrored: seen from the other side of the room they go left


def office(pic, seat, cast=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); k = kit.Ctx(c, 0); c.scale(2, 2)
    S8.office_wall(k); x, y, w, h = S8.G
    c.save(); c.rectangle(x, y, w, h); c.clip(); far(k); c.restore()
    keep = O.soft_cords()
    try: S8.glass(k, "tidy8")
    finally: O.pss._cord = keep
    tx, ty, tw = O.TV_OUT; SP.tv(k, tx + 7, ty + 7, tw - 14, pic, hang=True)
    S8.chair(k, *O.CHAIR, "D")
    dh_cast.LOOK_GAIN[0] = 6.5; dh_cast.FATHER_LID[0] = 6.5
    m = O.MARKS["client"] if seat else O.MARKS["father"]; m = (m[0], m[1] + 40)      # seated: his hands under the desk's edge
    S8.seated(k, lambda: dh_cast.father(k, m[0], m[1], .84, face="hard", look=(.7, -1)))
    S8.desk(k); s.flush()
    return np.ndarray((1920, 1080, 4), np.uint8, s.get_data())[..., :3].copy()


if __name__ == "__main__":
    clean, pic = cctv()
    cv2.imwrite(os.path.join(OUT, "blp_ride_wide_v1.png"), clean)
    a, b = office(pic, True), office(pic, False)
    cv2.imwrite(os.path.join(OUT, "blp_dad_cctv_A_v1.png"), a); cv2.imwrite(os.path.join(OUT, "blp_dad_cctv_B_v1.png"), b)
    cv2.imwrite("/tmp/w/ab.png", cv2.resize(np.hstack([a, b]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
