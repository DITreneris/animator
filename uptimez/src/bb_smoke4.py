"""THE BIG BANG (episode 17): smoke v4, one plume for both exterior shots (20 Dec, after the smoke audit 7.5/10).

v3 (`bb_ext101.smoke_v3`) drew every lobe as its own disc with its own grey and its own light spot, so the column
read as "stacked balls". v4 keeps v3's motion (the same puffs, the same wind, the same clock) and changes only how
they are painted:

  1. one mass: every lobe goes into ONE path (a union), so there is one ink rim round the whole plume and no
     inner circle edges;
  2. three flat greys by height above the source (dark at the source, mid, light), split by wavy lines that move;
  3. a narrow root: lobes are born small and widen as they rise; near the end of their life a lobe's parts drift
     apart and shrink, so the top crumbles into bits instead of vanishing.

Opt-in: 10.1 v3 and anything else that calls `smoke_v3` draws exactly as before.
"""
import math
import random

import cairo

# name: (puffs a second, vy, vx, wind, r0 at birth, grow, life, clump size)
LAYERS = {
    "trunk": (18, -120, -5, -8, 5.5, 12, 1.4, 3),
    "mid":   (5, -80, -8, -11, 5, 26, 3.6, 4),
    "top":   (2.4, -58, -10, -13, 7, 32, 7.0, 4),
}
TONES = ((0.27, 0.26, 0.27), (0.42, 0.42, 0.44), (0.62, 0.62, 0.64))   # dark (source), mid, light (high up)
BANDS = (60.0, 160.0)          # where mid and light start, units above the source (per lobe, with jitter)
JIT = 30.0                     # each lobe's own shift of those lines: the tone edges follow the lobes, ragged
LEAN = 0.00035                 # extra drift with the wind, per unit of height squared
SPREAD = 0.0016                # extra width per unit of height
CRUMBLE = 0.68                 # from this share of its life a lobe breaks apart


def puffs(x, y, t_end, seed=104, sc=1.0, spread=5.0):
    """puffs for a column whose source is (x, y); sc scales 10.1's units into another shot's pixels"""
    rnd = random.Random(seed)
    out = []
    for name, (rate, vy, vx, wind, r0, grow, life, clump) in LAYERS.items():
        t = -life
        while t < t_end:
            subs = [(rnd.uniform(-0.7, 0.7), rnd.uniform(-0.6, 0.6), rnd.uniform(0.5, 1.0),
                     rnd.uniform(0, 6.28)) for _ in range(clump)]
            out.append(dict(t0=t, x0=x + rnd.uniform(-spread, spread) * sc, y0=y + rnd.uniform(-2, 2) * sc,
                            vx=vx * sc * rnd.uniform(0.7, 1.3), vy=vy * sc * rnd.uniform(0.85, 1.15), wind=wind * sc,
                            r0=r0 * sc * rnd.uniform(0.8, 1.2), grow=grow * sc * rnd.uniform(0.75, 1.25),
                            life=life * rnd.uniform(0.85, 1.15), subs=subs, ph=rnd.uniform(0, 6.28),
                            spin=rnd.uniform(-0.6, 0.6), sc=sc, tj=rnd.uniform(-1, 1)))
            t += rnd.uniform(0.55, 1.45) / rate               # an uneven pour
    return out


def _lobes(t, P_):
    live = []
    for p in P_:
        age = t - p["t0"]
        if age < 0 or age > p["life"]:
            continue
        sc = p["sc"]
        x = p["x0"] + p["vx"] * age + p["wind"] * age ** 1.5 + 3 * sc * math.sin(age * 1.9 + p["ph"])
        y = p["y0"] + p["vy"] * age
        h = max(0.0, (p["y0"] - y) / sc)                      # units above the source
        x -= sc * LEAN * h * h                                # the top spreads further with the wind
        r = (p["r0"] + p["grow"] * (1 - math.exp(-0.8 * age))) * (1 + SPREAD * h)
        k = age / p["life"]
        apart, shrink = 1.0, 1.0
        if k > CRUMBLE:                                       # the top melts back: parts pull in and shrink
            u = (k - CRUMBLE) / (1 - CRUMBLE)
            apart = 1 - 0.6 * u
            shrink = max(0.0, 1 - u) ** 0.8
        rot = p["ph"] + p["spin"] * age
        ca, sa = math.cos(rot), math.sin(rot)
        for dx, dy, rr, wob in p["subs"]:
            ox, oy = (dx * ca - dy * sa) * r * apart, (dx * sa + dy * ca) * r * apart
            rad = r * rr * shrink * (1 + 0.06 * math.sin(age * 2.3 + wob))   # each part breathes on its own
            if rad > 2.5 * sc:                                # no specks: a bit too small to read goes
                live.append((x + ox, y + oy, rad, h + JIT * p["tj"]))
    return _one_mass(live)


def _one_mass(live):
    """keep only the biggest joined mass: nothing floats off as a loose ball"""
    n = len(live)
    if n < 2:
        return live
    root = list(range(n))

    def find(a):
        while root[a] != a:
            root[a] = root[root[a]]; a = root[a]
        return a
    order = sorted(range(n), key=lambda i: live[i][0])
    for ai, i in enumerate(order):                            # sweep in x: only near neighbours are tested
        xi, yi, ri, _ = live[i]
        for j in order[ai + 1:]:
            xj, yj, rj, _ = live[j]
            if xj - xi > ri + rj:
                break
            if (xi - xj) ** 2 + (yi - yj) ** 2 < (ri + rj) ** 2 * 0.9:
                root[find(i)] = find(j)
    area = {}
    for i in range(n):                                        # the plume is the biggest joined mass (a fresh
        area[find(i)] = area.get(find(i), 0) + live[i][2] ** 2   # puff at the pane may not have joined it yet)
    keep = max(area, key=area.get)
    return [q for i, q in enumerate(live) if find(i) == keep]


def _path(c, live, grow=0.0):
    c.new_path()
    for x, y, r, _ in live:
        c.new_sub_path(); c.arc(x, y, r + grow, 0, 2 * math.pi)


def draw(c, t, P_, ink, rim=1.5):
    """rim: the ink beyond the body, in the context's units (10.1: 1.5 against the cast's 2.0)"""
    live = _lobes(t, P_)
    if not live:
        return
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)   #: the union of every lobe
    c.push_group()
    c.set_source_rgb(*ink); _path(c, live, rim); c.fill()
    c.set_source_rgb(*TONES[0]); _path(c, live); c.fill()
    for tone, h in zip(TONES[1:], BANDS):                     # each lobe takes its tone by its own height
        up = [q for q in live if q[3] > h]
        if up:
            c.set_source_rgb(*tone); _path(c, up); c.fill()
    c.pop_group_to_source(); c.paint()
    c.restore()
