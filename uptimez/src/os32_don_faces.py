"""One Star v32: Don's Gemini faces (library v2, uptimez PR #62) on his rig (Tomas 21 Dec 20:48, "proceed" on the picks
in customer-success/stop3/don_faces_picks.png). Opt-in: nothing changes unless a draw is wrapped in `face(n)`.

A cut (`faces/cut/<n>.png`, features only) is centred on its sheet cell's head box; that box is the head's width. kit.person
draws Don's head as an ellipse of 50 round (0, hy) and calls kit.face_draw at (0, hy + 4) in his own scaled frame: the cut
goes there, its box width onto the head's 100, so it turns and scales with the head. The rig's own features are not drawn.

  with face(117): don_ps.don(k, ...)          # DEADPAN CAMERA
  face(75, talk=m)                            # a talking triple: m 0 closed, 1 half, 2 open (75/76/77)
"""
import contextlib
import json
import os
import cairo
import kit

LIB = "/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut"
_META = []
_SURF = {}

# the picks (stop 3, 21 Dec): shot -> face number(s)
PICKS = {
    "frame0": 101,                     # THAT'S ME? up right: at the phone in his screen-right hand
    "gag_relief": 105, "gag_fades": 114, "gag_snap": 115,   # between the rig's shock and horror (stage 4)
    "approved": (75, 76, 77),          # 1.4d and 3.1d, the same both times (P2)
    "reads_reply": 90,                 # 1.4b GLANCE DOWN LEFT: the visor
    "fix_together": (81, 82, 83),      # 2.1 INVESTOR
    "recovered": 118,                  # 3.3 PLEASED GLANCE LEFT: at the Client
    "hit_squint": 103, "hit_look_up": 95,                   # 3.5b
    "customer_success": 117,           # 5.4d DEADPAN CAMERA
    "clutch": 119,                     # 6.6a SHOCK DOWN RIGHT
    "blink": 108,
}


def meta(n):
    if not _META:
        _META.append(json.load(open(os.path.join(LIB, "faces.json"))))
    return _META[0][str(n)]


def _surf(n):
    if n not in _SURF:
        _SURF[n] = cairo.ImageSurface.create_from_png(os.path.join(LIB, "%d.png" % n))
    return _SURF[n]


MOUTH_FIX = [True]   # opt-in switch (Tomas 22 Dec 14:20 "Taip 1"): False draws every face exactly as before
# 90, 101, 119 come from the sheet drawn on a taller, jawed head: on Don's round head their mouth sat on the chin line
# (119's O below it). Face -> (first row of the mouth in the cut, rows up, the mouth's scale about its top centre);
# the lift stays inside the gap under the eyes (measured on the cuts' alpha: 90 280-301, 101 272-305, 119 273-290).
MOUTH = {90: (301, 12, 1.0), 101: (305, 20, 1.0), 119: (290, 10, 0.72)}


def draw(k, x, y, n, mirror=False):
    """the cut n centred on the head at (x, y - 4) of kit.face_draw's frame, its head box onto the 100-wide head"""
    c = k.c
    s = _surf(n)
    sc = 100.0 / meta(n)["box"]["w"]
    c.save()
    c.translate(x, y - 4)
    c.scale(-sc if mirror else sc, sc)
    c.translate(-s.get_width() / 2, -s.get_height() / 2)
    if MOUTH_FIX[0] and n in MOUTH:
        split, up, ms = MOUTH[n]
        W, H = s.get_width(), s.get_height()
        c.save(); c.rectangle(0, 0, W, split); c.clip()
        c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        c.save()
        c.translate(W / 2.0, split - up); c.scale(ms, ms); c.translate(-W / 2.0, -split)
        c.rectangle(0, split, W, H - split); c.clip()
        c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
        c.restore()
        c.restore()
        return
    c.set_source_surface(s, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BEST)
    c.paint()
    c.restore()


PEEK = (105, 115)   # stand-in for the review's 120 RELIEF PEEK until it is painted: 105 (shut, soft smile) with
                    # 115's screen-left eye and brow (open, looking left, at the robot)


def draw_peek(k, x, y):
    c = k.c
    shut, open_ = PEEK
    c.save(); c.rectangle(x - 200, y + 6, 400, 200); c.rectangle(x, y - 200, 200, 206); c.clip()
    draw(k, x, y, shut); c.restore()
    c.save(); c.rectangle(x - 200, y - 200, 200, 206); c.clip()
    draw(k, x, y, open_); c.restore()


@contextlib.contextmanager
def face(n, talk=None, mirror=False):
    """kit.face_draw replaced by face n (a triple picks n[talk]) for the draws inside"""
    if isinstance(n, (tuple, list)):
        n = n[talk or 0]
    old = kit.face_draw
    if n == "peek":
        kit.face_draw = lambda k, x, y, f, look, glasses=False, seed=0: draw_peek(k, x, y)
    else:
        kit.face_draw = lambda k, x, y, f, look, glasses=False, seed=0: draw(k, x, y, n, mirror)
    try:
        yield
    finally:
        kit.face_draw = old
