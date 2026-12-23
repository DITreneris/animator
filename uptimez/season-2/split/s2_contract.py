"""The season-2 contract: ONE absurdly long sheet as a reusable prop (E04 first, then the clients' episodes).
Drawn as a continuous ribbon along a spline: warm ivory front, darker back where it twists, a thick dark-brown
outline, legal paragraphs of uneven length across it, one flat shadow where it lies, a red seal near its end.
A run of pieces shares end points, so a wrap that goes behind a leg and comes out in front stays one sheet:
draw the 'back' pieces before the legs and the 'front' pieces after.

    pieces = [Piece(points, width, layer="back"|"front", twist=(phase0, phase1), shadow=False), ...]
    draw(ctx, pieces, layer="back")   # then the legs, then draw(ctx, pieces, layer="front")
    seal(ctx, x, y, r)"""
import math, random
from dataclasses import dataclass, field

OUTLINE = (0.24, 0.15, 0.10)      # dark brown
FRONT = (1.0, 0.957, 0.86)        # warm ivory
BACK = (0.90, 0.82, 0.66)
FOLD = (0.83, 0.73, 0.56)
TEXT = (0.62, 0.53, 0.42)
SEAL = (0.78, 0.14, 0.16)


@dataclass
class Piece:
    pts: list
    width: float = 150
    layer: str = "back"
    twist: tuple = (0.0, 0.0)          # phase (radians) at start and end: cos < 0 shows the back
    shadow: bool = False
    text: bool = True
    seed: int = 0


def _catmull(pts, step=6):
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(2, int(math.dist(p1, p2) / step))
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def _edges(pc):
    pts = _catmull(pc.pts)
    L, R, side, nrm = [], [], [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        ph = pc.twist[0] + (pc.twist[1] - pc.twist[0]) * i / max(1, n - 1)
        w = pc.width / 2 * max(0.06, abs(math.cos(ph)))
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
        side.append(math.cos(ph) >= 0); nrm.append((nx, ny))
    return pts, L, R, side


def _poly(c, ptsl):
    c.move_to(*ptsl[0])
    for p in ptsl[1:]:
        c.line_to(*p)


def draw(c, pieces, layer):
    c.save(); c.set_line_join(1); c.set_line_cap(1)
    for pc in pieces:
        if pc.layer != layer:
            continue
        pts, L, R, side = _edges(pc)
        if pc.shadow:                                      # one flat shadow, offset down-right
            c.new_path(); _poly(c, [(x + 12, y + 16) for x, y in L] + [(x + 12, y + 16) for x, y in R[::-1]]); c.close_path()
            c.set_source_rgba(0.12, 0.10, 0.12, 0.30); c.fill()
        for i in range(len(pts) - 1):                      # the sheet, quad by quad (front or back colour)
            c.new_path(); _poly(c, [L[i], L[i + 1], R[i + 1], R[i]]); c.close_path()
            c.set_source_rgb(*(FRONT if side[i] else BACK)); c.set_line_width(1.2); c.fill_preserve(); c.stroke()
        rnd = random.Random(pc.seed)
        if pc.text:                                        # legal paragraphs: lines across, uneven, breaks between
            run = 0
            for i in range(0, len(pts) - 1, 6):
                if not side[i]:
                    continue
                run += 1
                if run % 7 == 0:
                    continue
                fr = 0.55 + 0.33 * rnd.random() if run % 7 != 6 else 0.3 + 0.2 * rnd.random()
                (lx, ly), (rx, ry) = L[i], R[i]
                w = math.dist(L[i], R[i])
                if w < pc.width * 0.45:
                    continue
                m0 = 0.14; m1 = m0 + (1 - 2 * m0) * fr
                c.new_path(); c.move_to(lx + (rx - lx) * m0, ly + (ry - ly) * m0)
                c.line_to(lx + (rx - lx) * m1, ly + (ry - ly) * m1)
                c.set_source_rgb(*TEXT); c.set_line_width(3.2); c.stroke()
        for i in range(1, len(pts) - 1):                   # a crease where it turns over
            if side[i] != side[i - 1]:
                c.new_path(); c.move_to(*L[i]); c.line_to(*R[i]); c.set_source_rgb(*FOLD); c.set_line_width(4); c.stroke()
        c.set_source_rgb(*OUTLINE); c.set_line_width(7)
        c.new_path(); _poly(c, L); c.stroke()
        c.new_path(); _poly(c, R); c.stroke()
        c.new_path(); c.move_to(*L[0]); c.line_to(*R[0]); c.move_to(*L[-1]); c.line_to(*R[-1]); c.stroke()
    c.restore()


def seal(c, x, y, r=34):
    """A small red legal seal: a scalloped disc with a ring."""
    c.save(); c.new_path()
    for k in range(25):
        a = k / 24 * 2 * math.pi
        rr = r * (1 if k % 2 == 0 else 0.88)
        (c.move_to if k == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path(); c.set_source_rgb(*SEAL); c.fill_preserve()
    c.set_source_rgb(*OUTLINE); c.set_line_width(4); c.stroke()
    c.arc(x, y, r * 0.55, 0, 2 * math.pi); c.set_source_rgb(1, 0.85, 0.8); c.set_line_width(3); c.stroke()
    c.restore()
