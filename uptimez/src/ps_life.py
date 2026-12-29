"""PICK A SIDE v9: the held shots move (docs/rules-motion.md 2, 3, 5c, 7). install() last, after ps_hands_all.
Each shot: one move of the whole body, pose to pose (degrees about the feet, + to the right; height), then a hold that eases a little
further its own way; a blink each, never two together. No cycle, no sway, no camera on people; an insert gets one slow push.
The hands go with the body (the returned points are moved too); a line's box stays where it was put, only its tail follows."""
import math
K = {   # shot: who: [(second, degrees, height), ...]; two people never start on the same drawing
    "1.4": {"don": [(0.2, 0, 1), (0.33, 0, .985), (0.5, -1.6, 1.012), (0.75, -1.2, 1), (1.2, -1.2, 1), (1.45, .2, .985), (1.65, .1, 1)],
            "pam": [(1.95, 0, 1), (2.1, -1.4, .985), (2.25, -1.1, 1)], "mom": [(2.08, 0, 1), (2.22, -1.8, 1.012), (2.4, -1.4, 1)], "sofia": [(2.2, 0, 1), (2.35, 1.6, 1.01), (2.5, 1.2, 1)]},
    "2.1": {"don": [(0.85, 0, 1), (0.98, 0, .97), (1.12, 1.6, 1.015), (1.3, 1.2, 1)], "sofia": [(0.75, 0, .985), (0.95, 1.4, 1.01), (1.15, 1.1, 1)], "pam": [(0.8, 0, .975), (1.0, -1.6, 1.01), (1.2, -1.2, 1)], "mom": [(1.05, 0, 1), (1.2, -1.6, 1), (1.4, -1.2, 1)]},
    "2.2": {"don": [(0.93, 0, .97), (1.08, -1.5, 1.025), (1.25, -1.2, 1.01)]},
    "2.3": {"don": [(0.12, 0, .98), (0.3, 1.8, 1.01), (0.7, 2.6, 1), (1.1, 2.0, 1), (1.3, 2.4, .99), (1.6, 1.8, 1)]},
    "2.4": {"don": [(0.62, 0, 1), (0.75, 0, .985), (0.92, 2.0, 1.01), (1.1, 1.6, 1)], "pam": [(0.75, 0, .97), (0.9, -1.4, 1.012), (1.05, -1.1, 1)], "sofia": [(0.9, 0, 1), (1.05, -1.4, 1), (1.2, -1.1, 1)], "mom": [(1.0, 0, 1), (1.15, 1.2, 1), (1.3, 1.0, 1)]},
    "2.5": {"don": [(0.1, 0, .98), (0.3, 1.8, 1.015), (0.55, 1.4, 1), (0.95, 1.4, .99), (1.1, 2.6, 1.0), (1.4, 2.2, 1)], "pam": [(0.8, 0, 1), (0.95, 0, .985), (1.15, -1.8, 1.01), (1.35, -1.4, 1)]},
    "2.6": {"mom": [(0.3, 0, 1), (0.45, 0, .985), (0.65, -1.2, 1.012), (0.9, -1.0, 1), (1.15, -1.0, .985), (1.35, 1.1, 1.0), (1.6, .9, 1), (1.85, .9, .99), (2.0, 1.2, 1)]},
    "2.7": {"sofia": [(0.38, 0, .985), (0.55, -1.8, 1.01), (0.75, -1.4, 1)]},
    "2.9b": {"sofia": [(-19.95, 0, 1), (-19.80, 0, .982), (-19.62, 1.4, 1.008), (-19.45, 1.1, 1), (0.05, 0, 1), (0.18, 0, .985), (0.38, 1.3, 1.012), (0.6, 1.1, 1), (0.8, 1.1, .985), (0.98, -.9, 1.008), (1.2, -.7, 1)]},
    "2.10": {"don": [(0.08, 0, .985), (0.28, 2.2, 1.012), (0.5, 1.8, 1), (0.7, 2.2, 1)], "robot": [(1.0, 0, 1), (1.12, -1.6, .985), (1.3, -1.0, 1)]},
    "2.11": {"don": [(0.03, 0, .985), (0.2, 1.6, 1.015), (0.36, 1.2, 1)]},
    "3.1": {"robot": [(0.4, 0, .985), (0.58, -1.0, 1.01), (0.8, -.8, 1), (1.0, -.8, .99), (1.15, .6, 1), (1.3, .5, 1)], "don": [(0.6, 0, .985), (0.8, -1.8, 1.012), (1.0, -1.4, 1)],
            "mom": [(1.45, 0, 1), (1.58, 0, .985), (1.8, -2.4, 1.01), (2.05, -2.0, 1), (2.25, -2.0, .99), (2.4, 0.6, 1.004), (2.65, .4, 1)]},
    "3.4": {"don": [(0.55, 0, 1), (0.66, 0, .98), (0.82, -1.6, 1.015), (1.0, -1.2, 1)]},
    "3.6": {"don": [(0.15, 0, 1), (0.3, 0, .97), (0.48, -2.0, 1.015), (0.7, -1.6, 1), (0.95, -1.6, .975), (1.1, 1.6, 1.012), (1.3, 1.2, 1)]},
    "3.7": {"pam": [(0.1, 0, .99), (0.35, 1.5, 1.008), (0.6, 1.2, 1), (0.95, 1.2, .99), (1.2, -1.0, 1.005), (1.5, -.8, 1), (1.9, -.8, .985), (2.1, -1.2, 1.0)]},
    "5.3": {"robot": [(0.05, 0, .98), (0.22, -1.6, 1.015), (0.45, -1.2, 1), (0.9, -1.2, .985), (1.08, 1.0, 1.0), (1.2, .8, 1), (1.24, 0, 1), (2.75, 0, 1), (2.9, 0, .97), (3.08, 1.8, 1.02), (3.3, 1.4, 1)]},
    "5.4": {"don": [(0.0, 0, .985), (0.15, 1.6, 1.01), (0.3, 1.2, 1), (0.85, 0, 1), (2.2, 0, 1), (2.32, 0, .98), (2.5, -1.8, 1.015), (2.7, -1.4, 1)]},
    "5.6": {"pam": [(0.1, 0, .992), (0.35, 1.6, 1.006), (0.6, 1.3, 1), (1.1, 1.3, .994), (1.35, 2.2, 1.002), (1.7, 1.8, 1), (2.0, 1.8, .994), (2.2, 2.4, 1)], "sofia": [(1.72, 0, .985), (1.88, 1.6, 1.01), (2.1, 1.2, 1)]},
    "6.1": {"don": [(0.1, 0, .99), (0.45, -1.4, 1.012), (0.8, -1.1, 1), (1.1, -1.1, .988), (1.35, 1.4, 1.006), (1.7, 1.1, 1), (2.1, 1.1, .985), (2.35, -0.6, 1.004)]}}
STILL = {"1.1", "1.2a", "6.2", "5.2", "4.1", "4.2", "4.3", "5.7"}                       # the loop's join and the inserts; the photo ("photo") too
PUSH = {"2.8": (0, 1.0, .09, (250, 520)), "4.2": (.75, 2.2, .10, (300, 560)), "5.7": (.8, 1.4, .06, (270, 420)), "4.3": (1.2, 3.3, .07, (150, 420)), "2.1c": (0, .6, .05, (270, 470)),
        "4.1": (0, .6, .06, (270, 470)), "5.2": (0, 1.6, .07, (270, 470)), "5.7A": (0, 1.35, .05, (270, 520))}
# a line's box, still from its first drawing to its last; the tail alone follows the mouth ("up": the tail to the bare scalp or the antenna)
BOX = {("1.3", "Who invited you?"): (18, 507, 190, 585), ("1.4", "My father has a meeting. Without me."): (20, 270, 144, 468), ("5.3", "Welcome."): (266, 384, 438, 430, "up"), ("5.6", "Some draw lines. Others cross them."): (236, 587, 470, 665),
       ("6.1", "Everyone's with me."): (234, 575, 441, 653), ("3.1", "Smile. Recording."): (168, 446, 364, 519), ("3.1", "Chin up, Donnie."): (281, 241, 487, 289),
       ("3.3", "Public post? Human approval required."): (46, 340, 220, 496), ("3.4", "Approved."): (78, 258, 222, 306, "up"), ("3.7", "Some pose. Others notice."): (47, 360, 230, 438),
       ("2.3", "Pick a side."): (95, 297, 188, 375), ("2.5", "Pam. My general."): (80, 196, 205, 274, "up"), ("2.6", "I don't pick sides, Donnie."): (312, 300, 495, 378),
       ("2.9", "Border breach. One heel."): (150, 111, 360, 212, "up"), ("2.9b", "Diplomatic heel."): (28, 350, 231, 398), ("2.10", "And you?"): (357, 326, 492, 374), ("2.10", "Both."): (258, 241, 369, 287)}
BLINK = {"don": 0.95, "pam": 0.55, "sofia": 1.35, "mom": 9}                                                      # the first, seconds into a shot; then every ~2.7
NOD = {"1.4": (.5, .011), "3.4": (.6, .012), "2.3": (.6, .011), "2.5N": (.6, .011), "2.5": (.6, .011), "2.6": (.5, .009), "2.9b": (.6, .010), "2.10": (.6, .010), "3.1R": (.6, .011), "6.1E": (.6, .012)}                    # shot: degrees and height with the voice
SHUT = {"smug", "smile", "happy"}
EYE = {"don": ((-17, 17), 4, 11.5), "pam": ((-17, 17), 4, 11.0), "sofia": ((-17, 17), 4, 11.5)}


def ev(keys, t, end):
    """(degrees, height) at t; past the last key it eases 40 % further its own way over the rest of the shot"""
    if t <= keys[0][0]:
        return (keys[0][1], keys[0][2]) if keys[0][0] == 0 else (0.0, 1.0) if t < keys[0][0] - .12 else (0.0, 1 + (keys[0][2] - 1) * (t - keys[0][0] + .12) / .12)
    for (a, d0, h0), (b, d1, h1) in zip(keys, keys[1:]):
        if t <= b:
            u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return d0 + (d1 - d0) * u, h0 + (h1 - h0) * u
    a, d, h = keys[-1]; u = min(1, (t - a) / 1.0); return d * (1 + .9 * u), h + .006 * u


def lid(who, sid, t):
    if sid == "2.9b" and t < 0:                               # 2.9L: a blink on the way down to her heel
        u = t + 19.80; return (0.55, 1.0, 0.45)[min(2, int(u * 15 + 1e-6))] if 0 <= u < .19 else 0.0
    p = BLINK.get(who, 9); p += (sum(map(ord, sid)) % 5) * .11
    while p < 9:
        u = t - p
        if 0 <= u < .24:
            return (0.55, 1.0, 1.0, 0.45)[min(3, int(u * 15 + 1e-6))]
        p += 2.7
    return 0.0


def install():
    import ps_scenes as ps, ps_film as pf, ps_gem_hands as PG, don_ps as dp, pam_mf, speech, ps_holds, bb_life, kit
    SID, T, ON = PG.SID, PG.T, [0]; sf = ps.sp.sbc.sf; DSK, PSK = kit.PEOPLE["DON"]["skin"], pam_mf.SKIN

    def state(who):
        sid = SID[0]
        if sid in STILL or sid == "photo" or ON[0]:
            return None
        t = T[0]; ks = K.get(sid, {}).get(who); d, h = ev(ks, t, pf.DUR.get(sid, 1)) if ks else (0.0, 1.0)
        if sid in NOD:
            import ps_talk10; o = ps_talk10.OPEN.get(who, 0.0); d += NOD[sid][0] * o; h -= NOD[sid][1] * o      # v21: the voice in his body, not only in his mouth
        return d, h

    def moved(fn, k, who, x, f, s, face, returns_pair=True):
        st = state(who)
        if st is None:
            return fn()
        d, h = st; c = k.c; a = math.radians(d); c.save(); c.translate(x, f); c.rotate(a); c.scale(1 + (1 - h) * .6, h); c.translate(-x, -f); ON[0] += 1
        m = lambda p: (x + ((p[0] - x) * (1 + (1 - h) * .6)) * math.cos(a) - ((p[1] - f) * h) * math.sin(a), f + ((p[0] - x) * (1 + (1 - h) * .6)) * math.sin(a) + ((p[1] - f) * h) * math.cos(a)) + tuple(p[2:])
        try:
            r = fn(); o, hd = r if returns_pair else (r, None); q = lid(who, SID[0], T[0])
            if q and who in EYE and face not in SHUT:
                xs, dy, rr = EYE[who]
                for e in xs:
                    ex, ey = o["head"][0] + e * s, o["head"][1] + dy * s; bb_life.blink(c, (ex - rr * s, ey - rr * s, 2 * rr * s, 2 * rr * s), {"don": DSK, "pam": PSK}.get(who, sf.SKIN), q, lw=2.6 * s / .6)
        finally:
            ON[0] -= 1; c.restore()
        o = dict(o, hands=[m(v) for v in o["hands"]], head=m(o["head"])) if "hands" in o else o
        return (o, m(hd)) if returns_pair else o

    def wrap(name):
        f0 = getattr(ps, name)

        def f(k, where, *a, **kw):
            x, y = ps.at(where) if isinstance(where, str) else where; face = a[1] if len(a) > 1 else kw.get("face", "smile" if name == "sofia" else "neutral")
            return moved(lambda: f0(k, where, *a, **kw), k, name, x, y, ps.SC[name], face if name != "sofia" else "open")
        setattr(ps, name, f)
    for n in ("don", "pam", "mom", "sofia", "robot"):
        wrap(n)
    big0 = dp.don

    def big(k, x, feet, s, pose="stand", face="neutral", *a, **kw):
        if s < 1.4 or SID[0] != "6.1":
            return big0(k, x, feet, s, pose, face, *a, **kw)
        return moved(lambda: big0(k, x, feet, s, pose, face, *a, **kw), k, "don", x, feet, s, face, False)
    dp.don = big
    fg0 = ps.fg_56

    def fg_56(k):                                              # Pam and the blind in her hands together
        d, h = state("pam") or (0, 1); c = k.c; c.save(); c.translate(ps_holds.PAM56["x"], 1160); c.rotate(math.radians(d * .5)); c.scale(1, h); c.translate(-ps_holds.PAM56["x"], -1160); ON[0] += 1
        try:
            r = fg0(k); q = lid("pam", "5.6", T[0]); s = ps_holds.PAM56["s"]
            if q:
                for e in EYE["pam"][0]:
                    bb_life.blink(c, (r["pam"][0] + (e - 11) * s, r["pam"][1] + (4 - 11) * s, 22 * s, 22 * s), PSK, q, lw=4.4)
        finally:
            ON[0] -= 1; c.restore()
        X, Y, R = r["pam"]; a = math.radians(d * .5); x0 = ps_holds.PAM56["x"]; return {"pam": (x0 + (X - x0) * math.cos(a) - (Y - 1160) * h * math.sin(a), 1160 + (X - x0) * math.sin(a) + (Y - 1160) * h * math.cos(a), R)}
    ps.fg_56 = fg_56
    tag0 = ps.pss.price_tag; ps.pss.price_tag = lambda k, *a, **kw: None if SID[0] == '1.4' and T[0] >= pf.LOOK_14 - .05 else tag0(k, *a, **kw)   # 1.4b: a sliver of it at the edge
    shot0 = pf.shot_at

    def shot_at(sid, t):
        sh = shot0(sid, t)
        if sid in PUSH and "draw" in sh:
            a, b, amt, (cx, cy) = PUSH[sid]; u = max(0.0, min(1.0, (t - a) / (b - a))); z = 1 + amt * u; d0 = sh["draw"]

            def draw(k):
                k.c.save(); k.c.translate(cx, cy); k.c.scale(z, z); k.c.translate(-cx, -cy)
                try:
                    return d0(k)
                finally:
                    k.c.restore()
            if z > 1:
                sh = dict(sh, draw=draw)
        return sh
    pf.shot_at = shot_at
    dr0 = speech._draw

    def _draw(k, text, head, mouth=None, above=None, aim=None, mono=False, name=None, others=(), avoid=(), pin=None, safe=None):
        q = BOX.get((SID[0], text)); r = dr0
        if q is None or head is None:
            return dr0(k, text, head, mouth, above, aim, mono, name, others, avoid, pin, safe)
        box, over = q[:4], len(q) > 4; hx, hy, r = head; my = mouth[1] if mouth is not None else hy + .35 * r
        if over:
            tip = (above[0], above[1]) if above is not None else (hx, hy - 1.02 * r)
        else:
            tip = aim if aim is not None and (aim[0] - hx) * ((box[0] + box[2]) / 2 - hx) > 0 else (hx + (1 if (box[0] + box[2]) / 2 > hx else -1) * r * .82, my)
        kk = k if isinstance(k, speech.Ctx) else speech.Ctx(k, 0); tx = text.upper() if mono else text
        rows, size, font, _w, _h = speech._metrics(kk, tx, mono, box[2] - box[0] - (28 if mono else 20) - (30 if text.startswith("Border") else 0)); speech._paint(kk, box, tip, rows, size, font, mono); return box, tip
    speech._draw = _draw
