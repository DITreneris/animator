"""Front door, inward leaves and a velvet rope with a fixed cut length."""
import math as m
from .core import view
from .ink import (INK, WINE, SEAM, BRASS, GOLD, GLINT, brass, fill, rect, oval,
                  line, path, local, shadow, clip)
from .shared import neon


def facade(c):
    fill(c, "48272c")
    for row in range(23):
        y = 30*row
        for offset in (-30+row%2*34, 39+row%2*34, 398+row%2*34, 467+row%2*34):
            rect(c, offset, y, 69, 30, "643237" if row%3 else "572e30", "391c20", 1.7)
    rect(c, 107, -15, 326, 703, "542c30", None)
    rect(c, 0, 674, 540, 300, "41445c", INK, 3)
    path(c, [(70, 680), (470, 680), (534, 810), (6, 810)], "4b5069", None)
    for x in (94, 446):
        line(c, [(x, 679), (x+(x-270)*.95, 960)], "292535", 2)
    line(c, [(0, 841), (540, 841)], "282333", 2)
    rect(c, 62, 187, 416, 493, "34191b", INK, 3)
    rect(c, 79, 212, 382, 467, "6c3a2f", INK, 3)
    rect(c, 89, 217, 362, 459, "1d0f18", INK, 3)
    with local(c):
        clip(c, 90, 218, 360, 456)
        fill(c, "30151f")
        neon(c, 92, 307, 356, 18)
        rect(c, 91, 450, 359, 173, "482327", None)
        for x in range(96, 454, 60):
            rect(c, x, 461, 47, 127, "401f20", "281317", 2.2, 3)
        rect(c, 90, 609, 367, 80, "383140", None)
        path(c, [(160, 675), (226, 610), (343, 610), (427, 675)], "842435")
        for a in (2, 3):
            dx = a*7
            line(c, [(160+dx, 675), (226+dx, 610)], "b37848", 1.4)


def doors(c, opened):
    # The hinge stays fixed. The free vertical edge recedes toward eye level.
    angle = opened*1.48
    w = 180*m.cos(angle)/(1+.20*m.sin(angle))
    for sign, x in ((1, 90), (-1, 450)):
        with local(c, x, 0, sign, sy=1):
            def point(u, v):
                d = 1+.215*u*m.sin(angle)
                return (u*w, 425+(v-425)/d)
            def quad(u, v, b, d, colour, edge=INK, width=2):
                path(c, [point(u, v), point(b, v), point(b, d), point(u, d)],
                     colour, edge, width)
            quad(0, 217, 1, 676, "70101d", INK, 3)
            quad(.04, 226, .97, 668, WINE, SEAM, 2)
            for u in (.29, .64):
                line(c, [point(u, 225), point(u, 669)], SEAM, 2)
                for yy in (275, 337, 399, 461, 523, 585, 647):
                    oval(c, *point(u, yy), max(1.1, 3*w/180), 3.5,
                         "460914", "280815", 1.25)
            if opened > .01:
                p, q = point(1, 219), point(1, 675)
                path(c, [p, (p[0]+7*opened, p[1]-1),
                         (q[0]+7*opened, q[1]+1), q], "380e18", INK, 1.7)
            a, b = point(.86, 386)
            brass(c, a-4-7*opened, b, 11, point(.86, 489)[1]-b)


def canopy(c):
    path(c, [(16, 177), (524, 177), (470, 234), (70, 234)], "2d1418", INK, 3)
    path(c, [(51, 77), (489, 77), (524, 151), (524, 180), (16, 180),
             (16, 151)], "270e18", INK, 4)
    line(c, [(17, 162), (523, 162)], "582032", 2)
    neon(c, 41, 118, 458, 24)
    for x in (139, 270, 401):
        oval(c, x, 205, 20, 7.5, "ffdb86", INK, 2.4)
        oval(c, x, 205, 11, 4, "fff4c0", None)


def posts(c):
    for x, sign in ((56, 1), (484, -1)):
        with local(c, x, 0, sign, sy=1):
            shadow(c, 2, 737, 48, 10)
            oval(c, 0, 728, 43, 9, "8c551f")
            path(c, [(-42, 728), (-35, 715), (-13, 708), (13, 708), (35, 715),
                     (42, 728), (20, 734, -14, 734, -42, 728)], GOLD)
            brass(c, -12, 513, 24, 202)
            rect(c, -18, 703, 36, 10, BRASS, radius=4)
            oval(c, 0, 487, 18, 19, GOLD)
            oval(c, -5, 481, 6, 7, GLINT, None)
            rect(c, -20, 504, 40, 13, GOLD, radius=4)
            oval(c, 20, 520, 10, 8, None, INK, 8)
            oval(c, 20, 520, 10, 8, None, GOLD, 4)
    # A second catch for the free end, on the left post.
    line(c, [(66, 535), (110, 535)], INK, 8)
    line(c, [(66, 535), (110, 535)], BRASS, 4)
    oval(c, 112, 528, 7, 7, None, GOLD, 4)


def rope_points(release):
    # Preserve the polyline length as the clip travels between the two catches.
    x0, y0 = 85, 520
    x1, y1 = 429-334*release, 520+8*release-38*m.sin(m.pi*release)
    # A little separation between the loose halves of the parked loop.
    def sample(bend):
        pts = []
        for i in range(49):
            t = i/48
            pts.append((x0+(x1-x0)*t-12*release*m.sin(m.tau*t),
                        y0+(y1-y0)*t+4*bend*t*(1-t)))
        return pts
    lo, hi = 0., 240.
    for _ in range(22):
        mid = (lo+hi)/2
        pts = sample(mid)
        if sum(m.dist(a,b) for a,b in zip(pts, pts[1:])) < 379:
            lo = mid
        else:
            hi = mid
    return sample((lo+hi)/2)


def velvet(c, pts):
    line(c, [(x+3, y+5) for x,y in pts], "1e101b", 26, .26)
    line(c, pts, INK, 23)
    line(c, pts, "7b1121", 17)
    line(c, [(x, y-3) for x, y in pts], "a62033", 7)
    for a, b in ((pts[0], pts[1]), (pts[-1], pts[-2])):
        with local(c, *a, angle=m.atan2(b[1]-a[1], b[0]-a[0])):
            rect(c, -3, -11, 17, 22, GOLD, radius=3)
            line(c, [(7, -9), (7, 8)], BRASS, 2.8)
    x, y = pts[-1]
    rect(c, x-3, y-6, 16, 13, GOLD, radius=3)
    oval(c, x+20, y, 13, 8.5, None, INK, 10)
    oval(c, x+20, y, 13, 8.5, None, GOLD, 5)
    line(c, [(x+18, y-8), (x+24, y-13)], GLINT, 4)


@view("club_door", "entrance", "Club · threshold", "10 12", door=0, release=0)
def entrance(st, door, release):
    pts = rope_points(release)
    st.mark(hinge_l=(90, 676), hinge_r=(450, 676), clasp=(pts[-1][0]+20, pts[-1][1]),
            rope_low=max(pts, key=lambda p:p[1]), threshold=(270, 676),
            manager=(268, 710), left_post=(56, 728), right_post=(484, 728))
    st.layer("facade", facade)
    st.slot("inside")
    st.layer("leaves", doors, door)
    st.layer("canopy", canopy)
    st.slot("doorway")
    st.layer("posts", posts)
    st.layer("rope", velvet, pts)
    st.slot("pavement")
    st.slot("hands")
