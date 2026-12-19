"""Courtesy car in profile and from the hood. The driver is screen right."""
import math as m
from .core import view
from .ink import (INK, line, path, rect, oval, fill, shadow,
                  local, bolt)
from .shared import city_block, mug
from .entry import facade, doors, canopy, posts, rope_points, velvet

RED, DARK, LIGHT = "b42836", "691f2a", "ef564e"
LEATHER, SEAM = "f4d0a6", "a87356"


def travelling_street(c, distance, day):
    day = day >= .5
    fill(c, "9ed4e4" if day else "465b88")
    for x, y, w in [(-8, 118, 130), (85, 204, 74), (155, 175, 170),
                    (325, 210, 68), (393, 98, 109), (498, 160, 68)]:
        rect(c, x, y, w, 320-y, "83a9bf" if day else "374966", "253047", 1.8)
    # Every vertical object uses the same pinhole projection. The vanishing
    # point is (270, 298). distance moves the world away from the hood.
    horizon = 298
    rect(c, -1, horizon, 542, 360, "69747f" if day else "353d54", None)
    for side in (-1, 1):
        with local(c, 270, horizon, side, sy=1):
            path(c, [(28, 0), (275, 0), (275, 146)], "768695" if day else "5d6480")
            line(c, [(27, 4), (275, 150)], "8a95ad", 5)
    for i in range(10, -1, -1):
        depth = .17+i*.65+distance*2.7
        a, b = 1/depth, 1/(depth+.29)
        path(c, [(270-5*a, horizon+116*a), (270+5*a, horizon+116*a),
                 (270+5*b, horizon+116*b), (270-5*b, horizon+116*b)],
             "d8ccae", None)
    for i in range(4, -1, -1):
        zoom = 1/(.61+i*.72+distance*2.5)
        for sign in (-1, 1):
            with local(c, 270+sign*306*zoom, horizon+147*zoom, -sign*zoom, sy=zoom):
                path(c, [(-400, -514), (0, -361), (0, 0), (-410, 155)],
                     "46526c" if not day else "97acb2", INK, 2.8)
                for k in range(4):
                    y = -312+k*80
                    path(c, [(-190, y-18), (-14, y), (-14, y+41), (-190, y+25)],
                         "293347" if not day else "637f90", INK, 2)
                if i < 3:
                    line(c, [(20, 0), (20, -145), (20, -168, 43, -168, 55, -157)], INK, 7)
                    oval(c, 55, -155, 15, 7, "ffda83" if not day else "e5dfc6")
    # The office is at the far end of this street, in front of the skyline.
    z = 1/(1+distance*2.5)
    city_block(c, 270-122*z, horizon+58*z, .91*z, day)


def seats(c):
    path(c, [(-16, 586), (40, 538), (454, 538), (558, 577),
             (555, 862), (-20, 862)], DARK, INK, 4)
    rect(c, -10, 549, 560, 87, "832332", INK, 3, 35)
    line(c, [(118, 561), (480, 561)], "b44145", 5)
    for x in (22, 355):
        with local(c, x, 0):
            for a in (-46, 40):
                rect(c, a, 504, 9, 87, "a2a0a4")
            path(c, [(-149, 835), (-139, 623), (-126, 562, -94, 550, -66, 550),
                     (67, 550), (114, 551, 134, 581, 141, 634), (151, 835)],
                 LEATHER, INK, 3.6)
            for sign in (-1, 1):
                with local(c, 0, 0, sign, sy=1):
                    line(c, [(72, 553), (95, 562, 102, 616, 111, 758)], SEAM, 2.7)
                    line(c, [(40, 551), (51, 745)], SEAM, 1.8)
            rect(c, -90, 440, 180, 90, "b68363", INK, 3.4, 28)
            rect(c, -90, 435, 180, 85, LEATHER, INK, 3.4, 26)
            line(c, [(-73, 459), (-68, 447, -58, 445, -43, 445),
                     (52, 445)], "ffebc5", 3)


def wheel(c, steer):
    with local(c, 352, 719, 1, (steer-.5)*1.1):
        for i in (-1, 1):
            with local(c, 0, 0, i, sy=1):
                path(c, [(6, -6), (99, -55), (105, -27), (27, 14)], "342528", INK, 3)
        path(c, [(-19, 3), (18, 3), (12, 107), (-12, 107)], "39282a")
        oval(c, 0, 0, 109, 109, None, INK, 29)
        oval(c, 0, 0, 109, 109, None, "422d2e", 20)
        oval(c, 0, 0, 39, 39, "382529", INK, 4)
        oval(c, 0, 0, 21, 21, "6c4540", "261d1e", 3)


def console(c):
    path(c, [(-20, 705), (103, 664), (159, 664), (244, 790), (-20, 837)], "3d2c2d")
    oval(c, 114, 697, 55, 23, "86706a", INK, 3)
    oval(c, 114, 697, 46, 17, "231b20", INK, 3)


def lip(c):
    path(c, [(60, 698), (65, 725, 162, 725, 168, 698),
             (168, 710), (149, 735, 78, 735, 60, 711)], "4b3835", INK, 3)


def hood(c):
    line(c, [(-20, 777), (-11, 385), (78, 355, 408, 355, 486, 375),
             (528, 400, 548, 631, 574, 771)], INK, 39)
    line(c, [(-20, 777), (-11, 385), (78, 355, 408, 355, 486, 375),
             (528, 400, 548, 631, 574, 771)], RED, 28)
    line(c, [(-6, 393), (92, 361, 402, 362, 482, 382),
             (518, 409, 538, 634, 560, 780)], "281e21", 11)
    rect(c, -8, 742, 560, 83, "342527", INK, 4, 16)
    path(c, [(-10, 773), (165, 759, 373, 759, 551, 773), (553, 971), (-10, 974)],
         RED, INK, 4)
    line(c, [(0, 784), (147, 773, 381, 773, 540, 784)], LIGHT, 6)
    path(c, [(-6, 823), (80, 946), (464, 946), (566, 792), (561, 962), (-6, 962)],
         DARK, None, opacity=.43)


@view("convertible", "convertible", "Courtesy car · hood camera", "18",
      distance=0, steer=.5, coffee=0, day=0)
def cockpit(st, distance, steer, coffee, day):
    st.mark(driver=(352, 472), eye_line=(352, 493), rim=(352, 610),
            mug=(114, 697), wheel=(352, 719), vanishing_point=(270, 298))
    st.layer("street", travelling_street, distance, day)
    st.layer("seats", seats)
    st.slot("passenger")
    st.slot("driver")
    st.layer("console", console)
    if coffee >= .5:
        st.layer("mug", mug, 114, 697, 2.25, -1, st.project)
    st.layer("holder_lip", lip)
    st.layer("wheel", wheel, steer)
    st.slot("hands")
    st.layer("hood", hood)


def tire(c, x, turn):
    with local(c, x, 0, angle=turn):
        oval(c, 0, 0, 46, 46, "251c22", INK, 3.3)
        oval(c, 0, 0, 30, 30, "9d9b96", INK, 2.8)
        oval(c, 0, 0, 21, 21, "514c51")
        for i in range(5):
            with local(c, angle=i*m.tau/5):
                line(c, [(0, 26), (0, 0)], "d5cebc", 7.5)
        bolt(c, 0, 0, 9)


def profile(c, leave):
    dx = 562*leave
    with local(c, dx, 655):
        shadow(c, 268, 41, 237, 25, .48)
        path(c, [(33, -42), (466, -57), (479, 8), (41, 9)], "301d20")
        for x in (114, 414):
            tire(c, x, dx/46)
        # In profile the far bucket sits behind the near one.
        for x, colour in ((185, "bc8462"), (147, LEATHER)):
            with local(c, x, -81, angle=-.23):
                rect(c, 6, -81, 8, 41, "928a84")
                rect(c, -7, -92, 40, 32, colour, INK, 3, 11)
                path(c, [(-6, 8), (-7, -48), (-6, -60, 17, -63, 23, -50),
                         (39, -7), (64, 15)], colour, INK, 3)
                line(c, [(15,-46), (24,-14)], SEAM, 2)
        line(c, [(271,-115), (302,-64)], INK, 7)
        line(c, [(254,-103), (286,-127)], INK, 10)
        line(c, [(253,-103), (286,-127)], "533c37", 5)
        path(c, [(313,-161), (343,-158), (376,-93), (351,-90)],
             "8ab0c0", INK, 3)
        line(c, [(309, -164), (324, -164), (365, -86)], INK, 11)
        line(c, [(309, -164), (324, -164), (365, -86)], RED, 6)
        path(c, [(27,-62), (32,-100,84,-101,121,-94), (165,-78,244,-81,310,-97),
                 (382,-98), (420,-97,493,-82,498,-51), (503,-14),
                 (463,-9), (451,-68,378,-66,364,-7), (165,-7),
                 (154,-68,77,-68,64,-7), (24,-11)], RED, INK, 3.5)
        path(c, [(175, -83), (191, -24), (321, -24), (332,-95)], None,
             "6f202b", 2.6, False)
        line(c, [(42,-79), (159,-76), (320,-82), (431,-77)], LIGHT, 3)
        line(c, [(191,-66), (216,-66)], INK, 6)
        line(c, [(191,-67), (216,-67)], "e7d6bc", 3)
        oval(c, 347, -104, 20, 10, RED)
        rect(c, 30, -64, 21, 19, "ff6b41", radius=4)
        oval(c, 474, -60, 17, 9, "ffe398")
        for start,end in ((20,57), (173,355), (468,507)):
            rect(c, start, -18, end-start, 10, "ddd1b9", radius=4)


def kerb(c):
    fill(c, "48343e")
    with local(c, 60, -26, .778):
        facade(c)
        doors(c, 0)
        canopy(c)
        posts(c)
        velvet(c, rope_points(0))
    for x in (-5, 478):
        rect(c, x, -10, 68, 647, "45272d", INK, 3)
        rect(c, x+10, -10, 44, 649, "603339")
    rect(c, -1, 544, 546, 110, "67677b", INK, 3)
    rect(c, -1, 607, 546, 27, "484961", INK, 3)
    rect(c, -1, 633, 546, 329, "33364a", INK, 3)
    for i in range(3):
        rect(c, -63+i*252, 805, 152, 12, "858797", None)


@view("curb", "convertible", "Courtesy car · club kerb", "12 15 18", leave=0)
def curb(st, leave):
    st.mark(car=(266+562*leave, 585), axle=(414+562*leave, 655))
    st.layer("kerb", kerb)
    st.slot("pavement")
    st.layer("car", profile, leave)
    st.slot("foreground")
