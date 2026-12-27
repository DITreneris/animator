"""Nobody stands still (Tomas 27 Dec 19:43 "do we make animation or statics?", 19:45): breath, blinks, and one move of the body for every line, on the painted figures themselves.
    pose(who, t) -> what the body does; body(name, cell) bends the drawing: the hands stay on the desk, the shoulders go with the breath, the head turns on the neck in one piece.
    docs/rules-motion.md 2, 5c, 7: breath in the chest, ~3.5 s; blinks half-shut-half; pose to pose, then he holds it; never a sway, never both at once."""
import math, cv2, numpy as np, os
import wom_03_times as TM
HERE = os.path.dirname(os.path.abspath(__file__)); NOW = [None]; T = 847.; TT = TM._t; at = lambda k, o=0.: TM.T0[k] + o
#        the neck he turns on, where the shoulders are, the brows
RIG = {"vale": ((512, 458), 560, ((456, 268), (567, 258))), "benny_glad": ((495, 545), 650, ((441, 372), (548, 372))), "benny_dazed": ((494, 550), 650, ((441, 366), (548, 362))), "benny_half": ((494, 718), 772, ((445, 546), (545, 546)))}
G = .74 / 2.25                                                                            # Cain's drawing: its units in the units of the others (his head as big as theirs)
RIG["cain"] = ((154 / G, 178 / G), 215 / G, ((130 / G, 98 / G), (177 / G, 98 / G)))
BREATH = {"cain": (16, .61), "vale": (14, .0), "benny": (15, .37)}                                         # whole breaths in the film, so the loop closes; the phase
#        dx, dy at the head, tilt in degrees (+ = to his left, our right), z = nearer, brow = up
Z0 = dict(dx=0., dy=0., tilt=0., z=0., brow=0.)
L = TM.TIMES
def c(t, f=7, **k): return (t, f / 30., {**Z0, **k})
cut = lambda k, **q: c(at(k), .01, **q)                                                   # a camera cut: he may already stand otherwise
CUE = {"vale": [c(L["vale_benny"] - .05, 6, tilt=4, brow=9), cut("2a"), c(L["vale_crisis"] + .55, 6, z=.03, dy=4, brow=13), c(L["vale_invite"] + .1, 7, tilt=-4), c(L["vale_invite"] + 1., 6, tilt=-4, z=.02, brow=12), cut("2b1"),
                c(L["vale_evening"] + .05, 5, dy=9), c(L["vale_evening"] + .5, 6), c(L["vale_tonight"] + .1, 7, tilt=-4), c(L["vale_tonight"] + 1.45, 7, tilt=3, z=.03, brow=13), cut("2d"), c(L["vale_hello"] + .15, 7, dx=20, tilt=5), cut("2f1"),
                c(L["vale_help"] - .1, 7, dx=22, tilt=6, brow=10), c(at("2f3"), 7), c(L["vale_one"] + .95, 6, dx=22, tilt=6, brow=13), c(at("3b"), 7), c(at("3c", .15), 6, dx=16, tilt=5, brow=13), cut("5b"),
                c(L["vale_two"] + .05, 7, dx=20, tilt=6), c(L["vale_two"] + 1.05, 6, dx=4, brow=13), c(L["vale_tip3"], 7, tilt=-4, dy=4), cut("6b"), c(L["vale_three"] + .1, 7, tilt=3, z=.02, brow=12), c(at("7a", -.2), 5), c(L["vale_opportunity"] + .95, 6, tilt=4, brow=13), cut("8a"),
                c(L["vale_next"], 6, tilt=4, brow=8), cut("10a"), c(L["vale_is_he"] + .05, 6, tilt=-4, brow=12), cut("10c"), c(L["vale_know"] + .1, 6, tilt=4, z=.03), cut("10e"), c(L["vale_air"] + .05, 6, dy=5, z=.04, brow=14), cut("11a"), c(L["vale_now"] + .5, 6, tilt=4, brow=13), cut("11b")],
       "benny": [c(L["vale_hello"] + .7, 6, z=.03, brow=13), c(L["benny_hello"] + .08, 5, z=.06, brow=15), cut("2g"), c(L["vale_help"] + .7, 7, dx=-18, tilt=-6, brow=8), c(at("2f3", -.03), 1, z=-.03), c(L["benny_another"] + .06, 6, z=.09, brow=16), c(at("3a", .1), 7), c(L["vale_one"] + 1.2, 6, dy=10, z=-.02), cut("3b"),
                 c(at("5a", .15), 5, tilt=-5, brow=8), c(at("5b", .13), 3, dy=14, z=-.03, brow=14), cut("5c", dy=6), c(L["vale_two"] + .55, 7, dx=-14, tilt=-5, brow=10), c(L["vale_tip3"] + .35, 6, tilt=4, brow=12), cut("6"), c(at("6", .5), 6, dy=16, z=-.03, brow=15), cut("7a")],
       "cain": [cut("9a"), c(L["cain_friend"] + .6, 6, tilt=-4, z=.03, brow=9), cut("9b", z=.02), c(L["cain_bag"] + .3, 6, tilt=4, z=.05, dy=5), cut("10b"), c(L["cain_no"] + .02, 4, tilt=-5, z=.04, brow=11), cut("10d"), c(L["cain_no2"] + .02, 4, tilt=5, z=.05, brow=11), cut("10f"), c(at("10f", .45), 6, dy=12, z=-.03, brow=13), cut("11b")]}


def go(u):                                                                               # he moves once and stands: no overshoot, no spring, no drift (Tomas 19:49: nothing may sway)
    u = min(1., max(0., u)); return u * u * (3 - 2 * u)


def pose(who, t):
    p = dict(Z0)
    for s, d, q in CUE[who]:
        if t < s: break
        u = go((t - s) / d); p = {k: p[k] + (q[k] - p[k]) * u for k in p}
    n, f = BREATH[who]; s = math.sin(2 * math.pi * (n * t / TT + f)); p["breath"] = s; return p


def rig(name): return RIG.get(name, RIG["vale" if name.startswith("vale") else "benny_glad"])
_g = {}
def field(name, shape, p, T=T, g=1., ox=None, oy=0.):
    """for every point of the new picture: where it comes from."""
    (nx, ny), ys, brows = rig(name); h, w = shape[:2]; ox = (w - 1024) / 2. if ox is None else ox
    if (h, w, g) not in _g: _g[h, w, g] = np.meshgrid(np.arange(w, dtype=np.float32) / g, np.arange(h, dtype=np.float32) / g)
    X, Y = _g[h, w, g]; Y = Y - oy; y = Y[:, :1]; nx = nx + ox; sm = lambda a, b: (lambda q: q * q * (3 - 2 * q))(np.clip((y - a) / (b - a), 0, 1)); bw = 1 - sm(ys, T - 58); hd = 1 - sm(ny - 18, ny + (46 if name.startswith(("vale", "cain")) else 74)); lift = -4.5 * p["breath"]; dx, dy, z = p["dx"], p["dy"] + lift, p["z"]
    chest = np.exp(-((y - (ys + 60)) / 75.) ** 2) * bw; wide = 1 + .014 * p["breath"] * chest + z * bw * .8
    bx = nx + (X - dx * bw * .55 - nx) / wide; by = Y - dy * bw * .7
    a = math.radians(p["tilt"]); s = 1 + z; ux, uy = (X - nx - dx * .75) / s, (Y - ny - dy) / s; hx, hy = nx + ux * math.cos(a) + uy * math.sin(a), ny - ux * math.sin(a) + uy * math.cos(a)
    mx, my = bx * (1 - hd) + hx * hd, by * (1 - hd) + hy * hd
    if abs(p["brow"]) > .2:
        for ex, ey in brows: my = my + p["brow"] * np.exp(-((mx - ex - ox) / 52.) ** 2 - ((my - ey + p["brow"] * .5) / 24.) ** 2)
    return (mx * g).astype(np.float32), ((my + oy) * g).astype(np.float32)


def low(name, q):
    """where the bubble's box is measured from: the lowest place his chin takes while the line's picture is on, so the box can stay still."""
    if NOW[0] is None or not live(name): return q
    t = NOW[0]; k = next(k for k in TM.T0 if t < TM.AT[k]); a = max([TM.T0[k]] + [s for n, s in L.items() if TM.LINE[n][0] == k]); r = [point(name, q, a + (TM.AT[k] - a) * i / 24.) for i in range(25)]; return float(np.mean([v[0] for v in r])), max(v[1] for v in r)


def point(name, q, t=None):
    """where a point of his face is now (the bubble's tail follows it)."""
    if NOW[0] is None or not live(name): return q
    p = pose(name.split("_")[0], NOW[0] if t is None else t); (nx, ny), ys, _ = rig(name); a = math.radians(p["tilt"]); s = 1 + p["z"]; ux, uy = q[0] - nx, q[1] - ny; return nx + s * (ux * math.cos(a) - uy * math.sin(a)) + p["dx"] * .75, ny + s * (ux * math.sin(a) + uy * math.cos(a)) + p["dy"] - 4.5 * p["breath"]


def live(name): return name == "cain" or isinstance(name, str) and (name.startswith("vale") or name.split("_")[0] == "benny") and name not in ("vale_dust", "vale_brush_out")
def body(name, b, **kw):
    if NOW[0] is None or not live(name): return b
    p = pose(name.split("_")[0], NOW[0]); mx, my = field(name, b.shape, p, **kw); f = b.astype(np.float32); al = f[..., 3:] / 255.; f[..., :3] *= al; o = cv2.remap(f, mx, my, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)); a = o[..., 3:]; o[..., :3] = np.where(a > .5, o[..., :3] * 255. / np.maximum(a, .5), 0); return np.uint8(np.clip(o + .5, 0, 255))


def head(ctx, name):
    """what lies on his head goes with it: puts the head's move on a cairo context in cell units."""
    if NOW[0] is None or not live(name): return
    p = pose(name.split("_")[0], NOW[0]); (nx, ny), _, _ = rig(name); ctx.translate(nx + p["dx"] * .75, ny + p["dy"] - 4.5 * p["breath"]); ctx.rotate(math.radians(p["tilt"])); ctx.scale(1 + p["z"], 1 + p["z"]); ctx.translate(-nx, -ny)


def _blinks():
    out = {}; g = np.random.default_rng(27); other = []
    for w in ("vale", "benny", "cain"):
        t = 1.0 + g.uniform(0, 1); r = []
        while t < TT - .7:
            while any(abs(t - q) < .4 for q in other): t += .25
            r.append(t); t += g.uniform(1.5, 3.4) if w == "vale" else g.uniform(1.2, 2.8)
        if w == "cain": r = [q for q in r if not any(L[n] - .3 < q < L[n] + .7 for n in ("cain_no", "cain_no2"))]           # wide eyes while the wig is up
        out[w] = r; other = other + r
    return out
BLINK = _blinks()
def lid(w, t):
    """0 open, 1 half, 2 shut: 2 frames down, 1-2 shut, 3 up."""
    for q in BLINK[w]:
        n = int(round((t - q) * 30))
        if 0 <= n < 7: return (1, 2, 2, 2, 1, 1, 0)[n]
    return 0
