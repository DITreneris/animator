"""The Double Agent 15a part 2, the opening (30 Dec, Tomas: "pradzioj turi pasokti juosta ir trenkti donui i smakra"): the rake gag,
v2 after an outside audit of its stills (tape in one piece, the hit on the jaw, a hit stop, the head first and the body late, the one hair).
  0.0   his shoe comes down on the free end of the tape at 0.10 s; it pulls tight, the roll dips and swings up round his heel
  0.1t  close on him: he sees it come (two drawings), KLOK on the chin (held two), the head thrown back 23 degrees, the body two
        drawings later and only 11, the shoes flat on the floor; his one hair stands straight up; round eyes; he sways back a
        little too far, shuts his eyes, opens them furious and the hair curls again; then 0.2: "Nobody crosses this line."
Opt-in: ON[0] (da_beat15.tables, 15a2 only)."""
import math

ON = [False]
LEN0, LEN1 = 7 / 30.0, 0.8
LAND, DROP = .10, 100                                        # 0.0: the shoe lands; how high it starts
HIT = 4 / 30.0                                               # in 0.1t
REF = [(0, 1.5, -.165, .05)]
DON = [(0, 91, None, 0), (4, 60, 37, 0), (12, 57, None, 0), (20, 109, None, 0), (22, 40, 69, 0)]
CUES0 = [(LAND, "thk", .7), (LAND + .02, "zip", .45)]
CUES1 = [(0.0, "fwip", .5), (HIT, "klok", 2.0), (HIT + .2, "ting", .16)]
#        drawing: torso, squash, head turn, head up, hair straight 0..1, hair's sway
KEYS = {0: (.04, 1, .02, 0, 0, 0), 1: (.05, 1, .05, 0, 0, 0), 2: (.02, .965, -.13, 8, 1, 0), 3: (0, .965, -.15, 9, 1, 2), 4: (-.03, 1, -.40, 6, 1, 10),
        5: (-.14, 1, -.42, 4, 1, 14), 6: (-.19, 1, -.20, 2, 1, -10), 7: (-.13, 1, .02, 1, .97, 12), 8: (-.03, 1, .14, 0, .97, -12), 9: (.09, 1, .12, 0, .95, 8),
        10: (.03, 1, .02, 0, .95, 0), 11: (.05, .985, .06, 0, 0, 0)}
RS = 1.25
HEAD = [None]                                                # (turn, up) of his head round the neck while he is drawn
_K = {}


def heel(t, hx, fl, rx, rs):
    """0.0 on this film's clock: (the insert's old time, None or (the roll's middle, its turn, u))"""
    if t < LAND:
        return t * .35 / LAND, None
    u = (t - LAND) / (LEN0 - LAND); r = 19 * rs; L = rx - hx
    dip = 7 * math.sin(math.pi * min(1, u / .35)) if u < .35 else 0.0       # pulled tight: it dips first
    q = max(0.0, (u - .3) / .7); th = math.radians(68) * q * q; a0 = math.atan2(r - 8, L); R = math.hypot(L, r - 8)
    return .36, (hx + R * math.cos(a0 + th) - (4 if u < .35 else 0), fl - 8 - R * math.sin(a0 + th) + dip, 2.4 * q, u)


def zip_(sr=48000):
    import numpy as np
    n = int(.11 * sr); t = np.arange(n) / sr; r = np.random.default_rng(15).standard_normal(n)
    return r * (.35 + .65 * (np.sin(2 * np.pi * (90 * t + 900 * t * t)) > 0)) * np.minimum(1, t / .01) * np.exp(-((t - .08) / .05) ** 2)


def klok(sr=48000):
    import numpy as np
    t = np.arange(int(.22 * sr)) / sr
    return np.sin(2 * np.pi * 820 * t) * np.exp(-t * 38) + .7 * np.sin(2 * np.pi * 1310 * t) * np.exp(-t * 55) + .9 * np.sin(2 * np.pi * 120 * t) * np.exp(-t * 30)


def ting(sr=48000):
    import numpy as np
    t = np.arange(int(.45 * sr)) / sr
    return (np.sin(2 * np.pi * 2350 * t) + .4 * np.sin(2 * np.pi * 3530 * t)) * np.exp(-t * 9) * np.minimum(1, t / .003)


def fwip(sr=48000):
    import numpy as np
    n = int(.13 * sr); t = np.arange(n) / sr; r = np.random.default_rng(16).standard_normal(n); u = t / .13
    return (.75 * np.sin(2 * np.pi * (420 * t + 4200 * t * t)) + .3 * r) * u ** 1.5 * np.minimum(1, (1 - u) / .06)


FX = {"fwip": fwip, "zip": zip_, "klok": klok, "ting": ting}


class _head_free:
    """kit.person with a joint at the neck, and his boom and one hair drawn with it: for this shot's drawings only"""
    def __init__(self, turn, up, straight, sway):
        self.q = turn, up, straight, sway

    def __enter__(self):
        import inspect
        import don_ps
        import kit
        if "code" not in _K:
            s = inspect.getsource(kit.person); a = "    hy = body_top - 44\n"; b = "    c.restore()\n    head = (x, feet + hy * s)\n"
            assert s.count(a) == 1 and s.count(b) == 1
            s = s.replace(a, a + "    c.save(); c.translate(0, hy + 44); c.rotate(_HEAD15[0]); c.translate(0, -hy - 44 - _HEAD15[1])\n").replace(b, "    c.restore()\n" + b)
            ns = {}; exec(compile(s, "<person, a neck>", "exec"), kit.__dict__, ns); _K["code"] = ns["person"].__code__
        turn, up, straight, sway = self.q; self.kit, self.old = kit, kit.person.__code__
        kit._HEAD15 = turn, up; kit.person.__code__ = _K["code"]; self.sb = don_ps.sb; self.signs = self.sb.don_signs

        def signs(k, head, s, mic, hair):
            c = k.c; c.save(); c.translate(*head); c.scale(s, s); c.translate(0, 44); c.rotate(turn); c.translate(0, -44 - up)
            c.set_line_cap(1); c.save(); c.translate(47, 10); c.rotate(-.5 * turn); c.translate(-47, -10)            # the boom whips after the head
            for w, col in ((6, kit.INK), (3.2, (0.45, 0.45, 0.50))):
                c.set_source_rgb(*col); c.set_line_width(w); c.new_path(); c.move_to(47, 10); c.curve_to(58, -4, 58, -26, 52, -40); c.stroke()
            kit.ellipse(k, 52, -40, 6.5, 5, (0.12, 0.12, 0.14), 711, shadow=False, lw=1.6); c.restore()
            big = self.sb.SET4[0]; hs = 1.7 if big else 1.0; g = lambda a, b: a + (b - a) * straight
            P = [(2, -50), (0, -50 - 14 * hs), (14 * hs, -50 - 20 * hs), (12 * hs, -50 - 10 * hs), (10 * hs, -50 - 4 * hs), (4 * hs, -50 - 8 * hs), (8 * hs, -50 - 12 * hs)]
            Q = [(2, -50)] + [(2 + sway * (j / 6.0) ** 2, -50 - 9.5 * hs * .9 * j) for j in range(1, 7)]
            P = [(g(p[0], q[0]), g(p[1], q[1])) for p, q in zip(P, Q)]
            c.set_source_rgb(*kit.INK); c.set_line_width(4.6 if big else 2.4); c.new_path(); c.move_to(*P[0])
            c.curve_to(*P[1], *P[2], *P[3]); c.curve_to(*P[4], *P[5], *P[6]); c.stroke(); c.set_line_cap(0); c.restore()
        self.sb.don_signs = signs

    def __exit__(self, *e):
        self.kit.person.__code__ = self.old; self.sb.don_signs = self.signs


def cast(t):
    import cairo
    import da_anim_s1 as A
    import da_anim_s3 as S3
    import da_layouts as L
    import da_parts15 as P5
    import kit
    n = min(max(KEYS), int(round(A.drawn(t + 1e-4) * 15))); lean, sq, turn, up, straight, sway = KEYS[n]

    def go(k_):
        h, c = {}, k_.c
        S3.declare((("don", "L", "quiet", "quiet"), ("don", "R", "quiet", "quiet")), k_)
        x, f = S3.MARKS["don_peek"]; x += P5.DON_X; s = A.SC["don"]
        L.DON_FEET[0] = (x, f); L.shadow(k_, x, f + 2, 36)
        c.save(); c.transform(cairo.Matrix(1, 0, -lean, sq, lean * f, f * (1 - sq)))        # he leans over shoes that stay flat
        with _head_free(turn, up, straight, sway):
            o = A.rig_hands(k_, lambda kk, a4: L.dp.don(kk, x, f, s, a4, "shock", (1, 0.2), chin=1, knee=0.0, hands=False), s, {})
        L.don_shoes(k_, x, f, s)
        hx, hy, r = A._head(o, "don"); R0 = 50 * s
        c.save(); c.translate(hx, hy + 44 * s); c.rotate(turn); c.translate(0, -(44 + up) * s)
        at = c.user_to_device(R0 * .22, R0 * .99); c.restore(); c.restore()
        chin = c.device_to_user(*at); h["don"] = (hx, hy, r)
        ox, oy = x + 26 * s, f - 4; rr = 19 * RS                                             # the tape's end under his shoe; the roll's radius
        hit = (chin[0] + 7, chin[1] + rr * .84 - 13); R = math.hypot(hit[0] - ox, hit[1] - oy); a1 = math.atan2(oy - hit[1], hit[0] - ox)
        if n < 2:                                               # up its arc
            a = math.radians((40, 68)[n]); C = (ox + R * math.cos(a), oy - R * math.sin(a))
            c.set_source_rgba(1, 1, 1, .8); c.set_line_width(3.2); c.set_line_cap(1)
            for d in (-13, 0, 13):
                c.new_path(); c.arc(ox, oy, R + d, -(a - .15), -(a - .38)); c.stroke()
            c.set_line_cap(0); on = True
        elif n < 4:
            C, on = hit, True
        else:
            v = (n - 3) / 15.0; C, on = (hit[0] + 26 + 420 * v, hit[1] - 1150 * v), False
        rim = lambda g: (C[0] + rr * .9 * math.cos(g), C[1] + rr * .9 * math.sin(g))
        if on:                                                  # one piece: from under his shoe into the roll's rim
            g = math.atan2(oy - C[1], ox - C[0]); e = rim(g); b = 8 if n < 2 else 5
            q = [(ox, oy)] + [(ox + (e[0] - ox) * u + b * math.sin(math.pi * u) * math.sin(-g), oy + (e[1] - oy) * u + b * math.sin(math.pi * u) * math.cos(g)) for u in (.2, .4, .6, .8)] + [e]
            L.tape_strip(k_, q, w=10.0)
        elif C[1] > hy - 520:
            e = rim(math.pi / 2); L.tape_strip(k_, [e, (e[0] - 9, e[1] + 16), (e[0] - 13, e[1] + 34), (e[0] - 8, e[1] + 52), (e[0] - 14, e[1] + 72)], w=9.0)
        if C[1] > hy - 520:
            c.save(); c.translate(*C)
            if n in (2, 3):
                c.scale(1.14, .84)
            c.scale(RS, RS); L.roll_at(k_, 0, 18, rot=n * 1.4); c.restore()
        if n in (2, 3):                                         # the hit: short, round the jaw
            c.set_source_rgb(*kit.INK); c.set_line_width(4.0); c.set_line_cap(1)
            for d in (-48, -20, 8, 172):
                v = math.radians(d); a, b = (46, 60) if n == 2 else (52, 62)
                c.new_path(); c.move_to(hit[0] + math.cos(v) * a, chin[1] + 6 + math.sin(v) * a); c.line_to(hit[0] + math.cos(v) * b, chin[1] + 6 + math.sin(v) * b); c.stroke()
            c.set_line_cap(0)
        return h
    return go


def surface(t):
    import da_split as D
    from da_motion import frame
    return frame(cast(t), D._CAM["3.4"][0], tag=True, clips=20, office=dict(client="stand", sofia=True))
