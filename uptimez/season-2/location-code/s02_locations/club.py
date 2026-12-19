"""One club, with a matching master, interview booth and gaming table."""
from .core import view
from .ink import (INK, WINE, SEAM, GOLD, CREAM, FELT, path, rect, oval, fill,
                  line, local, shadow, brass)
from .shared import chip, neon, mug


def velvet(c, x, y, w, h, count, tufted=False):
    for i in range(count):
        u = x+i*w/count
        rect(c, u, y, w/count, h, WINE if i%2 else "731225",
             "310f19", 2, min(10, w/count*.45))
        line(c, [(u+4, y+9), (u+4, y+h-11)], "8a192b", 1.8)
        if tufted and i:
            for j in range(int(y+40), int(y+h-22), 70):
                oval(c, u, j, 4, 4, SEAM, "350c12", 1.4)


def room(c):
    fill(c, "481d22")
    for x in range(-60, 400, 87):
        rect(c, x, 348, 87, 118, "4a241d", INK, 2)
        rect(c, x+8, 356, 71, 95, "47201b", "714032", 2)
    rect(c, -2, 336, 407, 13, "6b3729")
    rect(c, -2, 456, 407, 12, "351b19")
    path(c, [(398, 110), (540, 71), (540, 501), (398, 468)], "41171f")
    path(c, [(-5, 466), (398, 466), (545, 499), (545, 969), (-5, 969)],
         "373954", INK, 3)
    path(c, [(0, 0), (540, 0), (502, 68), (33, 68)], "34151a")
    for x in (136, 270, 404):
        oval(c, x, 38, 17, 7, "ffe298")
    rect(c, 0, 65, 540, 73, "2c111a", INK, 3)
    neon(c, 32, 90, 476, 23)
    # Right wall carries the same double-door motif as the entry.
    path(c, [(413, 184), (546, 147), (546, 500), (413, 471)], "2d1118")
    for x in (425, 484):
        y = 194-.26*(x-425)
        b = 472+.23*(x-425)
        path(c, [(x, y), (x+59, y-15.34), (x+59, b+13.57), (x, b)],
             WINE, INK, 2.4)
        line(c, [(x+26, y-6), (x+26, b+6)], SEAM, 1.4)
        for t in (218, 267, 313, 360, 407, 452):
            oval(c, x+26, t, 2.3, 3.2, "2c0f13", SEAM, 1)
    for x in (469, 493):
        brass(c, x, 286, 8, 81)
    shadow(c, 94, 493, 134, 26)
    rect(c, -21, 392, 241, 97, "411f1f", radius=13)
    velvet(c, -17, 317, 241, 137, 8)
    path(c, [(-3, 432), (76, 424), (202, 424, 232, 427, 225, 444),
             (227, 487, 136, 470, -3, 478)], "661122")
    path(c, [(-6, 454), (237, 458, 242, 426, 190, 424), (140, 424)], None, INK, 2, False)
    shadow(c, 118, 508, 46, 11)
    oval(c, 118, 502, 38, 10, "4f2a22")
    rect(c, 111, 414, 14, 86, "56291d")
    oval(c, 118, 415, 57, 14, "351b19")
    oval(c, 118, 408, 57, 13, "754233")


def felt(c, x, y, rx, ry):
    for dy, shrink, colour in ((19, 0, "361b1c"), (9, 0, "b57436"),
                               (0, 0, "703421"), (0, 23, "e6ad58"),
                               (0, 29, FELT)):
        oval(c, x, y+dy, rx-shrink, ry-shrink*ry/rx, colour, INK, 2.7)


def room_table(c):
    shadow(c, 255, 865, 263, 65, .56)
    oval(c, 254, 827, 220, 80, "b27535", INK, 3)
    path(c, [(34, 688), (474, 688), (474, 821), (477, 928, 34, 928, 34, 821)],
         "48241d", INK, 3)
    for x in (52, 124, 224, 324, 427):
        line(c, [(x, 756), (x, 887-.0011*(x-255)**2)], "281719", 4)
    felt(c, 254, 668, 261, 128)
    oval(c, 254, 668, 79, 45, None, "fff4c0", 7)
    oval(c, 254, 668, 11, 6, GOLD, width=1.5)


@view("club_room", "club", "The club · floor", "10 12 13 14 15 16")
def master(st):
    st.mark(door=(484, 481), passage=(353, 517), target=(254, 668),
            booth=(112, 421), don=(165, 381), pam=(346, 381))
    st.layer("room", room)
    st.slot("aisle")
    st.slot("players")
    st.layer("felt", room_table)
    st.slot("hands")


def back(c, project, seat_y):
    if project:
        return project.booth(c, seat_y)
    fill(c, "180710")
    neon(c, 20, seat_y-520, 500, 40)
    rect(c, 10, seat_y-440, 520, 492, WINE, INK, 3)
    for x in range(100, 530, 90):
        line(c, [(x, seat_y-430), (x, seat_y+40)], SEAM, 3)
        for y in range(seat_y-400, seat_y, 70):
            oval(c, x, y, 4, 4, SEAM, None)


def stain(c, project):
    if project:
        return project.print_on_booth(c)
    with local(c, 430, 610, 1.6, .2):
        oval(c, 0, 0, 14, 16, "2b211c", None)
        for a,b in [(-12,18),(-4,24),(5,24),(13,18)]:
            line(c, [(a,-10), (a*1.25,-10-b)], "2b211c", 7)
        line(c, [(-14,4), (-28,-6)], "2b211c", 7)


def side_table(c, project):
    if project:
        return project.booth_table(c)
    rect(c, -3, 700, 546, 265, "1f120d", None)
    rect(c, -3, 700, 546, 26, "331f14", INK, 2.4)


def cv(c, x, y, fold):
    with local(c, x, y):
        # The damp back corner lags as the glass lifts the paper.
        path(c, [(-55, -29), (73, -29), (94, 17+fold), (63, 24+fold),
                 (-73, 20, -123, 32, -98, 11+fold*.26)], "fff3cf")
        rect(c, -51, -22, 32, 26, "a9bcc5", width=1)
        oval(c, -35, -13, 7, 6, "414457", None)
        oval(c, -35, -4, 11, 5, "414457", None)
        for row in range(4):
            line(c, [(-8, -20+7*row), (56 if row != 2 else 43, -20+7*row)],
                 "81766a", 2.4)
        line(c, [(-60, 12), (74, 12+fold*.52)], "ac946e", 1.6)
        oval(c, 0, -4, 35, 10, None, "ae7347", 3, .67)


def glass(c, x, y):
    with local(c, x, y):
        path(c, [(-37, -83), (-31, 0), (-26, 13, 26, 13, 31, 0), (37, -83)],
             "e8d8ae", None, opacity=.39)
        path(c, [(-31, -42), (31, -42), (27, -6), (23, 3, -23, 3, -27, -6)],
             "bc571a", "592715", 1.9)
        oval(c, 0, -42, 31, 8, "ffb539", INK, 2)
        path(c, [(-37, -83), (-31, 0), (-26, 13, 26, 13, 31, 0), (37, -83)],
             None, INK, 3, False)
        oval(c, 0, -83, 37, 10, "ecd9be", INK, 2.5)
        oval(c, 0, -83, 31, 6, "5e3435", INK, 1)
        line(c, [(-28, -66), (-24, -10)], "fff2c6", 3, .84)


@view("booth", "club", "Velvet booth · interview", "10 11 14 16",
      print_mark=0, interview=0, lift=0, drop=0)
def interview_scene(st, print_mark, interview, lift, drop):
    glass_y = 693-154*lift
    page_y = glass_y+(693-glass_y)*drop*drop
    st.mark(father=(110, 387), guest=(405, 387), stain=(430, 610),
            glass=(233, glass_y), cv=(233, page_y))
    st.layer("velvet", back, st.project, 760)
    if print_mark >= .5:
        st.layer("stain", stain, st.project)
    st.slot("seated")
    st.layer("table", side_table, st.project)
    if interview >= .5:
        st.layer("cv", cv, 233, page_y, lift*(1-drop)*23)
        st.layer("glass", glass, 233, glass_y-4)
    st.slot("hands")


def game_table(c):
    rect(c, -1, 620, 542, 341, "29191a", None)
    oval(c, 268, 674, 431, 216, "30191b")
    oval(c, 268, 657, 441, 213, "ae7135")
    oval(c, 268, 647, 444, 215, "46201c")
    felt(c, 268, 619, 443, 219)
    oval(c, 260, 609, 121, 75, None, "ffedbf", 9)
    oval(c, 260, 609, 17, 10, "f8bc49")


def dish(c):
    shadow(c, 264, 448, 57, 31)
    oval(c, 264, 443, 56, 31, "b67027")
    oval(c, 264, 441, 55, 29, "e5af53")
    oval(c, 264, 441, 48, 24, "935820", "f8db95", 2)


def key(c, y):
    with local(c, 264, y, angle=-.27):
        path(c, [(-45,-3),(-40,-8),(-34,-8),(-31,-5),(-28,-8),(-24,-8),
                 (-19,-4),(-16,-8),(4,-8),(4,6),(-39,6)], "e6e2d4")
        rect(c, -2, -21, 46, 40, "861d23", radius=9)
        rect(c, -3, -23, 46, 39, "c93234", radius=9)
        rect(c, 7, -6, 26, 8, CREAM, None, radius=2)
        path(c, [(10,-6), (15,-12), (25,-12), (30,-6)], CREAM, None)
        for x in (12, 28):
            oval(c, x, 2, 3, 3, INK, None)


@view("game", "club", "The Coaster · table", "12 14 15 16",
      stake=0, play=0, blue=0, purple=0, key_lift=0)
def game(st, stake, play, blue, purple, key_lift):
    a = (151+36*blue, 459+150*blue)
    b = (369-109*purple, 456+153*purple)
    st.mark(blue=a, purple=b, mug=b, don=(122, 224), pam=(406, 224),
            target=(260, 609), dish=(264, 441), key=(264, 435-170*key_lift))
    st.layer("velvet", back, st.project, 598)
    st.slot("players")
    st.layer("felt", game_table)
    if stake >= .5:
        st.layer("dish", dish)
        st.layer("key", key, st.marks["key"][1])
    st.slot("forearms")
    if play >= .5:
        st.layer("blue", chip, *a, 32, "2757ac", .63*blue)
        st.layer("purple", chip, *b, 32, "92449b")
        st.layer("mug", mug, b[0], b[1]+1, 1.83, 1, st.project)
    st.slot("hands")
