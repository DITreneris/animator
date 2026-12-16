"""One registered counter for E02, E05 and E13. The buyer and shop can change."""
from .core import view
from .ink import (INK, CREAM, RED, TEAL, FELT, GOLD, line, oval, path, rect,
                  local, shadow, fill)
from .shared import pendant, awning, tray, bagel, neon, chip


def sidewalk(c, y):
    rect(c, -2, y, 544, 962-y, "6e7084", INK, 2)
    for x in range(-130, 800, 140):
        line(c, [(x, y), (x+(x-270)*.37, 963)], "414458", 1.8)
    for yy in (y+34, y+117):
        line(c, [(0, yy), (540, yy)], "414458", 2)


def planks(c, x, y, w, h, light, dark, n):
    rect(c, x, y, w, h, dark)
    for i in range(n):
        xx = x+i*w/n
        rect(c, xx, y, w/n, h, light if i % 2 else dark, INK, 2)
        line(c, [(xx+4, y+5), (xx+4, y+h-4)], "ffc37a", 1.6, .22)
    rect(c, x, y, w, 10, INK, None, opacity=.24)


def badge(c):
    # The six letters have fixed paths. The sign never depends on host fonts.
    for a, b in ((134, 194), (406, 346)):
        line(c, [(a, 254), (b, 111)], INK, 20)
        line(c, [(a, 254), (b, 111)], "956542", 12)
    bagel(c, 270, 127, 116)
    rect(c, 94, 210, 352, 88, CREAM, INK, 6, 19)
    glyphs = [
        [(0, 40), (0, 0), (15, 0), (34, 0, 34, 20, 15, 20), (0, 20),
         (16, 20), (37, 20, 37, 40, 16, 40), (0, 40)],
        [(-2, 40), (13, 0), (18, 0), (33, 40)],
        [(31, 5), (16, -9, -1, 3, 0, 21), (0, 40, 17, 44, 31, 36),
         (31, 23), (20, 23)],
        [(27, 0), (0, 0), (0, 40), (28, 40)],
        [(0, 0), (0, 40), (27, 40)],
        [(28, 4), (5, -10, -13, 14, 14, 20), (41, 26, 26, 50, 0, 36)]]
    with local(c, 131, 234):
        for i, g in enumerate(glyphs):
            with local(c, i*50, 0):
                line(c, g, INK, 10)
                if i == 1:
                    line(c, [(5, 28), (27, 28)], INK, 8)
                if i == 3:
                    line(c, [(1, 19), (21, 19)], INK, 9)


def kiosk(c):
    fill(c, "343e5a")
    rect(c, 0, 407, 540, 397, "263046", None)
    sidewalk(c, 768)
    shadow(c, 270, 786, 261, 27)
    rect(c, 22, 303, 496, 484, RED, INK, 4)
    rect(c, 43, 352, 454, 265, "ffcf75", INK, 3)
    rect(c, 49, 362, 442, 52, "ffb458", None)
    pendant(c, 270, 477, .76)
    planks(c, 22, 625, 496, 164, "ad4040", "923137", 10)
    rect(c, 14, 770, 512, 29, "70252b", INK, 4, 3)
    rect(c, 14, 612, 512, 29, "8c5032", INK, 3, 4)
    path(c, [(37, 595), (501, 595), (527, 617), (13, 617)], CREAM, INK, 3)
    tray(c, 49, 604, .92)
    awning(c, 6, 534, 303, 82)
    rect(c, 30, 284, 480, 23, "ac7041", INK, 3, 2)


@view("kiosk", "bagels", "Bagels · exterior", "02")
def kiosk_master(st):
    st.mark(sill=(270, 608), sign=(270, 254))
    st.layer("kiosk", kiosk)
    st.layer("badge", badge)
    st.slot("street")


def wall(c, kind, blind):
    if kind == "bagel":
        fill(c, "953438")
        rect(c, 25, -12, 490, 609, "ffcf72", INK, 4)
        rect(c, 32, -5, 476, 147, "f4b959", None)
        pendant(c, 270, 185, .91)
        awning(c, -11, 551, -3, 82, 9)
    elif kind == "cafe":
        fill(c, TEAL)
        rect(c, 24, 64, 492, 518, "a5cfbf", INK, 3)
        rect(c, 37, 81, 466, 499, "bad7c8", INK, 2)
        path(c, [(0, 54), (540, 20), (540, 73), (0, 111)], "275155")
        pendant(c, 270, 185, .91)
    else:
        fill(c, "491d25")
        rect(c, 20, 15, 500, 559, "581e2b", INK, 3)
        for x in (4, 505):
            rect(c, x, 0, 31, 560, "472224")
        rect(c, 0, 38, 540, 124, "300e1b")
        neon(c, 18, 83, 504, 31)
    if blind:
        y = -25+610*blind
        rect(c, 5, y-630, 530, 630, "245056", radius=3)
        for i in range(7):
            line(c, [(8, y-40-i*84), (532, y-40-i*84)], "427476", 2)
        rect(c, 3, y-15, 534, 19, "dac490", radius=4)


def desk(c, kind):
    if kind == "club":
        fill_wood = "4e2a21"
        rect(c, -5, 586, 550, 384, "2c1c24", None)
        rect(c, -4, 584, 549, 201, fill_wood)
        for i in range(3):
            rect(c, i*189, 631, 160, 126, "42211e", "76402c", 5, 5)
        rect(c, -2, 781, 544, 11, GOLD)
        rect(c, -5, 547, 550, 56, FELT)
        rect(c, -5, 585, 550, 20, "76402a")
        rect(c, -5, 580, 550, 7, GOLD)
    else:
        sidewalk(c, 798)
        a, b = ("a8363a", "953237") if kind == "bagel" else ("396c6a", "305d61")
        planks(c, -5, 578, 550, 221, a, b, 11)
        rect(c, -5, 765, 550, 35, b, INK, 3)
        rect(c, -5, 551, 550, 56, "92552e", INK, 3)
        path(c, [(26, 549), (514, 549), (546, 580), (-6, 580)],
             "ffe6ab" if kind == "bagel" else "e5a560", INK, 3)
        rect(c, -3, 580, 546, 9, "c98749", INK, 1.6)


def counter_prop(c, kind):
    if kind == "bagel":
        tray(c, 22, 562, .96)
    elif kind == "cafe":
        shadow(c, 83, 563, 60, 12)
        oval(c, 83, 557, 52, 12, "f6e5c7")
        oval(c, 110, 523, 17, 14, None, INK, 11)
        oval(c, 110, 523, 17, 14, None, "fff6da", 6)
        path(c, [(45, 505), (48, 567, 109, 574, 112, 505)], "fff6da")
        oval(c, 78.5, 505, 33.5, 9, "fff6da")
        oval(c, 78.5, 505, 28, 5.5, "573529", width=1.5)
    else:
        for i in range(5):
            chip(c, 82, 557-i*7, 28, "c3344a" if i % 2 else "1c6292", i*.4)


def paper(c, length):
    end = 593+237*length
    path(c, [(206, 506), (349, 506), (336, 581), (336, end),
             (294, end+7, 252, end-6, 191, end), (191, 581)],
         "fff8e4", INK, 2.4)
    line(c, [(193, 581), (335, 581)], "c2ad92", 2)
    for x in (218, 278):
        rect(c, x, 517, 51, 22, "fffef3", "745e4c", 1.5)
        line(c, [(x+7, 531), (x+44, 531)], "ad9b7a", 1.3)
    for x in range(205, 329, 10):
        line(c, [(x, 552), (x+4, 552)], "81674c", 1.3)
    for y in range(568, int(end-12), 19):
        line(c, [(209, y), (310 if y % 3 else 282, y)], "bfae92", 2)
    if length > .03:
        path(c, [(191, end), (216, end-23, 292, end-8, 336, end),
                 (322, end+18, 232, end+17, 191, end)], "ead8b2", INK, 2)


def pen(c):
    with local(c, 357, 563, angle=-.23):
        rect(c, 7, -5, 77, 10, "283046", radius=4)
        path(c, [(0, 0), (11, -5), (11, 5)], GOLD, INK, 1.5)
        line(c, [(59, -6), (78, -6)], GOLD, 2.6)


def sale_builder(kind):
    def sale(st, contract, unroll, blind):
        st.mark(don=(140, 337), buyer=(385, 337), handshake=(264, 475),
                ledge=(270, 550), signature=(280, 530), tail=(264, 593+237*unroll))
        st.layer("shop", wall, kind, blind)
        st.slot("buyer")
        st.layer("counter", desk, kind)
        st.layer("stock", counter_prop, kind)
        if contract >= .5:
            st.layer("paper", paper, unroll)
            st.layer("pen", pen)
        st.slot("seller")
        st.slot("hands")
    return sale


for shop, group, title, ep in (("bagel", "bagels", "Bagel hatch", "02"),
                                ("cafe", "downtime", "Café return", "05"),
                                ("club", "club", "Club ledge", "13")):
    view(shop+"_sale", group, title+" · sale", ep, contract=0, unroll=0,
         blind=0)(sale_builder(shop))
