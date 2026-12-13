"""ANIMATION v5 of "Raises for Everyone" (13 Dec): M1, joke A, the canon office, the cloth, Don's note.
On top of v4 (tg_anim4.py, unchanged and frozen), with every v5 layer switched on by tg_v5 on import:
  0-2.6  joke A (tg_a5): the slap launches a turkey leg, Don catches it without looking (Tomas: A, then O4, board
         v8b "tinka"); it replaces v4's cold open and the rest of shot 1. Panel boundaries after 2.6 are v4's
  s9     tg_s9_5 (B, Tomas "good"): no hand gesture, a soft look at Don, then the stare and her line
  turkey one leg from A on (Don has caught the other), none after the s8a tear (v4: two, then one)
  note   Don's sticky note on the form wherever the form is (the table, the s2 insert, the s11b signed form, the tail)
  tail   the stamped form, a fresh form with Don's note drops onto it, then A's frame 0 (the loop seam: the turkey whole
         again, the form back on the table)
Module protocol for engine_v / engine_hd: PANELS, DURATION, RAW_T, shake. Loaded once per process (it patches on
import); tg5_regress's LEAK worker undoes it with tg_v5.disable()."""
import math

import cairo
from kit import Ctx, clamp, ease
import tg_v5
tg_v5.enable()
import tg_anim4 as a4
import tg_anim3 as m3
import tg_anim as ta
import tg_animatic as an
import tg_set as ts
import tg_sb as sb
import tg_a5 as A
import tg_s9_5 as S9
import tg_props5 as tp
import tg_wide5 as W

V = "v5"
SHIFT = 1.0                                     # Tomas 13 Dec ("00:02 per daug teksto", A+C): the form insert 1.3 -> 2.3 s
S2_T0, S2_T1 = 2.6, 2.6 + 1.3 + SHIFT           # the bare form first, then Don's note pops on (NOTE_AT) with his
NOTE_AT = 0.8                                   # "Sign here."; everything after the insert runs SHIFT later
DURATION = round(a4.DURATION + SHIFT, 3)
RAW_T = 0.0
A_END = A.DUR                                   # 2.6: A ends where v4's shot 1 ends
assert abs(a4.PANELS[1][1] - A_END) < 1e-6, "A must end on v4's s1/s2 boundary"
TAIL_T0 = a4.PANELS[-1][0]
TAIL_CUT = 0.42                                 # as v4: the drop, then frame 0 held to the seam


def _times(shift=0.0):
    for m in (a4, m3, ta, an):
        m.RAW_T = RAW_T - shift


# ---------------------------------------------------------------- the turkey: one leg fewer from A on
def _legs_minus(fn):
    def panel(k, t, tl):
        table0 = ts.table

        def table(k_, legs=2, *a, **kw):
            return table0(k_, max(0, legs - 1), *a, **kw)
        ts.table = table
        import tg_canon
        tg_canon.CUR_PANEL[0] = fn.__name__
        try:
            _times(0.0 if t < S2_T1 else SHIFT)
            fn(k, t, tl)
        finally:
            ts.table = table0
            tg_canon.CUR_PANEL[0] = None
    panel.__name__ = fn.__name__
    return panel


# ---------------------------------------------------------------- joke A
def _a_draw(k, t, tl):
    c = k.c
    dt, don0 = W.lips_on(t)                     # his line starts at 1.50, inside A (to 1.60): his lips with it
    c.save(); ts.with_cam(c, A.CAM)
    try:
        A.draw(k, tl)
    finally:
        c.restore()
        dt.don = don0


_a_wrapped = ta.wrap(_a_draw)                   # v4's look: the steam, the slap punch at 0.10-0.30, the vignette


def a_panel(k, t, tl):
    _times()
    _a_wrapped(k, t, tl)


_wide_wrapped = ta.wrap(W.wide)


def wide_panel(k, t, tl):
    """b (Tomas 13 Dec): the party's wide from W.A_CUT to 2.6, no bubble."""
    _times()
    _wide_wrapped(k, t, tl)


# ---------------------------------------------------------------- s9: tg_animatic's retiming, v2's look, v4's move
def _s9_panel():
    for t0n, t1n, fn, sh, v1 in an.TIMED:
        if fn.__name__ == "s9_v3":                    # tg_sb's PANELS: _shift(s9_v3, 0.6), then tg_animatic's retiming
            g = an._wrap(t0n, t1n, sb._shift(S9.s9_v3, 0.6), sh, v1)
            break
    else:
        raise AssertionError("no s9 in tg_animatic.TIMED")
    t0, t1, _ = a4.PANELS[a4.NAMES.index("s9")]
    return a4.cam("s9", t0, t1, ta.wrap(g))


# ---------------------------------------------------------------- s11b: the note small in the corner, the stamp on top
def _note_signed(fn):
    def panel(k, t, tl):
        tp.NOTE_NOW[0] = tp.NOTE_ON_SIGNED
        try:
            fn(k, t, tl)
        finally:
            tp.NOTE_NOW[0] = tp.NOTE_ON_INSERT
    panel.__name__ = fn.__name__
    return panel


# ---------------------------------------------------------------- the tail
def _dropped_form(k, dx, dy, rot):
    m3.form_only(k, dx=dx, dy=dy, rot=rot)
    c = k.c
    x, y, size, ang = tp.NOTE_ON_INSERT
    c.save(); c.translate(270 + dx, 470 + dy); c.rotate(rot); c.translate(-270, -470)
    tp.sticky_note(k, x, y, size, ang)
    c.restore()


def tail(k, t, tl):
    _times()
    if tl >= TAIL_CUT:                          # frame 0, on unboiled paper: the seam
        c = k.c                                 # engine_v pushes every panel 1 + 0.03 tl/d: undone here (as v3's tail)
        pe = 1 + 0.03 * (tl / (a4.DURATION - TAIL_T0))     # the tail panel's own length (0.65)
        c.save(); c.translate(270, 480); c.scale(1 / pe, 1 / pe); c.translate(-270, -480)
        a_panel(Ctx(c, 0), 0.0, 0.0)
        c.restore()
        return
    last = ta.PANELS[-1]
    _note_signed(last[2])(k, m3.D0 - 0.02, last[1] - last[0] - 0.02)   # the stamped form (note in its corner)
    e = ease(clamp(tl / 0.30))
    _dropped_form(k, 40 * (1 - e), -1100 * (1 - e), 0.25 * (1 - e) + 0.02 * math.sin(tl * 40) * (1 - e))


def shake(t):
    if t < S2_T1:
        return 0 if t < A_END else a4.shake(min(t, S2_T0 + 1.29))   # A has its own jolt; the insert's v4 shake
    return a4.shake(t - SHIFT)


def _shifted(fn):
    """a v4 panel after the insert, run on its own clock: film t - SHIFT (the sound moves with it, sound_tg_v5)."""
    def panel(k, t, tl):
        global RAW_T
        raw = RAW_T
        RAW_T = raw - SHIFT
        try:
            fn(k, t - SHIFT, tl)
        finally:
            RAW_T = raw
    panel.__name__ = fn.__name__
    return panel


def _s2_panel(fn0):
    """the insert held 2.3 s: v4's s2 (clamped to its last drawing by tg_animatic past 3.9), v4's push over the
    longer shot, Don's note popping on at NOTE_AT"""
    t0, t1 = S2_T0, S2_T1
    for t0n, t1n, fn, sh, v1 in an.TIMED:
        if fn.__name__ == "s2":
            g = an._wrap(t0n, t1n, fn, sh, v1)
            break
    cam = a4.cam("s2", t0, t1, ta.wrap(g))

    def panel(k, t, tl):
        tp.NOTE_POP[0] = tl - NOTE_AT
        try:
            _times()
            cam(k, t, tl)
        finally:
            tp.NOTE_POP[0] = None
    panel.__name__ = "s2"
    return panel


_n = a4.NAMES
PANELS = [(0.0, W.A_CUT, a_panel), (W.A_CUT, A_END, wide_panel)]
for (t0, t1, fn), name in zip(a4.PANELS, _n):
    if name in ("cold", "s1"):
        continue
    if name == "s2":
        PANELS.append((S2_T0, S2_T1, _legs_minus(_s2_panel(fn))))
        continue
    a, b = t0 + SHIFT, t1 + SHIFT
    if name == "s11b":
        PANELS.append((a, b, _legs_minus(_shifted(_note_signed(fn)))))
    elif name == "tail":
        PANELS.append((a, b, _shifted(tail)))
    elif name == "s9":
        PANELS.append((a, b, _legs_minus(_shifted(_s9_panel()))))
    else:
        PANELS.append((a, b, _legs_minus(_shifted(fn))))
assert PANELS[-1][1] == DURATION and all(abs(PANELS[i][1] - PANELS[i + 1][0]) < 1e-9 for i in range(len(PANELS) - 1))
