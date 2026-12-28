"""New Year 2027 "Stuck", silent motion v14 (Tomas 10:03-10:05): Don only from his own whole drawings (ny_don_layers). 0:00 round head, 67%; three blows, each flattens it and the number grows: 77%, 86%, 99.9%. Pam takes him by the vest's side and never lets that place go: out, held across like a suitcase, swung back, one shove too many bar, the second wedges him in: 67%, loop.   python3 ny_film_v14.py <dir> [first last step] [1080]"""
import sys, os, math; AV = sys.argv[1:]; sys.argv = ["x"]
import ny_film_v12 as F, ny_don_layers as DL, cairo, cv2, numpy as np, kit
S, V, GA, P, F1 = F.S, F.V, F.GA, F.P, F.F1; ss, back, mix = F.ss, F.back, F.mix; FPS, T = 30, 10.8; NF = round(T * FPS)
G, SC, GX, GY = .92, .88, -6, 40; SS = G * SC; PF, PS = 803, P.PS; O = -.46
HITS = ((1.10, .80, .46), (2.13, .95, .38), (3.14, 1.15, .30)); GRAB, POP, FILL, LIFT, HANG, P1, P2, IN, REL, OUT = 3.96, 4.40, 4.54, 7.94, 8.36, 8.58, 9.02, 9.18, 9.42, 9.52; HOLD = POP + .46; DN = .77
_c = {}
_b = S.room(V.CAM); _q = cairo.Context(_b); _q.scale(2, 2); S.soft(_q, 372, 830 + F.CH, 104, .15); S.chair(kit.Ctx(_q, 0), 520, 802 + F.CH, V.s, 'neutral', -1.50); _b.flush(); BASE = S.arr(_b).copy()
def D(kind, n):
    if (kind, n) not in _c: _c[kind, n] = DL.Don(kind, n)
    return _c[kind, n]
HC = (690., 542.); X_R = 315.6
def rot(a, s=SS): return s * math.cos(a), -s * math.sin(a), s * math.sin(a), s * math.cos(a)
def pin(p, q, a=0., s=SS): m = rot(a, s); return np.float32([[m[0], m[1], q[0] - m[0] * p[0] - m[1] * p[1]], [m[2], m[3], q[1] - m[2] * p[0] - m[3] * p[1]]])
ap = lambda M, p: (M[0][0] * p[0] + M[0][1] * p[1] + M[0][2], M[1][0] * p[0] + M[1][1] * p[1] + M[1][2])
def left(d): return 892 - SC * (d.right + 1 - 661)
def pick(t):
    """which of his drawings, the bar's place on the head"""
    if t >= IN: u = t - IN; return ("R", 7 if u < .10 else (9, 9, 8, 7, 6, 7, 8, 9)[int(math.floor((t - T) * 8.999)) % 8])
    if t < HITS[0][0]: return "R", (9, 9, 8, 7, 6, 7, 8, 9)[int(t * 9 + 1e-6) % 8]
    for i, (a, _, _) in reversed(list(enumerate(HITS))):
        if t >= a: u = t - a; q = int(u * 9); return "H", ((4 if u < .09 else (1, 1, 2, 3, 2)[q % 5]), (6 if u < .09 else (10, 4, 4, 10)[q % 4]), (8 if u < .12 else (7, 6, 5, 6, 7, 8, 9, 8)[int(u * 12) % 8]))[i]
def head_x(t):
    k, n = pick(t); return X_R if k == "R" else left(D(k, n)) / 2 + 1
def bar_x(t):
    for a, _, n in HITS:
        if a - n - .13 <= t < a:
            x0 = head_x(a - n - .14); x1 = head_x(a - .001); return (mix(40, x1, max(0, (t - a + n) / n) ** 1.9) if t >= a - n else mix(x0, 40, ss(t, a - n - .13, a - n - .02))), True
    if t < POP or t >= IN: return head_x(t), False
    if t < FILL: return head_x(POP - .001), False
    x = mix(head_x(POP - .001), 440, back(t, FILL, FILL + .13, 1.4))
    if P1 + .07 <= t < P2: u = t - P1 - .07; x -= 26 * math.exp(-8 * u) * math.cos(16 * u)
    if t >= P2: x = mix(440, X_R, ss(t, P2 + .02, IN))
    return x, False
def shock(t): return (t - IN, 1.) if t >= IN else (next(((t - a, s) for a, s, _ in reversed(HITS) if t >= a), (99, 0)) if t < POP else (99, 0))
SHX, SHY = F.SH[0] - P.PX, F.SH[1] - 850 + PF; R_ = math.hypot(*F.RF); A_ = math.atan2(F.RF[1], F.RF[0])
def reach(fy): dy = max(-R_ * .998, min(R_ * .9, fy - SHY)); return SHX + math.sqrt(R_ * R_ - dy * dy), math.atan2(dy, math.sqrt(R_ * R_ - dy * dy)) - A_
def stuck_M(t):
    k, n = pick(t); d = D(k, n); u, h = shock(t); sw = .10 * h * math.exp(-2.6 * u) * math.sin(10 * u) if u < 3 else 0
    if GRAB + .12 < t < POP: v = (t - GRAB - .12) / (POP - GRAB - .12); sw += .05 * v ** 1.5 + .010 * math.sin(t * 70) * v                       # she pulls: he leans to her and shakes
    p, q = (d.head, HC) if k == "R" else ((661, 750), (GX + G * left(d), GY + G * 722)); M = pin(p, q, sw)
    return d, M
def grip_of(t): d, M = stuck_M(t); g = ap(M, d.grip); return g[0] / 2, g[1] / 2
G0 = grip_of(GRAB + .12); G1 = grip_of(POP - .001); H0 = (236., 500.); GI = tuple(v / 2 for v in ap(pin(D("R", 7).head, HC), D("R", 7).grip))
def fist(t):
    if t < POP: return grip_of(t)
    if t < HOLD: u = (t - POP) / (HOLD - POP); e = 1 - (1 - u) ** 2.2; return mix(G1[0], H0[0], e), mix(G1[1], H0[1], e) + 26 * math.sin(math.pi * min(1, u * 1.25)) * (u < .8)
    if t < LIFT: x = t - HOLD; return H0[0], H0[1] + 5 * math.exp(-5 * x) * math.sin(14 * x) + 5 * ss(t, LIFT - .22, LIFT)
    dn = lambda v: (GI[0], GI[1] + v)
    if t < HANG: u = ss(t, LIFT, HANG); a, b = (H0[0], H0[1] + 5), dn(46); return mix(a[0], b[0], u), mix(a[1], b[1], u)
    if t < P1: return dn(46 + 3 * ss(t, HANG, P1))
    if t < P2: return dn(mix(49, 24, back(t, P1, P1 + .13, 1.7)) + 14 * ss(t, P1 + .2, P2))
    return dn(mix(38, 0, ss(t, P2, IN) ** 1.4)) if t < IN else GI
def angle(t):
    """how far he has tipped over in her hand"""
    if t < HOLD: u = (t - POP) / (HOLD - POP); return math.radians(118) * (u * u * (3 - 2 * u))
    x = t - HOLD; a = math.radians(100 + 18 * math.exp(-1.0 * x) * math.cos(4.4 * x))
    if t < LIFT: return a
    return mix(a, 0, back(t, LIFT, HANG, 1.1))
def held(t):
    n = (18, 19, 20, 21, 20, 19)[int((t - POP) * 6) % 6] if t < LIFT + .1 else (24 if t < P1 + .06 else (5 if t < P1 + .22 else (24 if t < P2 else 7))); d = D("R", n); f = fist(t); return d, pin(d.grip, (2 * f[0], 2 * f[1]), angle(t))
PXG = G0[0] - reach(G0[1])[0]
def pam_x(t):
    if t < GRAB: return mix(-110, PXG, ss(t, 2.72, 3.62))
    f = fist(min(t, IN)); x = f[0] - reach(f[1])[0]
    return x if t < REL else x - (x + 110) * ss(t, OUT, 10.55)
WK = [0.]
for _n in range(NF + 1): WK.append(WK[-1] + abs(pam_x((_n + 1) / FPS) - pam_x(_n / FPS)) / 88)
def word(c, t, x, y, size, *a, **q): F1.word(c, t, x, y, size, *a, **q)
def frame(n):
    t = n / FPS; su, sh = shock(t); rx = 11 * sh * F.spring(su, 9, 24) if su < 1 else 0; img = BASE.copy(); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    x1, running = bar_x(t); done = FILL + DN <= t < IN; px = pam_x(t); seen = -100 < px and t > 2.72; by = PF
    moving = abs(pam_x(t + 1 / FPS) - px) > .5; walk = WK[n] % 2 if moving else None; f = fist(t) if t < REL else GI
    arm = back(t, GRAB, GRAB + .12, 1.2) * (1 - ss(t, REL, REL + .22)); d = reach(f[1])[1] if t >= GRAB else reach(G0[1])[1]
    look = (.7, -.9) if t < GRAB - .26 else ((.75, -1) if t < GRAB - .10 else ((1, -.7) if t < POP + .3 else ((0, .05) if t < LIFT - .24 else ((1, -.75) if t < REL + .06 else ((0, .05) if t < OUT + .1 else (-.8, 0))))))
    def pam(): 
        if seen: S.SP.R.contact(k, px, PF, 58); y = F1.pam(k, px, PF, PS, look, walk); GA.lay(k, "pam", "rest/none", px, y, PS, (.10 * math.sin(math.pi * walk) if walk is not None else 0, 0)); return y
        return PF
    # ---- words, bar
    F.flakes(c, t - O, False); c.save(); c.translate(GX / 2, GY / 2); c.scale(G, G); xm = (V.X0 + V.X1) / 2
    if done: u = t - FILL - DN; z = 1 + .28 * math.exp(-7 * u) * math.cos(15 * u); word(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), 1 + (z - 1) * .3, track_=.02, word=.18)
    c.save(); c.translate(rx, 0)
    if not done: S.text(c, "2027 LOADING", xm, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12)
    V.track(c); F.bar(c, x1)
    if done: word(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, z, (1, .97, .88), 13, track_=.02)
    elif not running:
        lv = sum(t >= a for a, _, _ in HITS); pc, size = ("100%", 100) if FILL + .06 <= t < IN else ((("67%", 78), ("77%", 86), ("86%", 90), ("99.9%", 92))[lv] if t < POP else (("67%", 78) if t >= IN else ("", 0)))
        if pc: xs = xm if pc == "100%" else (V.X0 + 6 + (X_R if lv == 0 or t >= IN else left(D("H", (1, 4, 7)[lv - 1])) / 2)) / 2; word(c, pc, xs, V.TY + V.TH / 2 + size * .345, size, S.INK, 1 + .10 * sh * max(0, F.spring(su, 9, 18)) * (su < 1), (1, .97, .88), 9, track_=.02)
    elif t > 0:
        z = next((t - a for a, _, _ in HITS if a - .13 <= t < a), None)
        if z is not None:
            for y in (200, 232, 268, 304, 338): c.new_path(); c.move_to(x1 + 6, y); c.line_to(min(x1 + 38, 440), y); c.set_line_width(5); c.set_line_cap(1); c.set_source_rgb(1, .97, .88); c.stroke()
    if su < .17 and t < POP + 9: 
        c.save(); c.rectangle(V.X0 + 6, V.TY, 412, V.TH); c.clip(); F.star(c, x1, 262, 46 * (.8 + .4 * sh), (96 + 260 * su) * (.75 + .35 * sh), 9, .3 + su, (1, .97, .88)); F.star(c, x1, 262, 27 * (.8 + .4 * sh), (60 + 160 * su) * (.75 + .35 * sh), 9, .3 + su, (1., .45, .13)); c.restore()
    c.restore(); c.restore()
    # ---- Don
    ph = 2 * math.pi * 19 * t / T; am = 5 + 15 * (sh * math.exp(-2.2 * su) if su < 4 else 0) + 6 * (HITS[2][0] < t < POP)
    if t < POP or t >= IN: d_, M = stuck_M(t); M = M.copy(); M[0, 2] += 2 * rx * G; F.paint(c, d_.draw(M, 18 + am * math.sin(ph), 22 + am * math.sin(ph + 1.9))); by = pam()
    else:
        by = pam(); d_, M = held(t); a = angle(t); lag = math.degrees(angle(max(POP, t - .10))); F.paint(c, d_.draw(M, 9 + 5 * math.sin(4.4 * t), 9 + 5 * math.sin(4.4 * t + 1), bend=.86 * lag * min(1, lag / 50)))
        if t < POP + .20:
            u = (t - POP) / .20
            for q in (-2.7, -2.1, -1.57, -1.0, -.4): r0, r1 = 30 + 46 * u, 48 + 74 * u; c.new_path(); c.move_to(366 + r0 * math.cos(q), 268 + r0 * math.sin(q)); c.line_to(366 + r1 * math.cos(q), 268 + r1 * math.sin(q)); c.set_line_cap(1); c.set_line_width(6 * (1 - u) + 1); c.set_source_rgb(1, .97, .88); c.stroke()
    if seen: g = arm > .06; GA.lay(k, "pam", "none/grip" if g else "none/rest", px, by, PS, (0, S.TURN * arm + d * arm if g else (-.10 * math.sin(math.pi * walk) if walk is not None else 0)))
    tf = t - O
    if 6.05 <= tf:
        z = min(1, (tf - 6.05) / 1.0); lx, ly = px - 24, by - 332
        if z < 1: S.flake(c, lx + 46 * math.sin(7 * z) * (1 - z), mix(-20, ly, z), .28 + 5 * (1 - z), F.COL[2], 1.45, .4 + .6 * abs(math.cos(9 * (1 - z))))
        elif seen: S.flake(c, lx, ly, .28, F.COL[2], 1.45)
    F.flakes(c, tf, True); base.flush(); a = img[..., :3]
    j = 13 * sh * max(0, 1 - su / .34) ** 1.3 + 6 * max(0, 1 - (t - FILL - DN) / .16) * (t >= FILL + DN) * (t < LIFT) + 5 * max(0, 1 - (t - P1 - .05) / .2) * (P1 + .05 <= t < P2)
    if j > .2: a = cv2.warpAffine(a, np.float32([[1, 0, 1.6 * j * math.cos(n * 2.6)], [0, 1, 1.3 * j * math.sin(n * 2.1 + 1)]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    return a if "1080" in AV else cv2.resize(a, (540, 960), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    if AV[0] == "sheet":
        T_ = [cv2.putText(np.ascontiguousarray(cv2.resize(frame(round(float(x) * 30)), (324, 576), interpolation=cv2.INTER_AREA)), x, (6, 20), 0, .6, (0, 0, 255), 2) for x in AV[2].split(",")]; w = int(AV[3]) if len(AV) > 3 else 8; T_ += [T_[0] * 0] * (-len(T_) % w); cv2.imwrite(AV[1], np.vstack([np.hstack(T_[i:i + w]) for i in range(0, len(T_), w)]))
    else:
        a, b, st = map(int, AV[1:4]) if len(AV) > 3 else (0, NF, 1)
        for n in range(a, b, st): cv2.imwrite(os.path.join(AV[0], "%04d.png" % n), frame(n))
