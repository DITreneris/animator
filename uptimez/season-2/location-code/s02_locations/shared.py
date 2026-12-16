"""Objects with more than one owner. The mug anchor is its base centre."""
import math as m
from .ink import (INK, CREAM, BRASS, RED, path, rect, local,
                  line, oval, shadow, finish, fill)


def mug(c, x, y, s, handle=1, project=None):
    if project:
        project.mug(c, x, y, s, handle)
        return
    with local(c, x, y, s*handle, sy=s):
        lw = 2.5 / s
        loop = [(10, -25), (29, -30, 31, -1, 10, -5)]
        line(c, loop, INK, 5+lw*2)
        line(c, loop, "dca829", 5)
        path(c, [(-13, -30), (-13, -5), (-13, -1, -11, 0, -7, 0),
                 (7, 0), (12, 0, 13, -1, 13, -5), (13, -30)], "dca829", INK, lw)
        rect(c, -9.5, -25.5, 2.2, 19, "f3c458", None, radius=1)
        rect(c, 7, -26, 4.8, 22, "c89320", None, radius=1)
        oval(c, 0, -30, 13, 3.8, "ffdd80", INK, lw*.8)
        oval(c, 0, -30, 9.7, 2.0, "58311d", INK, lw*.58)


def pendant(c, x, y, s=1):
    with local(c, x, y, s):
        line(c, [(0, -450), (0, -45)], INK, 7)
        rect(c, -9, -64, 18, 19, "4b332e", radius=3)
        path(c, [(-56, 0), (-54, -70, 54, -70, 56, 0)], "34272a", INK, 3)
        line(c, [(-43, -18), (-37, -32, -25, -40, -17, -41)], "604140", 3)
        oval(c, 0, 0, 56, 11.5, "ffb447", INK, 3)
        oval(c, 0, 0, 31, 7, "ffda80", None)


def awning(c, left, right, y, depth, count=9):
    w = (right-left)/count
    for i in range(count):
        x = left+i*w
        a = left+24 + i*(right-left-48)/count
        b = a+(right-left-48)/count
        col = CREAM if i % 2 else RED
        path(c, [(a, y), (b, y), (x+w, y+depth), (x+w, y+depth+7),
                 (x+w, y+depth+w*.7, x, y+depth+w*.7, x, y+depth+7),
                 (x, y+depth)], col, INK, 2.3)
        line(c, [(x+2, y+depth), (x+w-2, y+depth)], "361c18", 3, .15)


def bagel(c, x, y, radius):
    with local(c, x, y, radius/50, sy=radius/58):
        width = min(4.5, 2+60/radius)
        c.new_path()
        c.arc(0, 0, 50, 0, m.tau)
        c.new_sub_path()
        c.arc_negative(0, 0, 15, m.tau, 0)
        finish(c, "ee9225", INK, width)
        arc = [(44*m.cos(t/30), 44*m.sin(t/30)) for t in range(8, 87)]
        line(c, arc, "cd651c", 5)
        if radius >= 12:
            for i in range(28 if radius > 30 else 9):
                a = i*2.39996
                r = 28+(i*11 % 15)
                with local(c, r*m.cos(a), r*m.sin(a), angle=a*.7):
                    oval(c, 0, 0, 1.15 if radius > 30 else 2, 2.7, "ffedae", None)


def tray(c, x, y, scale=1):
    with local(c, x, y, scale):
        path(c, [(0, 0), (11, -45), (116, -45), (125, 0)], "ce822c", INK, 2.4)
        for i in range(3):
            bagel(c, 24+i*38, -20, 19)
        path(c, [(0, 0), (11, -45), (116, -45), (125, 0)], "fff3dd", None, opacity=.12)
        line(c, [(11, -45), (116, -45), (125, 0)], INK, 2.5)
        line(c, [(87, -39), (73, -9)], "ffffeb", 4, .45)
        rect(c, -2, -4, 129, 8, BRASS, radius=2)


def neon(c, x, y, w, gap=26):
    for yy in (y, y+gap):
        for thickness, colour, opacity in ((19, "f30f39", .12), (9, "f30e31", .28),
                                           (5, "ff2546", 1), (1.6, "ff9398", 1)):
            line(c, [(x, yy), (x+w, yy)], colour, thickness, opacity)


def chip(c, x, y, r, colour, turn=0):
    shadow(c, x+3, y+r*.33, r+3, r*.59)
    oval(c, x, y+r*.22, r, r*.57, colour)
    for n in (-.72, 0, .72):
        rect(c, x+r*n-3, y+3, 6, r*.57*(1-n*n)**.5, CREAM, None)
    oval(c, x, y, r, r*.57, colour)
    with local(c, x, y, sy=.57):
        for n in range(8):
            a = n*m.pi/4+turn
            c.new_path()
            c.arc(0, 0, r*.87, a-.165, a+.165)
            c.set_line_width(r*.15)
            c.set_source_rgb(1, .93, .76)
            c.stroke()
    oval(c, x, y, r*.66, r*.37, None, CREAM, 1.6)


def city_block(c, x, base, s=1, day=False):
    """Six storeys across the street, small neighbour and roof access hut."""
    with local(c, x, base, s):
        lw = 2.15
        front, side = ("c9c8b7", "a6aeb2") if day else ("818da4", "57617b")
        glass = "7eacbf" if day else "2c3548"
        rect(c, -127, -137, 130, 137, "ab6254" if day else "854944", width=lw)
        rect(c, -128, -140, 132, 9, "503439", width=lw)
        for i in range(4):
            rect(c, -117+i*30, -115, 18, 33, glass, width=lw)
            rect(c, -117+i*30, -52, 18, 48, glass, width=lw)
        awning(c, -129, 0, -75, 20, 7)
        path(c, [(0, 0), (0, -270), (211, -270), (211, 0)], front, INK, lw)
        path(c, [(211, 0), (269, -30), (269, -296), (211, -270)], side, INK, lw)
        path(c, [(-4, -270), (54, -298), (272, -298), (213, -270)], "647087", INK, lw)
        rect(c, 145, -311, 35, 29, "909aac", width=lw)
        path(c, [(180, -311), (192, -316), (192, -287), (180, -282)], side, INK, lw)
        path(c, [(145, -311), (157, -316), (192, -316), (180, -311)], front, INK, lw)
        for i in range(3):
            line(c, [(151, -305+i*4), (165, -305+i*4)], INK, 1.35)
        for row in range(6):
            yy = -255+row*43
            if row == 0:
                rect(c, 5, yy, 200, 30, "a4cfe0" if day else "ffda77", width=lw)
                for j in range(1, 8):
                    line(c, [(5+25*j, yy), (5+25*j, yy+30)], INK, 1.35)
                if not day:
                    rect(c, 135, yy+22, 38, 7, glass, None)
                    oval(c, 123, yy+14, 6, 6, glass, None)
                    line(c, [(122, yy+18), (128, yy+29)], glass, 6)
                    line(c, [(149, yy+22), (145, yy+14), (152, yy+10)], glass, 2)
                    oval(c, 151, yy+9, 6, 3, glass, None)
            elif row == 5:
                rect(c, 82, -42, 48, 42, glass, width=lw)
                line(c, [(106, -41), (106, 0)], front, 2)
                rect(c, 79, -46, 54, 6, side, width=lw)
                for a in (13, 149):
                    rect(c, a, -37, 49, 30, glass, width=lw)
            else:
                for j in range(5):
                    rect(c, 12+j*39, yy, 30, 27, glass, width=lw)
            for xx in (219, 244):
                y1 = yy-(xx-211)*.45
                path(c, [(xx, y1), (xx+15, y1-7), (xx+15, y1+18),
                         (xx, y1+25)], "526f83" if day else "242c40", INK, 1.7)
        rect(c, -133, 0, 350, 8, "959caa", INK, 1.8)


def street(c, day=0):
    day = day >= .5
    fill(c, "9bcde1" if day else "596da5")
    for x, y, w in ((-10, 290, 180), (170, 335, 176), (346, 245, 90), (436, 318, 113)):
        rect(c, x, y, w, 264, "84afc3" if day else "495985", "344167", 1.5)
    rect(c, 0, 474, 540, 130, "71798a" if day else "374054", None)
    rect(c, 0, 446, 540, 34, "a3a6b0" if day else "666d83", width=2)
    for x in range(-40, 540, 145):
        line(c, [(x, 509), (x+72, 509)], "d0cfc7" if day else "9795aa", 4)
    city_block(c, 100, 449, .92, day)
    line(c, [(65, 452), (65, 354), (65, 338, 83, 339, 86, 346)], INK, 5)
    oval(c, 86, 347, 11, 5, "ffd679")
