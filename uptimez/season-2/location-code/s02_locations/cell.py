"""One bench and a face-width gap. Match the reach to the chair lever in E18."""
from .core import view
from .ink import line, path, rect, oval, fill, INK, bolt, shadow, local

BAR_CENTRES = (-27, 90, 207, 333, 450, 567)
BAR_WIDTH = 15


def walls(c):
    fill(c, "899eac")
    path(c, [(0, 0), (540, 0), (484, 121), (56, 121)], "8799a6")
    path(c, [(-3, -6), (56, 121), (56, 727), (0, 817)], "677f8c")
    path(c, [(543, -6), (484, 121), (484, 727), (540, 817)], "6c808d")
    rect(c, 56, 121, 428, 608, "8497a4", INK, 2.8)
    path(c, [(55, 728), (485, 728), (545, 817), (545, 965), (-5, 965),
             (-5, 817)], "a2aab3")
    path(c, [(0, 799), (53, 728), (288, 728), (531, 960), (0, 960)],
         "737f91", None, opacity=.43)
    path(c, [(128, 40), (412, 40), (402, 68), (138, 68)], "fff9ec", INK, 3)
    rect(c, 355, 168, 111, 84, "51616e", INK, 3)
    rect(c, 361, 175, 99, 72, "c1e0e5", INK, 1.8)
    for x in (377, 403, 429, 455):
        rect(c, x, 172, 5, 77, "536171", INK, 1.5)
    line(c, [(56, 718), (484, 718)], "657783", 3)


def bench(c):
    shadow(c, 267, 732, 148, 13, .15)
    path(c, [(139, 577), (409, 577), (375, 640), (159, 640)],
         "415663", None, opacity=.58)
    for x in (151, 386):
        rect(c, x-12, 562, 24, 93, "566674", INK, 3)
        path(c, [(x-12, 576), (x+12, 576), (x+12, 598), (x-12, 633)],
             "86909a", INK, 2)
        bolt(c, x, 642, 7)
        bolt(c, x, 594, 6)
    path(c, [(134, 539), (408, 539), (423, 558), (116, 558)], "c7c9c9", INK, 3)
    rect(c, 116, 558, 307, 23, "91999f", INK, 3)
    line(c, [(120, 562), (419, 562)], "c3c6c5", 2.2)


def grate(c, slide):
    with local(c, 600*slide, 0):
        for x in BAR_CENTRES:
            rect(c, x-BAR_WIDTH/2, -3, BAR_WIDTH, 966, "434149", INK, 3)
            rect(c, x-5, -2, 4, 964, "69696d", None)
        rect(c, 437, 432, 105, 154, "5f595a", INK, 3, 5)
        for x in (451, 528):
            for y in (446, 572):
                bolt(c, x, y, 5)
        oval(c, 488, 489, 13, 14, "1e1b21")
        path(c, [(482, 495), (494, 495), (499, 533), (477, 533)], "1e1b21")


@view("cell", "cell", "Cell · the wrong lever", "18", slide=0)
def cell(st, slide):
    st.mark(eyes=(270, 350), seat=(270, 558), bolt=(386, 642),
            lever_match=(386, 642), lock=(488+600*slide, 489))
    st.layer("walls", walls)
    st.layer("bench", bench)
    st.slot("seated")
    st.slot("hand")
    st.layer("bars", grate, slide)
    st.slot("outside")
