"""New Year 2027 "Stuck", silent motion v14 (Tomas 10:03-10:05): Don only from his own whole drawings (ny_don_layers). 0:00 round head, 67%; three blows, each flattens it and the number grows: 77%, 86%, 99.9%. Pam takes him by the vest's side and never lets that place go: out, held across like a suitcase, swung back, one shove too many bar, the second wedges him in: 67%, loop.   python3 ny_film_v14.py <dir> [first last step] [1080]"""
import sys, os, math; AV = sys.argv[1:]; sys.argv = ["x"]
import ny_film_v12 as F, ny_don_layers as DL, cairo, cv2, numpy as np, kit
S, V, GA, P, F1 = F.S, F.V, F.GA, F.P, F.F1; ss, back, mix = F.ss, F.back, F.mix; FPS, T = 30, 8.5; NF = round(T * FPS)
G, SC, GX, GY = .92, .88, -6, 40; SS = G * SC; NECK = GY + G * 722; PF, PS = float(os.environ.get('PF', 822)), P.PS
HITS = ((0.50, .80), (1.20, .95), (1.90, 1.15)); GRAB, POP, FILL, LIFT, P1, P2, IN, REL, OUT = 3.10, 3.60, 3.64, 6.10, 6.95, 7.25, 7.35, 7.47, 7.55; DN = .76; O = FILL - 5.00; SHK = .40; S1 = POP + SHK; PUFF, SET = S1 + .10, S1 + .28; LOOKD, LOOKS = 5.70, 5.92; DENT = 50.; HOLD_F = (404., 466.)
import os as _o; CY, CHX, CHF = float(_o.environ.get('CY', 12.5)), float(_o.environ.get('CHX', 404)), float(_o.environ.get('CHF', 735.5))
_c = {}
CAM = (309, 318 - CY, 1.98)
# the whole scene 10 % smaller and centred between the frame's edges and the apps' dead zones (Tomas 12:05, A1): unit u goes to SK * (u - KA) + KB
SK, KA, KB = .90, (15., 145.), (33.75, 160.); ZF, ZM = (270., 300.), .03
SKIRT = 647.5; PADX, PADY = 160, 260                                                       # the room itself stays at its own size (nothing new comes into view): only moved so the skirting is where the smaller scene's floor is
_b = S.room((CAM[0], CAM[1] + (SKIRT - (SK * (SKIRT - KA[1]) + KB[1])) / CAM[2], CAM[2])); _q = cairo.Context(_b); _q.scale(2, 2); _q.translate(*KB); _q.scale(SK, SK); _q.translate(-KA[0], -KA[1]); S.soft(_q, CHX - 100, CHF + 22, 96, .15); S.chair(kit.Ctx(_q, 0), CHX, CHF, V.s, 'neutral', -1.50); _b.flush(); BASE = S.arr(_b).copy()
def D(kind, n):
    if (kind, n) not in _c: _c[kind, n] = DL.Don(kind, n)
    return _c[kind, n]
HC = (690., 542.)
def rot(a, s=SS): return s * math.cos(a), -s * math.sin(a), s * math.sin(a), s * math.cos(a)
def pin(p, q, a=0., s=SS): m = rot(a, s); return np.float32([[m[0], m[1], q[0] - m[0] * p[0] - m[1] * p[1]], [m[2], m[3], q[1] - m[2] * p[0] - m[3] * p[1]]])
ap = lambda M, p: (M[0][0] * p[0] + M[0][1] * p[1] + M[0][2], M[1][0] * p[0] + M[1][1] * p[1] + M[1][2])
def left(d): return 892 - SC * (d.right + 1 - d.lx)
CYC = (9, 9, 8, 7, 6, 7, 8, 9); WU, RET = .25, 12.
def pick(t):
    """which of his drawings. Round before the first blow and after she has put him back. Each blow: a deeper one for two frames, then that level's own; before the next blow the bar lets go a little and he hopes (R10; his least pressed H1; H11 where the head springs back). The third level is his own drawing with the head pressed thin (T)."""
    if t >= IN: return "R", 7 if t - IN < .10 else CYC[int(math.floor((t - T) * 9 + 1e-6)) % 8]
    if t < HITS[0][0]: return "R", 10 if t >= HITS[0][0] - WU else CYC[int(t * 9 + 1e-6) % 8]
    i = sum(t >= a for a, _ in HITS) - 1; u = t - HITS[i][0]; w = i < 2 and t >= HITS[i + 1][0] - WU
    if i == 0: return "H", 3 if u < .07 else (1 if w else (2, 1, 1, 2)[int(u * 6) % 4])
    if i == 1: return "H", 5 if u < .07 else (11 if w else (4, 10, 10, 4)[int(u * 6) % 4])
    return "T", 6 if u < .07 else (7, 6, 7, 8)[int(u * 8) % 4]
def xr(d): return (HC[0] - SS * d.hw - GX) / (2 * G) + 1.5
def head_x(t):
    k, n = pick(t); return xr(D(k, n)) if k == "R" else left(D(k, n)) / 2 + 1
def windup(t):
    """the bar leaning back before blows 1 and 2 (units); before blow 3 the head itself springs back and the bar stays on it"""
    return next((RET * ss(t, a - WU, a - .09) for a, _ in HITS[:2] if a - WU <= t < a), 0.)
X_R = xr(D("R", 9))
def bar_x(t):
    """the bar on his head; before a blow it lets go a little, then comes down further on; full once he is out; she pushes it back with his head"""
    if t < POP or t >= IN: return head_x(t) - windup(t), False
    if t < FILL: return head_x(POP - .001), False
    if t >= LIFT: return gate(t), False
    return mix(head_x(POP - .001), 440, back(t, FILL, FILL + .13, 1.4)), False
def shock(t): return (t - IN, 1.) if t >= IN else (next(((t - a, s) for a, s in reversed(HITS) if t >= a), (99, 0)) if t < POP else (99, 0))
SHX, SHY = F.SH[0] - P.PX, F.SH[1] - 850 + PF; R_ = math.hypot(*F.RF); A_ = math.atan2(F.RF[1], F.RF[0])
def reach(fy): dy = max(-R_ * .998, min(R_ * .9, fy - SHY)); return SHX + math.sqrt(R_ * R_ - dy * dy), math.atan2(dy, math.sqrt(R_ * R_ - dy * dy)) - A_
def sway(t):
    """how far his body swings under the head (radians at the neck); the head itself stays in the bar"""
    u, h = shock(t); sw = .10 * h * math.exp(-2.6 * u) * math.sin(10 * u) if u < 3 else 0
    if GRAB + .12 < t < POP: v = (t - GRAB - .12) / (POP - GRAB - .12); sw += .05 * v ** 1.5 + .010 * math.sin(t * 70) * v
    return sw
def stuck_M(t):
    k, n = pick(t); d = D(k, n)
    if k == "R": return d, pin(d.head, HC, sway(t))
    return d, pin((d.lx, 750), (GX + G * left(d), GY + G * 722), 0.)
YS, XS = np.mgrid[0:1920, 0:1080].astype(np.float32)
def swing(lay, sw):
    """the body below the neck swung aside, the head untouched (his own drawing, sheared)"""
    if abs(sw) < .002: return lay
    return cv2.remap(lay, XS + math.tan(sw) * np.clip(YS - NECK - 10, 0, None), YS, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def pull(t):
    """how far she has stretched him (0 .. .2) before the head lets go"""
    if not GRAB + .12 < t < POP: return 0.
    v = (t - GRAB - .12) / (POP - GRAB - .12); return .20 * v ** 1.3 + .012 * math.sin(t * 60) * v
def axis(M): return ap(M, (765, 900))[0]
def stretch(lay, e, cx):
    """his own drawing pulled longer and thinner below the neck, like rubber; the head stays where it is"""
    if e < .003: return lay
    return cv2.remap(lay, cx + (XS - cx) * math.sqrt(1 + e), np.where(YS > NECK + 10, NECK + 10 + (YS - NECK - 10) / (1 + e), YS), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def grip_at(t):
    d, M = stuck_M(t); g = ap(M, d.grip); k = pick(t)[0]
    if k == "R": return g[0] / 2, g[1] / 2
    x = g[0] - math.tan(sway(t)) * max(0, g[1] - NECK - 10); e = pull(t); cx = axis(M)
    return (cx + (x - cx) / math.sqrt(1 + e)) / 2, (NECK + 10 + (g[1] - NECK - 10) * (1 + e)) / 2
# ---- after the pop (Tomas 10:57, pick A; audit 11:14): one grip, the front of his vest. The head comes out flat, she shakes him twice, it springs back, she holds him up beside the screen, she shoves him back: no room, a pause, then in
G0 = grip_at(GRAB + .12); G1 = grip_at(POP - .001); PXG = G0[0] - reach(G0[1])[0]; LB = -.17; PXH = HOLD_F[0] - reach(HOLD_F[1])[0]; WX = GX + G * 2 * 440; YE = GY + G * 2 * (V.TY + V.TH - 6); RH = D("R", 5).hw * SS
OX = 150; OXM = np.float32([[0, 0, OX], [0, 0, 0]])                                         # his drawing's canvas is the old frame: held out to the right he is drawn 150 px to the left and laid back, so nothing is cut
def fk(px, y0, lean):
    """her fist from her feet, her arm and her lean (the whole rig turns about the feet)"""
    rx_, d = reach(y0); ux, uy = rx_, y0 - PF; c, s_ = math.cos(lean), math.sin(lean); return (px + ux * c - uy * s_, PF + ux * s_ + uy * c), d
def ik(f, lean):
    """where she stands and how her arm is for the fist to be on f"""
    px, d = f[0] - 100, 0.
    for _ in range(10): c, s_ = math.cos(-lean), math.sin(-lean); ux, uy = f[0] - px, f[1] - PF; f0 = (px + ux * c - uy * s_, PF + ux * s_ + uy * c); rx_, d = reach(f0[1]); px = f0[0] - rx_
    return px, d
def unrot(f, px, lean): c, s_ = math.cos(-lean), math.sin(-lean); return px + (f[0] - px) * c - (f[1] - PF) * s_, PF + (f[0] - px) * s_ + (f[1] - PF) * c
PX1 = ik(G1, LB)[0]; Y1 = unrot(G1, PX1, LB)[1]
def shake_y(t):
    u = min(1., (t - POP) / SHK); m = mix(Y1, 495., ss(u, 0, .3))
    if u < 1: return m - 28 * math.sin(4 * math.pi * u)
    return mix(495., HOLD_F[1], back(t, S1, SET, 1.2)) + (1.5 * math.sin(2.3 * t) if t > SET else 0)
def vyn(t): return max(-1., min(1., (shake_y(t + .017) - shake_y(t - .017)) / .034 / 520.))
def phaseA(t):
    """from the pop to the moment she turns to the gap"""
    u = min(1., (t - POP) / SHK); px = mix(PX1, PXH, ss(t, POP + .05, S1)); y0 = shake_y(t); v = vyn(t) if u < 1 else 0.; lean = .05 * v + LB * (1 - ss(u, 0, .45)); f, d = fk(px, y0, lean)
    if u < 1: n = 10 if u < .12 else (7 if v < 0 else 8); q = .42 + .43 * u ** 1.2; sy = 1 + .16 * v; deg = 7 * math.sin(4 * math.pi * u - .9); dl, dr, bend = 14 + 30 * max(0, v), 16 + 30 * max(0, v), -12 * v
    else:
        if t < PUFF: q = sy = mix(.85, 1.30, back(t, S1, PUFF, 1.4))
        elif t < SET: e = (t - PUFF) / (SET - PUFF); q = sy = 1 + .30 * math.exp(-4.5 * e) * math.cos(7.5 * e) * (1 - e)
        else: q = sy = 1.
        n = 10 if t < SET + .25 or LOOKD <= t < LOOKS or (t - SET) % 1.7 < .13 else (8 if t >= LOOKS else 9); deg = 1.8 * math.sin(2.1 * t); dl, dr, bend = LEGS[0] + 6 * math.sin(5.2 * t), LEGS[1] + 6 * math.sin(5.2 * t + 2.1), 0.
    dd = D("R", n); M_ = pin(dd.grip, (2 * f[0], 2 * f[1]), math.radians(deg)); return dict(px=px, lean=lean, d=d, f=f, hc=ap(M_, dd.head), lay=lambda: dd.draw(M_ - OXM, dl, dr, bend=bend, q=dd.flat(q, sy)))
LEGS = (-30., -22.)
HC0 = phaseA(LIFT - .001)["hc"]; YC = YE + 34; HIT = 6.50; FLAT = .13; _d5 = D("R", 5); NK = (_d5.neck - _d5.head[1]) * SS; HH = NK + 1.08 * RH; BX = WX - .55 * RH
def head_y(t):
    """his head's middle (as drawn, before it goes flat): down, up at the screen's edge and into it, back off; then in"""
    top = YC + HH - NK                                                                    # where the middle is when the crown just touches the edge
    if t < HIT: u = (t - LIFT) / (HIT - LIFT); return mix(HC0[1], top + 150, ss(u, 0, .6)) if u < .6 else mix(top + 150, top, ((u - .6) / .4) ** 1.6)
    if t < P2: e = max(0., t - HIT - FLAT); return top - .42 * HH * math.exp(-e / .035) * (e < .05) + (26 - 26 * math.exp(-e / .05) + 5 * math.exp(-5 * e) * math.sin(30 * e)) - .42 * HH * 0
    return mix(head_y(P2 - .001), HC[1], ((t - P2) / (IN - P2)) ** .7)
def gate(t):
    """the bar's end: full until she rams him in (bar units)"""
    return 440. if t < P2 else mix(440, X_R, ((t - P2) / (IN - P2)) ** .5)
def phaseB(t):
    """she lowers him, shoves him up at the bar's end: no room, his head goes flat on the screen's edge and bounces off; a beat; then in"""
    u = (t - LIFT) / (HIT - LIFT); e = max(0., (t - P2) / (IN - P2)); hy = head_y(t); lean = mix(0., .10, ss(u, .5, 1.)) if t < P2 else mix(.10, .17, e)
    if t < P2:
        hx = mix(HC0[0], BX, ss(u, 0, .7)); n = (8 if u < .3 else 6) if t < HIT else (5 if t < HIT + FLAT + .10 else (6 if t < HIT + .45 else 9)); dd = D("R", n)
        if t < HIT: sy = 1.
        else: x = t - HIT - FLAT; sy = (.58 + .04 * math.sin(60 * t) if x < 0 else (1 - .42 * math.exp(-x / .04) * math.cos(x / .04 * .9) if x < .16 else 1 + .06 * math.exp(-9 * (x - .16)) * math.sin(34 * (x - .16))))
        hy = YC + HH * sy - NK + (0 if t < HIT else max(0., hy - (YC + HH - NK))) if t >= HIT and sy < 1 else hy; q = dd.flat(sy ** -.75, sy) if abs(sy - 1) > .011 else 1.
        k_ = 27 * t; dl, dr = (-10, 14) if t < HIT else (18 * math.sin(k_) * math.exp(-6 * (t - HIT)) - 6, 18 * math.sin(k_ + 2.4) * math.exp(-6 * (t - HIT)) + 12)
    else:
        gap = WX - (GX + G * 2 * gate(t)); hx = mix(BX, WX - gap / 2, min(1., e * 3)); dd = D("R", 5 if e < .5 else 7); q = dd.flat(max(.34, min(1., gap / (2 * dd.hw * SS)))); dl, dr = 30, 34
    T_ = pin(dd.head, (hx, hy), 0.); g = ap(T_, dd.grip); f = (g[0] / 2, g[1] / 2); px, d = ik(f, lean)
    return dict(px=px, lean=lean, d=d, f=f, hc=(hx, hy), lay=lambda: dd.draw(T_ - OXM, dl, dr, q=q))
_PR = ik(grip_at(REL - .001), 0.)[0]
def pam_at(t):
    """her feet, lean, arm angle, how much the arm is up, the fist; and Don's state when she holds him"""
    if t < GRAB: return dict(px=mix(-110, PXG, ss(t, 2.30, 3.00)), lean=0., d=reach(G0[1])[1], f=G0)
    if t < POP: f = grip_at(t); lean = LB * ss(t, GRAB + .14, POP - .04); px, d = ik(f, lean); return dict(px=px, lean=lean, d=d, f=f)
    if t < LIFT: return phaseA(t)
    if t < IN: return phaseB(t)
    if t < REL: f = grip_at(t); lean = mix(.17, 0., ss(t, IN, REL)); px, d = ik(f, lean); return dict(px=px, lean=lean, d=d, f=f)
    return dict(px=_PR - (_PR + 110) * ss(t, OUT, 8.38), lean=0., d=0., f=None)
WK = [0.]; _px = [pam_at(n_ / FPS)["px"] for n_ in range(NF + 2)]
for _n in range(NF + 1): WK.append(WK[-1] + abs(_px[_n + 1] - _px[_n]) / 88)
def word(c, t, x, y, size, *a, **q): F1.word(c, t, x, y, size, *a, **q)
_R = np.random.RandomState(27); NB = 130; BA = _R.uniform(-math.pi * 1.08, math.pi * .08, NB); BV = _R.uniform(260, 760, NB); BS = _R.uniform(.20, .34, NB); BP = _R.uniform(0, 6.28, (NB, 2)); BO = _R.uniform(-1, 1, (NB, 2))
def burst(c, t):
    """the shot of confetti out of the screen when 2027 comes up"""
    x = t - FILL - DN
    if not 0 <= x < 3.6: return
    for i in range(NB):
        k_ = (1 - math.exp(-2.6 * x)) / 2.6; px_ = 212 + 150 * BO[i, 0] + BV[i] * math.cos(BA[i]) * k_ + 14 * math.sin(3 * x + BP[i, 0]); py_ = 268 + 60 * BO[i, 1] + BV[i] * math.sin(BA[i]) * k_ + 95 * x + 62 * x * x
        if -20 < py_ < 980: S.flake(c, px_, py_, BP[i, 1] + 5 * x, F.COL[i % len(F.COL)], 2.6 * BS[i] + .35, .35 + .65 * abs(math.cos(6 * x + BP[i, 0])))
FGA = [None]
def zoom(t):
    """the camera creeps in over the three blows and springs back out at the pop"""
    return 1 + ZM * (ss(t, 0, GRAB) if t < POP else 1 - back(t, POP, POP + .14, 1.6) if t < POP + .14 else 0)
def frame(n):
    t = n / FPS; su, sh = shock(t); rx = 11 * sh * F.spring(su, 9, 24) if su < 1 else 0; img = np.zeros((1920 + 2 * PADY, 1080 + 2 * PADX, 4), np.uint8); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_ARGB32, 1080 + 2 * PADX, 1920 + 2 * PADY); base.set_device_offset(PADX, PADY); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    x1, running = bar_x(t); done = FILL + DN <= t < IN; st = pam_at(t); px, lean = st["px"], st["lean"]; seen = -100 < px and t > 2.30; by = PF
    moving = abs(_px[n + 1] - _px[n]) > .5 and not (GRAB <= t < SET); walk = WK[n] % 2 if moving else None
    arm = back(t, GRAB, GRAB + .12, 1.2) * (1 - ss(t, REL, REL + .22)); d = st["d"]
    look = (.7, -.9) if t < GRAB - .26 else ((.75, -1) if t < GRAB - .10 else ((1, -.7) if t < SET + .25 else ((0, .05) if t < 4.75 else ((.2, -1) if t < 5.25 else ((-.7, 1) if t < 5.48 else ((.7, 1) if t < LOOKD else ((1, -.5) if t < LOOKS else ((.55, -1) if t < LIFT else ((1, -.75) if t < REL + .06 else ((0, .05) if t < OUT + .1 else (-.8, 0)))))))))))
    def tilt(): c.save(); c.translate(px, PF); c.rotate(lean); c.translate(-px, -PF)
    def pam():
        if not seen: return PF
        S.SP.R.contact(k, px, PF, 58); tilt(); y = F1.pam(k, px, PF, PS, look, walk); GA.lay(k, "pam", "rest/none", px, y, PS, (.10 * math.sin(math.pi * walk) if walk is not None else 0, 0)); c.restore(); return y
    # ---- words, bar
    F.flakes(c, t - O, False); burst(c, t); c.save(); c.translate(GX / 2, GY / 2); c.scale(G, G); xm = (V.X0 + V.X1) / 2
    if done: u = t - FILL - DN; z = 1 + .28 * math.exp(-7 * u) * math.cos(15 * u); word(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), 1 + (z - 1) * .3, track_=.02, word=.18)
    c.save(); c.translate(rx, 0)
    if not done: S.text(c, "2027 LOADING", xm, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12)
    if done and t - FILL - DN < 1.3:                                                        # the frame glows gold three times
        gl = max(0., math.sin(math.pi * (t - FILL - DN) / 1.3 * 3)) ** 1.5 * (1 - (t - FILL - DN) / 1.6)
        for lw, al in ((46, .16), (28, .30)): c.rectangle(V.X0 - 6, V.TY - 10, V.X1 - V.X0 + 12, V.TH + 20); c.set_line_join(1); c.set_line_width(lw); c.set_source_rgba(1, .80, .22, al * gl); c.stroke()
    V.track(c); F.bar(c, x1)
    if done: word(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, z, (1, .97, .88), 13, track_=.02)
    elif not running:
        lv = sum(t >= a for a, _ in HITS); pc, size = ("100%", 100) if FILL + .06 <= t < FILL + DN else ((("67%", 78), ("77%", 86), ("86%", 90), ("99.9%", 80))[lv] if t < FILL + .06 else (("67%", 78) if t >= IN else ("", 0)))
        if pc: xs = xm if pc == "100%" else (V.X0 + 6 + (X_R if lv == 0 or t >= IN else left(D(*(("H", 2), ("H", 4), ("T", 7))[lv - 1])) / 2)) / 2; word(c, pc, xs, V.TY + V.TH / 2 + size * .345 - (20 if pc == "99.9%" else 0), size, S.INK, 1 + .10 * sh * max(0, F.spring(su, 9, 18)) * (su < 1), (1, .97, .88), 9, track_=.02)
    if su < (.07 if t >= IN else .17):                                                      # the blow's star; small and two frames long when she rams him in
        z_ = .55 if t >= IN else 1.; c.save(); c.rectangle(V.X0 + 6, V.TY, 412, V.TH); c.clip(); F.star(c, x1, 262, 46 * (.8 + .4 * sh) * z_, (96 + 260 * su) * (.75 + .35 * sh) * z_, 9, .3 + su, (1, .97, .88)); F.star(c, x1, 262, 27 * (.8 + .4 * sh) * z_, (60 + 160 * su) * (.75 + .35 * sh) * z_, 9, .3 + su, (1., .45, .13)); c.restore()
    c.restore(); c.restore()
    # ---- Don
    ph = 2 * math.pi * 19 * t / T; am = 7 + 15 * (sh * math.exp(-2.2 * su) if su < 4 else 0) + 6 * (HITS[2][0] < t < POP)
    if t < POP or t >= IN: d_, M = stuck_M(t); M = M.copy(); M[0, 2] += 2 * rx * G; F.paint(c, stretch(swing(d_.draw(M, 18 + am * math.sin(ph), 22 + am * math.sin(ph + 1.9)), sway(t) if pick(t)[0] != 'R' else 0), pull(t), axis(M) + 2 * rx * G)); by = pam()
    else:
        F.paint(c, st["lay"](), OX); by = pam()                                      # she stands in front of him: his arm goes behind her head
        if t < POP + .20:
            u = (t - POP) / .20
            for q in (-2.7, -2.1, -1.57, -1.0, -.4): r0, r1 = 30 + 46 * u, 48 + 74 * u; c.new_path(); c.move_to(396 + r0 * math.cos(q), 262 + r0 * math.sin(q)); c.line_to(396 + r1 * math.cos(q), 262 + r1 * math.sin(q)); c.set_line_cap(1); c.set_line_width(6 * (1 - u) + 1); c.set_source_rgb(1, .97, .88); c.stroke()
        if HIT <= t < HIT + FLAT:                                                           # no room: the same star as the bar's blows, where his crown meets the screen's edge
            x = t - HIT; F.star(c, BX / 2, YC / 2 + 2, 30, 62 + 150 * x, 9, .3 + x, (1, .97, .88)); F.star(c, BX / 2, YC / 2 + 2, 18, 40 + 95 * x, 9, .3 + x, (1., .45, .13))
        if S1 + .04 <= t < SET:                                                             # the head springs back: lines round it
            hx_, hy_ = st["hc"][0] / 2, st["hc"][1] / 2; u = (t - S1 - .04) / (SET - S1 - .04)
            for q in np.arange(.2, 6.28, .785): r0, r1 = 66 + 22 * u, 80 + 44 * u; c.new_path(); c.move_to(hx_ + r0 * math.cos(q), hy_ + r0 * math.sin(q)); c.line_to(hx_ + r1 * math.cos(q), hy_ + r1 * math.sin(q)); c.set_line_cap(1); c.set_line_width(5 * (1 - u) + 1); c.set_source_rgb(*S.INK); c.stroke()
    if seen: g = arm > .06; tilt(); GA.lay(k, "pam", "none/grip" if g else "none/rest", px, by, PS, (0, S.TURN * arm + d * arm if g else (-.10 * math.sin(math.pi * walk) if walk is not None else 0))); c.restore()
    tf = t - O
    if 6.05 <= tf:
        z = min(1, (tf - 6.05) / 1.0); lx, ly = px - 24, by - 332
        if z < 1: S.flake(c, lx + 46 * math.sin(7 * z) * (1 - z), mix(-20, ly, z), .28 + 5 * (1 - z), F.COL[2], 1.45, .4 + .6 * abs(math.cos(9 * (1 - z))))
        elif seen: S.flake(c, lx, ly, .28, F.COL[2], 1.45)
    F.flakes(c, tf, True); base.flush(); z = zoom(t); k_ = z * SK
    fg = cv2.warpAffine(img, np.float32([[k_, 0, 2 * (z * (KB[0] - SK * KA[0] - ZF[0]) + ZF[0]) - k_ * PADX], [0, k_, 2 * (z * (KB[1] - SK * KA[1] - ZF[1]) + ZF[1]) - k_ * PADY]]), (1080, 1920), flags=cv2.INTER_AREA if "1080" in AV else cv2.INTER_LINEAR)
    bg = BASE[..., :3] if z < 1.0005 else cv2.warpAffine(BASE[..., :3], np.float32([[z, 0, 2 * ZF[0] * (1 - z)], [0, z, 2 * ZF[1] * (1 - z)]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = (fg[..., :3] + (bg.astype(np.uint16) * (255 - fg[..., 3:4]) + 127) // 255).astype(np.uint8); FGA[0] = fg[..., 3]
    j = 13 * sh * max(0, 1 - su / .34) ** 1.3 + 2.5 * max(0, 1 - (t - FILL - DN) / .16) * (t >= FILL + DN) * (t < LIFT) + 7 * max(0, 1 - (t - HIT) / .16) * (HIT <= t < P2)
    if j > .2: a = cv2.warpAffine(a, np.float32([[1, 0, 1.6 * j * math.cos(n * 2.6)], [0, 1, 1.3 * j * math.sin(n * 2.1 + 1)]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    return a if "1080" in AV else cv2.resize(a, (540, 960), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    if AV[0] == "sheet":
        T_ = [cv2.putText(np.ascontiguousarray(cv2.resize(frame(round(float(x) * 30)), (324, 576), interpolation=cv2.INTER_AREA)), x, (6, 20), 0, .6, (0, 0, 255), 2) for x in AV[2].split(",")]; w = int(AV[3]) if len(AV) > 3 else 8; T_ += [T_[0] * 0] * (-len(T_) % w); cv2.imwrite(AV[1], np.vstack([np.hstack(T_[i:i + w]) for i in range(0, len(T_), w)]))
    else:
        a, b, st = map(int, AV[1:4]) if len(AV) > 3 else (0, NF, 1)
        for n in range(a, b, st): cv2.imwrite(os.path.join(AV[0], "%04d.png" % n), frame(n))
