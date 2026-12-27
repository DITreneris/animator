"""Ruby TV 4, WHAT DOOR?: the film, a loop. 1080x1920.
python3 film.py <season-2> <uptimez repo> <work dir> <shot 0-11> | sound | stills name t ..."""
import os
sys_ = __import__('sys'); sys_.path.insert(0, os.path.dirname(os.path.abspath(__file__))); exec(open(os.path.dirname(os.path.abspath(__file__)) + '/story.py').read().split("\nif __name__")[0])
HD_ = os.path.dirname(os.path.abspath(__file__)); VO = HD_ + '/voices/'; LP.VOX = VO; LP.TIMES = json.load(open(VO + 'times.json'))
START = dict(r0=.05, r1=3.22, b1=4.88, d1=6.57, r2=7.97, b2=9.34, d2=11.33, b3=12.82, d3=15.78, r3=19.10); END_ = 20.7
L = {k: LP.Say(k, t) for k, t in START.items()}; A_ = {k: (l.a, l.sr) for k, l in L.items()}
CUT = [('house', 0.), ('party', 2.82), ('not', 4.78), ('now', 6.33), ('old', 7.90), ('ami', 9.24), ('bill', 11.0), ('door', 12.72), ('nodoor', 14.75), ('push', 16.98), ('benny', 18.83), ('loop', 20.43)]; AT = dict(CUT)
PALMS = [(2.44, 2.72, 2.90, 3.14), (14.10, 14.38, 15.10, 15.34), (20.08, 20.34, 20.46, 20.66)]                    # comes, covers, leaves, gone
HATT = 15.14                                                                                                       # the hat begins to fall
TXT = dict(b1="It's not my birthday.", d1="It is now.", r2="How old are you, Benny?", b2="How old am I?", d2="Ninety-nine.", b3="Is that the door out?", d3="What door?", r3="What Benny?", r1="Today is Benny's birthday!")
mem = {}
shut = lambda t, *b: max([0.] + [min(1., (t - a) / .05) if t - a < .05 else 1. if t - a < .10 else 1 - (t - a - .10) / .06 for a in b if 0 <= t - a < .16])          # a blink: down, shut, up
sway = lambda t, f=1.: math.sin(t * 2.1 * f) * .6 + math.sin(t * 3.7 * f + 1) * .4
def act(im, key, q, k, x, y, eyes, t, p=None, mo=(302, 304), bl=0., nod=0., sx=0., puff=0., jx=0., ax=313, ay=636, nk=345, un=1.):
    """Benny alive, on im: lids and mouth drawn on him, the head moves on the neck (nod up, sx aside), the chest fills (puff). -> (im, how far the top of his head moved)"""
    def warp(): m = np.float32([[k, 0, x - ax * k], [0, k, y - ay * k]]); return cv2.warpAffine(q, m, (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA)
    o = keep('L' + key, warp); P_ = lambda a, b: (x + (a - ax) * k, y + (b - ay) * k); sk = tuple(float(v) / 255 for v in np.median(q[int(eyes[0][1] - 24 * un):int(eyes[0][1] - 18 * un), int((eyes[0][0] + eyes[1][0]) / 2 - 3 * un):int((eyes[0][0] + eyes[1][0]) / 2 + 3 * un), :3].reshape(-1, 3), 0)[::-1])
    if bl > .02:
        def lids(c):
            for ex, ey, rx, ry in eyes:
                (cx, cy), rx, ry = P_(ex, ey), rx * k, ry * k; c.save(); c.translate(cx, cy); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1.13, 0, 7); c.clip(); c.rectangle(-2, -2, 4, 1 + 1.55 * bl); c.set_source_rgb(*sk); c.fill(); c.restore()
                ly = cy - ry + ry * 1.55 * bl; hw = rx * .96 * math.sqrt(max(.1, 1 - min(1, abs(ly - cy) / ry) ** 2)); c.new_path(); c.move_to(cx - hw, ly); c.curve_to(cx - hw * .5, ly + ry * .30, cx + hw * .5, ly + ry * .30, cx + hw, ly); c.set_source_rgb(*INK); c.set_line_width(3.2 * k * un); c.set_line_cap(1); c.stroke()
        o[..., :3] = over_(o, lam(lids))
    if p is not None: o[..., :3] = bmouth(o, p, *P_(*mo), k * un)
    n = y + (nk * un - ay) * k if un == 1. else y + (nk - ay) * k; g = k * un; w = np.clip((n + 14 * g - Y4) / (52 * g), 0, 1); w = w * w * (3 - 2 * w); b = np.clip((n + 170 * g - Y4) / (170 * g), 0, 1) * puff; o = cv2.remap(o, X4 - sx * w - jx + (X4 - x) * -.035 * b * (1 - w), Y4 + nod * w + 9 * g * b * .8, cv2.INTER_LINEAR); return over_(im, o), (sx + jx, -nod - 7.2 * g * puff)
E1 = [(273, 258, 18.5, 16.5), (332, 258, 18.5, 16.5)]; E15 = [(281, 257, 17, 17.5), (344, 257, 17, 17.5)]; ES = [(273, 258, 21.5, 18), (334, 258, 21.5, 18)]; EP = [(713, 1115, 52, 44), (865, 1115, 52, 44)]
def light(im, x, y, r, a, t):
    """the candles' warm pool, alive."""
    m = keep('gl%d%d' % (x, r), lambda: glow(np.zeros((H, W, 3), np.uint8), x, y, r, a)); v = 1 + .10 * math.sin(t * 13) * math.sin(t * 5.3); m = cv2.convertScaleAbs(m, alpha=v); return cv2.add(im[..., :3], cv2.multiply(255 - im[..., :3], m, scale=1 / 255.))
beat = lambda k, t: LP.beats(L[k], t)
def keep(k, f):
    if k not in mem: mem[k] = f()
    return mem[k].copy()
def palmu(im, u, sh=0.):
    """u 0: outside, below right; 1: flat on the lens."""
    if u <= 0: return im
    k = .95 + 1.25 * u; m = cv2.getRotationMatrix2D((1060, 900), -26 * (1 - u) + sh * .25, k); m[:, 2] += (1780 - 1180 * u + sh * 3 - 1060, 2500 - 1430 * u + sh * 2 - 900); return over_(im, cv2.warpAffine(PALM, m, (W, H), flags=cv2.INTER_LINEAR))
def bmouth(im, p, x, y, k):
    """Benny's mouth under the moustache, on the canvas: (x, y) its top middle; k: canvas px per native px."""
    if p is None: return im
    op = max(0., p[3] / 60.); hw = (11 + 11 * min(1., p[0] / 107)) * k; h = (3 + 24 * op) * k
    def f(c):
        c.save(); c.translate(x, y + 9 * k); c.scale(30 * k, 15 * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*BSK); c.fill(); c.new_path(); c.move_to(x - hw, y + 3 * k); c.curve_to(x - hw * .5, y, x + hw * .5, y, x + hw, y + 3 * k); c.curve_to(x + hw * .92, y + h * 1.15, x - hw * .92, y + h * 1.15, x - hw, y + 3 * k); c.close_path(); c.set_source_rgb(.30, .06, .06); c.fill_preserve(); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(x - hw, y - 2 * k, 2 * hw, 6.5 * k * min(1, op * 1.6)); c.set_source_rgb(1, 1, .98); c.fill()
        c.new_path(); c.save(); c.translate(x, y + h * 1.02); c.scale(hw * .6, 5 * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.84, .38, .36); c.fill(); c.restore()
        c.new_path(); c.move_to(x - hw, y + 3 * k); c.curve_to(x - hw * .5, y, x + hw * .5, y, x + hw, y + 3 * k); c.curve_to(x + hw * .92, y + h * 1.15, x - hw * .92, y + h * 1.15, x - hw, y + 3 * k); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(3 * k); c.set_line_join(1); c.stroke()
    return over_(im, lam(f))
BSK = (.93, .66, .50); T1K = keyed(TAKE1)
def lips(k, t, bl=()): return ruby_at(t, k, bl)
def rb(im, k, t, rt=0., gaze='camera', target=(783, 895), bl=()): return RIG.frame(rt, im, target, at=AT1, k=RK, talk=1.2, hold=3., gaze=gaze, lips=fix(lips(k, t, bl)))
sys_.path.insert(0, S_ + '/runway/reusable/ruby-talk'); import ruby_talk as RT
TALK = RT.read(); HEADX = [-9, -9, -8, -7, -5, -4, -3, -1, 0, 1, 3, 4, 6, 7] + [8] * 18                                    # Tomas's take: she talks, the microphone in her right hand; how far her head is from picture 8
def rp(im, k, t, bl=(), shot=0.):
    """the take behind, to and fro on its own pictures; our lips on her voice, our blinks. The same head and place as the other shots."""
    n = int((t - shot) * 24) % 62; n = n if n < 32 else 62 - n; r = TALK[n].copy(); dx = HEADX[n]; nose = r[396:412, 790 + dx:842 + dx].copy(); p = lips(k, t); p = np.array(LP.POSE[''], float) if p is None else p; sk = np.median(r[395:405, 730 + dx:770 + dx, :3].reshape(-1, 3), 0); cv2.ellipse(r, (812 + dx, 455), (102, 53), 0, 0, 360, (*[int(v) for v in sk], 255), -1, cv2.LINE_AA)
    r[396:412, 790 + dx:842 + dx] = nose
    b_ = np.zeros((180, 260, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b_, cairo.FORMAT_ARGB32, 260, 180); c = cairo.Context(s); c.translate(130, 60); c.scale(.72, .72); LP.draw_ruby(c, p); s.flush(); a = b_[..., 3:] / 255.; z = r[371:551, 682 + dx:942 + dx, :3]; z[:] = (z * (1 - a) + b_[..., :3]).clip(0, 255)
    if any(0 <= t - b < .12 for b in bl):
        for x in (741 + dx, 885 + dx): cv2.ellipse(r, (x, 320), (71, 42), 0, 0, 360, (*[int(v) for v in sk], 255), -1, cv2.LINE_AA); cv2.ellipse(r, (x, 312), (48, 21), 0, 12, 168, (*[int(255 * v) for v in INK[::-1]], 255), 7, cv2.LINE_AA)
    nod = 7.5 * LP.beats(L[k], t) if k else 0.; Y = np.mgrid[0:1080, 0:1920].astype(np.float32); w = np.clip((560 - Y[0]) / 70, 0, 1); w = w * w * (3 - 2 * w) * np.clip((Y[1] - 0) / 1, 0, 1); r = cv2.remap(r, Y[1], Y[0] - nod * w, cv2.INTER_LINEAR) if nod > .15 else r
    return over_(im, cv2.warpAffine(r, np.float32([[RK, 0, AT1[0] + (RM.MOUTH[0] - 812) * RK], [0, RK, AT1[1] + (RM.MOUTH[1] - 431 - 1080) * RK]]), (W, H), flags=cv2.INTER_AREA))
def mask(im, x=420): return over_(im, lam(lambda c: (c.rectangle(0, TY - 40, x, 900), c.clip(), table(c))))
RG = np.random.default_rng(5); COINS = [(.18 + i * .155 + RG.uniform(0, .05), RG.uniform(600, 960), RG.uniform(-90, 90), RG.uniform(0, 6)) for i in range(17)]
def house(t, tt):
    """he is shaken by the ankles: the fists lead, the body follows, the arms fly out; coins from his apron. tt < 0: before the seam."""
    B_ = lambda u: 36 * (1 - (2 * ((u % .345) / .345) - 1) ** 2); k = .85; x0, y0 = 728 - 1024 * k, 1452 - 1960 * k
    def kn(): return cv2.warpAffine(T1K, np.float32([[k, 0, x0], [0, k, y0]]), (W + 300, H + 80), flags=cv2.INTER_AREA)
    o = keep('T1', kn); px, py = 7 * math.sin(tt * 18.2 + .6), 9 * math.sin(tt * 18.2)
    def ey(c):
        for ex, ey_, r in ((973, 1671, 33), (1100, 1699, 30)): X, Y = x0 + ex * k, y0 + ey_ * k; c.new_path(); c.arc(X, Y, (r - 4) * k, 0, 7); c.set_source_rgb(1, 1, .99); c.fill(); c.arc(X + px, Y + py, 10.5 * k, 0, 7); c.set_source_rgb(.16, .08, .06); c.fill(); c.arc(X + px - 3, Y + py - 3, 2.6, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    e_ = cairo_big(ey); o[:H, :W, :3] = over_(o[:H, :W], e_); YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); lag = np.clip((YY - 260) / 1100, 0, 1) * .085; ph = ((tt - lag) % .345) / .345; dy = 36 * (1 - (2 * ph - 1) ** 2); v = 1 - 2 * ph; side = np.clip((np.abs(XX - 752) - 175) / 140, 0, 1); side = side * side * (3 - 2 * side) * np.clip((YY - 930) / 160, 0, 1); sw = 15 * np.sin((tt - lag * 1.6) * 9.107) * np.clip((YY - 200) / 1000, 0, 1)
    o = cv2.remap(o, XX - sw - np.sign(XX - 752) * side * 20 * np.maximum(0, -v), YY + dy + side * 26 * np.maximum(0, -v) - side * 6, cv2.INTER_LINEAR); im = over_(keep('booth', lambda: Z(booth)), o); im = rp(im, 'r0', t); im = over_(im, keep('tb', lambda: lam(table)))
    def f(c):
        for t0, x, vx, ph in COINS:
            u = tt - t0
            if 0 <= u < 1.4:
                y = 760 + 260 * u + 1500 * u * u; fl = TY + 6
                if y > fl: y = fl - abs(math.sin((y - fl) / 260)) * max(0, 90 - (y - fl) * .11)
                P.coin(c, x + vx * u, y, 27, u * 13 + ph, ph)
    return over_(im, lam(f))
def cairo_big(f): return lam(f)
def cakes(c, t, x, w, h, lean=0., lit=99): P.cake(c, w, h, lit, lean + .25 * math.sin(t * 7) , 4)
def party(t):
    u = t - AT['party']; im = keep('partyg', lambda: guard(Z(booth), 962, 505)); im, d = act(im, 'b15', benny15, KB, 650, 1540, E15, t, bl=shut(t, 3.55, 4.36), jx=2.6 * math.sin(t * 52) * (.5 + .5 * sway(t)), puff=.25 + .25 * math.sin(t * 5)); im = HT(im, 652 + d[0], 500 + d[1], -.06 + .02 * math.sin(t * 9)); im = light(im, 690, 1120, 420, .75, t)
    im = over_(rp(im, 'r1', t, (4.02,), 2.82), keep('tb', lambda: lam(table))); return over_(im, lam(lambda c: (CS(c, 400, 985, TY + 14, .6), AT_(c, 692, TY, lambda c: cakes(c, t, 0, 540, 185)))))
benny15, benny1 = benny(15), benny(1)
def alone(t, key, q, lean=0., bl=(), puff=0., p=None, sx=0., eyes=E1):
    p = L[key].pose(t) if p is None else p; im, d = act(keep('wall', lambda: Z(wall)), 'solo' + key, q, 2.3, 540, 1640, eyes, t, p, bl=shut(t, *bl), nod=11 * beat(key, t) + 2.5 * sway(t), sx=sx, puff=puff + .12 * (1 + math.sin(t * 3.2))); im = HT(im, 542 + d[0], 520 + d[1], -.06 + sx * .002, 1.12); im = light(im, 540, 1150, 460, .7, t); im = over_(im, keep('tb', lambda: lam(table)))
    return over_(im, lam(lambda c: (CS(c, 255, 825, TY + 14, .6), AT_(c, 540, TY + 26, lambda c: cakes(c, t, 0, 560, 170, lean)))))
def father(t, key, bill=None, br=0., bl=False):
    im = over_(keep('wall', lambda: Z(wall)), dl(ONE, -170, say=L[key], t=t, br=br, blink=bl)); im = over_(im, lam(table)); y = 0.
    if bill is not None: y = 150 * (1 - min(1, max(0, bill) / .12)); im = over_(im, lam(lambda c: (c.translate(236, TY + 34 - y), P.bill(c, 230, 165, -.04)))) if bill > 0 else im
    im = over_(im, cv2.warpAffine(OHAND, np.float32([[1, 0, 0], [0, 1, 8 - y]]), (W, H))); return cv2.warpAffine(np.ascontiguousarray(im[..., :3]), np.float32([[1.2, 0, 40 - 104 * 1.2], [0, 1.2, 316 - 562 * 1.2]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def old(t):
    im = keep('oldg', lambda: guard(Z(booth), 1010, 505)); m = sm((t - 8.74) / .3); im, d = act(im, 'b1o', benny1, KB, 760, 1540, E1, t, bl=shut(t, 8.30, 8.98), nod=2 * sway(t) - 4 * m, sx=9 * m, jx=5 * m, puff=.12 * (1 + math.sin(t * 3.2))); im = HT(im, 762 + d[0], 500 + d[1]); im = light(im, 800, 1150, 380, .6, t); im = over_(im, keep('tb', lambda: lam(table))); im = over_(im, lam(lambda c: (CS(c, 560, 1060, TY + 14, .6), AT_(c, 810, TY, lambda c: cakes(c, t, 0, 480, 165))))); return mask(rp(im, 'r2', t, (8.62,), 7.9), 540)
def doorway(t):
    base = keep('door', lambda: Z(lambda c: (wall(c), c.rectangle(DX + 216, 470, 26, 960), c.set_source_rgba(.05, .01, .02, .45), c.fill(), AT_(c, DX, DY, P.door)))); k = KB / 2.5; u = t - AT['door']; x = 158 - 130 * (1 - sm(u / .2)) + 7 * math.sin(max(0, u - .2) * 14) * math.exp(-max(0, u - .2) * 5)
    im, d = act(base, 'pt', PT_, k, 158, 1560, EP, t, L['b3'].pose(t), mo=(788, 1240), bl=shut(t, 13.98), nod=9 * beat('b3', t) + 2 * sway(t), jx=x - 158, ax=760, ay=2060, nk=1345, un=2.5); return over_(HT(im, 172 + d[0], 524 + d[1], .05, .82), keep('tb', lambda: lam(table)))
def nod(t):
    wb = .16 * math.sin((t - 15.1) * 21) * math.exp(-max(0, t - 15.1) * 2.6); base = over_(keep('wall', lambda: Z(wall)), lam(lambda c: AT_(c, 190, DY + P.HY - 40, lambda c: (c.rotate(wb), c.scale(-1, 1), P.handle(c, .92))))); im = over_(over_(base, lam(table)), dl(mv(MICD, -10, 0), -10, t=t, say=L['d3'], blink=.0 < t - 16.80 < .12))
    u = t - HATT; g = TY - 14; y = min(g, 640 + 900 * u + 2600 * u * u) if u > 0 else 640; v = u - .37; y = g - 95 * abs(math.sin(v * 11)) * math.exp(-v * 7) if v > 0 else y; r = .5 * math.cos(u * 6) * math.exp(-max(0, v) * 5) if u > 0 else .5; return over_(im, lam(lambda c: (CS(c, 90, 190, TY - 2) if v > 0 else None, AT_(c, 140, y, lambda c: P.hat(c, 118, 150, r)))))
D_ = math.radians; REST = (D_(84), D_(97), D_(90))
def push(t):
    """she looks at the hat, one finger comes from under the table, a small push, it is gone."""
    u = t - AT['push']; e = sm((u - .42) / .38); b = sm((u - 1.36) / .34); tip = 702 + 215 * sm((u - .98) / .30); w = (np.array([(tip - AT1[0]) / RK, 1080 + (1262 - AT1[1]) / RK]) - (np.array([FX, FY]) - RM.WR)); a = np.array([*r2.solve(w), r2.a0[2]]); p = np.array(REST) + (a - np.array(REST)) * e * (1 - b); im = over_(keep('bare', lambda: Z(bare)), pic(r2.draw(*p, 0. if u < .12 or u > 1.36 else 1.), AT1)); hx = 775 + max(0, tip - 702); v = u - 1.20; y, r = TY - 14, .16 * max(0, 1 - u * 5) + (.10 if u > 1. else 0)
    hat = lambda c: AT_(c, hx + 260 * max(0, v), y + (900 * v * v + 2300 * v * v if v > 0 else 0), lambda c: P.hat(c, 118, 150, r + 5 * max(0, v)))
    if v > .12: im = over_(im, lam(hat))
    im = over_(im, lam(lambda c: (c.rectangle(0, TY - 28, W, H), c.clip(), table(c)))); return over_(im, lam(lambda c: (CS(c, hx - 15, hx + 87, TY - 2), hat(c)))) if v <= .12 else im
def last(t): return over_(over_(keep('bare', lambda: Z(bare)), pic(r2.draw(*REST, 0., lips('r3', t) if lips('r3', t) is not None else (SMILE if t > L['r3'].end - .02 else None)), AT1)), lam(table))
def frame(t):
    n = [c for c, s in CUT if s <= t + 1e-6][-1]
    if n == 'house': im = house(t, t)
    elif n == 'party': im = party(t)
    elif n == 'not': im = alone(t, 'b1', benny1, bl=(4.80, 6.12), sx=9 * math.sin((t - 4.9) * 7.5) * sm((t - 4.9) / .2) * (1 - sm((t - 6.0) / .3)))
    elif n == 'now': im = father(t, 'd1', bl=0 < t - 7.62 < .12)
    elif n == 'old': im = old(t)
    elif n == 'ami': f_ = sm((t - 10.56) / .30); im = alone(t, 'b2', SIDE, -1.8 * f_, bl=(9.86,), puff=1.25 * f_, p=np.array(LP.POSE['U'], float) * (1, 1, 1, .9 + .5 * f_, 1, 0, 0, 0, 1) if t > 10.56 else None, eyes=ES)
    elif n == 'bill': im = father(t, 'd2', t - 11.05, 0., bl=0 < t - 12.44 < .12)
    elif n == 'door': im = doorway(t)
    elif n == 'nodoor': im = nod(t)
    elif n == 'push': im = push(t)
    elif n == 'benny': im = last(t)
    else: im = house(t - END_, t - END_)
    for a, b, c, d in PALMS:
        if a <= t < d: u = sm((t - a) / (b - a)) if t < b else 1. if t < c else 1 - sm((t - c) / (d - c)); im = palmu(im, u, 9 * math.sin(t * 47) * (1 if 14.40 < t < 15.08 and (t * 2.9) % 1 < .6 else 0)); z = t - b; im = cv2.warpAffine(im, np.float32([[1, 0, 9 * math.sin(z * 70) * math.exp(-z * 16)], [0, 1, -14 * math.cos(z * 60) * math.exp(-z * 16)]]), (W, H), borderMode=cv2.BORDER_REPLICATE) if 0 <= z < .25 else im
    im = live_(im); s = next((k for k, l in L.items() if l.t0 - .04 <= t < l.end + .16), None); pal = any(b - .08 <= t < c + .1 for a, b, c, d in PALMS)
    if s is None or pal: return im
    tx_ = ("At the Golden Lion," if t < 1.20 else "the first one's on the house!") if s == 'r0' else TXT[s]; nx = min([x for c, x in CUT if x > START[s] + .01] + [99]); return C(im, None, tx_) if t < nx else im
def mix(out):
    SR = 48000; N = int(END_ * SR); vo, fx = np.zeros(N + SR), np.zeros(N + SR); rng = np.random.default_rng(3)
    def add(b, t, s): i = max(0, int(t * SR)); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def nz(d, dec, lo, hi): z = np.arange(int(d * SR)) / SR; return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), rng.normal(size=len(z))) * np.exp(-z * dec)
    def tone(f, d, dec, f2=None): z = np.arange(int(d * SR)) / SR; f_ = f if f2 is None else f + (f2 - f) * z / d; return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f_, z.shape)) / SR) * np.exp(-z * dec)
    for k, (a, s) in A_.items(): add(vo, START[k], sg.resample_poly(a, 2, 1))
    for t0, x, vx, ph in COINS:
        tl = t0 + .52
        if tl < 2.6: f = 2600 + 900 * rng.uniform(); add(fx, tl, .10 * (tone(f, .22, 18) + .6 * tone(f * 1.47, .22, 24))); add(fx, tl + .14, .05 * tone(f * 1.02, .15, 26))
    for i in range(8): add(fx, .02 + i * .345, .16 * nz(.10, 22, 300, 3500))
    for a, b, c, d in PALMS: add(fx, a, .16 * nz(.25, 6, 300, 2200)); add(fx, b - .03, .55 * nz(.12, 24, 80, 500) + .5 * np.pad(tone(95, .12, 22, 50), (0, 0))); add(fx, c, .14 * nz(.2, 9, 300, 2600))
    [add(fx, 14.44 + i * .115, .3 * nz(.09, 26, 90, 700)) for i in range(6)]                                                      # behind the palm: something is carried out
    B0 = 11.17; add(fx, B0, .5 * nz(.08, 36, 400, 5000)); add(fx, B0, .3 * tone(140, .1, 30, 70)); z = np.arange(int(.40 * SR)) / SR; add(fx, 10.56, .20 * sg.sosfilt(sg.butter(2, [700, 3200], 'band', fs=SR, output='sos'), rng.normal(size=len(z))) * np.sin(np.pi * np.clip(z / .40, 0, 1) ** 1.6) ** 2)      # he breathes in; the bill cuts it
    h_ = HATT + .37; add(fx, h_, .22 * nz(.05, 60, 500, 4000)); add(fx, h_ + .285, .09 * nz(.05, 60, 500, 4000)); [add(fx, 15.16 + i * .15, .05 * math.exp(-i * .5) * tone(2100 - 90 * i, .06, 60)) for i in range(5)]                       # the handle still swings
    p_ = AT['push']; add(fx, p_ + 1., .10 * nz(.24, 6, 900, 5000)); add(fx, p_ + 1.62, .16 * nz(.06, 45, 300, 3000))
    m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', S_ + '/music-bank/ruby/good-morning-ruby-theme-a.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).astype(float); m = m / np.sqrt((m ** 2).mean()); M_ = np.tile(m, 5)[:N + SR]; c = int(20.46 * SR); th = len(m); M_[c:N] = m[th - (N - c):]
    low = sg.sosfilt(sg.butter(2, 420, 'low', fs=SR, output='sos'), M_); w = np.zeros(N + SR); [w.__setitem__(slice(int((b - .03) * SR), int((c + .05) * SR)), 1.) for a, b, c, d in PALMS]; w = np.convolve(w, np.ones(1400) / 1400, 'same'); M_ = M_ * (1 - w) + low * 1.5 * w                 # the palm muffles the broadcast
    g = np.ones(N + SR); [g.__setitem__(slice(int(a * SR), int(b * SR)), 0.) for a, b in ((6.30, 7.90), (11.0, 12.74), (15.12, 20.42))]; g = np.convolve(g, np.ones(1800) / 1800, 'same'); e = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same'); amb = sg.sosfilt(sg.butter(2, 300, 'low', fs=SR, output='sos'), rng.normal(size=N + SR)) * .010
    x = vo * 1.5 + fx + amb + M_ * .027 * g * (1 - .55 * np.clip(e * 1.6, 0, 1)); x = np.tanh(x[:N] * 3.1 / np.abs(x).max()) * .74; x[:200] *= np.linspace(0, 1, 200); x[-200:] *= np.linspace(1, 0, 200); sf.write(out, x, SR, subtype='PCM_16')
if __name__ == '__main__':
    a = sys.argv[4:]
    if a[0] == 'sound': mix(W_ + '/door.wav')
    elif a[0] == 'stills':
        R = []
        for t in a[2:]: f = frame(float(t)); cv2.imwrite(W_ + '/dr_%s.png' % t, f); q = cv2.resize(f, (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(q, t, (230, 26), 0, .6, (255, 255, 255), 1, cv2.LINE_AA); R.append(q)
        while len(R) % 9: R.append(R[0] * 0)
        cv2.imwrite(W_ + '/%s.png' % a[1], np.vstack([np.hstack(R[i:i + 9]) for i in range(0, len(R), 9)]))
    else:
        i = int(a[0]); E_ = [math.ceil(x * 30 - 1e-6) for _, x in CUT] + [round(END_ * 30)]                         # one file a shot: a later fix renders only its shot
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', W_ + '/seg%02d.mp4' % i], stdin=subprocess.PIPE)
        for g in range(E_[i], E_[i + 1]): p.stdin.write(cv2.cvtColor(frame(g / 30 + 1e-4), cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
