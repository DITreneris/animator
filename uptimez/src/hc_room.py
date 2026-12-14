"""Happy Compliance v12, stage 2: the canon room for episode 6 (happy-compliance/happy-compliance-plan-v1.md).

The Blueprint office (DITreneris/uptimez the-blueprint/set-16x9.md; bp_set.py is a byte copy of the canon), drawn
piece by piece the way pt_room.room draws it, in its episode 6 state and with the Christmas dressing:

  episode 6 state   no OUR FIRST CLIENT portrait (episode 9), no shredder (episode 9), no Mom or her chair and things
                    (episode 8), no Client. The wall is the lean wall (D7 A, as Prompt Telephone): the logo, the
                    blinds, the CEO door; the screen, poster, clock, board, camera and certificate are off.
  Christmas         the tree against the wall under the logo; string lights along the top of the wall; the MERRY
                    CHRISTMAS TO ALL bunting under the logo; a fir garland on the CEO door's head with the red bauble
                    hanging from its left end (the 0:01 joke's target, D3 A). All of them are this film's own
                    drawings (xmas_set, xmas_anim8, sofia_xmas, santa_robot), scaled into the room; none is edited.

Nothing in bp_set, pt_room or the xmas modules is changed: this module only calls them. When Tomas approves the set
sheet, the Christmas pieces move into the canon as an opt-in bp_set switch (plan, stage 2 step 3).

World units are the Blueprint's (960 x 540, floor line F 400). A 9:16 frame looks into it through view(cx, cy, z).
Usage: python3 hc_room.py OUTDIR     writes the room stills used by the stage-2 sheets.
"""
import math
import sys
import kit
from kit import INK, rect, cut, ellipse, text
import bp_set as bs
import set_ob as st
import pt_room as R
import xmas_set as xs
import sofia_xmas as sx
import santa_robot as sr

F, BACK, MID = bs.F, bs.BACK, bs.MID
FRONT = 500                         # bp_set.FRONT is redefined as a colour later in bp_set; Don's line is 500

# ------------------------------------------------------------------------------------------- the marks (stage 2)
# x in world units, feet y on a floor line. Proposed; locked only by Tomas's word on the plan and set sheet.
TREE = (273, F + 6)                 # v1b: against the wall between the ficus and the logo (set audit, 14 Dec)
CABINET = [True]                    # the FILES cabinet (locked Blueprint piece, x 540) stays in the back plane
MARKS = {
    "SOFIA": (330, MID),            # left of the tree
    "PAM": (472, MID),              # right of the tree
    "ROBOT": (600, MID),            # between the party and Don (after its entrance)
    "DON": (760, FRONT),            # in front of the desk, after stepping out of the CEO door
}
DON_DOOR = (910, F + 2)            # Don in the CEO door's passage at frame 0

# depth scale of a wall piece: the room's own scales are 0.48 (MID) .. 0.60 (FRONT); the back wall reads at about 0.45
WALL_S = 0.412                     # v1b: the tree 96 -> 86 wide (half 43), 157 tall: the layout needs it (stage 2)
TREE_S = xs.TREE_S * WALL_S        # the xmas tree at the wall: a little under Sofía's height
BAUBLE_R = 7.2                     # the door bauble's radius (world)
DOOR_BAR = (52, 15)                # the 0:01 bar, world w x h: CENSORED readable at 270 px in S1 (x2.5): text ~8 px there
GARLAND = (880, 936, bs.DOOR[1] - 2)   # x0, x1, y: on the CEO door's head, under the DON · CEO plate


def view(c, cx, cy, z):
    R.view(c, cx, cy, z)


# ------------------------------------------------------------------------------------------- Christmas pieces
def lights(k):
    """The string lights along the top of the wall, between the front door's frame and the office glass."""
    c = k.c
    c.save(); c.translate(150, 6); c.scale(0.5, 0.5)
    xs.lights(k, 0, 980, 0, sag=22)
    c.restore()


BUNTING = ("MERRY XMAS", 300, 528, 72)   # Tomas 14 Dec (A): two short words, letters readable at 270 px


def bunting(k):
    words, x0, x1, y = BUNTING
    xs.banner(k, x0, x1, y, words)


def garland(k):
    """xmas_anim8.garland's needles on a rope, at this room's size, on the CEO door's head."""
    c = k.c
    x0, x1, y = GARLAND
    n = 12
    pts = [(x0 + (x1 - x0) * i / n, y + 4 * math.sin(math.pi * ((i / n * 2) % 1.0))) for i in range(n + 1)]
    green, green_d = (0.20, 0.50, 0.30), (0.12, 0.36, 0.20)
    for j, (x, yy) in enumerate(pts):
        for a in (-1.0, -0.4, 0.3, 0.9):
            c.save(); c.translate(x, yy); c.rotate(a + 0.2 * math.sin(j * 1.7))
            c.move_to(0, 0); c.line_to(8, -1.8); c.line_to(8, 1.8); c.close_path()
            c.set_source_rgb(*(green if (j + int(a * 10)) % 2 else green_d)); c.fill()
            c.restore()
    for j in range(1, n, 4):
        x, yy = pts[j]
        ellipse(k, x, yy + 2, 1.8, 1.8, (0.80, 0.14, 0.16), 1500 + j, shadow=False, lw=0.8)


def door_hook():
    """Where the door bauble hangs: the garland's left end, a short string down."""
    return GARLAND[0] + 2, GARLAND[2] + 16


def door_bauble(k, barred=False):
    hx, hy = door_hook()
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(0.9)
    c.move_to(hx, GARLAND[2] + 2); c.line_to(hx, hy - BAUBLE_R - 3); c.stroke()
    sx.ornament(k, hx, hy, BAUBLE_R, 1430)
    if barred:
        bar(k, hx, hy, DOOR_BAR[0], DOOR_BAR[1], rot=0.08, seed=1431)


def bar(k, x, y, wd, ht, rot=0.0, seed=0, label=True):
    """The CENSORED bar: santa_robot.censor_bar (its label needs wd >= 34 in the units it is drawn in, so a small bar
    in this room is drawn at x3 and scaled down). The word stays upright (lesson 601)."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(1 / 3.0, 1 / 3.0)
    sr.censor_bar(k, 0, 0, wd * 3, ht * 3, rot=rot, label=label, seed=seed)
    c.restore()


def tree(k, censored=()):
    """xmas_set.tree at the wall. Returns the ornaments' world positions (index-aligned with xmas_set.ORNAMENTS)."""
    x, base = TREE
    return xs.tree(k, x, base, TREE_S, censored=censored, seed=950)


# ------------------------------------------------------------------------------------------- dressing v2
# Tomas 14 Dec ("proceed" on the outside review's triage): the dressing redrawn at this room's scale, in the
# Blueprint's line weights (props 1.0-1.5 world units) and with the room's own contact shadows (bp_set._contact),
# instead of v11's drawings shrunk into it. v1 stays above (DRESSING_V2[0] = False draws it).
DRESSING_V2 = [True]
LW = 1.1                            # outline weight of the dressing, world units (bp_set props: 1.1-1.5)
RED, RED_D = (0.80, 0.13, 0.15), (0.60, 0.07, 0.10)
GRN, GRN_D = (0.17, 0.50, 0.31), (0.10, 0.36, 0.22)
BUNTING_Y = 128                     # v2: lower, between the logo and the tree: S2 holds it whole with the logo out
BAR_HERO = (52, 15)                 # the CENSORED bar, one physical prop (v11: it sticks, falls off, rides on Don):
BAR_TREE = 0.62                     # the hero size on the door, Sofía's baubles and Don; on the tree the same
                                    # asset at 0.62 of it, the word kept (it reads as the same thing, not as text)


def _rope(c, x0, y0, x1, y1, sag):
    c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * 0.3, y0 + sag, x0 + (x1 - x0) * 0.7, y1 + sag, x1, y1)


def _rope_pt(x0, y0, x1, y1, sag, t):
    ax, ay = x0, y0
    bx, by = x0 + (x1 - x0) * 0.3, y0 + sag
    cx_, cy_ = x0 + (x1 - x0) * 0.7, y1 + sag
    dx, dy = x1, y1
    u = 1 - t
    return (u ** 3 * ax + 3 * u * u * t * bx + 3 * u * t * t * cx_ + t ** 3 * dx,
            u ** 3 * ay + 3 * u * u * t * by + 3 * u * t * t * cy_ + t ** 3 * dy)


def lights2(k, x0=150, x1=640, y=8, swags=4, per=6, sag=14):
    """A dark wire in swags; each bulb a small dark socket and a teardrop, with a faint glow of its own colour."""
    c = k.c
    seg = (x1 - x0) / swags
    c.set_source_rgb(0.20, 0.18, 0.16); c.set_line_width(0.9)
    pts = []
    for j in range(swags):
        a, b = x0 + j * seg, x0 + (j + 1) * seg
        _rope(c, a, y, b, y, sag); c.stroke()
        pts += [_rope_pt(a, y, b, y, sag, (i + 0.5) / per) for i in range(per)]
    for i, (px, py) in enumerate(pts):
        col = xs.LIGHTS[i % 4]
        c.set_source_rgba(*col, 0.16); c.arc(px, py + 6, 6.5, 0, 2 * math.pi); c.fill()      # the glow, subtle
        c.save(); c.translate(px, py); c.rotate(0.25 * math.sin(i * 1.9))
        rect(k, -1.6, 0, 3.2, 2.6, (0.22, 0.20, 0.19), 960 + i, shadow=False, lw=0.6)        # the socket
        c.move_to(0, 2.4); c.curve_to(3.4, 4.0, 3.0, 9.0, 0, 10.0); c.curve_to(-3.0, 9.0, -3.4, 4.0, 0, 2.4)
        c.set_source_rgb(*col); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(0.6); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.7); c.arc(-1.0, 5.0, 0.8, 0, 2 * math.pi); c.fill()
        c.restore()


def bunting2(k, words=None, x0=None, x1=None, y=None):
    """Cloth pennants on a cord: wider flags, the letter in the upper half, a thin outline, each flag at its own
    small angle. Letter size kept from v1c (Tomas: readable at 270 px)."""
    words = words or BUNTING[0]
    x0 = BUNTING[1] if x0 is None else x0
    x1 = BUNTING[2] if x1 is None else x1
    y = BUNTING_Y if y is None else y
    c = k.c
    n = len(words)
    step = (x1 - x0) / n
    sag = 12
    c.set_source_rgb(0.30, 0.24, 0.20); c.set_line_width(0.9)
    _rope(c, x0 - 6, y, x1 + 6, y, sag); c.stroke()
    for i, ch in enumerate(words):
        if ch == " ":
            continue
        t = (i + 0.5) / n
        fx, fy = _rope_pt(x0 - 6, y, x1 + 6, y, sag, t)
        w, h = step * 0.98, step * 1.30
        col, dk = (RED, RED_D) if i % 2 == 0 else (GRN, GRN_D)
        c.save(); c.translate(fx, fy); c.rotate(0.06 * math.sin(i * 2.3) + (t - 0.5) * 0.10)
        c.move_to(-w / 2, 0); c.line_to(w / 2, 0)                                  # cloth: the sides bow a little
        c.curve_to(w * 0.30, h * 0.45, w * 0.10, h * 0.80, 0, h)
        c.curve_to(-w * 0.10, h * 0.80, -w * 0.30, h * 0.45, -w / 2, 0)
        c.close_path()
        c.set_source_rgb(*col); c.fill_preserve()
        c.set_source_rgba(*INK, 0.85); c.set_line_width(0.7); c.stroke()
        c.set_source_rgba(*dk, 0.55); c.rectangle(-w / 2, 0, w, 1.6); c.fill()     # the fold over the cord
        text(k, ch, 0, h * 0.38, step * 0.60, (1, 1, 1), bold=True)
        c.restore()


def garland2(k):
    """Fir on the CEO door's head: two layers of needle sprigs of varied length along a sagging rope, held by two
    small nails at the frame's corners; a few red berries."""
    c = k.c
    x0, x1, y = GARLAND
    for nx in (x0, x1):                                                           # the nails it hangs from
        ellipse(k, nx, y - 1, 1.3, 1.3, (0.55, 0.55, 0.58), 1470 + int(nx), shadow=False, lw=0.5)
    n = 16
    pts = [_rope_pt(x0, y, x1, y, 5, i / n) for i in range(n + 1)]
    for layer, (col, ln, spread) in enumerate(((GRN_D, 8.5, 1.15), (GRN, 6.5, 0.9))):
        for j, (x, yy) in enumerate(pts):
            for a in (-1.1, -0.45, 0.25, 0.95, 1.6):
                aa = a * spread + 0.35 * math.sin(j * 1.7 + layer * 2.1)
                ll = ln * (0.75 + 0.25 * math.sin(j * 2.9 + a * 3.0))
                c.save(); c.translate(x, yy + layer * 0.8); c.rotate(aa + math.pi / 2 * 0.1)
                c.move_to(0, -1.0); c.line_to(ll, -0.4); c.line_to(ll, 0.4); c.line_to(0, 1.0); c.close_path()
                c.set_source_rgb(*col); c.fill()
                c.restore()
    for j in (3, 8, 13):
        x, yy = pts[j]
        ellipse(k, x, yy + 2.5, 1.6, 1.6, (0.80, 0.14, 0.16), 1500 + j, shadow=False, lw=0.5)


DOOR_R2 = 8.6                       # v2: the door bauble ~20 % bigger, on a red ribbon with a bow at the garland


def door_hook2():
    return GARLAND[0] + 2, GARLAND[2] + 20


def door_bauble2(k, barred=False):
    hx, hy = door_hook2()
    c = k.c
    top = GARLAND[2] + 2
    c.set_source_rgb(*RED); c.set_line_width(1.1)                                 # the ribbon
    c.move_to(hx, top); c.line_to(hx, hy - DOOR_R2 - 2); c.stroke()
    for sgn in (-1, 1):                                                           # the bow
        c.move_to(hx, top); c.curve_to(hx + sgn * 4, top - 4, hx + sgn * 5, top + 2, hx, top)
        c.set_source_rgb(*RED); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.5); c.stroke()
    f = DOOR_R2 / 20.0                                                            # sofia_xmas.ornament at its own size
    c.save(); c.translate(hx, hy); c.scale(f, f)
    sx.ornament(k, 0, 0, 20, 1430)
    c.restore()
    if barred:
        bar(k, hx, hy, BAR_HERO[0], BAR_HERO[1], rot=0.08, seed=1431)


def tree2(k, censored=()):
    """xmas_set.tree as approved (its drawing is v11's; geometry unchanged), standing on the floor: the room's
    contact shadow under the pot and under each present. Its bars are the one bar at BAR_TREE of the hero size."""
    x, base = TREE
    bs._contact(k, x, base, 34)
    for gx in (-74, 52):
        bs._contact(k, x + (gx + 16) * TREE_S, base, 12)
    saved = xs.BAR_SCALE
    out = xs.tree(k, x, base, TREE_S, censored=(), seed=950)
    xs.BAR_SCALE = saved
    for i in censored:                                                            # the bars, by one rule
        ox, oy = out[i]
        bar(k, ox, oy, BAR_HERO[0] * BAR_TREE, BAR_HERO[1] * BAR_TREE, rot=(-0.10 if i % 2 else 0.08),
            seed=990 + i)
    return out


# ------------------------------------------------------------------------------------------- the room
def room(k, xmas=True, censored=(), door_barred=False, behind=(), front=(), marks=False):
    """The room, back to front. behind: callables drawn after the desk's back plane (people behind the desk);
    front: callables drawn last (people in the room). marks: floor crosses for the plan and the set sheet."""
    saved_door = st.DOOR
    st.DOOR = (18, F - 214, 116, 214)
    try:
        x0, w = bs._span()
        k.c.set_source_rgb(*bs.WALL); k.c.rectangle(x0, -40, w, F + 40); k.c.fill()
        bs._wall_band(k); bs._floor(k); bs._ambience(k)
        st.door(k, 0.85); bs._glass_cool(k)
        if bs.DOOR_BLINDS[0]:
            bs.blinds.draw(k, st.DOOR, bs.DOOR_BLINDS[0], tone=bs._day_tone, seed=4900, cord=2)
        bs._mat(k); bs._ficus(k)
        bs._logo(k)
        if xmas:
            if DRESSING_V2[0]:                                   # two runs: the logo (330-530) stays clear
                lights2(k, 120, 318, 6, 2, 6); lights2(k, 542, 742, 6, 2, 6)
            else:
                lights(k)
            (bunting2 if DRESSING_V2[0] else bunting)(k)
        bs._office_glass(k); bs._ceo_door(k)
        if xmas:
            if DRESSING_V2[0]:
                garland2(k); door_bauble2(k, door_barred)
            else:
                garland(k); door_bauble(k, door_barred)
        bs._chair(k, R.PAM[0] - 36, BACK)                 # Pam's empty chair at her desk (she is at the party)
        for fn in behind:
            fn(k)
        bs._counter(k)
        R.desk_things(k)                                  # Pam's monitor only (no Mom's things, no taped plan)
        if CABINET[0]:
            bs._cabinet(k, 540, bs.CAB)
        out = ((tree2 if DRESSING_V2[0] else tree)(k, censored)) if xmas else []
        if marks:
            floor_marks(k)
        for fn in front:
            fn(k)
        return out
    finally:
        st.DOOR = saved_door


def floor_marks(k):
    c = k.c
    for i, (who, (x, y)) in enumerate(sorted(MARKS.items(), key=lambda kv: kv[1][0])):
        c.set_source_rgb(0.75, 0.10, 0.12); c.set_line_width(2)
        c.move_to(x - 7, y - 3); c.line_to(x + 7, y + 3); c.move_to(x - 7, y + 3); c.line_to(x + 7, y - 3); c.stroke()
        text(k, who.replace("_", " "), x, y + 16 + (i % 2) * 13, 9, (0.75, 0.10, 0.12))


# ------------------------------------------------------------------------------------------- stills
def still(path, w, h, cam=None, scale=1.0, **kw):
    import cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint()
    k = kit.Ctx(c, 0)
    if cam:
        c.save(); c.scale(scale, scale); view(c, *cam)
    else:
        c.save(); c.scale(w / 960.0, w / 960.0)
    room(k, **kw)
    c.restore()
    s.write_to_png(path)
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    still(f"{out}/hc_room_wide.png", 1920, 1080, marks=True)
    still(f"{out}/hc_room_wide_clean.png", 1920, 1080)
