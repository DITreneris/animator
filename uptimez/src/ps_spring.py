"""PICK A SIDE v22 (Tomas 29 Dec, /grill-me, pick 4A): Don's one hair and the boom of his headset swing after his body and settle
(docs/rules-motion.md 3: hair 3-5 frames after the torso, a loose spring). Everybody else stays a cut-out. The rest pose is untouched,
so the loop's join (1.1 at 0, 6.2) is the same drawing. install() after ps_life."""
import math
CURL = dict(hz=2.5, z=.15, g=13.0, h=620.0, cap=40)          # swings a second, damping, degrees per degree of lean, per unit of height
BOOM = dict(hz=4.0, z=.28, g=4.0, h=190.0, cap=11)
KICKS = {"1.1": ((.50, 260), (.86, -300), (1.26, 300), (1.52, -300)), "2.2": ((.06, 200), (.40, -260), (.96, 240), (1.28, -240)), "1.4": ((.52, -160),)}   # degrees a second, where no lean is written
_S = {}


def curve(sid, p):
    import ps_life as L, ps_film as pf
    k = (sid, p["hz"])
    if k not in _S:
        n = 120; end = max(pf.DUR.get(sid, 1), 1) + 1; ks = L.K.get(sid, {}).get("don"); w = 2 * math.pi * p["hz"]; x = v = 0.0; out = []; dt = 1.0 / n; q = lambda t: L.ev(ks, t, end) if ks and t >= 0 else (0.0, 1.0)
        for i in range(int(end * n)):
            t = i * dt; (a0, h0), (a1, h1), (a2, h2) = q(t - 4 * dt), q(t), q(t + 4 * dt); acc = lambda m, o, r: (m - 2 * o + r) / (4 * dt) ** 2
            f = -w * w * x - 2 * p["z"] * w * v - p["g"] * acc(a0, a1, a2) - p["h"] * acc(h0, h1, h2); v += f * dt
            for at, kick in KICKS.get(sid, ()):
                if at <= t < at + dt:
                    v += kick * p["g"] / CURL["g"]
            x += v * dt; out.append(p["cap"] * math.tanh(x / p["cap"]))
        _S[k] = out
    return _S[k]


def at(p):
    import ps_gem_hands as PG
    if PG.SID[0] in ("photo", None) or PG.T[0] < 0:
        return 0.0
    c = curve(PG.SID[0], p); return math.radians(c[max(0, min(len(c) - 1, int(PG.T[0] * 120)))])


def install():
    import fs_storyboard as sb
    s0 = sb.don_signs

    def don_signs(k, head, s, mic, hair):
        a, b = at(CURL), at(BOOM)
        if hair != "up" or mic == "down" or abs(a) < .002 and abs(b) < .002:
            return s0(k, head, s, mic, hair)
        from kit import INK, ellipse
        c = k.c; c.save(); c.translate(*head); c.scale(s, s); c.set_line_cap(1); c.save(); c.translate(47, 10); c.rotate(b); c.translate(-47, -10)
        for w, col in ((6, INK), (3.2, (0.45, 0.45, 0.50))):
            c.set_source_rgb(*col); c.set_line_width(w); c.new_path(); c.move_to(47, 10); c.curve_to(58, -4, 58, -26, 52, -40); c.stroke()
        ellipse(k, 52, -40, 6.5, 5, (0.12, 0.12, 0.14), 711, shadow=False, lw=1.6); c.restore()
        hs = 1.7 if sb.SET4[0] else 1.0; c.translate(2, -50); c.set_source_rgb(*INK); c.set_line_width(4.6 if sb.SET4[0] else 2.4); r = lambda x, y: (lambda q: (x * math.cos(q) - y * math.sin(q), x * math.sin(q) + y * math.cos(q)))(a * min(1.35, .35 + .05 * math.hypot(x, y)))      # it bends: the tip further than the root
        P = [(-2, -14 * hs), (-2 + 14 * hs, -20 * hs), (-2 + 12 * hs, -10 * hs), (-2 + 10 * hs, -4 * hs), (-2 + 4 * hs, -8 * hs), (-2 + 8 * hs, -12 * hs)]; P = [r(*p) for p in P]
        c.new_path(); c.move_to(0, 0); c.curve_to(*P[0], *P[1], *P[2]); c.curve_to(*P[3], *P[4], *P[5]); c.stroke(); c.set_line_cap(0); c.restore()
    sb.don_signs = don_signs
