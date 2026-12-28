"""New Year 2027 "Stuck at 99.9%", silent motion v5 on the three approved stills (28 Dec): one locked camera, one Don, 8.4 s, loops.   python3 ny_film_v5.py <dir> [first last step] [1080]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); AV = sys.argv[1:]; sys.argv = ["x", "1", "/dev/null"]
import ny_layers as Y, cairo, cv2, numpy as np, kit
import ny_film_v1 as F1
S, V, GA, P = Y.S, Y.V, Y.GA, Y.P; CH = Y.N.CH; FPS, T = 30, 8.4; NF = round(T * FPS); NAVY = (.137, .20, .33)
ss, snap, back = F1.ss, F1.snap, F1.back; mix = lambda a, b, q: a + (b - a) * q
HITS = ((.55, .55, 14), (1.15, .78, 22), (1.92, 1., 36)); GRAB, POP, CATCH, FILL, SMILE, LOOK, LIFT, IN, REL, OUT = 3.22, 3.66, 3.83, 3.80, 5.80, 6.42, 6.66, 6.92, 7.20, 7.36; X0, HX0, HY0 = 352, 397, 283
SH = (P.PX + GA.SHX["pam"][0] * P.PS, P.PF + GA.SHX["pam"][1] * P.PS); RF = (P.PX + S.FIST[0] - SH[0], P.PF + S.FIST[1] - SH[1])
def fist(d, dx=0, dy=0): ca, sa = math.cos(d), math.sin(d); return SH[0] + dx + RF[0] * ca - RF[1] * sa, SH[1] + dy + RF[0] * sa + RF[1] * ca
stuck = lambda t: t < POP or t >= IN
def last(t): return next(((t - a, s) for a, s, _ in reversed(HITS) if t >= a), (99, 0))
def ring(u, a, k, w): return a * math.exp(-k * u) * math.sin(w * u) if u >= 0 else 0
def squeeze(t):
    u, s = last(t); q = .17 * s * math.exp(-7 * u) * math.cos(15 * u) if u < 1.5 else 0
    if 2.1 < t < POP: q += .035 * ss(t, 2.0, 2.3)
    if t >= IN: q = .15 * math.exp(-6 * (t - IN)) * math.cos(15 * (t - IN))
    return q
def bar_x(t):
    d = 0
    for a, _, b in HITS:
        if a - .34 <= t < a: d = b * (ss(t, a - .34, a - .10) if t < a - .07 else 1 - ((t - a + .07) / .07) ** 2)
    if t < POP or t >= IN: return X0 + 98 * squeeze(t) - d, d
    if t < FILL: return X0, 0
    if t < LIFT + .04: return mix(X0, 440, back(t, FILL, FILL + .13, 1.4)), 0
    return mix(440, 338, ss(t, LIFT + .04, IN - .06)), 0
def kicks():
    """phase of the kick cycle, 6 = one round; lands on Kick 5 when Pam is there and at the seam"""
    v = np.zeros(NF + 1); ph = np.zeros(NF + 1)
    for n in range(NF + 1):
        t = n / FPS; u, s = last(t); v[n] = (4 + 9 * s * math.exp(-2.4 * u) * (u < 9)) * (1 - ss(t, 2.2, 2.8)) if t < POP else (4 + 10 * math.exp(-2.2 * (t - IN)) if t >= IN else 0)
    a = round(POP * FPS); b = round(IN * FPS); one = np.cumsum(v[:a]) / FPS; one -= one[0]; ph[:a] = one * max(1, round(one[-1] / 6)) * 6 / one[-1]; two = np.cumsum(v[b:]) / FPS; two -= two[0]; ph[b:] = two * max(1, round(two[-1] / 6)) * 6 / two[-1]; return ph
KP = kicks()
UP_ = Y.upper(); GY, GX = np.mgrid[300:1090, 440:1080].astype(np.float32)
def upper(q, dx):
    """the head squeezed towards the right wall, the body swinging under the neck"""
    x, y = GX / 2, GY / 2; e = 349 + 98 * q; hd = np.where(x > e, 447 - (447 - x) / (1 - q), x - 98 * q * np.clip((x - 322) / (e - 322), 0, 1)); hd = np.where(x > 447, x, hd); w = np.clip((362 - y) / 22, 0, 1) * np.clip((y - 186) / 12, 0, 1)
    sx = x + (hd - x) * w - dx * np.clip((y - 345) / 180, 0, 2); return cv2.remap(UP_, sx * 2, GY, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def paint(c, a, x=0, y=0): a = np.ascontiguousarray(a); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.identity_matrix(); c.set_source_surface(s, x, y); c.paint(); c.restore()
def bar(c, x1):
    x0, y, h = V.X0 + 6, V.TY + 6, V.TH - 12; w = x1 - x0; c.save(); S.rr(c, x0, y, w, h, 9); c.set_source_rgb(*S.GOLD); c.fill_preserve(); c.clip(); c.set_source_rgb(*S.GOLD_L); c.rectangle(x0, y + 9, w, 14); c.fill(); c.set_source_rgb(*S.GOLD_D); c.rectangle(x0, y + h - 21, w, 21); c.fill()
    c.set_source_rgba(1, 1, 1, .16); c.new_path(); c.move_to(78, y + h); c.line_to(110, y + h); c.line_to(168, y); c.line_to(136, y); c.fill(); c.restore(); S.rr(c, x0, y, w, h, 9); S.ink(c)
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
import ny_work_out_v2 as W
def rig(hx, hy, px, py, th, loll, arm, lk, face=57, sq=1., sy=1.):
    """Don out of the bar: the rig of still 3; lk = swing of the shins"""
    s, R = V.s, V.R; L, c, k = S.layer(); feet = hy - 10 + (664 - 296.7) / 1.3 * s - 3 * s; c.save(); c.translate(px, py); c.rotate(th); c.scale(1 / math.sqrt(sy), sy); c.translate(-px, -py); at = {}
    def body(k_, x_, f_, s_): at["q"] = (x_, f_, s_); GA.don(k_, x_, f_, s_, "none", None, S.FACES, (0, 0))
    S.LEG.front(k, hx, feet, s, "don", "pass", body); hm = hy + 243
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(hx - 160, hy - 200, 320, 190 + R * 1.03); c.fill(); c.rectangle(hx - 160, hm, 320, 300); c.fill(); c.restore()
    c.save(); c.push_group(); l = lambda hx_, kx, ky, ax, ay, tr: W.leg(c, hx + hx_, hm - 14, hx + kx + 14 * lk, hm + ky, hx + ax + 46 * lk, hm + ay, 36, tr + .5 * lk); l(22, 56, 22, 26, 58, .42); l(-20, -14, 34, 2, 65, -.30); c.pop_group_to_source(); c.set_operator(cairo.OPERATOR_DEST_OVER); c.paint(); c.restore()
    c.new_path(); c.move_to(hx - W.HW[0], hm - 1); c.line_to(hx + W.HW[1], hm - 1); c.set_line_cap(0); S.ink(c, 4)
    c.save(); c.translate(hx, hy + R * 1.05); c.rotate(loll); c.scale(sq, 2 - sq); c.translate(-hx, -hy - R * 1.05); keep = S.face; S.face = lambda c_, no, *a, **q: keep(c_, face, *a, **q); W.head(c, hx, hy + 5, R); S.face = keep; c.restore(); GA.lay(k, "don", "rest", *at["q"], arm); c.restore(); L.flush(); return L
BASE = S.room(V.CAM); _c = cairo.Context(BASE); _c.scale(2, 2); _k = kit.Ctx(_c, 0); S.soft(_c, 390, 806 + CH, 104, .17); S.chair(_k, 492, 782 + CH, V.s, "neutral", -1.50); BASE.flush(); BASE = S.arr(BASE).copy()
G = np.random.default_rng(27); COL = F1.COL
FL = [dict(t=FILL + .06 + (G.uniform(0, .35) if i < 64 else G.uniform(.3, 1.05)), x=G.uniform(4, 536), v=G.uniform(322, 390), a=G.uniform(0, 6), w=G.uniform(-4, 4), s=G.uniform(4, 9), z=G.uniform(.8, 1.3), p=G.uniform(0, 6), c=COL[i % 5]) for i in range(100)]
def flakes(c, t, front):
    for i, q in enumerate(FL):
        d = t - q["t"]
        if d < 0 or (i % 7 == 0) != front: continue
        x = q["x"] + q["s"] * math.sin(3 * d + q["p"]); y = -14 + q["v"] * d + (110 * (1 - math.exp(-5 * d)) if i < 64 else 0); z = q["z"] * (1.35 if front else 1)
        if front and 60 < x < 455: x = 455 + (x % 80) if i % 2 else x % 12 - 4
        if y < 985: S.flake(c, x, y, q["a"] + q["w"] * d, q["c"], z, .35 + .65 * abs(math.cos(4 * d + q["p"])))
def frame(n):
    t = n / FPS; img = BASE.copy(); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    hit, hs = last(t); x1, drawn = bar_x(t); done = FILL + .08 <= t < LIFT + .12
    # ---- Pam's place and arm
    go, out = ss(t, 2.12, 2.92), ss(t, OUT, 8.2); px = mix(-110, P.PX, go) - (P.PX + 110) * out; seen = -100 < px and (go > 0); walk = go * 3 if 0 < go < 1 else (out * 3 if 0 < out < 1 else None)
    arm = back(t, GRAB, GRAB + .17, 1.2) * (1 - ss(t, REL, REL + .18)); d = 0.
    if GRAB + .17 < t < POP: u = (t - GRAB - .17) / (POP - GRAB - .17); d = .26 * u ** 1.6 + .02 * math.sin(t * 60) * u
    elif POP <= t < CATCH: d = .26 * (1 - (t - POP) / (CATCH - POP)) - .10 * ss(t, POP, CATCH)
    elif CATCH <= t < LIFT: d = -.10 * math.exp(-9 * (t - CATCH)) + ring(t - CATCH, .55, 5.5, 12) + .20 * ss(t, LIFT - .18, LIFT - .02)
    elif LIFT <= t < IN: u = (t - LIFT) / (IN - LIFT); d = .20 - .44 * ss(u, 0, .55) + .14 * ss(u, .6, 1)
    elif IN <= t < REL: d = -.10 * (1 - ss(t, IN, IN + .10))
    sag = 4 * math.exp(-5 * (t - CATCH)) * math.sin(min(math.pi, 12 * (t - CATCH))) if CATCH <= t < LIFT else 0; fx, fy = fist(d, px - P.PX, sag); turn = S.TURN * arm + d
    look = (.7, -.9) if t < 2.95 else ((.75, -1) if t < 3.10 else ((1, -.7) if t < POP + .25 else ((0, .05) if t < LOOK else ((1, -.4) if t < REL + .06 else ((0, .05) if t < OUT + .1 else (-.8, 0))))))
    def body():
        if seen: S.SP.R.contact(k, px, P.PF, 58); return F1.pam(k, px, P.PF + sag, P.PS, look, walk)
        return P.PF
    def lay_l(by): seen and GA.lay(k, "pam", "rest/none", px, by, P.PS, (.10 * math.sin(math.pi * walk) if walk is not None else 0, 0))
    # ---- words, bar
    flakes(c, t, False); xm = (V.X0 + V.X1) / 2
    if done: u = t - FILL - .08; z = 1 + .28 * math.exp(-7 * u) * math.cos(15 * u); F1.word(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), 1 + (z - 1) * .3, track_=.02, word=.18)
    else: S.text(c, "2027 LOADING", xm, 147, 45, (.122, .165, .267), track_=.015, word=.10)
    V.track(c); bar(c, x1)
    if done: F1.word(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, z, (1, .97, .88), 13, track_=.02)
    elif t < FILL + .08 or t > LIFT + .12: F1.word(c, "99.8%" if drawn > 5 else "99.9%", 139 + (1.3 * math.sin(t * 50) if 2.0 < t < POP else 0) - drawn * .25, V.TY + V.TH / 2 + 25, 71, S.INK, 1 + .10 * hs * math.exp(-7 * hit), (1, .97, .88), 11, track_=.01)
    # ---- Don
    if stuck(t):
        q = squeeze(t); dx = ring(hit, 30 * hs, 2.2, 8.5) * (1 - ss(t, 2.9, 3.2)) + 2.2 * math.sin(2 * math.pi * t / T * 6) * (1 if t < 2.8 or t > IN + .3 else 0) - 7 * ss(t, GRAB + .17, POP) * (t < POP) + (ring(t - IN, 24, 2.6, 8.5) if t >= IN else 0)
        Y.legs(c, KP[n], dx); paint(c, upper(q, dx), 440, 300)
        if drawn < 3:
            g = 1 + 1.6 * hs * math.exp(-9 * hit) + (1.6 * math.exp(-9 * (t - IN)) if t >= IN else 0)
            for x, y, u, v in ((362, 206, 372, 192), (372, 210, 386, 199), (438, 196, 432, 183)): u, v = x + (u - x) * min(g, 1.5), y + (v - y) * min(g, 1.5); c.new_path(); c.move_to(x, y); c.line_to(u, v); c.set_line_cap(1); c.set_line_width(4 * min(g, 1.5)); c.set_source_rgb(1, .97, .88); c.stroke()
        by = body(); lay_l(by)
        if GRAB + .10 < t < REL + .05 and (t < POP or t >= IN): hem(c, fx, fy, ss(t, GRAB + .10, GRAB + .19) if t < POP else 1 - ss(t, REL - .03, REL + .05))
    else:
        by = body(); lay_l(by); tau = t - CATCH
        if t < CATCH:
            u = (t - POP) / (CATCH - POP); e = u * u * (1.6 - .6 * u); hx, hy = mix(HX0 - 4, 394, e), mix(HY0 + 14, 448, e); L = rig(hx, hy, fx, fy, -.05 * u, -.10 * u, (2.75 - .15 * u, -2.35 + .3 * u), -.2 * u, 57, .88 + .12 * u, 1 + .10 * math.sin(math.pi * u))
        elif t < LIFT:
            E = math.exp(-.75 * tau); w = 4.3; th = .23 - .28 * E * math.cos(w * tau); lag = lambda p, a: a * E * math.cos(w * tau - p); fl = max(0, 1 - tau / .30) ** 1.5
            L = rig(394 + fx - 306, 448 + fy - 510, fx, fy, th, .17 - lag(.8, .24) , (-th + .02 - lag(1.0, .20) + 2.6 * max(0, 1 - tau / .10), -th + .02 - lag(1.0, .20) - 2.05 * fl), -lag(1.1, .30), 57 if not SMILE < t < LOOK + .1 else 45, 1, 1 + .05 * math.exp(-9 * tau))
        else:
            u = (t - LIFT) / (IN - LIFT); e = ss(u, 0, .9); th = .23 * (1 - e); L = rig(mix(394, HX0 - 4, e), mix(448, HY0 + 8, e), mix(306, 330, e), 510, th, .17 * (1 - e), (mix(-.23, 2.6, ss(u, .25, .6)), mix(-.23, -2.35, e)), .3 * math.sin(math.pi * u), 57, 1 - .12 * e, 1 + .06 * math.sin(math.pi * u))
        c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
        if CATCH - .03 <= t < LIFT + .06: collar(c, fx, fy, .23 - .28 * math.exp(-.75 * tau) * math.cos(4.3 * tau) if t < LIFT else .23)
        if t < POP + .20:                                                                   # the cork: lines out of the slot
            u = (t - POP) / .20
            for a in (-2.7, -2.1, -1.57, -1.0, -.4): r0, r1 = 30 + 46 * u, 48 + 74 * u; c.new_path(); c.move_to(400 + r0 * math.cos(a), 268 + r0 * math.sin(a)); c.line_to(400 + r1 * math.cos(a), 268 + r1 * math.sin(a)); c.set_line_cap(1); c.set_line_width(6 * (1 - u) + 1); c.set_source_rgb(1, .97, .88); c.stroke()
    if seen: GA.lay(k, "pam", "none/grip" if arm > .06 else "none/rest", px, by, P.PS, (0, turn if arm > .06 else (-.10 * math.sin(math.pi * walk) if walk is not None else 0)))
    # ---- one flake lands on her glasses; she does not blink
    if 4.35 <= t:
        z = min(1, (t - 4.35) / 1.0); lx, ly = px - 24, by - 332
        if z < 1: S.flake(c, lx + 46 * math.sin(7 * z) * (1 - z), mix(-20, ly, z), .28 + 5 * (1 - z), COL[2], 1.45, .4 + .6 * abs(math.cos(9 * (1 - z))))
        elif seen: S.flake(c, lx, ly, .28, COL[2], 1.45)
    flakes(c, t, True); base.flush(); a = img[..., :3]
    j = 4 * hs * max(0, 1 - hit / .13) * (t < POP) + 5 * max(0, 1 - (t - FILL - .08) / .13) * (t >= FILL + .08) + 4 * max(0, 1 - (t - IN) / .13) * (t >= IN)
    if j > .2: a = cv2.warpAffine(a, np.float32([[1, 0, 2 * j * (1 if n % 2 == 0 else -1)], [0, 1, j]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    return a if "1080" in AV else cv2.resize(a, (540, 960), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    a, b, st = map(int, AV[1:4]) if len(AV) > 3 else (0, NF, 1)
    for n in range(a, b, st): cv2.imwrite(os.path.join(AV[0], "%04d.png" % n), frame(n))
