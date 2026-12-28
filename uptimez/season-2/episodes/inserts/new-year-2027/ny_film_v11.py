"""New Year 2027 "Stuck at 99.9%", silent motion v11 (09:47, his pick A: the bar never leaves his head, the blow runs through it as a wave; at the end she shoves him against the FULL bar and 2027 falls back to 99.9%) = v10 (09:25: Pam never changes her grip, and she really puts him back, a boost under his shoe) = v9 = v7 with numbers one can read (09:21: 100% stands 0.7 s, 99.9% 0.5 s after each blow, no running numbers; 09:12, his pick A: the loading starts again from 0 and every time stops on Don's head at 99.9%; the number is always where the bar is) on the three approved stills (28 Dec): one locked camera, one Don, 8.4 s, loops.   python3 ny_film_v11.py <dir> [first last step] [1080]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); AV = sys.argv[1:]; sys.argv = ["x", "1", "/dev/null"]
import ny_layers as Y, cairo, cv2, numpy as np, kit
import ny_film_v1 as F1
S, V, GA, P = Y.S, Y.V, Y.GA, Y.P; CH = Y.N.CH; FPS, T = 30, 10.3; NF = round(T * FPS); NAVY = (.137, .20, .33)
ss, snap, back = F1.ss, F1.snap, F1.back; mix = lambda a, b, q: a + (b - a) * q
HITS = ((.52, .75, 0), (1.12, .90, 0), (1.80, 1.10, 0), (2.70, .85, 0)); STOP = .07; O = 1.30; GRAB, POP, CATCH, FILL, SMILE, LOOK, LIFT, IN, REL, OUT = 3.12, 3.56, 3.73, 3.70, 6.24, 6.86, 7.10, 8.68, 8.90, 9.02; HANG, UNDER, P1, P2 = 7.32, 7.82, 8.04, 8.50; X0, HX0, HY0 = 352, 397, 283
SH = (P.PX + GA.SHX["pam"][0] * P.PS, P.PF + GA.SHX["pam"][1] * P.PS); RF = (P.PX + S.FIST[0] - SH[0], P.PF + S.FIST[1] - SH[1])
def fist(d, dx=0, dy=0): ca, sa = math.cos(d), math.sin(d); return SH[0] + dx + RF[0] * ca - RF[1] * sa, SH[1] + dy + RF[0] * sa + RF[1] * ca
stuck = lambda t: t < POP or t >= IN
def last(t): return next(((t - a, s) for a, s, _ in reversed(HITS) if t >= a), (99, 0))
def ring(u, a, k, w): return a * math.exp(-k * u) * math.sin(w * u) if u >= 0 else 0
def shock(t):
    """seconds since the last blow (the stuffing at IN is one too) and its strength"""
    if t >= IN: return t - IN, 1.05
    return last(t) if t < POP else (99, 0)
def spring(u, k, w): return 1. if 0 <= u < STOP else (math.exp(-k * (u - STOP)) * math.cos(w * (u - STOP)) if u < 3 else 0)        # two frames held at the worst, then it rings
def squeeze(t):
    """the bar never lets go of his head: it gives a little, the head widens after it, then the blow"""
    u, h = shock(t); q = .33 * h * spring(u, 7, 17)
    for a, k, _ in HITS:
        if a - .27 <= t < a: w = -.13 * ss(t, a - .27, a - .08); q = q * (1 - ss(t, a - .27, a - .15)) + (w if t < a - .07 else mix(-.13, .33 * k, (t - a + .07) / .07))
    return q + (.03 * ss(t, 2.95, 3.12) if 2.9 < t < POP else 0)
E0, DN = 40, .77
def wave(t): return next(((t - a + .30) / .30 for a, _, _ in HITS if a - .30 <= t < a), None)
def bar_x(t):
    if t < POP or t >= IN: return X0 + 98 * squeeze(t), 0
    if t < FILL: return X0, 0
    x = mix(X0, 440, back(t, FILL, FILL + .13, 1.4))
    if P1 + .06 <= t < P2: u = t - P1 - .06; x -= 40 * math.exp(-8 * u) * math.cos(16 * u)                          # his head knocks at the full bar: no room
    if t >= P2: x = mix(440, X0, ss(t, P2 + .02, IN))
    return x, 0
def kicks():
    """phase of the kick cycle, 6 = one round; lands on Kick 5 when Pam is there and at the seam"""
    v = np.zeros(NF + 1); ph = np.zeros(NF + 1)
    for n in range(NF + 1):
        t = n / FPS; u, s = last(t); v[n] = (3 + 20 * s * math.exp(-3.2 * u) * (u < 9)) * (1 - ss(t, 2.86, 3.12)) if t < POP else (3 + 20 * shock(t)[1] * math.exp(-3.0 * shock(t)[0]) if t >= IN else 0)
    a = round(POP * FPS); b = round(IN * FPS); one = np.cumsum(v[:a]) / FPS; one -= one[0]; ph[:a] = one * max(1, round(one[-1] / 6)) * 6 / one[-1]; two = np.cumsum(v[b:]) / FPS; two -= two[0]; ph[b:] = two * max(1, round(two[-1] / 6)) * 6 / two[-1]; return ph
KP = kicks()
UP_ = Y.upper(); GY, GX = np.mgrid[300:1090, 440:1080].astype(np.float32)
def upper(q, dx, pop=0.):
    """the head squeezed towards the right wall and up, one eye popping, the body swinging under the neck"""
    x, y = GX / 2, GY / 2; e = 349 + 98 * q; y0 = y
    m = np.clip((x - 367) / 8, 0, 1) * np.clip((449 - x) / 3, 0, 1); y = np.where(y < 350, 350 - (350 - y) / (1 + .42 * max(q, 0) * m), y)
    hd = np.where(x > e, 447 - (447 - x) / (1 - q), x - 98 * q * np.clip((x - 322) / (e - 322), 0, 1)); hd = np.where(x > 447, x, hd); w = np.clip((362 - y0) / 22, 0, 1) * np.clip((y0 - 186) / 12, 0, 1)
    sx = x + (hd - x) * np.where(x > 352, np.clip((362 - y0) / 22, 0, 1), w) - dx * np.clip((y0 - 345) / 180, 0, 2)
    still = (y0 < 189) & (x < 375); sx = np.where(still, x, sx); y = np.where(still, y0, y)                    # his fist on the frame does not stretch
    sx = np.where(~still & (sx < 368) & (y < 188) & (x > 340), -9, sx)
    if pop > .02: f = 1 - .42 * pop * np.clip(1 - np.hypot(sx - 416, y - 291) / 34, 0, 1) ** .6; sx = 416 + (sx - 416) * f; y = 291 + (y - 291) * f
    return cv2.remap(UP_, (sx * 2).astype(np.float32), (y * 2).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def star(c, x, y, r0, r1, n, rot, col): 
    c.new_path()
    for i in range(2 * n): a = rot + math.pi * i / n; r_ = r1 * (1 + .22 * math.sin(i * 2.7)) if i % 2 == 0 else r0; c.line_to(x + r_ * math.cos(a), y + r_ * math.sin(a))
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); S.ink(c, 3)
def paint(c, a, x=0, y=0): a = np.ascontiguousarray(a); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.identity_matrix(); c.set_source_surface(s, x, y); c.paint(); c.restore()
def bar(c, x1):
    if x1 < V.X0 + 26: return
    x0, y, h = V.X0 + 6, V.TY + 6, V.TH - 12; w = x1 - x0; c.save(); S.rr(c, x0, y, w, h, 9); c.set_source_rgb(*S.GOLD); c.fill_preserve(); c.clip(); c.set_source_rgb(*S.GOLD_L); c.rectangle(x0, y + 9, w, 14); c.fill(); c.set_source_rgb(*S.GOLD_D); c.rectangle(x0, y + h - 21, w, 21); c.fill()
    c.set_source_rgba(1, 1, 1, .16); c.new_path(); c.move_to(78, y + h); c.line_to(110, y + h); c.line_to(168, y); c.line_to(136, y); c.fill(); c.restore(); S.rr(c, x0, y, w, h, 9); S.ink(c)
def pulse(c, x1, w):
    """the push running through the bar like a lump through a hose, into his head"""
    x = mix(20, x1 - 14, max(0, min(1, w)) ** 1.25); y0, y1 = V.TY + 6, V.TY + V.TH - 6; h = 15 * math.sin(math.pi * min(1, .25 + .55 * w)); L_ = 46
    c.save(); c.rectangle(V.X0 + 6, 0, x1 - V.X0 - 6, 960); c.clip()
    for y, s_ in ((y0, -1), (y1, 1)): c.new_path(); c.move_to(x - L_, y - s_ * 2); c.curve_to(x - L_ * .5, y, x - L_ * .5, y + s_ * h, x, y + s_ * h); c.curve_to(x + L_ * .5, y + s_ * h, x + L_ * .5, y, x + L_, y - s_ * 2); c.set_source_rgb(*(S.GOLD_L if s_ < 0 else S.GOLD_D)); c.fill_preserve(); S.ink(c)
    c.new_path(); c.move_to(x - L_ * .55, y0); c.curve_to(x - 8, y0 + 40, x - 8, y1 - 40, x - L_ * .55, y1); c.line_to(x + L_ * .30, y1); c.curve_to(x + L_ * .75, y1 - 40, x + L_ * .75, y0 + 40, x + L_ * .30, y0); c.close_path(); c.set_source_rgba(1, .93, .62, .85); c.fill(); c.restore()
def hem(c, fx, fy, m):
    """still 2: the hem of his vest pulled into her fist; m 0..1 how far"""
    fx, fy = mix(334, fx, m), mix(512, fy, m); c.new_path(); c.move_to(328, 428); c.curve_to(324, 460, fx + 4, fy - 34, fx - 12 * m, fy - 16); c.line_to(fx - 14 * m, fy + 12 * m); c.curve_to(fx + 10, fy + 22 * m, 334, 520, 353, 517.5); c.set_source_rgb(*NAVY); c.fill_preserve(); S.ink(c, 3.4)
    c.new_path(); c.move_to(329.5, 424); c.line_to(363, 424); c.line_to(353, 515); c.line_to(323, 511); c.line_to(323, 470); c.close_path(); c.set_source_rgb(*NAVY); c.fill()
    for a, b, u, v in ((fx + 16, fy - 12, 344, 462), (fx + 18, fy - 2, 352, 486), (fx + 18, fy + 7, 350, 504)): c.new_path(); c.move_to(a, b); c.curve_to((a + u) / 2, b - 4, u - 8, v + 8, u, v); c.set_line_cap(1); S.ink(c, 2.2)
def collar(c, fx, fy, th):
    """still 3: the shoulder of the vest tight in her fist, follows the swing"""
    ca, sa = math.cos(th - .23), math.sin(th - .23); R = lambda x, y: (fx + (x - 306) * ca - (y - 510) * sa, fy + (x - 306) * sa + (y - 510) * ca); f = lambda x, y: (fx + x, fy + y)
    A, B, C, D, E, G = R(366, 527), R(370, 530), R(353, 598), R(337, 598), R(338, 570), R(352, 512)
    def top(): c.move_to(*f(-12, 13)); c.line_to(*f(-13, -14)); c.curve_to(*f(-4, -25), *f(14, -21), *f(24, -14)); c.curve_to(*f(40, -2), *G, *A)
    c.new_path(); top(); c.line_to(*B); c.line_to(*C); c.line_to(*D); c.curve_to(*E, *f(24, 30), *f(-12, 13)); c.close_path(); c.set_source_rgb(*NAVY); c.fill(); c.new_path(); top(); S.ink(c, 3.4); c.new_path(); c.move_to(*D); c.curve_to(*E, *f(24, 30), *f(-12, 13)); S.ink(c, 3.4)
    for a, b, u, v, w in ((14, -13, 360, 540, -3), (17, -6, 358, 556, 0), (18, 1, 354, 574, 4), (16, 8, 346, 586, 8)): c.new_path(); c.move_to(*f(a, b)); c.curve_to(*f(a + 16, b + 6 + w), *R(u - 12, v - 18), *R(u, v)); c.set_line_cap(1); S.ink(c, 2.2)
import ny_work_out_v2 as W, ny_boost as Z
def rig(hx, hy, px, py, th, loll, arm, lk, face=57, sq=1., sy=1.):
    """Don out of the bar: the rig of still 3; lk = swing of the shins"""
    s, R = V.s, V.R; L, c, k = S.layer(); feet = hy - 10 + (664 - 296.7) / 1.3 * s - 3 * s; c.save(); c.translate(px, py); c.rotate(th); c.scale(1 / math.sqrt(sy), sy); c.translate(-px, -py); at = {}
    def body(k_, x_, f_, s_): at["q"] = (x_, f_, s_); GA.don(k_, x_, f_, s_, "none", None, S.FACES, (0, 0))
    S.LEG.front(k, hx, feet, s, "don", "pass", body); hm = hy + 243
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(hx - 160, hy - 200, 320, 190 + R * 1.03); c.fill(); c.rectangle(hx - 160, hm, 320, 300); c.fill(); c.restore()
    c.save(); c.push_group(); l = lambda hx_, kx, ky, ax, ay, tr: W.leg(c, hx + hx_, hm - 14, hx + kx + 14 * lk, hm + ky, hx + ax + 46 * lk, hm + ay, 36, tr + .5 * lk); l(22, 56, 22, 26, 58, .42); l(-20, -14, 34, 2, 65, -.30); c.pop_group_to_source(); c.set_operator(cairo.OPERATOR_DEST_OVER); c.paint(); c.restore()
    c.new_path(); c.move_to(hx - W.HW[0], hm - 1); c.line_to(hx + W.HW[1], hm - 1); c.set_line_cap(0); S.ink(c, 4)
    c.save(); c.translate(hx, hy + R * 1.05); c.rotate(loll); c.scale(sq, 2 - sq); c.translate(-hx, -hy - R * 1.05); keep = S.face; S.face = lambda c_, no, *a, **q: keep(c_, face, *a, **q); W.head(c, hx, hy + 5, R); S.face = keep; c.restore(); GA.lay(k, "don", "rest", *at["q"], arm); c.restore(); L.flush(); return L
def rig_up(hx, hy, px, py, th, loll, arm, lk, face=57):
    """rig of the film with the left half of the vest pulled up off him: shirt and belt show there"""
    keep = GA.lay
    def lay(k, who, pose, *a):
        if who == "don" and pose == "rest":
            c = k.c; c.new_path(); c.move_to(hx - 47, hy + 62); c.line_to(hx - 18, hy + 66); c.line_to(hx - 23, hy + 224); c.line_to(hx - 50, hy + 224); c.curve_to(hx - 54, hy + 170, hx - 50, hy + 110, hx - 47, hy + 62); c.close_path()
            c.set_source_rgb(.975, .98, .96); c.fill_preserve(); S.ink(c, 3)
            c.new_path(); c.move_to(hx - 18, hy + 72); c.line_to(hx - 21, hy + 221); c.set_line_width(22); c.set_source_rgb(.975, .98, .96); c.stroke()
            c.new_path(); c.rectangle(hx - 51, hy + 222, 33, 20); c.set_source_rgb(.30, .19, .10); c.fill_preserve(); S.ink(c, 2.4)
            c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.new_path(); c.move_to(hx - 52.5, hy + 100); c.line_to(hx - 90, hy + 100); c.line_to(hx - 90, hy + 246); c.line_to(hx - 52.5, hy + 246); c.close_path(); c.fill(); c.restore()
        return keep(k, who, pose, *a)
    GA.lay = lay
    try: return rig(hx, hy, px, py, th, loll, arm, lk, face)
    finally: GA.lay = keep
def flap(c, fx, fy, th):
    """the hem she took, still in her fist; the front edge of the vest (grey) runs from his neck into it"""
    ca, sa = math.cos(th - .23), math.sin(th - .23); R = lambda x, y: (fx + (x - 306) * ca - (y - 510) * sa, fy + (x - 306) * sa + (y - 510) * ca); f = lambda x, y: (fx + x, fy + y)
    def top(): c.move_to(*f(-12, 13)); c.line_to(*f(-13, -14)); c.curve_to(*f(-2, -26), *f(16, -22), *f(26, -14)); c.curve_to(*f(42, -2), *R(356, 514), *R(369, 530))
    def low(): c.curve_to(*R(352, 566), *R(330, 556), *f(12, 24)); c.line_to(*f(-12, 13))
    c.new_path(); top(); c.line_to(*R(362, 562)); low(); c.close_path(); c.set_source_rgb(*NAVY); c.fill_preserve(); S.ink(c, 3.4)
    c.new_path(); c.move_to(*f(22, -11)); c.curve_to(*f(38, 0), *R(352, 518), *R(364, 533)); c.set_line_width(6); c.set_line_cap(0); c.set_source_rgb(.62, .65, .72); c.stroke()
    for a, b, u, v in ((18, -2, 356, 545), (17, 6, 348, 555)): c.new_path(); c.move_to(*f(a, b)); c.curve_to(*f(a + 14, b + 6), *R(u - 14, v - 14), *R(u, v)); c.set_line_cap(1); S.ink(c, 2.2)
def lift(t):
    """how far under the slot he hangs: two shoves, he slips back a little between them, then the head jumps in"""
    if t < P1: return 50 + 3 * math.exp(-7 * (t - HANG)) * math.sin(22 * (t - HANG)) * 3
    if t < P2: return mix(50, 24, back(t, P1, P1 + .16, 1.7)) + 9 * ss(t, P1 + .22, P2)
    return mix(33, 0, ss(t, P2, IN) ** 1.5)
def shoulder(px, by): return SH[0] + px - P.PX, SH[1] + by - P.PF
def boost_a(t):
    """the angle of the arm with the open palm: comes down, goes under the shoe, pushes"""
    if t < UNDER: return mix(-1.15, .40, ss(t, HANG, UNDER - .06))
    if t < IN: return mix(-.24, .40, (lift(t)) / 50)
    return mix(-.24, 1.05, ss(t, REL - .05, REL + .30))
def cling(c, t, px, by):
    dy = lift(t); f = lambda x, y: (x, y + dy); sx, sy = shoulder(px, by); on = ss(t, UNDER - .22, UNDER); foot = Z.at(sx, sy, boost_a(t)); w = 7 * math.sin(13 * (t - HANG)) * (1 - on)
    def sleeve(a, b, d):
        for e, col in ((3.4, S.INK), (0, (.975, .98, .965))):
            c.new_path(); c.move_to(*a); c.line_to(*b); c.line_to(*d); c.set_line_width(30 + 2 * e); c.set_line_join(1); c.set_line_cap(1); c.set_source_rgb(*col); c.stroke()
    hl, hr = (349, 516 + dy), (409, 520 + dy); a1 = (mix(330 + w, foot[0], on), mix(612 + dy, foot[1], on)); k1 = Z.ik(hl, a1, 62, 58, 1); a2 = (434 - w, 622 + dy); k2 = (446 - w * .5, 566 + dy)
    c.new_path(); c.move_to(hl[0] - 22, hl[1] - 12); c.line_to(hr[0] + 22, hr[1] - 12); c.curve_to(hr[0] + 18, hr[1] + 18, hr[0] - 8, hr[1] + 20, 379, hl[1] + 15); c.curve_to(hl[0] + 8, hl[1] + 20, hl[0] - 18, hl[1] + 18, hl[0] - 22, hl[1] - 12); c.set_source_rgb(*S.INK); c.set_line_width(3.8); c.stroke_preserve(); c.set_source_rgb(.776, .702, .522); c.fill()
    Y.leg(c, hr, k2, a2); Y.leg(c, hl, k1, a1, 0.); c.new_path(); c.rectangle(hl[0] - 18, hl[1] - 12, hr[0] - hl[0] + 36, 22); c.set_source_rgb(.776, .702, .522); c.fill()
    A, D = (340, 356 + dy), (324, 190); sleeve(A, Z.ik(A, D, 112, 106, -1), D); A, D = (455, 362 + dy), (472, 274); sleeve(A, Z.ik(A, D, 68, 66, 1), D)
    paint(c, Z.body(dy), 0, 300); paint(c, HANDS, 0, 300)
def boost_arm(c, t, px, by): Z.palm(c, *shoulder(px, by), boost_a(t), UNDER - .02 <= t < IN)
_h = UP_[300:600].copy(); _m = np.zeros(_h.shape[:2], np.uint8)
for q in ([(305, 150), (366, 150), (366, 176), (336, 190), (309, 184)], [(448, 234), (478, 234), (482, 268), (466, 284), (452, 272)]): cv2.fillPoly(_m, [np.int32([[x * 2, y * 2 - 300] for x, y in q])], 255)
HANDS = np.ascontiguousarray((_h * (_m[..., None] / 255.)).astype(np.uint8))
BASE = S.room(V.CAM); _c = cairo.Context(BASE); _c.scale(2, 2); _k = kit.Ctx(_c, 0); S.soft(_c, 390, 806 + CH, 104, .17); S.chair(_k, 492, 782 + CH, V.s, "neutral", -1.50); BASE.flush(); BASE = S.arr(BASE).copy()
G = np.random.default_rng(27); COL = F1.COL
FL = [dict(t=FILL + DN - .02 + (G.uniform(0, .35) if i < 64 else G.uniform(.3, 1.05)), x=G.uniform(4, 536), v=G.uniform(322, 390), a=G.uniform(0, 6), w=G.uniform(-4, 4), s=G.uniform(4, 9), z=G.uniform(.8, 1.3), p=G.uniform(0, 6), c=COL[i % 5]) for i in range(100)]
def flakes(c, t, front):
    for i, q in enumerate(FL):
        d = t - q["t"]
        if d < 0 or (i % 7 == 0) != front: continue
        x = q["x"] + q["s"] * math.sin(3 * d + q["p"]); y = -14 + q["v"] * d + (110 * (1 - math.exp(-5 * d)) if i < 64 else 0); z = q["z"] * (1.35 if front else 1)
        if front and 60 < x < 455: x = 455 + (x % 80) if i % 2 else x % 12 - 4
        if y < 985: S.flake(c, x, y, q["a"] + q["w"] * d, q["c"], z, .35 + .65 * abs(math.cos(4 * d + q["p"])))
def frame(n):
    t = n / FPS; su, sh = shock(t); rx = 11 * sh * spring(su, 9, 24) if su < 1 else 0; img = BASE.copy(); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    hit, hs = last(t); x1, drawn = bar_x(t); done = FILL + DN <= t < IN
    # ---- Pam's place and arm
    go, out = ss(t, 1.94, 2.74), ss(t, OUT, 10.05); px = mix(-110, P.PX, go) - (P.PX + 110) * out; seen = -100 < px and (go > 0); walk = go * 3 if 0 < go < 1 else (out * 3 if 0 < out < 1 else None)
    arm = back(t, GRAB, GRAB + .17, 1.2) ; d = 0.
    if GRAB + .17 < t < POP: u = (t - GRAB - .17) / (POP - GRAB - .17); d = .26 * u ** 1.6 + .02 * math.sin(t * 60) * u
    elif POP <= t < CATCH: d = .26 * (1 - (t - POP) / (CATCH - POP)) - .10 * ss(t, POP, CATCH)
    elif CATCH <= t < LIFT: d = -.10 * math.exp(-9 * (t - CATCH)) + ring(t - CATCH, .55, 5.5, 12) + .20 * ss(t, LIFT - .18, LIFT - .02)
    elif LIFT <= t: d = .20 - .85 * ss(t, LIFT, HANG - .04)
    sag = 4 * math.exp(-5 * (t - CATCH)) * math.sin(min(math.pi, 12 * (t - CATCH))) if CATCH <= t < LIFT else 0; fx, fy = fist(d, px - P.PX, sag); turn = S.TURN * arm + d
    look = (.7, -.9) if t < 2.86 else ((.75, -1) if t < 3.02 else ((1, -.7) if t < POP + .25 else ((0, .05) if t < LOOK else ((1, -.75) if t < REL + .06 else ((0, .05) if t < OUT + .1 else (-.8, 0))))))
    def body():
        if seen: S.SP.R.contact(k, px, P.PF, 58); return F1.pam(k, px, P.PF + sag, P.PS, look, walk)
        return P.PF
    def lay_l(by): seen and GA.lay(k, "pam", "rest/none", px, by, P.PS, (.10 * math.sin(math.pi * walk) if walk is not None else 0, 0))
    # ---- words, bar
    flakes(c, t, False); xm = (V.X0 + V.X1) / 2
    if done: u = t - FILL - DN; z = 1 + .28 * math.exp(-7 * u) * math.cos(15 * u); F1.word(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), 1 + (z - 1) * .3, track_=.02, word=.18)
    c.save(); c.translate(rx, 0)
    if not done: S.text(c, "2027 LOADING", xm, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12)
    V.track(c); bar(c, x1); w = wave(t); w is not None and pulse(c, x1, w)
    if done: F1.word(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, z, (1, .97, .88), 13, track_=.02)
    else:
        pc = "100%" if FILL + .06 <= t < IN else ("99.9%" if drawn < 1 else ""); full = pc == "100%"; pc and F1.word(c, pc, xm if full else 141, V.TY + V.TH / 2 + (35 if full else 20), 100 if full else 56, S.INK, 1 + .07 * sh * max(0, spring(su, 9, 18)) * (su < 1), (1, .97, .88), 9, track_=.055)
    if su < .17 and drawn < 1: c.save(); c.rectangle(236, V.TY, 300, V.TH); c.clip(); star(c, 346, 272, 46 * (.8 + .4 * sh), (96 + 260 * su) * (.75 + .35 * sh), 9, .3 + su, (1, .97, .88)); star(c, 346, 272, 27 * (.8 + .4 * sh), (60 + 160 * su) * (.75 + .35 * sh), 9, .3 + su, (.98, .45, .16)); c.restore()
    c.restore()
    # ---- Don
    if stuck(t):
        q = squeeze(t); dx = 64 * sh * math.exp(-2.3 * su) * math.sin(9.5 * su) * (su < 4) * (1 - ss(t, 2.9, 3.16) * (t < POP)) - 7 * ss(t, GRAB + .17, POP) * (t < POP) - 8 * min(1, max(0, drawn) / 150)
        c.save(); c.translate(rx, 0); Y.legs(c, KP[n], dx); c.restore(); paint(c, upper(q, dx, max(0, sh * spring(su, 5, 9)) if su < 1 else 0), 440 + 2 * rx, 300)
        if drawn < 3 and su > .2:
            g = 1
            for x, y, u, v in ((362, 206, 372, 192), (372, 210, 386, 199), (438, 196, 432, 183)): u, v = x + (u - x) * min(g, 1.5), y + (v - y) * min(g, 1.5); c.new_path(); c.move_to(x, y); c.line_to(u, v); c.set_line_cap(1); c.set_line_width(4 * min(g, 1.5)); c.set_source_rgb(1, .97, .88); c.stroke()
        by = body(); lay_l(by)
        if GRAB + .10 < t < POP: hem(c, fx, fy, ss(t, GRAB + .10, GRAB + .19))
    else:
        by = body(); lay_l(by); tau = t - CATCH
        if t < CATCH:
            u = (t - POP) / (CATCH - POP); e = u * u * (1.6 - .6 * u); hx, hy = mix(HX0 - 4, 394, e), mix(HY0 + 14, 448, e); L = (rig_up if u > .4 else rig)(hx, hy, fx, fy, -.05 * u, -.10 * u, (2.75 - .15 * u, -2.35 + .3 * u), -.2 * u, 57)
        elif t < LIFT:
            E = math.exp(-.75 * tau); w = 4.3; th = .23 - .28 * E * math.cos(w * tau); lag = lambda p, a: a * E * math.cos(w * tau - p); fl = max(0, 1 - tau / .30) ** 1.5
            L = rig_up(394 + fx - 306, 448 + fy - 510, fx, fy, th, .17 - lag(.8, .24) , (-th + .02 - lag(1.0, .20) + 2.6 * max(0, 1 - tau / .034), -th + .02 - lag(1.0, .20) - 2.05 * fl), -lag(1.1, .30), 57 if not SMILE < t < LOOK + .1 else 45)
        elif t < HANG:                                                                      # she heaves him up and lets go, his hands go for the frame
            u = (t - LIFT) / (HANG - LIFT); e = u * u * (3 - 2 * u); hy = mix(448, 338, e); L = (rig_up if u < .35 else rig)(mix(394, HX0 - 2, e), hy, mix(fx, 340, e), mix(fy, 480, e), .23 * (1 - e), .17 * (1 - e), (mix(-.23, 2.85, ss(u, .15, .5)), mix(-.23, -2.5, e)), .25 * math.sin(math.pi * u), 57)
        else: L = None
        if L: c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
        else: cling(c, t, px, by)
        if L and t >= LIFT + .03: by = body(); lay_l(by)                                      # his flying arm goes behind her head
        if POP + .07 <= t < LIFT + .08: flap(c, fx, fy, -.05 * (t - POP) / (CATCH - POP) if t < CATCH else (.23 - .28 * math.exp(-.75 * tau) * math.cos(4.3 * tau) if t < LIFT else .23))
        elif POP <= t < POP + .07: c.new_path(); c.move_to(fx - 12, fy + 12); c.line_to(fx - 12, fy - 16); c.line_to(hx - 52, hy + 190); c.line_to(hx - 40, hy + 242); c.close_path(); c.set_source_rgb(*NAVY); c.fill_preserve(); S.ink(c, 3.4)
        if t < POP + .20:                                                                   # the cork: lines out of the slot
            u = (t - POP) / .20
            for a in (-2.7, -2.1, -1.57, -1.0, -.4): r0, r1 = 30 + 46 * u, 48 + 74 * u; c.new_path(); c.move_to(400 + r0 * math.cos(a), 268 + r0 * math.sin(a)); c.line_to(400 + r1 * math.cos(a), 268 + r1 * math.sin(a)); c.set_line_cap(1); c.set_line_width(6 * (1 - u) + 1); c.set_source_rgb(1, .97, .88); c.stroke()
    if seen and HANG <= t < REL + .30: boost_arm(c, t, px, by)
    elif seen: GA.lay(k, "pam", "none/grip" if arm > .06 and t < HANG else "none/rest", px, by, P.PS, (0, turn if arm > .06 and t < HANG else (-.10 * math.sin(math.pi * walk) if walk is not None else 0)))
    # ---- one flake lands on her glasses; she does not blink
    if 4.75 <= t:
        z = min(1, (t - 4.75) / 1.0); lx, ly = px - 24, by - 332
        if z < 1: S.flake(c, lx + 46 * math.sin(7 * z) * (1 - z), mix(-20, ly, z), .28 + 5 * (1 - z), COL[2], 1.45, .4 + .6 * abs(math.cos(9 * (1 - z))))
        elif seen: S.flake(c, lx, ly, .28, COL[2], 1.45)
    flakes(c, t, True); base.flush(); a = img[..., :3]
    j = 13 * sh * max(0, 1 - su / .34) ** 1.3 + 6 * max(0, 1 - (t - FILL - DN) / .16) * (t >= FILL + DN) * (t < LIFT) + 5 * max(0, 1 - (t - P1 - .05) / .2) * (P1 + .05 <= t < P2)
    if j > .2: a = cv2.warpAffine(a, np.float32([[1, 0, 1.6 * j * math.cos(n * 2.6)], [0, 1, 1.3 * j * math.sin(n * 2.1 + 1)]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    return a if "1080" in AV else cv2.resize(a, (540, 960), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    a, b, st = map(int, AV[1:4]) if len(AV) > 3 else (0, NF, 1)
    for n in range(a, b, st): cv2.imwrite(os.path.join(AV[0], "%04d.png" % n), frame(n))
