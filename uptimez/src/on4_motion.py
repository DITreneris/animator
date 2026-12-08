"""OFFICE NOIR 4: the motion tests, v1 (24 Nov; series/production-process.md, after the board's G4). The beats a still
could not carry, each drawn at 8 drawings a second from the scene file's own shots (on4_scenes.py, its MOT parameters):

  T1  1.1-1.2   the hat shadow's threat, Pam's punch (wind-up, strike, a held hit, the shadow squashing down the wall),
                Sofia walking past on her phone
  T2  2.2-2.3   the envelope: on the Client's knee, his two taps, Dad's ringed hand flat (agreed), into the Client's OWN coat
  T3  3.1-3.2   STOP at Pam's side, the flip, GO to the car; she stops in its path; the car rolls in; the bump, held
  T4  6.3-7.1   the envelope held up; nobody; the arm comes down; the match cut to the arm asleep on the counter
  T5  8.1-1.1   the rota over the cups, the push to the lamp, the room dark, the streetlamp: the loop

  python3 on4_motion.py [T1 T2 ..]  ->  office-noir-4/on4_motion_<t>_v1.mp4 (540x960, 8 drawings/s, encoded at 24 fps)
                                        office-noir-4/on4_motion_<t>_v1.png (the contact sheet at 8 fps, numbered)
  Neutral copies of the sheets for the cold viewers: /tmp/on4_mot/<n>.png"""
import copy
import math
import os
import subprocess
import sys
import cairo
import on4_scenes as sc
import on4_cast as oc

BY = {x["id"]: x for _, ss in sc.SCENES for x in ss}
FPS = 12
OUT = sc.OUT
P = sc.P
_n = [0]


def pose(arms, gest=("relax_s", "relax_s")):
    """registers an arm pose with its hands; returns its name"""
    _n[0] += 1
    name = "_m%d" % _n[0]
    oc.CAT_POSES[name] = (tuple(arms), gest)
    return name


def lerp(a, b, t):
    if isinstance(a, (tuple, list)):
        return tuple(lerp(x, y, t) for x, y in zip(a, b))
    return a + (b - a) * t


def ease(t):
    return t * t * (3 - 2 * t)


def shot(id_, **over):
    sh = copy.copy(BY[id_]); sh.update(over)
    return sh


def draw(sh, mot=None):
    sc.MOT.clear(); sc.MOT.update(mot or {})
    try:
        s, _ = sc.render(sh, 1)
    finally:
        sc.MOT.clear()
    return s


def dark(s, a, cx=None, cy=None):
    c = cairo.Context(s)
    if cx is None:
        c.set_source_rgba(0.01, 0.01, 0.02, a); c.paint()
    else:
        g = cairo.RadialGradient(cx, cy, 70, cx, cy, 320)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, a)
        c.set_source(g); c.paint()
    return s


# ================================ v2 (24 Nov, Tomas's picks: "tvarkom animacija") ================================
# T1: Pam looks at the shadow; hit, a held drawing, then the shadow squashes, stretches and RUNS down the wall into a puddle.
# T2: a car, not "space": the rear door from outside (roof line, pillar, wheel arch, the lane's wall over it), a dark
#     cabin, a seat his size, no starlit roof; one shot: his own hand taps the envelope twice on his knee, lifts it and
#     puts it under his own lapel; Dad's ringed hand lies down on the seat.
# T3: STOP and GO from the front, then the bump from the side: the car drives in, she faces it, tips, folds and lies.
# T4: the arm comes down; the drawing with the arm up again is gone.  T5: the lamp stays put; the room darkens, rain,
#     a dissolve to the street.
FPS = 12
import alley_on3 as al
import on4_street as st
import on4_car as car
import on4_lying as ly
import client_ob as co
import dh_cast as dc
import hands_ps as hp
import kit
from kit import INK

HERO = oc.CAT_POSES["hero"][0]
WIND = oc.pm.ik(-1, -30, oc.BT - 30) + oc.pm.ik(1, 50, -128)
PUNCH = oc.CAT_POSES["punch"][0]
_loc0 = sc._loc


# ---- v23: 24 drawings a second (Tomas: "max quality", a true rewrite by time) --------------------------------------------
# Each test's frame function is recorded with its arguments instead of drawn; the drawings between two keys are drawn by
# the rig from the arguments half way (numbers, arm poses, cameras), not blended pictures. A hold stays a hold (the same
# arguments), an impact stays on its own drawing (flags and names are not interpolated). TESTS[name](sub=2) gives 24/s.
class Lazy(object):
    def __init__(self, fn, a, kw):
        self.fn, self.a, self.kw = fn, a, kw

    def get(self):
        if not hasattr(self, "_s"):
            self._s = self.fn(*[_res(x) for x in self.a], **{k_: _res(v) for k_, v in self.kw.items()})
        return self._s


REC = [False]


def _res(x):
    return x.get() if isinstance(x, Lazy) else x


def lazy(fn):
    def w(*a, **kw):
        if REC[0]:
            return Lazy(fn, a, kw)
        return fn(*a, **kw)
    w.plain = fn
    return w


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _tw(a, b, u):
    if isinstance(a, Lazy) and isinstance(b, Lazy):
        if a is b:
            return a
        if a.fn is b.fn and len(a.a) == len(b.a) and set(a.kw) == set(b.kw):
            return Lazy(a.fn, tuple(_tw(x, y, u) for x, y in zip(a.a, b.a)), {k_: _tw(a.kw[k_], b.kw[k_], u) for k_ in a.kw})
        return a
    if _num(a) and _num(b):
        return a + (b - a) * u
    if isinstance(a, str) and isinstance(b, str):
        if a != b and a in oc.CAT_POSES and b in oc.CAT_POSES:
            pa, ga = oc.CAT_POSES[a]; pb = oc.CAT_POSES[b][0]
            if len(pa) == len(pb) and all(_num(q) for q in tuple(pa) + tuple(pb)):
                return pose(lerp(pa, pb, u), ga)
        return a
    if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)) and len(a) == len(b):
        if len(a) == 3 and isinstance(a[0], str) and isinstance(a[1], tuple) and isinstance(a[2], dict) and len(a[1]) > 1 and _num(a[1][0]):
            if a[0] != b[0] or abs(a[1][0] - b[1][0]) > 150 or abs(a[1][1] - b[1][1]) > 200:      # another figure, or a jump: no sliding
                return a
        return type(a)(_tw(x, y, u) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b):
        return {k_: _tw(a[k_], b[k_], u) for k_ in a}
    return a


def resolve(fr, sub=1):
    out = []
    for j, x in enumerate(fr):
        out.append(_res(x))
        nxt = fr[j + 1] if j + 1 < len(fr) else x
        for q in range(1, sub):
            out.append(_res(_tw(x, nxt, q / float(sub))) if isinstance(x, Lazy) and isinstance(nxt, Lazy) else out[-1])
    return out


def keys(fn):
    def w(sub=1):
        REC[0] = True
        try:
            fr = fn()
        finally:
            REC[0] = False
        return resolve(fr, sub)
    w.__doc__ = fn.__doc__
    w.raw = fn
    return w


def tab(seq, x):
    """a table of keys read at a fraction: between two entries, half way (numbers, tuples of numbers)"""
    x = max(0.0, min(len(seq) - 1.0, x))
    j = int(math.floor(x)); u = x - j
    if u == 0 or j + 1 >= len(seq):
        return seq[j]
    return _tw(seq[j], seq[j + 1], u)


HIT = [False]                                                # (24 Nov, cold test of film v14: nobody could say who felled the shadow) the punch as a blow: a wind-up we see, a step in, her arm rim-lit on the shadow, a hit-stop, his hat knocked off; he folds and slides down with no streaks


def _hat(c, x, y, rot, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-58, -6, 116, 12); c.fill()
    c.new_path(); c.move_to(-36, -6); c.line_to(-30, -54); c.line_to(30, -54); c.line_to(36, -6); c.close_path(); c.fill()
    c.restore()


def shadow2(k, w=1.0, h=1.0, drip=0.0, state="aim", lean=0.0, hat=None, jolt=0.0):
    """the projected hat shadow (sc.wall_shadow's geometry) with its deformation: w, h scale it on the wall; drip 0..1
    runs it down the wall into a puddle at the wall's foot."""
    c = k.c
    bx, by = 96, 742
    c.set_source_rgba(0.02, 0.02, 0.03, 0.80 * (1 - drip))
    c.new_path(); c.move_to(bx - 34, by + 34); c.line_to(bx + 40, by - 40); c.line_to(250, 960); c.line_to(70, 960); c.close_path(); c.fill()
    c.save(); c.new_path(); c.move_to(-20, 40); c.line_to(196, 300); c.line_to(196, 640); c.line_to(-20, 860); c.close_path(); c.clip()
    g = cairo.RadialGradient(110, 470, 20, 110, 470, 240)
    g.add_color_stop_rgba(0, 1, 1, 0.95, 0.55); g.add_color_stop_rgba(1, 1, 1, 0.95, 0)
    c.set_source(g); c.paint()
    hh = h * (1 - 0.93 * drip)
    if hh > 0.05:
        c.save(); c.translate(bx, by)
        c.transform(cairo.Matrix(0.74 * w * (1 + 0.9 * drip), -0.74 * w, 0, hh, 0, 0)); c.rotate(lean)
        c.translate(-jolt, 0)                                # knocked back along the wall, away from her
        al.shadow_man(k, 0, 0, 0.98, "knife", state, flip=True, hat=hat is None)
        if hat is not None and len(hat) == 3:                # his hat in the air: (dx, dy, turn) from where it sat
            c.set_source_rgba(0.02, 0.02, 0.03, 0.86); _hat(c, hat[0], -360 * 0.98 + hat[1], hat[2])
        c.restore()
    if drip > 0 and not HIT[0]:                             # streaks running down the wall
        c.set_source_rgba(0.02, 0.02, 0.03, 0.85)
        for i, dx in enumerate((-50, -20, 10, 40, 64)):
            x0 = bx + dx; y0 = by - dx - 250 * (1 - drip) * (0.6 + 0.1 * i)
            c.rectangle(x0 - 5, y0, 10, (by - dx) - y0 + 6); c.fill()
    c.restore()
    if drip > 0:                                            # the puddle at the wall's foot
        c.save(); c.translate(bx + 30, by + 20); c.rotate(-0.78); c.scale(110 * drip, 26 * drip)
        c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.02, 0.02, 0.03, 0.9); c.fill()
    if hat is not None and len(hat) == 4:                    # the hat on the cobbles by what is left of him: (x, y, turn, size)
        c.set_source_rgba(0.02, 0.02, 0.03, 0.9); _hat(c, hat[0], hat[1], hat[2], hat[3])


CAT = [True]                                                 # v6 (Tomas): Office Noir 1's black cat leaps across the lens at 0:00.25


CAT5 = [False]                                               # (25 Nov, the leap's second audit; Tomas: "tobulinam") the body drawn out along its flight, one forepaw further than the other; the belly a body and not an oval; one more drawing over the camera, sizes falling evenly (450, 380, 208, 124 px); the camera shakes on the lens drawing and the two after it; the ball-shaped "whole cat" drawing is out (seven drawings, as CAT4)
CAT4 = [False]                                               # (25 Nov, the hook's audit, Tomas: "sutvarkom") one cat on every drawing: it comes up facing us, goes over the camera (its belly and hind pads, one more key), and away seen from behind; narrower pupils, a throat and a tongue
CAT3 = [False]                                               # (25 Nov, Tomas's picks) the leap at the camera in three sizes (the whole cat in the air, its head half the frame, eyes and mouth the whole frame), one face on every drawing of it: ears and cheeks rim-lit, whiskers, brows, v14's red mouth and four fangs


def cat_face(c, cx, cy, R, mouth=1.0, lens=False):
    """the cat's face to us; cat_on has it in profile only. Proportions from v14's lens drawing (eyes 0.33 R apart from the
    middle, 0.17 R big; the mouth 0.65 R under them). mouth 0..1: how far open. lens: the fur fills the frame."""
    import cat_on as ct
    FUR, HI, RIM = ct.FUR, ct.FUR_HI, (0.80, 0.80, 0.78)
    def head():
        c.new_path(); c.save(); c.translate(cx, cy + 0.12 * R); c.scale(1.08 * R, 0.96 * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    def ear(sg):
        c.new_path(); c.move_to(cx + sg * 0.36 * R, cy - 0.70 * R); c.line_to(cx + sg * 0.86 * R, cy - 1.42 * R); c.line_to(cx + sg * 1.02 * R, cy - 0.34 * R); c.close_path()
    if lens:
        c.set_source_rgba(FUR[0], FUR[1], FUR[2], 0.97); c.paint()
    for sg in (-1, 1):                                       # ears: fur, a lighter inside, the lamp's light along the outer edge
        ear(sg); c.set_source_rgb(*FUR); c.fill()
        c.new_path(); c.move_to(cx + sg * 0.52 * R, cy - 0.72 * R); c.line_to(cx + sg * 0.82 * R, cy - 1.20 * R); c.line_to(cx + sg * 0.90 * R, cy - 0.56 * R); c.close_path(); c.set_source_rgb(*HI); c.fill()
        c.set_source_rgb(*RIM); c.set_line_width(max(1.6, 0.022 * R)); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(cx + sg * 0.36 * R, cy - 0.70 * R); c.line_to(cx + sg * 0.86 * R, cy - 1.42 * R); c.line_to(cx + sg * 1.02 * R, cy - 0.34 * R); c.stroke()
    head(); c.set_source_rgb(*FUR); c.fill()
    c.save(); c.new_path(); c.rectangle(cx - 2 * R, cy - 0.05 * R, 4 * R, 3 * R); c.clip()        # the cheeks' edge, lit
    head(); c.set_source_rgb(*RIM); c.set_line_width(max(1.6, 0.022 * R)); c.stroke(); c.restore()
    for sg in (-1, 1):
        ex = cx + sg * 0.33 * R
        er = 0.172 * R
        c.new_path(); c.arc(ex, cy, er, 0, 2 * math.pi); c.set_source_rgb(*ct.EYE); c.fill_preserve(); c.set_source_rgb(0.05, 0.05, 0.05); c.set_line_width(max(1.4, 0.014 * R)); c.stroke()
        c.new_path(); c.arc(ex, cy, er * 0.86, 0, 2 * math.pi); c.set_source_rgba(0.45, 0.36, 0.05, 0.55); c.set_line_width(er * 0.16); c.stroke()      # the iris darker at its rim
        c.new_path(); c.save(); c.translate(ex, cy); c.scale(0.22, 1.0); c.arc(0, 0, er * 0.86, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.04, 0.04, 0.04); c.fill()   # the pupil, a fifth narrower than cat_on's
        c.set_source_rgb(1, 1, 0.94); c.new_path(); c.arc(ex - 0.06 * R, cy - 0.07 * R, 0.030 * R, 0, 2 * math.pi); c.fill()      # the lamp in each eye
        c.set_source_rgb(*RIM); c.set_line_width(max(1.2, 0.012 * R))                                # brows: three hairs over each eye
        for j in (-1, 0, 1):
            c.move_to(ex + j * 0.07 * R, cy - 0.26 * R); c.line_to(ex + j * 0.13 * R + sg * 0.03 * R, cy - 0.50 * R - (0.05 * R if j == 0 else 0)); c.stroke()
    ny = cy + 0.36 * R                                       # the nose
    c.new_path(); c.move_to(cx - 0.07 * R, ny); c.line_to(cx + 0.07 * R, ny); c.line_to(cx, ny + 0.08 * R); c.close_path(); c.set_source_rgb(0.34, 0.30, 0.31); c.fill()
    my = cy + 0.65 * R                                       # v14's mouth: red, four fangs
    c.new_path(); c.save(); c.translate(cx, my); c.scale(0.29 * R, max(0.03, 0.20 * mouth) * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*ct.MOUTH); c.fill()
    if mouth > 0.4:
        c.save(); c.new_path(); c.translate(cx, my); c.scale(0.29 * R, 0.20 * mouth * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.save(); c.clip()
        c.new_path(); c.save(); c.translate(cx, my - 0.03 * R); c.scale(0.20 * R, 0.11 * mouth * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.20, 0.06, 0.08); c.fill()   # the throat, dark
        c.new_path(); c.save(); c.translate(cx, my + 0.17 * mouth * R); c.scale(0.17 * R, 0.10 * mouth * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.72, 0.34, 0.38); c.fill()  # the tongue
        c.restore()
        c.set_source_rgb(0.96, 0.95, 0.9)
        for fx_, up in ((-0.16, 1), (0.16, 1), (-0.12, -1), (0.12, -1)):
            yb = my - up * 0.18 * mouth * R
            c.new_path(); c.move_to(cx + (fx_ - 0.038) * R, yb); c.line_to(cx + (fx_ + 0.038) * R, yb); c.line_to(cx + fx_ * R, yb + up * 0.12 * R); c.close_path(); c.fill()
    c.set_source_rgb(0.86, 0.86, 0.84); c.set_line_width(max(1.0, 0.010 * R))                        # whiskers
    for sg in (-1, 1):
        for j, dy in enumerate((-0.06, 0.02, 0.10)):
            c.move_to(cx + sg * 0.20 * R, cy + (0.46 + dy * 0.5) * R); c.line_to(cx + sg * 1.36 * R, cy + (0.36 + dy * 2.2) * R); c.stroke()
    c.set_line_cap(0); c.set_line_join(0)


RIMC = (0.80, 0.80, 0.78)


def _pad(c, px, py, r, FUR):
    """a paw toward us: fur, its lower edge lit, three toe pads and the big one"""
    c.new_path(); c.arc(px, py, r, 0, 2 * math.pi); c.set_source_rgb(*FUR); c.fill()
    c.set_source_rgb(*RIMC); c.set_line_width(max(1.4, 0.06 * r)); c.new_path(); c.arc(px, py, r, 0.2, math.pi - 0.2); c.stroke()
    c.set_source_rgb(0.34, 0.30, 0.31)
    for j in (-1, 0, 1):
        c.new_path(); c.arc(px + j * 0.44 * r, py - 0.22 * r, 0.20 * r, 0, 2 * math.pi); c.fill()
    c.new_path(); c.arc(px, py + 0.38 * r, 0.34 * r, 0, 2 * math.pi); c.fill()


def cat_crouch(c, cx, cy, R, mouth=0.0):
    """it comes up out of the dark at the frame's foot, facing us: shoulders behind the head, forepaws planted, the tail's tip over its back"""
    import cat_on as ct
    c.set_source_rgb(*ct.FUR); c.set_line_cap(1)
    c.set_line_width(0.30 * R); c.new_path(); c.move_to(cx + 1.2 * R, cy + 0.6 * R); c.curve_to(cx + 2.3 * R, cy + 0.2 * R, cx + 2.2 * R, cy - 1.3 * R, cx + 1.5 * R, cy - 1.5 * R); c.stroke()
    c.new_path(); c.save(); c.translate(cx, cy + 1.25 * R); c.scale(1.45 * R, 1.5 * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*RIMC); c.set_line_width(max(1.4, 0.022 * R)); c.new_path(); c.save(); c.translate(cx, cy + 1.25 * R); c.scale(1.45 * R, 1.5 * R); c.arc(0, 0, 1, -0.5, 0.15); c.restore(); c.stroke()
    c.set_line_cap(0)
    for sg in (-1, 1):
        _pad(c, cx + sg * 0.78 * R, cy + 1.95 * R, 0.36 * R, ct.FUR)
    cat_face(c, cx, cy, R, mouth)


def cat_belly(c, cx, cy, R):
    """over the camera: its underside, the hind paws last, the tail trailing; the frame's upper part is fur"""
    import cat_on as ct
    c.set_source_rgb(*ct.FUR)
    c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.25 * R, 1.9 * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*ct.FUR_HI)                             # the lighter fur of the belly
    c.new_path(); c.save(); c.translate(cx, cy + 0.1 * R); c.scale(0.62 * R, 1.25 * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*RIMC); c.set_line_width(max(1.6, 0.012 * R)); c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.25 * R, 1.9 * R); c.arc(0, 0, 1, 0.25, math.pi - 0.25); c.restore(); c.stroke()
    c.set_source_rgb(*ct.FUR); c.set_line_cap(1); c.set_line_width(0.22 * R)
    c.new_path(); c.move_to(cx + 0.2 * R, cy + 1.7 * R); c.curve_to(cx + 0.9 * R, cy + 2.6 * R, cx - 0.4 * R, cy + 3.0 * R, cx + 0.1 * R, cy + 3.6 * R); c.stroke(); c.set_line_cap(0)     # the tail, behind it
    for sg in (-1, 1):
        c.set_source_rgb(*ct.FUR); c.set_line_cap(1); c.set_line_width(0.40 * R)
        c.new_path(); c.move_to(cx + sg * 0.8 * R, cy + 1.0 * R); c.line_to(cx + sg * 1.25 * R, cy + 1.75 * R); c.stroke()            # hind legs
        c.new_path(); c.move_to(cx + sg * 0.8 * R, cy - 1.1 * R); c.line_to(cx + sg * 1.3 * R, cy - 1.9 * R); c.stroke(); c.set_line_cap(0)   # forelegs, already past us
        _pad(c, cx + sg * 1.28 * R, cy + 1.95 * R, 0.34 * R, ct.FUR)


def cat_away(c, cx, cy, R):
    """gone up and over: seen from behind and below: its back, the hind pads toward us, the ears' tips, the tail"""
    import cat_on as ct
    c.set_source_rgb(*ct.FUR); c.set_line_cap(1); c.set_line_width(0.26 * R)
    c.new_path(); c.move_to(cx, cy + 0.7 * R); c.curve_to(cx + 0.9 * R, cy + 1.6 * R, cx - 0.5 * R, cy + 2.1 * R, cx + 0.2 * R, cy + 2.8 * R); c.stroke(); c.set_line_cap(0)
    for sg in (-1, 1):                                       # ears over its back
        c.new_path(); c.move_to(cx + sg * 0.25 * R, cy - 0.85 * R); c.line_to(cx + sg * 0.62 * R, cy - 1.45 * R); c.line_to(cx + sg * 0.78 * R, cy - 0.7 * R); c.close_path(); c.fill()
    c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.0 * R, 1.15 * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*RIMC); c.set_line_width(max(1.2, 0.03 * R)); c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.0 * R, 1.15 * R); c.arc(0, 0, 1, 0.3, math.pi - 0.3); c.restore(); c.stroke()
    for sg in (-1, 1):
        _pad(c, cx + sg * 0.72 * R, cy + 1.05 * R, 0.30 * R, ct.FUR)


def cat_air(c, cx, cy, R, stretch=0.0, asym=0.0):
    """the whole cat in the air, coming at us: the body behind the head, both forepaws out in front, the tail up.
    stretch: the body drawn out along its flight (up and behind the head); asym: its left forepaw this much further out
    and bigger (CAT5: two paws on one template read as a machine)."""
    import cat_on as ct
    c.set_source_rgb(*ct.FUR)
    by = 1.25 * (1 + stretch)
    c.new_path(); c.save(); c.translate(cx + 0.2 * R, cy - (0.9 + 0.7 * stretch) * R); c.scale((1.5 - 0.5 * stretch) * R, by * R); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()     # the body, foreshortened
    if stretch > 0:                                          # haunches behind it, and the lamp's light down its back
        for sg in (-1, 1):
            c.new_path(); c.arc(cx + 0.2 * R + sg * 0.9 * R, cy - (1.9 + 1.2 * stretch) * R, 0.62 * R, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*RIMC); c.set_line_width(max(1.4, 0.020 * R)); c.new_path(); c.save(); c.translate(cx + 0.2 * R, cy - (0.9 + 0.7 * stretch) * R); c.scale((1.5 - 0.5 * stretch) * R, by * R); c.arc(0, 0, 1, -1.9, -0.5); c.restore(); c.stroke()
        c.set_source_rgb(*ct.FUR)
    c.set_line_cap(1); c.set_line_width(0.34 * R); c.new_path(); c.move_to(cx + 1.1 * R, cy - (1.8 + stretch) * R); c.curve_to(cx + 2.4 * R, cy - 2.4 * R, cx + 2.0 * R, cy - 3.6 * R, cx + 1.3 * R, cy - (3.8 + stretch) * R); c.stroke()   # the tail
    for sg in (-1, 1):                                       # hind legs trailing, forepaws reaching
        k_ = 1.0 + (asym if sg < 0 else -asym * 0.4)
        c.set_source_rgb(*ct.FUR)
        c.set_line_width(0.36 * R); c.new_path(); c.move_to(cx + sg * 1.1 * R, cy - 0.5 * R); c.line_to(cx + sg * 1.7 * R, cy + (0.5 - (0.5 if sg > 0 else 0) * asym * 3) * R); c.stroke()
        px, py = cx + sg * 1.25 * R * (1 + (asym * 0.3 if sg < 0 else 0)), cy + 1.25 * R * k_
        c.set_line_width(0.44 * R * k_); c.new_path(); c.move_to(cx + sg * 0.7 * R, cy + 0.5 * R); c.line_to(px, py); c.stroke()
        _pad(c, px, py + 0.1 * R, 0.36 * R * k_, ct.FUR)
    c.set_line_cap(0)
    cat_face(c, cx, cy, R, 0.6 + 0.3 * stretch)


def cat_belly2(c, cx, cy, R):
    """over the camera (CAT5): its underside drawn out along the flight: chest, ribs, haunches; the belly's fur only a
    shade lighter, soft at its edge; one hind leg trails further than the other; the tail last"""
    import cat_on as ct
    F, H = ct.FUR, ct.FUR_HI
    c.set_source_rgb(*F); c.set_line_cap(1)
    c.set_line_width(0.22 * R); c.new_path(); c.move_to(cx + 0.1 * R, cy + 2.0 * R); c.curve_to(cx + 0.9 * R, cy + 2.9 * R, cx - 0.5 * R, cy + 3.3 * R, cx + 0.15 * R, cy + 4.0 * R); c.stroke()   # the tail
    for sg, far in ((-1, 0.0), (1, 0.35)):                   # hind legs: the right one trails further
        c.set_source_rgb(*F); c.set_line_width(0.42 * R)
        hx_, hy_ = cx + sg * 1.22 * R, cy + (1.95 + far) * R
        c.new_path(); c.move_to(cx + sg * 0.7 * R, cy + 1.2 * R); c.line_to(hx_, hy_ - 0.2 * R); c.stroke()
        c.new_path(); c.move_to(cx + sg * 0.75 * R, cy - 1.5 * R); c.line_to(cx + sg * (1.25 + far * 0.4) * R, cy - 2.4 * R); c.stroke()      # forelegs, already past us
        _pad(c, hx_, hy_, 0.33 * R, F)
    c.set_line_cap(0); c.set_source_rgb(*F)
    c.new_path(); c.move_to(cx - 0.85 * R, cy - 2.2 * R)                                             # chest, waist, haunches: one body
    c.curve_to(cx - 1.25 * R, cy - 1.2 * R, cx - 0.80 * R, cy - 0.1 * R, cx - 0.95 * R, cy + 0.6 * R)
    c.curve_to(cx - 1.35 * R, cy + 1.3 * R, cx - 0.9 * R, cy + 2.1 * R, cx, cy + 2.15 * R)
    c.curve_to(cx + 0.9 * R, cy + 2.1 * R, cx + 1.35 * R, cy + 1.3 * R, cx + 0.95 * R, cy + 0.6 * R)
    c.curve_to(cx + 0.80 * R, cy - 0.1 * R, cx + 1.25 * R, cy - 1.2 * R, cx + 0.85 * R, cy - 2.2 * R); c.close_path(); c.fill_preserve()
    c.save(); c.clip()
    g = cairo.RadialGradient(cx, cy + 0.2 * R, 0.1 * R, cx, cy + 0.2 * R, 1.0 * R)                    # the belly: half v5's contrast, no edge
    m_ = [(F[i] + H[i]) / 2.0 for i in range(3)]
    g.add_color_stop_rgba(0, m_[0], m_[1], m_[2], 1.0); g.add_color_stop_rgba(1, F[0], F[1], F[2], 0.0)
    c.save(); c.translate(cx, cy + 0.2 * R); c.scale(0.62, 1.7); c.translate(-cx, -(cy + 0.2 * R)); c.set_source(g); c.paint(); c.restore()
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(0.05 * R)                                     # the folds where the hind legs meet it
    for sg in (-1, 1):
        c.new_path(); c.move_to(cx + sg * 0.95 * R, cy + 0.6 * R); c.curve_to(cx + sg * 0.5 * R, cy + 1.0 * R, cx + sg * 0.35 * R, cy + 1.5 * R, cx + sg * 0.45 * R, cy + 2.0 * R); c.stroke()
    c.restore()
    c.set_source_rgb(*RIMC); c.set_line_width(max(1.6, 0.014 * R)); c.new_path(); c.move_to(cx + 0.95 * R, cy + 0.6 * R)
    c.curve_to(cx + 1.35 * R, cy + 1.3 * R, cx + 0.9 * R, cy + 2.1 * R, cx, cy + 2.15 * R); c.stroke()                # the lamp on its right flank


def _shake(s, u, amp=7.0):
    """film_on3._shake29's shake, without its 4 % punch-in (the words are put on afterwards and must not move)"""
    a = amp * (1 - u) ** 2
    o = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(o); c.set_source_rgb(0.02, 0.02, 0.03); c.paint()
    c.translate(-a * abs(math.sin(u * 29 + 1)), a * 0.6 * math.sin(u * 21 + 1)); c.set_source_surface(s, 0, 0); c.paint()
    return o


def cat_over(s, frames):
    """the cat, drawn after the grade so its eyes keep their colour (as on_film does): frames = [(x, y, scale, flip)] or "full" """
    import cat_on as ct
    c = cairo.Context(s); kk = sc.Ctx(c, 0)
    def two_eyes(x_, y_, s_):                                # (Tomas: "why has the cat one eye?") its face to us
        c.save(); c.translate(x_, y_); c.scale(s_, s_)
        c.new_path(); c.arc(60, -48, 9.5, 0, 2 * math.pi); c.set_source_rgb(*ct.FUR); c.fill()
        for ex in (50.5, 63.5):
            ct._eye(c, ex, -48, 4.4, "open")
        c.restore()
    if CAT5[0] and frames in ("in", "full", "full2", "belly", "over", "out", "gone"):
        if frames == "in":
            cat_crouch(c, 250, 688, 60)
        elif frames == "full":
            cat_air(c, 270, 470, 168, stretch=0.22, asym=0.18)
        elif frames == "full2":
            cat_face(c, 284, 400, 290, 1.0, lens=True)
            return _shake(s, 0.0)
        elif frames == "belly":
            cat_belly2(c, 285, 150, 172)
            return _shake(s, 0.34)
        elif frames == "over":                               # still over us: its haunches, pads and tail fill the frame's top
            cat_belly2(c, 330, -150, 150)
            return _shake(s, 0.67)
        elif frames == "out":
            cat_away(c, 410, 120, 104)
        else:
            cat_away(c, 480, 40, 62)
        return s
    if CAT3[0] and frames in ("in", "air", "full", "full2", "belly", "out", "gone"):
        if frames == "air":
            cat_air(c, 262, 610, 62)
        elif frames == "full":
            cat_air(c, 270, 470, 168)
        elif frames == "full2":
            cat_face(c, 284, 400, 290, 1.0, lens=True)
        elif CAT4[0] and frames == "in":
            cat_crouch(c, 250, 688, 60)
        elif CAT4[0] and frames == "belly":
            cat_belly(c, 280, 190, 180)
        elif CAT4[0] and frames == "out":
            cat_away(c, 400, 200, 92)
        elif CAT4[0] and frames == "gone":
            cat_away(c, 470, 70, 44)
        elif frames == "belly":
            pass
        else:
            x_, y_, s_ = {"in": (10, 880, 4.0), "out": (470, 330, 3.4), "gone": (560, 150, 1.6)}[frames]
            ct.black_cat(kk, x_, y_, s_, "fall", flip=False)
            cat_face(c, x_ + 60 * s_, y_ - 48 * s_, 15 * s_, 0.0 if frames == "in" else 0.5)
    elif CAT_LENS[0] and frames in ("in", "full", "full2", "out", "gone"):
        if frames in ("full", "full2"):                      # straight into the lens, as before: the frame is fur and two eyes; no fangs (the cold viewers' "monster")
            big = frames == "full2"
            ct.black_cat(kk, 300, 1040, 9.5, "fall", flip=False)
            c.set_source_rgba(0.02, 0.02, 0.03, 0.97 if big else 0.9); c.paint()
            dx = 14 if big else 0
            for ex in (176 + dx, 368 + dx):
                ct._eye(c, ex, 400, 50 if big else 42, "open")
            c.set_source_rgb(*ct.MOUTH); c.new_path(); c.move_to(272 + dx - 9, 560); c.line_to(272 + dx + 9, 560); c.line_to(272 + dx, 572); c.close_path(); c.fill()    # its nose
            c.set_source_rgb(0.30, 0.30, 0.32); c.set_line_width(3); c.set_line_cap(1)                                                                                 # the mouth, shut: a small w under it
            c.new_path(); c.move_to(272 + dx - 30, 590); c.curve_to(272 + dx - 22, 606, 272 + dx - 6, 604, 272 + dx, 576); c.curve_to(272 + dx + 6, 604, 272 + dx + 22, 606, 272 + dx + 30, 590); c.stroke(); c.set_line_cap(0)
        else:
            x_, y_, s_ = {"in": (10, 880, 4.0) if LOOP2[0] else (70, 1010, 4.2), "out": (470, 330, 3.4), "gone": (560, 150, 1.6)}[frames]
            ct.black_cat(kk, x_, y_, s_, "fall", flip=False); two_eyes(x_, y_, s_)
    elif CAT_SOFT[0] and frames in ("in", "full", "full2", "out"):
        x_, y_, s_ = {"in": (40, 1000, 4.0), "full": (190, 800, 4.6), "full2": (330, 560, 4.2), "out": (450, 340, 3.4)}[frames]
        if LOOP2[0] and frames == "in":
            x_, y_, s_ = 10, 880, 4.0                        # its eyes where the two eyes were in the dark (EYES2)
        ct.black_cat(kk, x_, y_, s_, "fall", flip=False)
        c.save(); c.translate(x_, y_); c.scale(s_, s_)       # (Tomas: "why has the cat one eye?") its face to us: two eyes
        c.new_path(); c.arc(60, -48, 9.5, 0, 2 * math.pi); c.set_source_rgb(*ct.FUR); c.fill()
        for ex in (50.5, 63.5):
            ct._eye(c, ex, -48, 4.4, "open")
        c.restore()
    elif frames == "in":
        ct.black_cat(kk, 70, 1010, 4.2, "fall", flip=False)
    elif frames in ("full", "full2"):
        big = frames == "full2"
        ct.black_cat(kk, 300, 1040, 9.5, "fall", flip=False)
        c.set_source_rgba(0.02, 0.02, 0.03, 0.97 if big else 0.9); c.paint()      # the lens is fur
        dx = 14 if big else 0
        for ex in (176 + dx, 368 + dx):
            ct._eye(c, ex, 400, 50 if big else 42, "open")
        c.set_source_rgb(*ct.MOUTH); c.new_path(); c.save(); c.translate(272 + dx, 590); c.scale(1.0, 0.72 if big else 0.5)
        c.arc(0, 0, 84, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgb(0.96, 0.95, 0.9)                                           # four fangs
        for fx_, up in ((-46, 1), (46, 1), (-34, -1), (34, -1)):
            yb = 590 - up * (60 if big else 42) * 0.9
            c.move_to(272 + dx + fx_ - 11, yb); c.line_to(272 + dx + fx_ + 11, yb); c.line_to(272 + dx + fx_, yb + up * 34); c.close_path(); c.fill()
    elif frames == "out":
        ct.black_cat(kk, 470, 330, 3.4, "fall", flip=False)
    elif frames == "gone":
        ct.black_cat(kk, 560, 150, 1.6, "fall", flip=False)
    return s


cat_over = lazy(cat_over)


def t1():
    fr = []
    N = 42 if CAT[0] else 34
    FL = oc.pm.ik(-1, -64, -150) + oc.pm.ik(1, 64, -150)     # both hands up by her ears
    def sof(i):
        t = i / float(N)
        return (330 + 70 * t + (5 if i % 4 < 2 else -5), 650 + 560 * t * t + 80 * t - (7 if i % 2 else 0), 0.50 + 0.5 * t)   # v3: steps
    def f(i, arms, lean, face, look, sh, burst=False, hop=0, dx=0, fx=""):
        sx, sy, ss = sof(i)
        sofia = [P("sofia", sx, sy, ss, "hold", "appraise", (0.2, 1.0))] if sy < 1180 else []
        kw = dict(lean=lean)
        pam = [P("pam_cat", 220 + dx, 730 - hop, 0.84, pose(arms, ("fist", "fist")), face, look, **kw)]
        flat = []
        cast = flat + (sofia + pam if sy < 735 else pam + sofia)
        def aft(k):
            c = k.c
            if fx in ("swing", "star"):                      # the fist's path: lines along the blow, not a ghost (lessons 150, 160)
                c.set_source_rgba(1, 1, 1, 0.9); c.set_line_cap(1)
                for j, (yy, x0, x1) in enumerate(((524, 236, 176), (538, 250, 168), (552, 240, 182))):
                    c.set_line_width(4 if j == 1 else 2.5); c.move_to(x0 + dx, yy); c.line_to(x1 + dx, yy); c.stroke()
                c.set_line_cap(0)
            if fx == "star":
                sc._burst(k, 62, 540, 44)
        return draw(shot("1.1", cast=cast, before=lambda k: shadow2(k, **sh),
                         after=aft if fx in ("swing", "star") else ((lambda k: sc._burst(k, 98, 544, 36)) if burst else None)))
    f = lazy(f)
    i = 0
    if CAT[0]:
        for _ in range(3):                                   # 0.25 s: frame 0, held
            fr.append(f(i, HERO, 0, "peer", (-1.0, -0.5), dict())); i += 1
        FL2 = oc.pm.ik(-1, -84, -306) + oc.pm.ik(1, 84, -306)                 # v13: hands flung up over her head (ik's y is from her feet: -176 was at her waist)
        for step, hop, t in ((("in", 0, 0.2), ("full", 0, 0.5), ("full2", 0, 0.85), ("belly", 20, 1.0), ("over", 34, 1.0)) if CAT5[0] else (("in", 0, 0.2), ("air", 0, 0.35), ("full", 0, 0.6), ("full2", 0, 0.85)) + ((("belly", 20, 1.0),) if CAT4[0] else ()) if CAT3[0] else (("in", 0, 0.2), ("full", 0, 0.5), ("full2", 0, 0.8))):
            fr.append(cat_over(f(i, lerp(HERO, FL2, t), 0, "doubt", (0.9, -0.8), dict(), hop=hop), step)); i += 1       # the cat fills the lens
        fr.append(cat_over(f(i, FL2, 0.20, "doubt", (0.9, -0.9), dict(), hop=46), "out")); i += 1                       # v7: the flinch after it, where we can see it:
        fr.append(cat_over(f(i, FL2, 0.24, "doubt", (0.9, -0.9), dict(), hop=58), "gone")); i += 1                      # off the ground, bent back, arms up
        for hop, lean in (((58, 0.24), (14, 0.12)) if LOOP2[0] else ((58, 0.24), (40, 0.20), (14, 0.12))):
            fr.append(f(i, FL2, lean, "doubt", (0.9, -0.9), dict(), hop=hop)); i += 1
        for t in ((0.0,) if LOOP2[0] else (0.5, 0.0)):       # collects herself; her eyes back on the shadow
            fr.append(f(i, lerp(HERO, FL2, t), 0, "peer", (-1.0, -0.5), dict())); i += 1
        fr.append(f(i, HERO, 0, "peer", (-1.0, -0.5), dict())); i += 1
    else:
        for _ in range(6):                                   # 0.5 s: the threat, held; her eyes already on it
            fr.append(f(i, HERO, 0, "peer", (-1.0, -0.5), dict())); i += 1
    if HIT[0]:
        return _t1_hit(fr, f, i, N)
    for t in (0.4, 0.8, 1.0):                                # the wind-up: the fist back, the weight back
        fr.append(f(i, lerp(HERO, WIND, t), 0.07 * t, "peer", (-1.0, -0.4), dict())); i += 1
    fr.append(f(i, lerp(WIND, PUNCH, 0.6), -0.04, "peer", (-1.0, -0.3), dict())); i += 1          # the strike
    fr.append(f(i, PUNCH, -0.13, "peer", (-1.0, -0.3), dict(w=1.0, h=1.0), burst=True)); i += 1   # contact
    fr.append(fr[-1]); i += 1                                # the held drawing
    for sh in (dict(w=1.25, h=0.8, lean=-0.08), dict(w=1.45, h=0.64, lean=-0.14), dict(w=1.5, h=0.6, lean=-0.16),
               dict(w=1.5, h=0.6, lean=-0.16, drip=0.3), dict(w=1.5, h=0.6, lean=-0.16, drip=0.6),
               dict(w=1.5, h=0.6, lean=-0.16, drip=0.85)):                     # v3: squash and run, no stretch back up
        fr.append(f(i, PUNCH, -0.12, "peer", (-1.0, 0.2), sh)); i += 1                            # squash, stretch, run
    for t in (0.5, 1.0):                                     # she turns to be thanked
        fr.append(f(i, lerp(PUNCH, HERO, t), -0.06 * (1 - t), "proud", (0.7, 0.3), dict(drip=1.0, state="down"))); i += 1
    while i < N:                                             # Sofia walks past and out; the pose held at nobody
        fr.append(f(i, HERO, 0, "proud" if i < N - 6 else "fade", (0.7, 0.6), dict(drip=1.0, state="down"))); i += 1
    return fr


def _t1_hit(fr, f, i, N):
    """the blow, in the same number of keys as before (nothing after it moves): two keys of the old settle are spent on
    the wind-up and one of the slide on the hit-stop."""
    del fr[-2:]; i -= 2                                      # the two held hero keys before the wind-up
    WIND2 = oc.pm.ik(-1, -58, -262) + oc.pm.ik(1, 58, -150)  # the fist cocked by her ear on his side (clear of her face), the other hand a guard
    MID = oc.pm.ik(-1, -112, oc.BT - 8) + oc.pm.ik(1, 46, -130)
    PUNCH2 = oc.pm.ik(-1, -152, oc.BT + 6) + oc.pm.ik(1, 40, -120)
    for t, d in (((0.5, 6), (1.0, 14), (1.0, 18)) if LOOP2[0] else ((0.5, 6), (1.0, 14), (1.0, 18), (1.0, 18))):  # the wind-up: the weight back and away from him, held
        fr.append(f(i, lerp(HERO, WIND2, t), 0.16 * t, "peer", (-1.0, -0.4), dict(), dx=d)); i += 1
    fr.append(f(i, MID, -0.04, "peer", (-1.0, -0.3), dict(), dx=-14, fx="swing")); i += 1                           # the step in
    hit = dict(w=1.1, h=0.96, lean=-0.16, state="down", hat=(-34, -64, -0.5), jolt=22)
    fr.append(f(i, PUNCH2, -0.08, "peer", (-1.0, -0.3), hit, dx=-30, fx="star")); i += 1                            # contact: he jolts back, his hat lifts
    fr.append(fr[-1]); i += 1; fr.append(fr[-1]); i += 1     # the hit-stop: three keys on one drawing
    hy = lambda u: (150 + 30 * u, 690 + 112 * u * u, -1.2 + 1.0 * u, 0.62)
    for sh in (dict(w=1.25, h=0.8, lean=-0.2, state="down", hat=(-80, -150, -1.3), jolt=34),
               dict(w=1.45, h=0.62, lean=-0.24, state="down", hat=(-150, -140, -2.3), jolt=34),
               dict(w=1.5, h=0.6, lean=-0.24, drip=0.35, state="down", hat=hy(0.3)),
               dict(w=1.5, h=0.6, lean=-0.24, drip=0.65, state="down", hat=hy(0.7)),
               dict(w=1.5, h=0.6, lean=-0.24, drip=0.88, state="down", hat=hy(1.0))):
        fr.append(f(i, PUNCH2, -0.08, "peer", (-1.0, 0.2), sh, dx=-30)); i += 1                                     # he folds and slides down the wall; she holds the fist out
    end = dict(drip=1.0, state="down", hat=hy(1.0))
    for t in (0.5, 1.0):                                     # she turns to be thanked
        fr.append(f(i, lerp(PUNCH2, HERO, t), -0.04 * (1 - t), "proud", (0.7, 0.3), end, dx=-30 * (1 - t))); i += 1
    while i < N:                                             # Sofia walks past and out; the pose held at nobody
        fr.append(f(i, HERO, 0, "proud" if i < N - 6 else "fade", (0.7, 0.6), end)); i += 1
    return fr


# ---- T2 -----------------------------------------------------------------------------------------------------------------
WIN = [(70, 372), (410, 372), (470, 450), (470, 610), (70, 610)]


def seat3(k):
    """2.2 v2: the rear door from outside, in the lane."""
    c = k.c
    c.set_source_rgb(0.34, 0.33, 0.32); c.paint()                                                 # the lane's wall over the car
    for row in range(0, 12):
        for col in range(-1, 10):
            c.set_source_rgb(0.26, 0.25, 0.24); c.set_line_width(1.6); c.rectangle(col * 64 + (32 if row % 2 else 0), row * 28, 64, 28); c.stroke()
    if PEEK[0]:
        x0, y0, x1, y1 = PEEK_WIN
        st.poly(k, [(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 4), (x0 - 8, y1 + 4)], (0.46, 0.45, 0.43), 2.0)      # the frame
        st.poly(k, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.05, 0.05, 0.06), 2.2)
        st.poly(k, [(x0 - 14, y1 - 2), (x1 + 14, y1 - 2), (x1 + 14, y1 + 12), (x0 - 14, y1 + 12)], (0.58, 0.57, 0.54), 2.0)   # the sill
    else:
        st.poly(k, [(330, 60), (470, 60), (470, 250), (330, 250)], (0.05, 0.05, 0.06), 2.2)
    st.poly(k, [(-10, 330), (380, 322), (520, 400), (560, 430), (560, 960), (-10, 960)], car.BODY, 2.6)   # the body: roof, pillar
    c.set_source_rgb(*car.BODY_HI); c.set_line_width(3); c.move_to(-10, 336); c.line_to(378, 328); c.line_to(516, 404); c.stroke()
    car._p(c, WIN); c.set_source_rgb(0.07, 0.07, 0.09); c.fill()                                   # the cabin: dark
    c.save(); car._p(c, WIN); c.clip()
    st.poly(k, [(150, 470), (430, 470), (446, 620), (136, 620)], car.CREAM, 2.0)                  # the seat back, his size
    for x in (220, 290, 360):
        c.set_source_rgb(0.70, 0.66, 0.56); c.set_line_width(1.6); c.move_to(x, 478); c.line_to(x, 612); c.stroke()
    for x in (196, 356):
        car._rr(c, x - 38, 428, 76, 44, 12); car._fs(c, car.CREAM, 1.8)                           # two headrests
    c.restore()


T2_MARKS = {}
PEEK_DUCK = [2.55]                                           # when she goes down again (GIVE sets it: as he looks up)
PEEK_BLINK = [None]                                          # GIVE: when he takes it: her one slow blink


def seat3_people(k, hand, env, dad, t=None, give=None, lk2=None, fc="plain", eang=0.0):
    """his hand at `hand` (body units, co._ik target), the envelope at his hand (env: "hand") or under his lapel ("coat")."""
    c = k.c
    c.save(); car._p(c, WIN); c.clip()
    arms = (-10, 5) + co._ik(1, *hand)
    lk = (0.25, 0.9)
    if t is not None:                                        # DENSE: he breathes; his eyes go to Dad's hand as it comes, and back to the envelope
        to_dad = max(0.0, min(1.0, dad * 1.6)) * (1.0 if env == "hand" else 0.0) * max(0.0, 1 - max(0.0, t - 1.6) / 0.5)
        up_ = max(0.0, min(1.0, (co.BT + 150 - hand[1]) / 88.0))                 # the envelope on its way up to his coat: his eyes go with it, his head tips to it
        lk = (0.25 + 0.65 * to_dad - 0.2 * up_, 0.9 - 0.3 * to_dad - 0.55 * up_)
        if env == "coat" and up_ < 0.05:                     # put away: a look across at Dad
            lk = (0.85, 0.3)
        if lk2 is not None:
            lk = lk2
    c.push_group(); o = co.client(k, 200, 728, 0.74, arms, fc, look=lk, roll=False, badge=False); c.pop_group()
    hx, hy = o["hands"][1]
    cx_, cy_ = o["head"][0] + 14, o["head"][1] + 104       # his chest, under the left lapel
    if t is not None:
        c.save(); c.translate(200, 728); c.rotate(0.035 * up_); c.scale(1.0, 1.0 + 0.008 * math.sin(2 * math.pi * t / 2.6)); c.translate(-200, -728)
    o = co.client(k, 200, 728, 0.74, arms, fc, look=lk, roll=False, badge=False)
    if t is not None:
        c.restore()
    if env == "hand":
        c.save(); c.translate(hx + 4, hy - 12); c.rotate(eang); c.translate(-(hx + 4), -(hy - 12))    # it turns in his fingers as it changes hands
        oc.envelope(k, hx + 4, hy - 12, 1.15)
        c.restore()
        kit.ellipse(k, hx, hy + 4, 15, 12, (0.87, 0.70, 0.58), 7700, shadow=False, lw=2.0)        # his thumb over its edge
    if env == "coat" and TUCK[0]:                            # (Tomas: "why does he not put it in? why does he fold it?") it goes in behind his lapel: the envelope, then his jacket's front drawn over it again; eang is how far in (0..1)
        c.save(); c.translate(cx_ - 2 + 40 * eang, cy_ - 6 + 6 * eang); c.rotate(-0.25); oc.envelope(k, 0, 0, 1.0); c.restore()
        c.save(); c.rectangle(o["head"][0] + 13, cy_ - 60, 200, 200); c.clip()
        co.client(k, 200, 728, 0.74, arms, fc, look=lk, roll=False, badge=False)
        c.restore()
    elif env == "coat":
        oc.envelope(k, cx_ + 6, cy_ - 8, 1.0)
        st.poly(k, [(cx_ - 22, cy_ + 12), (cx_ + 36, cy_ + 2), (cx_ + 40, cy_ + 40), (cx_ - 18, cy_ + 44)], (0.30, 0.36, 0.26), 2.2)   # his jacket over its lower half
    dx = (1 - dad) * 160                                                                           # Dad's ringed hand on the seat
    if give is not None:                                     # GIVE: the hand out toward the Client, the envelope in its fingers (give 1 = held out; 0 = flat on the seat)
        c.translate((312 - 348) * give, (566 - 585) * give)
        if env in ("dad", "both"):
            c.save(); c.translate(348 + dx - 22, 573); c.rotate(eang); c.translate(-(348 + dx - 22), -573)
            oc.envelope(k, 348 + dx - 22, 585 - 12, 1.15)    # the object first, his fingers over its edge after (the hands' rule)
            c.restore()
            if env == "both":                                # and the Client's thumb on its other edge: for a moment both hold it
                kit.ellipse(k, hx, hy + 4, 15, 12, (0.87, 0.70, 0.58), 7700, shadow=False, lw=2.0)
    st.poly(k, [(760 + dx, 556), (420 + dx, 566), (422 + dx, 606), (760 + dx, 616)], (0.34, 0.33, 0.36), 2.2) if give is not None else st.poly(k, [(560 + dx, 560), (420 + dx, 566), (422 + dx, 606), (560 + dx, 612)], dc.VELVET, 2.2)
    if give is not None:                                     # a white cuff: the sleeve read as part of the dark
        st.poly(k, [(430 + dx, 565), (418 + dx, 566), (420 + dx, 607), (432 + dx, 606)], (0.95, 0.95, 0.92), 1.6)
    kit.ellipse(k, 392 + dx, 590, 34, 15, dc.SKIN_F, 7702, shadow=False, lw=2.2)                  # v3: palm down, flat on the seat
    for i_ in range(4):
        drum = 4.0 * max(0.0, math.sin(2 * math.pi * 2.2 * t - i_ * 1.1)) if (t is not None and dad >= 1 and env == "hand" and not give) else 0.0   # DENSE: his fingers drum while he waits
        kit.ellipse(k, 362 + dx - i_ * 2, 580 + i_ * 6 - drum, 14, 5, dc.SKIN_F, 7703 + i_, shadow=False, lw=1.6)
    c.set_source_rgb(*INK); c.rectangle(372 + dx, 576, 11, 14); c.fill(); c.set_source_rgb(*st.GOLD); c.rectangle(374 + dx, 578, 7, 10); c.fill()
    if not RING_GOLD[0]:
        c.set_source_rgb(*st.NEON); c.rectangle(374 + dx, 580, 7, 6); c.fill()
    c.restore()
    car._p(c, WIN); c.set_source_rgb(*car.CHROME); c.set_line_width(4); c.stroke()                 # the window's chrome
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(40, 340); c.line_to(40, 900); c.stroke()   # the door's shut lines
    c.move_to(500, 430); c.line_to(500, 780); c.stroke()
    car._rr(c, 90, 668, 70, 12, 5); car._fs(c, car.CHROME, 1.4)                                    # the handle
    c.set_source_rgb(*car.CHROME); c.set_line_width(4); c.move_to(-10, 800); c.line_to(430, 800); c.stroke()   # the sill strip
    c.set_source_rgb(0.02, 0.02, 0.03); c.new_path(); c.arc(520, 900, 120, math.pi, 2 * math.pi); c.fill()     # the wheel arch
    car._wheel(c, 520, 900, 96)
    if PEEK[0] and t is not None:
        x0, y0, x1, y1 = PEEK_WIN
        u = ease(min(1.0, max(0.0, (t - 0.25) / 0.4))) * (1 - ease(min(1.0, max(0.0, (t - PEEK_DUCK[0]) / (0.5 if GIVE[0] else 0.25)))))   # up; and down again before he looks up
        up2 = max(0.0, min(1.0, (co.BT + 150 - hand[1]) / 88.0))
        S2 = 0.72; mx = (x0 + x1) / 2.0
        feet = y1 - 2 + 150 * S2 + 150 * (1 - u)             # her hands' height is the sill's top when she is up
        arms = oc.pm.ik(-1, -66, -172) + oc.pm.ik(1, 66, -172)   # the gloves whole above the sill
        if u > 0.02:
            c.save(); c.rectangle(x0, y0, x1 - x0, y1 - 2 - y0); c.clip()       # in the window: nothing of her below the sill
            sc.draw_cast(k, [P("pam_cat", mx, feet, S2, pose(arms, ("flat", "flat")), "peer", (-0.7 + 0.15 * up2, 0.9 - 0.25 * up2), rim=True,
                               hunt=0.45 * min(1.0, max(0.0, (t - 0.9) / 0.4)) + (0.55 * max(0.0, 1 - abs(t - PEEK_BLINK[0]) / 0.22) if PEEK_BLINK[0] else 0.0))])            # no head tilt here: at this size the cut at her neck shows
            c.restore()
        return
    c.save(); c.translate(486, 300); c.scale(-1, 1)                                                # her ears over the roof's edge:
    if t is not None:                                        # DENSE: she listens: the head eases up and down, an ear's twitch now and then
        c.translate(0, 3.0 * math.sin(2 * math.pi * t / 1.9)); c.rotate(0.05 * math.sin(2 * math.pi * t / 1.3) + (0.10 if 1.25 < t < 1.42 else 0.0))
    kit.ellipse(k, 0, 40, 60, 54, (0.36, 0.30, 0.27), 7501, shadow=False, lw=2.2); oc.ears(k, 0, 36, 0.85); c.restore()   # watching


def t2():
    KNEE, UP, CHEST = (62, co.BT + 150), (62, co.BT + 128), (12, co.BT + 62)
    seq = [(KNEE, "hand", 0)] * 5 + [(UP, "hand", 0), (KNEE, "hand", 0), (KNEE, "hand", 0), (UP, "hand", 0), (KNEE, "hand", 0)]   # two taps
    seq += [(KNEE, "hand", d) for d in (0.3, 0.7, 1, 1, 1, 1)]                                     # Dad's hand lies down: agreed
    seq += [(lerp(KNEE, CHEST, ease(t)), "hand", 1) for t in (0.25, 0.5, 0.75, 1.0)]               # he lifts it to his coat
    seq += [(CHEST, "coat", 1)] * 2 + [(lerp(CHEST, KNEE, t), "coat", 1) for t in (0.5, 1.0)] + [(KNEE, "coat", 1)] * 6   # under his lapel
    g = lazy(lambda a: draw(shot("2.2", loc="seat3", cam=sc.WIDE, cast=(), protect=(), after=lambda k: seat3_people(k, *a))))
    if DENSE[0]:                                             # 43 keys for 3.6 s: the holds longer now that they live
        if GIVE[0]:                                          # v2 (the review; Tomas: more drawings): 52 keys, 4.33 s
            REACH = (150, co.BT + 120)
            S_ = []                                          # his hand, who has the envelope, Dad's hand in 0..1, give 0..1, his look, his face, the envelope's turn
            for j in range(5):                               # he waits, empty-handed, his eyes ahead
                S_.append((KNEE, "none", 0.0, 1.0, (0.4, 0.3), "plain", 0.0))
            for j in range(8):                               # out of the dark: the ringed hand, the envelope held out to him; his eyes go to it, a brow goes up
                u = ease((j + 1) / 8.0); S_.append((KNEE, "dad", u, 1.0, (0.4 + 0.5 * u, 0.3 + 0.4 * u), "plain" if j < 3 else "confident", 0.10 * (1 - u)))
            for j in range(2):                               # a beat: he does not snatch
                S_.append((KNEE, "dad", 1.0, 1.0, (0.9, 0.7), "confident", 0.0))
            for j in range(5):                               # his hand goes to it
                u = ease((j + 1) / 5.0); S_.append((lerp(KNEE, REACH, u), "dad", 1.0, 1.0, (0.9, 0.7), "confident", 0.0))
            grip = len(S_)
            for j in range(3):                               # both hold it: a quarter of a second
                S_.append((REACH, "both", 1.0, 1.0, (0.9, 0.7), "plain", 0.03 * j))
            for j in range(5):                               # Dad's hand lets go and draws back into the dark; the Client brings it to his knee, turning it face up to him
                u = ease((j + 1) / 5.0); S_.append((lerp(REACH, KNEE, u), "hand", 1.0 - u, 1.0, (0.9 - 0.65 * u, 0.7 + 0.2 * u), "plain", 0.09 - 0.22 * u))
            for j in range(5):                               # he looks at it; the corner of his mouth
                S_.append((KNEE, "hand", 0.0, 1.0, (0.25, 0.9), "plain" if j < 2 else "confident", -0.13 + 0.03 * math.sin(j * 1.3)))
            for j in range(2):                               # a look to the side before it goes away
                S_.append((KNEE, "hand", 0.0, 1.0, (-0.8, 0.1), "suspicious", -0.13))
            for j in range(5):                               # up to his coat, slower at the end
                u = ease((j + 1) / 5.0); S_.append((lerp(KNEE, CHEST, u), "hand", 0.0, 1.0, None, "plain", -0.13 * (1 - u)))
            S_ += [(CHEST, "coat", 0.0, 1.0, None, "plain", 0.25 if TUCK[0] else 0.0), (CHEST, "coat", 0.0, 1.0, None, "plain", 0.6 if TUCK[0] else 0.0)]
            for j in range(3):
                S_.append((lerp(CHEST, KNEE, ease((j + 1) / 3.0)), "coat", 0.0, 1.0, None, "plain", (0.85, 1.0, 1.0)[j] if TUCK[0] else 0.0))
            n0 = len(S_)
            while len(S_) < 52:                              # he pats the lapel flat; a look across into the dark, pleased
                j = len(S_) - n0
                S_.append(((62 + 10 * (1 - abs(math.cos(j * math.pi / 4.0))), co.BT + 150 - 26 * abs(math.sin(j * math.pi / 4.0))), "coat", 0.0, 1.0, None, "confident", 1.0 if TUCK[0] else 0.0))
            PEEK_DUCK[0] = (n0 - 1) / 12.0; PEEK_BLINK[0] = (grip + 1.5) / 12.0
            T2_MARKS.update(grip=grip / 52.0, coat=(n0 - 8) / 52.0)
            N_ = float(len(S_))
            g2 = lazy(lambda hand, env, dad, gv, lk2, fc, ea, t_: draw(shot("2.2", loc="seat3", cam=(270, 480 + 8 * t_ / 4.33, 1.0 + 0.03 * t_ / 4.33), cast=(), protect=(),
                                                                         after=lambda k: seat3_people(k, hand, env, dad, t_, gv, lk2, fc, ea))))
            return [g2(h_, e_, d_, gv_, lk_, fc_, ea_, i / 12.0) for i, (h_, e_, d_, gv_, lk_, fc_, ea_) in enumerate(S_)]
        seq = [(KNEE, "hand", 0)] * 4 + seq[:16] + [(KNEE, "hand", 1)] * 2 + seq[16:-6]
        seq += [((62 + 10 * (1 - abs(math.cos(j * math.pi / 4.0))), co.BT + 150 - 26 * abs(math.sin(j * math.pi / 4.0))), "coat", 1) for j in range(43 - len(seq))]   # the hand does not lie dead: it pats the lapel flat, twice
        return [g(a + (i / 12.0,)) for i, a in enumerate(seq)]
    return [g(a) for a in seq]


# ---- T3 -----------------------------------------------------------------------------------------------------------------
POOL = [(250, 610)]


def c_side_town(k):
    """c_side with the first street's finish (Tomas's picks, 24 Nov): five houses of their own tone and height, fallen
    plaster, a damp foot, framed windows with sills, a tiled eave, drainpipes, two doors; night: the light pooled round
    the crossing, the ends of the street dark. Her bill is laid after the dark (its heart must stay the exact red)."""
    import on4_posters as po
    c = k.c
    c.set_source_rgb(0.03, 0.03, 0.04); c.paint()
    po.sky(k, "side")
    H = [(-300, 100, 360, (0.70, 0.67, 0.58), (-230, -150, -40, 40), ()),          # x0, x1, top, colour, windows, upper windows
         (100, 300, 360, (0.80, 0.77, 0.67), (124, 214), ()),
         (300, 470, 300, (0.66, 0.63, 0.54), (322,), (322, 404)),
         (470, 650, 380, (0.78, 0.75, 0.65), (500, 596), ()),
         (650, 1000, 370, (0.69, 0.66, 0.57), (676, 800, 880), ())]
    for j, (x0, x1, top, col, wins, ups) in enumerate(H):
        Pn = st.Plane((x0, top, 568), (x1, top, 568))
        Pn.fill(k, col, 2.2)
        st.plaster(k, Pn.quad, 300 + j, n=5, col=tuple(v * 0.90 for v in col), sizes=(0.05, 0.14, 0.04, 0.10))
        st.stained_base(k, Pn, 320 + j, 0.86, tuple(v * 0.70 for v in col))
        u = lambda x: (x - x0) / float(x1 - x0)
        v = lambda y: (y - top) / float(568 - top)
        for x in wins:
            st.window(k, Pn, u(x), u(x + 32), v(432), v(498))
        for x in ups:
            st.window(k, Pn, u(x), u(x + 32), v(326), v(376), lit=x == 404)
        st.poly(k, [(x0 - 4, top - 12), (x1 + 4, top - 12), (x1 + 4, top + 4), (x0 - 4, top + 4)], st.TILE, 1.8)     # the eave
        c.set_source_rgba(0.2, 0.08, 0.06, 0.9); c.set_line_width(1.2)
        for x in range(int(x0), int(x1), 12):
            c.new_path(); c.arc(x + 6, top + 4, 5, 0, math.pi); c.stroke()
    for x in (100, 470, 650):
        st.drainpipe(k, st.Plane((x + 5, 380, 568), (x + 6, 380, 568)), 0.0, 0.0, 0.97)
    for x in (-110, 716):                                                                              # doors
        st.poly(k, [(x, 480), (x + 40, 480), (x + 40, 568), (x, 568)], (0.30, 0.22, 0.18), 1.8)
        c.set_source_rgb(*INK); c.set_line_width(1.4); c.move_to(x + 20, 480); c.line_to(x + 20, 568); c.stroke()
    st.poly(k, [(-300, 568), (1000, 568), (1000, 584), (-300, 584)], (0.62, 0.61, 0.58), 1.6)        # the far kerb
    st.poly(k, [(-300, 584), (1000, 584), (1000, 790), (-300, 790)], st.ROAD, 1.6)
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(1.2)
    for y in range(596, 790, 16):
        c.move_to(-300, y); c.line_to(1000, y); c.stroke()
    for y, hh, x0, x1 in ((606, 10, 150, 430), (634, 14, 135, 440), (668, 20, 118, 452), (712, 28, 96, 466)):
        st.poly(k, [(x0, y), (x1, y), (x1 + 6, y + hh), (x0 - 6, y + hh)], (0.93, 0.92, 0.88), 1.2)
    st.poly(k, [(-300, 790), (1000, 790), (1000, 1100), (-300, 1100)], (0.20, 0.20, 0.21), 1.6)      # the near kerb, ours (deeper: the wide camera sits lower)
    px_, py_ = POOL[0]
    g = cairo.RadialGradient(px_, py_, 170, px_, py_, 620)                                           # night: the pool round the crossing (or where the shot is: on4_cross R)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.5, 0, 0, 0, 0.34); g.add_color_stop_rgba(1, 0, 0, 0, 0.66)
    c.set_source(g); c.rectangle(-300, 280, 1300, 520); c.fill()
    was = po.WALL_ST
    po.WALL_ST = H[2][3]
    try:
        po.crossing(k)
    finally:
        po.WALL_ST = was
    c.set_source_rgb(0.62, 0.62, 0.64); c.set_line_width(8); c.move_to(60, 584); c.line_to(60, 250); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(60, 584); c.line_to(60, 250); c.stroke()
    st.lamp_head(k, 60, 250, 0.8)


def gshadow(k, x, y, rx, ry=7, a=0.45):
    """a contact shadow on the road (the crossing from the kerb had none): only with st.TOWN"""
    if not st.TOWN[0]:
        return
    c = k.c
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, a); c.fill()


def c_side(k):
    """3.2 from the side of the road: the far houses, the road, the crossing's bars, the lamp."""
    if st.TOWN[0]:
        return c_side_town(k)
    c = k.c
    c.set_source_rgb(0.03, 0.03, 0.04); c.paint()
    import on4_posters as po; po.sky(k, "side")
    st.poly(k, [(-300, 360), (300, 360), (300, 300), (420, 300), (420, 380), (1000, 380), (1000, 568), (-300, 568)], (0.90, 0.89, 0.86), 2.2)
    for x in (-120, -40, 40, 110, 200, 340, 460, 560, 640, 720, 800):
        st.poly(k, [(x, 430), (x + 34, 430), (x + 34, 500), (x, 500)], (0.06, 0.06, 0.07), 1.6)
    import on4_posters as po; po.crossing(k)                                                         # (24 Nov) bills on the far wall, opt-in
    st.poly(k, [(-300, 568), (1000, 568), (1000, 584), (-300, 584)], (0.62, 0.61, 0.58), 1.6)        # the far kerb
    st.poly(k, [(-300, 584), (1000, 584), (1000, 790), (-300, 790)], st.ROAD, 1.6)
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(1.2)
    for y in range(596, 790, 16):
        c.move_to(-300, y); c.line_to(1000, y); c.stroke()
    for y, hh, x0, x1 in ((606, 10, 150, 430), (634, 14, 135, 440), (668, 20, 118, 452), (712, 28, 96, 466)):
        st.poly(k, [(x0, y), (x1, y), (x1 + 6, y + hh), (x0 - 6, y + hh)], (0.93, 0.92, 0.88), 1.2)
    st.poly(k, [(-300, 790), (1000, 790), (1000, 960), (-300, 960)], (0.20, 0.20, 0.21), 1.6)        # the near kerb, ours
    c.set_source_rgb(0.62, 0.62, 0.64); c.set_line_width(8); c.move_to(60, 584); c.line_to(60, 250); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(60, 584); c.line_to(60, 250); c.stroke()
    st.lamp_head(k, 60, 250, 0.8)


def _loc2(k, name):
    if name == "seat3":
        seat3(k); return None
    if name == "C_side":
        c_side(k); return lambda c_: sc.ons.vignette(c_, 0.5)
    return _loc0(k, name)


sc._loc = _loc2
PX, PF = 300, 716                                            # where she stands on the crossing (side view)
CAR_S = 1.45                                                 # v11 (proportion audit): the limousine against the people: roof at Don's shoulder, bonnet at her hip (was 1.0: a toy)


TUCK = [False]
RING_GOLD = [False]                                          # (24 Nov, Tomas's pick) Dad's ring a plain gold band here: no red stone (the film's red is the envelope's heart, the neon and the fire)
CAT_LENS = [False]                                           # (25 Nov, Tomas: "I liked it before, when the cat leapt straight at the camera") the lens of fur again, two eyes on every drawing of it, no fangs
CAT_SOFT = [False]                                           # (24 Nov, cold test: "a monster") 0:00 the cat leaps across the frame, whole, in four drawings: no lens full of fur, no fangs
WALK12 = [False]                                             # (24 Nov, Tomas's pick) her cat's walk over the crossing: two strides in twelve drawings (was one in six)
GIVE = [False]                                               # (24 Nov, Tomas: "who hands what to whom?") 2.2-2.3: Dad's ringed hand comes out of the dark holding the envelope out; the Client takes it, looks, puts it under his lapel
CATWALK = [False]                                            # (24 Nov) her cat's walk (on4_anim.catwalk) over the crossing and along the fire escape
PEEK = [False]                                               # (24 Nov, Tomas: "the cat's head is bad; put her looking out of the window above?") 2.2-2.3: she comes up in the window over the car, her gloves on its sill, follows the envelope, ducks before he looks up
PEEK_WIN = (336, 150, 476, 312)                              # clear of the narration card's rows (to y 196, the second row to about x 330)
DENSE = [False]                                              # (24 Nov, Tomas: where else is the film thin?) twelve different drawings a second in 2.2-2.3, 6.3-6.6, 8.1 and the fall of 2.4: held figures breathe, eyes travel, the fall has its in-betweens
T7_SLAM = [32]                                               # the drawing the bin's lid slams on (the sound reads it)
LAW = [False]                                                # (24 Nov) one scale law on the crossing (on4_cross.dscale): her walk in grows by it; she lies as she fell (the same rig), no other drawing
CRASH = [False]                                              # (24 Nov, Tomas's picks) the bump restaged: see t3
TEETER = [False]                                             # (24 Nov, cold test of film v14: "a frozen picture") the second between the tap and the fall is acted: eyes to the bumper, a sway onto it and off
T3_MARKS = {"toot": 12.0 / 32.0, "bump": 21.0 / 32.0}        # where the sounds fall, as fractions of 3.1 + 3.2


def t3():
    """v24 with CRASH (Tomas's picks, 24 Nov): the car brakes, its nose down, and stops a hair short; a tap; it rocks
    back. Her mask is knocked askew. A beat: she stands, palm out. Then she goes over slowly, stiff as a plank, in
    the pose she stood in, and lands (the frame shakes). Don blows his whistle on the tap and waves GO all through.
    v3: the whole beat from the side, one car. She comes over the crossing toward us; Don, on the far kerb, holds STOP
    out at her side; she stops; he flips it, GO to the car, the toot; the car drives in from the right; the bump."""
    fr = []
    STOPP = oc.pm.ik(-1, -30, oc.BT + 60) + oc.pm.ik(1, 96, oc.HY + 30)
    RUN = (-50, 30, 50, -40); RUN2 = (40, -30, -40, 30)
    D_STOP = ("stop", "confused", dict(paddle_side="STOP", chin=1))
    D_EDGE = ((-8, 0, 92, -40), "confused", dict(paddle_side="EDGE", chin=1))
    D_GO = ("wave", "pleased", dict(paddle_side="GO", paddle_ang=0.10, whistle_in=True))
    STOPX = PX + 40 + 170 * CAR_S
    def side(cx, don, pam, burst=False, pitch=0.0, shake=(0, 0), mask=0.0, dust=False):
        kind, px, pf, ps, arms, gest, lean, face, look = pam[:9]
        dpose, dface, dkw = don
        def beam(k):                                         # v21 (review: "a double silhouette at her legs"): the headlights' beam on the road, under her
            c = k.c
            if cx < 900:
                g = cairo.LinearGradient(cx - 170 * CAR_S, 0, cx - 170 * CAR_S - 250, 0)
                g.add_color_stop_rgba(0, 1, 1, 0.92, 0.5); g.add_color_stop_rgba(1, 1, 1, 0.92, 0)
                c.set_source(g); c.move_to(cx - 168 * CAR_S, 724 - 72 * CAR_S); c.line_to(cx - 168 * CAR_S - 262, 600); c.line_to(cx - 168 * CAR_S - 262, 720); c.line_to(cx - 168 * CAR_S, 724 - 52 * CAR_S); c.close_path(); c.fill()
            gshadow(k, 170, 598, 30, 5); gshadow(k, cx, 728, 160 * CAR_S, 8, 0.5)            # Don's, the car's
            if kind == "up":
                gshadow(k, px, pf + 2, 70 * ps, 11 * ps)
            else:
                gshadow(k, PX + 6, PF + 4, 120, 8)                                           # under her, lying
        walk = pam[10] if len(pam) > 10 else None
        def after(k):
            c = k.c
            if walk:                                         # her cat's walk: knees, hips, shoulders (drawn here: the plain cast has no knees)
                _pam(k, P("pam_cat", px + walk["dx"] * ps, pf, ps, pose(arms, gest), face, look, tilt=walk["tilt"], twist=walk["twist"], hunt=walk["hunt"]), 1.0, 1.0, walk["rot"], walk["kn"])
            if kind == "down":
                c.save(); c.translate(PX, PF - 6); c.scale(0.6, 0.6); c.translate(-330, -690); ly.body(k); ly.head(k, *ly.HEAD, ly.ANG); c.restore()
            rx = cx + 112 * CAR_S                                # braking: the nose down about the rear wheel
            c.save(); c.translate(rx, 724); c.rotate(pitch); c.translate(-rx, -724)
            car.side(k, cx, 724, CAR_S)
            c.restore()
            if burst:
                sc._burst(k, PX + 34, PF - 60, 40 if not CRASH[0] else 22)
            if dust:                                             # where she lands: her head, her heels
                sc._burst(k, PX - 150, PF - 2, 16); sc._burst(k, PX + 120, PF + 2, 12)
        cast = [P("don", 170, 596, 0.42, dpose, dface, (0.9, -0.2), **dkw)]
        if kind == "up" and not walk:
            cast.append(P("pam_cat", px, pf, ps, pose(arms, gest), face, look, lean=lean))
        oc.MASK_TILT[0] = mask
        if kind == "up" and len(pam) > 9 and pam[9]:         # her head behind her body as she lands (on4_scenes: tilt)
            cast[-1] = (cast[-1][0], cast[-1][1], dict(cast[-1][2], tilt=pam[9]))
        try:
            return draw(shot("3.1", loc="C_side", cam=(300 + shake[0], 610 + shake[1], 1.45), cast=cast, protect=(), before=beam, after=after))
        finally:
            oc.MASK_TILT[0] = 0.0
    side = lazy(side)
    OFF = 1200
    NW_ = 12 if WALK12[0] else 6
    for i in range(NW_ if CATWALK[0] else 0):                # her cat's walk over the crossing: one stride in the six drawings
        import on4_anim as an_
        t = i / float(NW_ - 1); y_ = 610 + (PF - 610) * t
        ar_, ge_, kn_, rot_, dx_, kw_ = an_.catwalk(i / 6.0)
        fr.append(side(OFF, D_STOP, ("up", PX, y_, 1.203 * (0.42 + 0.14 * (y_ - 596.0) / 176.0), ar_, ge_, 0.0, "peer", (0.0, 0.1), 0.0,
                                     dict(kn=kn_, rot=rot_, dx=dx_, **kw_))))
    for i in range(0 if CATWALK[0] else 6):                  # she comes over the crossing, after the car
        t = i / 5.0
        fr.append(side(OFF, D_STOP, ("up", PX, 610 + (PF - 610) * t, (0.44 + 0.18 * t) if not LAW[0] else 1.203 * (0.42 + 0.14 * (610 + (PF - 610) * t - 596.0) / 176.0), RUN if i % 2 == 0 else RUN2,
                                     ("fist", "fist"), 0.0, "peer", (0.8, -0.2))))
    STAND = ("up", PX, PF, 0.62, HERO, ("fist", "fist"), 0.0, "approve", (-0.9, -0.3))               # she sees STOP: stops dead
    fr += [side(OFF, D_STOP, STAND)] * 5
    fr.append(side(OFF, D_EDGE, STAND))                      # the flip
    fr += [side(OFF, D_GO, STAND)] * 3                       # GO, the toot, to the car
    FACE = lambda lean, dy, face: ("up", PX + lean * 60, PF + dy, 0.62, STOPP, ("relax_s", "palm"), -lean, face, (1.0, -0.1))
    if CRASH[0]:
        D_GO2 = ("wave", "pleased", dict(paddle_side="GO", paddle_ang=0.30, whistle_in=True))
        go = lambda j: D_GO if j % 2 == 0 else D_GO2             # he waves it on, all through
        DOWN = ("down", 0, 0, 0, HERO, ("fist", "fist"), 0, "", (0, 0))
        for j, cx in enumerate((STOPX + 330, STOPX + 230, STOPX + 140)):                             # the car drives in; her palm to it
            fr.append(side(cx, go(j), FACE(0, 0, "approve")))
        for j, (dx, pt) in enumerate(((78, -0.012), (38, -0.022), (16, -0.026))):                     # it brakes: the nose goes down
            fr.append(side(STOPX + dx, go(j + 1), FACE(0, 0, "approve"), pitch=pt))
        fr.append(side(STOPX + 10, D_GO, FACE(0, 0, "approve"), pitch=-0.012))                        # stopped, a hair short
        hit = len(fr)
        fr.append(side(STOPX, D_GO, FACE(0.03, 0, "doubt"), burst=True, shake=(4, 0), mask=0.16))     # the tap (his whistle)
        fr.append(side(STOPX + 6, D_GO2, FACE(0.02, 0, "doubt"), pitch=0.010, shake=(-2, 0), mask=0.30))   # it rocks back
        fr.append(side(STOPX + 5, D_GO, FACE(0.0, 0, "doubt"), mask=0.30))
        if TEETER[0]:                                        # the beat acted, in the same four keys: her eyes go down to the bumper on her hip and back up; she sways onto it, then off it, and over
            FACE2 = lambda lean, look, sag: ("up", PX + lean * 60, PF, 0.62, oc.pm.ik(-1, -30, oc.BT + 60) + oc.pm.ik(1, 96 - sag * 0.3, oc.HY + 30 + sag), ("relax_s", "palm"), -lean, "doubt", look)
            for j, (ln, lk, sg) in enumerate(((-0.02, (0.8, 0.7), 10), (-0.06, (0.7, 1.0), 26), (-0.06, (0.7, 1.0), 30), (-0.02, (1.0, -0.5), 12))):
                fr.append(side(STOPX + 5, go(j + 1), FACE2(ln, lk, sg), mask=0.30 + 0.04 * j))
        for j in range(0 if TEETER[0] else 4):                                                        # a beat: she stands, palm out, the mask askew
            fr.append(side(STOPX + 5, go(j + 1), FACE(0.0, 0, "doubt"), mask=0.30))
        PLANK = lambda ln: ("up", PX + ln * 30, PF - 12 * (ln / 1.38) ** 2, 0.62, STOPP, ("relax_s", "palm"), -ln, "doubt", (1.0, -0.1))   # about her heels; her head comes down where the lying drawing has it
        if LAW[0]:
            DOWN = ("up", PX + 45, PF - 14, 0.62, STOPP, ("relax_s", "palm"), -1.5, "doubt", (0.9, -0.6))   # as she fell: on4_cross.LX, LY_, LEAN
        for j, ln in enumerate((0.02, 0.06, 0.12, 0.22, 0.36, 0.54, 0.78, 1.06, 1.38)):               # over she goes, slowly, a plank
            fr.append(side(STOPX + 5, go(j), PLANK(ln), mask=0.30))
        thud = len(fr)
        if LAW[0]:                                           # (the review of the stills, Tomas: the plank stays, it bounces) she lands, comes up a hand's breadth, settles; the raised palm rocks after her
            LIE = lambda ln, ax, ay: ("up", PX + 45, PF - 14, 0.62, oc.pm.ik(-1, -30, oc.BT - 30) + oc.pm.ik(1, ax, ay), ("relax_s", "palm"), -ln, "doubt", (0.9, -0.6), (1.5 - ln) * -0.9 + (ay + 128) * 0.004)
            seq = [(1.50, 50, -128, (0, 7), True), (1.42, 58, -142, (0, -3), False), (1.36, 64, -150, (0, 0), False), (1.44, 56, -136, (0, 0), False),
                   (1.50, 44, -120, (0, 3), False), (1.47, 53, -131, (0, 0), False), (1.50, 50, -128, (0, 0), False)]
            for j, (ln, ax, ay, sh, du) in enumerate(seq):
                fr.append(side(STOPX + 5, go(j), LIE(ln, ax, ay), shake=sh, dust=du))
            for j in range(3):
                fr.append(side(STOPX + 5, go(j + 1), DOWN))
            T3_MARKS.update(toot=12.0 / len(fr), bump=hit / float(len(fr)), thud=thud / float(len(fr)))
            return fr
        fr.append(side(STOPX + 5, D_GO, DOWN, shake=(0, 7), dust=True))
        fr.append(side(STOPX + 5, D_GO2, DOWN, shake=(0, -3)))
        for j in range(6):
            fr.append(side(STOPX + 5, go(j), DOWN))                                                   # she lies; he still waves GO
        T3_MARKS.update(toot=12.0 / len(fr), bump=hit / float(len(fr)), thud=thud / float(len(fr)))
        return fr
    for cx in (STOPX + 330, STOPX + 230, STOPX + 140, STOPX + 70, STOPX + 24):                     # the car drives in; she turns her palm to it
        fr.append(side(cx, D_GO, FACE(0, 0, "approve")))
    fr.append(side(STOPX + 6, D_GO, FACE(0, 0, "approve")))
    hit = side(STOPX, D_GO, FACE(0.16, 0, "approve"), burst=True)
    fr += [hit, hit]
    fr.append(side(STOPX, D_GO, FACE(0.45, 6, "doubt")))
    fr.append(side(STOPX, D_GO, FACE(0.8, 14, "doubt")))
    fr.append(side(STOPX, D_GO, FACE(1.15, 26, "doubt")))
    fr += [side(STOPX, D_GO, ("down", 0, 0, 0, HERO, ("fist", "fist"), 0, "", (0, 0)))] * 8          # she lies; he still waves GO
    return fr


def t6():
    """3.3-3.5 in the same side camera (Tomas, rough v2), one long shot, 7 s: she lies under the bumper; Don comes off the
    kerb to the bonnet, lays his glove on it, holds it up to his eye: clean; her small wave; the rear window comes down,
    the ringed hand lets the bills go, they drift onto her; the car backs away; two shadows walk in, pluck the bills
    off her, step over her and go. Nobody looks down."""
    fr = []
    STOPX = PX + 40 + 170 * CAR_S
    CA, CB = (300, 610, 1.45), (440, 480, 0.95)
    BILLS = [(196, 682), (236, 700), (262, 686), (292, 702), (322, 688), (350, 700)]   # v10 (Tomas): more of them; six land on her, Don catches a seventh
    DX, DY, DS = 380, 772, 0.56                                  # v5: Don on the road in front of the bonnet, nearer than the car
    DX2 = 600                                                    # v19 (cold test v13: every bill read as his): by the rear window, away from her
    def f(i):
        cam = CA if i < 36 else lerp(CA, CB, ease(min(1.0, (i - 36) / 6.0)))
        if st.TOWN[0] and i >= 36:                           # (24 Nov, review: the action a thin band in an empty frame) nearer by a fifth and lower in
            CR, CL = (492, 570, 1.15), (398, 570, 1.0)       # the frame; first on the rear window and Don, then it follows the bills over to her (all of her: x 128-668; no nearer than 1.0 holds her head and Don both)
            cam = lerp(CA, CR, ease(min(1.0, (i - 36) / 6.0))) if i < 50 else lerp(CR, CL, ease(min(1.0, (i - 50) / 10.0)))
        cx = STOPX + (0 if i < 57 else ((i - 57) / 7.0) ** 2 * 420)                # the car backs away
        if i < 9:                                                                    # Don comes to the bonnet
            t = i / 8.0; don = P("don", 170 + (DX - 170) * t, 596 + (DY - 596) * t, 0.42 + (DS - 0.42) * t, "stand", "neutral", (0.9, 0.2), paddle_side="GO", paddle_ang=0.9)
        elif i < 32:                                                                 # v5: his glove along the bonnet, back and forth; his back to her
            w = (72, -24) if (i // 3) % 2 else (58, -10)
            don = P("don", DX, DY, DS, (-8, 0) + w, "neutral", (0.9, 0.6), paddle_side="GO", paddle_ang=0.9, lean=0.10)
        elif i < 40:                                                                 # clean
            don = P("don", DX, DY, DS, "stand", "pleased", (0.9, 0.3), paddle_side="GO", paddle_ang=0.9)
        elif i < 46:                                                                 # v19: along the car to its rear window (away from her)
            t = (i - 40) / 6.0
            don = P("don", DX + (DX2 - DX) * t, DY, DS, "stand", "pleased", (0.9, -0.2), paddle_side="GO", paddle_ang=0.9)
        elif i < 62:                                                                 # his bill first, into his hand; then GO, while hers fall on her
            don = P("don", DX2, DY, DS, "wave", "pleased", (0.6, -0.9) if i < 54 else (0.8, -0.2), paddle_side="GO", paddle_ang=0.10, whistle_in=(i >= 54 and i % 6 < 3))
        else:
            t = min(1.0, (i - 62) / 8.0); don = P("don", DX2 - (DX2 - 170) * t, DY - (DY - 596) * t, DS - (DS - 0.42) * t, "stand", "neutral", (-0.8, 0), paddle_side="GO", paddle_ang=0.9)
        wave = 24 <= i < 38 and (i // 3) % 2 == 0
        TH = (PX - 112, PX + 104)                                                      # v8 (Tomas): one at her head, one at her feet
        LIFT, GO = 73, 76                                                           # they take the money, pick her up, carry her off
        cdx = -32.0 * max(0, i - GO)                                                # the carry: everything moves left together
        cdy = -34.0 * min(1.0, max(0.0, (i - LIFT) / 3.0)) + (4 if (i > GO and i % 2) else 0)
        def thug_at(j):
            t = (i - (60 + j * 2)) / 7.0
            if t < 0:
                return None
            if t < 1:
                return (780 - (780 - TH[j]) * t, t, "in")
            return (TH[j] + cdx, t, "take" if i < GO else "go")
        def after(k):
            c = k.c
            hands = {}
            gshadow(k, PX + 6 + cdx, PF + 4, 120, 8, 0.45 if i < LIFT else 0.25)     # under her; the car's; Don's
            gshadow(k, cx, 728, 160 * CAR_S, 8, 0.5); gshadow(k, don[1][0], don[1][1] + 2, 70 * don[1][2], 11 * don[1][2])
            for j in (0, 1):                                                         # the shadows first: they stand behind her, she stays whole
                th = thug_at(j)
                if th is None:
                    continue
                x, t, ph = th
                st.thug(k, x, 700, 0.55, "open" if (ph != "take" and int(t * 6) % 2) else (-30, 20, 30, -20), seed=4500 + j,
                        hands=("grab", "grab") if ph != "in" else ("relax", "relax"), lean=0.0)
                hands[j] = (x + 10, 700 - 196, ph, t)                                 # the bill held up over his head
            c.save(); c.translate(PX + cdx, PF - 6 + cdy); c.scale(0.6, 0.6); c.translate(-330, -690); ly.body(k); ly.head(k, *ly.HEAD, ly.ANG)
            if wave:
                sc._wave(k)
            c.restore()
            car.side(k, cx, 724, CAR_S)
            sc.draw_cast(k, [don])                                                   # in front of the car, not on it
            wx, wy = cx + 74 * CAR_S, 724 - 86 * CAR_S                                               # the rear window
            if 44 <= i < 62:
                c.set_source_rgb(0.02, 0.02, 0.03); c.rectangle(cx + 38 * CAR_S, 724 - 96 * CAR_S, 72 * CAR_S, 22 * CAR_S); c.fill()   # the glass down
            if 46 <= i < 60:                                                         # the cuff and the ringed hand out of it
                st.poly(k, [(wx + 30, wy - 6), (wx - 8, wy - 2), (wx - 6, wy + 12), (wx + 30, wy + 10)], dc.VELVET, 1.6)
                kit.ellipse(k, wx - 16, wy + 8, 11, 8, dc.SKIN_F, 7801, shadow=False, lw=1.6)
                c.set_source_rgb(*st.GOLD); c.rectangle(wx - 20, wy + 3, 6, 6); c.fill()
            def bill(x, y, ang):
                ly.bill(k, x, y, ang, 2.0, seed=0)
                c.save(); c.translate(x, y); c.rotate(ang); c.set_source_rgb(0.12, 0.16, 0.10)
                c.select_font_face("sans-serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(20)
                c.move_to(-6, 7); c.show_text("$"); c.restore()
            for j, (bx, by) in enumerate(BILLS):                                     # the bills: let go, drifting onto her; then up into a shadow's fist
                t0 = 50 + j * 1.5                                                 # v19: hers after his
                if i < t0:
                    continue
                t = min(1.0, (i - t0) / 9.0)
                x = wx - 16 + (bx - (wx - 16)) * t; y = wy + 14 + (by - (wy + 14)) * t * t + math.sin(t * 9 + j) * 8 * (1 - t) - 150 * math.sin(math.pi * min(1.0, t * 1.2))   # v19: tossed up over the roof, away from Don
                ang = 0.4 + j + t * 3
                own = hands.get(j % 2)                                               # three each
                if own and own[2] != "in":
                    hx, hy, ph, tt_ = own
                    u = min(1.0, (tt_ - 1.0) / 0.5)
                    n_ = j // 2                                                      # a fan in his fist, beside his head (not over his face)
                    x, y, ang = x + (hx + 46 + n_ * 5 - x) * u, y + (hy + 34 - n_ * 12 - y) * u, ang * (1 - u) + (0.5 - 0.3 * n_) * u
                if x > -30:
                    bill(x, y, ang)
            if 44 <= i < 60:                                                         # v19: his, first and alone: out of the ringed hand into his, a look, into his vest
                dxn = don[1][0]; dyn = don[1][1]
                if i < 48:
                    t = (i - 44) / 4.0; x = wx - 16 + (dxn + 44 - (wx - 16)) * t; y = wy + 14 + (dyn - 150 - (wy + 14)) * t; ang = 0.2
                elif i < 54:
                    x, y, ang = dxn + 44, dyn - 150, -0.2
                else:
                    t = min(1.0, (i - 54) / 5.0); x, y, ang = dxn + 44 - 40 * t, dyn - 150 + 50 * t, -0.2 - t
                bill(x, y, ang)
        return draw(shot("3.1", loc="C_side", cam=cam, cast=[], protect=(), after=after))
    f = lazy(f)
    return [f(i) for i in range(84)]


# ---- T4 -----------------------------------------------------------------------------------------------------------------
def t4():
    fr = []
    UP = oc.CAT_POSES["triumph2"][0]; DOWN = (-8, 0, 8, 0)
    def held(sid, b, **over):
        sc.BREATH[0] = b
        try:
            return draw(shot(sid, **over))
        finally:
            sc.BREATH[0] = 1.0
    held = lazy(held)
    BR = lambda i, a=0.008, per=30.0: 1.0 + a * math.sin(2 * math.pi * i / per)
    if DENSE[0]:                                             # 56 keys for 6.3 + 6.6 (4.7 s), none repeated; 7.1 is its own shot (on4_anim)
        for i in range(10):
            fr.append(held("6.3", BR(i)))                    # held up, in the light: Well? (she breathes: waiting)
        for i in range(4):
            fr.append(held("6.3", BR(10 + i), loc="stage_dark", after=None))
    else:
        for _ in range(6):
            fr.append(draw(shot("6.3")))                         # held up, in the light: Well?
        off = draw(shot("6.3", loc="stage_dark", after=None))    # v3: the light goes out while we still see all of her
        fr += [off, off, off]
    def close(t, face, look, b=1.0):
        arms = lerp(UP, DOWN, ease(min(1.0, t)) + max(0.0, t - 1.0))
        cast = [P("pam_cat", 262, 950, 1.5, pose(arms, ("relax_s", "fist")), face, look, env=True, rim=True)]
        sc.BREATH[0] = b
        try:
            return draw(shot("6.6", cast=cast))
        finally:
            sc.BREATH[0] = 1.0
    close = lazy(close)
    if DENSE[0]:
        n = 0
        for lx in (-0.3, -0.7, -0.9, -0.9, -0.85, -0.5, 0.1, 0.6, 0.9, 0.9, 0.85, 0.6):            # her eyes cross the room and back: nobody
            fr.append(close(0.0, "hopeful", (lx, 0.05 * math.sin(n)), BR(14 + n))); n += 1
        for j in range(14):                                                                        # the arm comes slowly down; her shoulders with it; it swings a little past and back
            t = (j + 1) / 12.0 if j < 12 else (1.07, 1.0)[j - 12]
            fr.append(close(t, "doubt" if t < 0.5 else "fade", (0.3, 0.3 + 0.5 * t), BR(14 + n) - 0.012 * t)); n += 1
        for i in range(16):
            fr.append(close(1.0, "fade", (0.4 - 0.02 * i, 0.9), BR(14 + n) - 0.012 - 0.0012 * i)); n += 1   # Of course. (a little lower with each breath)
        return fr
    for look in ((-0.9, 0), (-0.9, 0), (0.9, 0), (0.9, 0), (0, 0), (0, 0)):                        # her eyes cross the room: nobody
        fr.append(close(0.0, "hopeful", look))
    for t in (0.1, 0.25, 0.4, 0.55, 0.7, 0.82, 0.92, 1.0):                                         # the arm comes slowly down
        fr.append(close(t, "doubt" if t < 0.5 else "fade", (0.3, 0.3 + 0.5 * t)))
    for _ in range(6):
        fr.append(close(1.0, "fade", (0.4, 0.9)))            # Of course.
    for _ in range(8):
        fr.append(draw(shot("7.1")))                         # the cut: asleep on the counter, the arm up
    return fr


# ---- T5 -----------------------------------------------------------------------------------------------------------------
def blend(a, b, t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(s)
    c.set_source_surface(a, 0, 0); c.paint(); c.set_source_surface(b, 0, 0); c.paint_with_alpha(t)
    return s


SIGN_OUT = [False]
CARRY2 = [False]                                             # (25 Nov, cold test of v22: "she floats into the shot") 3.6: carried at their hands' height, then dropped: she falls the drop in three drawings
PEEL2 = [False]                                              # (25 Nov, cold test of v22: "the peel pops into the corner") it falls from the flick to the ground in three drawings, her eyes after it
LOOP2 = [False]                                              # (25 Nov, Tomas's picks on the loop) the dark held 1 s (was 2.5), the lane comes up through it over 1.2 s (was 0.4); the eyes open where the cat will leap from; one rain through the seam (on4_weather draws it: LOOP_RAIN, LOOP_MIX); the opening 6 drawings shorter
LOOP_RAIN = [0.0]; LOOP_MIX = [0.0]
EYES2 = (230, 270, 688, 10)                                  # the eyes in the dark: where the cat's are on its first drawing (cat_over "in" under LOOP2)
END_HOLD = [14]                                              # the drawings she lies for before the room goes dark (film v16: 6)


MUG_HEART = [None]                                           # (28 Nov, Tomas) f(cairo ctx, x, y): the mug ending's object under the loop's heart, in place of the envelope
END81 = [None]                                               # (28 Nov, the mug ending) a function (cam) -> 8.1's drawing: the dark comes on it; no held 8.1 keys here


def t5():
    import on4_props as pr
    import random
    fr = []
    hx, hy = pr.LAMP[0] - 40, pr.LAMP[1] - 90
    ax, ay = st.A_LAMP
    HX, HY = 387, 239                                        # frame 0's neon heart (measured)
    b = (hx - (ax - 270) / 1.6, hy - (ay - 480) / 1.6, 1.6)   # v3: wider, the sleeper in frame; the lamp's head on frame 0's streetlamp
    if DENSE[0]:
        def held81(b):
            sc.BREATH[0] = b
            try:
                return draw(shot("8.1"))
            finally:
                sc.BREATH[0] = 1.0
        held81 = lazy(held81)
        for i in range(0 if END81[0] else END_HOLD[0]):
            fr.append(held81(1.0 + 0.011 * math.sin(2 * math.pi * i / 16.0)))   # the rota over the cups, her head down; asleep, she breathes
    else:
      for _ in range(6):
        fr.append(draw(shot("8.1")))                         # the rota over the cups, her head down
    r = random.Random(5)
    def close(d, rain, bl=0, pu=0.0):
        import sys
        held = [(m, m.shredder) for m in list(sys.modules.values()) if callable(getattr(m, "shredder", None))]
        for m, _f in held:                                   # v5: no shredder in the last shot (seen in the dark by both cold viewers)
            m.shredder = lambda *a, **kw: None
        try:
            s = END81[0](b) if END81[0] else draw(shot("8.1", cam=b, protect=()))
        finally:
            for m, f_ in held:
                m.shredder = f_
        if SIGN_OUT[0]:                                      # the wall sign cut by the frame's corner ("...ST CLIENT"): out of this shot, the wall in its place
            import struct
            s.flush(); b_, g_, r_, _a = struct.unpack_from("4B", bytes(s.get_data()), int(44 * s.get_height() / 960) * s.get_stride() + 4 * int(262 * s.get_width() / 540))   # (8 Dec) any size
            cw = cairo.Context(s); gw = cairo.LinearGradient(218, 0, 258, 0)
            gw.add_color_stop_rgba(0, r_ / 255.0, g_ / 255.0, b_ / 255.0, 1); gw.add_color_stop_rgba(1, r_ / 255.0, g_ / 255.0, b_ / 255.0, 0)
            cw.set_source(gw); cw.rectangle(0, 0, 258, 92); cw.fill()
        c0 = cairo.Context(s)                                # the internal-mail envelope, leaning on the monitor's foot (its heart where frame 0's neon heart is)
        if MUG_HEART[0]:
            MUG_HEART[0](c0, HX, HY)
        else:
            c0.save(); c0.translate(HX, HY + 16); c0.rotate(-0.08)
            c0.rectangle(-24, -30, 48, 40); c0.set_source_rgb(*pr.ENV); c0.fill_preserve(); c0.set_source_rgb(*INK); c0.set_line_width(1.6); c0.stroke()
            c0.restore()
        s = dark(s, 0.88 * d, ax, ay + 20)
        c0 = cairo.Context(s)                                # its heart, after the dark: it stays lit, the one red, and turns into frame 0's
        g = cairo.RadialGradient(HX, HY, 4, HX, HY, 80)
        g.add_color_stop_rgba(0, st.NEON[0], st.NEON[1], st.NEON[2], 0.45 * d); g.add_color_stop_rgba(1, st.NEON[0], st.NEON[1], st.NEON[2], 0)
        c0.set_source(g); c0.paint()
        oc.seal(c0, HX, HY, 22 * (1.0 + 0.04 * pu))        # (review) as big as frame 0's neon heart; DENSE: it beats (never on the last drawings: the loop)
        c = cairo.Context(s); g = cairo.LinearGradient(0, ay + (110 if DENSE[0] else 180), 0, ay + (300 if DENSE[0] else 236))   # v4: the floor (the shredder) goes first; DENSE: a soft edge, not a line across the room
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, min(1.0, d * 1.6))
        c.set_source(g); c.paint()
        if rain and CAT[0]:                                  # v6: two eyes open in the dark; the loop, and the cat leaps
            import cat_on as ct
            c = cairo.Context(s)
            for ex in ((EYES2[0], EYES2[1]) if LOOP2[0] else (118, 150)):
                ct._eye(c, ex, (EYES2[2] if LOOP2[0] else 640) + (2 if bl == 2 else 0), EYES2[3] if LOOP2[0] else 9, "closed" if (rain < 0.5 or bl == 1) else "open", slit=rain >= 1.0)
        LOOP_RAIN[0] = max(float(rain), min(1.0, max(0.0, (d - 0.55) / 0.45)))
        if rain and not LOOP2[0]:
            c = cairo.Context(s); c.set_source_rgba(1, 1, 1, 0.5 * rain); c.set_line_width(2)
            for _ in range(80 if DENSE[0] else 26):
                x = ax + (r.uniform(-ax, 540 - ax) if DENSE[0] else r.uniform(-90, 90)); y = ay + (r.uniform(-ay, 800 - ay) if DENSE[0] else r.uniform(20, 260))   # DENSE: over the whole frame: rain, not a fault under the desk
                c.move_to(x, y); c.line_to(x - 5, y + 22); c.stroke()
        return s
    close = lazy(close); blend_ = lazy(blend)
    if DENSE[0] and LOOP2[0]:
        def blend2(a, b, t):
            LOOP_MIX[0] = t
            return blend(a, b, t)
        blend2 = lazy(blend2)
        for j in range(12):                                  # the room goes dark: 1 s
            fr.append(close(0.25 + 0.75 * ease((j + 1) / 12.0), 0, 0, 0.0))
        last = None
        for j in range(10):                                  # the eyes open, one blink: 0.83 s
            last = close(1.0, 0.3 + 0.7 * min(1.0, j / 5.0), 1 if j in (7, 8) else 0, 0.0); fr.append(last)
        street = t1()[0]                                     # frame 0 itself, the drawing the film opens on (the board's 1.1 has cast shadows and another shadow man: the last drawing was never quite the first)
        for j in range(14):                                  # the lane comes up through the dark: 1.17 s; the lamp is the streetlamp
            fr.append(blend2(last, street, ease((j + 1) / 14.0)))
        return fr
    if DENSE[0]:                                             # 58 keys for 8.1 + 8.2 (4.8 s): the dark comes evenly; the rain is drawn afresh on every key; the eyes open
        beat = lambda j: max(0.0, math.sin(2 * math.pi * j / 10.0)) ** 2
        for j in range(20):
            fr.append(close(0.25 + 0.75 * ease((j + 1) / 20.0), 0, 0, beat(j)))
        last = None
        for j in range(18):                                  # the eyes open; a blink; they drop a little and come back; still for the loop
            last = close(1.0, 0.3 + 0.7 * min(1.0, j / 8.0) if j < 16 else 1.0, 1 if j in (10, 11) else (2 if j in (13, 14) else 0), beat(20 + j) if j < 14 else 0.0); fr.append(last)
        street = draw(shot("1.1"))
        for t in (0.17, 0.33, 0.5, 0.67, 0.83, 1.0):         # the dissolve: the lamp is the streetlamp (as before: the loop)
            fr.append(blend_(last, street, t))
        return fr
    for d in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.0, 1.0):                                    # the room goes dark round the lamp
        fr.append(close(d, 0))
    last = None
    for rn in (0.4, 0.7, 1.0, 1.0, 1.0, 1.0):                                                      # rain under it
        last = close(1.0, rn); fr.append(last)
    street = draw(shot("1.1"))
    for t in (0.17, 0.33, 0.5, 0.67, 0.83, 1.0):                                                   # the dissolve: the lamp is the streetlamp
        fr.append(blend_(last, street, t))
    for _ in range(6):
        fr.append(street)
    return fr


# ---- T7 -----------------------------------------------------------------------------------------------------------------
def peel(c, x, y, s=1.0, ang=0.0):
    """a banana peel: three flaps off a stub. GOLD exactly, so the accent pass keeps a little of its colour."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for a in (-1.15, 0.0, 1.15):
        c.save(); c.rotate(a)
        c.move_to(-7, 0); c.curve_to(-12, 14, -8, 30, 0, 40); c.curve_to(8, 30, 12, 14, 7, 0); c.close_path()
        c.set_source_rgb(*st.GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
        c.restore()
    c.rectangle(-4, -12, 8, 13); c.set_source_rgb(0.25, 0.2, 0.12); c.fill()
    c.restore()


def t7():
    """2.4, v6 (Tomas): she climbs the fire escape, leans over the rail to see, goes over it into the bin below; the lid
    slams on the narrator's last word. A beat. The lid lifts: she comes up with a banana peel on her ear, sees it,
    flicks it off, hero pose, as if nothing happened. 55 drawings, 4.6 s."""
    PY, RY, GY = 330, 256, 716                               # the platform, the rail's top, the ground
    BX0, BX1, BY = 200, 420, 566                             # the bin: its mouth
    S_ = 0.50
    def bin_back(k, lid):
        c = k.c
        st.poly(k, [(BX0 + 8, BY - 6), (BX1 - 8, BY - 6), (BX1 - 8, BY + 30), (BX0 + 8, BY + 30)], (0.06, 0.06, 0.07), 2.0)   # the dark inside
        if lid > 0:                                          # the lid open: hinged at the back, standing up behind her
            h = 150 * lid
            st.poly(k, [(BX0 - 6, BY - 4), (BX1 + 6, BY - 4), (BX1 - 4, BY - 4 - h), (BX0 + 4, BY - 4 - h)], (0.30, 0.30, 0.32), 2.4)
    def bin_front(k, lid, shake=0):
        c = k.c
        c.save(); c.translate(shake, 0)
        st.poly(k, [(BX0, BY), (BX1, BY), (BX1 - 10, GY), (BX0 + 10, GY)], (0.24, 0.25, 0.26), 2.6)
        c.set_source_rgb(*INK); c.set_line_width(2)
        for x in (BX0 + 52, BX0 + 110, BX0 + 168):
            c.move_to(x, BY + 14); c.line_to(x, GY - 10); c.stroke()
        st.poly(k, [(BX0 - 8, BY - 8), (BX1 + 8, BY - 8), (BX1 + 8, BY + 8), (BX0 - 8, BY + 8)], (0.34, 0.34, 0.36), 2.4)        # the rim
        for x in (BX0 + 28, BX1 - 28):                                                                                          # wheels
            kit.ellipse(k, x, GY, 13, 13, (0.08, 0.08, 0.09), 7700 + x, shadow=False, lw=2)
        if lid == 0:
            st.poly(k, [(BX0 - 10, BY - 22), (BX1 + 10, BY - 22), (BX1 + 10, BY - 6), (BX0 - 10, BY - 6)], (0.30, 0.30, 0.32), 2.4)
        c.restore()
    def scene(k):                                            # the ground, a pavement line; the platform's shadow on the wall
        c = k.c
        import on4_posters as po; po.lane(k)                 # (24 Nov) bills on the brick over the bin, opt-in
        st.poly(k, [(-10, GY), (550, GY), (550, 970), (-10, 970)], (0.20, 0.20, 0.21), 2.0)
        sc.platform(k, PY)
    LX = 165                                                 # v20: the ladder she climbs, its rungs every 28 (in frame: 105 cut her at the edge)
    def ladder(k):
        c = k.c
        c.set_source_rgb(0.10, 0.10, 0.11); c.set_line_width(5)
        for x_ in (LX - 30, LX + 30):
            c.move_to(x_, PY - 10); c.line_to(x_, GY - 120); c.stroke()
        c.set_line_width(4)
        for y_ in range(PY + 10, GY - 120, 28):
            c.move_to(LX - 30, y_); c.line_to(LX + 30, y_); c.stroke()
    BMX = (BX0 + BX1) / 2.0
    def f(pam=None, lid=0, shake=0, fall=None, pl=None, burst=False, clip=False, climb=None, tilt=0.0, walkp=None):
        def before(k):
            scene(k)
            k.c.save(); k.c.translate(BMX, GY); k.c.rotate(tilt); k.c.translate(-BMX, -GY)      # the bin rocks about its wheels
            bin_back(k, lid)
            k.c.restore()
            if climb is not None:
                ladder(k)
        def after(k):
            c = k.c
            if walkp is not None:                            # along the platform in her cat's walk
                _pam(k, walkp[0], 1.0, 1.0, walkp[2], walkp[1])
            if climb is not None:                            # v20 (review): hands on rungs, the opposite foot up, turned to the wall
                cp, ckn = climb
                _pam(k, cp, 1.0, 1.0, 0.0, ckn)
            sc.railing(k, RY)
            pts = None
            if fall and len(fall) > 3:                       # DENSE: her arms and legs come after her body; she tucks before she goes in
                x, y, ang, lag, tuck = fall
                c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
                arms = lerp(HERO, oc.pm.ik(-1, -70, -250) + oc.pm.ik(1, 96, -236), lag)
                kn = dict(drop=22 * tuck, l=(-6 * lag, 0, -1), r=(10 * lag, 10 * tuck, -1)) if (tuck > 0.05 or lag > 0.05) else None
                _pam(k, P("pam_cat", x, y + 60, S_, pose(arms, ("relax_s", "relax_s")), "doubt", (0, 0.9), rim=True), 1.0, 1.0 - 0.08 * tuck, 0.0, kn)
                c.restore()
            elif fall:                                       # over the rail: drawn in front of it, turning
                x, y, ang = fall
                c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
                sc.draw_cast(k, [P("pam_cat", x, y + 60, S_, pose(lerp(HERO, oc.CAT_POSES["triumph2"][0], 0.8), ("relax_s", "relax_s")), "doubt", (0, 0.9), rim=True)])
                c.restore()
            if clip and pam:                                 # in the bin: only what shows above its rim
                pts = sc.draw_cast(k, [pam])
            c.save(); c.translate(BMX, GY); c.rotate(tilt); c.translate(-BMX, -GY)
            bin_front(k, lid, shake)
            c.restore()
            if burst and DENSE[0]:                           # not a matched pair: a big one where she hit, a small one, a third late
                sc._burst(k, BX0 + 40, BY - 20, 30); sc._burst(k, BX1 + 20, BY - 8, 15)
            elif burst:
                sc._burst(k, BX0 - 16, BY - 14, 26); sc._burst(k, BX1 + 16, BY - 14, 26)
            if pl:
                peel(c, *pl)
            return pts
        return draw(shot("2.4", cam=(270, 462, 1.45), cast=[pam] if (pam and not clip) else [], before=before, after=after, protect=()))
    f = lazy(f)
    fr = []
    for i in range(8):                                       # up the ladder, rung over rung
        t = i / 7.0
        fy = PY + 150 * (1 - t)
        side = 1 if (i // 2) % 2 else -1                     # which hand is high
        def rung_y(y_):                                       # the nearest rung at or above a height
            r0 = PY + 10
            return r0 + 28 * math.floor((y_ - r0) / 28.0)
        hi = (rung_y(fy - 300 * S_) - fy) / S_; lo = (rung_y(fy - 200 * S_) - fy) / S_
        arms = oc.pm.ik(-1, -60, hi if side < 0 else lo) + oc.pm.ik(1, 60, hi if side > 0 else lo)
        lift = 40
        kn = dict(drop=0, l=(0, lift if side > 0 else 0, -1), r=(0, lift if side < 0 else 0, 1))    # the foot opposite the high hand is up
        fr.append(f(climb=(P("pam_cat", LX, fy, S_, pose(arms, ("grab", "grab")), "peer", (0.3, -0.9), rim=True), kn)))
    for i in range(9 if CATWALK[0] else 0):                  # along the platform: a stride and a half, her eyes on the street below
        import on4_anim as an_
        t = i / 8.0
        ar_, ge_, kn_, rot_, dx_, kw_ = an_.catwalk(i / 6.0)
        fr.append(f(walkp=(P("pam_cat", LX + (310 - LX) * t + dx_ * S_, PY, S_, pose(ar_, ge_), "peer", (0.6, 0.7), rim=True, **kw_), kn_, rot_)))
    for i in range(0 if CATWALK[0] else 9):                  # along the platform, her eyes on the street below
        t = i / 8.0
        fr.append(f(P("pam_cat", LX + (310 - LX) * t, PY - (5 if i % 2 else 0), S_, "hero", "peer", (0.6, 0.7), rim=True)))
    NL = 10 if DENSE[0] else 12
    for i in range(NL):                                      # further over the rail, and further
        t = i / float(NL - 1)
        fr.append(f(P("pam_cat", 310, PY, S_, "hero", "peer" if t < 0.75 else "doubt", (0.4, 1.0), lean=0.62 * t * t + (0.03 if i % 2 else 0), rim=True)))
    FALL = ((330, 300, 1.7), (325, 400, 2.9), (318, 500, 3.3))
    if DENSE[0]:                                             # the fall drawn through: she tips, her heels come over her head, she turns, and goes in head first
        FALL = ((316, 262, 0.95, 0.2, 0.0), (324, 286, 1.35, 0.6, 0.0), (329, 318, 1.8, 1.0, 0.0), (329, 362, 2.3, 1.0, 0.2), (326, 410, 2.75, 0.8, 0.6),
                (322, 458, 3.1, 0.5, 1.0), (318, 505, 3.3, 0.3, 1.0))
    for fl in FALL:   # over she goes, head first
        fr.append(f(fall=fl))
    T7_SLAM[0] = len(fr)
    if DENSE[0]:                                             # the lid slams; the bin rocks over and back; the lid jumps once and settles
        for ld, sh, tl, bu in ((0, 5, 0.045, True), (0.10, -3, 0.030, False), (0.04, 2, -0.018, False), (0, 0, 0.008, False), (0, 0, 0.0, False)):
            fr.append(f(lid=ld, shake=sh, tilt=tl, burst=bu))
    else:
      fr.append(f(lid=0, burst=True, shake=5))                 # the lid slams (the narrator's last word)
      fr.append(f(lid=0, shake=-4))
      for _ in range(5):
        fr.append(f(lid=0))                                  # a beat
    IN = lambda dy, face, look, arms="hero", lean=0.0: P("pam_cat", 310, BY + 150 - dy, S_, arms, face, look, clip_y=BY, lean=lean, rim=True)
    HEADY = lambda dy: BY + 150 - dy - 232 * S_ * 1.0
    def up(dy, lid, face, look, arms="hero", peel_on=True, pl=None):
        p = IN(dy, face, look, arms)
        return f(p, lid=lid, clip=True, pl=pl if pl else ((310 + 34, HEADY(dy) - 26, 0.9, 0.5) if peel_on else None))
    up = lazy(up)
    fr.append(up(20, 0.3, "fade", (0, 0)))                   # the lid lifts: ears, a peel
    fr.append(up(55, 0.7, "fade", (0, 0)))
    for dy in (90, 110, 112, 112):                           # up to the chest; the peel hangs on her ear
        fr.append(up(dy, 1.0, "fade", (0.2, 0.2)))
    for _ in range(3):                                       # her eyes go up to it
        fr.append(up(112, 1.0, "doubt", (0.8, -1.0)))
    FLICK = pose(oc.pm.ik(-1, -30, oc.BT - 30) + oc.pm.ik(1, 44, -150), ("relax_s", "fist"))
    fr.append(up(112, 1.0, "peer", (0.8, -1.0), arms=FLICK))                                        # a flick
    fr.append(up(112, 1.0, "peer", (0.6, -0.4), arms=FLICK, pl=(420, HEADY(112) - 70, 0.9, 1.9)))
    fr.append(up(112, 1.0, "proud", (0.3, 0), pl=(470, HEADY(112) + 10, 0.9, 3.2)))
    if PEEL2[0]:                                             # down the bin's side to the ground, turning; her eyes go down with it
        y0_ = HEADY(112) + 10
        for j, u in enumerate((0.35, 0.7, 1.0)):
            fr.append(up(114, 1.0, "proud", (0.4, 0.2 + 0.4 * u), pl=(470 - 50 * u, y0_ + (GY - 6 - y0_) * u * u, 0.9, 3.2 + 1.2 * u)))
    while len(fr) < 55:                                      # hero pose, in a bin: nothing happened
        fr.append(up(116, 1.0, "proud", (0.5, -0.2), peel_on=False, pl=(420, GY - 6, 0.9, 1.5) if PEEL2[0] else (452, GY - 6, 0.9, 1.5)))   # PEEL2: it lies where it fell, whole in the frame
    return fr


# ---- T8 -----------------------------------------------------------------------------------------------------------------
def t8():
    """3.6, v9 (Tomas): the two shadows carry her in from the right, the money up in their fists, and drop her at the
    club's door; they walk on and out. She lies there; then she comes up off the pavement stiff as a plank, puts her
    mask straight, and stands where 4.1 finds her. 57 drawings, 4.75 s, in 4.1's camera."""
    import on4_lying as ly
    CAM = (300, 640, 1.8)                                     # v11: people at the door's scale (the arch 1.1 of her), the camera in on them
    X0, GYp = 400, 714                                       # where 4.1 has her; the pavement
    def bill(k, x, y, ang):
        c = k.c
        ly.bill(k, x, y, ang, 1.2, seed=0)
        c.save(); c.translate(x, y); c.rotate(ang); c.set_source_rgb(0.12, 0.16, 0.10)
        c.select_font_face("sans-serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(12)
        c.move_to(-3, 4); c.show_text("$"); c.restore()
    def f(i):
        carry = i < 15
        cx = X0 - 70 + (1 - i / 14.0) * 250 if carry else X0 - 70         # her middle while carried (she lies head to the left)
        lift = -30 + (3 if i % 2 else 0) if carry else min(0, -30 + (i - 14) * 16)
        if CARRY2[0]:
            lift = (-120 + (3 if i % 2 else 0)) if carry else -120 * (1 - ease(min(1.0, (i - 14) / 3.0)) ** 2)
        cast = []
        if i >= 30:                                          # up off the pavement, stiff as a plank, about her heels
            t = ease(min(1.0, (i - 30) / 11.0))
            if i < 44:
                over = {42: 0.13, 43: -0.06}.get(int(round(i)), 0.0) if LAW[0] else 0.0     # past upright, back, still (Tomas: the plank rises, with the overshoot)
                cast = [P("pam_cat", X0, GYp, 0.50, "hero", "doubt", (0.2, -0.4), lean=-1.45 * (1 - t) + over, rim=True, tilt=-0.6 * over)]
            elif i < 51:
                cast = [P("pam_cat", X0, GYp, 0.50, "mask_fix", "doubt", (-0.4, -0.2), rim=True)]
            else:
                cast = [P("pam_cat", X0, GYp, 0.50, "hero", "approve", (-0.4, -1), rim=True)]
        def after(k):
            c = k.c
            for j, off in enumerate((-78, 72)):              # the shadows: one at her head, one at her feet; then on, and out to the left
                x = cx + off if carry else X0 - 70 + off - max(0, i - 18) * 22
                if x < -60:
                    continue
                if LAW[0]:                                   # Dad's two bodyguards (dh_cast.guard), at her scale; both hands under her, the money pocketed
                    import on4_cross as xc
                    moving = carry or i >= 18
                    gs0 = xc.GS; xc.GS = 0.375
                    try:
                        xc.guard(k, x, GYp - 8, xc.G_CARRY if carry else xc.G_WALK, j == 1, 1600 + j * 40, 0.0, (i * 1.9 + j * 0.5) if moving else None)
                    finally:
                        xc.GS = gs0
                    continue
                st.thug(k, x, GYp - 8, 0.40, "open" if i % 2 else (-30, 20, 30, -20), seed=4500 + j,
                        hands=("grab", "grab") if carry or i < 18 else ("grab", "relax"), lean=0.0)
                for n_ in range(3):                             # v10: a fan of three in his fist, beside his head
                    bill(k, x + 40 + n_ * 4, GYp - 8 - 112 - n_ * 9, 0.5 - 0.3 * n_)
            if i < 30 and LAW[0]:                            # carried and dropped as she fell: the same rig, stiff, her palm still up
                STOPP_ = oc.pm.ik(-1, -30, oc.BT - 30) + oc.pm.ik(1, 50, -128)
                sc.draw_cast(k, [P("pam_cat", cx + 70, GYp - 4 + lift, 0.50, pose(STOPP_, ("relax_s", "palm")) if i < 22 else "hero", "doubt", (0.9, -0.6), lean=(-1.5 + (0.045 * math.sin(i * math.pi / 2.0 - 0.9) if carry else (0.10 if i in (16, 17) else 0.0))) if i < 22 else -1.45, rim=True, tilt=(0.09 * math.sin(i * math.pi / 2.0 - 2.2)) if carry else 0.0)])
            elif i < 30:
                c.save(); c.translate(cx, GYp - 6 + lift); c.scale(0.47, 0.47); c.translate(-330, -690); ly.body(k); ly.head(k, *ly.HEAD, ly.ANG); c.restore()
            if i in (16, 17):                                # dropped
                sc._burst(k, X0 - 150, GYp - 4, 16); sc._burst(k, X0 + 6, GYp - 4, 16)
        return draw(shot("4.1", cam=CAM, cast=cast, after=after, protect=()))
    f = lazy(f)
    return [f(i) for i in range(57)]


# ---- T9 -----------------------------------------------------------------------------------------------------------------
A_X, A_Y, A_S = 225, 700, 0.86
A_RISE = 150
TADA = oc.pm.ik(-1, -118, -292) + oc.pm.ik(1, 118, -292)      # both arms up and out: the bow after each number
FLOAT = oc.pm.ik(-1, -126, -274) + oc.pm.ik(1, 122, -214)     # v14: one arm higher than the other


KNEE = [None]


def _knee_legs(k, seed, stance=1.0):
    """Pam-Cat's legs with knees (v16, opt-in through _pam(knee=...); her own pam_xmas._legs is untouched). The method is
    dh_poses._leg's: a thigh and a shin along hip, knee, ankle, a round knee. KNEE[0] = dict(drop, l, r): the hips come
    down by `drop` body units; each leg (dx, lift, dir): the ankle moved sideways and lifted, the knee to its dir side."""
    px = oc.px
    c = k.c
    kn = KNEE[0]; D = kn.get("drop", 0.0)
    L = (-12) - (px.HEM - 6); half = L / 2.0
    for side, key in ((-1, "l"), (1, "r")):
        dx, lift, dr = kn.get(key, (0, 0, side))
        hip = (side * 15, px.HEM - 6); ank = (side * 15 * stance + dx, -12 - D - lift)
        vx, vy = ank[0] - hip[0], ank[1] - hip[1]
        d = min(math.hypot(vx, vy), L - 0.01)
        h = math.sqrt(max(0.0, half * half - (d / 2) ** 2))
        mx, my = hip[0] + vx / 2, hip[1] + vy / 2
        n = math.hypot(vx, vy) or 1.0
        knee = (mx + dr * h * (vy / n), my - dr * h * (vx / n))
        for (ax, ay), (bx, by), w in ((hip, knee, 23), (knee, ank, 20)):
            ang = math.atan2(by - ay, bx - ax); nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
            px.cut(k, [(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], px.TROUSERS, shadow=False, lw=1.8)
        px.ellipse(k, knee[0], knee[1], 11, 11, px.TROUSERS, seed + 60 + side, shadow=False, lw=1.8)
        o = 1 if side > 0 else -1
        px.ellipse(k, ank[0] + o * 3, ank[1] + 6, 15, 8, px.TRAINER, seed + 70 + side * 15, lw=2)


def _pam(k, p, sx=1.0, sy=1.0, rot=0.0, knee=None):
    """her figure with a squash (sx, sy) and a turn about her feet; knee=dict(drop, l, r): bent legs (see _knee_legs)."""
    who, a, kw = p
    c = k.c
    D = (knee or {}).get("drop", 0.0) * a[2]
    c.save(); c.translate(a[0], a[1]); c.rotate(rot); c.scale(sx, sy); c.translate(-a[0], -a[1] + D)
    old = oc.px._legs
    if knee:
        KNEE[0] = knee; oc.px._legs = _knee_legs
    try:
        o = sc.draw_cast(k, [p])["pam_cat"]
    finally:
        oc.px._legs = old; KNEE[0] = None
    c.restore()
    def tr(pt):
        dx, dy = (pt[0] - a[0]) * sx, (pt[1] + D - a[1]) * sy
        return (a[0] + dx * math.cos(rot) - dy * math.sin(rot), a[1] + dx * math.sin(rot) + dy * math.cos(rot))
    return dict(head=tr(o["head"]), hands=[tr(h) for h in o["hands"]])


def _jet(c, x0, y0, L, i):
    """the breath of fire, v15: a point at her lips, then a ragged body with licks torn off its top and bottom edge; three
    skins (NEON, GOLD, white-hot), sparks. Its shape changes every drawing."""
    if L < 8:
        return
    import random
    k_ = L / 300.0
    for w, col, ln in ((1.0, st.NEON, 1.0), (0.60, st.GOLD, 0.90), (0.24, (1.0, 0.97, 0.86), 0.70)):
        r = random.Random(i * 7 + int(w * 10))
        n = 12; up, dn = [], []
        for j in range(n + 1):
            u = j / float(n)
            xx = x0 + L * ln * u; yy = y0 - 46 * u * u * ln * k_
            half = (2 + 100 * (u ** 1.25) * k_) * w
            lick = (1.0 + (0.55 if j % 2 else -0.15) * r.random()) if j > 1 else 1.0
            up.append((xx + (10 * r.random() if j % 2 else 0), yy - half * lick))
            lick = (1.0 + (0.45 if j % 2 == 0 else -0.15) * r.random()) if j > 1 else 1.0
            dn.append((xx, yy + half * 0.75 * lick))
        c.new_path(); c.move_to(x0, y0)
        for pt in up:
            c.line_to(*pt)
        tipx = x0 + L * ln; tipy = y0 - 46 * ln * k_
        q = -0.95
        while q < 0.8:                                       # v16: its end in licks of every length, none alike
            dq = 0.16 + 0.34 * r.random()
            c.curve_to(tipx + 10 * w, tipy + (q + dq * 0.2) * 100 * w * k_, tipx + (20 + 95 * r.random()) * w * k_, tipy + (q + dq * 0.3) * 100 * w * k_,
                       tipx + (30 + 110 * r.random()) * w * k_, tipy + (q + dq * 0.55 - 0.1) * 100 * w * k_)
            c.line_to(tipx - (4 + 22 * r.random()) * w, tipy + (q + dq) * 100 * w * k_)
            q += dq
        for pt in reversed(dn):
            c.line_to(*pt)
        c.close_path(); c.set_source_rgb(*col); c.fill()
    r = random.Random(i)
    if k_ > 0.6:                                             # two flames torn off its end
        for j in range(2):
            fx_, fy_ = x0 + L * (1.12 + 0.12 * j) , y0 - 46 * k_ - 60 + 110 * j + 20 * r.random()
            for rr, col in ((15 - 4 * j, st.NEON), (8 - 2 * j, st.GOLD)):
                c.new_path(); c.move_to(fx_ - rr, fy_); c.curve_to(fx_ - rr, fy_ - rr, fx_ + rr * 0.4, fy_ - rr * 0.8, fx_ + rr * 1.6, fy_ - rr * 1.4)
                c.curve_to(fx_ + rr, fy_ - rr * 0.2, fx_ + rr, fy_ + rr * 0.8, fx_, fy_ + rr * 0.8); c.close_path(); c.set_source_rgb(*col); c.fill()
    for j in range(9):                                       # sparks
        u = r.random()
        c.new_path(); c.arc(x0 + L * (0.3 + 0.85 * u), y0 - 30 - 150 * u * r.random() + 90 * (r.random() - 0.3), 2.2 + 2 * r.random(), 0, 2 * math.pi)
        c.set_source_rgb(*st.GOLD); c.fill()


def _warm(s, x, y, r, a):
    """the fire's light on her, laid over the graded frame so it keeps its colour"""
    if a <= 0:
        return s
    c = cairo.Context(s)
    g = cairo.RadialGradient(x, y, 4, x, y, r)
    g.add_color_stop_rgba(0, st.GOLD[0], st.GOLD[1], st.GOLD[2], a); g.add_color_stop_rgba(1, 1.0, 0.45, 0.2, 0)
    c.set_source(g); c.paint()
    return s


def t9():
    """6.0, v14 (after the review of the stills): the camera in (1.4) and rising with her; a bow after each number, so
    three numbers read as three. 1: five knives (blade, guard, handle) in a high arc clear of her face; four come down
    into the boards beside her, the fifth she catches in her teeth; bow. 2: the torch up, she rocks back, then forward
    with a tongue of fire the width of the stage; it burns the curtain's edge; bow, the knife to her belt. 3: she
    rises off the boards, one arm higher than the other, turning a little. 43 drawings, 3.6 s."""
    X, Y, S_ = A_X, A_Y, A_S
    def f(i):
        cam = (290, 560, 1.4)
        land = 0; teeth = False; scorch = 0.0; sx = sy = 1.0; rot = 0.0; kn = None
        if i < 9:                                            # 1: the knives up
            up = i % 4 < 2
            arms = oc.pm.ik(-1, -84, -306 if up else -236) + oc.pm.ik(1, 84, -236 if up else -306)
            pam = P("pam_cat", X, Y, S_, pose(arms, ("relax_s", "relax_s")), "proud", (0.0, -0.9), rim=True)
            sy = 1.0; kn = dict(drop=6 if up else 0)                  # v16: she gives at the knees with each throw
        elif i < 11:                                         # they come down beside her; her head back, the mouth open for the last
            land = int((i - 8) * 2); teeth = i >= 10
            pam = P("pam_cat", X, Y, S_, pose(lerp(HERO, TADA, 0.4), ("relax_s", "relax_s")), "approve", (0.0, -1.0), rim=True); rot = -0.06; kn = dict(drop=10)
        elif i < 14:                                         # the bow: arms up and out, the knife in her teeth
            land = 4; teeth = True
            pam = P("pam_cat", X, Y, S_, pose(TADA, ("relax_s", "relax_s")), "proud", (0.3, -0.3), rim=True); rot = 0.05; kn = dict(drop=8 if int(i) == 11 else 4, l=(-3, 0, -1), r=(3, 0, 1))   # the bow: a small curtsey, her head tipped by the knife's weight
        elif i < 17:                                         # 2: the torch up, the breath in: she rocks back
            land = 5; teeth = False                        # she has spat the fifth into the boards
            t = min(1.0, (i - 13) / 3.0)
            arms = oc.pm.ik(-1, -40, oc.BT + 60) + oc.pm.ik(1, 84, -292)
            pam = P("pam_cat", X, Y, S_, pose(arms, ("fist", "fist")), "proud", (0.6, -1.0), rim=True); rot = -0.17 * t; kn = dict(drop=8 * t, r=(10 * t, 0, 1))
        elif i < 25:                                         # forward with it
            land = 5
            arms = oc.pm.ik(-1, -40, oc.BT + 60) + oc.pm.ik(1, 84, -292)
            pam = P("pam_cat", X, Y, S_, pose(arms, ("fist", "fist")), "approve", (0.9, -0.2), rim=True); rot = 0.13 + (0.02 if i % 2 else 0); kn = dict(drop=14, l=(-16, 0, -1), r=(14, 0, 1))      # a lunge into it
            scorch = max(0.0, min(1.0, (i - 21) / 3.0))
        elif i < 28:                                         # the bow
            land = 5; scorch = 1.0
            pam = P("pam_cat", X, Y, S_, pose(TADA, ("fist", "fist")), "proud", (0.3, -0.3), rim=True); kn = dict(drop=8 if int(i) == 25 else 4, l=(-3, 0, -1), r=(3, 0, 1))
        else:                                                # 3: off the boards
            t = ease(min(1.0, (i - 28) / 8.0)); land = 5; scorch = 1.0
            pam = P("pam_cat", X, Y - A_RISE * t, S_, pose(lerp(HERO, FLOAT, t), ("relax_s", "relax_s")), "proud", (0.0, -0.8), rim=True)
            rot = tab((-0.20, -0.26, -0.12, 0.16, 0.24, 0.10, -0.06, 0.03), i - 28) if i < 35 else 0.05 + 0.03 * math.sin(i * 0.6)   # v15: off balance, over, back, found
            kn = dict(drop=0, r=(8 * t, 44 * t, 1), l=(-4 * t, 6 * t, -1))      # v16: one knee drawn up, the other leg hanging
            cam = (290, 560 - 110 * t, 1.4)
        def after(k):
            c = k.c
            sc.stage_marks(k, knives=land, scorch=scorch, t=i, flame=(1.0 if i < 28 else max(0.35, 1.0 - (i - 28) / 10.0)) if sc.BURN[0] else 0.0)
            if 14 <= i < 28:                                 # the torch's shaft first, so her fist closes over it
                c.push_group(); p0 = _pam(k, pam, sx, sy, rot, kn); c.pop_group()
                tx, ty = p0["hands"][1]
                c.set_source_rgb(0.24, 0.24, 0.25); c.set_line_width(9); c.set_line_cap(1); c.move_to(tx - 3, ty + 26); c.line_to(tx + 5, ty - 50); c.stroke()
                c.set_source_rgb(*INK); c.rectangle(tx - 6, ty - 66, 22, 18); c.fill()
            pts = _pam(k, pam, sx, sy, rot, kn)
            sc._spot_on(k)
            hx, hy = pts["head"]
            if i < 9:
                for j in range(5):                           # a high oval, clear of her face
                    a_ = i * 0.8 + j * 1.257
                    sc.knife(c, X + 124 * math.cos(a_), hy - 215 - 78 * math.sin(a_), a_ * 2.2, 2.0)
            elif i < 11:
                for j in range(min(land, 4), 4):                     # the rest still falling, points down, each over its own mark, each at its own height
                    kx, ky = sc.KNIFE_AT[j][0], 500 + (i - 9) * 90 + j * 34
                    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(2)
                    for d_ in (-9, 0, 9):
                        c.move_to(kx + d_, ky - 60); c.line_to(kx + d_, ky - 130 - 10 * abs(d_)); c.stroke()
                    sc.knife(c, kx, ky, math.pi + 0.08 * (j - 1.5), 2.0)
                if not teeth:
                    sc.knife(c, hx + 6, hy - 150, math.pi, 2.0)          # the fifth, straight down at her
            if teeth:
                gy = hy + 38                                          # v16: bitten: her mouth dark round the blade, the top teeth on it, the handle out one side
                c.save(); c.translate(hx, gy); c.rotate(rot + 0.10)
                c.new_path(); c.save(); c.scale(15, 10); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.10, 0.05, 0.06); c.fill()
                sc.knife(c, -20, 2, math.pi / 2, 1.9)
                c.set_source_rgb(0.99, 0.99, 0.97)
                for tx_ in (-10, -3, 4):
                    c.rectangle(tx_, -8, 6, 7)
                c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()
                c.set_source_rgb(0.72, 0.30, 0.34); c.set_line_width(3)   # her lips over them
                c.new_path(); c.arc(0, -2, 15, math.pi * 1.12, math.pi * 1.88); c.stroke()
                c.restore()
            if 14 <= i < 28:
                tx, ty = pts["hands"][1]
                for rr, col in ((22 + 3 * (i % 2), st.NEON), (13, st.GOLD), (5, (1.0, 0.97, 0.86))):   # the torch's own flame: a quarter bigger
                    bx_, by_ = tx + 5, ty - 66
                    c.new_path(); c.move_to(bx_ - rr * 0.7, by_); c.curve_to(bx_ - rr, by_ - rr, bx_, by_ - rr * 1.3, bx_ + 2, by_ - rr * 2.2)
                    c.curve_to(bx_ + rr * 0.6, by_ - rr * 1.2, bx_ + rr, by_ - rr * 0.6, bx_ + rr * 0.7, by_); c.close_path(); c.set_source_rgb(*col); c.fill()
            if 17 <= i < 25:
                grow = tab((0.10, 0.0, 0.45, 0.9, 1.0, 1.0, 0.95, 0.0), i - 17)   # v15: a small puff, nothing, then all of it, then gone
                _jet(c, hx + 24, hy + 36, 310 * grow, i)
            if 24 <= i < 31:                                 # one ember left, coming down
                u = (i - 24) / 7.0
                c.new_path(); c.arc(hx + 250 - 40 * u + 14 * math.sin(i * 1.3), hy - 30 + 230 * u, 4.5, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.92, 0.70); c.fill()
                c.new_path(); c.arc(hx + 250 - 40 * u + 14 * math.sin(i * 1.3), hy - 30 + 230 * u, 2.2, 0, 2 * math.pi); c.set_source_rgb(*st.GOLD); c.fill()
            if i >= 28:
                t = ease(min(1.0, (i - 28) / 8.0))
                c.save(); c.translate(X, Y + 4); c.scale(70 - 34 * t, 9 - 4 * t); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(0, 0, 0, 0.55); c.fill()   # her shadow left on the boards
                if t >= 1:
                    for j in range(5):
                        a_ = j * 1.257 + i * 0.5
                        sc._burst(k, hx + 120 * math.cos(a_), hy + 60 + 110 * math.sin(a_), 9)
        sc.MARKS[0] = False
        try:
            out = draw(shot("6.0", cam=cam, cast=[], after=after, protect=()))
            if 19 <= i < 24:                                 # the fire's light on her face and glove
                out = _warm(out, 300, 400, 230, 0.34)
            elif 14 <= i < 28:                               # the torch's: her hand, her cheek
                out = _warm(out, 380, 330, 120, 0.22)
            return out
        finally:
            sc.MARKS[0] = True
    f = lazy(f)
    return [f(i) for i in range(43)]


def t10():
    """6.05, the booth, 11 drawings: the fire's light crosses the Client's face and is gone; ash comes down on the plan.
    He does not look up. (Drawn after the grade, so the light keeps its colour.)"""
    def g(i):
        s = draw(shot("6.05"))
        c = cairo.Context(s)
        a = max(0.0, math.sin(min(1.0, i / 6.0) * math.pi)) * 0.42
        if a > 0:
            g = cairo.RadialGradient(560, 380, 20, 560, 380, 620)
            g.add_color_stop_rgba(0, st.GOLD[0], st.GOLD[1], st.GOLD[2], a); g.add_color_stop_rgba(0.5, st.NEON[0], 0.3, 0.2, a * 0.5); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
            c.set_source(g); c.paint()
        for j in range(9):                                   # ash, onto the plan
            y = 300 + (i - 3) * 34 + j * 23
            if 300 < y < 512:
                c.set_source_rgba(0.12, 0.12, 0.12, 0.9); c.rectangle(150 + (j * 53) % 150 + 6 * math.sin(i + j), y, 5, 4); c.fill()
        return s
    g = lazy(g)
    return [g(i) for i in range(11)]


def t11():
    """6.07, 28 drawings, 2.33 s, v16 (knees): she hangs, waiting; her eyes cross the room; the arms sink, the drawn-up
    knee comes down. Nothing. She drops: lands deep in her knees, arms out; one knee gives, a hand goes down for the
    boards and misses; she sits down hard, legs out: dust. Then up over one knee, a hand on it; she stands, brushes
    her coat off twice as if nothing had happened, and is ready."""
    X, Y, S_ = A_X, A_Y, A_S
    LOW = oc.pm.ik(-1, -110, -150) + oc.pm.ik(1, 110, -150)
    REACH = oc.pm.ik(-1, -96, -250) + oc.pm.ik(1, 128, -96)
    BRUSH = (oc.pm.ik(-1, -30, oc.BT + 60) + oc.pm.ik(1, 24, -190), oc.pm.ik(-1, -30, oc.BT + 60) + oc.pm.ik(1, 44, -150))
    def f(i):
        rot = 0.0; dust = 0; kn = None; cam = (290, 560, 1.4); h = 0; dxp = 0
        if i < 16:                                           # v19 (cold test v13 read a leap): she hangs longer, waiting; smile goes; arms and knee come down
            look = ((0, -0.3), (0, -0.3), (-0.9, 0), (-0.9, 0), (-0.9, 0), (0.9, 0), (0.9, 0), (0.9, 0), (0, 0.2), (0, 0.2), (0, 0.2), (0, 0.4), (0, 0.6), (0, 0.8), (0, 0.9), (0, 0.9))[int(i)]
            u = max(0, i - 8) / 8.0
            pam = P("pam_cat", X, Y - A_RISE + 3 * math.sin(i * 0.9), S_, pose(lerp(FLOAT, HERO, u), ("relax_s", "relax_s")), "proud" if i < 4 else ("hopeful" if i < 10 else "doubt"), look, rim=True)
            rot = 0.05; cam = (290, 450, 1.4); h = 1.0; kn = dict(drop=0, r=(8 * (1 - u), 44 * (1 - u), 1), l=(-4 * (1 - u), 6 * (1 - u), -1))
        elif i < 18:                                         # down: arms left above her, legs trailing
            t = min(1.0, (i - 15) / 2.0)
            pam = P("pam_cat", X, Y - A_RISE * (1 - t * t), S_, pose(TADA, ("relax_s", "relax_s")), "doubt", (0, 1), rim=True)
            cam = (290, 450 + 110 * t, 1.4); h = 1 - t; kn = dict(drop=0, l=(-6, 10, -1), r=(6, 16, 1))
        elif i < 20:                                         # the boards: deep in her knees, arms out
            d = tab((44, 54), i - 18)
            pam = P("pam_cat", X, Y, S_, pose(LOW, ("relax_s", "relax_s")), "doubt", (0, 0.9), rim=True)
            kn = dict(drop=d, l=(-16, 0, -1), r=(16, 0, 1)); cam = (290, 560 + (8 if int(i) == 18 else 0), 1.4); dust = 2 if int(i) == 18 else 1
        elif i < 23:                                         # one knee gives; a hand goes down for the boards
            j = i - 20
            rot = tab((0.10, 0.26, 0.44), j)
            pam = P("pam_cat", X, Y, S_, pose(lerp(LOW, REACH, tab((0.5, 0.9, 1.0), j)), ("relax_s", "relax_s")), "doubt", (0.8, 0.9), rim=True)
            kn = dict(drop=tab((62, 78, 92), j), l=(-10, 0, -1), r=(tab((30, 52, 70), j), 0, 1))
        elif i < 26:                                         # sat down hard, legs out in front of her
            j = i - 23
            rot = 0.0; dxp = 34
            pam = P("pam_cat", X + dxp, Y, S_, pose(LOW, ("relax_s", "relax_s")), "fade", (0, 1), rim=True)
            kn = dict(drop=100 - (4 if int(j) == 0 else 0), l=(-58, 0, -1), r=(62, 0, 1)); dust = 3 - int(j); cam = (290, 560 + (8 if int(j) == 0 else 0), 1.4)
        elif i < 30:                                         # up over one knee, a hand on it
            t = min(1.0, (i - 25) / 4.0)
            pam = P("pam_cat", X + 34 * (1 - t), Y, S_, pose(lerp(LOW, HERO, t), ("relax_s", "relax_s")), "fade", (0.2, 0.6), rim=True)
            kn = dict(drop=100 * (1 - t) ** 1.4, l=(-40 * (1 - t), 0, -1), r=(30 * (1 - t), 0, 1)); rot = -0.08 * math.sin(t * math.pi)
        elif i < 32:
            pam = P("pam_cat", X, Y, S_, "hero", "fade", (0.2, 0.3), rim=True); kn = dict(drop=4 if int(i) == 30 else 0)
        elif i < 35:                                         # she brushes her coat off: nothing happened
            pam = P("pam_cat", X, Y, S_, pose(BRUSH[int(i) % 2], ("relax_s", "flat")), "peer", (0.5, 0.8), rim=True)
        else:
            pam = P("pam_cat", X, Y, S_, "hero", "peer", (0.3, 0.3), rim=True)
        def after(k):
            c = k.c
            _pam(k, pam, 1.0, 1.0, rot, kn); sc._spot_on(k)
            if h > 0:
                c.save(); c.translate(X, Y + 4); c.scale(36 + 34 * (1 - h), 5 + 4 * (1 - h)); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(0, 0, 0, 0.55); c.fill()
            if dust > 0:                                     # dust off the boards
                u = (3 - dust) / 3.0
                for sgn in (-1, 1):
                    for j in range(3):
                        c.new_path(); c.arc(X + dxp + sgn * (60 + 34 * u + j * 22), Y - 8 - 16 * u - (j % 2) * 9, 9 + 10 * u, 0, 2 * math.pi)
                        c.set_source_rgba(0.80, 0.80, 0.78, 0.5 * (1 - u * 0.8)); c.fill()
        return draw(shot("6.07", cam=cam, cast=[], after=after, protect=()))
    f = lazy(f)
    return [f(i) for i in range(36)]


# ---- T12 ----------------------------------------------------------------------------------------------------------------
OTS44 = [False]                                              # (24 Nov, cold test of film v14: "whose arm pulls the curtain?") 4.4: over her shoulder, not through her eyes


def t12():
    """4.4, v18 (Tomas: a POV of her going in; review): her eyes. Through the arch (its bulbs warm) and down the passage,
    charcoal walls, the light only at its end and wet on the floor; two drawings of white; a velvet curtain: her arm in
    from the frame's left, the wrist bent, the glove's fingers closed on the cloth; it parts in soft uneven folds; the
    hall ahead, nearer with each step, ending on the booth under THE HOUSE ALWAYS COLLECTS. Nobody turns. 36 drawings, 3.0 s."""
    import on4_club as cl
    fr = []
    cl.PASSAGE_DARK[0] = True
    try:
        def g1(i):                                           # the passage
            u = i / 12.0
            z = 1.45 * (5.2 ** (u ** 1.5))
            bob = 5 * math.sin(i * math.pi / 3) / z
            s_ = draw(shot("4.3", cam=(270, 545 + 50 * u + bob, z), cast=[], protect=()))
            if i >= 11:
                c = cairo.Context(s_); c.set_source_rgba(1, 1, 0.96, (i - 10) / 3.0); c.paint()
            return s_
    finally:
        pass
    g1 = lazy(g1); fr += [g1(i) for i in range(13)]
    for _ in range(2):                                       # the light
        s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(s_); c.set_source_rgb(1, 1, 0.96); c.paint(); fr.append(s_)
    FOLD = [0, 26, 70, 92, 140, 172, 230, 252, 300, 340]      # uneven folds
    def g2(i):                                               # the hall
        u = i / 20.0
        z = 1.0 + 0.50 * ease(u)
        cx_ = 240 - 90 * ease(u); cy_ = 560 - 40 * ease(u)
        bob = 6 * math.sin((i + 15) * math.pi / 3)
        op = min(1.0, i / 6.0)
        def head(k):                                         # OTS44: the back of her head and her ears low in the frame, so the arm has an owner; it sinks out as she walks in
            if OTS44[0] and i < 11:
                dn = 0 if i < 6 else (i - 5) * 44
                sc.draw_cast(k, [P("pam_cat", 130, 1350 + dn, 1.5, "hero", "peer", (0, 0), behind=True, rim=True)])
        def after(k):
            c = k.c
            if op >= 1.0:
                head(k)
                return
            hx_, hy_ = 270 - 260 * op, 520
            for sgn in (-1, 1):                              # the velvet, its folds of every width, bunched where she pulls
                x0 = 270 + sgn * 270 * op
                st.poly(k, [(x0, -40), (x0 + sgn * 360, -40), (x0 + sgn * 360, 1000), (x0, 1000)], (0.06, 0.02, 0.03), 0)
                for j in range(len(FOLD) - 1):
                    w0, w1 = FOLD[j], FOLD[j + 1]
                    def X(w, y):
                        bunch = (1.0 - 0.45 * op * math.exp(-((y - hy_) / 160.0) ** 2)) if sgn < 0 else 1.0
                        return x0 + sgn * w * bunch + sgn * 6 * math.sin(y / 70.0 + j)
                    g = cairo.LinearGradient(X(w0, hy_), 0, X(w1, hy_), 0)
                    g.add_color_stop_rgba(0, 0.30, 0.10, 0.13, 0.0); g.add_color_stop_rgba(0.45, 0.42, 0.14, 0.18, 0.85); g.add_color_stop_rgba(1, 0.30, 0.10, 0.13, 0.0)
                    c.new_path(); c.move_to(X(w0, -40), -40)
                    for y in range(0, 1001, 40):
                        c.line_to(X(w0, y), y)
                    for y in range(1000, -41, -40):
                        c.line_to(X(w1, y), y)
                    c.close_path(); c.set_source(g); c.fill()
            # her arm: the sleeve in from the frame's left, the wrist bent, the glove closed on the cloth
            ex, ey = hx_ - 70, hy_ + 40
            st.poly(k, [(-30, 700), (-30, 620), (ex - 6, ey - 26), (ex + 8, ey + 22)], (0.16, 0.16, 0.17), 2.4)
            c.set_source_rgba(0.85, 0.85, 0.82, 0.9); c.set_line_width(2.2); c.move_to(-30, 620); c.line_to(ex - 6, ey - 26); c.stroke()
            kit.ellipse(k, ex + 22, ey - 8, 26, 24, oc.GLOVE_DARK, 7900, shadow=False, lw=2.4)                      # the back of the hand, tipped up at the wrist
            for n_, (fx_, fy_) in enumerate(((44, -28), (50, -10), (48, 8), (40, 24))):
                kit.ellipse(k, ex + fx_, ey + fy_, 10, 8, oc.GLOVE_DARK, 7901 + n_, shadow=False, lw=1.8)            # the fingers, curled round the edge
            c.set_source_rgba(0.85, 0.85, 0.82, 0.9); c.set_line_width(2.0)
            c.new_path(); c.arc(ex + 22, ey - 8, 26, -2.2, 0.4); c.stroke()
            head(k)
        s_ = draw(shot("5.1", cam=(cx_, cy_ + bob, z), after=after, protect=()))
        return s_
    g2 = lazy(g2); fr += [g2(i) for i in range(21)]
    return fr


TESTS = {"T1": t1, "T2": t2, "T3": t3, "T4": t4, "T5": t5, "T6": t6, "T7": t7, "T8": t8, "T9": t9, "T10": t10, "T11": t11, "T12": t12}
TESTS = {k_: keys(v_) for k_, v_ in TESTS.items()}


def build(name):
    fr = TESTS[name]()
    d = "/tmp/on4_mot/%s" % name
    os.makedirs(d, exist_ok=True)
    for f_ in os.listdir(d):
        os.remove(os.path.join(d, f_))
    for i, s in enumerate(fr):
        s.write_to_png(os.path.join(d, "%03d.png" % i))
    mp4 = os.path.join(OUT, "on4_motion_%s_v4.mp4" % name.lower())
    tmp = mp4[:-4] + "_tmp.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(d, "%03d.png"),
                        "-vf", "fps=24,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", tmp])
    if r.returncode == 0:
        os.replace(tmp, mp4)
    cols = 10; rows = (len(fr) + cols - 1) // cols; w, h = 270, 480
    sh = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (w + 8) + 8, rows * (h + 26) + 8)
    c = cairo.Context(sh); c.set_source_rgb(0.96, 0.95, 0.92); c.paint()
    for i, s in enumerate(fr):
        x = 8 + (i % cols) * (w + 8); y = 8 + (i // cols) * (h + 26)
        c.save(); c.translate(x, y); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.1); c.select_font_face("Inter", 0, 1); c.set_font_size(13)
        c.move_to(x, y + h + 16); c.show_text("%d   %.2f s" % (i + 1, i / FPS))
    png = os.path.join(OUT, "on4_motion_%s_v4.png" % name.lower())
    sh.write_to_png(png)
    sh.write_to_png("/tmp/on4_mot/%d.png" % (list(TESTS).index(name) + 1))
    return mp4, png, len(fr)


if __name__ == "__main__":
    for n in (sys.argv[1:] or list(TESTS)):
        print(n, build(n))
