"""One Star v32: the AI site plan as ONE prop in every shot (Tomas 21 Dec 20:57, "proceed" on the review of the
printout): the 3.4 insert's drawing (cs_props.ai_site, as drawn: D0), on thin A4 paper (1 : 1.414).

States (customer-success/stop3/siteplan_sheet.png):
  front   the drawing; the lower edge bows a little (thin paper, not a board)
  back    light blue #C5DCF5, the drawing faint through it (6 %), mirrored
  bent 85 % / corner 76 % / half 65 % / squeezed 53 % / crushed 42 % / ball 30 %: the crumple (R4) keys; the sheet's
          own outline folded or crushed, facets are fragments of the drawing or the light back (3 flat colours),
          creases flat ink at 55 % of the outline; the grip point is each state's centre (cx, cy)
The outline is dark brown and thinner than the hands' (1.0 at s 1).

  python3 os32_siteplan.py  ->  customer-success/stop3/siteplan_sheet.png
"""
import math
import os
import random
import cairo
import kit

A4 = 1.414
BLUE = (0.18, 0.43, 0.84)
BACK = (0xC5 / 255, 0xDC / 255, 0xF5 / 255)
INK = kit.INK
LW = 1.0
_AI = []


def ai_paper():
    """the insert's paper (cs_props.ai_site) at 2x: 960 x 1400"""
    if not _AI:
        import cs_props as CP
        big = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        cb = cairo.Context(big); cb.scale(2, 2)
        CP.ai_site(kit.Ctx(cb, 0))
        p = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 1400)
        cp = cairo.Context(p); cp.set_source_surface(big, -60, -240); cp.paint()
        _AI.append(p)
    return _AI[0]


_BOLD = []


def ai_paper_bold():
    """the held copy (stop 3 review: 'thicker white lines' to read at 270 px): the insert's white lines grown ~1.6x.
    The insert itself stays as drawn (D0)"""
    if not _BOLD:
        import numpy as np
        from PIL import Image, ImageFilter
        s = ai_paper(); s.flush()
        im = Image.frombuffer("RGBA", (s.get_width(), s.get_height()), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")
        a = np.asarray(im).copy()
        white = (a[..., 0] > 225) & (a[..., 1] > 225) & (a[..., 2] > 225)
        grow = np.asarray(Image.fromarray((white * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
        a[grow & (a[..., 3] > 0), :3] = 255
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, s.get_width(), s.get_height())
        buf = out.get_data()
        bgra = a[..., [2, 1, 0, 3]].copy()
        buf[:] = bgra.tobytes()
        out.mark_dirty()
        _BOLD.append(out)
    return _BOLD[0]


def _sheet_path(c, w, h, bow):
    c.new_path(); c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2); c.line_to(w / 2, h / 2)
    c.curve_to(w / 6, h / 2 + bow, -w / 6, h / 2 + bow, -w / 2, h / 2); c.close_path()


def _paint_ai(c, w, h, mirror=False, alpha=1.0, bold=False):
    ai = ai_paper_bold() if bold else ai_paper()
    c.save()
    c.translate(w / 2 if mirror else -w / 2, -h / 2)
    c.scale((-1 if mirror else 1) * w / ai.get_width(), h / ai.get_height())
    c.set_source_surface(ai, 0, 0)
    c.paint_with_alpha(alpha)
    c.restore()


def flat(c, cx, cy, w, side="front", a=0.0, bow=0.04, landscape=False, lw=LW, bold=False):
    """the sheet, centre (cx, cy), width w; A4 portrait (landscape: turned 90 degrees, the drawing with it)"""
    h = w * A4 if not landscape else w / A4
    c.save(); c.translate(cx, cy); c.rotate(a)
    _sheet_path(c, w, h, bow * h)
    c.save(); c.clip()
    if landscape:
        c.rotate(math.pi / 2); ww, hh = h, w
    else:
        ww, hh = w, h
    if side == "front":
        _paint_ai(c, ww, hh * 1.02, bold=bold)
    else:
        c.set_source_rgb(*BACK); c.paint()
        _paint_ai(c, ww, hh * 1.02, mirror=True, alpha=0.06)
    c.restore()
    _sheet_path(c, w, h, bow * h)
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.restore()
    return h


def _poly(c, pts):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


# ------------------------------------------------------------------ folds and crumples (review 21 Dec 21:03)
def _clip_half(pts, p, n):
    """Sutherland-Hodgman: the part of the polygon on the side of the line through p where (q - p).n <= 0"""
    out = []
    d = lambda q: (q[0] - p[0]) * n[0] + (q[1] - p[1]) * n[1]
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        da, db = d(a), d(b)
        if da <= 0:
            out.append(a)
        if (da <= 0) != (db <= 0):
            t = da / (da - db)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def _reflect(q, p, n):
    d = (q[0] - p[0]) * n[0] + (q[1] - p[1]) * n[1]
    return (q[0] - 2 * d * n[0], q[1] - 2 * d * n[1])


def _rect(w, h):
    return [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]


def _folded(c, w, h, folds, lw):
    """the sheet folded over lines: each fold (point, normal) lays the part beyond the line back over the sheet,
    its back side to us. Front first, then each flap (light back, the drawing 6 % through)"""
    keep = _rect(w, h)
    flaps = []
    for p, n in folds:
        l = math.hypot(*n); n = (n[0] / l, n[1] / l)
        beyond = _clip_half(keep, p, (-n[0], -n[1]))
        keep = _clip_half(keep, p, n)
        nf = []
        for f in flaps:                                  # an earlier flap: only its part beyond this line turns over
            stay, over = _clip_half(f, p, n), _clip_half(f, p, (-n[0], -n[1]))
            if len(stay) > 2:
                nf.append(stay)
            if len(over) > 2:
                nf.append([_reflect(q, p, n) for q in over])
        flaps = nf + ([[_reflect(q, p, n) for q in beyond]] if len(beyond) > 2 else [])
    _poly(c, keep); c.save(); c.clip(); _paint_ai(c, w, h); c.restore()
    _poly(c, keep); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    for f in flaps:
        _poly(c, f); c.set_source_rgb(*BACK); c.fill_preserve()
        c.save(); c.clip(); _paint_ai(c, w, h, mirror=True, alpha=0.06); c.restore()
        _poly(c, f); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def bent(c, cx, cy, w, a=0.0, lw=LW):
    """85 %: the lower part folded up toward us along a slanted line (asymmetric, not a laptop lid)"""
    h = w * A4
    c.save(); c.translate(cx, cy); c.rotate(a)
    _folded(c, w, h, [((0, h * 0.35), (0.22, 1.0))], lw)
    c.restore()


def corner(c, cx, cy, w, a=0.0, lw=LW):
    """76 %: the lower fold, and the top right corner folded down too"""
    h = w * A4
    c.save(); c.translate(cx, cy); c.rotate(a)
    _folded(c, w, h, [((0, h * 0.33), (0.25, 1.0)), ((w * 0.18, -h * 0.30), (0.7, -1.0))], lw)
    c.restore()


def _blob(rnd, n, rx, ry, rough):
    pts = []
    for i in range(n):
        t = (i + rnd.uniform(-0.3, 0.3)) * 2 * math.pi / n
        k = rnd.uniform(1 - rough, 1)
        pts.append((math.cos(t) * rx * k, math.sin(t) * ry * k))
    return pts


def _crumple(c, cx, cy, w, hfrac, rough, n_out, n_in, back_share, spike, lw, seed, frag=1.0):
    """a crumpled sheet: an irregular outline (h = hfrac of the flat sheet's), split into facets round several inner
    points (no single centre); a facet is a fragment of the drawing (shifted, turned) or the light back; the creases
    flat ink at 55 % of the outline; optionally one corner sticking out"""
    rnd = random.Random(seed)
    h0 = w * A4
    ry = h0 * hfrac / 2
    rx = min(w / 2, ry * 0.95) * (1.0 if hfrac > 0.6 else 1.08)
    out = _blob(rnd, n_out, rx, ry, rough)
    if spike:
        i = rnd.randrange(n_out); x, y = out[i]
        out[i] = (x * 1.25, y * 1.25)
    inner = [(rnd.uniform(-0.45, 0.45) * rx, rnd.uniform(-0.45, 0.45) * ry) for _ in range(n_in)]
    c.save(); c.translate(cx, cy)
    _poly(c, out); c.set_source_rgb(*BLUE); c.fill()     # the base: no gaps between facets
    for i in range(n_out):                                # each outline edge with its nearest inner point
        a_, b_ = out[i], out[(i + 1) % n_out]
        m = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
        q = min(inner, key=lambda p: (p[0] - m[0]) ** 2 + (p[1] - m[1]) ** 2)
        q2 = min(inner, key=lambda p: (p[0] - b_[0]) ** 2 + (p[1] - b_[1]) ** 2)
        facet = [a_, b_, q2, q] if q2 != q else [a_, b_, q]
        _poly(c, facet)
        c.save(); c.clip()
        if rnd.random() < back_share:
            c.set_source_rgb(*BACK); c.paint()
        else:                                            # a fragment of the drawing, as torn and turned
            c.set_source_rgb(*BLUE); c.paint()
            c.save(); c.rotate(rnd.uniform(-0.8, 0.8))
            c.translate(rnd.uniform(-0.3, 0.3) * w, rnd.uniform(-0.35, 0.35) * h0)
            _paint_ai(c, w, h0, alpha=frag)
            c.restore()
        c.restore()
    if len(inner) > 1:                                   # the inner hub: its own facet, a drawing fragment
        hub = sorted(inner, key=lambda p: math.atan2(p[1], p[0]))
        if len(hub) > 2:
            _poly(c, hub); c.save(); c.clip(); c.set_source_rgb(*BLUE); c.paint(); _paint_ai(c, w, h0, alpha=frag); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(lw * 0.55); c.set_line_cap(1)
    for i in range(n_out):                               # creases: flat ink, thinner than the outline
        a_ = out[i]
        q = min(inner, key=lambda p: (p[0] - a_[0]) ** 2 + (p[1] - a_[1]) ** 2)
        c.move_to(*a_); c.line_to(*q); c.stroke()
    if len(inner) > 2:
        _poly(c, sorted(inner, key=lambda p: math.atan2(p[1], p[0]))); c.stroke()
    _poly(c, out); c.set_line_width(lw); c.stroke()
    c.restore()


def half(c, cx, cy, w, lw=LW, seed=21):
    """65 %: crushed at the edges, a big piece of the drawing still flat in the middle"""
    _crumple(c, cx, cy, w, 0.65, 0.22, 12, 3, 0.25, False, lw, seed)


def squeezed(c, cx, cy, w, lw=LW, seed=22):
    _crumple(c, cx, cy, w, 0.53, 0.26, 11, 4, 0.28, True, lw, seed)


def crushed(c, cx, cy, w, lw=LW, seed=23):
    _crumple(c, cx, cy, w, 0.42, 0.26, 11, 4, 0.30, True, lw, seed)


def ball(c, cx, cy, rad, lw=LW, seed=24):
    """the thrown ball (os32_printout.ball's size: rad): ~70 % drawing fragments, ~30 % the light back, uneven,
    one corner sticking out"""
    w = rad * 2 / (0.30 * A4)                           # the ball is 30 % of the flat sheet's height
    _crumple(c, cx, cy, w, 0.30, 0.20, 9, 3, 0.28, True, lw, seed, frag=0.45)   # at ball size the pale shapes of
    # the drawing would wash it out: the blue paper reads first (it matches the take's recoloured ball)


STATES = ["FRONT", "BACK", "BENT", "CORNER", "HALF", "SQUEEZED", "CRUSHED", "BALL"]


def sheet_png(path):
    """the prop sheet: the six states big, then each as a black silhouette and at 270 px in the CLIENT shot's scale"""
    W, H = 2240, 980
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    k = kit.Ctx(c, 0)
    L = lambda sc: LW * sc * 2
    states = [("FRONT", lambda c_, x, y, sc: flat(c_, x, y, 150 * sc, "front", lw=L(sc))),
              ("BACK", lambda c_, x, y, sc: flat(c_, x, y, 150 * sc, "back", lw=L(sc))),
              ("BENT 85%", lambda c_, x, y, sc: bent(c_, x, y, 150 * sc, lw=L(sc))),
              ("CORNER 76%", lambda c_, x, y, sc: corner(c_, x, y, 150 * sc, lw=L(sc))),
              ("HALF 65%", lambda c_, x, y, sc: half(c_, x, y, 150 * sc, lw=L(sc))),
              ("SQUEEZED 53%", lambda c_, x, y, sc: squeezed(c_, x, y, 150 * sc, lw=L(sc))),
              ("CRUSHED 42%", lambda c_, x, y, sc: crushed(c_, x, y, 150 * sc, lw=L(sc))),
              ("BALL 30%", lambda c_, x, y, sc: ball(c_, x, y, 150 * sc * 0.30 * A4 / 2, lw=L(sc)))]
    for i, (name, f) in enumerate(states):
        x = 140 + i * 280
        f(c, x, 330, 1.0)
        kit.text(k, name, x, 40, 26, INK)
        c.push_group(); f(c, x, 760, 0.45); pat = c.pop_group()           # silhouette
        c.set_source_rgb(0, 0, 0); c.mask(pat)
        sm = cairo.ImageSurface(cairo.FORMAT_ARGB32, 120, 160)            # at 270 px: the size in a FS shot at 1/4
        cs = cairo.Context(sm); f(cs, 60, 80, 0.22)
        c.set_source_surface(sm, x + 30, 690); c.paint()
    kit.text(k, "the AI site plan, one prop (os32_siteplan): big / silhouette / at 270 px", W / 2, 960, 20, INK)
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    print(sheet_png(os.path.join(os.path.dirname(__file__), "..", "customer-success", "stop3", "siteplan_sheet.png")))
