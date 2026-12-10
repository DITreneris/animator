"""Saved to Cloud: the set on the canon (Tomas 10 Dec: the window left of the front door; Don's desk in his office).

1. THE ROOM: the Blueprint room as pt_room draws it, its wall carried on to the left of the front door, where the
   canon's light already comes from ("window off the left"): one window there, blinds raised (blinds.draw "raised"),
   the sky and the Cloud behind it, a sill. Bars 1, 2, 7, 9 look at it.
2. DON'S OFFICE: episode 15's S8 layers (da_s8: the office wall, the glass out to the counter, his chair, his desk,
   the DON · CEO gold photo standing on it, the light), without episode 15's people, tape or throne: the counter's
   back behind the glass. Bars 3, 5 (the page lands face up on the desk; he holds it beside the gold photo).
3. OUTSIDE: the sky, the Cloud full, the office's window from the street side at the frame's foot. Bar 8.
Usage: python3 stc_set.py OUT.png"""
import math
import sys
import cairo
import da_layouts as dl                         # first: its arms set-up must run before any hands are switched on
import kit
from kit import INK, rect
import bp_set as bs
import blinds
import pt_room as R
import stc_canon as sc
import pt_canon_sheets as ls

WIN = (-292, 70, 236, 226)                    # the window's glass, left of the front door (pt_room's door: 18..134)
SILL_Y = WIN[1] + WIN[3]
CLOUD_IN = (-174, 168, 84)                   # the Cloud seen through it: centre, width (world)
CAM_WIN = (-150, 236, 1.95)                   # 9:16 on the window: bars 1, 7, 9
CAM_DESK = (735, 262, 2.0)                    # 9:16 on Pam's desk and the laptop: bars 2, 4, 6
FACADE = (0.80, 0.78, 0.74)


def _wide_span():
    return -480, 2200                        # (x0, width)


def sky_inside(k, face="asleep", puff=1.0, page=False, squash=1.0):
    x, y, w, h = WIN
    c = k.c
    c.set_source_rgb(*sc.SKY); c.rectangle(x, y, w, h); c.fill()
    cx, cy, cw = CLOUD_IN
    sc.cloud(k, cx, cy - (squash - 1) * cw * 0.3, cw, face, puff=puff, page=page, squash=squash, seed=62)


def window(k, inside=None):
    """The window: a frame like the door's, the blinds raised under the rail, the sky inside, a sill."""
    x, y, w, h = WIN
    rect(k, x - 9, y - 9, w + 18, h + 18, (0.36, 0.38, 0.44), 7101, shadow=False, lw=2.2)
    blinds.draw(k, WIN, "raised", inside=inside or sky_inside, tone=bs._day_tone, seed=7110, cord=1)
    c = k.c
    c.set_source_rgb(0.36, 0.38, 0.44); c.rectangle(x + w / 2 - 3, y + 34, 6, h - 34); c.fill()  # one mullion
    rect(k, x - 18, SILL_Y + 4, w + 36, 10, (0.90, 0.88, 0.84), 7102, shadow=False, lw=2.0)     # the sill


def room(k, inside=None, **kw):
    """pt_room.room with the wall carried left and the window drawn on it, before anything stands in front."""
    old = bs._span
    bs._span = _wide_span
    try:
        def win(kk):
            window(kk, inside)
        R.room(k, behind=[win] + list(kw.pop("behind", ())), **kw)
    finally:
        bs._span = old


# ------------------------------------------------------------------ Don's office (episode 15's S8, emptied)
def don_office(k, page=None):
    """page: None, or (x, y, rot, s) where PAM / PRIVATE lies open on the desk."""
    import da_s8 as s8
    import da_set as ds
    s8.CHAIR_VARIANT[0] = "L"; ds.MUG_V2[0] = True
    c = k.c
    s8.office_wall(k)
    x, y, w, h = s8.G
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, s8.HZ - y); c.fill()
    rect(k, x - 4, s8.HZ - 10, w + 8, 12, s8.SKIRT, 5601, shadow=False, lw=1.6)
    c.set_source_rgb(*kit.FLOOR); c.rectangle(x, s8.HZ + 2, w, y + h - s8.HZ); c.fill()
    s8.counter_back(k)
    c.set_source_rgba(0.66, 0.71, 0.75, 0.30); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08); c.rectangle(x, y, w, h); c.fill()
    c.restore()
    s8.glass(k, "tidy8")
    s8.chair(k, 336, 378, 1.0)
    s8.desk(k)
    dl.photo22(k, 0.0)
    if page:
        px, py, rot, s = page
        c.save(); c.translate(px, py); c.scale(1.0, 0.62)                  # lying on the top, seen from above at a slant
        sc.page(k, 0, 0, rot=rot, s=s); c.restore()
    s8.light(k)


# ------------------------------------------------------------------ outside
def outside(k, face="full", puff=1.3, page=True, squash=1.0, lift=0.0):
    """Frame units: the sky, the Cloud full and big, the office's window at the foot from the street side."""
    c = k.c
    c.set_source_rgb(*sc.SKY); c.paint()
    sc.cloud(k, 270, 420 - (squash - 1) * 120, 196, face, puff=puff, page=page, squash=squash, lift=lift, seed=62)
    c.set_source_rgb(*FACADE); c.rectangle(0, 790, 540, 170); c.fill()                       # the building's top floor
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(0, 790); c.line_to(540, 790); c.stroke()
    rect(k, -10, 780, 560, 14, (0.66, 0.64, 0.60), 7201, shadow=False, lw=2)                 # its parapet
    wx, wy, ww, wh = 150, 830, 240, 150
    rect(k, wx - 9, wy - 9, ww + 18, wh + 18, (0.36, 0.38, 0.44), 7202, shadow=False, lw=2.2)
    c.set_source_rgb(0.40, 0.42, 0.46); c.rectangle(wx, wy, ww, wh); c.fill()               # the room is darker than the day
    c.set_source_rgb(*blinds.SLAT); c.rectangle(wx, wy, ww, 26); c.fill()                   # the raised stack, from outside
    blinds._slat_lines(c, wx, ww, wy, wy + 26, blinds.SLAT_D)
    c.set_source_rgba(1, 1, 1, 0.18)                                                         # the sky in the glass
    c.move_to(wx, wy + 60); c.line_to(wx + 90, wy + 26); c.line_to(wx + 130, wy + 26); c.line_to(wx, wy + 100); c.fill()


# ------------------------------------------------------------------ the sheet
def _shot(c, x, y, w, draw):
    """A 540x960 frame drawn at width w."""
    s = w / 540.0
    c.save(); c.translate(x, y); c.rectangle(0, 0, w, 960 * s); c.clip(); c.scale(s, s)
    c.set_source_rgb(1, 1, 1); c.paint()
    draw(kit.Ctx(c, 0))
    c.restore()
    c.set_source_rgb(0.7, 0.7, 0.7); c.set_line_width(1); c.rectangle(x + .5, y + .5, w - 1, 960 * s - 1); c.stroke()


def _cam(cam, inside=None):
    def d(k):
        k.c.save(); R.view(k.c, *cam); room(k, inside=inside); k.c.restore()
    return d


def sheet(out):
    surf, c, k = ls.base("SAVED TO CLOUD · SET", "the canon room with its window, Don's office, outside · v1")
    t = ls.t
    t(c, "THE ROOM · the Blueprint room, its wall carried left of the front door: the window the canon's light comes from, blinds up", 20, 92, 10, bold=True)
    s = 0.62                                                                                   # the world strip
    c.save(); c.translate(20, 100); c.rectangle(0, 0, 1160, 300); c.clip(); c.scale(s, s); c.translate(330, -20)
    room(kit.Ctx(c, 0))
    c.restore()
    c.set_source_rgb(0.7, 0.7, 0.7); c.rectangle(20.5, 100.5, 1159, 299); c.stroke()
    tw = 152
    shots = [("window · bars 1, 7, 9", _cam(CAM_WIN)),
             ("the desk · bars 2, 4, 6", _cam(CAM_DESK)),
             ("Don's office · bars 3, 5", lambda kk: don_office(kk, page=(150, 634, -0.08, 0.28))),
             ("outside · bar 8", lambda kk: outside(kk))]
    for i, (lbl, fn) in enumerate(shots):
        x = 20 + i * (tw + 12)
        _shot(c, x, 430, tw, fn)
        t(c, lbl, x, 424, 9, bold=True)
    t(c, "RULES", 680, 424, 10, bold=True)
    y = 440
    for line in ["The room is the canon's: nothing on the wall but the blinds, Don's door, the logo and the portrait (pt_room.DECOR off).",
                 "The window is the one the canon's light falls from: left of the front door, the same frame grey, one mullion, a sill. Its blinds are up all film.",
                 "Through it only the sky and the Cloud, small, asleep by default; paper goes out of it in bar 7 and comes in on ACHOO.",
                 "Don's office is episode 15's (da_s8): his chair, his desk, DON · CEO in its gold frame on the desk. Nobody from episode 15 is behind the glass, no tape, no throne.",
                 "The page lands face up on the desk, left of the gold photo, the drawing toward us.",
                 "Outside: the same sky, the Cloud full and big, the window at the frame's foot from the street side. No other buildings, no birds."]:
        y = ls.wrap(c, "· " + line, 680, y, 9.0, 500) + 4
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
