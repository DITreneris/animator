"""The Prompt Telephone loop in the canon room (Tomas 9 Dec: "paimk sceną pagal kanoną", "yra stalas, mūsų kanonas").
The room is the Blueprint's (DITreneris/uptimez the-blueprint/set-16x9.md, bp_set.py copied from the canon), drawn
piece by piece as bp_set.draw does, with this film's cast in its own planes instead of episode 1's home cast:

  behind the desk (feet BACK 418, scale 0.50, chairs and contact shadows): Pam at her place (694), RUSH at the
  second place (778, Mom's, who is not in this film); the desk (_counter), the desk things, the laptop on the top
  in front of RUSH (its lid's back to us); the cabinet and the shredder; Don in front (scale 0.60, his own contact
  shadow), at the desk's left end for the slam, at home (476) for the reaction.

World units are the Blueprint's (960x540, F 400); a 9:16 frame looks into it through view(cx, cy, z).
"""
import math
import kit
import bp_set as bs
import set_ob as st

F, BACK, FRONT = bs.F, bs.BACK, bs.FRONT
PAM = (694, BACK, 0.50)
RUSH = (790, BACK, 0.50)
DON_DESK = (628, 452, 0.60)          # at the desk's left end, the top under his hand
DON_HOME = bs.DON                    # 476, FRONT, 0.60
LAPTOP = (748, bs.TOP_FRONT - 12, 44)  # beside RUSH (his face stays clear), on the top, width (world)


DECOR = [False]                      # Tomas 9 Dec: "gal per daug rekvizito ant sienos": the wall keeps the blinds, Don's
                                     # door, the logo and the portrait; screen, poster, clock, board, camera, certificate off


def view(c, cx, cy, z):
    """World point (cx, cy) to the 540x960 frame's centre, zoom z."""
    c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)


def laptop_back(k, x, y, w):
    """The laptop on the desk seen from the front: the lid's back, the UptimeZ mark, the base's edge."""
    from kit import cut, rect
    lid = (0.18, 0.18, 0.21)
    h = w * 0.62
    rect(k, x - w * 0.55, y - 3, w * 1.1, 5, (0.62, 0.63, 0.67), 3101, shadow=False, lw=1.4)
    cut(k, [(x - w / 2, y - 2), (x + w / 2, y - 2), (x + w / 2 - 2, y - h), (x - w / 2 + 2, y - h)], lid,
        shadow=False, lw=1.6)
    c = k.c
    c.set_source_rgba(1, 1, 1, 0.10); c.set_line_width(2)
    c.move_to(x - w * 0.36, y - h + 4); c.line_to(x + w * 0.36, y - h + 4); c.stroke()
    c.set_source_rgb(0.20, 0.78, 0.45); c.arc(x, y - h / 2, w * 0.06, 0, 2 * math.pi); c.fill()


DOOR_OPEN = [0.85]      # opt-in (One Star V33, 23 Dec): the front door slides open as the Client walks in


def room(k, behind=(), on_desk=(), front=(), chairs=(True, True)):
    """behind / on_desk / front: lists of callables(k), drawn in those planes."""
    saved_door = st.DOOR
    st.DOOR = (18, F - 214, 116, 214)
    try:
        x0, w = bs._span()
        k.c.set_source_rgb(*bs.WALL); k.c.rectangle(x0, -40, w, F + 40); k.c.fill()
        bs._wall_band(k); bs._floor(k); bs._ambience(k)
        st.door(k, DOOR_OPEN[0]); bs._glass_cool(k)
        if bs.DOOR_BLINDS[0]:
            bs.blinds.draw(k, st.DOOR, bs.DOOR_BLINDS[0], tone=bs._day_tone, seed=4900, cord=2)
        bs._mat(k); bs._ficus(k)
        if DECOR[0]:
            bs.fs.screen(k, "query", 148, 48, 136, 72)
            bs._poster(k, 300, 78)
            bs._clock(k, 612, 118); bs._board(k, 668, 88); bs._cctv(k, 756, 100); bs._certificate(k, 796, 96)
        bs._logo(k)
        bs.fs.portrait(k, 508, 128, 0.72)
        bs._office_glass(k); bs._ceo_door(k)
        if chairs[0]:
            bs._chair(k, PAM[0] - 36, BACK)
        if chairs[1]:
            bs._chair(k, RUSH[0] + 30, BACK)
        for fn in behind:
            fn(k)
        bs._counter(k)
        desk_things(k)
        for fn in on_desk:
            fn(k)
        bs._cabinet(k, 540, bs.CAB)
        bs._shredder(k)
        for fn in front:
            fn(k)
    finally:
        st.DOOR = saved_door


def desk_things(k):
    """bp_set._desk_things without Mom's nameplate and mug (Tomas 9 Dec: "nereikia Mom daiktų") and without the taped
    blue plan (a later episode's prop: "čia likutis iš vėlesnės serijos"): Pam's monitor only."""
    top = bs.TOP_FRONT
    surface = top - 10
    bs.s3.monitor(k, 676, surface, 0.38)
    c = k.c
    c.save(); c.translate(676, surface); c.scale(0.38, 0.38)
    c.set_source_rgba(0.86, 0.93, 0.96, 0.75); c.set_line_width(6); c.move_to(-20, -41); c.line_to(2, -24); c.stroke()
    c.restore()


def contact(k, x, y, w):
    bs._contact(k, x, y, w)
