"""Mandatory Fun v6: v5 (mf_anim5, unchanged) with the s11 yank remade (Tomas 11 Dec, /grill-me): Pam is the anchor,
a two-shot, two tugs, her glasses slide, Don's take on landing, the chain swings out, everyone breathes
(mf_yank.YANK_V6). Module protocol for engine_v: PANELS, DURATION, RAW_T, shake."""
import mf_anim5 as _v5
import mf_anim4 as _v4
import mf_yank as yk
import mf_sb as sb
import pam_mf as pm

yk.YANK_V6[0] = True
yk.DURATION = 5.2                       # mf_sb.s11 runs the yank over the whole shot


def _pam_s11():
    return sb.scr(yk.CAM_NOW, sb.X["pam"], sb.SEAT + pm.HY - 30)


_v4.pam_s11 = _pam_s11                   # the punch-in on "So... dinner?" finds her under the two-shot camera

V = "v6"
RAW_T = 0.0


def _fwd(fn):
    def g(k, t, tl):
        _v5.RAW_T = RAW_T
        return fn(k, t, tl)
    g.__name__ = fn.__name__
    return g


import math
import mf_set as ms

EXTRA = 1.0                              # s12 is 1 s longer: the take after the robot's line (Tomas 11 Dec, A/A/A)
_I12 = _v5.NAMES.index("s12")
S12_0, S12_1 = _v5.PANELS[_I12][0], _v5.PANELS[_I12][1]
LINE_END = 3.13                          # the robot's line ends (film tl in s12; mf_visemes_v1 ROB + the 1.5 s open)


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _s12_ovr(ft):
    o = {         "bubble": ft < LINE_END + 0.12, "beam": ft < LINE_END + 0.12}   # off with the line: not over her face
    beats = [(3.45, "neutral", (-1, 0), -3.0), (3.67, "neutral", (1, 0), 3.0), (3.87, "neutral", (-1, 0), -3.0),
             (4.05, "neutral", (0, 0.3), -5.0), (4.10, "snap", (0, 0), 5.0)]
    for t0, face, look, lean in beats:                 # the double take: robot, Pam, robot, a dip, Pam (wide eyes)
        if ft >= t0:
            o.update(don_face=face, look=look, lean=lean)
    if ft >= 4.10:
        o["lean"] = 5.0 - 2.0 * _ease((ft - 4.10) / 0.2)
    return o


def _s12(fn):
    def g(k, t, tl):
        ft = t - S12_0
        sb.S12_OVR.clear(); sb.S12_OVR.update(_s12_ovr(ft))
        _v5.RAW_T = min(RAW_T, S12_1 - 1e-3)
        tc = min(t, S12_1 - 1e-3)
        e = _ease((ft - LINE_END - 0.05) / 0.4)          # the push in, after the line
        px, py = ms.to_screen(sb.CAM12, (sb.X["don"] + sb.X["pam"]) / 2, sb.SEAT + pm.HY + 50)
        z = 1.0 + 0.75 * e
        c = k.c
        c.save()
        c.translate(px + (270 - px) * e, py + (470 - py) * e); c.scale(z, z); c.translate(-px, -py)
        try:
            return fn(k, tc, tc - S12_0)
        finally:
            c.restore()
            sb.S12_OVR.clear()
    g.__name__ = "s12"
    return g


def _later(fn):
    def g(k, t, tl):
        _v5.RAW_T = RAW_T - EXTRA
        return fn(k, t - EXTRA, tl)
    g.__name__ = fn.__name__
    return g


PANELS = []
for (t0, t1, fn), n in zip(_v5.PANELS, _v5.NAMES):
    if n == "s12":
        PANELS.append((t0, t1 + EXTRA, _s12(fn)))
    elif t0 >= S12_1 - 1e-6:
        PANELS.append((t0 + EXTRA, t1 + EXTRA, _later(fn)))
    else:
        PANELS.append((t0, t1, _fwd(fn)))
DURATION = _v5.DURATION + EXTRA
NAMES = _v5.NAMES


def shake(t):
    return _v5.shake(t if t < S12_1 else max(S12_1 - 1e-3, t - EXTRA))


def __getattr__(name):
    return getattr(_v5, name)


# ---------------------------------------------------------------- v6.2 (Tomas 11 Dec, /grill-me A, A, A, A)
# the robot talks on its screen from its own track (ROB in mf_visemes_v1.json); word screens pulse with it;
# Pam's "APPROVED!" moves with her track; everyone breathes (One Star's rule: 0.8 %, 1.5 s, phases apart).
import mf_animatic as an
import don_mf
import sofia_mf
import robot_mf as rm
import kit

OPEN = {"": 0.0, "M": 0.05, "F": 0.3, "U": 0.45, "E": 0.6, "C": 0.7, "O": 0.85, "A": 1.0}
pm.APPROVE_LIPS[0] = True
yk.BREATH_LOCAL[0] = False
BREATH, AMP = 1.5, 0.008


def _talk():
    return OPEN.get(an.code("ROB"), 0.5)


_robot0 = rm.robot


def _robot(k, *a, **kw):
    kw["talk"] = _talk()
    return _robot0(k, *a, **kw)


rm.robot = _robot
_screen0 = rm.screen


def _screen(k, state, look=(0, 0), talk=0.0, side=1, seed=0, t=0.0):
    c = k.c
    words = state in rm.STATES or state in getattr(rm.rt, "WORDS", {})
    if words and talk:                                   # a word screen: the glow and the word swell 4-6 % a syllable
        c.save(); z = 1.0 + 0.055 * talk; c.scale(z, z)
        try:
            return _screen0(k, state, look, talk, side, seed, t)
        finally:
            c.restore()
    out = _screen0(k, state, look, talk, side, seed, t)
    g = 0.5 + 0.5 * math.sin(2 * math.pi * RAW_T / BREATH + 2.1)   # its breath: the screen's glow comes and goes
    c.save(); c.scale(rm.SRX + 6, rm.SRY + 6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.55, 0.95, 1.0, 0.05 + 0.07 * g); c.set_line_width(5); c.stroke()
    return out


rm.screen = _screen


def _breathe(fn, phase):
    def g(k, x, feet, *a, **kw):
        b = 1.0 + AMP * math.sin(2 * math.pi * (RAW_T / BREATH + phase))
        c = k.c
        c.save(); c.translate(x, feet); c.scale(1.0, b); c.translate(-x, -feet)
        try:
            return fn(k, x, feet, *a, **kw)
        finally:
            c.restore()
    return g


don_mf.don = _breathe(don_mf.don, 0.0)
pm.pam = _breathe(pm.pam, 0.33)
sofia_mf.sofia = _breathe(sofia_mf.sofia, 0.66)
