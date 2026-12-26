"""DADDY'S HOME loop 1: the work frames for the four Runway gags (plan section 8, Tomas 23 Dec), first and last picture of each,
drawn by the film's own code. Nothing here is generated.
  python3 dh_loop1_rw.py OUT_DIR   -> g1_first.png, g1_last.png .. g4_last.png, 1080x1920
  G1 0.2b the seat falls, G2 7.2a'' POP, G3 7.2b the filter lands, G4 8.2'-8.2''' Mom wipes"""
import inspect
import math
import os
import sys

import cairo

import bp_leg_side as side
import dh_cast as dc
import dh_don_faces as DF
import dh_loop1 as L
import dh_office as O
import dh_props as dp
import dh_scenes as ds
import kit

O.CAMS["B2"] = ((448.6, 346.2, 3.40), "7.2b, 7.3: closer")
O.CAMS["J2"] = ((417.6, 402, 2.42), "8.2 closer")
TAN = (0.86, 0.70, 0.44)


def brush(k, x, y, s=1.0, ang=0.0, seed=1760):
    """The coffee machine brush: an orange grip, a steel ferrule, one round head of bristles (the comb of v1 read as a comb)."""
    c = k.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    kit.rect(k, -20, -3.5, 27, 7, (0.95, 0.52, 0.12), seed, shadow=False, lw=1.4)
    kit.rect(k, 7, -3.6, 5, 7.2, dc.STEEL_D, seed + 1, shadow=False, lw=1.4)
    c.move_to(12, -4); c.curve_to(14, -9, 27, -10, 28, 0); c.curve_to(27, 10, 14, 9, 12, 4); c.close_path()
    c.set_source_rgb(*TAN); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke()
    c.set_line_width(0.7); c.set_line_cap(1)
    for a in (-0.7, -0.35, 0.0, 0.35, 0.7):                 # the bristles, out from the ferrule
        c.move_to(13.5, a * 4); c.line_to(13.5 + 11.5 * math.cos(a), 10 * math.sin(a)); c.stroke()
    c.restore()


def legs_on():
    """Don standing: two trouser legs and shoes on the floor (rules-legs: bp_leg_side.front); the film's block had none"""
    don0 = ds.sb.don

    def don(k, x, feet, s=0.60, *a, **kw):
        if s < 0.4 or L.GH.SHOT[0] not in LEGS:
            return don0(k, x, feet, s, *a, **kw)
        r = []
        side.front(k, x, feet, s, "don", "contact", lambda k_, x_, f_, s_: r.append(don0(k_, x_, f_, s_, *a, **kw)))
        return r[0]
    ds.sb.don = don


LEGS = {"0.2c", "7.3", "8.2", "8.2''"}


def sheet_on_floor(k, x, y):
    c = k.c; c.save(); c.translate(x, y); c.transform(cairo.Matrix(1, 0.05, -0.55, 0.42, 0, 0)); c.scale(0.62, 0.62)
    kit.rect(k, -40, -17, 80, 34, (0.99, 0.98, 0.92), 2212, lw=1.8)
    for i, w in enumerate(dp.NOTE[0][:2]):
        dp._T(c, w, 0, (-2, 12.5)[i], dp.NOTE[0][2])
    c.restore()


def shot(sid, i, cam=None, face=None, **kw):
    keep = DF.SHOTS.get(sid)
    if face is not None:
        DF.SHOTS[sid] = [(0, face, 0)]
    try:
        return L.frame(sid, i, 2, setup=cam)[0]
    finally:
        DF.SHOTS[sid] = keep


def patched(obj, name, fn, call):
    keep = getattr(obj, name); setattr(obj, name, fn(keep))
    try:
        return call()
    finally:
        setattr(obj, name, keep)


def g2(last):
    """POP, by the Runway rules (lessons 300, pack rule 3-4): the tap, the hand, the lamp, the coffee and the steam stay in code.
    Runway gets the burst, the filter and the note only: the machine is dead in both pictures."""
    over = dict(L.OVER); mach = dp.coffee_machine; src = inspect.getsource(sys.modules["dh_props"]).split("def coffee_machine")[1]; src = "def coffee_machine" + src.split("\ndef ")[0]

    def machine(k, x, base, s=1.0, state="broken", **kw):
        e = dict(vars(dp))
        if last:
            assert src.count('if state == "broken":') == 1; exec(src.replace('if state == "broken":', "if False:"), e)
        return (e["coffee_machine"] if last else mach)(k, x, base, s, state="broken", **kw)
    L.OVER["7.2a'"] = (lambda k, *a: sheet_on_floor(k, 800, 462)) if last else (lambda k, *a: dp.wet_filter(k, L.MX + 38 * L.MS, L.MB - 143 * L.MS, 0.55 * L.MS, 0.0))
    dp.coffee_machine = machine
    try:
        return shot("7.2a'", 0)
    finally:
        L.OVER.update(over); dp.coffee_machine = mach


def g3(last):
    if last:
        return shot("7.3", 6, "B2")
    move = lambda f: lambda k, x, y, s=1.0, a=0.0, **kw: f(k, x + 28, y + 14, s, -0.9, **kw)
    return patched(dp, "wet_filter", move, lambda: shot("7.3", 0, "B2", face=75))


def g4(last, hold=True):
    """Mom's wipe, one hand and one job (Runway rules): the lick and the filter's way down are ours (8.2, 8.2'); in both pictures her
    thumb is on his forehead and the filter in her other hand. First: the coffee is there; last: it is gone."""
    none = lambda f: lambda *a, **k: None; don0 = ds.sb.don
    src = SRC.setdefault(0, SRC.get(0) or inspect.getsource(L.T._s6_thumb)).replace("(1, 1, 1, 0.9)", "(1, 1, 1, 0)")      # no wet shine, no marks: Runway would copy them

    def don(k, *a, **kw):
        d = don0(k, *a, **kw); c = k.c; c.save(); hx, hy = d["head"]
        if last:                                             # only the drop on his sleeve stays
            c.rectangle(hx - 400, hy + 28, 800, 400); c.clip()
        dp.coffee_run(k, d["head"], 0.60); c.restore(); return d
    if not hold:                                             # her other hand hangs (Gemini's, canon rest_L), the filter lies on the floor
        src = src.replace("    dp.wet_filter(k, MOM6[0] - 34, F - 86, 0.6, 0.4)", "    pass")
    ds.sb.don = don; g = dict(vars(ds)); exec(src, g); g["_lines"] = none(0); L.T._s6_thumb = g["s6_thumb"]
    try:
        HOLD[0] = hold; s = patched(ds, "_lines", none, lambda: shot("8.2''", 4, "J2", face=38 if last else 205))
    finally:
        HOLD[0] = True
        ds.sb.don = don0
    if not hold:
        x, y, z = O.CAMS["J2"][0]; c = cairo.Context(s); c.scale(2, 2); c.translate(270, 480); c.scale(z, z); c.translate(-x, -y)
        c.set_source_rgba(0.1, 0.08, 0.06, 0.18); c.save(); c.translate(381, 509); c.scale(24, 4.5); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
        dp.wet_filter(kit.Ctx(c, 0), 380, 507, 0.52, -0.12); return s
    c = cairo.Context(s); c.set_source_rgb(*kit.INK); c.set_line_width(5.2); c.set_line_cap(1)         # her elbow's outline: kit.arm leaves the round joint without one
    c.move_to(27, 849); c.curve_to(22, 862, 28, 878, 39, 886); c.stroke()
    return s


SRC, HOLD = {}, L.HOLD82
KEYS = {"g1_first": lambda: shot("0.2a'", 2), "g1_last": lambda: patched(ds, "_lines", lambda f: lambda *a, **k: None, lambda: shot("0.2b", 7)), "g2_first": lambda: g2(0), "g2_last": lambda: g2(1),
        "g3_first": lambda: g3(0), "g3_last": lambda: g3(1), "g4_first": lambda: g4(0), "g4_last": lambda: g4(1), "g4n_first": lambda: g4(0, False), "g4n_last": lambda: g4(1, False)}


def install():
    L.V5.dc.brush = dc.brush = brush; legs_on()


if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); L.BUB[0] = False; install()
    for n in sys.argv[2:] or KEYS:
        KEYS[n]().write_to_png("%s/%s.png" % (out, n)); print(n, flush=True)
