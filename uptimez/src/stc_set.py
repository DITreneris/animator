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


EXT = -620                                    # the wall and floor carried this far left of the canon's span (-120)


def extension(k):
    """The canon room left of its span, in the tones the canon's gradients have at their left end (full warm), so
    nothing shows a seam: the wall, its band, the floor and its first shade rows, the baseboard, the window's light
    bars continued at their left strength, two more floor boards on the canon's own perspective (vanishing at 480)."""
    import cairo
    c = k.c
    x0, _ = bs._span()
    w = x0 - EXT
    c.save(); c.rectangle(EXT, -60, w, 900); c.clip()
    c.set_source_rgb(*bs.WALL); c.rectangle(EXT, -60, w, bs.F + 60); c.fill()
    c.set_source_rgba(*bs.OCHRE, 0.09); c.rectangle(EXT, 0, w, bs.F); c.fill()          # the canon's warm starts at y 0
    c.set_source_rgb(*bs.FLOOR_C); c.rectangle(EXT, bs.F, w, 360); c.fill()
    for i, a in enumerate((0.045, 0.025, 0.012)):
        c.set_source_rgba(*bs.SHADE, a); c.rectangle(EXT, bs.F + i * 18, w, 18); c.fill()
    c.set_source_rgba(*bs.OCHRE, 0.16); c.rectangle(EXT, bs.F, w, 360); c.fill()
    slope, pitch = 0.36, 48                                             # bp_set._ambience's bars, at their left alpha
    for i in range(6):
        y0 = 24 + i * pitch
        for thick, a_l in ((16, 0.045), (8, 0.09)):
            pad = (16 - thick) / 2.0
            wall = 0.40 if bs.POLISH[0] else 1.0                             # lock v3: a trace on the wall
            for clip_y, clip_h, sc_ in ((-60, bs.F + 60, wall), (bs.F, 360, 0.72)):
                c.save(); c.rectangle(EXT, clip_y, w, clip_h); c.clip()
                c.set_source_rgba(*bs.SHADE, a_l * sc_)
                yy = y0 + pad - (x0 - EXT) * slope
                c.move_to(EXT, yy); c.line_to(x0, yy + (x0 - EXT) * slope)
                c.line_to(x0, yy + (x0 - EXT) * slope + thick); c.line_to(EXT, yy + thick); c.close_path(); c.fill()
                c.restore()
    c.restore()
    c.save(); c.rectangle(EXT, bs.F, 4 - EXT, 360); c.clip()               # floor boards left of the mat (it starts at 4)
    c.set_source_rgba(*bs.SHADE, 0.42); c.set_line_width(1.15); c.set_line_cap(1)
    for i, xf in enumerate((-330, -570) if bs.POLISH[0] else (-90, -330, -570)):   # lock v3 draws -90 itself
        xw = 480 + (xf - 480) * 0.58
        c.move_to(xw, bs.F + 3); c.line_to(xf, bs.F + 268); c.stroke()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(2); c.move_to(EXT, bs.F); c.line_to(x0 + 1, bs.F); c.stroke()
    c.set_source_rgba(0.42, 0.34, 0.26, 0.04); c.rectangle(EXT, bs.F - 72, -EXT, 72); c.fill()    # bp_set._wall_band, carried
    c.set_source_rgba(0.35, 0.28, 0.22, 0.16); c.set_line_width(1.1)                            # to the door's frame
    c.move_to(EXT, bs.F - 72); c.line_to(0, bs.F - 72); c.stroke()
    c.set_source_rgb(*bs.BASE); c.rectangle(EXT, bs.F - 9, -80 - EXT + 2, 9); c.fill()          # the baseboard, into the canon's
    c.set_source_rgb(*INK); c.set_line_width(1.3)                                                # first run with no joint
    c.move_to(EXT, bs.F - 9); c.line_to(-78, bs.F - 9); c.stroke()


SILL = (0.93, 0.91, 0.87)
FRAME_G = (0.36, 0.38, 0.44)


def sky_inside(k, face="asleep", puff=1.0, page=False, squash=1.0):
    x, y, w, h = WIN
    c = k.c
    c.set_source_rgb(*sc.SKY); c.rectangle(x, y, w, h); c.fill()
    cx, cy, cw = CLOUD_IN
    sc.cloud(k, cx, cy - (squash - 1) * cw * 0.3, cw, face, puff=puff, page=page, squash=squash, seed=62)


def window(k, inside=None):
    """The window: a frame in the door's grey, thin lines (a window is background), the sky, one mullion, the raised
    blind as an even stack with one cord from the rail's end, a sill with a top and a front face; its shadow on the wall."""
    x, y, w, h = WIN
    c = k.c
    c.set_source_rgba(*bs.SHADE, 0.16)                                  # light from the left: the shadow falls right and down
    c.rectangle(x + w + 9, y - 3, 7, h + 14); c.fill()
    c.rectangle(x - 9, SILL_Y + 16, w + 40, 6); c.fill()
    c.set_source_rgb(*FRAME_G); c.rectangle(x - 9, y - 9, w + 18, h + 18); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.rectangle(x - 9, y - 9, w + 18, h + 18); c.stroke()
    c.save(); c.rectangle(x, y, w, h); c.clip()
    (inside or sky_inside)(k)
    c.set_source_rgba(1, 1, 1, 0.20); c.rectangle(x, y, w / 2, h); c.fill()      # v2: the left pane is glass; the
    c.set_source_rgba(1, 1, 1, 0.28)                                    # right one is OPEN (cold test 10 Dec: "papers
    c.move_to(x + 10, y + h * 0.75); c.line_to(x + w * 0.30, y + 36); c.line_to(x + w * 0.40, y + 36)   # pass through
    c.line_to(x + 18, y + h * 0.95); c.close_path(); c.fill()           # closed glass")
    c.restore()
    c.set_source_rgb(*FRAME_G); c.rectangle(x + w / 2 - 3, y + 30, 6, h - 30); c.fill()
    c.set_source_rgba(*INK, 0.6); c.set_line_width(1.0); c.rectangle(x + w / 2 - 3, y + 30, 6, h - 30); c.stroke()
    sx0, sw_ = x + w, 34                                                # the right sash swung into the room on its hinge
    pts = [(sx0, y + 30), (sx0 + sw_, y + 20), (sx0 + sw_, y + h + 10), (sx0, y + h)]
    c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); c.set_source_rgb(*FRAME_G); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
    c.move_to(sx0 + 6, y + 36); c.line_to(sx0 + sw_ - 6, y + 28); c.line_to(sx0 + sw_ - 6, y + h + 2); c.line_to(sx0 + 6, y + h - 6)
    c.close_path(); c.set_source_rgba(0.80, 0.90, 0.97, 0.85); c.fill()
    c.set_line_width(1.0)                                               # the stack: six slats, one thickness, one gap
    for i in range(6):
        yy = y + 9 + i * 3.6
        c.set_source_rgb(*(blinds.SLAT if i % 2 else (0.88, 0.88, 0.85))); c.rectangle(x - 1, yy, w + 2, 3.6); c.fill()
        c.set_source_rgb(*blinds.SLAT_D); c.move_to(x - 1, yy + 3.6); c.line_to(x + w + 1, yy + 3.6); c.stroke()
    c.set_source_rgb(*blinds.RAIL); c.rectangle(x - 2, y + 9 + 6 * 3.6, w + 4, 5); c.fill()        # the bottom bar
    c.set_source_rgb(*INK); c.set_line_width(1.1); c.rectangle(x - 2, y + 9 + 6 * 3.6, w + 4, 5); c.stroke()
    c.set_source_rgb(*blinds.RAIL); c.rectangle(x - 5, y - 2, w + 10, 10); c.fill()                  # the rail
    c.set_line_width(1.3); c.set_source_rgb(*INK); c.rectangle(x - 5, y - 2, w + 10, 10); c.stroke()
    blinds._cord(c, x + w - 10, y + 8, y + h * 0.48, bs._day_tone)    # through the rail's end, down past the stack
    c.set_source_rgb(*SILL); c.rectangle(x - 18, SILL_Y + 2, w + 36, 6); c.fill()                   # the sill's top
    c.set_source_rgb(*[v * 0.86 for v in SILL]); c.rectangle(x - 18, SILL_Y + 8, w + 36, 8); c.fill()  # its front face
    c.set_source_rgb(*INK); c.set_line_width(1.4)
    c.rectangle(x - 18, SILL_Y + 2, w + 36, 14); c.stroke()
    c.move_to(x - 18, SILL_Y + 8); c.line_to(x + w + 18, SILL_Y + 8); c.stroke()


def room(k, inside=None, **kw):
    """pt_room.room as the canon draws it; left of its span, extension() and the window, before anything stands there."""
    def win(kk):
        extension(kk)
        window(kk, inside)
    R.room(k, behind=[win] + list(kw.pop("behind", ())), **kw)


# ------------------------------------------------------------------ Don's office (episode 15's S8, emptied)
def don_office(k, page=None, actor=None, far=None):
    """page: None, or (x, y, rot, s) where PAM / PRIVATE lies open on the desk. actor(k): drawn between his chair
    and his desk (someone standing behind it)."""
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
    if far:                                                             # someone in the main room, seen through the glass
        far(k)
    c.set_source_rgba(0.66, 0.71, 0.75, 0.30); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08); c.rectangle(x, y, w, h); c.fill()
    c.restore()
    s8.glass(k, "tidy8")
    s8.chair(k, 336, 378, 1.0)
    if actor:
        actor(k)
    s8.desk(k)
    import hands_lr
    hands_lr.figure()                                                   # the photo's little Don is his own figure
    dl.photo22(k, 0.0)
    if page:
        px, py, rot, s = page
        c.save(); c.translate(px, py); c.scale(1.0, 0.62)                  # lying on the top, seen from above at a slant
        sc.page(k, 0, 0, rot=rot, s=s); c.restore()
    s8.light(k)


# ------------------------------------------------------------------ outside
def outside(k, face="full", puff=1.3, page=True, squash=1.0, lift=0.0, inside=None):
    """Frame units: the sky, the Cloud full and big, the office's window at the foot from the street side."""
    c = k.c
    c.set_source_rgb(*sc.SKY); c.paint()
    if inside:                                                          # what it holds, drawn under it: corners poke out
        inside(k)
    sc.cloud(k, 270, 420 - (squash - 1) * 120, 196, face, puff=puff, page=page, squash=squash, lift=lift, seed=62)
    c.set_source_rgb(*FACADE); c.rectangle(0, 790, 540, 170); c.fill()                       # the building's top floor
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(0, 790); c.line_to(540, 790); c.stroke()
    rect(k, -10, 780, 560, 14, (0.66, 0.64, 0.60), 7201, shadow=False, lw=2)                 # its parapet
    wx, wy, ww, wh = 150, 830, 240, 150
    rect(k, wx - 9, wy - 9, ww + 18, wh + 18, (0.36, 0.38, 0.44), 7202, shadow=False, lw=2.2)
    c.set_source_rgb(0.40, 0.42, 0.46); c.rectangle(wx, wy, ww, wh); c.fill()               # the room is darker than the day
    c.set_source_rgb(*blinds.SLAT); c.rectangle(wx, wy, ww, 26); c.fill()                   # the raised stack, from outside
    blinds._slat_lines(c, wx, ww, wy, wy + 26, blinds.SLAT_D)
    c.set_source_rgb(0.62, 0.66, 0.72); c.rectangle(wx, wy + 26, ww / 2, wh - 26); c.fill()   # v2: the left pane, glass
    c.set_source_rgba(1, 1, 1, 0.30)                                                         # the sky in the glass
    c.move_to(wx, wy + 70); c.line_to(wx + 60, wy + 26); c.line_to(wx + 90, wy + 26); c.line_to(wx, wy + 110); c.fill()
    c.set_source_rgb(0.22, 0.22, 0.26); c.rectangle(wx + ww / 2, wy + 26, ww / 2, wh - 26); c.fill()   # the right one open:
    rect(k, wx + ww / 2 - 4, wy, 8, wh, (0.36, 0.38, 0.44), 7203, shadow=False, lw=1.6)     # the room dark behind it
    rect(k, wx - 16, wy + wh + 6, ww + 32, 12, (0.66, 0.64, 0.60), 7204, shadow=False, lw=1.8)   # its sill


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
    surf, c, k = ls.base("SAVED TO CLOUD · SET", "room, window, Don's office, outside · v3")
    t = ls.t
    t(c, "THE ROOM · the Blueprint room, its wall carried left of the front door: the window the canon's light comes from, blinds up", 20, 92, 10, bold=True)
    s = 1160 / 1740.0                                                                          # the world strip: x -620 .. 1120 (the span's end)
    c.save(); c.translate(20, 100); c.rectangle(0, 0, 1160, 300); c.clip(); c.scale(s, s); c.translate(620, -20)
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
