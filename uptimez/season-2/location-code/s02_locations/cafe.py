"""DOWNTIME. One rolling wall, stationary interior and open signal for First Search."""
import math as m
from .core import view
from .ink import (INK, TEAL, line, oval, path, rect, local,
                  shadow, fill, ramp)
from .shared import pendant, street, mug


def window(c, day):
    fill(c, "be7547")
    path(c, [(0, 0), (540, 0), (540, 24), (0, 67)], "f0a451")
    path(c, [(-3, 62), (543, 17), (543, 642), (-3, 665)], TEAL, INK, 3.2)
    path(c, [(19, 88), (521, 53), (521, 547), (19, 557)], "204246")
    with local(c):
        c.move_to(29, 98)
        c.line_to(511, 63)
        c.line_to(511, 537)
        c.line_to(29, 547)
        c.close_path()
        c.clip()
        street(c, day)
    path(c, [(29, 98), (511, 63), (511, 537), (29, 547)], None)
    path(c, [(9, 556), (526, 544), (530, 555), (6, 569)], "558283")
    path(c, [(0, 650), (540, 630), (540, 644), (0, 668)], "244548")
    path(c, [(0, 668), (540, 645), (540, 679), (0, 698)], "a55e39", None)
    for x in (4, 195, 407, 540):
        line(c, [(x, 963), (270+(x-270)*.6, 660)], "9e5835", 1.6, .48)
    for y in (761, 901):
        line(c, [(0, y), (540, y-18)], "995330", 1.6, .45)


def lamps(c):
    pendant(c, 133, 171, 1.03)
    pendant(c, 388, 164, 1.03)


def sunrise(c, x, y, s):
    with local(c, x, y, s):
        for deg in (-60, -30, 0, 30, 60):
            with local(c, angle=m.radians(deg)):
                path(c, [(-10, -102), (-17, -175), (17, -175), (10, -102)],
                     "ffe29a", None)
        path(c, [(-95, 4), (-90, -110, 90, -110, 95, 4)], "ffb525", None)
        path(c, [(-194, 27), (-92, -19, 92, -19, 194, 27),
                 (82, 4, -82, 4, -194, 27)], "ffbd37", None)
        path(c, [(-110, 15), (-60, -2, 60, -2, 110, 15), (110, 32), (-110, 32)],
             "1f3680", None)


def flat(c, x):
    with local(c, x, 0):
        for a in (74, 394):
            rect(c, a-5, 616, 10, 52, "595050", radius=3)
            path(c, [(a-5, 651), (a+7, 651), (a+18, 660), (a-17, 671),
                     (a-21, 666)], "8a8383")
            for dx, y in ((12, 663), (-16, 679)):
                oval(c, a+dx, y, 9.5, 10, "332e36")
                with local(c, a+dx, y, angle=x/10):
                    line(c, [(0, -5), (0, 5)], "99949b", 2)
                    oval(c, 0, 0, 3, 3, "d2b896", width=1.2)
        rect(c, 6, 212, 468, 433, "212735", radius=4)
        rect(c, 0, 205, 468, 432, "f6b732", INK, 3, 3)
        rect(c, 9, 214, 450, 414, "1f3680", INK, 1.7)
        sunrise(c, 235, 400, .97)


def lamp_stand(c, x):
    with local(c, x, 0):
        shadow(c, 0, 693, 43, 7)
        for dx in (-38, 38):
            line(c, [(0, 651), (dx, 694)], INK, 6)
        line(c, [(0, 345), (0, 695)], INK, 9)
        line(c, [(0, 353), (0, 692)], "979092", 3)
        rect(c, -7, 457, 14, 14, "413634", radius=2)
        with local(c, -5, 333, 1, -.28):
            rect(c, -40, -34, 79, 63, "312936", radius=4)
            rect(c, -33, -29, 65, 53, "fcd58d", radius=2)
            rect(c, -26, -23, 51, 41, "fff6ce", None, radius=2)
            path(c, [(-40, -34), (39, -34), (47, -48), (-52, -48)], "51444a")


def chairs(c):
    for x, orient in ((87, 1), (453, -1)):
        with local(c, x, 0, orient, sy=1):
            shadow(c, -1, 770, 79, 12)
            for a, end, height in ((-42, -61, 744), (33, 54, 747),
                                   (49, 68, 772), (-49, -68, 772)):
                path(c, [(a-6, 628), (a+5, 628), (end+4, height),
                         (end-5, height)], "593324")
            path(c, [(-58, 611), (-77, 530), (-85, 477, -35, 475, -24, 509),
                     (1, 594), (22, 622), (-39, 632)], "492e2f", INK, 3)
            path(c, [(-60, 619), (59, 619), (63, 642, 22, 655, -43, 645),
                     (-59, 644, -60, 629, -60, 619)], "332126", INK, 3)
            oval(c, 0, 618, 60, 18, "573637", INK, 3)


def table(c):
    shadow(c, 280, 759, 88, 21)
    oval(c, 270, 753, 75, 20, "332323", INK, 3)
    oval(c, 270, 745, 75, 18, "593834")
    rect(c, 257, 548, 26, 193, "53332c", radius=5)
    rect(c, 261, 552, 6, 185, "745045", None)
    path(c, [(126, 535), (414, 535), (414, 550), (414, 600, 126, 600, 126, 550)],
         "874628", INK, 3)
    oval(c, 270, 535, 144, 37, "eca054", INK, 3)
    line(c, [(152, 547), (189, 569, 350, 569, 391, 545)], "ffbf72", 2)


def fries(c):
    shadow(c, 225, 544, 49, 14)
    oval(c, 219, 537, 44, 13, "fff0ca")
    oval(c, 219, 537, 35, 9, "f7d89a", "bf8848", 1)
    for dx, dy, angle in ((-11, -7, -.35), (7, -8, .26), (-1, 0, -.21)):
        with local(c, 220+dx, 535+dy, 1, angle):
            rect(c, -20, -5, 40, 10, "ffb622", INK, 1.7, 2)
            line(c, [(-16, -2), (17, -2)], "ffe487", 2)


def fry(c, x, y):
    with local(c, x, y, 1, -.24):
        rect(c, -6, -45, 12, 46, "ffb51e", INK, 2.2, 2)
        path(c, [(-5, -44), (1, -48), (7, -43), (7, -1), (3, 1), (2, -40)],
             "ffdc73", INK, 1.3)


def studio_x(panel):
    return 563-527*panel


@view("cafe", "downtime", "DOWNTIME · window", "04 05 08 09",
      panel=0, lunch=0, day=0)
def cafe(st, panel, lunch, day):
    x = studio_x(panel)
    lamp_x = 592-93*ramp(panel, .22, 1)
    st.mark(pam=(91, 618), host=(188, 405), don=(343, 405), mug=(320, 535),
            plate=(219, 537), tabletop=(270, 535), panel_corner=(x, 205),
            caster=(x+58, 679), light=(lamp_x, 333))
    st.layer("window", window, day)
    st.layer("pendants", lamps)
    if panel > 0:
        st.layer("flat", flat, x)
        st.layer("light", lamp_stand, lamp_x)
    st.slot("presenters")
    st.layer("chairs", chairs)
    st.slot("seated")
    st.layer("table", table)
    if lunch >= .5:
        st.layer("plate", fries)
        st.layer("mug", mug, 320, 535, 1.55, 1, st.project)
    st.slot("hands")


def signal(c):
    fill(c, "1f3680")
    sunrise(c, 230, 198, 1.06)


@view("broadcast", "downtime", "DOWNTIME · clean TV feed", "04 08 09",
      size=(460, 290), fry_height=0)
def broadcast(st, fry_height):
    # A separate camera. Fill the existing 4.5 / 8.2 content area exactly.
    st.mark(host=(106, 122), don=(350, 122), fry=(230, 345-121*fry_height))
    st.layer("sunrise", signal)
    st.slot("presenters")
    st.layer("fry", fry, *st.marks["fry"])
    st.slot("hands")
